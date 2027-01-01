<h1>Neutrino Kosmik dan Latar Fermi: IceCube dan ANTARES</h1>

<p><strong>Identitas Buku:</strong> Bidang 03 (Fisika) &rsaquo; Cabang 05 (Fisika Nuklir dan Partikel) &rsaquo; Rumpun Astropartikel, Neutrino, dan Sinar Kosmik &rsaquo; Blueprint Buku 11 (No. 203). <strong>Sasaran Pembaca:</strong> mahasiswa sarjana tingkat akhir dan pascasarjana fisika nuklir, fisika partikel, serta astrofisika energi tinggi. <strong>Cakupan Utama:</strong> produksi neutrino astrofisika, mekanisme percepatan Fermi dan fluks neutrino difus, prinsip deteksi Cherenkov dalam es dalam (IceCube) dan laut dalam (ANTARES), klasifikasi topologi kejadian, resonansi Glashow, latar muon/neutrino atmosferik, serta analisis multi-pembawa pesan.</p>

<p><strong>Posisi dalam Seri:</strong> Buku 10 mengupas shower udara ekstensif (EAS) dan detektor permukaan sinar kosmik; Buku 11 berfokus pada observatorium neutrino energi tinggi (TeV hingga PeV) beserta pemisahan sinyal kosmik dari latar atmosferik; sedangkan Buku 12 melanjutkan pembahasan mekanisme osilasi neutrino, massa, dan matriks PMNS.</p>

<h2>Daftar Bab Buku 11</h2>
<p><strong>Ringkasan Arsitektur:</strong> Cetak biru ini terdiri atas 19 bab dan 96 subbab terurut dari fisika sumber dan produksi neutrino astrofisika, instrumentasi IceCube dan ANTARES, optika medium es/air laut, rekonstruksi kejadian, hingga analisis statistik sumber titik dan fisika ekstrem PeV.</p>

<h2>Daftar Pustaka Primer</h2>
<ol>
<li>IceCube Collaboration (2013). Evidence for High-Energy Extraterrestrial Neutrinos at the IceCube Detector. <em>Science</em>, 342(6161), 1242856. DOI: 10.1126/science.1242856.</li>
<li>ANTARES Collaboration (2011). ANTARES: the first undersea neutrino telescope. <em>Nuclear Instruments and Methods in Physics Research A</em>, 656(1), 11&ndash;38. DOI: 10.1016/j.nima.2011.06.103.</li>
<li>Ageron, M., et al. (ANTARES Collaboration) (2012). The ANTARES telescope neutrino alert system. <em>Astroparticle Physics</em>, 35(8), 530&ndash;536. DOI: 10.1016/j.astropartphys.2011.11.011.</li>
<li>Gaisser, T. K., Engel, R., &amp; Resconi, E. (2016). <em>Cosmic Rays and Particle Physics</em> (ed. ke-2). Cambridge University Press. ISBN: 978-0-521-01646-9.</li>
<li>Aartsen, M. G., et al. (IceCube Collaboration) (2017). <em>The IceCube Neutrino Observatory: Instrumentation and Online Systems.</em> Journal of Instrumentation, 12(03), P03012. DOI: 10.1088/1748-0221/12/03/P03012.</li>
<li>Agostini, M., et al. (2020). <em>The Pacific Ocean Neutrino Experiment.</em> Nature Astronomy, 4(10), 913–915. DOI: 10.1038/s41550-020-1182-4.</li>
<li>Knoll, G. F. (2010). <em>Radiation Detection and Measurement</em> (ed. ke-4). Wiley. ISBN: 978-0-470-13148-0.</li>
</ol>

<details>
<summary><h2>Bab 1: Mengapa Astronomi Memerlukan Neutrino Energi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini menjelaskan keunggulan unik neutrino sebagai pembawa pesan kosmik dibandingkan foton gamma dan sinar kosmik bermuatan.</p>
  <details>
  <summary><h3>A. Batas Horizon Foton Gamma dan Pembelokan Sinar Kosmik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan atenuasi foton energi sangat tinggi (VHE) dan pembelokan magnetik sinar kosmik terhadap sifat netral neutrino.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa neutrino tidak dibelokkan medan magnet galaksi dan sanggup melintasi jarak kosmologis.</p>
  <h4>Poin bahasan</h4><p>Interaksi $\gamma\gamma \to e^+e^-$ dengan CMB dan EBL; radius Larmor proton dalam medan magnet mikrogauss (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang atenuasi foton PeV $\sim 10\text{ kpc}$ pada CMB; jari-jari gyroradius $r_L = E/(ZeB)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rata-rata lintasan bebas foton gamma $1\text{ PeV}$ dengan ukuran galaksi Bima Sakti ($\sim 30\text{ kpc}$) (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung jari-jari Larmor proton $1\text{ PeV}$ dalam medan magnet galaksi $B = 3\,\mu\text{G}$ ($r_L \approx 0{,}36\text{ pc}$).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme shower udara di atmosfer Bumi tidak diulang dari Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan ilmiah utama pembangunan teleskop skala kilometer kubik.</p>
  <h4>Kesalahan umum</h4><p>Mengira foton sinar gamma $100\text{ TeV}$ dapat tiba tanpa terserap dari galaksi berjarak ratusan megaparsek.</p>
  </details>
  <details>
  <summary><h3>B. Penampang Lintang Lemah dan Tantangan Deteksi Skala Kilometer Kubik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan konsekuensi ganda kecilnya penampang lintang neutrino: mudah menembus sumber namun sulit ditangkap detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan massa target minimum detektor neutrino TeV–PeV dari laju interaksi.</p>
  <h4>Poin bahasan</h4><p>Interaksi arus bermuatan (CC) dan arus netral (NC); pertumbuhan linier $\sigma_{\nu N} \propto E_\nu$ di bawah beberapa TeV (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Volume instrumen $V \sim 1\text{ km}^3$; rapat es $\rho \approx 0{,}917\text{ g/cm}^3$; massa target $\sim 1\text{ Gt}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $R = N_T \sigma \Phi$ untuk memperkirakan jumlah kejadian per tahun bagi volume $1\text{ km}^3$ (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi massa total satu kilometer kubik es ($\approx 9{,}17\times 10^{11}\text{ kg} = 0{,}917\text{ Gt}$).</p>
  <h4>Batas Cakupan</h4><p>Detail konstruksi modul DOM dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat interaksi lemah dengan kebutuhan volume raksasa es/air laut.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan detektor skala laboratorium beberapa ton cukup memetakan fluks difus PeV.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum Energi dan Era Multi-Pembawa Pesan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan neutrino TeV–PeV pada peta besar neutrino surya, supernova, atmosferik, dan kosmogenik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan sumber dominan neutrino dari orde MeV hingga EeV.</p>
  <h4>Poin bahasan</h4><p>Neutrino surya (MeV), SN1987A (puluhan MeV), atmosferik (GeV–TeV), astrofisika (TeV–PeV), dan GZK (EeV) (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks normalisasi per rasa IceCube 2013: $E^2\Phi_\nu(E) \approx 1{,}2\times 10^{-8}\text{ GeV cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kontribusi relatif fluks atmosferik ($\propto E^{-3.7}$) versus astrofisika ($\propto E^{-2}$) untuk menemukan energi perpotongan (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan rentang energi ketika sinyal ekstraterestrial mulai menonjol di atas latar atmosferik (sekitar $30\text{--}100\text{ TeV}$).</p>
  <h4>Batas Cakupan</h4><p>Osilasi neutrino surya dan reaktor dibahas mendalam pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Membuka diskusi mekanisme percepatan Fermi pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan neutrino kosmogenik GZK ($10^{18}\text{ eV}$) dengan sinyal PeV ($10^{15}\text{ eV}$) IceCube.</p>
  </details>
  <details>
  <summary><h3>D. Peran Pelengkap Belahan Langit Selatan dan Utara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sinergi geografis antara IceCube di Kutub Selatan dan ANTARES di Laut Mediterania.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa detektor di belahan utara unggul memantau Pusat Galaksi dengan latar muon rendah.</p>
  <h4>Poin bahasan</h4><p>Penyaringan Bumi sebagai perisai muon atmosferik untuk neutrino ke atas (up-going); medan pandang belahan langit (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintang IceCube $90^\circ\text{S}$; lintang ANTARES $42{,}8^\circ\text{N}$; kedalaman Mediterania $\approx 2{,}5\text{ km}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan sudut zenit $\theta > 90^\circ$ (up-going) ke koordinat deklinasi langit bagi kedua lokasi (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan mengapa Pusat Galaksi ($\delta \approx -29^\circ$) berada di bawah cakrawala sebagian besar waktu bagi ANTARES tetapi di atas cakrawala IceCube. Contoh angka: dari lintang $42{,}8^\circ\text{ LU}$ (ANTARES), Pusat Galaksi ($\delta \approx -29^\circ$) berada di bawah cakrawala sekitar $68\%$ waktu (ANTARES Collaboration, 2011).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proyek penerus KM3NeT/IceCube-Gen2 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mendasari perbandingan arsitektur kedua observatorium pada Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap IceCube tidak dapat mengamati langit selatan sama sekali; seleksi veto tetap memungkinkan pengamatan down-going.</p>
  </details>
  <details>
  <summary><h3>E. Sejarah Singkat dari Gagasan Markov hingga Pengamatan 2013</h3></summary>
  <p><strong>Catatan:</strong> Merangkum evolusi ide teleskop neutrino bawah air/es dari DUMAND, Baikal, AMANDA, ANTARES, hingga IceCube.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan tonggak utama eksperimental deteksi neutrino astrofisika energi tinggi.</p>
  <h4>Poin bahasan</h4><p>Gagasan Markov 1960; pembangunan AMANDA; penyelesaian ANTARES Mei 2008; penemuan 28 kejadian IceCube 2013 (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi dataset pionir IceCube 2013: $662\text{ hari}$ (28 kejadian, $30\text{--}1200\text{ TeV}$, signifikansi $4{,}1\sigma$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah kejadian teramati (28) terhadap ekspektasi latar atmosferik ($6{,}0\pm 3{,}4$ muon dan $4{,}6$ neutrino) (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung kelebihan kejadian (excess) di atas rata-rata latar total pada sampel 662 hari tersebut ($\approx 17{,}4$ kejadian).</p>
  <h4>Batas Cakupan</h4><p>Sejarah fisika neutrino reaktor dan penemuan awal tidak diulang.</p>
  <h4>Keterkaitan</h4><p>Menutup bab pengantar menuju fisika produksi neutrino di sumber kosmik pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim 28 kejadian pertama IceCube seluruhnya pasti berasal dari sumber ekstragalaktik tanpa mengurangkan fraksi latar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Mekanisme Percepatan Fermi dan Spektrum Sinar Kosmik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana partikel bermuatan dipercepat di guncangan astrofisika sehingga membentuk hukum pangkat yang diwariskan ke neutrino.</p>
  <details>
  <summary><h3>A. Percepatan Fermi Orde Pertama pada Gelombang Kejut</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan indeks spektral universal $E^{-2}$ dari percepatan difusif pada guncangan kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kenaikan energi rata-rata $\Delta E/E \propto \beta$ per lintasan bolak-balik guncangan.</p>
  <h4>Poin bahasan</h4><p>Rasio kompresi $r = 4$ untuk gas monoatomik non-relativistik; peluang lolos partikel di hilir guncangan (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks spektral $\gamma = 1 - \frac{\ln P}{\ln(1+\xi)} = \frac{r+2}{r-1}$; untuk $r=4$, $dN/dE \propto E^{-2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan keseimbangan kenaikan energi per siklus $\xi$ dan peluang bertahan $P$ untuk memperoleh hukum pangkat (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi bahwa rasio kompresi $r = 4$ menghasilkan indeks spektral $\gamma = 2{,}0$ dan $r = 3$ menghasilkan $\gamma = 2{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Percepatan Fermi orde kedua stokastik dalam awan magnet hanya dibahas singkat sebagai pembanding.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asumsi spektrum uji $E^{-2}$ pada analisis IceCube 2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira guncangan non-relativistik menghasilkan indeks energi positif atau tak bergantung rasio kompresi.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria Hillas dan Batas Energi Maksimum Sumber</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan energi maksimum proton yang dapat ditahan suatu sumber astrofisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan syarat $E_{\max} \approx \beta Z e B R$ untuk menilai kandidat sumber PeV.</p>
  <h4>Poin bahasan</h4><p>Ukuran daerah percepatan $R$ dan medan magnet $B$; perbandingan sisa supernova (SNR), AGN, dan GRB (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Hillas $E_{\max}/(10^{15}\text{ eV}) \approx \beta Z (B/\mu\text{G})(R/\text{pc})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot posisi kandidat sumber pada diagram $B$ versus $R$ lalu bandingkan terhadap garis konstan $E_{\max} = 10\text{ PeV}$ (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji sebuah AGN jet dengan $B = 1\text{ G}$ dan $R = 10^{-3}\text{ pc}$ ($\beta \approx 1$): $E_{\max} \approx 10^{18}\text{ eV} = 1\text{ EeV}$ (cukup untuk memproduksi neutrino PeV).</p>
  <h4>Batas Cakupan</h4><p>Kehilangan energi sinkrotron elektron dan proton ekstrem hanya diulas kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas energi proton induk ke energi maksimum neutrino (sekitar $5\%$ energi proton).</p>
  <h4>Kesalahan umum</h4><p>Mengira neutrino $1\text{ PeV}$ dapat lahir dari proton berenergi $1\text{ PeV}$ saja; rata-rata butuh proton sekitar $20\text{ PeV}$.</p>
  </details>
  <details>
  <summary><h3>C. Produksi Neutrino via Kanal Hadronik pp dan p-gamma</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan reaksi tumbukan proton-proton dan fotopion dalam menghasilkan pion bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan rantai peluruhan $\pi^\pm \to \mu^\pm + \nu_\mu$ diikuti $\mu^\pm \to e^\pm + \nu_e + \nu_\mu$ pada kedua kanal.</p>
  <h4>Poin bahasan</h4><p>Ambang energi fotoproduksi $\Delta(1232)$; rasio fluks rasa di sumber $(\nu_e : \nu_\mu : \nu_\tau) \approx (1 : 2 : 0)$ (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi energi rata-rata per neutrino dari proton: $E_\nu \approx E_p / 20$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah neutrino tiap rasa dari peluruhan satu $\pi^+$ ($\nu_e=1, \nu_\mu=2, \nu_\tau=0$) sebelum osilasi (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan energi ambang proton yang menumbuk foton UV berenergi $10\text{ eV}$ untuk membentuk resonansi $\Delta(1232)$ ($E_p \approx 3{,}2\times 10^{16}\text{ eV}$ untuk tumbukan rata-rata/tegak lurus ($\theta = 90^\circ$, $\langle 1-\cos\theta\rangle = 1$), atau ambang absolut <em>head-on</em> $E_p \approx 1{,}6\times 10^{16}\text{ eV}$).</p>
  <h4>Batas Cakupan</h4><p>Peran produksi meson pesona (charm) dan kaon hanya disebut ringkas.</p>
  <h4>Keterkaitan</h4><p>Dasar prediksi rasio rasa teramati di Bumi pada Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap produksi tau neutrino primer signifikan langsung dari peluruhan pion.</p>
  </details>
  <details>
  <summary><h3>D. Equipartisi Rasa di Bumi akibat Osilasi Jarak Kosmologis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa rasio $(1:2:0)$ di sumber berubah menjadi mendekati $(1:1:1)$ di detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memaknai perataan fase osilasi panjang sebagai campuran rasa seragam.</p>
  <h4>Poin bahasan</h4><p>Matriks pencampuran PMNS (ringkas); keterbatasan pemisahan rasa di detektor Cherenkov (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio standar di Bumi $\Phi_{\nu_e} : \Phi_{\nu_\mu} : \Phi_{\nu_\tau} \approx 1 : 1 : 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reratakan peluang osilasi jarak jauh $\bar{P}_{\alpha\beta} = \sum_i |U_{\alpha i}|^2 |U_{\beta i}|^2$ (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan mengapa perbandingan jumlah kejadian track terhadap shower menjadi uji sensitif rasio rasa ekstraterestrial. Contoh angka: dengan asumsi rasio $p\gamma$ ideal $K_\pi \approx 1/2$, foton $E_\gamma \approx 100\text{ TeV}$ bersanding dengan neutrino $E_\nu \approx 50\text{ TeV}$.</p>
  <h4>Batas Cakupan</h4><p>Derivasi lengkap matriks PMNS dan parameter sudut pencampuran dialihkan sepenuhnya ke Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori sumber dengan interpretasi sampel 7 track dan 21 shower IceCube 2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira detektor IceCube hanya peka terhadap neutrino muon karena trek muon paling mudah direkonstruksi.</p>
  </details>
  <details>
  <summary><h3>E. Korelasi Latar Sinar Gamma GeV-TeV (Fermi-LAT) dan Batas Waxman-Bahcall</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan produksi pion bermuatan ($\nu$) dengan pion netral ($\gamma$) dalam batas fluks terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung keterkaitan fluks neutrino difus terhadap batas sinar gamma ekstragalaktik Fermi-LAT.</p>
  <h4>Poin bahasan</h4><p>Batas Waxman-Bahcall $E^2\Phi \sim 10^{-8}\text{ GeV cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$; kaskade elektromagnetik dari $\pi^0 \to \gamma\gamma$ (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan energi $\pi^0$ ke gamma terhadap $\pi^\pm$ ke neutrino.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan normalisasi fluks neutrino IceCube terhadap batas atas sinar gamma difus Fermi-LAT untuk menguji apakah sumber bersifat transparan atau opak terhadap gamma (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa rasio fluks IceCube yang mendekati batas Waxman-Bahcall menandakan produksi hadronik yang sangat efisien. Contoh angka: pada ambang $E_\nu \approx 100\text{ TeV}$ dan $E^2\Phi \sim 10^{-8}\text{ GeV cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$, $\Phi(100\text{ TeV}) \sim 10^{-18}\text{ GeV}^{-1}\text{ cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan rinci populasi blazar tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup bab astrofisika sumber dan masuk ke latar atmosferik Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sumber neutrino PeV pasti selalu terang pada pita sinar gamma TeV tanpa menguji opsi sumber opak gamma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Latar Atmosferik: Muon dan Neutrino Konvensional serta Prompt</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dua musuh utama pencarian neutrino kosmik: muon atmosferik yang menembus ke bawah dan neutrino atmosferik.</p>
  <details>
  <summary><h3>A. Fluks Muon Atmosferik Menembus Kedalaman Es dan Laut</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan tingkat laju pemicuan muon atmosferik yang mendominasi data mentah IceCube dan ANTARES.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa laju muon atmosferik sekitar $10^6$ kali lebih besar dari laju neutrino atmosferik.</p>
  <h4>Poin bahasan</h4><p>Pengurangan laju terhadap kedalaman air ekivalen; sudut zenit down-going vs up-going (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman IceCube $1{,}45\text{--}2{,}45\text{ km}$ es; laju pemicuan muon $\sim 2{,}7\text{ kHz}$ di IceCube.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan ketebalan overburden es/air sebagai fungsi $\sec\theta$ untuk memprediksi laju muon datang (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung jarak lintasan miring muon yang datang dari sudut zenit $\theta = 60^\circ$ ke kedalaman vertikal $2{,}0\text{ km}$ ($4{,}0\text{ km}$).</p>
  <h4>Batas Cakupan</h4><p>Koreksi kelengkungan Bumi untuk sudut mendekati $90^\circ$ hanya disebut ringkas.</p>
  <h4>Keterkaitan</h4><p>Mendasari strategi penyaringan up-going dan lapisan veto pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedalaman $2\text{ km}$ es cukup menghentikan seluruh muon atmosferik.</p>
  </details>
  <details>
  <summary><h3>B. Neutrino Atmosferik Konvensional dari Pion dan Kaon</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan spektrum curam neutrino atmosferik ($\propto E^{-3.7}$) pada energi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan mengapa kompetisi antara peluruhan dan interaksi pion/kaon mempercuram spektrum sebesar satu pangkat.</p>
  <h4>Poin bahasan</h4><p>Energi kritis atmosferik $\varepsilon_\pi \approx 115\text{ GeV}$ dan $\varepsilon_K \approx 850\text{ GeV}$; dominasi kaon di atas $100\text{ GeV}$ (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum konvensional $\Phi_{\text{conv}} \propto E^{-3{,}7}$ pada $E \gg \varepsilon_K$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan panjang peluruhan relativistik $\gamma c\tau$ terhadap panjang interaksi atmosferik (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa rasio fluks neutrino atmosferik mendekati cakrawala ($\theta \approx 90^\circ$) lebih tinggi dibanding vertikal (efek penguatan $\sec\theta$). Contoh angka: energi kritis pion meningkat dari $\varepsilon_\pi \approx 115\text{ GeV}$ pada arah vertikal menjadi $\varepsilon_\pi/\cos 60^\circ \approx 230\text{ GeV}$ pada $\theta = 60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan transport kaskade Z-moment lengkap.</p>
  <h4>Keterkaitan</h4><p>Membantu memahami latar biru pada grafik spektrum IceCube 2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira spektrum neutrino atmosferik memiliki indeks sama ($E^{-2.7}$) dengan sinar kosmik primer.</p>
  </details>
  <details>
  <summary><h3>C. Neutrino Prompt dari Peluruhan Meson Pesona</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi komponen latar isotropik ber-spektrum keras yang berasal dari meson $D$ dan $\Lambda_c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa meson pesona langsung meluruh sebelum sempat berinteraksi di atmosfer.</p>
  <h4>Poin bahasan</h4><p>Umur hidup sangat singkat meson $D$ ($\sim 10^{-12}\text{ s}$); energi kritis $\varepsilon_D \sim 10^7\text{ GeV}$; spektrum $\propto E^{-2.7}$ (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio energi kritis $\varepsilon_D / \varepsilon_\pi \sim 10^5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan indeks spektral prompt ($E^{-2.7}$) terhadap konvensional ($E^{-3.7}$) dan sinyal astrofisika ($E^{-2}$) (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan ketidakpastian penampang lintang charm pada analisis batas atas latar IceCube 2013. Contoh angka: karena spektrum <em>prompt</em> ($\propto E^{-2{,}7}$) lebih keras dari konvensional ($\propto E^{-3{,}7}$), perpotongan fluks keduanya terjadi di kisaran $E_\nu \sim 100\text{ TeV}$.</p>
  <h4>Batas Cakupan</h4><p>Model QCD perturbasi orde lanjut tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen ketidakpastian sistematis penting di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tidak adanya ketergantungan sudut zenit pada neutrino prompt berarti sinyal pasti ekstraterestrial.</p>
  </details>
  <details>
  <summary><h3>D. Teknik Veto Diri Sendiri (Atmospheric Self-Veto)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan deteksi muon pengiring dari shower udara yang sama untuk menolak neutrino atmosferik down-going.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan prinsip penandaan lapisan luar detektor HESE pada IceCube.</p>
  <h4>Poin bahasan</h4><p>Pasangan neutrino-muon dari peluruhan pion yang sama; pemisahan interaksi di dalam volume fidusial (starting events) (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi veto terhadap muon atmosferik down-going; lapisan veto luar IceCube dan lapisan debu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika cahaya pertama muncul di batas luar atau lapisan debu, tolak kejadian sebagai kandidat muon tembus (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa metode veto diri membuka langit selatan bagi pencarian neutrino PeV di IceCube. Contoh angka: pada sudut zenit $\theta = 30^\circ$ dan energi $> 100\text{ TeV}$, probabilitas muon pengiring mencapai detektor melebihi $90\%$, sehingga veto diri sendiri menekan latar atmosferik secara tajam.</p>
  <h4>Batas Cakupan</h4><p>Parameterisasi numerik probabilitas lolos self-veto hanya dijelaskan konseptual.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada strategi seleksi HESE di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira neutrino ekstraterestrial selalu membawa muon pengiring dari atmosfer Bumi.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Latar Optik Biokimia Laut versus Es Dalam</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan gangguan cahaya alami pada ANTARES ($^{40}\text{K}$ dan bioluminesensi) terhadap derau PMT gelap pada es Kutub Selatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber derau foton utama pada kedua jenis observatorium.</p>
  <h4>Poin bahasan</h4><p>Peluruhan beta $^{40}\text{K}$ di air laut; kilatan bioluminesensi; derau gelap rendah di es dingin $-30^\circ\text{C}$ (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju derau dasar ANTARES $\sim 60\text{ kHz}$ per PMT 10 inci akibat $^{40}\text{K}$; IceCube $\sim 0{,}5\text{ kHz}$ per DOM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan ambang koinsidensi lokal pada ANTARES terhadap IceCube untuk menekan pemicuan palsu (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung rasio laju derau tunggal ANTARES terhadap IceCube ($\sim 120$ kali lebih tinggi).</p>
  <h4>Batas Cakupan</h4><p>Komposisi garam laut lokal Mediterania tidak dirinci kimiawi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan pemicuan dan kalibrasi waktu pada Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju derau $^{40}\text{K}$ hanya muncul di permukaan laut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Interaksi Neutrino Energi Tinggi dan Atenuasi Bumi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan fisika interaksi neutrino-nukleon pada energi TeV–PeV, produksi lepton sekunder, resonansi Glashow, dan penyerapan oleh Bumi.</p>
  <details>
  <summary><h3>A. Arus Bermuatan (CC) dan Arus Netral (NC)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan saluran interaksi penghasil lepton bermuatan dari saluran penghasil shower hadronik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan reaksi CC ($\nu_\ell + N \to \ell + X$) dan NC ($\nu_\ell + N \to \nu_\ell + X$) beserta fraksi energi tak terlihat.</p>
  <h4>Poin bahasan</h4><p>Distribusi inelastisitas Bjorken $y$; energi hilang akibat neutrino lolos pada interaksi NC (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi tampak $E_{\text{dep}} \approx E_\nu$ untuk $\nu_e$-CC, dan $E_{\text{dep}} < E_\nu$ untuk NC atau $\nu_\mu$-CC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung distribusi fraksi energi yang ditransfer ke kaskade hadronik $y E_\nu$ (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk interaksi NC dengan $y = 0{,}3$ dari neutrino $100\text{ TeV}$, tentukan energi yang terdepositkan ($30\text{ TeV}$) dan energi hilang ($70\text{ TeV}$).</p>
  <h4>Batas Cakupan</h4><p>Evolusi fungsi distribusi parton (PDF) DGLAP hanya disebut ringkas.</p>
  <h4>Keterkaitan</h4><p>Mendasari pembedaan energi tampak versus energi neutrino sebenarnya pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan energi terdepositkan $E_{\text{dep}}$ dengan energi neutrino primer $E_\nu$ untuk semua jenis kejadian.</p>
  </details>
  <details>
  <summary><h3>B. Penampang Lintang Neutrino-Nukleon di Rezim TeV-PeV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pelambatan pertumbuhan $\sigma_{\nu N}$ akibat propagator boson $W/Z$ bermassa besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan transisi dari $\sigma \propto E_\nu$ menuju pertumbuhan lambat $\sigma \propto E_\nu^{0{,}36}$ di atas beberapa TeV.</p>
  <h4>Poin bahasan</h4><p>Peran massa propagator $M_W = 80{,}38\text{ GeV}$; besar penampang lintang $\sigma_{\text{CC}}(1\text{ PeV}) \approx 6{,}7\times 10^{-34}\text{ cm}^2$ (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang interaksi $L_{\text{int}} = 1/(N_A \sigma_{\nu N})$ ($\text{g/cm}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $L_{\text{int}}$ pada $1\text{ PeV}$ dan bandingkan dengan ketebalan Bumi (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi pada $E_\nu = 1\text{ PeV}$ ($\sigma_{\text{CC}} \approx 6{,}7\times 10^{-34}\text{ cm}^2$): $L_{\text{int}} \approx 2{,}48\times 10^9\text{ g/cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Ekstrapolasi ultra-tinggi di atas $10^{18}\text{ eV}$ tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan dalam perhitungan atenuasi Bumi Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan skala linier $\sigma \propto E$ hingga energi PeV yang membesarkan laju interaksi berlebihan.</p>
  </details>
  <details>
  <summary><h3>C. Atenuasi Neutrino Melewati Diameter Bumi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang kelolosan neutrino up-going melintasi inti dan mantel Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan $P_{\text{lolos}} = \exp(-X(\theta)/L_{\text{int}})$ untuk menilai efek bayangan Bumi.</p>
  <h4>Poin bahasan</h4><p>Kedalaman kolom rata-rata diameter Bumi $\approx 7{,}02\times 10^9\text{ g/cm}^2$; sifat opak Bumi di atas $\sim 100\text{ TeV}$ (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio diameter Bumi terhadap $L_{\text{int}}(1\text{ PeV})$: $7{,}02/2{,}48 \approx 2{,}83$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor atenuasi $\exp(-2{,}83) \approx 0{,}059$ bagi neutrino yang menembus tepat melalui pusat Bumi pada $1\text{ PeV}$ (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa kejadian PeV paling banyak datang dari dekat cakrawala atau belahan atas (down-going), bukan vertikal dari bawah. Contoh angka: pada $E_\nu = 1\text{ PeV}$, peluang lolos melewati diameter Bumi vertikal ($X/L_{\text{int}} = 2{,}83$) hanya $P_{\text{lolos}} = e^{-2{,}83} \approx 5{,}9\%$, sedangkan pada arah cakrawala ($X/L_{\text{int}} \ll 1$) mendekati $100\%$.</p>
  <h4>Batas Cakupan</h4><p>Profil kepadatan radial PREM rinci hanya disebutkan sebagai rujukan model.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan bentuk kurva distribusi sudut zenit sampel IceCube 2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Bumi tetap transparan terhadap neutrino pada seluruh energi tinggi tanpa batas.</p>
  </details>
  <details>
  <summary><h3>D. Resonansi Glashow pada Energi 6,32 PeV</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi resonansi produksi boson $W^-$ oleh tumbukan antineutrino elektron dengan elektron atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $E_\nu = M_W^2/(2m_e) = 6{,}32\text{ PeV}$ dan menjelaskan lonjakan area efektif.</p>
  <h4>Poin bahasan</h4><p>Reaksi $\bar{\nu}_e + e^- \to W^- \to \text{hadron / lepton}$; diskriminator antara $\nu_e$ dan $\bar{\nu}_e$ astrofisika (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>$M_W = 80{,}377\text{ GeV}$; $m_e = 0{,}511\text{ MeV}$; energi resonansi $E_{\text{Glashow}} = 6{,}32\text{ PeV}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan energi pusat massa $s = 2m_e E_\nu = M_W^2$ lalu selesaikan untuk $E_\nu$ (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan puncak area efektif $\bar{\nu}_e$ pada $6{,}32\text{ PeV}$ terhadap reaksi $\nu_e$-CC non-resonan. Contoh angka: pada puncak resonansi Glashow ($E_\nu = 6{,}32\text{ PeV}$), penampang lintang $\bar{\nu}_e + e^- \to W^-$ melonjak sekitar $200\text{–}300\times$ lebih besar dibanding interaksi $\nu_e$-CC non-resonan di energi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pelebaran resonansi akibat gerak Fermi elektron terikat tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Pengingat khas pada fisika energi ekstrem di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira resonansi Glashow terjadi pada neutrino elektron $\nu_e$ biasa alih-alih antineutrino $\bar{\nu}_e$.</p>
  </details>
  <details>
  <summary><h3>E. Jangkauan Muon dan Panjang Peluruhan Tau di Dalam Es</h3></summary>
  <p><strong>Catatan:</strong> Menghitung skala geometris lintasan kedua lepton bermuatan berat di medium detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jangkauan muon energi tinggi dan panjang peluruhan lepton tau relativistik.</p>
  <h4>Poin bahasan</h4><p>Kehilangan energi muon ionisasi ($a$) dan radiatif ($bE$); energi kritis $E_c = a/b \approx 538\text{ GeV}$; panjang peluruhan tau $\gamma c\tau_\tau$ (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>$c\tau_\tau = 87{,}03\,\mu\text{m}$; $m_\tau = 1{,}777\text{ GeV}$; pada es: $R(1\text{ TeV}) = 2{,}94\text{ km}$, $R(10\text{ TeV}) = 8{,}32\text{ km}$, $R(100\text{ TeV}) = 14{,}62\text{ km}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $R = \frac{1}{b\rho}\ln(1 + E_\mu/E_c)$ untuk muon dan $L_\tau = (E_\tau/m_\tau)c\tau_\tau$ untuk tau (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung panjang peluruhan tau pada $1\text{ PeV}$ ($49{,}0\text{ m}$), $2\text{ PeV}$ ($98{,}0\text{ m}$), dan $10\text{ PeV}$ ($489{,}8\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Fluktuasi stokastik bremsstrahlung muon dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mendasari pembedaan topologi double-bang tau dari track muon dan shower di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang peluruhan tau tetap mikroskopis pada energi PeV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Arsitektur Observatorium IceCube di Kutub Selatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tata letak geometris, instrumen DOM, dan pemanfaatan es dalam Kutub Selatan pada observatorium IceCube.</p>
  <details>
  <summary><h3>A. Geometri Larik 86 String dan 5.160 Modul DOM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dimensi kisi heksagonal IceCube serta peran sub-larik rapat DeepCore.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan jarak antar-string, jarak vertikal DOM, serta volume instrumen $1\text{ km}^3$.</p>
  <h4>Poin bahasan</h4><p>86 string vertikal sepanjang kedalaman $1450\text{--}2450\text{ m}$; 60 DOM/string; jarak kisi standar $125\text{ m}$ (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Total $5.160$ DOM; jarak vertikal $17\text{ m}$; sub-larik DeepCore menurunkan ambang energi ke $\sim 10\text{ GeV}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perkiraan volume silinder instrumen dari tinggi $1\text{ km}$ dan jari-jari kisi $\sim 0{,}56\text{ km}$ (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan kerapatan DOM DeepCore terhadap kisi utama untuk menjelaskan mengapa ambang energi turun. Contoh angka: $86$ tali $\times 60$ DOM menghasilkan $5.160$ DOM dengan jarak vertikal $17\text{ m}$ ($17\times 59 = 1.003\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Rencana peningkatan IceCube-Gen2 tidak dibahas detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap arsitektur ANTARES Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua 86 string IceCube memiliki jarak identik tanpa memperhitungkan 8 string padat DeepCore.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Digital Optical Module (DOM)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan komponen tabung fotomultiplier (PMT) 10 inci dan elektronika digitalisasi di dalam bola kaca bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi papan digitalisasi ATWD/fADC dan perlindungan tekanan es.</p>
  <h4>Poin bahasan</h4><p>Bola kaca borosilikat tahan tekanan tinggi; PMT Hamamatsu R7081-02; digitalisasi gelombang lokal sebelum dikirim ke permukaan (Aartsen et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi waktu intrinsik DOM sekitar $2\text{ ns}$; kecepatan pengambilan sampel ATWD $300\text{ MSPS}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri jalur sinyal dari fotokatoda PMT hingga paket stempel waktu digital di IceCube Lab (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan keuntungan digitalisasi langsung di dalam DOM dibandingkan transmisi pulsa analog lewat kabel $2{,}5\text{ km}$. Contoh angka: papan ATWD pada laju $300\text{ MSPS}$ selama jendela $426\text{ ns}$ merekam $\approx 128$ sampel bentuk gelombang (Aartsen et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Detail rangkaian ASIC internal ATWD berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perangkat keras detektor ke kalibrasi waktu Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyebut PMT di dalam DOM bekerja pada tegangan rendah tanpa perlindungan sangkar Faraday/mu-metal terhadap medan magnet Bumi.</p>
  </details>
  <details>
  <summary><h3>C. Optika Es Dalam: Absorpsi, Hamburan, dan Lapisan Debu</h3></summary>
  <p><strong>Catatan:</strong> Mengarakterisasi perubahan kejernihan es Kutub Selatan terhadap kedalaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan dampak lapisan debu vulkanik pada kedalaman $\sim 2000\text{ m}$ terhadap rekonstruksi arah.</p>
  <h4>Poin bahasan</h4><p>Panjang serap ($\sim 100\text{ m}$) versus panjang hamburan efektif ($\sim 20\text{--}50\text{ m}$); penurunan transparansi drastis di dust layer (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks bias es $n = 1{,}31$; sudut Cherenkov $\theta_C = 40{,}24^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Frank-Tamm untuk memverifikasi keluaran foton Cherenkov di es pada $300\text{--}600\text{ nm}$ (sekitar $318{,}9\text{ foton/cm}$ (dirinci di Bab 7.B)) (Knoll, 2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa lapisan debu diperlakukan sebagai bagian batas volume veto pada seleksi HESE 2013. Contoh angka: pada jarak $d = 50\text{ m}$, es bersih ($L_{\text{abs}} = 100\text{ m}$) meneruskan $e^{-50/100} = 60{,}7\%$ foton, sedangkan lapisan debu ($L_{\text{abs}} = 25\text{ m}$) hanya meneruskan $e^{-50/25} = 13{,}5\%$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan anisotropi hamburan sejajar arah aliran gletser hanya disebut ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembeda optis utama terhadap air laut Mediterania pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap es Kutub Selatan bersifat homogen sempurna dari permukaan hingga dasar batuan.</p>
  </details>
  <details>
  <summary><h3>D. Detektor Permukaan IceTop sebagai Veto Sinar Kosmik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sinergi antara tangki Cherenkov permukaan IceTop dan larik bawah es IceCube.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan bagaimana koinsidensi IceTop-IceCube menandai shower udara berenergi tinggi.</p>
  <h4>Poin bahasan</h4><p>81 stasiun ganda tangki es di permukaan; penandaan muon berenergi $> 100\text{ TeV}$ (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Geometri stasiun IceTop mengikuti tata letak kepala string IceCube.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan arah lintasan rekonstruksi bawah es dengan titik jatuh shower pada tangki permukaan IceTop (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan bagaimana ketidakadaan sinyal di IceTop memperkuat status kejadian down-going sebagai kandidat neutrino. Contoh angka: pada laju $2{,}7\text{ kHz}$ selama $1\text{ s}$, pemicu SMT-8 menyaring koinsidensi lokal dalam jendela $1\,\mu\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis komposisi sinar kosmik murni IceTop dibahas pada Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 10 dan Buku 11 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Mengira IceTop dapat mendeteksi interaksi neutrino up-going secara langsung.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Ledakan Cahaya (LED Flasher) dan Posisi Geometri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemetaan sifat es dan verifikasi posisi DOM menggunakan sumber cahaya internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prosedur kalibrasi flasher LED dan sinkronisasi jam GPS permukaan.</p>
  <h4>Poin bahasan</h4><p>12 LED pada setiap papan flasher DOM; ketepatan posisi $< 1\text{ m}$ dan waktu $< 2\text{ ns}$ (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Stempel waktu absolut terhubung GPS pada laboratorium permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tembakkan pulsa LED diketahui waktu pancarnya dari satu string, lalu ukur distribusi waktu tiba di string tetangga untuk mengestimasi panjang hamburan dan serap (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung jarak maksimum yang ditempuh cahaya dalam $2\text{ ns}$ di dalam es ($\Delta s = ct/n \approx 0{,}46\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Algoritma inversi optik es penuh tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Dasar akurasi rekonstruksi sudut sub-derajat di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kalibrasi pabrik PMT di permukaan tetap tidak berubah tanpa uji in-situ setelah pembekuan es.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Arsitektur Teleskop Bawah Laut ANTARES di Mediterania</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rancangan teleskop bawah laut ANTARES yang berlokasi di lepas pantai Toulon, Prancis, sebagai pionir astronomi neutrino belahan utara.</p>
  <details>
  <summary><h3>A. Tata Letak 12 Tali (Lines) dan 885 Modul Optik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur mekanis tali lentur bawah laut ANTARES pada kedalaman $2{,}5\text{ km}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan jumlah tali, lantai detektor, dan dimensi volume terinstrumen.</p>
  <h4>Poin bahasan</h4><p>12 tali berlabuh di dasar laut dengan pelampung atas; 25 lantai per tali; 3 OMs per lantai menghadap $45^\circ$ ke bawah (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Total 885 OM; jarak antar-tali $60\text{--}75\text{ m}$; jarak antar-lantai $14{,}5\text{ m}$; selesai Mei 2008.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan volume efektif ANTARES ($\sim 0{,}01\text{--}0{,}02\text{ km}^3$) terhadap IceCube ($1\text{ km}^3$) (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan alasan modul optik ANTARES diarahkan miring $45^\circ$ ke bawah. Contoh angka: $12$ baris $\times 25$ lantai $\times 3$ PMT $\approx 900$ PMT (aktual terpasang $885$ OM; ANTARES Collaboration, 2011).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain tali string KM3NeT yang lebih baru.</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung terhadap arsitektur statis es IceCube Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tali ANTARES bersifat kaku tak bergerak seperti lubang bor es IceCube.</p>
  </details>
  <details>
  <summary><h3>B. Modul Optik ANTARES dan Arah Orientasi PMT</h3></summary>
  <p><strong>Catatan:</strong> Mengulas perlindungan tekanan bawah laut serta pembacaan sinyal fotomultiplier 10 inci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan pembacaan analog-sentral (ARS) terhadap digitalisasi dalam bola IceCube.</p>
  <h4>Poin bahasan</h4><p>PMT menghadap ke bawah untuk memaksimalkan sensitivitas neutrino up-going dan mengurangi biofouling endapan (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan hidrostatik kedalaman $2{,}5\text{ km}$ sekitar $250\text{ atm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tekanan hidrostatik $P = \rho_{\text{laut}} g h$ pada kedalaman $2475\text{ m}$ ($\approx 250\text{ bar}$) (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan mengapa endapan biologi dan sedimen lebih banyak mengotori bagian atas bola kaca. Contoh angka: pada laju derau $^{40}\text{K} \sim 60\text{ kHz}$ per OM, $885$ OM menghasilkan $\sim 5{,}3\times 10^7$ pulsa acak per detik.</p>
  <h4>Batas Cakupan</h4><p>Detail skema elektronik ARS tidak diperluas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan perangkat keras dengan DOM Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan orientasi menghadap bawah membuat ANTARES buta sama sekali terhadap foton dari kejadian horizontal.</p>
  </details>
  <details>
  <summary><h3>C. Optika Air Laut Dalam: Hamburan Rendah dan Resolusi Sudut Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kualitas optis air laut Mediterania terhadap es Kutub Selatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan mengapa hamburan rendah air laut menghasilkan resolusi sudut muon yang sangat tajam.</p>
  <h4>Poin bahasan</h4><p>Indeks bias $n = 1{,}34$; sudut Cherenkov $\theta_C = 41{,}73^\circ$; panjang serap $\sim 60\text{ m}$; panjang hamburan sangat panjang ($> 200\text{ m}$) (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran Frank-Tamm di air laut ($300\text{--}600\text{ nm}$): sekitar $338{,}6\text{ foton/cm}$ (dirinci di Bab 7.B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sudut Cherenkov dan keluaran foton air laut ($41{,}73^\circ$, $338{,}6/\text{cm}$) terhadap es ($40{,}24^\circ$, $318{,}9/\text{cm}$) (Knoll, 2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan bagaimana hamburan rendah meminimalkan keterlambatan foton sehingga meningkatkan akurasi fit arah muon (mencapai $<0{,}4^\circ$ di atas $10\text{ TeV}$).</p>
  <h4>Batas Cakupan</h4><p>Variasi salinitas dan suhu musiman hanya disebut ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan komplementer ANTARES pada pencarian sumber titik galaksi.</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang serap lebih pendek di air laut otomatis membuat resolusi sudut lebih buruk daripada di es.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Posisi Akustik dan Kompas Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi goyangan arus laut Mediterania agar geometri relatif setiap OM selalu diketahui presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara triangulasi akustik memantau posisi tali secara kontinu.</p>
  <h4>Poin bahasan</h4><p>Transponder akustik dasar laut; hidrofon di sepanjang tali; kompas dan tiltmeter internal (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketepatan posisi real-time sekitar $10\text{--}20\text{ cm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah selang waktu tempuh gelombang akustik (laju suara $\approx 1500\text{ m/s}$) menjadi jarak triangulasi setiap OM (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung pergeseran waktu tiba cahaya apabila sebuah OM bergeser $15\text{ cm}$ ($\Delta t \approx 0{,}67\text{ ns}$).</p>
  <h4>Batas Cakupan</h4><p>Teori dinamika arus laut lokal tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung sebelum kalibrasi waktu Subbab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira posisi tali ANTARES hanya diukur sekali saat pemasangan Mei 2008.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Peringatan Multi-Pembawa Pesan (TAToO) ANTARES</h3></summary>
  <p><strong>Catatan:</strong> Mengulas peran ANTARES dalam mengirim peringatan waktu nyata ke teleskop optik dan sinar-X global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme pemicuan peringatan cepat dalam hitungan detik.</p>
  <h4>Poin bahasan</h4><p>Seleksi kejadian muon tunggal energi tinggi atau ganda (doublet) dalam jendela waktu pendek; pengiriman koordinat langit ke teleskop robotik (Ageron et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi pemrosesan dan pengiriman peringatan sekitar beberapa detik hingga puluhan detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang kriteria seleksi peringatan berbasis energi minimum, kualitas fit arah, dan laju alarm palsu tahunan (Ageron et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan mengapa batas laju alarm palsu yang sangat rendah ($< 0{,}4^\circ$) penting bagi tindak lanjut teleskop optik. Contoh angka: sistem peringatan waktu-nyata TAToO menjaga laju alarm palsu pada kisaran $< 1\text{–}25\text{ peringatan/tahun}$ dengan ketepatan sudut $< 0{,}4^\circ$ (Ageron et al., 2012).</p>
  <h4>Batas Cakupan</h4><p>Daftar rinci seluruh jaringan teleskop mitra global tidak dipaparkan penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem alert ANTARES ke analisis multi-pembawa pesan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap kejadian up-going ANTARES otomatis langsung memicu pemotretan teleskop optik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Radiasi Cherenkov dalam Medium Es dan Air Laut</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan fisika emisi Cherenkov dari lepton sekunder bermuatan serta propagasi foton hingga mencapai PMT.</p>
  <details>
  <summary><h3>A. Syarat Ambang Cherenkov dan Sudut Kerucut</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi kecepatan partikel $\beta > 1/n$ dan sudut emisi $\cos\theta_C = 1/(\beta n)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi ambang elektron dan muon dalam es dan air laut.</p>
  <h4>Poin bahasan</h4><p>Analogi gelombang kejut akustik; bentuk muka gelombang kerucut cahaya biru-UV (Knoll, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Es ($n=1{,}31$): $\theta_C = 40{,}24^\circ$; air laut ($n=1{,}34$): $\theta_C = 41{,}73^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan $\beta_{\min} = 1/n$, lalu hitung $\gamma_{\min} = 1/\sqrt{1-1/n^2}$ dan $E_{\text{kin}} = (\gamma-1)mc^2$ (Knoll, 2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan energi kinetik ambang elektron ($\sim 0{,}28\text{ MeV}$) dan muon ($\sim 57{,}9\text{ MeV}$) di dalam es.</p>
  <h4>Batas Cakupan</h4><p>Dispersi panjang gelombang $n(\lambda)$ dibahas ringkas pada Subbab 7.B.</p>
  <h4>Keterkaitan</h4><p>Mendasari penentuan arah lintasan dari waktu tiba kerucut cahaya pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut Cherenkov bergantung pada energi partikel meski $\beta \approx 1$ sudah tercapai.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Frank-Tamm dan Keluaran Foton per Sentimeter</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah foton Cherenkov per satuan panjang lintasan dalam pita kepekaan PMT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi integral Frank-Tamm pada rentang $300\text{--}600\text{ nm}$.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan $1/\lambda^2$ yang menyebabkan dominasi cahaya biru-ungu; konversi $\alpha \approx 1/137$ (Knoll, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\beta=1$, $300\text{--}600\text{ nm}$: $318{,}9\text{ foton/cm}$ (es) dan $338{,}6\text{ foton/cm}$ (air laut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan $\frac{d^2N}{dx\,d\lambda} = \frac{2\pi\alpha}{\lambda^2}(1 - \frac{1}{\beta^2 n^2})$ dari $\lambda_1$ ke $\lambda_2$ (Knoll, 2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi bahwa rasio keluaran air laut terhadap es ($338{,}6 / 318{,}9 \approx 1{,}062$) sesuai dengan rasio $(1-1/1{,}34^2)/(1-1/1{,}31^2)$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi kuantum pada emisi sangat jauh di bawah UV tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan efisiensi kuantum deteksi fotoelektron.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang gelombang rata-rata alih-alih mengintegrasikan $1/\lambda^2$.</p>
  </details>
  <details>
  <summary><h3>C. Emisi dari Kaskade Elektromagnetik dan Hadronik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung cahaya Cherenkov total dari ribuan partikel sekunder bermuatan di dalam shower.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa cahaya kaskade hadronik sedikit lebih redup dibanding kaskade elektromagnetik berenergi sama.</p>
  <h4>Poin bahasan</h4><p>Total track length bermuatan; fraksi energi tak terlihat partikel netral ($\pi^0$ vs $\pi^\pm$, neutron) (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Kaskade EM $10\text{ TeV}$ menghasilkan cahaya setara muon dengan total panjang lintasan bermuatan $\sim 50\text{ km}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor $f_{\text{had}}(E)$ untuk mengonversi energi tampak hadronik ke setara elektromagnetik (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa rasio $E_{\text{had}}/E_{\text{EM}}$ meningkat secara perlahan seiring energi dari $10\text{ GeV}$ menuju $1\text{ PeV}$. Contoh angka: kaskade hadronik berenergi $100\text{ TeV}$ dengan fraksi cahaya relatif $f_{\text{had}} \approx 0{,}88$ menghasilkan energi tampak setara elektromagnetik $E_{\text{EM,eq}} \approx 88\text{ TeV}$.</p>
  <h4>Batas Cakupan</h4><p>Model parameterisasi Gaisser-Hillas rinci berada pada Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kalibrasi energi shower di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan profil sudut cahaya shower (hampir bulat/melebar) dengan garis lurus trek muon.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Kelompok Cahaya dan Dispersi Medium</h3></summary>
  <p><strong>Catatan:</strong> Memperhitungkan perbedaan antara indeks bias fase $n_p$ dan indeks bias kelompok $n_g$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu tiba foton presisi dari sumber ke OM memakai kecepatan kelompok.</p>
  <h4>Poin bahasan</h4><p>Hubungan $v_g = c/n_g$; pergeseran beberapa nanodetik pada jarak $100\text{ m}$ (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>$n_g = n_p - \lambda\,dn_p/d\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu tempuh cahaya $100\text{ m}$ menggunakan $n_p$ versus $n_g$ (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung selisih waktu tiba jika $\Delta n = n_g - n_p = 0{,}02$ pada jarak $100\text{ m}$ ($\Delta t \approx 6{,}7\text{ ns}$).</p>
  <h4>Batas Cakupan</h4><p>Detail spektrum refraksi es suhu $-30^\circ\text{C}$ tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Krusial bagi pencocokan waktu tiba nanodetik pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai $c/n_p$ langsung saat menghitung residual waktu presisi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Kuantum PMT dan Faktor Penerimaan Optik</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi jumlah foton Cherenkov datang menjadi jumlah fotoelektron (p.e.) terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung probabilitas deteksi foton tunggal dari respons sudut dan efisiensi kuantum.</p>
  <h4>Poin bahasan</h4><p>Efisiensi kuantum puncak fotokatoda bialkali ($\sim 25\text{--}35\%$ di $400\text{ nm}$); transmisi bola kaca dan gel optik (Knoll, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas total $P_{\text{det}} = T_{\text{kaca}} \cdot T_{\text{gel}} \cdot \text{QE}(\lambda) \cdot \text{CE}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan keluaran Frank-Tamm dengan spektrum transmisi dan QE lalu integrasikan (Knoll, 2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 20 foton tiba di permukaan kaca dengan efisiensi gabungan $18\%$, hitung rata-rata fotoelektron ($3{,}6\text{ p.e.}$) dan peluang tidak terdeteksi ($e^{-3{,}6} \approx 2{,}7\%$).</p>
  <h4>Batas Cakupan</h4><p>Variasi penguatan (gain) antar-PMT diatasi lewat kalibrasi Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan emisi cahaya Bab 7 ke pembentukan sinyal pemicu Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan statistik Poisson saat jumlah fotoelektron sangat kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemicuan (Triggering), Akuisisi Data, dan Kalibrasi Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana observatorium menyaring kilatan Cherenkov nyata dari jutaan hit derau acak per detik dan menjaga ketepatan waktu nanodetik.</p>
  <details>
  <summary><h3>A. Strategi Pemicuan Koinsidensi Lokal dan Klaster</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pemicuan HLC pada IceCube dan L1/L2 pada ANTARES.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju kebetulan acak dua PMT dalam jendela waktu $\Delta t$.</p>
  <h4>Poin bahasan</h4><p>Koinsidensi dua DOM bertetangga (IceCube) atau 2 PMT dalam satu lantai (ANTARES); pemicu mayoritas SMT-8 (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kebetulan acak $R_{\text{acak}} = 2 R_1 R_2 \Delta t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju koinsidensi palsu dari derau $^{40}\text{K}$ ANTARES ($60\text{ kHz}$ dalam jendela $20\text{ ns}$) (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi $R_{\text{acak}} = 2 (6\times 10^4)^2 (2\times 10^{-8}) = 144\text{ Hz}$ per pasangan PMT.</p>
  <h4>Batas Cakupan</h4><p>Filter perangkat lunak lanjutan di pusat data darat dibahas ringkas.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak langsung laju derau Bab 3.E pada desain elektronika.</p>
  <h4>Kesalahan umum</h4><p>Memakai jendela waktu terlalu sempit yang membuang foton terhambur di es.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Waktu Nanodetik dengan Beacon Optik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kesinkronan jam internal seluruh modul detektor hingga di bawah beberapa nanodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan penggunaan LED flasher (IceCube) dan Optical Beacon (ANTARES).</p>
  <h4>Poin bahasan</h4><p>Pengukuran offset jam per saluran; koreksi penundaan kabel dan waktu transit PMT (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Target presisi relatif waktu antar-modul: $\le 1\text{--}2\text{ ns}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu tiba terukur terhadap waktu geometris jarak lurus sumber-penerima di air laut untuk mengekstrak offset saluran (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung galat arah sudut yang ditimbulkan oleh kesalahan offset waktu $2\text{ ns}$ pada baseline $100\text{ m}$ ($\Delta\theta \approx 0{,}26^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Sistem distribusi clock optik perangkat keras tidak diuraikan skematis.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas atas resolusi sudut rekonstruksi track di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih panjang kabel listrik dan optik dapat diabaikan tanpa koreksi.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi Muatan dan Respons Fotoelektron Tunggal (SPE)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah keluaran digital ADC menjadi satuan fotoelektron (p.e.) terkalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak gain PMT dari puncak fotoelektron tunggal (SPE).</p>
  <h4>Poin bahasan</h4><p>Spektrum pulsa gelap SPE; pemantauan saturasi digitalisasi untuk kejadian PeV sangat terang (Knoll, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan tipikal PMT $G \sim 10^7$; muatan $1\text{ p.e.} \approx 1{,}6\text{ pC}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fit distribusi muatan pulsa lemah dengan jumlah Gaussian dan eksponensial untuk membaca rata-rata $1\text{ p.e.}$ (Knoll, 2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kejadian PeV menghasilkan $10^5\text{ p.e.}$ pada seluruh array, hitung total muatan terintegrasi seluruh PMT ($0{,}16\,\mu\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Koreksi after-pulse PMT hanya disebut ringkas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi rekonstruksi energi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan saturasi dinode PMT dekat titik interaksi shower PeV.</p>
  </details>
  <details>
  <summary><h3>D. Konsep All-Data-to-Shore dan Filter Daring</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi bandwidth sistem akuisisi data real-time ANTARES dan IceCube.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan memindahkan keputusan filter akhir ke komputer darat.</p>
  <h4>Poin bahasan</h4><p>Pengiriman seluruh hit di atas ambang $0{,}3\text{ p.e.}$ di ANTARES; penyimpanan tautan satelit terbatas di Kutub Selatan (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju data mentah ANTARES beberapa Gb/s via serat optik ke darat; kuota satelit Kutub Selatan $\sim 100\text{ GB/hari}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kendala infrastruktur kabel pantai Mediterania terhadap jaringan satelit Kutub Selatan (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung rasio kompresi data yang diperlukan oleh filter daring IceCube untuk memenuhi kuota harian. (Jawaban: laju data mentah pemicuan $\sim 1\text{ TB/hari}$ menuju kuota satelit $\sim 100\text{ GB/hari}$ memberi rasio kompresi $\sim 10:1$.)</p>
  <h4>Batas Cakupan</h4><p>Detail protokol jaringan TCP/IP bawah laut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perangkat keras ke seleksi kejadian Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh data mentah IceCube dapat langsung dikirim penuh melalui satelit tanpa penyaringan.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Kualitas Data dan Waktu Hidup (Livetime)</h3></summary>
  <p><strong>Catatan:</strong> Menyaring periode gangguan cuaca, kalibrasi, atau bioluminesensi ekstrem dari analisis sains.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan daftar run baik (good run list) dan menghitung efisiensi livetime.</p>
  <h4>Poin bahasan</h4><p>Pemantauan laju hit anomali, stabilitas tegangan tinggi PMT, dan lonjakan arus laut (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi livetime tipikal IceCube $> 99\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan total durasi gangguan dan kalibrasi dari waktu kalender pengamatan untuk menentukan livetime efektif analisis (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan fraksi efisiensi apabila 662 hari livetime dikumpulkan selama 2 tahun kalender ($730$ hari) ($90{,}7\%$).</p>
  <h4>Batas Cakupan</h4><p>Protokol pemeliharaan fisik stasiun kutub tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyebut langsung perhitungan fluks dan sensitivitas Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai waktu kalender mentah sebagai pengganti livetime efektif saat menghitung batas atas fluks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Strategi Seleksi Kejadian dan Pemisahan Sinyal Kosmik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum cara memisahkan segelintir sinyal neutrino ekstraterestrial dari jutaan muon atmosferik lewat penyaringan berlapis.</p>
  <details>
  <summary><h3>A. Metode Klasik Neutrino Up-Going (Track Selection)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan Bumi sebagai perisai penuh untuk memilih trek muon yang naik dari bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahaya muon down-going yang salah direkonstruksi sebagai up-going.</p>
  <h4>Poin bahasan</h4><p>Potongan sudut zenit $\theta > 90^\circ$ (atau $>85^\circ$); syarat kualitas fit log-likelihood; penolakan salah rekonstruksi (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontaminasi salah rekonstruksi harus ditekan hingga $< 10^{-6}$ dari laju muon masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio likelihood arah naik versus arah turun dan uji apakah hit tersebar merata sepanjang trek (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa dua muon atmosferik bersamaan (coincident muons) sering menipu rekonstruksi arah naik. Contoh angka: dari sudut zenith $90^\circ$, ketidakpastian rekonstruksi $1^\circ$ setara kesalahan $\sin(89^\circ) = 0{,}9998$.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan boosted decision trees (BDT) lanjutan diulas singkat pada Subbab 9.D.</p>
  <h4>Keterkaitan</h4><p>Strategi utama ANTARES dan analisis titik sumber IceCube.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap trek dengan hasil fit $\theta > 90^\circ$ pasti berasal dari neutrino sejati.</p>
  </details>
  <details>
  <summary><h3>B. Seleksi HESE (High-Energy Starting Events) di IceCube</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan volume fidusial internal dengan menjadikan lapisan DOM terluar sebagai perisai veto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip penangkapan sinyal segala rasa (all-flavor) dari seluruh arah langit.</p>
  <h4>Poin bahasan</h4><p>Ambang muatan total ($>6000\text{ p.e.}$, kira-kira $>30\text{ TeV}$); veto lapisan atas, samping, dan debu (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil 2 tahun (662 hari): 28 kejadian (7 track, 21 shower), signifikansi $4{,}1\sigma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan muatan minimal dan cek lokasi cahaya pertama: jika di luar volume fidusial, tandai sebagai latar (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa HESE mampu mendeteksi kejadian down-going berenergi PeV yang tidak terjangkau seleksi up-going klasik. Contoh angka: $2{,}7\text{ kHz}$ muon atmosfer selama $662\text{ hari}$ ($\approx 5{,}72\times 10^7\text{ s}$) adalah $\sim 1{,}54\times 10^{11}$ kejadian sebelum ditekan ke $6{,}0$ latar.</p>
  <h4>Batas Cakupan</h4><p>Analisis diperpanjang pasca-2013 hanya disinggung sebagai perkembangan konteks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke publikasi primer IceCube 2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira HESE tidak mengalami bias efisiensi rasa pada energi rendah sekitar $30\text{ TeV}$.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Buta (Blind Analysis) dan Pencegahan Bias Seleksi</h3></summary>
  <p><strong>Catatan:</strong> Menjamin objektivitas statistik penemuan dengan mengunci data akhir sebelum ambang potongan ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alur optimasi potongan memakai simulasi Monte Carlo dan data samping (burn sample).</p>
  <h4>Poin bahasan</h4><p>Definisi burn sample ($\sim 10\%$ data); pembekuan kriteria seleksi; penghitungan signifikansi pra-terkunci (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Signifikansi pra-terkunci IceCube 2013: $4{,}1\sigma$ (versus $4{,}8\sigma$ a posteriori).</p>
  <h4>Rumus &amp; prosedur</h4><p>Optimalkan nilai potongan untuk memaksimalkan Model Discovery Potential pada simulasi tanpa melihat data sinyal akhir (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa nilai $4{,}1\sigma$ lebih dipercaya secara ilmiah dibandingkan angka $4{,}8\sigma$ pasca-pengamatan. Contoh angka: pada $E_\nu = 1\text{ TeV}$, rasio fluks neutrino prompt/konvensional $< 0{,}1$ sebelum meningkat di atas $100\text{ TeV}$.</p>
  <h4>Batas Cakupan</h4><p>Teori uji hipotesis statistik lanjutan dirinci pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Standar integritas metodologis fisika partikel modern.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang energi tepat di bawah kejadian paling energi tinggi setelah melihat data.</p>
  </details>
  <details>
  <summary><h3>D. Pembelajaran Mesin untuk Klasifikasi Latar dan Topologi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan BDT dan jaringan saraf untuk memadukan puluhan fitur geometris serta waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan fitur multivariat terhadap potongan satu dimensi berurutan.</p>
  <h4>Poin bahasan</h4><p>Fitur input: sudut zenit, panjang trek, jumlah hit langsung, pusat massa muatan; mitigasi overtraining dengan validasi silang (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva ROC; rasio efisiensi sinyal terhadap faktor penolakan latar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Latih pengklasifikasi pada simulasi sinyal versus latar dan evaluasi kestabilannya pada burn sample (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan risiko ketergantungan pada ketidakakuratan simulasi optik es dalam model pembelajaran mesin. Contoh angka: resolusi sudut <em>track</em> $\sim 0{,}5^\circ\text{–}1^\circ$ dibandingkan <em>shower</em> $\sim 10^\circ\text{–}15^\circ$ (luas kerucut $100\times$–$900\times$ lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Arsitektur neural network graf modern tidak diperinci.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke klasifikasi topologi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data uji akhir untuk memilih parameter hipermodel klasifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Latar Berbasis Data (Data-Driven Background)</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi jumlah latar muon tembus menggunakan sampel kontrol langsung dari data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ekspektasi latar dalam wilayah sinyal dari rasio lolos veto lapisan luar.</p>
  <h4>Poin bahasan</h4><p>Sampel kontrol dua lapis veto; pengurangan ketergantungan pada simulasi Monte Carlo muon (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi latar muon IceCube 2013: $6{,}0 \pm 3{,}4$ kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan probabilitas lolos veto tunggal yang diukur dari sampel kontrol untuk memprediksi laju tembus volume fidusial (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan mengapa ketidakpastian latar muon harus dipropagasikan ke signifikansi akhir penemuan. Contoh angka: jika sampel kontrol dua lapis veto mencatat $k = 2$ kejadian lolos dari $N = 1.000$ kejadian uji, laju lolos veto diestimasi $p = 2/1.000 = 0{,}2\%$ (Gaisser et al., 2016).</p>
  <h4>Batas Cakupan</h4><p>Metode ABC/sideband lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup bab seleksi sebelum memasuki morfologi topologi kejadian di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan sepenuhnya simulasi Monte Carlo untuk mengklaim latar nol pada energi sangat tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Topologi Kejadian: Track, Shower, dan Double-Bang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tanda tangan geometris tiga rasa neutrino di dalam detektor Cherenkov beserta kelebihan masing-masing bagi astronomi dan fisika rasa.</p>
  <details>
  <summary><h3>A. Track Muon dari Interaksi Arus Bermuatan Nu_mu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tanda tangan panjang garis lurus akibat muon bermassa berat yang menembus kilometer es.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan topologi track dengan resolusi sudut tinggi sub-derajat.</p>
  <h4>Poin bahasan</h4><p>Panjang lintasan hingga belasan km; kontribusi kaskade hadronik di titik interaksi; sampel 7 track IceCube 2013 (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi sudut tipikal: $< 1^\circ$ di IceCube, $< 0{,}4^\circ$ di ANTARES.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi distribusi waktu tiba hit yang membentuk garis hiperbolik rapi terhadap jarak tegak lurus trek (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa resolusi energi track lebih buruk daripada shower (muon sering mulai atau berhenti di luar detektor). Contoh angka: muon berenergi $10\text{ TeV}$ menempuh jangkauan $R(10\text{ TeV}) \approx 8{,}3\text{ km}$ dalam es ($E_c = 538\text{ GeV}$).</p>
  <h4>Batas Cakupan</h4><p>Koreksi radiasi stokastik muon dirinci pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi kanal utama pencarian sumber titik Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh energi neutrino dapat diketahui langsung dari panjang trek yang tertangkap di dalam detektor.</p>
  </details>
  <details>
  <summary><h3>B. Shower (Cascade) dari Nu_e-CC dan Seluruh Interaksi NC</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pola cahaya hampir sferis akibat kaskade elektromagnetik dan hadronik berpanjang beberapa meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan resolusi energi tinggi shower terhadap resolusi sudutnya yang lebar.</p>
  <h4>Poin bahasan</h4><p>Seluruh energi terdepositkan di dalam volume detektor; sampel 21 shower IceCube 2013 (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi energi shower $\sim 10\text{--}15\%$; resolusi sudut $\sim 10^\circ\text{--}15^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi profil kerapatan fotoelektron radial yang memuncak tajam di sekitar satu titik vertex (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa shower unggul untuk mengukur bentuk spektrum energi difus meskipun lemah memetakan sumber titik. Contoh angka: kaskade elektromagnetik/hadronik di es menyimpan hampir seluruh energinya di dalam volume aktif sehingga resolusi energi <em>shower</em> mencapai $\sim \pm 15\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemisahan halus antara kaskade EM dan hadronik murni.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dominasi jumlah shower pada sampel HESE 2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira shower pasti berasal dari $\nu_e$ saja tanpa menghitung sumbangan interaksi NC seluruh rasa.</p>
  </details>
  <details>
  <summary><h3>C. Tanda Tangan Double-Bang dan Double-Pulse dari Nu_tau</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi dua ledakan kaskade terpisah akibat kelahiran lalu peluruhan lepton tau energi PeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan syarat energi minimum agar kedua puncak kaskade terpisahkan secara spasial atau temporal.</p>
  <h4>Poin bahasan</h4><p>Kaskade pertama di vertex $\nu_\tau$-CC, trek tau berjangkauan $\gamma c\tau_\tau$, kaskade kedua saat $\tau$ meluruh (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $E_\tau = 1\text{ PeV}$, jarak rata-rata $49{,}0\text{ m}$; pada $2\text{ PeV}$, $98{,}0\text{ m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jarak pisah $L_\tau$ terhadap jarak vertikal DOM ($17\text{ m}$) dan lebar digitalisasi pulsa (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung selang waktu antara kedua kaskade untuk $E_\tau = 2\text{ PeV}$ ($\Delta t \approx 327\text{ ns}$).</p>
  <h4>Batas Cakupan</h4><p>Kandidat double-pulse pasca-2013 hanya disinggung sebagai verifikasi konsep.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti kuat asal-usul astrofisika (neutrino tau hampir tak hadir di latar atmosferik).</p>
  <h4>Kesalahan umum</h4><p>Mengira tau $10\text{ TeV}$ sudah mampu membentuk tanda tangan double-bang terpisah di kisi $125\text{ m}$.</p>
  </details>
  <details>
  <summary><h3>D. Kejadian Starting Track versus Through-Going Track</h3></summary>
  <p><strong>Catatan:</strong> Membedakan trek muon yang lahir di dalam volume detektor dari trek yang masuk dari luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan perbedaan pengukuran energi dan bias penerimaan kedua sub-topologi.</p>
  <h4>Poin bahasan</h4><p>Starting track menampilkan titik vertex dan kaskade awal; through-going memiliki volume efektif lebih besar (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Jangkauan tambahan muon $\sim 8{,}3\text{ km}$ pada $10\text{ TeV}$ melipatgandakan volume efektif through-going.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan area efektif through-going $\nu_\mu$ terhadap volume fidusial starting events (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung perkiraan peningkatan target massa efektif bila muon mampu menjangkau $3\text{ km}$ di depan kubus $1\text{ km}^3$. (Jawaban: jangkauan muon $3\text{ km}$ di depan kubus $1\text{ km}^3$ meningkatkan volume efektif menjadi $\sim 4\text{ km}^3$ atau $4\times$ lipat.)</p>
  <h4>Batas Cakupan</h4><p>Model parameterisasi area efektif lengkap diulas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan strategi berbeda antara HESE dan analisis track global.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan batas volume fidusial starting track dengan volume efektif total through-going.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Kesalahan Identifikasi Topologi (Flavor Confusion)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa fraksi tertentu track pendek atau $\nu_\tau$ dapat terklasifikasi keliru sebagai shower.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca matriks migrasi topologi dalam penentuan rasio rasa astrofisika.</p>
  <h4>Poin bahasan</h4><p>Muon energi rendah lolos di celah string; $\nu_\tau$-CC meluruh menjadi muon ($17{,}4\%$ branching ratio) (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang salah identifikasi bergantung kuat pada energi tampak dan lokasi vertex.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reratakan ekspektasi jumlah track dan shower menggunakan probabilitas migrasi simulasi untuk menguji hipotesis rasa $(1:1:1)$ (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa rasio 7 track dibanding 21 shower pada IceCube 2013 tetap konsisten dengan rasio rasa $(1:1:1)$ di Bumi. Contoh angka: dari $28$ kejadian HESE ($7$ <em>track</em>, $21$ <em>shower</em>), fraksi <em>track</em> teramati adalah $7/28 = 25\%$.</p>
  <h4>Batas Cakupan</h4><p>Detail pemodelan MCMC rasio rasa lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum memasuki rekonstruksi arah dan energi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rasio mentah $7:21 = 1:3$ sebagai bukti langsung tidak adanya neutrino muon astrofisika.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Rekonstruksi Arah, Energi, dan Waktu Kejadian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan algoritma maximum likelihood yang mengubah peta hit fotoelektron menjadi koordinat langit dan estimasi energi.</p>
  <details>
  <summary><h3>A. Metode Maximum Likelihood Arah Muon</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan residual waktu tiba foton Cherenkov terhadap lintasan lurus uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi likelihood berdasarkan PDF waktu tiba $p(t_{\text{res}})$.</p>
  <h4>Poin bahasan</h4><p>Estimasi awal line-fit cepat; penyempurnaan Multi-Photoelectron (MPE) likelihood; peran foton terhambur (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Residual waktu $t_{\text{res}} = t_{\text{hit}} - t_{\text{geom}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimalkan $-\ln\mathcal{L} = -\sum_i \ln p(t_{\text{res},i}|\mathbf{a})$ terhadap parameter posisi dan arah trek (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa puncak $p(t_{\text{res}})$ jauh lebih tajam di air laut Mediterania dibandingkan es dalam Kutub Selatan. Contoh angka: lebar distribusi waktu residu $t_{\text{res}}$ di air laut ($\sim 1\text{–}2\text{ ns}$) jauh lebih tajam dibanding di es ($\sim 10\text{–}20\text{ ns}$) akibat hamburan lebih rendah, sehingga arah muon terekonstruksi lebih presisi.</p>
  <h4>Batas Cakupan</h4><p>Algoritma grid search global pada GPU tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu ketajaman pencarian sumber titik pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fit kuadrat terkecil Gaussian biasa pada distribusi $t_{\text{res}}$ yang sangat asimetris (ber-ekor panjang ke kanan).</p>
  </details>
  <details>
  <summary><h3>B. Rekonstruksi Arah dan Posisi Vertex Shower</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pola waktu sferis dan gradien amplitudo cahaya untuk menentukan titik interaksi shower.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa galat sudut shower mencapai $10^\circ\text{--}15^\circ$ di es.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan kuat pada pemodelan hamburan es lokal; pencarian 7 parameter $(x,y,z,t,\theta,\phi,E)$ (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi posisi vertex shower $\sim 10\text{--}15\text{ m}$ di IceCube.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan informasi geometris bola cahaya berjari-jari pendek terhadap garis panjang kilometer trek muon (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan bagaimana ketidakpastian arah $15^\circ$ membentuk area kesalahan langit sekitar $700\text{ deg}^2$ pada peta langit. Contoh angka: lingkaran galat arah <em>shower</em> berjari-jari $\theta = 15^\circ$ mencakup sudut ruang $\Omega = 2\pi(1 - \cos 15^\circ) \approx 0{,}214\text{ sr} \approx 703\text{ deg}^2$.</p>
  <h4>Batas Cakupan</h4><p>Metode deep learning rekonstruksi shower modern tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung terhadap interpretasi kluster shower pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap shower tidak membawa informasi arah datang sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Rekonstruksi Energi Muon dari Kehilangan Radiatif (dE/dx)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan energi muon energi tinggi yang melintasi detektor dari intensitas cahaya stokastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa metode $dE/dx$ bekerja di atas energi kritis $E_c \approx 538\text{ GeV}$.</p>
  <h4>Poin bahasan</h4><p>Dominasi pasangan elektron, bremsstrahlung, dan interaksi fotonuklir di atas $1\text{ TeV}$; hubungan linier rata-rata $\langle dE/dx\rangle \approx a + bE$ (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi energi $\log_{10}(E_\mu)$ sekitar $0{,}3\text{--}0{,}4$ dekade.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hasil pengukuran cahaya per panjang lintasan untuk memperkirakan $E_\mu$ sebagai batas bawah energi neutrino induk (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung rasio kehilangan radiatif $bE$ terhadap ionisasi $a$ pada energi muon $10\text{ TeV}$ ($bE/a \approx 18{,}6$).</p>
  <h4>Batas Cakupan</h4><p>Koreksi saturasi DOM terdekat pada trek PeV tidak dirinci penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman bias energi tampak pada Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengukur energi muon $100\text{ TeV}$ hanya dari panjang treknya di dalam kubus $1\text{ km}^3$.</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi Energi Kalorimetrik Shower</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi total muatan fotoelektron terdeteksi menjadi energi tampak setara elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan ketelitian tinggi $10\text{--}15\%$ pada pengukuran energi shower terkandung.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi terhadap simulasi propagasi foton; koreksi foton terserap oleh lapisan debu (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan energi tampak: equivalent electromagnetic deposited energy ($E_{\text{dep}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fit skala energi shower $E_{\text{dep}}$ dengan mencocokkan muatan teramati dan prediksi rata-rata pada setiap DOM (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa untuk $\nu_e$-CC, $E_{\text{dep}}$ paling dekat dengan $E_\nu$ sebenarnya dibanding saluran NC atau $\nu_\mu$-CC. Contoh angka: ketidakpastian resolusi energi $\Delta \log_{10}E \approx 0{,}15$ setara faktor $10^{0{,}15} \approx 1{,}41$ ($\pm 41\%$).</p>
  <h4>Batas Cakupan</h4><p>Fluktuasi sifat kaskade hadronik terhadap EM tetap menjadi batas ketidakpastian.</p>
  <h4>Keterkaitan</h4><p>Dasar kurva spektrum energi terdepositkan pada IceCube 2013.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan energi yang hilang akibat partikel keluar dari batas volume instrumen.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Resolusi Sudut Menggunakan Bayangan Bulan (Moon Shadow)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan penghalangan sinar kosmik oleh Bulan untuk menguji keakuratan arah dan menunjuk absolut detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bagaimana defisit muon $0{,}5^\circ$ dari arah Bulan memverifikasi kalibrasi geometri.</p>
  <h4>Poin bahasan</h4><p>Defleksi magnetik sinar kosmik sebelum tiba di Bumi; ukuran sudut Bulan $\approx 0{,}52^\circ$ (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Signifikansi deteksi bayangan Bulan sebagai uji sistematis penunjukan absolut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan posisi relatif hit muon terhadap koordinat Bulan lalu uji defisit statistiknya dibandingkan latar luar Bulan (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa bayangan Bulan tampak sedikit bergeser dari posisi optik Bulan akibat medan magnet Bumi. Contoh angka: diameter sudut Bulan di langit adalah $\approx 0{,}52^\circ$; proton sinar kosmik $1\text{ TeV}$ mengalami defleksi magnetik Bumi yang menggeser pusat bayangan Bulan $\sim 1^\circ\text{–}2^\circ$ ke arah barat.</p>
  <h4>Batas Cakupan</h4><p>Efek bayangan Matahari dipengaruhi medan magnet heliosfer yang lebih rumit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kalibrasi waktu internal Bab 8.B dengan bukti astrofisika eksternal.</p>
  <h4>Kesalahan umum</h4><p>Mengira bayangan Bulan hanya dapat diamati oleh teleskop optik atau sinar gamma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Area Efektif, Massa Target, dan Perhitungan Laju Kejadian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan parameter mikroskopis interaksi dan efisiensi detektor menjadi besaran makroskopis area efektif $A_{\text{eff}}(E,\theta)$.</p>
  <details>
  <summary><h3>A. Definisi Area Efektif Neutrino A_eff(E, theta)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan seluruh rantai efisiensi deteksi, penampang lintang, dan atenuasi Bumi dalam satu fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju kejadian $N = T \int dE\,d\Omega\,\Phi(E,\theta) A_{\text{eff}}(E,\theta)$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan drastis antara area geometris ($1\text{ km}^2$) dan area efektif neutrino (orde $\text{m}^2$ pada PeV) (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan $A_{\text{eff}}$ dalam $\text{m}^2$ atau $\text{cm}^2$; waktu hidup $T$ dalam detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan spektrum fluks dengan area efektif dan livetime lalu integrasikan atas pita energi (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Perkirakan jumlah kejadian per tahun jika $A_{\text{eff}} = 10\text{ m}^2$ dan fluks terintegrasi $10^{-11}\text{ cm}^{-2}\text{ s}^{-1}$ ($N \approx 31{,}5$ kejadian/tahun).</p>
  <h4>Batas Cakupan</h4><p>Dependensi azimut biasanya direratakan karena simetri detektor.</p>
  <h4>Keterkaitan</h4><p>Alat standar membandingkan sensitivitas IceCube terhadap ANTARES.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan area geometris $1\text{ km}^2$ dengan area efektif neutrino.</p>
  </details>
  <details>
  <summary><h3>B. Ketergantungan Energi dan Puncak Resonansi pada A_eff</h3></summary>
  <p><strong>Catatan:</strong> Membaca perilaku kurva area efektif masing-masing rasa dari $10\text{ TeV}$ hingga $10\text{ PeV}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kenaikan $A_{\text{eff}}$ akibat pertumbuhan $\sigma_{\nu N}$ dan penurunan di langit bawah akibat atenuasi Bumi.</p>
  <h4>Poin bahasan</h4><p>Puncak tajam resonansi Glashow bagi $\bar{\nu}_e$ pada $6{,}32\text{ PeV}$; ambang energi lebih tinggi bagi saluran $\nu_\mu$ (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor penerimaan efektif rata-rata seluruh langit ($4\pi\text{ sr}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva $A_{\text{eff}}$ untuk $\nu_e$, $\nu_\mu$, dan $\nu_\tau$ pada gambar publikasi primer IceCube 2013 (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa $\nu_e$-CC mencapai efisiensi penuh lebih cepat dibanding $\nu_\mu$-CC pada ambang energi HESE $30\text{ TeV}$. Contoh angka: dengan waktu hidup $662\text{ hari}$ ($\approx 1{,}81\text{ tahun}$), $28$ kejadian setara laju $\sim 15{,}5\text{ kejadian/tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Rasa neutrino diasumsikan sama antara partikel dan antipartikel (1:1) saat mereratakan.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan dalam pemodelan batas atas fluks Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira area efektif terus naik tanpa batas ke energi ultra-tinggi untuk seluruh arah langit.</p>
  </details>
  <details>
  <summary><h3>C. Massa Target Efektif versus Volume Fidusial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan konsep target massa dalam gigaton bagi detektor starting events.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung massa target efektif untuk interaksi $\nu_e$ di dalam volume es terinstrumen.</p>
  <h4>Poin bahasan</h4><p>Kaitan $A_{\text{eff}} = (M_{\text{eff}}/m_N)\sigma_{\nu N} P_{\text{det}} P_{\text{Bumi}}$; peran lapisan veto (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Massa target maksimum IceCube HESE sekitar $0{,}4\text{ Gt}$ ($400\text{ Mt}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah volume fidusial setelah dikurangi lapisan veto luar dan dust layer menjadi satuan megaton es (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi bahwa lapisan veto setebal $100\text{ m}$ di sekitar kubus $1\text{ km}^3$ memangkas volume tersisa secara signifikan. (Jawaban: $(1 - 2\times 0{,}1)^3 = (0{,}8\text{ km})^3 = 0{,}512\text{ km}^3$, sehingga terpangkas $48{,}8\%$.)</p>
  <h4>Batas Cakupan</h4><p>Untuk through-going muon, target massa jauh melampaui volume fisik detektor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan massa total Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh $1\text{ Gt}$ massa es IceCube berfungsi sebagai target fidusial HESE.</p>
  </details>
  <details>
  <summary><h3>D. Respon Energi Deposito (Spektrum Keras Buatan)</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan mengapa spektrum energi tampak $E_{\text{dep}}$ lebih keras daripada spektrum neutrino sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan efek perkalian $\Phi(E) \cdot A_{\text{eff}}(E)$ pada kemiringan histogram.</p>
  <h4>Poin bahasan</h4><p>Konvolusi spektrum $\propto E^{-2}$ dengan $\sigma \propto E^{0{,}36}$; migrasi energi ke bawah akibat inelastisitas $y$ (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks respons $R(E_{\text{dep}} | E_\nu)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan matriks migrasi dari distribusi $E_\nu$ model ke distribusi terukur $E_{\text{dep}}$ sebelum melakukan fit (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa celah kejadian antara $300\text{ TeV}$ dan $1\text{ PeV}$ pada IceCube 2013 tidak signifikan secara statistik (muncul pada $28\%$ realisasi). Contoh angka: statistik Poisson untuk $N_{\text{obs}} = 28$ terhadap latar $b = 10{,}6$ menghasilkan signifikansi kasar $(28-10{,}6)/\sqrt{10{,}6} \approx 5{,}3\sigma$ sebelum galat sistematik ($4{,}1\sigma$ penuh; IceCube Collaboration, 2013).</p>
  <h4>Batas Cakupan</h4><p>Unfolding penuh memerlukan regularisasi statistik.</p>
  <h4>Keterkaitan</h4><p>Kunci dalam menafsirkan grafik spektrum publikasi primer.</p>
  <h4>Kesalahan umum</h4><p>Membaca kemiringan langsung dari histogram $E_{\text{dep}}$ tanpa membagi dengan area efektif.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Sensitivitas IceCube versus ANTARES</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks perbandingan kuantitatif antara kedua teleskop berdasarkan volume, resolusi, dan langit pantau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai observatorium mana yang unggul untuk studi difus PeV versus sumber titik galaksi TeV.</p>
  <h4>Poin bahasan</h4><p>IceCube unggul statistik PeV (volume $\sim 50\text{--}100\times$); ANTARES unggul pandangan Pusat Galaksi dan resolusi sudut muon bawah laut (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan volume ($1\text{ km}^3$ vs $\sim 0{,}015\text{ km}^3$), resolusi sudut ($<1^\circ$ vs $<0{,}4^\circ$), dan belahan langit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva batas atas fluks sumber titik sebagai fungsi deklinasi $\delta$ bagi kedua teleskop (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan pengamat terbaik bagi sumber transien di Pusat Galaksi ($\delta = -29^\circ$) berenergi $10\text{ TeV}$. Contoh angka: dua kejadian PeV pertama (<em>Bert</em> $1{,}04\text{ PeV}$ dan <em>Ernie</em> $1{,}14\text{ PeV}$) berada pada rentang $1\text{–}1{,}2\text{ PeV}$.</p>
  <h4>Batas Cakupan</h4><p>Data gabungan antar-kolaborasi hanya dirujuk konseptual.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan pencarian sumber titik pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menilai kinerja observatorium semata dari ukuran volume fisiknya tanpa memperhatikan arah pandang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pencarian Sumber Titik dan Klusterisasi Langit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah metode statistik unbinned maximum likelihood untuk mencari sumber titik neutrino astrofisika di atas latar isotropik.</p>
  <details>
  <summary><h3>A. Peta Langit Koordinat Ekuatorial dan Galaksi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan arah datang kejadian terbaik beserta elips galat sudutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan lokasi sumber yang dekat bidang Galaksi dari distribusi isotropik ekstragalaktik.</p>
  <h4>Poin bahasan</h4><p>Koordinat asensio rekta (RA) dan deklinasi (Dec); representasi kluster shower dan track pada IceCube 2013 (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pusat Galaksi pada $(\text{RA}, \text{Dec}) \approx (266{,}4^\circ, -29{,}0^\circ)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai kejadian track (silang tajam) dan shower (lingkaran galat lebar) pada peta proyeksi langit Hammer-Aitoff (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa tidak adanya kelebihan tajam di sepanjang bidang Galaksi pada sampel 2013 mendukung dominasi komponen ekstragalaktik. Contoh angka: 21 <em>shower</em> dibanding 7 <em>track</em> pada 28 kejadian memberi rasio <em>shower</em>/<em>track</em> $= 3:1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan analisis penuh sampel tahunan terbaru.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rekonstruksi arah Bab 11 ke uji statistik Subbab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Menarik garis hubungan sebab-akibat langsung dari satu kejadian shower ber-galat $15^\circ$ ke satu bintang tertentu.</p>
  </details>
  <details>
  <summary><h3>B. Uji Statistik (TS) Unbinned Maximum Likelihood</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan uji rasio likelihood untuk mencari kelebihan kejadian dari satu koordinat sumber $\mathbf{x}_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan $\text{TS} = 2\ln[\mathcal{L}(\hat{n}_s, \hat{\gamma})/\mathcal{L}(0)]$.</p>
  <h4>Poin bahasan</h4><p>PDF sinyal berbasis fungsi sebar titik (PSF) sudut dan spektrum energi; PDF latar seragam dalam asensio rekta (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter fit: jumlah sinyal $n_s \ge 0$ dan indeks spektral $\gamma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Maksimalkan rasio $\mathcal{L}$ terhadap $n_s$ dan $\gamma$ di setiap titik kisi langit untuk menghasilkan peta TS (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan keuntungan scrambling asensio rekta (RA) langsung dari data untuk membangun distribusi latar TS. Contoh angka: resolusi sudut <em>shower</em> $15^\circ$ melingkupi $\Omega \approx 0{,}21\text{ sr}$ ($\sim 1{,}7\%$ seluruh langit $4\pi$).</p>
  <h4>Batas Cakupan</h4><p>Uji stacking beberapa katalog sumber dibahas ringkas di Subbab 13.D.</p>
  <h4>Keterkaitan</h4><p>Standar analisis pencarian sumber titik pada IceCube dan ANTARES.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resolusi sudut berbeda tiap kejadian saat menjumlahkan kontribusi ke sebuah sumber kandidat.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Percobaan (Look-Elsewhere Effect) dan Nilai-p Pasca-Koreksi</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi signifikansi statistik ketika memindai seluruh langit mencari titik terpanas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan nilai-p lokal (pre-trial) dari nilai-p global (post-trial).</p>
  <h4>Poin bahasan</h4><p>Prinsip ribuan percobaan independen di seluruh langit; hasil kluster 5 shower IceCube 2013 dengan nilai-p akhir $8\%$ (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus aproksimasi $p_{\text{global}} = 1 - (1 - p_{\text{lokal}})^{N_{\text{trial}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan simulasi ratusan ribu peta langit acak ter-scramble untuk menghitung fraksi yang melampaui TS maksimum teramati (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah titik langit memiliki $p_{\text{lokal}} = 10^{-4}$ pada $N_{\text{trial}} = 1000$, hitung $p_{\text{global}} \approx 9{,}5\%$ (tidak signifikan!).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan analitis Wilks mungkin menyimpang saat jumlah kejadian sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Mencegah klaim penemuan prematur dalam astrofisika.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan signifikansi $p_{\text{lokal}}$ sebagai bukti penemuan sumber setelah memindai seluruh bola langit.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Katalog Kandidat dan Stacking</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan sensitivitas dengan menguji daftar sumber tetap yang sudah diketahui terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa penggabungan (stacking) banyak blazar atau GRB menurunkan faktor percobaan.</p>
  <h4>Poin bahasan</h4><p>Pembobotan berdasarkan fluks sinar gamma terukur Fermi-LAT; pemangkasan $N_{\text{trial}}$ (Ageron et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Kandidat utama: AGN/blazar, galaksi starburst, sisa supernova, dan semburan sinar gamma (GRB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan log-likelihood atas $M$ sumber katalog dengan bobot prediksi relatif $w_j$ (Ageron et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan potensi penemuan antara pemindaian seluruh langit buta versus uji satu sumber spesifik yang sedang meledak (flaring). Contoh angka: waktu tinggal data $2\text{ tahun}$ tanpa klaster $>3$ kejadian pada radius $1^\circ$ membatasi fluks sumber titik.</p>
  <h4>Batas Cakupan</h4><p>Analisis spesifik per blazar pasca-2017 berada di luar periode dasar dokumen.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke peringatan waktu nyata Bab 6.E dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketiadaan sinyal dari satu jenis katalog meniadakan semua kelas sumber astrofisika lain.</p>
  </details>
  <details>
  <summary><h3>E. Pencarian Kejadian Transien dan Jendela Waktu Pendek</h3></summary>
  <p><strong>Catatan:</strong> Menekan latar atmosferik secara drastis dengan membatasi pencarian pada jendela waktu ledakan singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pengurangan latar ketika jendela waktu dipersempit dari 1 tahun ke $100\text{ s}$.</p>
  <h4>Poin bahasan</h4><p>Pencarian koinsidensi terhadap GRB dan supernova tipe Ib/c; peningkatan tajam rasio sinyal terhadap derau (Ageron et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio waktu $100\text{ s} / (3{,}15\times 10^7\text{ s}) \approx 3{,}2\times 10^{-6}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan laju latar atmosferik konstan dengan lebar jendela waktu $\Delta T$ untuk mengevaluasi latar diharapkan (Ageron et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung ekspektasi latar selama ledakan GRB berdurasi $50\text{ s}$ apabila laju latar arah tersebut $1\text{ kejadian/hari}$ ($5{,}8\times 10^{-4}$).</p>
  <h4>Batas Cakupan</h4><p>Detail korelasi gelombang gravitasi dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup pencarian sumber titik dan beralih ke spektrum difus Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai jendela waktu terlalu sempit yang bisa melewatkan keterlambatan emisi neutrino terhadap foton gamma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengukuran Fluks Difus dan Uji Spektrum Energi</h2></summary>
<p><strong>Catatan:</strong> Bab enam subbab ini merangkum cara mengukur normalisasi dan indeks spektral fluks neutrino ekstraterestrial serta menguji hipotesis asal-usulnya.</p>
  <details>
  <summary><h3>A. Fitting Fluks Hukum Pangkat Tunggal E^-gamma</h3></summary>
  <p><strong>Catatan:</strong> Menentukan normalisasi $\Phi_0$ dan indeks spektral $\gamma$ dari distribusi energi tampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memaknai best-fit $E^2\Phi_\nu = 1{,}2\times 10^{-8}\text{ GeV cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$ per rasa.</p>
  <h4>Poin bahasan</h4><p>Fit gabungan energi dan sudut zenit; uji deviasi terhadap model latar atmosferik murni (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Phi_\nu(E) = \Phi_0 (E / 100\text{ TeV})^{-\gamma}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva prediksi model $E^{-2}$ terhadap histogram energi terdepositkan 28 kejadian (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung total fluks gabungan ketiga rasa (rasio $1:1:1$) dari nilai per rasa $1{,}2\times 10^{-8}$ ($3{,}6\times 10^{-8}\text{ GeV cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Parameterisasi pemotongan eksponensial (cutoff) dibahas pada Subbab 14.B.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali teori percepatan Fermi Bab 2.A ke data eksperimental.</p>
  <h4>Kesalahan umum</h4><p>Lupa membedakan normalisasi fluks **per rasa** dari total fluks **semua rasa**.</p>
  </details>
  <details>
  <summary><h3>B. Uji Spektrum Lunak dan Pemotongan Energi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah data mendukung spektrum lebih curam ($\gamma > 2$) atau pemotongan energi sekitar beberapa PeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan implikasi ketiadaan kejadian resonansi Glashow $6{,}32\text{ PeV}$ pada data awal 2013.</p>
  <h4>Poin bahasan</h4><p>Perbandingan indeks $\gamma = 2{,}0$ versus $\gamma = 2{,}3\text{--}2{,}5$; batas atas pemotongan energi (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi maksimum sampel 2013: $\approx 1{,}2\text{ PeV}$ (energi tampak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ekspektasi jumlah kejadian di atas $2\text{ PeV}$ untuk model $E^{-2}$ tanpa cutoff dibanding dengan cutoff (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan apakah energi pemotongan sumber dapat langsung dibaca dari satu kejadian tertinggi saja. Contoh angka: pada $E^{-2}$ vs $E^{-2{,}5}$, perbandingan fluks dari $100\text{ TeV}$ ke $2\text{ PeV}$ ($20\times$) berbeda faktor $20^{0{,}5} \approx 4{,}47\times$.</p>
  <h4>Batas Cakupan</h4><p>Kandidat kejadian energi lebih tinggi pasca-2013 hanya dicatat sebagai konteks perkembangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas Hillas Bab 2.B ke spektrum difus teramati.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketiadaan kejadian pada $6{,}32\text{ PeV}$ dalam 2 tahun otomatis membantah adanya antineutrino $\bar{\nu}_e$.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Fluks Difus Menjadi Komponen Galaktik dan Ekstragalaktik</h3></summary>
  <p><strong>Catatan:</strong> Menguji kontribusi potensial bidang Bima Sakti terhadap total fluks difus teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan distribusi lintang galaksi ($|b|$) dalam membedakan kedua asal-usul.</p>
  <h4>Poin bahasan</h4><p>Fraksi maksimum komponen galaktik; peran ANTARES pada pengamatan Pusat Galaksi (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintang galaksi $|b| < 10^\circ$ versus langit lintang tinggi $|b| > 10^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kerapatan kejadian di pita bidang galaksi terhadap ekspektasi ruang sudut isotropik (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa kelimpahan kejadian pada $|b| > 10^\circ$ membatasi dominasi sumber galaktik dekat. Contoh angka: dengan rasio awal $(\nu_e:\nu_\mu:\nu_\tau) = (1:2:0)$, percampuran penuh osilasi menghasilkan $(1:1:1)$ di Bumi.</p>
  <h4>Batas Cakupan</h4><p>Model difus interaksi sinar kosmik dengan gas antarbintang tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Konsisten dengan peta langit Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sumber galaktik memiliki kontribusi nol hanya karena belum muncul puncak tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Batas Atas Fluks dan Metode Feldman-Cousins</h3></summary>
  <p><strong>Catatan:</strong> Menghitung interval kepercayaan statistik yang sah ketika kejadian yang teramati sangat sedikit atau nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan Feldman-Cousins dibanding interval klasik pada batas fisik $n_s \ge 0$.</p>
  <h4>Poin bahasan</h4><p>Eliminasi efek flip-flopping dalam menentukan batas atas $90\%$ CL (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas atas fluks 90% CL: $\Phi_{90} = \mu_{90}/(T \cdot A_{\text{eff}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel atau perhitungan Feldman-Cousins untuk jumlah teramati $n_{\text{obs}}$ dan latar $b$ (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa batas atas fluks sumber titik dapat membaik lebih cepat dari $1/\sqrt{T}$ ketika latar mendekati nol. Contoh angka: untuk pengamatan nol kejadian ($n_{\text{obs}} = 0$, $b = 0$), batas atas Feldman-Cousins $90\%$ CL adalah $\mu_{90} = 2{,}44$, sehingga $\Phi_{90} = 2{,}44/(T\cdot A_{\text{eff}})$.</p>
  <h4>Batas Cakupan</h4><p>Teori interval Bayes kredibel tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Metode pelaporan baku di seluruh paper IceCube dan ANTARES.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan batas atas dengan angka negatif ketika fluktuasi latar berada di bawah ekspektasi.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Segitiga Rasa (Flavor Triangle)</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan rasio $(\nu_e : \nu_\mu : \nu_\tau)$ terukur di Bumi pada diagram terner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memplot prediksi skenario produksi pion $(1:1:1)$, redaman muon $(1:1{,}8:1)$, dan peluruhan neutron $(1:0{,}2:0{,}2)$ setelah osilasi.</p>
  <h4>Poin bahasan</h4><p>Uji fisika baru melalui deviasi posisi titik teramati terhadap sudut-sudut segitiga standar (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi $f_e + f_\mu + f_\tau = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kontur kepercayaan $68\%$ dan $95\%$ pada segitiga terner memakai jumlah track, shower, dan double-bang (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa sampel kecil 2013 masih menyisakan kontur kepercayaan lebar di segitiga rasa. Contoh angka: dari $1\text{ PeV}$, selang $30\text{ TeV}\text{–}2\text{ PeV}$ mencakup hampir $2$ dekade energi ($\log_{10}(2000/30) \approx 1{,}82$).</p>
  <h4>Batas Cakupan</h4><p>Model peluruhan neutrino atau interaksi non-standar dibahas singkat pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pembahasan osilasi jarak jauh Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan rasio rasa di sumber dengan rasio rasa yang teramati langsung di Bumi.</p>
  </details>
  <details>
  <summary><h3>F. Uji Konsistensi terhadap Model Populasi Latar Fermi-LAT</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan anggaran energi neutrino difus terhadap sinar gamma difus ekstragalaktik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi batas atas fraksi sumber transparan sinar gamma terhadap total fluks IceCube.</p>
  <h4>Poin bahasan</h4><p>Kaitan energi $\pi^0$ dan $\pi^\pm$; implikasi perlunya sumber yang menyerap foton GeV-TeV (opaque sources) (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi difus $E^2\Phi_\nu \sim 3\times 10^{-8}\text{ GeV cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$ (semua rasa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rambat kaskade sinar gamma dari sumber transparan pada spektrum $\propto E^{-2{,}4}$ ke pita GeV lalu bandingkan terhadap data Fermi-LAT (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa spektrum neutrino yang sangat lunak ($\gamma > 2{,}2$) menimbulkan ketegangan paling kuat dengan latar sinar gamma Fermi-LAT. Contoh angka: normalisasi difus neutrino IceCube $E^2\Phi_\nu \sim 3\times 10^{-8}\text{ GeV cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$ berdekatan dengan batas atas fluks gamma ekstragalaktik Fermi-LAT ($\sim 10^{-7}\text{ GeV cm}^{-2}\text{ s}^{-1}\text{ sr}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan penuh energi EBL di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali judul buku dengan temuan astrofisika terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh fluks gamma difus Fermi-LAT harus dihasilkan oleh sumber yang persis sama dengan neutrino PeV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Ketidakpastian Sistematis dan Anggaran Galat Eksperimen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menginventarisasi sumber ketidakpastian teoretis dan instrumental yang membatasi presisi pengukuran fluks neutrino.</p>
  <details>
  <summary><h3>A. Ketidakpastian Fluks Neutrino Atmosferik dan Model Hadronik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana ketidakpastian produksi meson pesona (prompt) dan kaon memengaruhi estimasi latar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan galat normalisasi keseluruhan dari galat bentuk spektral latar.</p>
  <h4>Poin bahasan</h4><p>Variasi hasil antar-model interaksi hadronik; ketidakpastian sinar kosmik primer di sekitar lutut (knee) (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter nuisance dalam likelihood profil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan faktor skala normalisasi latar atmosferik sebagai parameter gangguan pada fit sinyal (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan bagaimana kenaikan batas atas neutrino prompt menurunkan signifikansi kelebihan ekstraterestrial. Contoh angka: variasi normalisasi model latar <em>prompt</em> sebesar $\pm 50\%$ mengubah prediksi latar $1{,}5$ kejadian di atas $100\text{ TeV}$ menjadi $[0{,}75;\, 2{,}25]$ kejadian.</p>
  <h4>Batas Cakupan</h4><p>Detail pemodelan QCD non-perturbatif tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis statistik Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyebut galat statistik saja tanpa memasukkan ketidakpastian sistematis latar prompt.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakpastian Sifat Optik Es dan Air Laut</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pengaruh galat panjang serap dan panjang hamburan terhadap skala energi dan penerimaan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pergeseran efisiensi deteksi akibat variasi $\pm 10\%$ transparansi medium.</p>
  <h4>Poin bahasan</h4><p>Anisotropi es Kutub Selatan; variasi musiman bioluminesensi dan sedimen Mediterania (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Sistematis efisiensi optik DOM sekitar $\sim 10\%$ pada IceCube.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulangi rekonstruksi simulasi Monte Carlo dengan memvariasikan panjang serap/hamburan $\pm 1\sigma$ untuk membaca pergeseran energi (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung pergeseran perkiraan energi apabila efisiensi kuantum DOM berbeda $10\%$ dari nilai kalibrasi. (Jawaban: karena cacah fotoelektron sebanding dengan efisiensi kuantum, beda $10\%$ menggeser estimasi energi $\Delta E/E \approx \pm 10\%$.)</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi lanjutan dengan kamera optik baru tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5.C dan Bab 6.C ke anggaran galat akhir.</p>
  <h4>Kesalahan umum</h4><p>Mengira kalibrasi optik laboratorium menghilangkan seluruh galat medium alami.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian Penampang Lintang Neutrino-Nukleon</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak kesalahan $\sigma_{\nu N}$ pada energi PeV terhadap laju atenuasi Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan hubungan terbalik antara penampang lintang dan transparansi inti Bumi.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian fungsi distribusi parton (PDF) pada $x$ sangat kecil ($x < 10^{-4}$) (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian $\sigma_{\nu N}$ orde $\sim 5\%$ pada $1\text{ PeV}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan faktor kelolosan $\exp(-X/L_{\text{int}})$ saat $\sigma$ berubah $\pm 5\%$ untuk rasio $X/L_{\text{int}} = 2{,}83$ (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung rentang perubahan faktor atenuasi Bumi pada $1\text{ PeV}$ akibat ketidakpastian $5\%$ tersebut. (Jawaban: $\exp(-2{,}83\times 0{,}95) = 0{,}068$ hingga $\exp(-2{,}83\times 1{,}05) = 0{,}051$, berubah sekitar $\pm 14\%$.)</p>
  <h4>Batas Cakupan</h4><p>Teori saturasi gluon tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Memperkaya analisis atenuasi Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penampang lintang pada $1\text{ PeV}$ sudah diukur tepat langsung di akselerator darat.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakpastian Geometri dan Efek Tepi Volume Fidusial</h3></summary>
  <p><strong>Catatan:</strong> Menilai bagaimana ketidaktelitian posisi string atau lapisan veto memengaruhi laju lolosan muon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan perubahan volume fidusial akibat pergeseran batas lapisan veto.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian posisi tali ANTARES ($\sim 15\text{ cm}$) versus stabilitas es IceCube (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Efek tepi pada rasio track terhadap shower.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji stabilitas hasil seleksi HESE dengan sedikit menebalkan atau menipiskan lapisan veto luar (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa pengetatan lapisan veto memangkas jumlah kejadian sinyal sekaligus menurunkan latar muon secara tajam. Contoh angka: koreksi normalisasi latar atmosfer $\pm 20\%$ pada $b=10{,}6$ mengubah latar antara $8{,}5$ dan $12{,}7$ kejadian.</p>
  <h4>Batas Cakupan</h4><p>Metode simulasi deformasi gletser tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6.D dan Bab 9.B ke robustness analisis.</p>
  <h4>Kesalahan umum</h4><p>Menilai seleksi stabil hanya pada satu nilai potongan ambang veto.</p>
  </details>
  <details>
  <summary><h3>E. Penggabungan Galat Sistematis dalam Likelihood Profil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun anggaran galat total yang memadukan faktor statistik dan sistematis secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan profil likelihood dari penjumlahan kuadratik naif.</p>
  <h4>Poin bahasan</h4><p>Penggunaan suku penalti Gaussian pada parameter gangguan $\boldsymbol{\theta}$; pelaporan pita kesalahan $68\%$ (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>$-2\ln\mathcal{L}_{\text{prof}} = -2\ln\mathcal{L}(\text{data}|\boldsymbol{\mu}, \hat{\boldsymbol{\theta}}) + \sum (\theta_k - \theta_{k,0})^2/\sigma_k^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan parameter gangguan dominan dengan mengamati selisih lebar kontur dengan dan tanpa parameter tersebut dibekukan (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Buat tabel prioritas sistematis yang mengurutkan tiga sumber galat terbesar pada pengukuran fluks difus IceCube. Contoh angka: kombinasi kuadratur galat sistematik $10\%$ dan $15\%$ menghasilkan $\sqrt{10^2+15^2} \approx 18{,}0\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan Bayes faktor penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek eksperimental menuju fisika fundamental Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan galat sistematis yang berkorelasi secara terpisah sehingga menghitung ganda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pemanfaatan Neutrino Kosmik untuk Fisika Fundamental</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara ringkas bagaimana neutrino energi PeV bertindak sebagai laboratorium fisika partikel di luar jangkauan akselerator darat.</p>
  <details>
  <summary><h3>A. Pengukuran Penampang Lintang pada Energi Melampaui LHC</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan atenuasi Bumi terhadap sudut zenit untuk mengukur $\sigma_{\nu N}$ di skala TeV–PeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip tomografi atenuasi neutrino melintasi diameter Bumi.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan rasio fluks up-going terhadap horizontal; keterbandingan terhadap prediksi Model Standar (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi pusat massa $\sqrt{s} = \sqrt{2m_N E_\nu} \approx 1{,}4\text{ TeV}$ pada $E_\nu = 1\text{ PeV}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan distribusi sudut zenit sampel melalui Bumi dengan faktor skala $R_\sigma = \sigma/\sigma_{\text{SM}}$ (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung energi pusat massa $\sqrt{s}$ pada tumbukan neutrino $1\text{ PeV}$ dengan proton diam ($1{,}37\text{ TeV}$).</p>
  <h4>Batas Cakupan</h4><p>Batas ruang dimensi ekstra tidak dihitung detail.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan atenuasi Bumi Bab 4.C ke uji Model Standar.</p>
  <h4>Kesalahan umum</h4><p>Mengira akselerator darat telah menghasilkan berkas neutrino berenergi PeV.</p>
  </details>
  <details>
  <summary><h3>B. Pencarian Materi Gelap Melalui Anihilasi di Matahari dan Pusat Galaksi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sinyal neutrino sekunder dari akumulasi dan anihilasi WIMP bermassa GeV–TeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sinyal neutrino materi gelap dari latar atmosferik berdasarkan arah dan spektrumnya.</p>
  <h4>Poin bahasan</h4><p>Kelebihan arah Matahari atau Pusat Galaksi; keunggulan ANTARES mengamati Pusat Galaksi (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas atas penampang lintang spin-dependent dan spin-independent.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pencarian sumber titik terarah (Bab 13) untuk mencari ekses di sekitar koordinat Matahari atau Pusat Galaksi (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa detektor neutrino sensitif khusus terhadap hamburan spin-dependent pada proton di Matahari. Contoh angka: untuk pencarian stasioner materi gelap di sekitar Matahari dalam kerucut $1^\circ\text{–}2^\circ$ selama $1\text{ tahun}$, estimasi latar neutrino atmosferik hanya berkisar beberapa kejadian per tahun.</p>
  <h4>Batas Cakupan</h4><p>Detail model supersimetri tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kegunaan ilmiah selain astrofisika sumber.</p>
  <h4>Kesalahan umum</h4><p>Mengira neutrino sendiri adalah kandidat utama materi gelap dingin (cold dark matter).</p>
  </details>
  <details>
  <summary><h3>C. Uji Invariansi Lorentz dan Dekoherensi Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan lintasan kosmologis skala gigaparsek untuk membatasi penyimpangan hukum fisika mikroskopis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerangkan bagaimana rasio rasa $(1:1:1)$ membatasi pelanggaran invariansi Lorentz.</p>
  <h4>Poin bahasan</h4><p>Kepekaan fase osilasi proporsional terhadap $L \cdot E$; keterbatasan statistik awal (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak tipikal ekstragalaktik $L \sim 100\text{ Mpc} \sim 3\times 10^{24}\text{ m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan parameter $L/E$ dan $L\cdot E$ neutrino kosmik terhadap eksperimen akselerator darat (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa distorsi rasio rasa di atas energi PeV bisa menjadi petunjuk efek skala Planck. Contoh angka: korelasi spektrum dengan blazar pada jarak $z = 0{,}34$ ($\sim 1{,}8\text{ Gpc}$) menuntut koinsidensi spasial $< 1^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Formalisme Standard-Model Extension (SME) tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke pembahasan osilasi presisi pada Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil pengamatan awal membuktikan pelanggaran relativitas khusus.</p>
  </details>
  <details>
  <summary><h3>D. Peluruhan Neutrino dan Umur Hidup Kosmologis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana keberadaan neutrino segala rasa dari jarak ratusan Mpc memberi batas bawah umur hidup neutrino.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor dilatasi waktu $\gamma = E/m$ bagi neutrino PeV.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi perubahan segitiga rasa menuju sudut ekstrem apabila keadaan massa berat meluruh (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bawah parameter $\tau/m$ dari kelangsungan hidup neutrino ekstragalaktik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji posisi titik teramati terhadap prediksi peluruhan penuh dalam segitiga rasa Bab 14.E (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung jarak tempuh sebelum peluruhan bila $\tau/m = 10\text{ s/eV}$ pada energi $100\text{ TeV}$. (Jawaban: $L = c E (\tau/m) = (3\times 10^8)(10^{14})(10) = 3\times 10^{23}\text{ m} \approx 9{,}7\text{ Mpc}$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model Majoron secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi astrofisika dan fisika partikel dasar.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor dilatasi Lorentz $\gamma = E/m$ saat menilai jarak tempuh neutrino.</p>
  </details>
  <details>
  <summary><h3>E. Pratinjau Neutrino Steril dan Osilasi Materi Bumi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan resonansi materi MSW energi TeV dengan pencarian neutrino steril massa eV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif efek resonansi materi bagi antineutrino muon yang menembus Bumi.</p>
  <h4>Poin bahasan</h4><p>Pembatasan parameter pencampuran steril dari spektrum sudut zenit neutrino atmosferik (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala energi resonansi MSW eV di mantel Bumi sekitar beberapa TeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan pembaca ke Buku 12 untuk penurunan formal efek MSW dan matriks PMNS $4\times 4$ (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa defisit tajam antineutrino pada sudut zenit tertentu menjadi ciri khas neutrino steril. Contoh angka: batas fluks sudut pada $100\text{ TeV}$ untuk $1\text{ yr}$ observasi sebanding $1/\sqrt{T}$.</p>
  <h4>Batas Cakupan</h4><p>Matriks osilasi lengkap dialihkan ke Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantar astronomi multi-pembawa pesan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efek resonansi MSW eV dengan resonansi Glashow $6{,}32\text{ PeV}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Astronomi Multi-Pembawa Pesan dan Tindak Lanjut Global</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas koordinasi pengamatan antara teleskop neutrino (IceCube, ANTARES) dan observatorium foton serta gelombang gravitasi.</p>
  <details>
  <summary><h3>A. Arsitektur Jaringan Peringatan Real-Time (GCN dan AMON)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan distribusi otomatis kandidat neutrino energi tinggi dalam hitungan detik ke seluruh dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai alur kerja dari pemicu detektor hingga pemotretan teleskop tindak lanjut.</p>
  <h4>Poin bahasan</h4><p>Sistem TAToO ANTARES; jalur siaran global; klasifikasi peringatan track energi tinggi (Ageron et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Target latensi pengiriman pesan peringatan: puluhan detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan parameter minimal sebuah alert (RA, Dec, error radius, energi, probabilitas astrofisika) (Ageron et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan mengapa error radius $< 1^\circ$ krusial bagi teleskop optik bermedan pandang sempit. Contoh angka: lingkaran galat <em>track</em> berjari-jari $0{,}5^\circ$ ($\Omega \approx 0{,}79\text{ deg}^2$) memuat galaksi kandidat $900\times$ lebih sedikit dibanding lingkaran galat <em>shower</em> $15^\circ$ ($\Omega \approx 707\text{ deg}^2$).</p>
  <h4>Batas Cakupan</h4><p>Detail teknis protokol VOEvent tidak diperluas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan TAToO Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh pesan peringatan neutrino pasti memiliki probabilitas $100\%$ berasal dari astrofisika.</p>
  </details>
  <details>
  <summary><h3>B. Koinsidensi Neutrino dengan Sinar Gamma (Fermi-LAT dan IACT)</h3></summary>
  <p><strong>Catatan:</strong> Menguji hubungan waktu dan arah antara ledakan blazar/GRB dan kedatangan neutrino.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan korelasi signifikan dari kebetulan statistik acak.</p>
  <h4>Poin bahasan</h4><p>Pencocokan waktu ledakan sinar gamma; perbandingan energi emisi gamma dan neutrino (Ageron et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Instrumen mitra utama: Fermi-LAT (GeV), MAGIC/H.E.S.S./VERITAS (TeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai-p gabungan antara kesamaan posisi spasial dan kesamaan jendela waktu ledakan (Ageron et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa ketiadaan ledakan gamma pada saat kedatangan neutrino tidak selalu meniadakan sumber astrofisika (sumber opak). Contoh angka: koreksi waktu tiba DOM $\pm 2\text{ ns}$ setara ketidakpastian lintasan cahaya $\pm 0{,}46\text{ m}$ di es.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus blazar spesifik pasca-2017 hanya disebut sebagai konteks lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali keterbatasan horizon foton Bab 1.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira sebuah ledakan optik di dalam lingkaran galat $10^\circ$ sudah membuktikan koinsidensi fisik.</p>
  </details>
  <details>
  <summary><h3>C. Pencarian Koinsidensi dengan Gelombang Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan potensi deteksi bersama penggabungan bintang neutron atau lubang hitam dengan neutrino.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan skala waktu jendela pencarian ($\pm 500\text{ s}$) untuk sumber transien bersama.</p>
  <h4>Poin bahasan</h4><p>Kombinasi peta langit gelombang gravitasi yang lebar dengan arah tajam track neutrino (Ageron et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela waktu koinsidensi standar sekitar $1000\text{ s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan peta probabilitas langit gelombang gravitasi dengan PSF neutrino untuk mempersempit lokasi tindak lanjut teleskop optik (Ageron et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung laju kebetulan acak apabila satu kejadian neutrino terjadi dalam jendela $1000\text{ s}$ pada laju harian $1\text{ kejadian/hari}$ ($1{,}16\%$).</p>
  <h4>Batas Cakupan</h4><p>Fisika gelombang gravitasi sendiri di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan peran neutrino dalam triangulasi langit multi-pembawa pesan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggabungan dua lubang hitam vakum selalu memancarkan neutrino energi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Supernova Runtuh Inti (CCSN) dan Pemantauan Derau Kolektif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kemampuan tak terduga IceCube dan ANTARES menangkap ledakan neutrino energi MeV dari supernova galaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kenaikan kolektif laju hit gelap seluruh PMT selama beberapa detik.</p>
  <h4>Poin bahasan</h4><p>Reaksi $\bar{\nu}_e + p \to n + e^+$ menghasilkan kilatan redup lokal; kepekaan tinggi pada supernova Bima Sakti (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi waktu pengamatan supernova beberapa milidetik; jangkauan hingga Awan Magellan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung signifikansi kenaikan kolektif laju hit pada $5.160$ DOM apabila setiap DOM naik $10\text{ Hz}$ dalam jendela $1\text{ s}$ (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa IceCube sanggup melihat profil waktu supernova sangat rinci meski tidak dapat merekonstruksi arah tunggal setiap neutrino MeV. Contoh angka: kenaikan kolektif $10\text{ Hz}$ per DOM pada $5.160$ DOM selama $1\text{ s}$ menghasilkan $\Delta N = 51.600$ hit di atas derau latar $5.160\times 500\text{ Hz} = 2{,}58\times 10^6$, sehingga $\text{SNR} = 51.600/\sqrt{2{,}58\times 10^6} \approx 32{,}1\sigma$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi ledakan inti supernova tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Pelengkap rentang energi rendah di luar fokus utama TeV–PeV.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap neutrino supernova MeV menghasilkan trek Cherenkov panjang antar-string.</p>
  </details>
  <details>
  <summary><h3>E. Kebijakan Data Terbuka dan Reprodusibilitas Publik</h3></summary>
  <p><strong>Catatan:</strong> Mengulas peran pelepasan katalog kejadian dan area efektif publik dalam mempercepat astrofisika global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi jenis produk data minimum yang diperlukan untuk menguji ulang model teoretis.</p>
  <h4>Poin bahasan</h4><p>Tabel 28 kejadian publik IceCube 2013; fungsi area efektif digital; kolaborasi komunitas (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter publik per kejadian: $E_{\text{dep}}$, RA, Dec, error sudut, topologi, dan MJD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel publik untuk mereproduksi perkiraan rasio track/shower dan peta distribusi deklinasi (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan mengapa keterbukaan galat sudut dan matriks respons lebih penting daripada sekadar merilis koordinat tunggal. Contoh angka: dengan efisiensi deteksi global $99\%$ <em>uptime</em> (Aartsen et al., 2017), $365\text{ hari}$ kalender menghasilkan $361{,}4\text{ hari}$ hidup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data arsip eksternal.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek operasional menuju sintesis perbandingan dan masa depan Bab 18–19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tabel kejadian publik tanpa memperhatikan batas energi dan bias topologi sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Generasi Baru: KM3NeT, IceCube-Gen2, dan Baikal-GVD</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau perkembangan penerus langsung ANTARES dan IceCube untuk memetakan arah masa depan astronomi neutrino energi tinggi.</p>
  <details>
  <summary><h3>A. Dari ANTARES ke KM3NeT (ORCA dan ARCA)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan inovasi modul optik multi-PMT digital pada penerus Laut Mediterania.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan 31 PMT 3 inci di dalam satu bola kaca DOM.</p>
  <h4>Poin bahasan</h4><p>ARCA untuk astronomi energi tinggi ($\sim 1\text{ km}^3$); ORCA untuk fisika osilasi atmosferik (ANTARES Collaboration, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi arah lokal foton dan penolakan latar $^{40}\text{K}$ dengan koinsidensi intra-DOM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kemampuan penekanan derau $^{40}\text{K}$ antara PMT 10 inci tunggal ANTARES dan multi-PMT KM3NeT (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa struktur multi-PMT membantu identifikasi sudut datang foton secara lebih tajam. Contoh angka: KM3NeT/ARCA menargetkan volume instrumen $\sim 1\text{ km}^3$ dengan resolusi sudut <em>track</em> $\sim 0{,}1^\circ\text{–}0{,}2^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Jadwal konstruksi dinamis tidak dikunci sebagai fakta mutlak.</p>
  <h4>Keterkaitan</h4><p>Kelanjutan alami dari Bab 6 (ANTARES).</p>
  <h4>Kesalahan umum</h4><p>Mengira ORCA dan ARCA memiliki jarak kisi string yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Visi Perluasan IceCube-Gen2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep peningkatan volume optik hingga sekitar delapan kali lipat IceCube saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan peningkatan volume terhadap peningkatan laju penemuan sumber titik.</p>
  <h4>Poin bahasan</h4><p>Jarak antar-string lebih lebar untuk energi PeV–EeV; penambahan komponen antena radio untuk neutrino GZK (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan sensitivitas sumber titik hingga faktor beberapa kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penskalaan laju kejadian terhadap volume efektif dan waktu hidup pengamatan (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa jarak kisi lebih renggang di Gen2 mengorbankan ambang energi rendah demi volume raksasa. Contoh angka: perluasan ke $\sim 8\text{ km}^3$ menaikkan laju <em>track</em> PeV sekitar $5\text{–}10\times$ dibanding IceCube standar.</p>
  <h4>Batas Cakupan</h4><p>Rincian anggaran dan jadwal instalasi berada di luar cakupan teknis.</p>
  <h4>Keterkaitan</h4><p>Kelanjutan alami dari Bab 5 (IceCube).</p>
  <h4>Kesalahan umum</h4><p>Mengira peningkatan volume delapan kali otomatis menurunkan ambang energi deteksi.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Radio Askaryan untuk Neutrino EeV</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan prinsip emisi pulsa radio koheren pada energi ekstrem $> 10^{17}\text{ eV}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa gelombang radio unggul atas cahaya optik pada skala jarak kilometer.</p>
  <h4>Poin bahasan</h4><p>Panjang atenuasi radio di es Kutub Selatan ($\sim 1\text{ km}$) jauh melampaui cahaya optik ($\sim 100\text{ m}$) (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Pita frekuensi emisi Askaryan sekitar ratusan MHz hingga $\sim 1\text{ GHz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio jarak antar-stasiun antena radio ($\sim 1\text{ km}$) terhadap kisi optik DOM ($125\text{ m}$) (Gaisser et al., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa volume efektif ratusan kilometer kubik hanya ekonomis dicapai lewat deteksi radio. Contoh angka: panjang atenuasi gelombang radio di es kutub ($\sim 1\text{ km}$) sepuluh kali lebih panjang dibanding cahaya optis ($\sim 100\text{ m}$), memungkinkan spasi stasiun yang jauh lebih lebar.</p>
  <h4>Batas Cakupan</h4><p>Detail pemrosesan sinyal antena tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta spektrum energi ekstrem Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efek Askaryan efektif untuk mendeteksi neutrino energi rendah GeV–TeV.</p>
  </details>
  <details>
  <summary><h3>D. Baikal-GVD dan P-ONE sebagai Jaringan Global</h3></summary>
  <p><strong>Catatan:</strong> Meninjau peran danau air tawar dalam Baikal dan konsep pantai Pasifik dalam cakupan penuh langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan air tawar dalam bebas peluruhan $^{40}\text{K}$.</p>
  <h4>Poin bahasan</h4><p>Kedalaman Danau Baikal; koordinasi cakupan seluruh $4\pi\text{ sr}$ secara real-time antar-belahan bumi (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan laju derau optik alami dibanding air laut asin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan lintang geografis berbagai observatorium global untuk mengevaluasi cakupan cakrawala instan setiap jam (ANTARES Collaboration, 2011; Agostini et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Diskusikan mengapa banyak observatorium di lintang berbeda memperbesar peluang menangkap kejadian transien pendek. Contoh angka: P-ONE di lepas pantai Vancouver direncanakan pada kedalaman $\sim 2.660\text{ m}$ dengan struktur tali optis modular (Agostini et al., 2020).</p>
  <h4>Batas Cakupan</h4><p>Status operasional spesifik per tahun tidak dijadikan klaim tetap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif kolaborasi global Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu teleskop di Kutub Selatan saja sudah memadai untuk resolusi sub-derajat seluruh langit selatan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Tantangan Terbuka Astronomi Neutrino</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar pertanyaan kunci yang belum terjawab pada era awal penemuan PeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan tiga agenda riset utama astrofisika neutrino energi tinggi.</p>
  <h4>Poin bahasan</h4><p>Identifikasi sumber mayoritas fluks difus; pengukuran presisi resonansi Glashow; penentuan rasio rasa presisi (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pilar: asal-usul sumber, bentuk spektrum energi tinggi, dan fisika rasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaitkan setiap pertanyaan terbuka dengan kebutuhan statistik kejadian dan ketajaman sudut (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Rancang secara singkat kriteria bukti statistik minimum ($5\sigma$ post-trial) untuk mengonfirmasi sumber titik neutrino pertama. Contoh angka: kombinasi jaringan global menambah cakupan langit penuh ($4\pi\text{ sr}$) setiap saat tanpa celah buta.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuat klaim spekulatif di luar sumber rujukan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bab sintesis akhir Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penemuan fluks difus 2013 langsung menyelesaikan seluruh misteri asal-usul sinar kosmik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Arsitektur dan Jembatan menuju Osilasi Neutrino</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh rantai fisis dan teknis astronomi neutrino energi tinggi serta menjembatani langsung ke Buku 12.</p>
  <details>
  <summary><h3>A. Matriks Perbandingan Terpadu IceCube versus ANTARES</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ringkasan perbandingan akhir di seluruh dimensi instrumen, optika, dan sains.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyimpulkan keunggulan dan keterbatasan kedua observatorium dari satu tabel terpadu.</p>
  <h4>Poin bahasan</h4><p>Medium, kedalaman, jumlah OM, sudut Cherenkov ($40{,}24^\circ$ vs $41{,}73^\circ$), keluaran foton ($318{,}9$ vs $338{,}6\text{ /cm}$), laju derau, dan resolusi sudut (ANTARES Collaboration, 2011; IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan 7 parameter utama terverifikasi dari Bab 3–12.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pilihan observatorium paling cocok berdasarkan energi, rasa, dan deklinasi langit sumber (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan kembali mengapa penggabungan kedua observatorium menutup celah sensitivitas langit utara dan selatan. Contoh angka: rasio $N_{\text{sinyal}}/N_{\text{latar}}$ untuk $17{,}4/10{,}6 \approx 1{,}64$ menjadi tolok ukur keberhasilan penemuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan matematis bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Sintesis menyeluruh seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Menilai mutu teleskop dari satu metrik tunggal seperti volume atau resolusi sudut saja.</p>
  </details>
  <details>
  <summary><h3>B. Rantai Lengkap dari Percepatan Sumber hingga Peta Langit</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur kausal fisika mulai dari proton di sumber astrofisika sampai nilai-p pada peta langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan enam tahapan: Fermi/Hillas $\to$ pp/$p\gamma$ $\to$ osilasi $\to$ interaksi CC/NC $\to$ Cherenkov $\to$ likelihood.</p>
  <h4>Poin bahasan</h4><p>Konsistensi hukum pangkat $E^{-2}$, batas Waxman-Bahcall, dan rasio rasa $(1:1:1)$ (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram konseptual 6 tahap end-to-end.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri satu neutrino PeV hipotetis dari guncangan AGN hingga menghasilkan 5000 fotoelektron di IceCube (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi setiap kehilangan faktor energi di sepanjang rantai: $E_p \approx 20 E_\nu \to E_{\text{dep}} \le E_\nu$. Contoh angka: pada energi $10\text{ PeV}$, laju kejadian turun menjadi $\sim 0{,}1\times$ dibandingkan $1\text{ PeV}$ pada spektrum $E^{-2}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah sumber baru di luar Daftar Pustaka Primer.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 1 hingga Bab 17 dalam satu narasi koheren.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap tahapan rantai bersifat deterministik tanpa fluktuasi statistik.</p>
  </details>
  <details>
  <summary><h3>C. Checklist Validasi Analisis dan Pencegahan Bias</h3></summary>
  <p><strong>Catatan:</strong> Memberikan daftar periksa metodologis baku sebelum mempublikasikan klaim sinyal neutrino kosmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kelengkapan blind analysis, kontrol latar data-driven, dan koreksi look-elsewhere.</p>
  <h4>Poin bahasan</h4><p>Syarat livetime efektif, verifikasi bayangan Bulan, profil sistematis, dan pembebasan data publik (IceCube Collaboration, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>6 pos pemeriksaan mutu wajib analisis astropartikel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist ini saat menelaah paper eksperimen neutrino energi tinggi terbaru (ANTARES Collaboration, 2011).</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi sebuah klaim hipotesis kelebihan 3 kejadian dengan $p_{\text{lokal}}=0{,}01$ tanpa koreksi seluruh langit. Contoh angka: koreksi faktor percobaan (*trials factor*) $N = 500$ pada nilai $p_{\text{lokal}} = 10^{-4}$ menghasilkan $p_{\text{global}} = 1 - (1 - 10^{-4})^{500} \approx 0{,}049$.</p>
  <h4>Batas Cakupan</h4><p>Dirancang untuk studi astropartikel berbasis likelihood.</p>
  <h4>Keterkaitan</h4><p>Merangkum budaya rigor ilmiah Bab 8, 9, 11, 13, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui klaim penemuan hanya dari nilai-p lokal tanpa menguji faktor percobaan.</p>
  </details>
  <details>
  <summary><h3>D. Glosarium Notasi dan Istilah Inti</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh simbol dan akronim teknis utama yang digunakan dalam Buku 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menavigasi kembali istilah seperti CC, NC, HESE, DOM, ARS, SMT, PSF, TS, dan TAToO.</p>
  <h4>Poin bahasan</h4><p>Konsistensi satuan SI/astrofisika ($\text{GeV}, \text{TeV}, \text{PeV}, \text{g/cm}^2, \text{sr}$) (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi utama $\theta_C, L_{\text{int}}, A_{\text{eff}}, E_{\text{dep}}, E_{\text{Glashow}}, \text{TS}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai daftar notasi sebagai rujukan cepat saat membaca literatur primer IceCube dan ANTARES (Knoll, 2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji pemahaman dengan menerjemahkan tiga kalimat abstrak publikasi IceCube 2013 ke bahasa Indonesia baku tanpa menghilangkan istilah teknis. Contoh angka: konversi energi $1\text{ PeV} = 10^{15}\text{ eV} \approx 1{,}602\times 10^{-4}\text{ J}$, dan $A_{\text{eff}} = 1\text{ m}^2 = 10^4\text{ cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang daftar pustaka awal.</p>
  <h4>Keterkaitan</h4><p>Memudahkan transisi studi ke Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah area efektif ($A_{\text{eff}}$) dengan volume efektif ($V_{\text{eff}}$).</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Buku 12: Osilasi Neutrino dan Matriks PMNS</h3></summary>
  <p><strong>Catatan:</strong> Membuka gerbang konseptual dari deteksi neutrino energi tinggi menuju fisika massa dan pencampuran rasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa asumsi equipartisi $(1:1:1)$ di Buku 11 memerlukan teori osilasi kuantum penuh di Buku 12.</p>
  <h4>Poin bahasan</h4><p>Transisi dari perataan fase kosmologis menuju osilasi koheren jarak pendek/menengah; prasyarat sudut pencampuran $\theta_{12}, \theta_{23}, \theta_{13}$ (Gaisser et al., 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Kaitan $\bar{P}_{\alpha\beta} = \sum_i |U_{\alpha i}|^2 |U_{\beta i}|^2$ menuju formalisme penuh matriks $U_{\text{PMNS}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan lima pertanyaan fisika neutrino dari Buku 11 yang jawabannya dituntaskan di Buku 12 (IceCube Collaboration, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Susun ringkasan satu paragraf yang menghubungkan peran DeepCore (IceCube) dan ORCA (KM3NeT) dalam mengukur parameter osilasi atmosferik. Contoh angka: arsip observasi multi-dekade ($10\text{ tahun}$) menurunkan galat statistik $\propto 1/\sqrt{10} \approx 0{,}316$ ($68{,}4\%$ lebih presisi).</p>
  <h4>Batas Cakupan</h4><p>Derivasi osilasi dua/tiga rasa dan fase CP tidak dimulai di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup secara utuh Buku 11 dan menyerahkan estafet ke Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap osilasi neutrino kosmik jarak jauh masih menunjukkan pola gelombang sinus koheren terhadap $L/E$.</p>
  </details>
</details>

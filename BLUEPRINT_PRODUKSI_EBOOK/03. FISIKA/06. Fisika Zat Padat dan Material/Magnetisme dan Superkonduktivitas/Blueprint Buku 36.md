<h1>Spintronics dan Magnetoresistensi: GMR dan TMR</h1>

<p><strong>Bidang:</strong> 03. FISIKA | <strong>Cabang:</strong> Fisika Zat Padat dan Material | <strong>Rumpun:</strong> Magnetisme dan Superkonduktivitas | <strong>Identitas:</strong> Buku 36 (ID #261)</p>
<p><strong>Sasaran Pembaca:</strong> Mahasiswa fisika zat padat, teknik elektro, dan ilmu material tingkat sarjana atas maupun pascasarjana yang telah memahami dasar feromagnetisme dan transport elektron.</p>
<p><strong>Konvensi Satuan:</strong> Satuan SI (ohm &Omega;, tesla T, ampere A, meter m, watt W, joule J, kelvin K) disertai satuan praktis nm, &Aring;, meV, eV, dan &Omega;&middot;&mu;m<sup>2</sup> untuk produk resistansi-luas (RA) sambungan terowongan magnetik.</p>
<p><strong>Batas Cakupan:</strong> Membahas transport elektron bergantung spin, model dua-arus Mott, hamburan antarmuka magnetik, magnetoresistensi raksasa (GMR) pada geometri CIP dan CPP, katup spin (<em>spin valve</em>) dan <em>exchange bias</em>, magnetoresistensi terowongan (TMR) pada penghalang Al<sub>2</sub>O<sub>3</sub> dan MgO (001), torsi transfer spin (STT), torsi spin-orbit (SOT), memori magnetik acak (MRAM: Toggle, STT-MRAM, SOT-MRAM), serta kepala baca cakram keras (<em>hard disk read head</em>). Buku ini <strong>TIDAK</strong> membahas dinamika gerak dinding domain (<em>domain wall motion</em>) lebih lanjut maupun mekanisme pemasangan superkonduktor (Buku 34&ndash;35).</p>
<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li>Bandyopadhyay, S., &amp; Cahay, M. (2015). <em>Introduction to Spintronics</em> (2nd ed.). CRC Press. ISBN 978-1-482-25556-0.</li>
  <li>Chappert, C., Fert, A., &amp; Van Dau, F. N. (2007). The emergence of spin electronics in data storage. <em>Nature Materials</em>, 6(11), 813&ndash;823. DOI: 10.1038/nmat2024.</li>
  <li>Fert, A., &amp; Van Dau, F. N. (2019). Spintronics, from giant magnetoresistance to magnetic skyrmions and topological insulators. <em>Comptes Rendus Physique</em>, 20(7&ndash;8), 817&ndash;831. DOI: 10.1016/j.crhy.2019.05.020.</li>
</ul>

<h2>Daftar Bab Buku 36</h2>

<details>
<summary><h2>Bab 1: Pengantar Spintronics dan Sejarah Magnetoresistensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan paradigma pemanfaatan derajat kebebasan spin elektron di samping muatan listrik, dari AMR klasik menuju terobosan Nobel GMR 1988.</p>
  <details>
  <summary><h3>A. Dari Elektronika Muatan ke Elektronika Spin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas dari elektronika muatan ke elektronika spin pada kajian pengantar spintronics dan sejarah magnetoresistensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan prinsip dasar elektronika konvensional berbasis muatan listrik dengan spintronics yang memanfaatkan spin naik (&uarr;) dan spin turun (&darr;).</p>
  <h4>Poin bahasan</h4><ul><li>Elektronika CMOS memanipulasi aliran muatan listrik e tanpa membedakan orientasi spin elektron.</li><li>Spintronics menambahkan variabel intrinsik momen magnetik spin (&mu;<sub>s</sub> = &minus;g&mu;<sub>B</sub>S/&hbar;) untuk penyimpanan dan pengolahan informasi non-volatil.</li><li>Keunggulan utama meliputi konsumsi daya siaga mendekati nol dan ketahanan radiasi tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Spin elektron: s<sub>z</sub> = &plusmn;&hbar;/2; magneton Bohr &mu;<sub>B</sub> = 9,274 &times; 10<sup>&minus;24</sup> J/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi pemisahan Zeeman antara spin naik dan spin turun dalam medan magnet luar B = 1,0 T. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 1, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan g &approx; 2, energi pemisahan Zeeman adalah &Delta;E<sub>Z</sub> = g&mu;<sub>B</sub>B = 2 &times; 9,274 &times; 10<sup>&minus;24</sup> &times; 1,0 = 1,855 &times; 10<sup>&minus;23</sup> J (setara 0,116 meV). Pada suhu ruang (k<sub>B</sub>T = 25,8 meV), &Delta;E<sub>Z</sub> jauh lebih kecil daripada k<sub>B</sub>T sehingga logam normal tidak terpolarisasi spin secara spontan. Latihan: hitung B yang diperlukan agar &Delta;E<sub>Z</sub> = 1,0 meV (hasil: 8,63 T).</p>
  <h4>Batas Cakupan</h4><p>Fisika kuantum qubit spin tunggal pada titik kuantum tidak dibahas pada buku ini.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada dasar feromagnetisme (Buku 32) dan menjadi landasan langsung bagi Subbab B (Magnetoresistensi Anisotropik (AMR) sebagai Pendahulu).</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi pemisahan Zeeman luar sebesar 1 T sudah cukup untuk mempolarisasi spin logam normal pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>B. Magnetoresistensi Anisotropik (AMR) sebagai Pendahulu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas magnetoresistensi anisotropik (amr) sebagai pendahulu pada kajian pengantar spintronics dan sejarah magnetoresistensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas efek AMR yang ditemukan Lord Kelvin (1857) dan dipakai pada kepala baca cakram keras generasi awal sebelum GMR.</p>
  <h4>Poin bahasan</h4><ul><li>AMR timbul akibat kopling spin-orbit yang membuat hamburan elektron bergantung sudut &theta; antara arus I dan magnetisasi M.</li><li>Resistivitas maksimum terjadi saat I sejajar M (&rho;<sub>&parallel;</sub>) dan minimum saat I tegak lurus M (&rho;<sub>&perp;</sub>).</li><li>Amplitudo AMR pada paduan Permalloy (Ni<sub>80</sub>Fe<sub>20</sub>) pada suhu ruang hanya berkisar 1%&ndash;3%.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&rho;(&theta;) = &rho;<sub>&perp;</sub> + (&rho;<sub>&parallel;</sub> &minus; &rho;<sub>&perp;</sub>) cos<sup>2</sup>(&theta;); AMR = (&rho;<sub>&parallel;</sub> &minus; &rho;<sub>&perp;</sub>) / &rho;<sub>&perp;</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai resistivitas pada sudut &theta; = 45&deg; dan persentase AMR dari data film Permalloy. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika &rho;<sub>&perp;</sub> = 20,0 &mu;&Omega;&middot;cm dan &rho;<sub>&parallel;</sub> = 20,5 &mu;&Omega;&middot;cm, maka AMR = (0,5/20,0) &times; 100% = 2,5%. Pada &theta; = 45&deg; (cos<sup>2</sup>45&deg; = 0,5), diperoleh &rho;(45&deg;) = 20,25 &mu;&Omega;&middot;cm. Latihan: hitung &rho;(60&deg;) dengan data sama (hasil: 20,125 &mu;&Omega;&middot;cm).</p>
  <h4>Batas Cakupan</h4><p>AMR dibahas sebatas pembanding sejarah terhadap lompatan sinyal GMR dan TMR.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Dari Elektronika Muatan ke Elektronika Spin) dan menjadi landasan langsung bagi Subbab C (Penemuan GMR 1988 oleh Fert dan Grünberg).</p>
  <h4>Kesalahan umum</h4><p>Mengacaukan ketergantungan sudut relatif arus-magnetisasi (AMR) dengan orientasi relatif dua lapisan feromagnetik (GMR/TMR).</p>
  </details>
  <details>
  <summary><h3>C. Penemuan GMR 1988 oleh Fert dan Grünberg</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas penemuan gmr 1988 oleh fert dan grünberg pada kajian pengantar spintronics dan sejarah magnetoresistensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menceritakan penemuan independen efek magnetoresistensi raksasa pada multilapis Fe/Cr oleh kelompok Albert Fert dan Peter Grünberg.</p>
  <h4>Poin bahasan</h4><ul><li>Kelompok Fert mengamati penurunan resistansi ~50% pada superkisi (Fe/Cr)<sub>n</sub> pada suhu 4,2 K dalam medan ~2 T.</li><li>Kelompok Grünberg secara paralel melaporkan efek ~1,5% pada trilapis Fe/Cr/Fe pada suhu ruang.</li><li>Penemuan ini meraih Penghargaan Nobel Fisika 2007 karena membuka era penyimpanan magnetik berkerapatan tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>GMR = (R<sub>AP</sub> &minus; R<sub>P</sub>) / R<sub>P</sub> (definisi optimis) atau (R<sub>AP</sub> &minus; R<sub>P</sub>) / R<sub>AP</sub> (definisi konservatif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan nilai GMR antara definisi pembagi R<sub>P</sub> dan pembagi R<sub>AP</sub> untuk superkisi Fe/Cr. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R<sub>AP</sub> = 1,80 &Omega; dan R<sub>P</sub> = 1,00 &Omega;, maka GMR<sub>P</sub> = (1,80&minus;1,00)/1,00 = 80%, sedangkan GMR<sub>AP</sub> = (1,80&minus;1,00)/1,80 = 44,4%. Latihan: jika GMR<sub>P</sub> = 100%, berapa persen nilai GMR<sub>AP</sub>? (hasil: 50%).</p>
  <h4>Batas Cakupan</h4><p>Rincian fabrikasi vakum MBE ultra-tinggi dibahas ringkas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Magnetoresistensi Anisotropik (AMR) sebagai Pendahulu) dan menjadi landasan langsung bagi Subbab D (Magnetoresistensi Biasa (OMR) dan Efek Gaya Lorentz).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua nilai GMR dari makalah berbeda tanpa memeriksa apakah pembagi rumusnya R<sub>P</sub> atau R<sub>AP</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Magnetoresistensi Biasa (OMR) dan Efek Gaya Lorentz</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas magnetoresistensi biasa (omr) dan efek gaya lorentz pada kajian pengantar spintronics dan sejarah magnetoresistensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan magnetoresistensi orbital biasa (OMR) pada logam non-magnetik dari magnetoresistensi spin (GMR/TMR).</p>
  <h4>Poin bahasan</h4><ul><li>OMR berasal dari pembelokan lintasan elektron oleh gaya Lorentz F = &minus;e(v &times; B) sehingga memperpanjang jalur hamburan efektif.</li><li>Pada logam sederhana, OMR bernilai positif (&Delta;&rho; &gt; 0) dan mengikuti penskalaan hukum Kohler &Delta;&rho;/&rho;<sub>0</sub> = f(B/&rho;<sub>0</sub>).</li><li>Pada suhu ruang dan medan lemah (&lt;0,1 T), OMR umumnya jauh lebih kecil daripada GMR atau TMR.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan Kohler: &Delta;&rho;(B) / &rho;<sub>0</sub> &approx; (&omega;<sub>c</sub>&tau;)<sup>2</sup> = (&mu;B)<sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan besar OMR logam tembaga pada suhu ruang dalam medan magnet 0,1 T dibanding sinyal GMR katup spin. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 1, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Mobilitas elektron Cu pada 300 K adalah &mu; &approx; 3,2 &times; 10<sup>&minus;3</sup> m<sup>2</sup>/(V&middot;s). Pada B = 0,1 T, &mu;B = 3,2 &times; 10<sup>&minus;4</sup> sehingga OMR &approx; (&mu;B)<sup>2</sup> = 1,0 &times; 10<sup>&minus;7</sup> (0,00001%), sangat kecil dibanding GMR ~10% pada medan sama. Latihan: hitung OMR jika B dinaikkan ke 10 T (hasil: 0,10%).</p>
  <h4>Batas Cakupan</h4><p>Magnetoresistensi kuantum Shubnikov-de Haas pada suhu kriogenik berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Penemuan GMR 1988 oleh Fert dan Grünberg) dan menjadi landasan langsung bagi Subbab E (Peta Jalan Evolusi: GMR, TMR, MRAM, dan Spintronics Modern).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kenaikan resistansi positif logam non-magnetik dalam medan 5 T sebagai efek spintronics.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Evolusi: GMR, TMR, MRAM, dan Spintronics Modern</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peta jalan evolusi: gmr, tmr, mram, dan spintronics modern pada kajian pengantar spintronics dan sejarah magnetoresistensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan kronologi transisi dari GMR (1988) ke katup spin komersial (1997), TMR AlO<sub>x</sub> (1995), TMR MgO raksasa (2004), hingga STT/SOT-MRAM.</p>
  <h4>Poin bahasan</h4><ul><li>Dalam kurang dari 10 tahun sejak penemuannya, GMR sudah masuk ke produksi massal kepala baca cakram keras (1997).</li><li>Penerobosan penghalang kristal MgO(001) pada 2004 mendongkrak TMR suhu ruang di atas 200% hingga &gt;600%.</li><li>Evolusi berikutnya membalik magnetisasi secara elektrik menggunakan arus terpolarisasi spin (STT dan SOT).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio lonjakan industri: AMR (~2%) &rarr; GMR (~10&ndash;20%) &rarr; TMR MgO (&gt;200%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun garis waktu 5 tonggak utama spintronics penyimpanan data beserta nilai rasio MR tipikal suhu ruang. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan rasio resistansi dari kepala baca AMR (2%) ke GMR katup spin (15%) memberi penguatan sinyal 7,5 kali, lalu ke TMR MgO (200%) memberi penguatan tambahan 13,3 kali (total 100 kali terhadap AMR). Latihan: hitung faktor penguatan jika MR naik dari 15% ke 600% (hasil: 40 kali).</p>
  <h4>Batas Cakupan</h4><p>Skyrmion magnetik dan isolator topologis disinggung sekilas pada bab penutup.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Magnetoresistensi Biasa (OMR) dan Efek Gaya Lorentz) dan menjadi landasan langsung bagi Bab 2 (Model Dua-Arus Mott dan Polarisasi Spin dalam Logam Feromagnetik).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan teknologi TMR sepenuhnya menggantikan fisika GMR tanpa melihat aplikasi sensor medan magnet linear dan otomotif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Dua-Arus Mott dan Polarisasi Spin dalam Logam Feromagnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan landasan teoretis utama spintronics: pemisahan arus menjadi dua kanal spin paralel dan perbedaan rapat keadaan (DOS) di energi Fermi.</p>
  <details>
  <summary><h3>A. Model Dua-Arus Mott dan Panjang Difusi Spin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas model dua-arus mott dan panjang difusi spin pada kajian model dua-arus mott dan polarisasi spin dalam logam feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hipotesis Mott (1936) bahwa pada suhu di bawah T<sub>C</sub>, elektron spin-mayoritas dan spin-minoritas mengalir hampir independen.</p>
  <h4>Poin bahasan</h4><ul><li>Jika laju hamburan pembalik spin (spin-flip) jauh lebih lambat daripada hamburan momentum (&tau;<sub>sf</sub> &gt;&gt; &tau;<sub>p</sub>), arus terbagi ke dua kanal paralel: &uarr; dan &darr;.</li><li>Total konduktivitas adalah jumlah &sigma; = &sigma;<sub>&uarr;</sub> + &sigma;<sub>&darr;</sub>, atau resistivitas paralel R = (R<sub>&uarr;</sub>R<sub>&darr;</sub>)/(R<sub>&uarr;</sub> + R<sub>&darr;</sub>).</li><li>Skala panjang pencampuran spin ditandai panjang difusi spin l<sub>sf</sub> = &radic;(D&tau;<sub>sf</sub>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&rho; = (&rho;<sub>&uarr;</sub> &rho;<sub>&darr;</sub>) / (&rho;<sub>&uarr;</sub> + &rho;<sub>&darr;</sub>); l<sub>sf</sub> = &radic;(D &tau;<sub>sf</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung resistivitas total dan rasio asimetri arus spin dari dua kanal resistivitas paralel. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kanal spin-mayoritas memiliki &rho;<sub>&uarr;</sub> = 5 &mu;&Omega;&middot;cm dan kanal minoritas &rho;<sub>&darr;</sub> = 45 &mu;&Omega;&middot;cm, maka &rho;<sub>total</sub> = (5 &times; 45)/(5 + 45) = 4,5 &mu;&Omega;&middot;cm. Arus mayoritas menyumbang 45/(5+45) = 90% dari arus total. Latihan: hitung &rho;<sub>total</sub> jika &rho;<sub>&uarr;</sub> = 10 &mu;&Omega;&middot;cm dan &rho;<sub>&darr;</sub> = 30 &mu;&Omega;&middot;cm (hasil: 7,5 &mu;&Omega;&middot;cm).</p>
  <h4>Batas Cakupan</h4><p>Pada suhu mendekati suhu ruang, pencampuran spin oleh magnon mulai menggandeng kedua kanal.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 1 (Pengantar Spintronics dan Sejarah Magnetoresistensi) dan menjadi landasan langsung bagi Subbab B (Rapat Keadaan (DOS) Terbelah-Pertukaran pada Fe, Co, dan Ni).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan resistivitas kedua kanal spin secara seri (&rho;<sub>&uarr;</sub> + &rho;<sub>&darr;</sub>) alih-alih secara paralel.</p>
  </details>
  <details>
  <summary><h3>B. Rapat Keadaan (DOS) Terbelah-Pertukaran pada Fe, Co, dan Ni</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas rapat keadaan (dos) terbelah-pertukaran pada fe, co, dan ni pada kajian model dua-arus mott dan polarisasi spin dalam logam feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa logam transisi 3d memiliki konduktivitas bergantung spin melalui pita d yang terbelah oleh interaksi pertukaran Stoner.</p>
  <h4>Poin bahasan</h4><ul><li>Pada feromagnet 3d, pita d-mayoritas terisi penuh atau hampir penuh di bawah energi Fermi E<sub>F</sub>, sedangkan pita d-minoritas memotong E<sub>F</sub>.</li><li>Elektron konduksi s yang cepat sering terhambur ke keadaan kosong pita d (hamburan s-d).</li><li>Akibatnya kanal minoritas (DOS d tinggi di E<sub>F</sub>) mengalami hamburan jauh lebih kuat daripada kanal mayoritas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Polarisasi spin DOS: P<sub>DOS</sub> = [D<sub>&uarr;</sub>(E<sub>F</sub>) &minus; D<sub>&darr;</sub>(E<sub>F</sub>)] / [D<sub>&uarr;</sub>(E<sub>F</sub>) + D<sub>&darr;</sub>(E<sub>F</sub>)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung polarisasi spin P<sub>DOS</sub> dari nilai rapat keadaan pada energi Fermi untuk Co atau Ni. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 2, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika D<sub>&uarr;</sub>(E<sub>F</sub>) = 0,4 keadaan/(eV&middot;atom) dan D<sub>&darr;</sub>(E<sub>F</sub>) = 1,6 keadaan/(eV&middot;atom), maka P<sub>DOS</sub> = (0,4 &minus; 1,6)/(0,4 + 1,6) = &minus;0,60 (&minus;60%). Latihan: hitung P<sub>DOS</sub> untuk half-metal ideal di mana D<sub>&darr;</sub>(E<sub>F</sub>) = 0 dan D<sub>&uarr;</sub>(E<sub>F</sub>) = 1,2 keadaan/(eV&middot;atom) (hasil: +100%).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan struktur pita ab initio rinci berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Model Dua-Arus Mott dan Panjang Difusi Spin) dan menjadi landasan langsung bagi Subbab C (Polarisasi Arus vs Polarisasi Terowongan).</p>
  <h4>Kesalahan umum</h4><p>Menganggap polarisasi arus terowongan P<sub>T</sub> selalu sama persis dengan polarisasi DOS total P<sub>DOS</sub> (padahal P<sub>T</sub> juga bergantung kecepatan Fermi dan simetri fungsi gelombang).</p>
  </details>
  <details>
  <summary><h3>C. Polarisasi Arus vs Polarisasi Terowongan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas polarisasi arus vs polarisasi terowongan pada kajian model dua-arus mott dan polarisasi spin dalam logam feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga definisi polarisasi spin P: polarisasi DOS (P<sub>0</sub>), polarisasi balistik/transport (P<sub>1</sub>, P<sub>2</sub>), dan polarisasi terowongan (P<sub>T</sub>).</p>
  <h4>Poin bahasan</h4><ul><li>Dalam rezim difusif, konduktivitas bergantung pada D(E<sub>F</sub>) &times; v<sub>F</sub><sup>2</sup> &times; &tau;.</li><li>Pada Co dan Fe, meskipun D<sub>&darr;</sub>(E<sub>F</sub>) &gt; D<sub>&uarr;</sub>(E<sub>F</sub>), arus terowongan melalui Al<sub>2</sub>O<sub>3</sub> justru didominasi spin mayoritas (P<sub>T</sub> &approx; +35%&ndash;45%).</li><li>Hal ini terjadi karena elektron s terpolarisasi mayoritas menembus penghalang oksida lebih mudah daripada elektron d yang terlokalisasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&beta; = (&rho;<sub>&darr;</sub> &minus; &rho;<sub>&uarr;</sub>) / (&rho;<sub>&darr;</sub> + &rho;<sub>&uarr;</sub>); P<sub>transport</sub> = (&sigma;<sub>&uarr;</sub> &minus; &sigma;<sub>&darr;</sub>) / (&sigma;<sub>&uarr;</sub> + &sigma;<sub>&darr;</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai parameter asimetri hamburan curah &beta; dan &alpha; = &rho;<sub>&darr;</sub>/&rho;<sub>&uarr;</sub> untuk Co atau Py. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk parameter &alpha; = &rho;<sub>&darr;</sub>/&rho;<sub>&uarr;</sub> = 6,0, maka &beta; = (&alpha;&minus;1)/(&alpha;+1) = 5/7 = +0,714. Latihan: hitung nilai &alpha; bila &beta; = 0,50 (hasil: &alpha; = 3,0).</p>
  <h4>Batas Cakupan</h4><p>Pembobotan simetri blok Bloch khusus penghalang MgO dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Rapat Keadaan (DOS) Terbelah-Pertukaran pada Fe, Co, dan Ni) dan menjadi landasan langsung bagi Subbab D (Mekanisme Relaksasi Spin: Elliott-Yafet, D'yakonov-Perel, dan Bir-Aronov-Pikus).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda negatif polarisasi DOS langsung pada rumus Julliere tanpa memperhitungkan kecepatan dan peluruhan fungsi gelombang.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Relaksasi Spin: Elliott-Yafet, D'yakonov-Perel, dan Bir-Aronov-Pikus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mekanisme relaksasi spin: elliott-yafet, d'yakonov-perel, dan bir-aronov-pikus pada kajian model dua-arus mott dan polarisasi spin dalam logam feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme utama pembalikan spin elektron selama transport di logam normal dan semikonduktor.</p>
  <h4>Poin bahasan</h4><ul><li>Elliott-Yafet (EY): setiap peristiwa hamburan momentum memiliki peluang kecil membalik spin akibat pencampuran spin-orbit (1/&tau;<sub>sf</sub> &prop; 1/&tau;<sub>p</sub>).</li><li>D'yakonov-Perel (DP): presesi spin di antara tumbukan dalam kristal tanpa simetri inversi (1/&tau;<sub>sf</sub> &prop; &tau;<sub>p</sub>).</li><li>Pada logam ringan seperti Cu dan Al, l<sub>sf</sub> mencapai ratusan nanometer pada suhu ruang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>EY: &tau;<sub>sf</sub> &prop; &tau;<sub>p</sub>; DP: &tau;<sub>sf</sub> &prop; 1 / &tau;<sub>p</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang difusi spin l<sub>sf</sub> pada Cu suhu ruang dari koefisien difusi D dan waktu relaksasi spin &tau;<sub>sf</sub>. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 3, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Cu murni pada 300 K dengan D = 1,4 &times; 10<sup>&minus;2</sup> m<sup>2</sup>/s dan &tau;<sub>sf</sub> = 1,0 &times; 10<sup>&minus;11</sup> s (10 ps), diperoleh l<sub>sf</sub> = &radic;(1,4 &times; 10<sup>&minus;13</sup>) = 374 nm. Latihan: hitung l<sub>sf</sub> bila D = 5,0 &times; 10<sup>&minus;3</sup> m<sup>2</sup>/s dan &tau;<sub>sf</sub> = 2,0 ps (hasil: 100 nm).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme Bir-Aronov-Pikus (pertukaran elektron-lubang) dibahas sebatas perbandingan terhadap semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Polarisasi Arus vs Polarisasi Terowongan) dan menjadi landasan langsung bagi Subbab E (Pencampuran Spin Antarmuka dan Hamburan Resisten-Spin).</p>
  <h4>Kesalahan umum</h4><p>Menganggap panjang difusi spin pada logam berat (Pt, Ta, l<sub>sf</sub> &approx; 1&ndash;3 nm) sepanjang logam ringan (Cu, Al, &gt;200 nm).</p>
  </details>
  <details>
  <summary><h3>E. Pencampuran Spin Antarmuka dan Hamburan Resisten-Spin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pencampuran spin antarmuka dan hamburan resisten-spin pada kajian model dua-arus mott dan polarisasi spin dalam logam feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran penting ketidakcocokan pita di antarmuka feromagnet/non-magnet (FM/NM) sebagai sumber utama asimetri spin GMR.</p>
  <h4>Poin bahasan</h4><ul><li>Pada sistem seperti Co/Cu dan Fe/Cr, resistansi antarmuka bergantung spin r<sub>b</sub>*(&sigma;) sering lebih besar daripada resistansi curah lapisan tipis.</li><li>Parameter asimetri antarmuka &gamma; = (r<sub>b</sub><sup>&darr;</sup> &minus; r<sub>b</sub><sup>&uarr;</sup>) / (r<sub>b</sub><sup>&darr;</sup> + r<sub>b</sub><sup>&uarr;</sup>) dapat melampaui 0,7.</li><li>Kekasaran skala atomik dan difusi antar-lapis di antarmuka memengaruhi besar GMR secara langsung.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>r<sub>b</sub><sup>&uarr;</sup> = 2 r<sub>b</sub>*(1 &minus; &gamma;); r<sub>b</sub><sup>&darr;</sup> = 2 r<sub>b</sub>*(1 + &gamma;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai resistansi antarmuka spesifik kanal mayoritas dan minoritas untuk antarmuka Co/Cu. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan nilai literatur tipikal Co/Cu r<sub>b</sub>* = 0,50 f&Omega;&middot;m<sup>2</sup> dan &gamma; = 0,77, diperoleh r<sub>b</sub><sup>&uarr;</sup> = 2(0,50)(0,23) = 0,23 f&Omega;&middot;m<sup>2</sup> dan r<sub>b</sub><sup>&darr;</sup> = 2(0,50)(1,77) = 1,77 f&Omega;&middot;m<sup>2</sup> (perbandingan 7,7 : 1). Latihan: hitung r<sub>b</sub><sup>&darr;</sup>/r<sub>b</sub><sup>&uarr;</sup> jika &gamma; = 0,60 (hasil: 4,0).</p>
  <h4>Batas Cakupan</h4><p>Efek konduktansi pencampuran spin (G<sub>&uarr;&darr;</sub>) untuk pemompaan spin dibahas ringkas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Mekanisme Relaksasi Spin: Elliott-Yafet, D'yakonov-Perel, dan Bir-Aronov-Pikus) dan menjadi landasan langsung bagi Bab 3 (Magnetoresistensi Raksasa (GMR): Mekanisme dan Geometri).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistansi antarmuka FM/NM dan hanya memodelkan GMR dari hamburan curah lapisan tipis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Magnetoresistensi Raksasa (GMR): Mekanisme dan Geometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme hubung singkat kanal spin pada konfigurasi paralel (P) vs antiparalel (AP) serta perbedaan fisika geometri CIP dan CPP.</p>
  <details>
  <summary><h3>A. Sirkuit Resistor Setara pada Konfigurasi P dan AP</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sirkuit resistor setara pada konfigurasi p dan ap pada kajian magnetoresistensi raksasa (gmr): mekanisme dan geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus rasio GMR paling sederhana menggunakan rangkaian ekivalen dua-kanal Mott untuk trilapis FM/NM/FM.</p>
  <h4>Poin bahasan</h4><ul><li>Pada konfigurasi paralel (P), elektron spin-mayoritas mengalami hamburan rendah (r) di kedua lapisan sehingga membuat jalur hubung singkat (2r).</li><li>Pada konfigurasi antiparalel (AP), setiap elektron mengalami satu hamburan rendah (r) dan satu hamburan tinggi (R) sehingga kedua kanal bernilai (r+R).</li><li>Hambatan total paralel R<sub>P</sub> selalu lebih kecil daripada hambatan antiparalel R<sub>AP</sub>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>R<sub>P</sub> = 2rR / (r + R); R<sub>AP</sub> = (r + R) / 2; GMR<sub>P</sub> = (R &minus; r)<sup>2</sup> / (4rR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai R<sub>P</sub>, R<sub>AP</sub>, dan GMR<sub>P</sub> dari nilai hambatan satu lapisan FM untuk setiap spin. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan r = 1,0 &Omega; dan R = 5,0 &Omega;. Maka R<sub>P</sub> = 10/6 = 1,67 &Omega;, R<sub>AP</sub> = 6/2 = 3,00 &Omega;, dan GMR<sub>P</sub> = (5&minus;1)<sup>2</sup>/(4&times;5) = 16/20 = 80%. Latihan: hitung GMR<sub>P</sub> jika rasio R/r = 9 (hasil: 177,8%).</p>
  <h4>Batas Cakupan</h4><p>Model resistor sederhana mengabaikan pencampuran spin dan efek shunting lapisan NM.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 2 (Model Dua-Arus Mott dan Polarisasi Spin dalam Logam Feromagnetik) dan menjadi landasan langsung bagi Subbab B (Geometri CIP (Current-In-Plane) dan Peran Jalan Bebas Rata-Rata).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa pada konfigurasi AP arus total terhenti sepenuhnya menjadi nol (nyatanya tetap mengalir melalui dua cabang bernilai r+R).</p>
  </details>
  <details>
  <summary><h3>B. Geometri CIP (Current-In-Plane) dan Peran Jalan Bebas Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas geometri cip (current-in-plane) dan peran jalan bebas rata-rata pada kajian magnetoresistensi raksasa (gmr): mekanisme dan geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis aliran arus sejajar bidang lapisan tipis di mana skala panjang pembatasnya adalah jalan bebas rata-rata elektron (&lambda;<sub>mfp</sub>).</p>
  <h4>Poin bahasan</h4><ul><li>Dalam geometri CIP, elektron harus berpindah dari satu lapisan FM ke lapisan FM lain melalui spacer NM agar merasakan perbedaan orientasi magnetisasi.</li><li>Ketebalan lapisan spacer t<sub>NM</sub> wajib lebih kecil dari &lambda;<sub>mfp</sub> (tipikal 1,5&ndash;3 nm untuk Cu).</li><li>Geometri CIP mudah dibuat secara litografi dan memiliki resistansi tinggi yang cocok untuk sensor kepala baca awal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peluruhan eksponensial GMR<sub>CIP</sub> &prop; exp(&minus;t<sub>NM</sub> / &lambda;<sub>NM</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sisa fraksi sinyal CIP saat ketebalan spacer Cu naik dari 2 nm ke 6 nm dengan &lambda;<sub>NM</sub> = 10 nm. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika amplitudo awal pada t = 2 nm adalah 12%, pada t = 6 nm diperoleh GMR = 12% &times; exp(&minus;4/10) = 12% &times; 0,670 = 8,0%. Latihan: hitung sisa sinyal pada t = 12 nm (hasil: 4,4%).</p>
  <h4>Batas Cakupan</h4><p>Derivasi persamaan Boltzmann semiklasik Camley-Barnas lengkap tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Sirkuit Resistor Setara pada Konfigurasi P dan AP) dan menjadi landasan langsung bagi Subbab C (Geometri CPP (Current-Perpendicular-to-Plane) dan Model Valet-Fert).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan skala ketebalan maksimum spacer CIP (&lambda;<sub>mfp</sub>) dengan skala CPP (l<sub>sf</sub> yang jauh lebih panjang).</p>
  </details>
  <details>
  <summary><h3>C. Geometri CPP (Current-Perpendicular-to-Plane) dan Model Valet-Fert</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas geometri cpp (current-perpendicular-to-plane) dan model valet-fert pada kajian magnetoresistensi raksasa (gmr): mekanisme dan geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan fisis geometri arus tegak lurus bidang di mana skala panjang pembatas adalah panjang difusi spin l<sub>sf</sub>.</p>
  <h4>Poin bahasan</h4><ul><li>Dalam geometri CPP, setiap elektron wajib melewati seluruh lapisan FM dan antarmuka secara berurutan.</li><li>Panjang difusi spin l<sub>sf</sub> (~100&ndash;500 nm pada Cu) jauh lebih panjang daripada &lambda;<sub>mfp</sub> sehingga GMR<sub>CPP</sub> jauh lebih besar daripada CIP.</li><li>Tantangan utama CPP logam murni adalah resistansi perangkat yang sangat kecil (orde m&Omega;) pada ukuran mikrometer.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model Valet-Fert (batas lapisan tipis): RA<sub>AP</sub> &minus; RA<sub>P</sub> = 4 [ &beta; &rho;<sub>F</sub>* t<sub>F</sub> + &gamma; r<sub>b</sub>* ]<sup>2</sup> / (RA<sub>P</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai &Delta;RA dan rasio MR untuk pilar CPP Co/Cu/Co berketebalan Co t<sub>F</sub> = 3 nm. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan &beta;&rho;<sub>F</sub>*t<sub>F</sub> = 0,25 f&Omega;&middot;m<sup>2</sup>, &gamma;r<sub>b</sub>* = 0,385 f&Omega;&middot;m<sup>2</sup>, dan RA<sub>P</sub> = 2,0 f&Omega;&middot;m<sup>2</sup>, diperoleh &Delta;RA = 4(0,635)<sup>2</sup>/2,0 = 0,806 f&Omega;&middot;m<sup>2</sup> (MR = 40,3%). Latihan: hitung &Delta;RA bila kontribusi antarmuka digandakan (hasil: 2,05 f&Omega;&middot;m<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci resistansi akumulasi spin antarmuka pada batas l<sub>sf</sub> terbatas disajikan pada subbab D.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Geometri CIP (Current-In-Plane) dan Peran Jalan Bebas Rata-Rata) dan menjadi landasan langsung bagi Subbab D (Akumulasi Spin di Antarmuka pada Transport CPP).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistansi seri kabel kontak (lead resistance) saat mengukur pilar CPP logam berimpedansi sangat rendah.</p>
  </details>
  <details>
  <summary><h3>D. Akumulasi Spin di Antarmuka pada Transport CPP</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas akumulasi spin di antarmuka pada transport cpp pada kajian magnetoresistensi raksasa (gmr): mekanisme dan geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kemunculan ketidakseimbangan potensial kimia spin &Delta;&mu; = &mu;<sub>&uarr;</sub> &minus; &mu;<sub>&darr;</sub> di dekat antarmuka FM/NM.</p>
  <h4>Poin bahasan</h4><ul><li>Saat arus listrik melintasi batas dari feromagnet ke logam non-magnetik, arus yang masuk terpolarisasi sementara arus curah di NM tidak terpolarisasi.</li><li>Ketidakcocokan ini menghasilkan penumpukan spin (akumulasi spin) yang meluruh secara eksponensial terhadap jarak x dengan skala l<sub>sf</sub>.</li><li>Akumulasi spin menyebabkan tambahan penurunan tegangan (resistansi spin-coupled) yang dapat diukur secara eksperimen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;&mu;(x) = &Delta;&mu;(0) exp(&minus;|x| / l<sub>sf</sub>); &nabla;<sup>2</sup>(&Delta;&mu;) = &Delta;&mu; / l<sub>sf</sub><sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak dari antarmuka tempat akumulasi spin turun menjadi 10% dari nilai puncaknya. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 4, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Agar exp(&minus;x/l<sub>sf</sub>) = 0,10, maka x = l<sub>sf</sub> ln(10) = 2,303 l<sub>sf</sub>. Untuk Cu dengan l<sub>sf</sub> = 350 nm, jaraknya adalah 806 nm. Latihan: hitung jarak penurunan menjadi 5% pada Pt (l<sub>sf</sub> = 2,0 nm) (hasil: 6,0 nm).</p>
  <h4>Batas Cakupan</h4><p>Kasus injeksi spin ke semikonduktor (masalah ketidaksesuaian konduktivitas) dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Geometri CPP (Current-Perpendicular-to-Plane) dan Model Valet-Fert) dan menjadi landasan langsung bagi Subbab E (Efek Shunting Arus dan Optimasi Rasio GMR).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tegangan jatuh spin berada tepat di bidang batas nol-tebal tanpa zona peluruhan l<sub>sf</sub>.</p>
  </details>
  <details>
  <summary><h3>E. Efek Shunting Arus dan Optimasi Rasio GMR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efek shunting arus dan optimasi rasio gmr pada kajian magnetoresistensi raksasa (gmr): mekanisme dan geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana lapisan penyangga (seed), penutup (cap), dan antiferomagnetik yang menghantarkan arus melemahkan rasio GMR efektif CIP.</p>
  <h4>Poin bahasan</h4><ul><li>Dalam tumpukan nyata, hanya sebagian arus total yang melewati daerah aktif FM/NM/FM.</li><li>Arus yang melenceng (shunting) lewat lapisan Ta, Ru, atau IrMn menambah konduktansi paralel konstan G<sub>shunt</sub> tanpa menyumbang &Delta;G.</li><li>Akibatnya rasio GMR terukur selalu lebih kecil daripada GMR intrinsik lapisan aktif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>GMR<sub>eff</sub> = &Delta;G / (G<sub>aktif</sub> + G<sub>shunt</sub>) = GMR<sub>0</sub> / (1 + G<sub>shunt</sub> / G<sub>aktif</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penurunan GMR efektif jika konduktansi shunting sama besar dengan konduktansi lapisan aktif. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika GMR intrinsik adalah 18% dan G<sub>shunt</sub> = 0,5 G<sub>aktif</sub>, maka GMR<sub>eff</sub> = 18% / (1 + 0,5) = 12%. Latihan: hitung GMR<sub>eff</sub> jika G<sub>shunt</sub> = G<sub>aktif</sub> (hasil: 9%).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan lapisan oksida nano (NOL) pemantul spekular untuk menekan shunting disinggung di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Akumulasi Spin di Antarmuka pada Transport CPP) dan menjadi landasan langsung bagi Bab 4 (Kopling Pertukaran Antarlapis (IEC) dan Osilasi RKKY).</p>
  <h4>Kesalahan umum</h4><p>Memilih lapisan seed logam sangat tebal demi kerataan kristal tanpa menghitung kerugian rasio GMR akibat shunting arus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kopling Pertukaran Antarlapis (IEC) dan Osilasi RKKY</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa lapisan feromagnetik yang dipisahkan logam non-magnetik (seperti Cr atau Cu) dapat terkopling secara antiferomagnetik atau feromagnetik bergantian terhadap ketebalan spacer.</p>
  <details>
  <summary><h3>A. Osilasi Periode Kopling Pertukaran Antarlapis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas osilasi periode kopling pertukaran antarlapis pada kajian kopling pertukaran antarlapis (iec) dan osilasi rkky.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami fenomena osilasi tanda kopling J(t<sub>NM</sub>) dari feromagnetik (FM) ke antiferomagnetik (AFM) seiring perubahan ketebalan spacer t<sub>NM</sub>.</p>
  <h4>Poin bahasan</h4><ul><li>Pada trilapis Fe/Cr/Fe dan Co/Cu/Co, energi kopling antarlapis berosilasi secara periodik dengan periode tipikal 1&ndash;2 nm.</li><li>Periode osilasi ditentukan oleh vektor gelombang ekstrem permukaan Fermi logam non-magnetik q<sub>i</sub> = 2&pi;/&Lambda;.</li><li>Pada puncak pertama AFM (t<sub>Cu</sub> &approx; 0,9 nm), kekuatan kopling |J| mencapai orde 1 mJ/m<sup>2</sup>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>J(t) = J<sub>0</sub> (sin(2&pi;t / &Lambda; + &phi;)) / t<sup>2</sup>; E<sub>IEC</sub> = &minus;J(t) (m<sub>1</sub> &middot; m<sub>2</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan energi kopling per satuan luas E<sub>IEC</sub> dan medan saturasi H<sub>s</sub> untuk superkisi Co/Cu. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua lapisan identik berketebalan t<sub>F</sub> dan magnetisasi M<sub>s</sub>, medan saturasi memenuhi &mu;<sub>0</sub>H<sub>s</sub> = 2|J| / (M<sub>s</sub>t<sub>F</sub>). Jika |J| = 0,8 mJ/m<sup>2</sup>, M<sub>s</sub> = 1,4 &times; 10<sup>6</sup> A/m, dan t<sub>F</sub> = 2,0 nm, maka &mu;<sub>0</sub>H<sub>s</sub> = 1,6 &times; 10<sup>&minus;3</sup> / (2,8 &times; 10<sup>&minus;3</sup>) = 0,57 T. Latihan: hitung &mu;<sub>0</sub>H<sub>s</sub> jika t<sub>F</sub> = 4,0 nm (hasil: 0,285 T).</p>
  <h4>Batas Cakupan</h4><p>Derivasi teori sumur kuantum Bruno dibahas secara konseptual pada subbab B.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 3 (Magnetoresistensi Raksasa (GMR): Mekanisme dan Geometri) dan menjadi landasan langsung bagi Subbab B (Interpretasi Sumur Kuantum dan Interferensi Elektron).</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluruhan kopling RKKY lapisan tipis sama dengan 1/r<sup>3</sup> (aturan 3D titik-ke-titik) alih-alih 1/t<sup>2</sup> (aturan 2D bidang-ke-bidang).</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi Sumur Kuantum dan Interferensi Elektron</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas interpretasi sumur kuantum dan interferensi elektron pada kajian kopling pertukaran antarlapis (iec) dan osilasi rkky.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal fisis kopling RKKY melalui interferensi gelombang elektron konduksi yang terpantul di antara dua antarmuka FM/NM.</p>
  <h4>Poin bahasan</h4><ul><li>Ketika dua lapisan FM sejajar (P), elektron spin-minoritas mengalami pantulan kuat di kedua antarmuka sehingga membentuk keadaan sumur kuantum.</li><li>Perubahan ketebalan spacer t<sub>NM</sub> menggeser tingkat energi sumur kuantum melintasi E<sub>F</sub> secara periodik.</li><li>Perbedaan energi total elektron pada keadaan P vs AP menghasilkan kopling FM atau AFM.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Periode &Lambda; = &pi; / |k<sub>F,ekstrem</sub>| (efek aliasing diskret kisi memberi periode panjang &Lambda;<sub>eff</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung periode panjang akibat efek aliasing jika ketebalan spacer berubah per lapisan atom d<sub>0</sub>. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 4, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika vektor gelombang ekstrem k<sub>F</sub> = 1,35 &Aring;<sup>&minus;1</sup> dan spasi bidang kristal Cu(111) adalah d<sub>0</sub> = 2,08 &Aring;, maka perbedaan fase per lapis adalah 2k<sub>F</sub>d<sub>0</sub> mod 2&pi;. Pada Co/Cu(100), efek ini menghasilkan dua periode nyata: pendek ~0,4 nm dan panjang ~1,1 nm. Latihan: hitung periode &Lambda; = &pi;/k<sub>F</sub> untuk k<sub>F</sub> = 0,30 &Aring;<sup>&minus;1</sup> (hasil: 10,5 &Aring; = 1,05 nm).</p>
  <h4>Batas Cakupan</h4><p>Keadaan sumur kuantum juga diamati secara langsung lewat ARPES.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Osilasi Periode Kopling Pertukaran Antarlapis) dan menjadi landasan langsung bagi Subbab C (Kopling Bikuadrat dan Kekasaran Antarmuka).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek kekasaran antarmuka (&sigma; &gt; 0,3 nm) yang meratakan osilasi periode pendek.</p>
  </details>
  <details>
  <summary><h3>C. Kopling Bikuadrat dan Kekasaran Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kopling bikuadrat dan kekasaran antarmuka pada kajian kopling pertukaran antarlapis (iec) dan osilasi rkky.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan munculnya suku kopling 90&deg; (bikuadrat) yang membuat dua lapisan magnetik cenderung tegak lurus pada kondisi tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Selain suku bilinear &minus;J<sub>1</sub>(m<sub>1</sub>&middot;m<sub>2</sub>), variasi ketebalan lokal spacer menghasilkan suku bikuadrat &minus;J<sub>2</sub>(m<sub>1</sub>&middot;m<sub>2</sub>)<sup>2</sup>.</li><li>Jika J<sub>2</sub> &lt; 0 dan |J<sub>2</sub>| &gt; |J<sub>1</sub>|/2, posisi energi minimum berada pada sudut tegak lurus (&theta; = 90&deg;).</li><li>Lubang jarum (pinhole) feromagnetik langsung di spacer dapat memicu kopling FM parasitik (Orange-Peel Néel).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E = &minus;J<sub>1</sub> cos(&theta;) &minus; J<sub>2</sub> cos<sup>2</sup>(&theta;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sudut keseimbangan &theta;<sub>eq</sub> saat J<sub>1</sub> = 0 dan J<sub>2</sub> &lt; 0, serta pada |J<sub>1</sub>| &lt; 2|J<sub>2</sub>|. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menurunkan dE/d&theta; = J<sub>1</sub> sin&theta; + 2J<sub>2</sub> sin&theta; cos&theta; = 0, solusi non-kolinear memenuhi cos(&theta;<sub>eq</sub>) = &minus;J<sub>1</sub> / (2J<sub>2</sub>). Jika J<sub>1</sub> = &minus;0,2 mJ/m<sup>2</sup> dan J<sub>2</sub> = &minus;0,2 mJ/m<sup>2</sup>, maka cos(&theta;<sub>eq</sub>) = &minus;0,5 sehingga &theta;<sub>eq</sub> = 120&deg;. Latihan: hitung &theta;<sub>eq</sub> bila J<sub>1</sub> = +0,2 mJ/m<sup>2</sup> dan J<sub>2</sub> = &minus;0,2 mJ/m<sup>2</sup> (hasil: 60&deg;).</p>
  <h4>Batas Cakupan</h4><p>Rincian fabrikasi pengendali kekasaran substrat dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Interpretasi Sumur Kuantum dan Interferensi Elektron) dan menjadi landasan langsung bagi Subbab D (Antiferomagnet Sintetis (SAF) pada Perangkat Modern).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva histeresis miring bertahap selalu akibat anisotropi magnetik kristal padahal dapat disebabkan kopling bikuadrat 90&deg;.</p>
  </details>
  <details>
  <summary><h3>D. Antiferomagnet Sintetis (SAF) pada Perangkat Modern</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas antiferomagnet sintetis (saf) pada perangkat modern pada kajian kopling pertukaran antarlapis (iec) dan osilasi rkky.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami struktur FM1/Ru/FM2 berkopling AFM kuat sebagai blok bangunan penting katup spin dan MRAM.</p>
  <h4>Poin bahasan</h4><ul><li>Dengan ketebalan spacer Ru &approx; 0,7&ndash;0,8 nm (puncak AFM pertama), diperoleh kopling sangat kuat J &approx; &minus;1 sampai &minus;2 mJ/m<sup>2</sup>.</li><li>Lapisan SAF hampir tidak memiliki momen magnetik sisa bersih (M<sub>1</sub>t<sub>1</sub> &approx; M<sub>2</sub>t<sub>2</sub>) sehingga kebal terhadap medan magnet luar pengganggu.</li><li>Kestabilan termal dan pengurangan medan bocor magnetostatik (stray field) menjadikannya standar pada kepala baca dan MTJ modern.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Momen neto SAF: m<sub>neto</sub> = M<sub>1</sub>t<sub>1</sub> &minus; M<sub>2</sub>t<sub>2</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung medan bocor sisa relatif jika ketebalan dua lapisan CoFeB dalam SAF berbeda 0,1 nm. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika M<sub>1</sub> = M<sub>2</sub> = M<sub>s</sub>, t<sub>1</sub> = 2,1 nm, dan t<sub>2</sub> = 2,0 nm, fraksi momen neto adalah (2,1&minus;2,0)/(2,1+2,0) = 0,1/4,1 = 2,44% dari jumlah momen total kedua lapisan. Latihan: hitung fraksi momen neto jika t<sub>1</sub> = 2,5 nm dan t<sub>2</sub> = 2,3 nm (hasil: 4,17%).</p>
  <h4>Batas Cakupan</h4><p>Mode eksitasi akustik dan optik resonansi feromagnetik pada SAF tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Kopling Bikuadrat dan Kekasaran Antarmuka) dan menjadi landasan langsung bagi Subbab E (Kopling Néel (Orange-Peel) pada Kekasaran Berkorelasi).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan spacer Ru terlalu tebal (&gt;1,2 nm) lalu mengharapkan kekakuan kopling AFM setara puncak pertama.</p>
  </details>
  <details>
  <summary><h3>E. Kopling Néel (Orange-Peel) pada Kekasaran Berkorelasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kopling néel (orange-peel) pada kekasaran berkorelasi pada kajian kopling pertukaran antarlapis (iec) dan osilasi rkky.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar kopling feromagnetik parasitik akibat kekasaran permukaan yang saling berkesesuaian di sepanjang lapisan tipis.</p>
  <h4>Poin bahasan</h4><ul><li>Bila antarmuka bawah dan atas spacer NM bergelombang sefase dengan amplitudo h dan panjang gelombang &lambda;, timbul kutub magnetik lokal yang saling menarik.</li><li>Kopling ini selalu bersifat feromagnetik dan meluruh eksponensial terhadap ketebalan spacer.</li><li>Penurunan nilai h dari 0,5 nm ke 0,2 nm sangat penting dalam perangkat TMR dan GMR ber-spacer tipis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>J<sub>N</sub> = (&pi;<sup>2</sup> h<sup>2</sup> &mu;<sub>0</sub> M<sub>s</sub><sup>2</sup>) / (&radic;2 &lambda;) exp(&minus;2&radic;2 &pi; t<sub>NM</sub> / &lambda;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kekuatan kopling Néel untuk kekasaran h = 0,5 nm vs h = 0,2 nm pada ketebalan spacer tetap. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 4, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena J<sub>N</sub> &prop; h<sup>2</sup>, menurunkan amplitudo kekasaran h dari 0,5 nm menjadi 0,2 nm menekan kopling parasitik Néel sebesar (0,2/0,5)<sup>2</sup> = 0,16 (turun 84%). Latihan: hitung faktor penurunan J<sub>N</sub> jika h dikurangi separuh dari 0,4 nm ke 0,2 nm (hasil: 4 kali lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Kekasaran acak tanpa korelasi antar-antarmuka tidak menghasilkan kopling Néel yang sama.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Antiferomagnet Sintetis (SAF) pada Perangkat Modern) dan menjadi landasan langsung bagi Bab 5 (Katup Spin (Spin Valve) dan Efek Exchange Bias).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh kopling FM residu pada spacer tipis berasal dari pinhole logam padahal dapat disebabkan efek orange-peel magnetostatik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Katup Spin (Spin Valve) dan Efek Exchange Bias</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur katup spin klasik yang memungkinkan perubahan resistansi GMR besar hanya dalam medan magnet kecil beberapa militesla.</p>
  <details>
  <summary><h3>A. Arsitektur Katup Spin Dasar (Free / NM / Pinned / AFM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas arsitektur katup spin dasar (free / nm / pinned / afm) pada kajian katup spin (spin valve) dan efek exchange bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran empat lapisan fungsional utama pada katup spin: lapisan bebas, spacer non-magnetik, lapisan terkunci, dan lapisan antiferomagnetik.</p>
  <h4>Poin bahasan</h4><ul><li>Superkisi Fe/Cr membutuhkan medan magnet tinggi (~1&ndash;2 T) untuk menyelaraskan magnetisasi.</li><li>Katup spin memisahkan kopling AFM antarlapis dengan menggunakan spacer Cu lebih tebal (2,2&ndash;3,0 nm) sehingga lapisan bebas merespons medan lemah (~1 mT).</li><li>Lapisan terkunci (pinned layer) dipaku oleh efek exchange bias dari lapisan antiferomagnetik (IrMn atau PtMn).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tumpukan dasar: Substrat / Seed / AFM (IrMn) / Pinned FM (CoFe) / Spacer (Cu) / Free FM (NiFe) / Cap (Ta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung medan operasi sensitif lapisan bebas dibanding medan saturasi superkisi Fe/Cr. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah katup spin memiliki medan koersivitas lapisan bebas 1,0 mT dan perubahan resistansi &Delta;R/R = 10%, sensitivitas medan magnetnya adalah 10%/mT (setara 1,0%/Oe), berbanding &lt;0,05%/mT pada superkisi Fe/Cr (200 kali lebih sensitif). Latihan: hitung sensitivitas dalam %/mT jika &Delta;R/R = 16% terjadi dalam rentang 4,0 mT (hasil: 4,0%/mT).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain geometri silang (crossed-anisotropy) dibahas pada Bab 18 untuk kepala baca.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 4 (Kopling Pertukaran Antarlapis (IEC) dan Osilasi RKKY) dan menjadi landasan langsung bagi Subbab B (Efek Exchange Bias (Model Meiklejohn-Bean)).</p>
  <h4>Kesalahan umum</h4><p>Membangun katup spin dengan spacer Cu terlalu tipis (&lt;1,5 nm) sehingga lapisan bebas terkopling kuat ke lapisan terkunci.</p>
  </details>
  <details>
  <summary><h3>B. Efek Exchange Bias (Model Meiklejohn-Bean)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efek exchange bias (model meiklejohn-bean) pada kajian katup spin (spin valve) dan efek exchange bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan pergeseran kurva histeresis H<sub>eb</sub> akibat interaksi pertukaran antarmuka antara lapisan FM dan AFM setelah field cooling.</p>
  <h4>Poin bahasan</h4><ul><li>Pendinginan dari atas suhu Néel T<sub>N</sub> (atau pemblokiran T<sub>B</sub>) dalam medan magnet luar mengunci arah spin antarmuka AFM.</li><li>Hasilnya kurva histeresis M-H lapisan FM bergeser sejauh medan exchange bias H<sub>eb</sub> = &minus;J<sub>eb</sub> / (&mu;<sub>0</sub>M<sub>s</sub>t<sub>FM</sub>).</li><li>Model ideal Meiklejohn-Bean meramal H<sub>eb</sub> terlalu tinggi ~100 kali karena mengabaikan domain lokal AFM.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&mu;<sub>0</sub>H<sub>eb</sub> = J<sub>eb</sub> / (M<sub>s</sub> t<sub>FM</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung medan exchange bias H<sub>eb</sub> dari nilai energi kopling antarmuka J<sub>eb</sub> dan ketebalan lapisan FM. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk CoFe (M<sub>s</sub> = 1,4 &times; 10<sup>6</sup> A/m, t<sub>FM</sub> = 3,0 nm) yang dipaku IrMn dengan J<sub>eb</sub> = 0,20 mJ/m<sup>2</sup>, diperoleh &mu;<sub>0</sub>H<sub>eb</sub> = 0,20 &times; 10<sup>&minus;3</sup> / (1,4 &times; 10<sup>6</sup> &times; 3,0 &times; 10<sup>&minus;9</sup>) = 47,6 mT (476 Oe). Latihan: hitung &mu;<sub>0</sub>H<sub>eb</sub> jika tebal lapisan FM dinaikkan menjadi 6,0 nm (hasil: 23,8 mT).</p>
  <h4>Batas Cakupan</h4><p>Efek training (penurunan H<sub>eb</sub> pada siklus histeresis berulang) hanya disinggung sebagai catatan batas.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Arsitektur Katup Spin Dasar (Free / NM / Pinned / AFM)) dan menjadi landasan langsung bagi Subbab C (Pemilihan Material Antiferomagnetik: IrMn vs PtMn).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan nilai exchange bias meningkat sebanding dengan ketebalan lapisan FM (faktanya berbanding terbalik 1/t<sub>FM</sub>).</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Material Antiferomagnetik: IrMn vs PtMn</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pemilihan material antiferomagnetik: irmn vs ptmn pada kajian katup spin (spin valve) dan efek exchange bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik praktis Ir<sub>20</sub>Mn<sub>80</sub> dan Pt<sub>50</sub>Mn<sub>50</sub> dalam suhu pemblokiran, ketahanan korosi, dan kebutuhan anil.</p>
  <h4>Poin bahasan</h4><ul><li>IrMn tidak memerlukan anil transformasi fasa suhu tinggi (suhu blok T<sub>B</sub> &approx; 250&deg;C), sehingga cocok untuk proses suhu rendah.</li><li>PtMn memerlukan anil suhu tinggi (~280&ndash;300&deg;C) untuk membentuk fasa tetragonal L1<sub>0</sub> tetapi menghasilkan T<sub>B</sub> &gt; 350&deg;C dan H<sub>eb</sub> sangat stabil.</li><li>Ketebalan kritis minimum IrMn sekitar 6&ndash;8 nm untuk menjaga exchange bias suhu ruang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat operasi: T<sub>operasi</sub> &lt;&lt; T<sub>B</sub> (&lt; T<sub>N</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan margin suhu aman operasi terhadap suhu pemblokiran pada suhu lingkungan otomotif 150&deg;C. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu lingkungan 150&deg;C, margin terhadap T<sub>B</sub> adalah 250 &minus; 150 = 100&deg;C untuk IrMn dan 350 &minus; 150 = 200&deg;C untuk PtMn. Latihan: berapa persentase margin keamanan ekstra PtMn dibanding IrMn pada 150&deg;C? (hasil: +100%).</p>
  <h4>Batas Cakupan</h4><p>Aspek daur ulang biaya tinggi logam mulia iridium dan platina berada di luar cakupan fisika.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Efek Exchange Bias (Model Meiklejohn-Bean)) dan menjadi landasan langsung bagi Subbab D (Katup Spin Berbasis SAF (Synthetic Antiferromagnet)).</p>
  <h4>Kesalahan umum</h4><p>Memakai PtMn tanpa proses anil magnetik pasca-deposisi sehingga lapisan tetap dalam fasa kubik FCC non-AFM.</p>
  </details>
  <details>
  <summary><h3>D. Katup Spin Berbasis SAF (Synthetic Antiferromagnet)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas katup spin berbasis saf (synthetic antiferromagnet) pada kajian katup spin (spin valve) dan efek exchange bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan mengganti satu lapisan FM terkunci dengan pasangan SAF (CoFe/Ru/CoFe/IrMn) untuk menghilangkan medan bocor magnetostatik.</p>
  <h4>Poin bahasan</h4><ul><li>Pada katup spin klasik, medan bocor dari tepi lapisan terkunci menggeser titik kerja lapisan bebas dari nol.</li><li>Penggunaan SAF menyeimbangkan momen magnetik sehingga medan bocor netto turun drastis.</li><li>Selain itu, H<sub>eb</sub> efektif SAF terhadap lapisan AFM justru meningkat karena terbagi oleh selisih tipis t<sub>1</sub>&minus;t<sub>2</sub>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>H<sub>eb,eff</sub> = J<sub>eb</sub> / [&mu;<sub>0</sub> M<sub>s</sub> (t<sub>1</sub> &minus; t<sub>2</sub>)] (pada batas kopling Ru kuat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perbesaran medan pinning efektif SAF dengan t<sub>1</sub> = 2,4 nm dan t<sub>2</sub> = 2,0 nm dibanding lapisan tunggal t<sub>1</sub>. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Faktor perbesaran exchange bias akibat kompensasi SAF adalah t<sub>1</sub> / |t<sub>1</sub> &minus; t<sub>2</sub>| = 2,4 / 0,4 = 6,0 kali lipat (dari misalnya 40 mT menjadi 240 mT). Latihan: hitung faktor perbesaran jika t<sub>1</sub> = 2,5 nm dan t<sub>2</sub> = 2,2 nm (hasil: 8,3 kali).</p>
  <h4>Batas Cakupan</h4><p>Keseimbangan tepat momen SAF tetap dapat terganggu jika satu lapisan teroksidasi sebagian.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Pemilihan Material Antiferomagnetik: IrMn vs PtMn) dan menjadi landasan langsung bagi Subbab E (Katup Spin Ganda dan Lapisan Oksida Nano (NOL) Spekular).</p>
  <h4>Kesalahan umum</h4><p>Merancang dua lapisan SAF persis sama tebal (t<sub>1</sub> = t<sub>2</sub>) tanpa mempertimbangkan kesulitan menyetel arah pinning saat anil medan magnet.</p>
  </details>
  <details>
  <summary><h3>E. Katup Spin Ganda dan Lapisan Oksida Nano (NOL) Spekular</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas katup spin ganda dan lapisan oksida nano (nol) spekular pada kajian katup spin (spin valve) dan efek exchange bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memaparkan strategi meningkatkan rasio GMR<sub>CIP</sub> melampaui 15%&ndash;20% melalui refleksi spekular elektron di antarmuka oksida.</p>
  <h4>Poin bahasan</h4><ul><li>Katup spin ganda (AFM/Pinned/NM/Free/NM/Pinned/AFM) menggandakan jumlah antarmuka aktif FM/NM.</li><li>Penyisipan lapisan oksida sangat tipis (~0,5&ndash;1 nm AlO<sub>x</sub> atau CoFeO<sub>x</sub>) bertindak sebagai cermin elektron spekular.</li><li>Elektron yang terpantul spekular tanpa kehilangan informasi spin melintasi ulang lapisan aktif sehingga memperpanjang jalan bebas efektif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pelestarian momentum sejajar k<sub>&parallel;</sub> pada pantulan spekular di antarmuka NOL.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kenaikan rasio GMR saat pantulan permukaan luar berubah dari difusif (p = 0) menjadi spekular (p = 0,7). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika katup spin biasa menghasilkan GMR 8% pada ketebalan bebas tipis, konfigurasi ganda simetris disertai pantulan spekular NOL mampu meningkatkan sinyal hampir dua kali lipat ke 15%&ndash;18%. Latihan: hitung rasio penguatan absolut bila GMR naik dari 7,5% ke 16,5% (hasil: 2,2 kali).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan katup spin spekular akhirnya tergeser oleh TMR MgO pada kepala baca densitas ultra-tinggi.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Katup Spin Berbasis SAF (Synthetic Antiferromagnet)) dan menjadi landasan langsung bagi Bab 6 (Magnetoresistensi Terowongan (TMR) dan Model Julliere).</p>
  <h4>Kesalahan umum</h4><p>Menciptakan lapisan oksida terlalu tebal di tengah jalur arus utama sehingga mematikan konduksi logam CIP.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Magnetoresistensi Terowongan (TMR) dan Model Julliere</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka kajian sambungan terowongan magnetik (MTJ) dengan menjelaskan fenomena terowongan kuantum bergantung spin melewati penghalang isolator tipis.</p>
  <details>
  <summary><h3>A. Konsep Sambungan Terowongan Magnetik (MTJ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas konsep sambungan terowongan magnetik (mtj) pada kajian magnetoresistensi terowongan (tmr) dan model julliere.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami struktur dasar FM1 / Penghalang Isolator (I) / FM2 dan perbedaan fundamental mekanisme konduksinya dibanding GMR logam.</p>
  <h4>Poin bahasan</h4><ul><li>Pada GMR, elektron bergerak secara difusif atau balistik melalui spacer logam (Cu, Cr).</li><li>Pada MTJ, dua elektroda feromagnetik dipisahkan penghalang isolator tipis setebal 0,8&ndash;2,0 nm (mis. Al<sub>2</sub>O<sub>3</sub> atau MgO).</li><li>Elektron menembus penghalang melalui efek terowongan kuantum sehingga resistansi bergantung eksponensial pada ketebalan penghalang t<sub>I</sub>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>R<sub>MTJ</sub> &prop; exp(2&kappa; t<sub>I</sub>); &kappa; = &radic;(2m*(&Phi;<sub>B</sub> &minus; E)) / &hbar;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung konstanta peluruhan &kappa; dan kenaikan resistansi saat ketebalan penghalang &Phi;<sub>B</sub> = 1,0 eV bertambah 0,2 nm. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 5, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk massa efektif m* = m<sub>e</sub> dan tinggi penghalang &Phi;<sub>B</sub> = 1,0 eV (1,602 &times; 10<sup>&minus;19</sup> J), &kappa; = &radic;(2 &times; 9,11 &times; 10<sup>&minus;31</sup> &times; 1,602 &times; 10<sup>&minus;19</sup>) / (1,055 &times; 10<sup>&minus;34</sup>) = 5,12 nm<sup>&minus;1</sup>. Pertambahan &Delta;t<sub>I</sub> = 0,2 nm menaikkan R sebesar exp(2 &times; 5,12 &times; 0,2) = exp(2,05) = 7,76 kali lipat. Latihan: hitung faktor kenaikan jika &Delta;t<sub>I</sub> = 0,1 nm (hasil: 2,79 kali).</p>
  <h4>Batas Cakupan</h4><p>Terowongan non-elastis oleh pengotor cacat penghalang (pinhole/trap) dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 5 (Katup Spin (Spin Valve) dan Efek Exchange Bias) dan menjadi landasan langsung bagi Subbab B (Penurunan Rumus Julliere (1975)).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketebalan penghalang MgO bervariasi sebesar 0,3 nm tidak berpengaruh besar pada keseragaman resistansi wafer MRAM.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Rumus Julliere (1975)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas penurunan rumus julliere (1975) pada kajian magnetoresistensi terowongan (tmr) dan model julliere.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus klasik TMR Julliere berdasarkan konservasi spin dan kesebandingan konduktansi dengan hasil kali rapat keadaan kedua elektroda.</p>
  <h4>Poin bahasan</h4><ul><li>Asumsi Julliere: spin elektron lestari selama proses terowongan dan probabilitas transmisi sama untuk semua keadaan elektron.</li><li>Pada konfigurasi paralel (P), G<sub>P</sub> &prop; D<sub>1&uarr;</sub>D<sub>2&uarr;</sub> + D<sub>1&darr;</sub>D<sub>2&darr;</sub>.</li><li>Pada konfigurasi antiparalel (AP), G<sub>AP</sub> &prop; D<sub>1&uarr;</sub>D<sub>2&darr;</sub> + D<sub>1&darr;</sub>D<sub>2&uarr;</sub>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>TMR = (R<sub>AP</sub> &minus; R<sub>P</sub>) / R<sub>P</sub> = (G<sub>P</sub> &minus; G<sub>AP</sub>) / G<sub>AP</sub> = 2 P<sub>1</sub> P<sub>2</sub> / (1 &minus; P<sub>1</sub> P<sub>2</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai TMR yang diprediksi model Julliere dari dua nilai polarisasi spin elektroda P<sub>1</sub> dan P<sub>2</sub>. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pasangan elektroda simetris CoFe dengan polarisasi terowongan AlO<sub>x</sub> sebesar P<sub>1</sub> = P<sub>2</sub> = 0,50, diperoleh TMR = 2(0,25)/(1&minus;0,25) = 0,50/0,75 = 66,7%. Latihan: hitung TMR jika P<sub>1</sub> = 0,60 dan P<sub>2</sub> = 0,40 (hasil: 63,2%).</p>
  <h4>Batas Cakupan</h4><p>Model Julliere tidak mampu menjelaskan TMR &gt; 200% pada MgO(001) kristal tanpa mempertimbangkan simetri gelombang Bloch.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Konsep Sambungan Terowongan Magnetik (MTJ)) dan menjadi landasan langsung bagi Subbab C (Ketergantungan Sudut Magnetisasi (Model Slonczewski)).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan polarisasi negatif (&minus;0,35) pada satu elektroda dan positif (+0,35) pada elektroda lain tanpa mengharapkan TMR bernilai negatif (efek inversi).</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan Sudut Magnetisasi (Model Slonczewski)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas ketergantungan sudut magnetisasi (model slonczewski) pada kajian magnetoresistensi terowongan (tmr) dan model julliere.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan variasi konduktansi terowongan G(&theta;) yang mulus mengikuti fungsi kosinus sudut antara kedua magnetisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Model Slonczewski (1989) membuktikan bahwa konduktansi terowongan bergantung linear terhadap cos(&theta;).</li><li>Pada &theta; = 0&deg; (P), konduktansi maksimum; pada &theta; = 180&deg; (AP), konduktansi minimum.</li><li>Konduktansi tidak terpengaruh arah tanda sudut (+&theta; vs &minus;&theta;).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>G(&theta;) = G<sub>0</sub> [1 + P<sub>eff</sub><sup>2</sup> cos(&theta;)], dengan G<sub>0</sub> = (G<sub>P</sub> + G<sub>AP</sub>) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung resistansi R(&theta;) = 1/G(&theta;) pada sudut &theta; = 90&deg; (bukan rata-rata linear R<sub>P</sub> dan R<sub>AP</sub>). Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 5, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R<sub>P</sub> = 100 &Omega; (G<sub>P</sub> = 10 mS) dan R<sub>AP</sub> = 300 &Omega; (G<sub>AP</sub> = 3,33 mS), pada &theta; = 90&deg; diperoleh G(90&deg;) = (10+3,33)/2 = 6,67 mS sehingga R(90&deg;) = 150 &Omega; (bukan rata-rata 200 &Omega;). Latihan: hitung R(90&deg;) bila R<sub>P</sub> = 50 &Omega; dan R<sub>AP</sub> = 150 &Omega; (hasil: 75 &Omega;).</p>
  <h4>Batas Cakupan</h4><p>Asumsi penghalang persegi seragam mengabaikan ketergantungan sudut halus orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Penurunan Rumus Julliere (1975)) dan menjadi landasan langsung bagi Subbab D (Produk Resistansi-Luas (RA) dan Impedansi Perangkat).</p>
  <h4>Kesalahan umum</h4><p>Menghitung resistansi MTJ pada &theta; = 90&deg; sebagai rata-rata aritmetika (R<sub>P</sub> + R<sub>AP</sub>)/2 alih-alih rata-rata harmonik konduktansi.</p>
  </details>
  <details>
  <summary><h3>D. Produk Resistansi-Luas (RA) dan Impedansi Perangkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas produk resistansi-luas (ra) dan impedansi perangkat pada kajian magnetoresistensi terowongan (tmr) dan model julliere.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali parameter RA = R &times; A (satuan &Omega;&middot;&mu;m<sup>2</sup>) sebagai spesifikasi kunci pencocokan impedansi kepala baca dan MRAM.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk aplikasi kepala baca berkecepatan GHz, nilai RA wajib sangat kecil (~1&ndash;5 &Omega;&middot;&mu;m<sup>2</sup>) guna menekan konstanta waktu RC dan derau tembakan (shot noise).</li><li>Untuk sel STT-MRAM, RA optimum berada di kisaran 5&ndash;15 &Omega;&middot;&mu;m<sup>2</sup> agar tegangan tulis tetap aman di bawah tegangan tembus dielektrik.</li><li>Mengendalikan RA menuntut kontrol ketebalan penghalang MgO hingga ketelitian pecahan lapisan atom (~0,05 nm).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>RA = R<sub>P</sub> &times; A; &tau;<sub>RC</sub> = R<sub>MTJ</sub> C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung resistansi R<sub>P</sub> dari pilar MTJ berbentuk lingkaran berdiameter 40 nm dengan RA = 10 &Omega;&middot;&mu;m<sup>2</sup>. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Luas pilar adalah A = &pi;(0,020 &mu;m)<sup>2</sup> = 1,257 &times; 10<sup>&minus;3</sup> &mu;m<sup>2</sup>. Maka R<sub>P</sub> = 10 / (1,257 &times; 10<sup>&minus;3</sup>) = 7.958 &Omega; (~8,0 k&Omega;). Latihan: hitung R<sub>P</sub> jika diameter pilar diperbesar menjadi 80 nm (hasil: 1,99 k&Omega;).</p>
  <h4>Batas Cakupan</h4><p>Variasi bentuk elips untuk anisotropi bentuk dihitung dengan luas A = &pi;ab/4.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Ketergantungan Sudut Magnetisasi (Model Slonczewski)) dan menjadi landasan langsung bagi Subbab E (Terobongan Melalui Al2O3 Amorf (Eksperimen 1995)).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan ketebalan MgO untuk mengecilkan RA tanpa mengevaluasi risiko naiknya arus bocor dan turunnya tegangan tembus.</p>
  </details>
  <details>
  <summary><h3>E. Terobongan Melalui Al2O3 Amorf (Eksperimen 1995)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas terobongan melalui al2o3 amorf (eksperimen 1995) pada kajian magnetoresistensi terowongan (tmr) dan model julliere.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas pencapaian TMR suhu ruang pertama (~18%&ndash;70%) oleh Moodera dan Miyazaki pada sambungan berbasis penghalang Al<sub>2</sub>O<sub>3</sub> amorf.</p>
  <h4>Poin bahasan</h4><ul><li>Pada 1995, Moodera dkk. dan Miyazaki-Tezuka melaporkan TMR suhu ruang ~12%&ndash;18% pada CoFe/Al<sub>2</sub>O<sub>3</sub>/Co.</li><li>Oksida Al<sub>2</sub>O<sub>3</sub> amorf dibuat melalui oksidasi plasma dari lapisan Al logam tipis.</li><li>Sifat amorf membatasi nilai TMR suhu ruang maksimum sekitar 70%&ndash;80% karena hilangnya kekekalan momentum k<sub>&parallel;</sub>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Polarisasi terowongan CoFe/Al<sub>2</sub>O<sub>3</sub>: P<sub>eff</sub> &approx; 0,45&ndash;0,52.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas praktis TMR pada penghalang amorf Al<sub>2</sub>O<sub>3</sub> dengan nilai maksimum MgO kristal. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P = 0,52 pada Al<sub>2</sub>O<sub>3</sub>, rumus Julliere memprediksi TMR = 2(0,52)<sup>2</sup> / (1&minus;0,52<sup>2</sup>) = 0,541/0,729 = 74,2%. Angka ini sejalan dengan rekor terbaik MTJ Al<sub>2</sub>O<sub>3</sub> (~70&ndash;80% pada 300 K). Latihan: hitung polarisasi efektif P yang diperlukan agar TMR mencapai 200% dalam model Julliere (hasil: P = 0,707).</p>
  <h4>Batas Cakupan</h4><p>Penerobosan pemfilteran simetri &Delta;<sub>1</sub> pada MgO kristal dibahas khusus pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Produk Resistansi-Luas (RA) dan Impedansi Perangkat) dan menjadi landasan langsung bagi Bab 7 (Fabrikasi Lapisan Tipis dan Karakterisasi Magnetotransport).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan pencapaian TMR 200% pada penghalang Al<sub>2</sub>O<sub>3</sub> amorf suhu ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fabrikasi Lapisan Tipis dan Karakterisasi Magnetotransport</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan gambaran singkat teknik deposisi vakum, litografi pilar nano, serta pengukuran magnetotransport empat-titik yang dipakai pada riset GMR dan TMR.</p>
  <details>
  <summary><h3>A. Deposisi Magnetron Sputtering untuk Katup Spin dan MTJ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas deposisi magnetron sputtering untuk katup spin dan mtj pada kajian fabrikasi lapisan tipis dan karakterisasi magnetotransport.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan sputtering magnetron sebagai standar industri untuk menumbuhkan tumpukan multi-lapis dengan keseragaman skala &Aring;ngström.</p>
  <h4>Poin bahasan</h4><ul><li>Sputtering RF/DC mampu mendeposisikan logam (CoFeB, Ru, IrMn, Ta) sekaligus oksida isolator (MgO) pada wafer 300 mm.</li><li>Tekanan ruang vakum dasar ultra-tinggi (&lt;10<sup>&minus;8</sup> Torr) diperlukan agar pengotor oksigen tidak meracuni antarmuka spin.</li><li>Laju deposisi dijaga lambat (0,01&ndash;0,05 nm/s) untuk kontrol ketebalan penghalang presisi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keseragaman ketebalan tipikal wafer: &sigma;<sub>t</sub> / t &lt; 1%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu deposisi yang dibutuhkan untuk menumbuhkan penghalang MgO 1,0 nm pada laju 0,02 nm/s. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 14, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu deposisi adalah t = 1,0 nm / (0,02 nm/s) = 50 detik. Kesalahan penutupan rana (shutter) sebesar 1,0 detik menyebabkan pergeseran ketebalan 0,02 nm yang dapat mengubah nilai RA hingga ~20%. Latihan: hitung waktu deposisi untuk lapisan Ru 0,80 nm pada laju 0,04 nm/s (hasil: 20 detik).</p>
  <h4>Batas Cakupan</h4><p>Teknik MBE digunakan khusus untuk studi fundamental kristal tunggal, bukan produksi massal MRAM.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 6 (Magnetoresistensi Terowongan (TMR) dan Model Julliere) dan menjadi landasan langsung bagi Subbab B (Anil Medan Magnet dan Rekristalisasi Padat CoFeB/MgO).</p>
  <h4>Kesalahan umum</h4><p>Melakukan oksidasi plasma Al tanpa kalibrasi tepat sehingga terjadi over-oxidation (mengoksidasi elektroda FM di bawahnya) atau under-oxidation (sisa Al logam).</p>
  </details>
  <details>
  <summary><h3>B. Anil Medan Magnet dan Rekristalisasi Padat CoFeB/MgO</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas anil medan magnet dan rekristalisasi padat cofeb/mgo pada kajian fabrikasi lapisan tipis dan karakterisasi magnetotransport.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami proses anil suhu 300&ndash;400&deg;C untuk menyetel sumbu mudah exchange bias sekaligus mengkristalkan CoFeB amorf menjadi CoFe(001).</p>
  <h4>Poin bahasan</h4><ul><li>Saat dideposisi, paduan CoFeB bersifat amorf sehingga membantu pertumbuhan tekstur (001) pada MgO di atasnya.</li><li>Selama anil, atom boron (B) berdifusi keluar menuju lapisan penangkap Ta/W, sementara CoFe mengkristal secara epitaksial mengikuti kisi MgO(001).</li><li>Proses inilah yang memungkinkan TMR raksasa &gt;200% dicapai secara andal di industri.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Suhu anil khas: 300&ndash;380&deg;C selama 30&ndash;60 menit dalam medan ~0,5&ndash;1,0 T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun urutan perubahan struktur kristal sebelum dan sesudah anil pada tumpukan Ta / CoFeB / MgO / CoFeB / Ta. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum anil: CoFeB amorf / MgO(001) polikristal bertekstur / CoFeB amorf (TMR tipikal &lt;50%). Sesudah anil 350&deg;C: bcc-CoFe(001) / MgO(001) / bcc-CoFe(001) dengan difusi B ke lapisan Ta (TMR meningkat ke &gt;200%). Latihan: jelaskan mengapa anil di atas 450&deg;C dapat merusak tumpukan (hasil: difusi Mn/Ru ke penghalang dan penurunan exchange bias).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan lapisan penangkap B seperti Mo dan W untuk kompatibilitas suhu BEOL CMOS (400&deg;C) disinggung di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Deposisi Magnetron Sputtering untuk Katup Spin dan MTJ) dan menjadi landasan langsung bagi Subbab C (Pola Litografi Pilar Nano dan Ion Beam Etching (IBE)).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lapisan penyangga tanpa afinitas terhadap boron sehingga B tetap terperangkap di antarmuka MgO.</p>
  </details>
  <details>
  <summary><h3>C. Pola Litografi Pilar Nano dan Ion Beam Etching (IBE)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pola litografi pilar nano dan ion beam etching (ibe) pada kajian fabrikasi lapisan tipis dan karakterisasi magnetotransport.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan langkah pembentukan sel MTJ dan katup spin CPP berukuran di bawah 50 nm menggunakan etsa berkas ion.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk aplikasi MRAM dan kepala baca modern, tumpukan tipis harus dipotong menjadi pilar nano berukuran 20&ndash;50 nm.</li><li>Ion Beam Etching (IBE) menggunakan ion Ar<sup>+</sup> digunakan untuk mengetsa logam multi-lapis yang sukar dietsa secara kimia.</li><li>Redeposisi logam di dinding samping pilar harus dibersihkan agar tidak membentuk hubung singkat melintasi penghalang MgO.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio aspek pilar: tinggi/diameter; sudut IBE miring ~30&deg;&ndash;70&deg;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus bocor jika redeposisi dinding samping membentuk jembatan paralel berhambatan 200 &Omega; pada sel MTJ 5 k&Omega;. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 14, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Hambatan total paralel menjadi R<sub>tot</sub> = (200 &times; 5000)/(5200) = 192,3 &Omega;, sehingga 96,2% arus terbuang lewat dinding samping dan TMR efektif runtuh mendekati nol. Latihan: hitung R<sub>tot</sub> jika jembatan paralel bernilai 50 k&Omega; (hasil: 4.545 &Omega;, dampak masih ringan).</p>
  <h4>Batas Cakupan</h4><p>Teknik enkapsulasi oksida SiN/SiO<sub>2</sub> pasca-etsa melindungi pilar dari oksidasi lingkungan.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Anil Medan Magnet dan Rekristalisasi Padat CoFeB/MgO) dan menjadi landasan langsung bagi Subbab D (Pengukuran Magnetotransport Empat-Titik dan Kurva R-H).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kerusakan magnetik tepi (magnetic dead layer) saat memperkecil diameter pilar di bawah 20 nm.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Magnetotransport Empat-Titik dan Kurva R-H</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pengukuran magnetotransport empat-titik dan kurva r-h pada kajian fabrikasi lapisan tipis dan karakterisasi magnetotransport.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan metode Kelvin (4-titik) untuk mengeliminasi resistansi kontak kabel saat mengukur kurva magnetoresistensi minor dan mayor.</p>
  <h4>Poin bahasan</h4><ul><li>Konfigurasi 4-titik menyuntikkan arus konstan lewat dua elektroda luar dan membaca tegangan menggunakan voltmeter berimpedansi tinggi di dua elektroda dalam.</li><li>Loop mayor menyapu medan magnet penuh (membalik baik lapisan bebas maupun lapisan terkunci).</li><li>Loop minor menyapu medan kecil untuk mengisolasi karakteristik sakelar lapisan bebas dan pergeseran offset H<sub>off</sub>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>R(H) = V(H) / I<sub>bias</sub>; H<sub>c</sub> = (H<sub>sw+</sub> &minus; H<sub>sw&minus;</sub>) / 2; H<sub>off</sub> = (H<sub>sw+</sub> + H<sub>sw&minus;</sub>) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak koersivitas H<sub>c</sub> dan medan offset H<sub>off</sub> dari kurva minor MTJ atau katup spin. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lapisan bebas berpindah dari P ke AP di &mu;<sub>0</sub>H<sub>sw+</sub> = +4,5 mT dan kembali ke P di &mu;<sub>0</sub>H<sub>sw&minus;</sub> = &minus;1,5 mT, maka koersivitasnya &mu;<sub>0</sub>H<sub>c</sub> = (4,5 &minus; (&minus;1,5))/2 = 3,0 mT, dan offsetnya &mu;<sub>0</sub>H<sub>off</sub> = (4,5 + (&minus;1,5))/2 = +1,5 mT. Latihan: hitung H<sub>c</sub> dan H<sub>off</sub> jika H<sub>sw+</sub> = +6,0 mT dan H<sub>sw&minus;</sub> = +1,0 mT (hasil: H<sub>c</sub> = 2,5 mT; H<sub>off</sub> = +3,5 mT).</p>
  <h4>Batas Cakupan</h4><p>Metode pengukuran CPP-GMR dengan kawat kontak bersilang memerlukan koreksi efek current crowding.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Pola Litografi Pilar Nano dan Ion Beam Etching (IBE)) dan menjadi landasan langsung bagi Subbab E (Teknik CIPT (Current-In-Plane Tunneling) untuk Uji Wafer Cepat).</p>
  <h4>Kesalahan umum</h4><p>Mengukur resistansi GMR dengan metode 2-titik pada pilar berimpedansi 2 &Omega; sehingga didominasi hambatan kabel 15 &Omega;.</p>
  </details>
  <details>
  <summary><h3>E. Teknik CIPT (Current-In-Plane Tunneling) untuk Uji Wafer Cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas teknik cipt (current-in-plane tunneling) untuk uji wafer cepat pada kajian fabrikasi lapisan tipis dan karakterisasi magnetotransport.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali metode uji non-destruktif CIPT untuk mengukur nilai RA dan TMR tumpukan MTJ langsung pada wafer polos tanpa litografi pilar.</p>
  <h4>Poin bahasan</h4><ul><li>Probe empat-titik berspasi mikro (1&ndash;10 &mu;m) disusun langsung di atas permukaan film tipis kontinu.</li><li>Pada jarak probe kecil, arus menembus penghalang MgO secara vertikal; pada jarak besar, arus mengalir horizontal di elektroda.</li><li>Fitting dua parameter memberikan estimasi cepat RA dan TMR sebelum wafer masuk tahap litografi mahal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Panjang karakteristik transfer &lambda;<sub>T</sub> = &radic;(RA / (R<sub>atas</sub> + R<sub>bawah</sub>)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang transfer &lambda;<sub>T</sub> dari resistansi lembaran elektroda atas/bawah dan target RA = 10 &Omega;&middot;&mu;m<sup>2</sup>. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R<sub>atas</sub> = 20 &Omega;/sq dan R<sub>bawah</sub> = 10 &Omega;/sq, maka &lambda;<sub>T</sub> = &radic;(10 / 30) = 0,577 &mu;m. Pengukuran CIPT paling akurat bila spasi probe berada di sekitar 0,5&lambda;<sub>T</sub> hingga 5&lambda;<sub>T</sub> (0,3&ndash;3 &mu;m). Latihan: hitung &lambda;<sub>T</sub> bila RA = 40 &Omega;&middot;&mu;m<sup>2</sup> dengan resistansi lembaran sama (hasil: 1,15 &mu;m).</p>
  <h4>Batas Cakupan</h4><p>CIPT tidak dapat menggantikan pengukuran sakelar magnetik langsung pada perangkat nano individual.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Pengukuran Magnetotransport Empat-Titik dan Kurva R-H) dan menjadi landasan langsung bagi Bab 8 (Ketergantungan Bias, Suhu, dan Derau pada MTJ).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan probe berspasi 1 mm untuk menguji tumpukan MTJ ber-RA rendah 2 &Omega;&middot;&mu;m<sup>2</sup> (arus tidak pernah menembus penghalang secara signifikan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ketergantungan Bias, Suhu, dan Derau pada MTJ</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis perilaku non-ideal sambungan terowongan magnetik (MTJ): penurunan TMR terhadap tegangan bias, efek suhu/magnon, serta sumber derau elektronik.</p>
  <details>
  <summary><h3>A. Penurunan TMR terhadap Tegangan Bias (V_half)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas penurunan tmr terhadap tegangan bias (v_half) pada kajian ketergantungan bias, suhu, dan derau pada mtj.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa rasio TMR menurun secara simetris maupun asimetris saat tegangan bias DC diterapkan melintasi penghalang.</p>
  <h4>Poin bahasan</h4><ul><li>Pada bias nol (V &rarr; 0), TMR mencapai nilai maksimum; seiring |V| naik, konduktansi AP meningkat jauh lebih cepat daripada P.</li><li>Tegangan V<sub>1/2</sub> didefinisikan sebagai tegangan bias saat TMR turun menjadi setengah dari nilai bias nolnya.</li><li>Untuk MTJ MgO berkualitas tinggi, V<sub>1/2</sub> mencapai 0,5&ndash;0,8 V, jauh lebih tinggi daripada Al<sub>2</sub>O<sub>3</sub> (~0,3&ndash;0,4 V).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>TMR(V) &approx; TMR(0) / [1 + (V / V<sub>1/2</sub>)<sup>2</sup>].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai TMR pada tegangan operasi baca V = 0,20 V dan tegangan tulis V = 0,60 V jika TMR(0) = 200% dan V<sub>1/2</sub> = 0,60 V. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 5, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada V = 0,20 V: TMR = 200% / [1 + (0,2/0,6)<sup>2</sup>] = 200% / 1,111 = 180%. Pada V = 0,60 V: TMR = 200% / (1 + 1) = 100%. Latihan: hitung TMR pada V = 0,30 V dengan parameter sama (hasil: 160%).</p>
  <h4>Batas Cakupan</h4><p>Asimetri antara bias positif dan negatif akibat perbedaan dua elektroda hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 7 (Fabrikasi Lapisan Tipis dan Karakterisasi Magnetotransport) dan menjadi landasan langsung bagi Subbab B (Anomali Bias Nol dan Eksitasi Magnon Inelastis).</p>
  <h4>Kesalahan umum</h4><p>Merancang tegangan baca MRAM setinggi tegangan tulis (~0,7 V) tanpa memperhitungkan hilangnya lebih dari 50% sinyal TMR.</p>
  </details>
  <details>
  <summary><h3>B. Anomali Bias Nol dan Eksitasi Magnon Inelastis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas anomali bias nol dan eksitasi magnon inelastis pada kajian ketergantungan bias, suhu, dan derau pada mtj.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penurunan tajam konduktansi di sekitar V = 0 akibat hamburan elektron terowongan dengan magnon antarmuka.</p>
  <h4>Poin bahasan</h4><ul><li>Elektron terowongan berenergi e|V| dapat memancarkan magnon di elektroda feromagnetik sehingga membalik spin elektron.</li><li>Proses inelastis ini membuka kanal baru konduktansi antiparalel dan menekan TMR saat |V| bertambah.</li><li>Turunan kedua d<sup>2</sup>I/dV<sup>2</sup> (IETS) menampilkan puncak magnon di sekitar 10&ndash;30 mV.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ambang eksitasi magnon: e|V| &ge; &hbar;&omega;<sub>magnon</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi frekuensi magnon antarmuka dari puncak simetris spektrum IETS d<sup>2</sup>I/dV<sup>2</sup>. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 5, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika puncak IETS terowongan muncul pada bias |V| = 16,5 mV, maka energi magnon antarmuka adalah 16,5 meV, setara frekuensi f = E/h = (16,5 &times; 10<sup>&minus;3</sup> &times; 1,602 &times; 10<sup>&minus;19</sup>)/(6,626 &times; 10<sup>&minus;34</sup>) = 3,99 THz. Latihan: hitung energi magnon dalam meV untuk f = 2,5 THz (hasil: 10,3 meV).</p>
  <h4>Batas Cakupan</h4><p>Kontribusi fonon penghalang pada &gt;50 mV tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Penurunan TMR terhadap Tegangan Bias (V_half)) dan menjadi landasan langsung bagi Subbab C (Ketergantungan Suhu TMR dan Hukum Bloch T^(3/2)).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan penurunan TMR pada bias 0,1 V semata sebagai efek pemanasan Joule.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan Suhu TMR dan Hukum Bloch T^(3/2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas ketergantungan suhu tmr dan hukum bloch t^(3/2) pada kajian ketergantungan bias, suhu, dan derau pada mtj.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penurunan magnetisasi permukaan dan polarisasi spin P(T) terhadap suhu mengikuti hukum gelombang spin Bloch.</p>
  <h4>Poin bahasan</h4><ul><li>Penurunan magnetisasi antarmuka oleh eksitasi magnon termal menurunkan polarisasi spin P(T) = P<sub>0</sub>(1 &minus; &alpha;T<sup>3/2</sup>).</li><li>Akibatnya, nilai TMR(T) pada suhu ruang jauh lebih rendah daripada nilai suhu kriogenik 4,2 K.</li><li>Antarmuka berkualitas tinggi dengan suhu Curie permukaan tinggi menekan nilai konstanta &alpha;.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P(T) = P<sub>0</sub> (1 &minus; &alpha; T<sup>3/2</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sisa polarisasi P(300 K) dan TMR(300 K) menggunakan model Julliere untuk nilai &alpha; antarmuka tipikal. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P<sub>0</sub> = 0,60 pada 0 K dan &alpha; = 3,0 &times; 10<sup>&minus;5</sup> K<sup>&minus;3/2</sup>, maka pada T = 300 K (T<sup>3/2</sup> = 5.196), diperoleh P(300 K) = 0,60(1 &minus; 0,156) = 0,506. Dalam model Julliere, TMR turun dari 112,5% (0 K) menjadi 68,9% (300 K). Latihan: hitung P(150 K) dengan parameter sama (hasil: 0,567).</p>
  <h4>Batas Cakupan</h4><p>Transisi fasa paramagnetik dekat T<sub>C</sub> melampaui pendekatan T<sup>3/2</sup> Bloch.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Anomali Bias Nol dan Eksitasi Magnon Inelastis) dan menjadi landasan langsung bagi Subbab D (Derau Termal, Derau Tembakan (Shot Noise), dan Derau 1/f).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan parameter &alpha; curah CoFeB saat memodelkan TMR tanpa menyadari magnon antarmuka jauh lebih lunak (~2&ndash;3 kali lipat).</p>
  </details>
  <details>
  <summary><h3>D. Derau Termal, Derau Tembakan (Shot Noise), dan Derau 1/f</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas derau termal, derau tembakan (shot noise), dan derau 1/f pada kajian ketergantungan bias, suhu, dan derau pada mtj.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga komponen derau utama yang membatasi sensitivitas sensor TMR dan kepala baca cakram keras.</p>
  <h4>Poin bahasan</h4><ul><li>Derau termal Johnson-Nyquist: S<sub>V,th</sub> = 4 k<sub>B</sub> T R (independen arus).</li><li>Derau tembakan (shot noise): S<sub>I,shot</sub> = 2 e I (dominan pada MTJ ber-bias besar).</li><li>Derau 1/f (flicker noise): mendominasi frekuensi rendah (&lt;1 kHz) akibat cacat perangkap muatan di oksida atau fluktuasi magnetik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S<sub>V,tot</sub> = 4 k<sub>B</sub> T R + 2 e I R<sup>2</sup> + (&alpha;<sub>H</sub> V<sup>2</sup>) / (A f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rapat spektrum tegangan derau termal dan shot noise pada MTJ 100 &Omega; dengan bias V = 100 mV (I = 1 mA) pada 300 K. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Derau termal: 4(1,381 &times; 10<sup>&minus;23</sup>)(300)(100) = 1,657 &times; 10<sup>&minus;18</sup> V<sup>2</sup>/Hz (&radic;S = 1,29 nV/&radic;Hz). Derau shot: 2(1,602 &times; 10<sup>&minus;19</sup>)(10<sup>&minus;3</sup>)(10<sup>4</sup>) = 3,204 &times; 10<sup>&minus;18</sup> V<sup>2</sup>/Hz (&radic;S = 1,79 nV/&radic;Hz). Latihan: hitung tegangan bias ambang ketika shot noise sama dengan derau termal (hasil: V = 2k<sub>B</sub>T/e = 51,7 mV).</p>
  <h4>Batas Cakupan</h4><p>Kompresi derau akibat korelasi Fano (&lt;1) pada pinhole logam dibahas singkat.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Ketergantungan Suhu TMR dan Hukum Bloch T^(3/2)) dan menjadi landasan langsung bagi Subbab E (Tembus Dielektrik (Breakdown) Penghalang Oksida Tipis).</p>
  <h4>Kesalahan umum</h4><p>Memperkecil luas sensor MTJ tanpa memperhatikan bahwa derau magnetik 1/f meningkat sebanding dengan 1/A.</p>
  </details>
  <details>
  <summary><h3>E. Tembus Dielektrik (Breakdown) Penghalang Oksida Tipis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas tembus dielektrik (breakdown) penghalang oksida tipis pada kajian ketergantungan bias, suhu, dan derau pada mtj.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas tegangan maksimum V<sub>BD</sub> yang dapat ditahan penghalang MgO setebal ~1 nm sebelum rusak permanen.</p>
  <h4>Poin bahasan</h4><ul><li>Pada ketebalan t<sub>I</sub> = 1,0 nm, tegangan 1,0 V menciptakan medan listrik luar biasa besar: E = 1,0 GV/m (10 MV/cm).</li><li>Tegangan tembus khas MgO 1 nm berkisar 1,0&ndash;1,4 V; tegangan tulis STT-MRAM harus dijaga &lt;0,7 V demi ketahanan &gt;10<sup>12</sup> siklus.</li><li>Uji distribusi Weibull digunakan untuk memetakan reliabilitas jangka panjang populasi bit MRAM.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Medan listrik penghalang: E = V / t<sub>I</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung medan listrik dalam MV/cm pada penghalang MgO tebal 0,90 nm saat diberi pulsa tulis 0,45 V dan saat uji tembus 1,20 V. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada V = 0,45 V, E = 0,45 / (0,90 &times; 10<sup>&minus;7</sup> cm) = 5,0 MV/cm (aman untuk operasi berulang). Pada V = 1,20 V, E = 13,3 MV/cm (mendekati ambang kerusakan dielektrik keras). Latihan: hitung E dalam MV/cm jika V = 0,60 V pada tebal 1,2 nm (hasil: 5,0 MV/cm).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme kerusakan dielektrik bertahap (TDDB) tingkat pabrik tidak dijabarkan penuh.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Derau Termal, Derau Tembakan (Shot Noise), dan Derau 1/f) dan menjadi landasan langsung bagi Bab 9 (Magnetoresistensi Terowongan Kristalin pada MgO(001)).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tegangan tulis STT-MRAM mendekati 1,0 V untuk mempercepat sakelar tanpa memperhitungkan penurunan drastis umur simpan penghalang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Magnetoresistensi Terowongan Kristalin pada MgO(001)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan salah satu terobosan terbesar fisika zat padat abad ke-21: penyaringan simetri gelombang Bloch melalui penghalang kristal tunggal MgO(001) yang menghasilkan TMR raksasa.</p>
  <details>
  <summary><h3>A. Pemfilteran Simetri Gelombang Bloch pada Fe/MgO(001)/Fe</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pemfilteran simetri gelombang bloch pada fe/mgo(001)/fe pada kajian magnetoresistensi terowongan kristalin pada mgo(001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prediksi teoretis Butler dan Mathon (2001) bahwa penghalang MgO(001) menyaring elektron berdasarkan simetri fungsi gelombang.</p>
  <h4>Poin bahasan</h4><ul><li>Pada penghalang kristal MgO(001), keadaan gelombang evanesen dikelompokkan menurut simetri: &Delta;<sub>1</sub>, &Delta;<sub>5</sub>, dan &Delta;<sub>2'</sub>.</li><li>Keadaan &Delta;<sub>1</sub> (karakter s-p<sub>z</sub>-d<sub>z<sup>2</sup></sub>) meluruh jauh lebih lambat di dalam MgO dibanding &Delta;<sub>5</sub> dan &Delta;<sub>2'</sub>.</li><li>Pada bcc-Fe(001), pita mayoritas memiliki keadaan &Delta;<sub>1</sub> di E<sub>F</sub>, sedangkan pita minoritas tidak memilikinya (setengah-logam efektif).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Laju peluruhan: &kappa;<sub>&Delta;1</sub> &lt;&lt; &kappa;<sub>&Delta;5</sub> &lt; &kappa;<sub>&Delta;2'</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perbandingan transmisi exp(&minus;2&kappa;t) antara kanal &Delta;<sub>1</sub> dan &Delta;<sub>5</sub> melalui MgO setebal 1,5 nm. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan &kappa;<sub>&Delta;1</sub> = 2,5 nm<sup>&minus;1</sup> dan &kappa;<sub>&Delta;5</sub> = 5,5 nm<sup>&minus;1</sup>. Pada t = 1,5 nm, rasio transmisi T(&Delta;<sub>1</sub>)/T(&Delta;<sub>5</sub>) = exp(2 &times; (5,5&minus;2,5) &times; 1,5) = exp(9,0) = 8.103 kali lipat. Latihan: hitung rasio transmisi tersebut pada ketebalan t = 1,0 nm (hasil: 403 kali).</p>
  <h4>Batas Cakupan</h4><p>Derivasi fungsi gelombang kompleks pita evanesen ab initio dirujuk ke literatur khusus.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 8 (Ketergantungan Bias, Suhu, dan Derau pada MTJ) dan menjadi landasan langsung bagi Subbab B (Penemuan Eksperimen TMR Raksasa 2004 (Parkin dan Yuasa)).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menjelaskan TMR &gt; 200% pada Fe/MgO/Fe menggunakan model Julliere sederhana tanpa simetri gelombang Bloch.</p>
  </details>
  <details>
  <summary><h3>B. Penemuan Eksperimen TMR Raksasa 2004 (Parkin dan Yuasa)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas penemuan eksperimen tmr raksasa 2004 (parkin dan yuasa) pada kajian magnetoresistensi terowongan kristalin pada mgo(001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas pencapaian independen kelompok Yuasa (MBE Fe/MgO/Fe) dan Parkin (sputtering CoFe/MgO/CoFe) pada 2004.</p>
  <h4>Poin bahasan</h4><ul><li>Yuasa dkk. melaporkan TMR 180% pada suhu ruang menggunakan MBE Fe(001)/MgO(001)/Fe(001).</li><li>Secara bersamaan Parkin dkk. melaporkan TMR 220% suhu ruang dengan metode sputtering industri pada CoFe/MgO/CoFe.</li><li>Pada 2008, rekor CoFeB/MgO/CoFeB mencapai TMR 604% pada 300 K dan &gt;1.100% pada 5 K.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rekor laboratorium: TMR(300 K) &approx; 604% (CoFeB/MgO/CoFeB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai polarisasi spin efektif P<sub>eff</sub> yang setara dengan TMR = 604% apabila dipaksakan ke rumus Julliere. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari TMR = 2P<sup>2</sup>/(1&minus;P<sup>2</sup>), diperoleh P<sup>2</sup> = TMR/(TMR+2). Untuk TMR = 6,04, P<sup>2</sup> = 6,04/8,04 = 0,751 sehingga P<sub>eff</sub> = 0,867 (86,7%). Latihan: hitung P<sub>eff</sub> setara untuk TMR = 1.100% pada 5 K (hasil: 0,920 atau 92,0%).</p>
  <h4>Batas Cakupan</h4><p>TMR tinggi tercapai hanya jika arah kristalografi (001) terjaga tanpa dislokasi kisi parah.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Pemfilteran Simetri Gelombang Bloch pada Fe/MgO(001)/Fe) dan menjadi landasan langsung bagi Subbab C (Ketergantungan Osilasi TMR terhadap Ketebalan MgO).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap penghalang MgO selalu memberi TMR &gt; 200% meskipun tumbuh amorf tanpa rekristalisasi (001).</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan Osilasi TMR terhadap Ketebalan MgO</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas ketergantungan osilasi tmr terhadap ketebalan mgo pada kajian magnetoresistensi terowongan kristalin pada mgo(001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan osilasi kecil TMR terhadap t<sub>MgO</sub> akibat interferensi pita kompleks &Delta;<sub>1</sub> dan &Delta;<sub>5</sub> di dalam penghalang kristal.</p>
  <h4>Poin bahasan</h4><ul><li>Tidak seperti Al<sub>2</sub>O<sub>3</sub> amorf, TMR pada Fe/MgO(001)/Fe menampilkan osilasi halus berperiode ~0,3 nm terhadap t<sub>MgO</sub>.</li><li>Osilasi berasal dari percampuran gelombang evanesen bertindak sebagai resonator interferensi di dalam celah pita MgO.</li><li>Ketebalan MgO juga mengatur transisi dari hamburan koheren (t &ge; 1,2 nm) ke rezim resistansi ultra-rendah (t &lt; 0,9 nm).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Periode osilasi khas MgO(001): &Lambda; &approx; 0,31 nm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan periode osilasi 0,31 nm terhadap jumlah lapisan atom (ML) MgO (1 ML &approx; 0,21 nm). Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 5, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Periode 0,31 nm setara dengan 0,31 / 0,21 = 1,48 lapisan atom (ML) MgO. Ini sebabnya ketelitian pertumbuhan skala sub-angstrom sangat memengaruhi nilai TMR puncak. Latihan: berapa ketebalan 5 ML MgO? (hasil: 1,05 nm).</p>
  <h4>Batas Cakupan</h4><p>Efek cacat kekosongan oksigen di dalam MgO yang memotong TMR pada t besar tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Penemuan Eksperimen TMR Raksasa 2004 (Parkin dan Yuasa)) dan menjadi landasan langsung bagi Subbab D (Peran Krusial Elektroda CoFeB dan Ketidakcocokan Kisi).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan ketebalan MgO selalu meningkatkan TMR tanpa batas (nyatanya cacat dan dislokasi akhirnya menurunkannya).</p>
  </details>
  <details>
  <summary><h3>D. Peran Krusial Elektroda CoFeB dan Ketidakcocokan Kisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peran krusial elektroda cofeb dan ketidakcocokan kisi pada kajian magnetoresistensi terowongan kristalin pada mgo(001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan pemilihan paduan Co<sub>40</sub>Fe<sub>40</sub>B<sub>20</sub> sebagai elektroda standar industri bersama MgO.</p>
  <h4>Poin bahasan</h4><ul><li>Ketidakcocokan kisi antara bcc-Fe (a = 2,866 &Aring;) dan fcc-MgO (a/&radic;2 = 2,978 &Aring;) hanya sekitar 3,8%.</li><li>Koefisien ketidakcocokan kecil ini memungkinkan pertumbuhan epitaksial koheren sepanjang 1&ndash;2 nm tanpa dislokasi besar.</li><li>Komposisi B (~20%) membuat film as-deposited amorf sehingga membantu MgO membentuk tekstur (001) mulus di atas permukaan rata.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ketidakcocokan kisi: f = (a<sub>MgO</sub>/&radic;2 &minus; a<sub>Fe</sub>) / a<sub>Fe</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persentase ketidakcocokan kisi antara Fe(001) dan MgO(001) terputar 45&deg;. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan a<sub>MgO</sub> = 4,212 &Aring;, maka a<sub>MgO</sub>/&radic;2 = 2,978 &Aring;. Selisih terhadap a<sub>Fe</sub> = 2,866 &Aring; memberikan f = (2,978&minus;2,866)/2,866 = 3,91%. Latihan: hitung f jika digunakan bcc-Co (a = 2,82 &Aring;) (hasil: 5,60%).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan elektroda paduan Heusler (mis. Co<sub>2</sub>MnSi) dibahas sebagai alternatif masa depan pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Ketergantungan Osilasi TMR terhadap Ketebalan MgO) dan menjadi landasan langsung bagi Subbab E (Anisotropi Magnetik Tegak Lurus Antarmuka (i-PMA) Fe/MgO).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung konstanta kisi a<sub>MgO</sub> = 4,212 &Aring; dengan a<sub>Fe</sub> = 2,866 &Aring; tanpa melakukan rotasi sel satuan 45&deg; (faktor &radic;2).</p>
  </details>
  <details>
  <summary><h3>E. Anisotropi Magnetik Tegak Lurus Antarmuka (i-PMA) Fe/MgO</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas anisotropi magnetik tegak lurus antarmuka (i-pma) fe/mgo pada kajian magnetoresistensi terowongan kristalin pada mgo(001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penemuan luar biasa bahwa antarmuka CoFeB/MgO menghasilkan anisotropi magnetik tegak lurus (PMA) yang kuat.</p>
  <h4>Poin bahasan</h4><ul><li>Hibridisasi antara orbital Fe 3d<sub>z<sup>2</sup></sub> dan O 2p<sub>z</sub> di antarmuka menghasilkan energi anisotropi permukaan K<sub>i</sub> &approx; 1,0&ndash;1,5 mJ/m<sup>2</sup>.</li><li>Untuk lapisan CoFeB tipis (&lt;1,5 nm), energi anisotropi antarmuka K<sub>i</sub>/t mengalahkan energi demagnetisasi bentuk &mu;<sub>0</sub>M<sub>s</sub><sup>2</sup>/2.</li><li>Penemuan i-PMA inilah yang memungkinkan pembuatan p-MTJ (perpendicular MTJ) berkerapatan tinggi untuk STT-MRAM.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>K<sub>eff</sub> = (K<sub>i</sub> / t<sub>F</sub>) &minus; (&mu;<sub>0</sub> M<sub>s</sub><sup>2</sup> / 2) &gt; 0 (syarat PMA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketebalan kritis maksimum t<sub>kritis</sub> agar lapisan CoFeB tetap memiliki orientasi magnetisasi tegak lurus. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk CoFeB dengan &mu;<sub>0</sub>M<sub>s</sub> = 1,2 T (M<sub>s</sub> = 9,55 &times; 10<sup>5</sup> A/m), energi demagnetisasi adalah &mu;<sub>0</sub>M<sub>s</sub><sup>2</sup>/2 = 5,73 &times; 10<sup>5</sup> J/m<sup>3</sup>. Dengan K<sub>i</sub> = 1,0 mJ/m<sup>2</sup>, t<sub>kritis</sub> = (1,0 &times; 10<sup>&minus;3</sup>)/(5,73 &times; 10<sup>5</sup>) = 1,75 nm. Latihan: hitung t<sub>kritis</sub> jika &mu;<sub>0</sub>M<sub>s</sub> = 1,5 T dan K<sub>i</sub> = 1,3 mJ/m<sup>2</sup> (hasil: 1,45 nm).</p>
  <h4>Batas Cakupan</h4><p>Teknik penghalang ganda MgO/CoFeB/Ta/CoFeB/MgO untuk menggandakan K<sub>i</sub> disinggung di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Peran Krusial Elektroda CoFeB dan Ketidakcocokan Kisi) dan menjadi landasan langsung bagi Bab 10 (Torsi Transfer Spin (STT): Fisika Pembalikan Magnetisasi dengan Arus).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lapisan CoFeB setebal 3,0 nm lalu mengharapkan magnetisasinya tetap tegak lurus bidang secara spontan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Torsi Transfer Spin (STT): Fisika Pembalikan Magnetisasi dengan Arus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme Slonczewski-Berger yang memungkinkan arus listrik terpolarisasi spin membalik arah magnetisasi lapisan bebas tanpa medan magnet luar.</p>
  <details>
  <summary><h3>A. Konservasi Momentum Sudut Spin dan Persamaan Slonczewski</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas konservasi momentum sudut spin dan persamaan slonczewski pada kajian torsi transfer spin (stt): fisika pembalikan magnetisasi dengan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan asal torsi transfer spin (STT) saat arus terpolarisasi spin melintasi lapisan feromagnetik tipis yang tak sejajar.</p>
  <h4>Poin bahasan</h4><ul><li>Saat elektron terpolarisasi spin masuk ke lapisan bebas dengan sudut &theta;, komponen spin yang tegak lurus magnetisasi lokal m diserap di dekat antarmuka (&lt;1 nm).</li><li>Berdasarkan konservasi momentum sudut, momentum sudut spin yang hilang diteruskan sebagai torsi mekanis ke magnetisasi lapisan bebas.</li><li>Torsi ini terdiri atas suku seperti-redaman (damping-like) dan suku seperti-medan (field-like).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&tau;<sub>STT</sub> = &tau;<sub>DL</sub> [m &times; (m &times; p)] + &tau;<sub>FL</sub> (m &times; p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju transfer momentum sudut spin oleh arus listrik I = 1,0 mA dengan polarisasi spin P = 0,70. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap elektron membawa spin &hbar;/2. Torsi per satuan waktu adalah &tau; = (&hbar;/2e) P I. Untuk I = 1,0 mA dan P = 0,70, diperoleh &tau; = (1,055 &times; 10<sup>&minus;34</sup> / (3,204 &times; 10<sup>&minus;19</sup>)) &times; 0,70 &times; 10<sup>&minus;3</sup> = 2,30 &times; 10<sup>&minus;19</sup> N&middot;m. Latihan: hitung &tau; jika I = 0,50 mA dan P = 0,80 (hasil: 1,32 &times; 10<sup>&minus;19</sup> N&middot;m).</p>
  <h4>Batas Cakupan</h4><p>Kontribusi torsi field-like yang kecil (~10&ndash;30% pada MTJ) diabaikan pada analisis ambang awal.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 9 (Magnetoresistensi Terowongan Kristalin pada MgO(001)) dan menjadi landasan langsung bagi Subbab B (Persamaan Landau-Lifshitz-Gilbert-Slonczewski (LLGS)).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembalikan STT disebabkan oleh medan magnet Oersted dari kawat arus (nyatanya medan Oersted justru berkurang terhadap ukuran sel, sedangkan STT tetap efisien).</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Landau-Lifshitz-Gilbert-Slonczewski (LLGS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas persamaan landau-lifshitz-gilbert-slonczewski (llgs) pada kajian torsi transfer spin (stt): fisika pembalikan magnetisasi dengan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan suku torsi STT ke dalam persamaan dinamika magnetisasi LLG untuk menganalisis persaingan antara redaman Gilbert dan eksitasi arus.</p>
  <h4>Poin bahasan</h4><ul><li>Dalam medan efektif H<sub>eff</sub>, magnetisasi mengalami presesi di sekitar H<sub>eff</sub> sambil meluruh kembali akibat redaman Gilbert &alpha;.</li><li>Torsi damping-like STT dapat melawan atau memperkuat redaman Gilbert bergantung pada polaritas arus listrik.</li><li>Ketika arus melebihi arus kritis I<sub>c</sub>, redaman efektif menjadi negatif sehingga magnetisasi berosilasi tumbuh lalu berbalik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>dm/dt = &minus;&gamma;&mu;<sub>0</sub>(m &times; H<sub>eff</sub>) + &alpha;(m &times; dm/dt) &minus; &gamma;(&hbar;/(2eM<sub>s</sub>t<sub>F</sub>)) &eta; J [m &times; (m &times; p)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi arah polaritas arus yang menyebabkan pembalikan dari keadaan P ke AP vs dari AP ke P. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 10, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika elektron mengalir dari lapisan terkunci ke lapisan bebas, spin mayoritas menstabilkan keadaan paralel (P). Ketika arah elektron dibalik (dari lapisan bebas ke lapisan terkunci), elektron minoritas dipantulkan kembali sehingga menumpuk dan membalik lapisan bebas ke antiparalel (AP). Latihan: jika &eta;<sub>AP&rarr;P</sub> lebih besar dari &eta;<sub>P&rarr;AP</sub>, arah pembalikan mana yang memiliki arus kritis lebih kecil? (hasil: AP&rarr;P).</p>
  <h4>Batas Cakupan</h4><p>Simulasi mikromagnetik 3D untuk ketidakseragaman suhu dan domain sementara tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Konservasi Momentum Sudut Spin dan Persamaan Slonczewski) dan menjadi landasan langsung bagi Subbab C (Arus Kritis Pembalikan (J_c) untuk Sel In-Plane vs Perpendicular).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah aliran elektron (berlawanan dengan arus konvensional) saat menentukan arah pembalikan STT.</p>
  </details>
  <details>
  <summary><h3>C. Arus Kritis Pembalikan (J_c) untuk Sel In-Plane vs Perpendicular</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas arus kritis pembalikan (j_c) untuk sel in-plane vs perpendicular pada kajian torsi transfer spin (stt): fisika pembalikan magnetisasi dengan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rumus arus kritis J<sub>c</sub> untuk lapisan bebas dalam bidang (in-plane) dan tegak lurus (PMA), membuktikan keunggulan besar p-MTJ.</p>
  <h4>Poin bahasan</h4><ul><li>Pada sel in-plane, torsi STT harus melawan energi demagnetisasi bentuk besar (&mu;<sub>0</sub>M<sub>s</sub>/2) selama gerak presesi.</li><li>Pada sel p-MTJ, magnetisasi memiliki simetri rotasi sehingga faktor M<sub>s</sub>/2 lenyap dari arus kritis.</li><li>Hasilnya, p-MTJ membutuhkan arus kritis 3&ndash;5 kali lebih rendah untuk kestabilan termal &Delta; yang sama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>In-plane: J<sub>c</sub> &prop; &alpha; M<sub>s</sub> t<sub>F</sub> (H<sub>k</sub> + M<sub>eff</sub>/2); Perpendicular (PMA): J<sub>c</sub> = (2e / &hbar;) (&alpha; / &eta;) M<sub>s</sub> t<sub>F</sub> &mu;<sub>0</sub> H<sub>k,eff</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rapat arus kritis J<sub>c</sub> pada sel p-MTJ CoFeB dengan parameter industri tipikal. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan &alpha; = 0,008, &eta; = 0,60, M<sub>s</sub> = 1,0 &times; 10<sup>6</sup> A/m, t<sub>F</sub> = 1,2 nm, dan &mu;<sub>0</sub>H<sub>k,eff</sub> = 0,30 T. Maka J<sub>c</sub> = (2 &times; 1,602 &times; 10<sup>&minus;19</sup> / 1,055 &times; 10<sup>&minus;34</sup>) &times; (0,008/0,60) &times; (10<sup>6</sup>)(1,2 &times; 10<sup>&minus;9</sup>)(0,30) = 1,46 &times; 10<sup>10</sup> A/m<sup>2</sup> (1,46 MA/cm<sup>2</sup>). Latihan: hitung J<sub>c</sub> jika redaman Gilbert &alpha; naik dua kali lipat menjadi 0,016 (hasil: 2,92 MA/cm<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Pembalikan pulsa sub-nanodetik berada di rezim dinamis di mana J<sub>sw</sub> &prop; 1/&tau;<sub>pulsa</sub>.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Persamaan Landau-Lifshitz-Gilbert-Slonczewski (LLGS)) dan menjadi landasan langsung bagi Subbab D (Efisiensi STT, Faktor Termal Delta, dan Kompromi Daya).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai M<sub>eff</sub>/2 pada perhitungan arus kritis p-MTJ tegak lurus.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi STT, Faktor Termal Delta, dan Kompromi Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efisiensi stt, faktor termal delta, dan kompromi daya pada kajian torsi transfer spin (stt): fisika pembalikan magnetisasi dengan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan fundamental antara kestabilan termal retensi data &Delta; = E<sub>b</sub>/(k<sub>B</sub>T) dan arus kritis tulis I<sub>c0</sub>.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk retensi data memori 10 tahun pada suhu operasi 85&deg;C, diperlukan faktor kestabilan termal &Delta; &ge; 60&ndash;80.</li><li>Pada p-MTJ, arus kritis berbanding lurus dengan &Delta;: I<sub>c0</sub> = (4e/&hbar;)(&alpha;/&eta;) k<sub>B</sub>T &Delta;.</li><li>Ini mendorong upaya riset terus-menerus untuk menurunkan redaman &alpha; dan menaikkan efisiensi spin &eta;.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio efisiensi: &Delta; / I<sub>c0</sub> = (&hbar; / (4e k<sub>B</sub> T)) (&eta; / &alpha;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus kritis minimum I<sub>c0</sub> yang dibutuhkan untuk mencapai &Delta; = 60 pada T = 300 K dengan &alpha; = 0,005 dan &eta; = 0,70. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai k<sub>B</sub>T/e pada 300 K adalah 25,85 mV. Maka I<sub>c0</sub> = (4 &times; 1,602 &times; 10<sup>&minus;19</sup> / 1,055 &times; 10<sup>&minus;34</sup>) &times; (0,005/0,70) &times; (4,14 &times; 10<sup>&minus;21</sup>) &times; 60 = 10,8 &mu;A. Latihan: hitung I<sub>c0</sub> jika target &Delta; dinaikkan menjadi 80 (hasil: 14,4 &mu;A).</p>
  <h4>Batas Cakupan</h4><p>Kestabilan termal aktual pada suhu 85&deg;C lebih kecil daripada 27&deg;C sebesar rasio 300/358.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Arus Kritis Pembalikan (J_c) untuk Sel In-Plane vs Perpendicular) dan menjadi landasan langsung bagi Subbab E (Osilator Torsi Spin (STNO) untuk Frekuensi Gelombang Mikro).</p>
  <h4>Kesalahan umum</h4><p>Menghitung arus kritis retensi hanya dari nilai &Delta; pada 300 K tanpa memperhitungkan penurunan K<sub>eff</sub> dan M<sub>s</sub> pada suhu chip 85&deg;C.</p>
  </details>
  <details>
  <summary><h3>E. Osilator Torsi Spin (STNO) untuk Frekuensi Gelombang Mikro</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas osilator torsi spin (stno) untuk frekuensi gelombang mikro pada kajian torsi transfer spin (stt): fisika pembalikan magnetisasi dengan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali penerapan arus DC di dekat ambang I<sub>c</sub> yang mempertahankan presesi magnetisasi kontinu sebagai sumber sinyal RF/mikro kompak.</p>
  <h4>Poin bahasan</h4><ul><li>Bila medan magnet luar menahan pembalikan penuh, arus STT memicu presesi stabil pada frekuensi resonansi feromagnetik (1&ndash;50 GHz).</li><li>Melalui efek GMR atau TMR, osilasi sudut magnetisasi diubah langsung menjadi tegangan AC frekuensi tinggi.</li><li>Frekuensi osilator dapat disetel dengan mudah oleh arus DC dan medan magnet.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daya keluaran STNO: P<sub>RF</sub> &prop; (&Delta;R)<sup>2</sup> I<sub>DC</sub><sup>2</sup> / R<sub>load</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi resonansi dasar Kittel untuk film in-plane yang dioperasikan sebagai STNO pada medan &mu;<sub>0</sub>H = 0,10 T. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan &gamma;/(2&pi;) = 28 GHz/T dan &mu;<sub>0</sub>M<sub>s</sub> = 1,0 T, f = 28 &radic;[0,10 &times; (0,10 + 1,0)] = 28 &times; 0,3317 = 9,29 GHz. Latihan: hitung frekuensi jika medan &mu;<sub>0</sub>H dinaikkan menjadi 0,20 T (hasil: 13,7 GHz).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan STNO untuk komputasi neuromorfik dibahas ringkas pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Efisiensi STT, Faktor Termal Delta, dan Kompromi Daya) dan menjadi landasan langsung bagi Bab 11 (Memori Magnetik Acak: Dari Toggle-MRAM hingga STT-MRAM).</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi STNO sama dengan frekuensi sinyal AC sumber (STNO digerakkan oleh arus DC murni).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Memori Magnetik Acak: Dari Toggle-MRAM hingga STT-MRAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan arsitektur praktis sel 1T-1MTJ pada chip memori magnetik non-volatil serta evolusi dari penulisan medan magnet ke penulisan arus STT.</p>
  <details>
  <summary><h3>A. MRAM Generasi Pertama (Medan Oersted dan Toggle-MRAM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mram generasi pertama (medan oersted dan toggle-mram) pada kajian memori magnetik acak: dari toggle-mram hingga stt-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep penulisan silang dua kawat arus (Word Line dan Bit Line) serta batas skalabilitas yang memicu peralihan ke STT-MRAM.</p>
  <h4>Poin bahasan</h4><ul><li>Sel MRAM generasi pertama menggunakan medan magnet Oersted dari dua kawat bersilang untuk membalik lapisan bebas.</li><li>Skema Toggle-MRAM (dengan lapisan bebas SAF) menekan kesalahan tulis setengah-pilih (half-select disturb).</li><li>Saat ukuran sel diperkecil di bawah 65 nm, arus Oersted yang dibutuhkan melonjak karena koersivitas H<sub>c</sub> naik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Medan Oersted garis lurus: H &approx; I / (2w) (w = lebar kawat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus yang diperlukan kawat selebar 100 nm untuk membangkitkan medan tulis &mu;<sub>0</sub>H = 10 mT (100 Oe). Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari H = I/(2w), diperoleh I = 2 w H = 2(10<sup>&minus;7</sup> m)(10<sup>&minus;2</sup> / 4&pi;&times;10<sup>&minus;7</sup>) = 1,59 mA. Arus sebesar ini mendekati batas elektromigrasi kawat tembaga sempit. Latihan: hitung I jika medan tulis yang dibutuhkan 20 mT (hasil: 3,18 mA).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain sirkuit penggerak baris DRAM/SRAM di luar cakupan fisika.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 10 (Torsi Transfer Spin (STT): Fisika Pembalikan Magnetisasi dengan Arus) dan menjadi landasan langsung bagi Subbab B (Arsitektur Sel 1T-1MTJ pada STT-MRAM).</p>
  <h4>Kesalahan umum</h4><p>Mengira Toggle-MRAM gagal karena sifat fisika MTJ, padahal batas utamanya adalah skalabilitas arus medan Oersted.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Sel 1T-1MTJ pada STT-MRAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas arsitektur sel 1t-1mtj pada stt-mram pada kajian memori magnetik acak: dari toggle-mram hingga stt-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja satu transistor akses CMOS (1T) yang mengendalikan arus baca dan arus tulis dwiarah pada satu elemen MTJ (1MTJ).</p>
  <h4>Poin bahasan</h4><ul><li>Arus tulis mengalir langsung melewati MTJ sehingga hanya bit terpilih yang berbalik (bebas gangguan half-select).</li><li>Kebutuhan ukuran transistor akses ditentukan oleh arus tulis maksimum I<sub>w</sub>.</li><li>Sel 1T-1MTJ terintegrasi langsung pada lapisan logam belakang (BEOL) di atas wafer CMOS standar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jalur arus tulis: P&rarr;AP (arus positif), AP&rarr;P (arus negatif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung lebar minimum saluran transistor W jika kepadatan arus drive CMOS adalah 0,8 mA/&mu;m dan arus tulis MTJ sebesar 80 &mu;A. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Lebar saluran minimum adalah W = 80 &mu;A / (800 &mu;A/&mu;m) = 0,10 &mu;m (100 nm). Jika arus tulis turun menjadi 40 &mu;A, lebar transistor dapat dikecilkan menjadi 50 nm sehingga densitas memori berlipat ganda. Latihan: hitung W bila arus tulis 120 &mu;A dengan drive yang sama (hasil: 150 nm).</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi cross-bar pasif tanpa transistor memerlukan dioda selektor khusus yang tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (MRAM Generasi Pertama (Medan Oersted dan Toggle-MRAM)) dan menjadi landasan langsung bagi Subbab C (Desain p-MTJ Penghalang Ganda dan Kompatibilitas Suhu BEOL).</p>
  <h4>Kesalahan umum</h4><p>Merancang satu jalur tulis searah tanpa memikirkan kemampuan transistor mengalirkan arus dua arah melalui MTJ.</p>
  </details>
  <details>
  <summary><h3>C. Desain p-MTJ Penghalang Ganda dan Kompatibilitas Suhu BEOL</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas desain p-mtj penghalang ganda dan kompatibilitas suhu beol pada kajian memori magnetik acak: dari toggle-mram hingga stt-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arsitektur MgO / CoFeB / Ta(W) / CoFeB / MgO untuk menaikkan kestabilan termal &Delta; sambil bertahan pada proses anil CMOS 400&deg;C.</p>
  <h4>Poin bahasan</h4><ul><li>Dengan dua antarmuka Fe/MgO yang menyumbang K<sub>i</sub>, energi anisotropi efektif berlipat hampir dua kali lipat.</li><li>Lapisan penyisip ultra-tipis W atau Mo (0,2&ndash;0,4 nm) menggantikan Ta sebagai penangkap boron yang lebih tahan suhu 400&deg;C.</li><li>Kestabilan termal &Delta; &gt; 60 dapat dipertahankan hingga diameter sel sub-20 nm.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta; = (K<sub>eff</sub> V) / (k<sub>B</sub> T) = (K<sub>i,total</sub> A &minus; &frac12;&mu;<sub>0</sub>M<sub>s</sub><sup>2</sup> V) / (k<sub>B</sub> T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor kestabilan termal &Delta; untuk p-MTJ penghalang ganda berdiameter 30 nm pada T = 300 K. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Luas sel A = &pi;(15 nm)<sup>2</sup> = 707 nm<sup>2</sup> = 7,07 &times; 10<sup>&minus;16</sup> m<sup>2</sup>. Jika K<sub>eff</sub>t<sub>F</sub> = 0,50 mJ/m<sup>2</sup>, maka E<sub>b</sub> = 0,50 &times; 10<sup>&minus;3</sup> &times; 7,07 &times; 10<sup>&minus;16</sup> = 3,54 &times; 10<sup>&minus;19</sup> J. Dengan k<sub>B</sub>T = 4,14 &times; 10<sup>&minus;21</sup> J, diperoleh &Delta; = 85,5. Latihan: hitung &Delta; jika diameter diperkecil ke 20 nm (hasil: 38,0).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan material elektroda bawah SAF Co/Pt atau Co/Pd beranisotropi tinggi dibahas ringkas.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Arsitektur Sel 1T-1MTJ pada STT-MRAM) dan menjadi landasan langsung bagi Subbab D (Energi Tulis, Kecepatan Sakelar, dan Ketahanan Siklus (Endurance)).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa memperkecil diameter sel p-MTJ tidak membutuhkan peningkatan nilai K<sub>eff</sub>t<sub>F</sub> untuk mempertahankan retensi 10 tahun.</p>
  </details>
  <details>
  <summary><h3>D. Energi Tulis, Kecepatan Sakelar, dan Ketahanan Siklus (Endurance)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas energi tulis, kecepatan sakelar, dan ketahanan siklus (endurance) pada kajian memori magnetik acak: dari toggle-mram hingga stt-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kinerja STT-MRAM dibandingkan SRAM, DRAM, dan Flash dalam hal energi per bit, kecepatan pulsa, dan jumlah siklus tulis.</p>
  <h4>Poin bahasan</h4><ul><li>Energi tulis tipikal sel STT-MRAM berada di kisaran 0,1&ndash;1,0 pJ/bit dengan pulsa 5&ndash;20 ns.</li><li>Ketahanan tulis mencapai &gt;10<sup>12</sup> hingga 10<sup>15</sup> siklus (jauh melampaui Flash ~10<sup>5</sup> siklus).</li><li>Risiko utama pada pulsa sangat cepat (&lt;3 ns) adalah tegangan tulis mendekati V<sub>BD</sub> penghalang MgO.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Energi tulis: E<sub>tulis</sub> = V<sub>w</sub> &times; I<sub>w</sub> &times; &tau;<sub>pulsa</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi tulis satu bit STT-MRAM dengan tegangan 0,60 V, arus 60 &mu;A, dan durasi pulsa 10 ns. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>E<sub>tulis</sub> = 0,60 &times; (60 &times; 10<sup>&minus;6</sup>) &times; (10 &times; 10<sup>&minus;9</sup>) = 3,60 &times; 10<sup>&minus;13</sup> J = 0,36 pJ (360 fJ). Latihan: hitung E<sub>tulis</sub> jika pulsa dipersingkat menjadi 5 ns dengan arus naik menjadi 90 &mu;A (hasil: 0,27 pJ).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain penguat indra (sense amplifier) CMOS tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Desain p-MTJ Penghalang Ganda dan Kompatibilitas Suhu BEOL) dan menjadi landasan langsung bagi Subbab E (Gangguan Baca (Read Disturb) dan Margin Pembacaan).</p>
  <h4>Kesalahan umum</h4><p>Mengira STT-MRAM memiliki keterbatasan keausan fisik 10<sup>5</sup> siklus seperti memori Flash berbasis perangkap muatan.</p>
  </details>
  <details>
  <summary><h3>E. Gangguan Baca (Read Disturb) dan Margin Pembacaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas gangguan baca (read disturb) dan margin pembacaan pada kajian memori magnetik acak: dari toggle-mram hingga stt-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dilema desain antara menurunkan arus baca I<sub>r</sub> agar tidak membalik bit secara tak sengaja dan menjaga sinyal tegangan baca cukup besar.</p>
  <h4>Poin bahasan</h4><ul><li>Karena jalur baca dan tulis pada STT-MRAM sama (dua-terminal), arus baca yang terlalu besar berpeluang memicu pembalikan stokastik.</li><li>Peluang kesalahan baca bergantung eksponensial pada (1 &minus; I<sub>r</sub>/I<sub>c0</sub>) dan faktor &Delta;.</li><li>Rasio TMR &gt; 150% sangat membantu memisahkan distribusi tegangan keadaan P dan AP sehingga arus baca dapat dibuat kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan beda sinyal: &Delta;V<sub>baca</sub> = I<sub>r</sub> (R<sub>AP</sub> &minus; R<sub>P</sub>) = I<sub>r</sub> R<sub>P</sub> &times; TMR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih tegangan baca antara bit 0 (P) dan bit 1 (AP) untuk I<sub>r</sub> = 15 &mu;A, R<sub>P</sub> = 5 k&Omega;, dan TMR = 150%. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan TMR = 1,50, R<sub>AP</sub> = 12,5 k&Omega; sehingga R<sub>AP</sub> &minus; R<sub>P</sub> = 7,5 k&Omega;. Selisih tegangan baca adalah &Delta;V<sub>baca</sub> = 15 &mu;A &times; 7,5 k&Omega; = 112,5 mV. Latihan: hitung &Delta;V<sub>baca</sub> jika TMR turun menjadi 80% (hasil: 60 mV).</p>
  <h4>Batas Cakupan</h4><p>Koreksi kesalahan perangkat keras (ECC) tingkat sistem di luar cakupan fisika.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Energi Tulis, Kecepatan Sakelar, dan Ketahanan Siklus (Endurance)) dan menjadi landasan langsung bagi Bab 12 (Torsi Spin-Orbit (SOT), Efek Hall Spin, dan SOT-MRAM).</p>
  <h4>Kesalahan umum</h4><p>Memilih arus baca mendekati 50% arus kritis I<sub>c0</sub> sehingga memicu tingkat kesalahan read disturb tinggi pada miliaran siklus baca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Torsi Spin-Orbit (SOT), Efek Hall Spin, dan SOT-MRAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan pemisahan jalur tulis dan baca pada perangkat tiga-terminal berbasis efek Hall spin (SHE) dan efek Rashba-Edelstein pada logam berat.</p>
  <details>
  <summary><h3>A. Efek Hall Spin (SHE) pada Logam Berat (Pt, Ta, W)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efek hall spin (she) pada logam berat (pt, ta, w) pada kajian torsi spin-orbit (sot), efek hall spin, dan sot-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konversi arus muatan dalam bidang J<sub>c</sub> menjadi arus spin tegak lurus J<sub>s</sub> akibat hamburan spin-orbit intrinsik maupun ekstrinsik.</p>
  <h4>Poin bahasan</h4><ul><li>Ketika arus listrik mengalir melalui logam berat (Pt, &beta;-Ta, &beta;-W), elektron spin naik dan turun dibelokkan ke sisi berlawanan.</li><li>Sudut Hall spin &theta;<sub>SH</sub> = J<sub>s</sub>/J<sub>c</sub> mencapai ~0,07&ndash;0,15 (Pt), ~&minus;0,15 (&beta;-Ta), dan ~&minus;0,30 hingga &minus;0,40 (&beta;-W).</li><li>Arus spin murni J<sub>s</sub> memasuki lapisan feromagnetik di atasnya dan memberikan torsi kuat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut Hall spin: &theta;<sub>SH</sub> = (2e / &hbar;) (J<sub>s</sub> / J<sub>c</sub>) (dalam satuan sama: &theta;<sub>SH</sub> = J<sub>s</sub><sup>muatan</sup> / J<sub>c</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kepadatan arus spin J<sub>s</sub> yang dibangkitkan oleh arus muatan J<sub>c</sub> = 5 &times; 10<sup>11</sup> A/m<sup>2</sup> pada strip &beta;-W dengan &theta;<sub>SH</sub> = 0,30. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>J<sub>s</sub> = &theta;<sub>SH</sub> &times; J<sub>c</sub> = 0,30 &times; 5 &times; 10<sup>11</sup> = 1,50 &times; 10<sup>11</sup> A/m<sup>2</sup>. Arus spin efektif sebesar ini dapat diperkuat lagi oleh faktor geometri lebar/tebal strip. Latihan: hitung J<sub>s</sub> pada Pt (&theta;<sub>SH</sub> = 0,10) untuk J<sub>c</sub> = 4 &times; 10<sup>11</sup> A/m<sup>2</sup> (hasil: 4,0 &times; 10<sup>10</sup> A/m<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Efek spin-orbit antarmuka Rashba-Edelstein dirinci pada subbab B.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 11 (Memori Magnetik Acak: Dari Toggle-MRAM hingga STT-MRAM) dan menjadi landasan langsung bagi Subbab B (Efek Rashba-Edelstein pada Antarmuka Tak-Simetris).</p>
  <h4>Kesalahan umum</h4><p>Mengira logam ringan seperti Cu atau Al dapat menghasilkan sudut Hall spin besar setara Pt atau W.</p>
  </details>
  <details>
  <summary><h3>B. Efek Rashba-Edelstein pada Antarmuka Tak-Simetris</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efek rashba-edelstein pada antarmuka tak-simetris pada kajian torsi spin-orbit (sot), efek hall spin, dan sot-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami munculnya akumulasi spin antarmuka pada batas bahan dengan kerusakan simetri inversi (seperti Pt/Co atau Bi<sub>2</sub>Se<sub>3</sub>/FM).</p>
  <h4>Poin bahasan</h4><ul><li>Potensial listrik antarmuka menciptakan medan spin-orbit efektif yang mengunci arah spin tegak lurus momentum elektron.</li><li>Saat arus listrik mengalir, pergeseran permukaan Fermi menghasilkan polarisasi spin neto di antarmuka.</li><li>Torsi dari Rashba-Edelstein biasanya memperkaya komponen field-like sekaligus berkontribusi pada torsi damping-like.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hamiltonian Rashba: H<sub>R</sub> = &alpha;<sub>R</sub> (k &times; &sigma;) &middot; z&#770;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan arah polarisasi spin akumulasi antara Efek Hall Spin dan Efek Rashba saat arus mengalir sepanjang sumbu +x. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk arus sepanjang +x dan normal bidang +z, vektor arah spin akumulasi memenuhi &sigma; &prop; (z&#770; &times; x&#770;) = &plusmn;y&#770;. Kedua mekanisme menghasilkan polarisasi dalam bidang sejajar sumbu y sehingga saling berjumlah. Latihan: tentukan sumbu polarisasi spin jika arus diarahkan sepanjang +y (hasil: sumbu x).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan parameter kopling &alpha;<sub>R</sub> skala atomik tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Efek Hall Spin (SHE) pada Logam Berat (Pt, Ta, W)) dan menjadi landasan langsung bagi Subbab C (Pembalikan SOT pada Magnet Tegak Lurus dan Syarat Medan Dalam-Bidang).</p>
  <h4>Kesalahan umum</h4><p>Memisahkan 100% torsi damping-like hanya ke SHE curah tanpa mengakui potensi kontribusi antarmuka Rashba.</p>
  </details>
  <details>
  <summary><h3>C. Pembalikan SOT pada Magnet Tegak Lurus dan Syarat Medan Dalam-Bidang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pembalikan sot pada magnet tegak lurus dan syarat medan dalam-bidang pada kajian torsi spin-orbit (sot), efek hall spin, dan sot-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pembalikan deterministik magnetisasi tegak lurus oleh polarisasi spin y membutuhkan pemecahan simetri dengan medan dalam-bidang H<sub>x</sub>.</p>
  <h4>Poin bahasan</h4><ul><li>Pada lapisan bebas p-MTJ (z), spin dari arus +x berpolarisasi sepanjang &plusmn;y.</li><li>Torsi m &times; (m &times; y&#770;) simetris terhadap keadaan +z dan &minus;z sehingga tanpa medan bantu akan menghasilkan pembalikan acak.</li><li>Pemberian medan magnet kecil H<sub>x</sub> sejajar arus memecah simetri dan membuat arah pembalikan deterministik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Arus kritis SOT (batas makrospin): J<sub>c,SOT</sub> = (2e / &hbar;) (&mu;<sub>0</sub> M<sub>s</sub> t<sub>F</sub> / &theta;<sub>SH</sub>) (H<sub>k,eff</sub> / 2 &minus; H<sub>x</sub> / &radic;2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rapat arus kritis SOT untuk CoFeB/Pt (t<sub>F</sub> = 1,0 nm, M<sub>s</sub> = 10<sup>6</sup> A/m, &theta;<sub>SH</sub> = 0,12, &mu;<sub>0</sub>H<sub>k,eff</sub> = 0,40 T, &mu;<sub>0</sub>H<sub>x</sub> = 0,05 T). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Faktor medan (0,20 &minus; 0,0354) = 0,1646 T. Maka J<sub>c,SOT</sub> = (3,037 &times; 10<sup>15</sup>) &times; (10<sup>6</sup> &times; 10<sup>&minus;9</sup> / 0,12) &times; 0,1646 = 4,17 &times; 10<sup>12</sup> A/m<sup>2</sup> (pada sistem nyata berkurang karena nukleasi termal). Latihan: hitung penurunan J<sub>c,SOT</sub> jika &theta;<sub>SH</sub> naik ke 0,30 pada &beta;-W (hasil: 1,67 &times; 10<sup>12</sup> A/m<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan bebas medan menggunakan antiferomagnet atau gradien ketebalan dibahas ringkas.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Efek Rashba-Edelstein pada Antarmuka Tak-Simetris) dan menjadi landasan langsung bagi Subbab D (Arsitektur SOT-MRAM Tiga-Terminal vs STT-MRAM).</p>
  <h4>Kesalahan umum</h4><p>Mencoba membalik lapisan bebas tegak lurus menggunakan arus SOT murni tanpa medan dalam-bidang H<sub>x</sub> ataupun mekanisme pemecah simetri bawaan.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur SOT-MRAM Tiga-Terminal vs STT-MRAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas arsitektur sot-mram tiga-terminal vs stt-mram pada kajian torsi spin-orbit (sot), efek hall spin, dan sot-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan jalur tulis dan baca terpisah pada SOT-MRAM untuk aplikasi cache berkecepatan sangat tinggi (&lt;1 ns).</p>
  <h4>Poin bahasan</h4><ul><li>Pada SOT-MRAM, arus tulis hanya mengalir di saluran logam berat (tidak pernah melewati penghalang MgO).</li><li>Hal ini menghilangkan risiko tembus dielektrik saat pulsa tulis ultra-cepat sub-nanodetik dan menaikkan daya tahan ke &gt;10<sup>15</sup> siklus.</li><li>Kekurangannya adalah ukuran sel lebih besar karena memerlukan dua transistor akses (2T-1MTJ).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio keuntungan kecepatan: &tau;<sub>SOT</sub> &approx; 0,2&ndash;1 ns vs &tau;<sub>STT</sub> &approx; 5&ndash;20 ns.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan empat parameter kunci antara STT-MRAM (1T-1MTJ) dan SOT-MRAM (2T-1MTJ). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari sisi keandalan penghalang, pada STT-MRAM arus 100 &mu;A menembus MgO 1 nm; pada SOT-MRAM arus baca hanya ~10 &mu;A yang menembus MgO sehingga tegangan pada oksida turun 10 kali lipat. Latihan: hitung penurunan energi disipasi oksida (V<sup>2</sup>/R) jika tegangan oksida turun 10 kali (hasil: 100 kali lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Integrasi sel SOT-MRAM bebas medan magnet luar dalam skala komersial masih dalam tahap pengembangan lanjut.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Pembalikan SOT pada Magnet Tegak Lurus dan Syarat Medan Dalam-Bidang) dan menjadi landasan langsung bagi Subbab E (Efisiensi Transparansi Spin Antarmuka (T_int)).</p>
  <h4>Kesalahan umum</h4><p>Menyarankan SOT-MRAM sebagai pengganti langsung eFlash padat tanpa menghitung penalti luas sel 2T.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Transparansi Spin Antarmuka (T_int)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efisiensi transparansi spin antarmuka (t_int) pada kajian torsi spin-orbit (sot), efek hall spin, dan sot-mram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa tidak semua arus spin yang dibangkitkan di dalam logam berat berhasil memasuki lapisan feromagnetik.</p>
  <h4>Poin bahasan</h4><ul><li>Pencampuran balik spin (spin backflow) dan kehilangan memori spin antarmuka mengurangi sudut Hall spin efektif &theta;<sub>SH,eff</sub>.</li><li>Parameter transparansi antarmuka T<sub>int</sub> ditentukan oleh konduktansi pencampuran spin G<sub>&uarr;&darr;</sub> dan resistivitas logam berat.</li><li>Penyisipan lapisan tipis (~0,2 nm) atau perlakuan plasma dapat mengoptimalkan T<sub>int</sub>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&theta;<sub>SH,eff</sub> = T<sub>int</sub> &times; &theta;<sub>SH,intrinsik</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai &theta;<sub>SH,intrinsik</sub> bila nilai efektif yang terukur adalah &theta;<sub>SH,eff</sub> = 0,08 dan transparansi antarmuka T<sub>int</sub> = 0,40. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>&theta;<sub>SH,intrinsik</sub> = 0,08 / 0,40 = 0,20. Memperbaiki antarmuka sehingga T<sub>int</sub> naik menjadi 0,65 akan langsung mendongkrak &theta;<sub>SH,eff</sub> menjadi 0,13 tanpa mengganti material. Latihan: hitung &theta;<sub>SH,eff</sub> jika T<sub>int</sub> = 0,50 dan &theta;<sub>SH,intrinsik</sub> = 0,30 (hasil: 0,15).</p>
  <h4>Batas Cakupan</h4><p>Model difusi spin multi-lapis lengkap tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Arsitektur SOT-MRAM Tiga-Terminal vs STT-MRAM) dan menjadi landasan langsung bagi Bab 13 (Kepala Baca Cakram Keras (Hard Disk Read Head)).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai &theta;<sub>SH,eff</sub> hasil pengukuran torsi pada satu ketebalan Pt sebagai konstanta intrinsik bahan universal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kepala Baca Cakram Keras (Hard Disk Read Head)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji aplikasi komersial pertama dan paling ikonik dari GMR dan TMR: membaca bit magnetik berukuran puluhan nanometer pada piringan cakram keras.</p>
  <details>
  <summary><h3>A. Evolusi Kepala Baca: Induktif, AMR, CIP-GMR, dan TMR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas evolusi kepala baca: induktif, amr, cip-gmr, dan tmr pada kajian kepala baca cakram keras (hard disk read head).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak lompatan kerapatan areal penyimpanan cakram keras dari &lt;1 Gbit/in<sup>2</sup> hingga melampaui 1 Tbit/in<sup>2</sup>.</p>
  <h4>Poin bahasan</h4><ul><li>Kepala baca induktif memerlukan kecepatan linier tinggi dan melambat kinerjanya saat bit mengecil.</li><li>Kepala baca AMR (1991) lalu CIP-GMR (1997) dan TMR (2005) secara langsung membaca medan bocor magnetostatik (H<sub>stray</sub>) dari transisi bit.</li><li>Peningkatan rasio MR memungkinkan pengurangan luas bit lebih dari 1.000 kali lipat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan areal: AD = BPI (bit/inci) &times; TPI (trek/inci).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ukuran satu bit magnetik (panjang bit &times; lebar trek) untuk cakram keras berkerapatan areal 1,0 Tbit/in<sup>2</sup>. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Luas 1 in<sup>2</sup> = 645,16 mm<sup>2</sup> = 6,4516 &times; 10<sup>14</sup> nm<sup>2</sup>. Untuk 1,0 &times; 10<sup>12</sup> bit/in<sup>2</sup>, luas per bit adalah 645 nm<sup>2</sup>. Jika rasio aspek lebar trek terhadap panjang bit adalah 4:1, maka panjang bit ~12,7 nm dan lebar trek ~50,8 nm. Latihan: hitung luas per bit untuk kerapatan 500 Gbit/in<sup>2</sup> (hasil: 1.290 nm<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme perekaman kepala tulis (induktif, PMR, HAMR) hanya disinggung sebagai pasangan sistem.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 12 (Torsi Spin-Orbit (SOT), Efek Hall Spin, dan SOT-MRAM) dan menjadi landasan langsung bagi Subbab B (Linearisasi Respon Kepala Baca (Crossed-Anisotropy)).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kepala baca modern pada hard disk berkapasitas terabita masih menggunakan efek AMR atau induktif klasik.</p>
  </details>
  <details>
  <summary><h3>B. Linearisasi Respon Kepala Baca (Crossed-Anisotropy)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas linearisasi respon kepala baca (crossed-anisotropy) pada kajian kepala baca cakram keras (hard disk read head).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana magnetisasi lapisan bebas diatur tegak lurus (90&deg;) terhadap lapisan terkunci saat medan luar nol agar keluaran R(H) linear.</p>
  <h4>Poin bahasan</h4><ul><li>Sensor GMR/TMR merespons terhadap cos(&theta;), di mana &theta; adalah sudut antara lapisan bebas dan lapisan terkunci.</li><li>Jika kedua lapisan sejajar atau antiparalel pada H = 0, kemiringan dR/dH = 0 sehingga sensitivitas nol.</li><li>Dengan menyetel sudut istirahat &theta;<sub>0</sub> = 90&deg; (crossed anisotropy), keluaran menjadi linear terhadap medan kecil: cos(90&deg; &minus; &delta;&theta;) &approx; sin(&delta;&theta;) &approx; &delta;&theta;.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;R / R<sub>0</sub> &prop; &Delta;&theta; &approx; H<sub>stray</sub> / H<sub>eff</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perubahan sudut &delta;&theta; dan sinyal linier sensor saat medan bocor bit 5 mT bekerja pada lapisan bebas dengan H<sub>eff</sub> = 50 mT. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk H<sub>stray</sub> / H<sub>eff</sub> = 5/50 = 0,10, sudut simpang adalah &delta;&theta; = arcsin(0,10) = 5,74&deg; (0,10 rad). Jika &Delta;R<sub>max</sub> = 40 &Omega; (selisih P ke AP), keluaran linear mencapai 0,10 &times; 20 &Omega; = 2,0 &Omega;. Latihan: hitung &delta;&theta; bila H<sub>stray</sub> = 10 mT (hasil: 11,5&deg;).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan bias magnet permanen di samping sensor (abutted junction) mencegah pembentukan domain magnetik liar.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Evolusi Kepala Baca: Induktif, AMR, CIP-GMR, dan TMR) dan menjadi landasan langsung bagi Subbab C (Desain Pelindung Magnetik (Magnetic Shielding) dan Resolusi Spasial).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan sensor kepala baca tanpa penyesuaian sudut istirahat 90&deg; sehingga sinyal positif dan negatif bit tak dapat dibedakan.</p>
  </details>
  <details>
  <summary><h3>C. Desain Pelindung Magnetik (Magnetic Shielding) dan Resolusi Spasial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas desain pelindung magnetik (magnetic shielding) dan resolusi spasial pada kajian kepala baca cakram keras (hard disk read head).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami fungsi dua pelindung Permalloy (S1 dan S2) yang mengapit sensor baca untuk menentukan jarak resolusi bit (shield-to-shield spacing, SSS).</p>
  <h4>Poin bahasan</h4><ul><li>Tanpa pelindung magnetik, sensor akan ikut merasakan medan bocor dari bit-bit tetangga di depan dan belakangnya.</li><li>Dua pelindung magnetik lunak menyerap fluks bit tetangga sehingga sensor hanya membaca transisi tepat di bawah celah SSS.</li><li>Pada kerapatan &gt;1 Tbit/in<sup>2</sup>, nilai SSS menyusut hingga di bawah 20 nm.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Resolusi linier maksimum &approx; 1 / SSS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak celah pelindung SSS maksimum jika panjang satu bit magnetik adalah 15 nm (kriteria praktis SSS &le; 1,5 &times; panjang bit). Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>SSS<sub>max</sub> = 1,5 &times; 15 nm = 22,5 nm. Mengingat ruang ini harus memuat seluruh tumpukan TMR (seed, AFM, SAF, MgO, free layer, cap) beserta celah isolasi, setiap lapisan harus dirancang ultra-tipis (1&ndash;3 nm). Latihan: hitung panjang bit minimum yang dapat diatasi celah SSS = 18 nm dengan aturan sama (hasil: 12 nm).</p>
  <h4>Batas Cakupan</h4><p>Tantangan penulisan panas (HAMR) untuk melampaui batas superparamagnetik media dibahas singkat.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Linearisasi Respon Kepala Baca (Crossed-Anisotropy)) dan menjadi landasan langsung bagi Subbab D (Kecepatan Terbang (Fly Height) dan Pengurangan Jarak Magnetik).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk lapisan pelindung terlalu dekat sehingga timbul hubung singkat listrik ke sensor baca.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Terbang (Fly Height) dan Pengurangan Jarak Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kecepatan terbang (fly height) dan pengurangan jarak magnetik pada kajian kepala baca cakram keras (hard disk read head).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peluruhan eksponensial medan bocor bit magnetik terhadap jarak terbang kepala baca (aturan Wallace).</p>
  <h4>Poin bahasan</h4><ul><li>Medan magnetik dari rekaman berperiode panjang gelombang &lambda; meluruh sebagai exp(&minus;2&pi;d/&lambda;) pada jarak d.</li><li>Akibatnya, jarak terbang kepala baca modern di atas permukaan cakram ditekan hingga 1&ndash;2 nm (lebih kecil dari ukuran virus).</li><li>Penambahan lapisan pelindung karbon DLC (diamond-like carbon) menjaga integritas mekanis saat terjadi kontak sesaat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor kerugian spasi Wallace: L<sub>d</sub> (dB) = 54,6 &times; (d / &lambda;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kehilangan sinyal (dalam dB) akibat jarak magnetik total d = 6 nm untuk bit berpanjang gelombang &lambda; = 30 nm. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 13, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>L<sub>d</sub> = 54,6 &times; (6 / 30) = 10,92 dB (penurunan amplitudo tegangan menjadi 10<sup>&minus;10,92/20</sup> = 0,284 atau 28,4% dari nilai di permukaan). Latihan: hitung L<sub>d</sub> bila jarak magnetik ditekan ke 3 nm (hasil: 5,46 dB).</p>
  <h4>Batas Cakupan</h4><p>Aerodinamika slider bantalan udara tidak dibahas dalam buku fisika ini.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Desain Pelindung Magnetik (Magnetic Shielding) dan Resolusi Spasial) dan menjadi landasan langsung bagi Subbab E (CPP-GMR vs TMR untuk Kepala Baca Generasi Berikutnya).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketebalan lapisan pelindung DLC di piringan dan di kepala baca saat menghitung jarak magnetik efektif d.</p>
  </details>
  <details>
  <summary><h3>E. CPP-GMR vs TMR untuk Kepala Baca Generasi Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas cpp-gmr vs tmr untuk kepala baca generasi berikutnya pada kajian kepala baca cakram keras (hard disk read head).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off antara resistansi rendah CPP-GMR (derau shot lebih kecil, bandwidth lebih tinggi) dengan TMR rasio sinyal besar.</p>
  <h4>Poin bahasan</h4><ul><li>Pada lebar baca &lt;30 nm, resistansi elemen TMR ber-RA 1 &Omega;&middot;&mu;m<sup>2</sup> melonjak ke &gt;1 k&Omega; sehingga konstanta waktu RC membatasi kecepatan baca.</li><li>Elemen CPP-GMR berbasis paduan Heusler menawarkan RA jauh lebih kecil (&lt;0,1 &Omega;&middot;&mu;m<sup>2</sup>) dan derau termal lebih rendah.</li><li>Hingga kini TMR ber-RA ultra-rendah tetap dominan berkat teknologi penghalang MgO ultra-tipis (~0,7&ndash;0,8 nm).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>R<sub>read</sub> = RA / (w &times; h); f<sub>RC</sub> = 1 / (2&pi; R<sub>read</sub> C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung resistansi sensor baca TMR berukuran 30 nm &times; 30 nm untuk nilai RA = 1,0 &Omega;&middot;&mu;m<sup>2</sup> dan RA = 0,5 &Omega;&middot;&mu;m<sup>2</sup>. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Luas sensor A = (0,030 &mu;m)<sup>2</sup> = 9,0 &times; 10<sup>&minus;4</sup> &mu;m<sup>2</sup>. Untuk RA = 1,0 &Omega;&middot;&mu;m<sup>2</sup>, R = 1.111 &Omega;. Untuk RA = 0,5 &Omega;&middot;&mu;m<sup>2</sup>, R = 556 &Omega;. Latihan: hitung R jika ukuran menyusut ke 20 nm &times; 20 nm dengan RA = 0,5 &Omega;&middot;&mu;m<sup>2</sup> (hasil: 1.250 &Omega;).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan antara TMR dan CPP-GMR bergantung pada kemajuan pembuatan paduan Heusler suhu ruang.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Kecepatan Terbang (Fly Height) dan Pengurangan Jarak Magnetik) dan menjadi landasan langsung bagi Bab 14 (Sensor Magnetik GMR dan TMR di Luar Penyimpanan Data).</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan ukuran sensor baca TMR tanpa sekaligus menurunkan nilai RA penghalang MgO.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sensor Magnetik GMR dan TMR di Luar Penyimpanan Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi sensor spintronics di bidang otomotif, robotika, arus listrik industri, dan biosensing.</p>
  <details>
  <summary><h3>A. Sensor Sudut dan Posisi Rotasi untuk Industri & Otomotif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sensor sudut dan posisi rotasi untuk industri & otomotif pada kajian sensor magnetik gmr dan tmr di luar penyimpanan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja konfigurasi jembatan Wheatstone berisi empat elemen GMR atau TMR untuk mengukur sudut poros putar 0&deg;&ndash;360&deg;.</p>
  <h4>Poin bahasan</h4><ul><li>Dengan menempatkan dua jembatan Wheatstone yang berbeda fase 90&deg;, diperoleh sinyal sin(&theta;) dan cos(&theta;).</li><li>Sudut putaran mutlak diperoleh lewat fungsi atan2(V<sub>sin</sub>, V<sub>cos</sub>), kebal terhadap perubahan amplitudo medan magnet luar.</li><li>Konsumsi daya rendah (orde &mu;W&ndash;mW) dan stabilitas suhu tinggi menjadikannya ideal untuk sensor roda ABS dan kemudi elektrik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&theta; = arctan(V<sub>sin</sub> / V<sub>cos</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tegangan keluaran jembatan Wheatstone penuh ber-tegangan catu 3,0 V saat rasio &Delta;R/R = 5% pada orientasi puncak. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jembatan penuh empat resistor aktif (&plusmn;&Delta;R), keluaran memenuhi V<sub>out</sub> = V<sub>cc</sub> (&Delta;R/R). Untuk V<sub>cc</sub> = 3,0 V dan &Delta;R/R = 0,05, diperoleh V<sub>out</sub> = 150 mV. Latihan: hitung V<sub>out</sub> jika digunakan sensor TMR dengan &Delta;R/R = 25% pada V<sub>cc</sub> = 1,0 V (hasil: 250 mV).</p>
  <h4>Batas Cakupan</h4><p>Algoritma kalibrasi offset digital mikrokontroler tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 13 (Kepala Baca Cakram Keras (Hard Disk Read Head)) dan menjadi landasan langsung bagi Subbab B (Sensor Arus Listrik Non-Kontak Berbasis TMR).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu jembatan tunggal (hanya cos(&theta;)) untuk mendeteksi sudut penuh 360&deg; (menyebabkan ambiguitas antara +&theta; dan &minus;&theta;).</p>
  </details>
  <details>
  <summary><h3>B. Sensor Arus Listrik Non-Kontak Berbasis TMR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sensor arus listrik non-kontak berbasis tmr pada kajian sensor magnetik gmr dan tmr di luar penyimpanan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengukuran arus DC/AC busbar daya tinggi tanpa memotong rangkaian menggunakan sensor medan magnet TMR di dekat konduktor.</p>
  <h4>Poin bahasan</h4><ul><li>Menurut hukum Biot-Savart, arus I pada konduktor lurus membangkitkan medan magnet B = &mu;<sub>0</sub>I / (2&pi;r).</li><li>Sensor TMR memiliki jangkauan linear lebar (pT hingga mT) dan respons frekuensi dari DC hingga ratusan kHz.</li><li>Konfigurasi gradien diferensial dua sensor menolak interferensi medan magnet luar seragam (seperti medan bumi).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>B(&mu;T) = 0,2 &times; I(A) / r(m) (faktor 10<sup>6</sup> &times; &mu;<sub>0</sub>/2&pi;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung medan magnet yang dibaca sensor TMR pada jarak r = 10 mm di atas kabel berarus I = 50 A. Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>B = 0,2 &times; 50 / 0,010 = 1.000 &mu;T = 1,0 mT (10 Oe). Jika sensitivitas sensor adalah 20 mV/(V&middot;mT) pada catu 3,3 V, keluaran tegangan mencapai 66 mV. Latihan: hitung B pada jarak 5 mm untuk arus 10 A (hasil: 0,40 mT).</p>
  <h4>Batas Cakupan</h4><p>Isolasi tegangan tinggi kemasan IC sensor mengikuti standar kelistrikan (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Sensor Sudut dan Posisi Rotasi untuk Industri & Otomotif) dan menjadi landasan langsung bagi Subbab C (Deteksi Medan Lemah (Sub-Nanotesla) dan Biosensor Magnetik).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan medan magnet bumi (~50 &mu;T) saat mengukur arus DC kecil di bawah 1 A tanpa pasangan sensor diferensial.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Medan Lemah (Sub-Nanotesla) dan Biosensor Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas deteksi medan lemah (sub-nanotesla) dan biosensor magnetik pada kajian sensor magnetik gmr dan tmr di luar penyimpanan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas pemanfaatan nanopartikel magnetik superparamagnetik yang diberi antibodi dan dibaca oleh larik sensor GMR/TMR (lab-on-a-chip).</p>
  <h4>Poin bahasan</h4><ul><li>Partikel magnetik nano (10&ndash;50 nm) terikat hanya pada biomolekul target di permukaan sensor.</li><li>Saat diberi medan magnet AC eksitasi, momen dipol nanopartikel mengubah resistansi lokal sensor GMR/TMR.</li><li>Teknik ini bebas dari latar belakang optik fluida biologis (tidak seperti deteksi fluoresensi).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Medan dipol partikel pada jarak r: B &approx; (&mu;<sub>0</sub> m<sub>p</sub>) / (4&pi; r<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung medan magnet maksimum tepat di bawah nanopartikel bermomen m<sub>p</sub> = 1,0 &times; 10<sup>&minus;18</sup> A&middot;m<sup>2</sup> pada jarak r = 50 nm. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>B = (10<sup>&minus;7</sup> &times; 10<sup>&minus;18</sup>) / (5,0 &times; 10<sup>&minus;8</sup>)<sup>3</sup> = 10<sup>&minus;25</sup> / (1,25 &times; 10<sup>&minus;22</sup>) = 8,0 &times; 10<sup>&minus;4</sup> T = 0,80 mT (lokal, rata-rata pada luas sensor jauh lebih kecil). Latihan: hitung B jika jarak diperbesar menjadi 100 nm (hasil: 0,10 mT, turun 8 kali).</p>
  <h4>Batas Cakupan</h4><p>Validasi klinis diagnosis penyakit menular berada di luar cakupan (Bidang 05).</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Sensor Arus Listrik Non-Kontak Berbasis TMR) dan menjadi landasan langsung bagi Subbab D (Isolator Digital Magnetik (Magnetic Digital Isolator)).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan partikel superparamagnetik tetap memiliki momen permanen besar saat medan eksitasi dimatikan.</p>
  </details>
  <details>
  <summary><h3>D. Isolator Digital Magnetik (Magnetic Digital Isolator)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas isolator digital magnetik (magnetic digital isolator) pada kajian sensor magnetik gmr dan tmr di luar penyimpanan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penggantian optocoupler lambat dengan kumparan mikro terintegrasi dan penerima GMR/TMR untuk transmisi data melintasi batas isolasi listrik.</p>
  <h4>Poin bahasan</h4><ul><li>Sinyal digital masuk menggerakkan mikro-kumparan primer yang memancarkan pulsa magnetik menembus isolator SiO<sub>2</sub>/poliimida.</li><li>Sensor GMR/TMR di sisi sekunder menangkap pulsa tersebut dengan kecepatan &gt;100 Mbps dan ketahanan isolasi &gt;5 kV.</li><li>Kelebihan utamanya adalah umur pakai panjang tanpa degradasi LED seperti pada optocoupler.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan tembus isolator SiO<sub>2</sub>: &approx; 500 V/&mu;m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketebalan minimum penghalang dielektrik SiO<sub>2</sub> untuk menjamin isolasi aman 5 kV (dengan faktor keamanan 2&times;). Sumber: Chappert, Fert &amp; Van Dau (2007, Nat. Mater. 6, 813).</p>
  <h4>Contoh &amp; latihan</h4><p>Tegangan uji 10 kV dibagi 500 V/&mu;m menghasilkan ketebalan minimum 20 &mu;m. Pada jarak ini, medan kumparan mikro tetap terbaca jelas oleh sensor TMR berkepekaan tinggi. Latihan: hitung ketebalan minimum untuk isolasi kerja 2,5 kV dengan faktor keamanan 2&times; (hasil: 10 &mu;m).</p>
  <h4>Batas Cakupan</h4><p>Rincian sertifikasi keselamatan peralatan listrik industri merujuk Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Deteksi Medan Lemah (Sub-Nanotesla) dan Biosensor Magnetik) dan menjadi landasan langsung bagi Subbab E (Konsentrator Fluks Magnetik untuk Aplikasi Medan Ultra-Lemah).</p>
  <h4>Kesalahan umum</h4><p>Memakai penghalang tipis sub-mikrometer pada isolator daya kV tanpa memperhatikan tegangan tembus dielektrik.</p>
  </details>
  <details>
  <summary><h3>E. Konsentrator Fluks Magnetik untuk Aplikasi Medan Ultra-Lemah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas konsentrator fluks magnetik untuk aplikasi medan ultra-lemah pada kajian sensor magnetik gmr dan tmr di luar penyimpanan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penambahan dua sayap logam magnetik lunak (Permalloy) untuk memfokuskan medan luar ke elemen TMR nano agar sensitivitas naik puluhan kali.</p>
  <h4>Poin bahasan</h4><ul><li>Dengan menempatkan sensor TMR tepat di celah sempit antara dua konsentrator fluks berbentuk corong, rapat fluks magnetik lokal meningkat.</li><li>Faktor penguatan (gain) bergantung pada rasio panjang sayap terhadap lebar celah.</li><li>Teknologi ini memungkinkan sensor TMR mendeteksi medan pT/&radic;Hz mendekati kinerja SQUID pada suhu ruang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor penguatan konsentrator: G<sub>flux</sub> &approx; L<sub>sayap</sub> / d<sub>celah</sub> (hingga batas saturasi permeabilitas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan batas deteksi medan magnet minimum (detectivity) jika penguatan konsentrator adalah 20&times; dan derau sensor awal 200 pT/&radic;Hz. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan penguatan 20 kali, batas deteksi efektif menjadi 200 / 20 = 10 pT/&radic;Hz pada suhu ruang tanpa pendinginan helium cair. Latihan: hitung detectivity jika G<sub>flux</sub> = 40&times; (hasil: 5 pT/&radic;Hz).</p>
  <h4>Batas Cakupan</h4><p>Efek histeresis pada sayap konsentrator dapat menaikkan derau frekuensi sangat rendah.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Isolator Digital Magnetik (Magnetic Digital Isolator)) dan menjadi landasan langsung bagi Bab 15 (Pemompaan Spin, Injeksi Spin, dan Efek Spin Seebeck).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan konsentrator fluks panjang tanpa batas selalu menaikkan gain secara linear tanpa memperhatikan efek demagnetisasi dan saturasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemompaan Spin, Injeksi Spin, dan Efek Spin Seebeck</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembangkitan dan deteksi arus spin murni tanpa aliran muatan listrik netto melalui resonansi feromagnetik, katup spin non-lokal, dan gradien suhu.</p>
  <details>
  <summary><h3>A. Pemompaan Spin (Spin Pumping) dari Resonansi Feromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pemompaan spin (spin pumping) dari resonansi feromagnetik pada kajian pemompaan spin, injeksi spin, dan efek spin seebeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana magnetisasi yang berpresesi (FMR) memompa arus spin murni melintasi antarmuka FM/NM ke logam berat.</p>
  <h4>Poin bahasan</h4><ul><li>Ketika resonansi feromagnetik dieksitasi oleh gelombang mikro, presesi magnetisasi kehilangan momentum sudut spin ke logam normal tetangga.</li><li>Proses ini meningkatkan lebar garis resonansi &Delta;H (peningkatan redaman Gilbert &Delta;&alpha;).</li><li>Pada logam berat (Pt, Ta), arus spin terpompa diubah menjadi tegangan DC melintang melalui efek Hall spin invers (ISHE).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>J<sub>s</sub><sup>pump</sup> = (&hbar; / 4&pi;) g<sub>eff</sub><sup>&uarr;&darr;</sup> (m &times; dm/dt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kenaikan parameter redaman Gilbert &Delta;&alpha; akibat pemompaan spin dari nilai konduktansi pencampuran spin antarmuka. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan rumus &Delta;&alpha; = (&gamma;&hbar; / 4&pi;M<sub>s</sub>t<sub>F</sub>) g<sub>eff</sub><sup>&uarr;&darr;</sup>, untuk g<sub>eff</sub><sup>&uarr;&darr;</sup> = 2,0 &times; 10<sup>19</sup> m<sup>&minus;2</sup>, M<sub>s</sub> = 8,0 &times; 10<sup>5</sup> A/m, dan t<sub>F</sub> = 5,0 nm, diperoleh &Delta;&alpha; &approx; 0,0060 (setara tambahan redaman hampir sebesar &alpha; Permalloy murni). Latihan: hitung &Delta;&alpha; bila ketebalan t<sub>F</sub> digandakan ke 10 nm (hasil: 0,0030).</p>
  <h4>Batas Cakupan</h4><p>Derivasi teori hamburan Tserkovnyak-Brataas-Bauer lengkap tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 14 (Sensor Magnetik GMR dan TMR di Luar Penyimpanan Data) dan menjadi landasan langsung bagi Subbab B (Efek Hall Spin Invers (ISHE) untuk Deteksi Arus Spin Murni).</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan lebar garis FMR pada film tipis selalu akibat ketidakteraturan kristal tanpa memisahkan kontribusi spin pumping.</p>
  </details>
  <details>
  <summary><h3>B. Efek Hall Spin Invers (ISHE) untuk Deteksi Arus Spin Murni</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efek hall spin invers (ishe) untuk deteksi arus spin murni pada kajian pemompaan spin, injeksi spin, dan efek spin seebeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami proses kebalikan dari SHE: arus spin murni J<sub>s</sub> yang masuk ke logam berat menghasilkan medan listrik melintang E<sub>ISHE</sub>.</p>
  <h4>Poin bahasan</h4><ul><li>Elektron spin naik dan turun yang bergerak ke arah berlawanan dibelokkan ke sisi yang sama oleh hamburan spin-orbit sehingga timbul tegangan muatan.</li><li>Arah medan listrik memenuhi E<sub>ISHE</sub> &prop; J<sub>s</sub> &times; &sigma;.</li><li>ISHE menjadi metode standar laboratorium untuk mendeteksi arus spin tanpa memakai elektroda feromagnetik kedua.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E<sub>ISHE</sub> = &theta;<sub>SH</sub> &rho; (J<sub>s</sub> &times; &sigma;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tegangan ISHE yang terukur di sepanjang strip Pt selebar 1 mm dan panjang L = 2 mm akibat arus spin masuk J<sub>s</sub>. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika &theta;<sub>SH</sub> = 0,10, &rho; = 200 n&Omega;&middot;m, J<sub>s</sub> = 1,0 &times; 10<sup>6</sup> A/m<sup>2</sup>, maka medan listrik E<sub>ISHE</sub> = 0,10 &times; (2 &times; 10<sup>&minus;7</sup>) &times; 10<sup>6</sup> = 0,020 V/m. Pada panjang sampel L = 2 mm, tegangan terukur V = 40 &mu;V. Latihan: hitung tegangan V jika panjang strip diperbesar menjadi 5 mm (hasil: 100 &mu;V).</p>
  <h4>Batas Cakupan</h4><p>Sinyal pemanasan termal (efek Nernst) harus dipisahkan lewat uji simetri pembalikan medan magnet.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Pemompaan Spin (Spin Pumping) dari Resonansi Feromagnetik) dan menjadi landasan langsung bagi Subbab C (Katup Spin Non-Lokal (NLSV) untuk Transport Spin Murni).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan setiap tegangan DC yang muncul pada saat eksitasi FMR pasti berasal dari ISHE tanpa memeriksa kontribusi termolistrik atau rektifikasi AMR.</p>
  </details>
  <details>
  <summary><h3>C. Katup Spin Non-Lokal (NLSV) untuk Transport Spin Murni</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas katup spin non-lokal (nlsv) untuk transport spin murni pada kajian pemompaan spin, injeksi spin, dan efek spin seebeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan geometri perangkat empat-terminal di mana arus muatan dan arus difusi spin murni terpisah secara spasial di dalam kawat Cu atau grafena.</p>
  <h4>Poin bahasan</h4><ul><li>Arus listrik I disuntikkan dari FM1 ke ujung kiri saluran NM; spin terakumulasi dan berdifusi secara simetris ke kedua arah.</li><li>Di sisi kanan saluran (jarak L dari FM1, tanpa arus muatan), detektor FM2 mengukur potensial kimia spin &Delta;&mu;.</li><li>Pembalikan magnetisasi FM2 relatif terhadap FM1 membalik tanda tegangan non-lokal V<sub>NL</sub>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>R<sub>NL</sub> = V<sub>NL</sub> / I = (P<sup>2</sup> &rho;<sub>N</sub> l<sub>sf</sub> / A) exp(&minus;L / l<sub>sf</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang difusi spin l<sub>sf</sub> dari penurunan sinyal R<sub>NL</sub> pada dua jarak injektor-detektor berbeda. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 4, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R<sub>NL</sub> = 1,0 m&Omega; pada L<sub>1</sub> = 200 nm dan turun menjadi 0,368 m&Omega; pada L<sub>2</sub> = 600 nm, maka exp(&minus;400/l<sub>sf</sub>) = 1/e sehingga l<sub>sf</sub> = 400 nm. Latihan: perkirakan R<sub>NL</sub> pada L<sub>3</sub> = 1.000 nm (hasil: 0,135 m&Omega;).</p>
  <h4>Batas Cakupan</h4><p>Efek penyerapan spin oleh kontak berimpedansi rendah di luar fokus pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Efek Hall Spin Invers (ISHE) untuk Deteksi Arus Spin Murni) dan menjadi landasan langsung bagi Subbab D (Efek Spin Seebeck (SSE) dan Spintronics Termis (Spin Caloritronics)).</p>
  <h4>Kesalahan umum</h4><p>Mengukur sinyal tegangan pada perangkat lokal dua-terminal lalu menyebutnya arus spin murni.</p>
  </details>
  <details>
  <summary><h3>D. Efek Spin Seebeck (SSE) dan Spintronics Termis (Spin Caloritronics)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efek spin seebeck (sse) dan spintronics termis (spin caloritronics) pada kajian pemompaan spin, injeksi spin, dan efek spin seebeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pembangkitan arus spin dari gradien suhu &nabla;T melintasi antarmuka isolator ferimagnetik YIG dan logam berat Pt.</p>
  <h4>Poin bahasan</h4><ul><li>Pada Y<sub>3</sub>Fe<sub>5</sub>O<sub>12</sub> (YIG) yang merupakan isolator listrik, tidak ada arus elektron yang dapat mengalir.</li><li>Gradien suhu mendorong aliran magnon (kuanta gelombang spin) melintasi antarmuka YIG/Pt.</li><li>Aliran magnon menghasilkan arus spin di dalam Pt yang dideteksi sebagai tegangan listrik melalui ISHE.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V<sub>SSE</sub> &prop; S<sub>S</sub> &nabla;T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beda suhu vertikal &Delta;T yang diperlukan pada tumpukan YIG/Pt setebal 5 &mu;m untuk menghasilkan gradien 10<sup>4</sup> K/m. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Gradien &nabla;T = 10<sup>4</sup> K/m pada ketebalan 5 &mu;m (5 &times; 10<sup>&minus;6</sup> m) hanya membutuhkan beda suhu &Delta;T = 0,05 K (50 mK). Latihan: hitung &Delta;T yang dibutuhkan jika ketebalan film YIG adalah 20 &mu;m pada gradien yang sama (hasil: 0,20 K).</p>
  <h4>Batas Cakupan</h4><p>Aplikasi pemanenan energi panas limbah (spin thermoelectrics) masih menghadapi efisiensi konversi kecil.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Katup Spin Non-Lokal (NLSV) untuk Transport Spin Murni) dan menjadi landasan langsung bagi Subbab E (Efek Spin Nernst dan Pengurangan Efek Parasit Termal).</p>
  <h4>Kesalahan umum</h4><p>Mengira efek Spin Seebeck hanya terjadi pada konduktor listrik feromagnetik (faktanya isolator magnetik YIG justru menghilangkan kontribusi Nernst elektron).</p>
  </details>
  <details>
  <summary><h3>E. Efek Spin Nernst dan Pengurangan Efek Parasit Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efek spin nernst dan pengurangan efek parasit termal pada kajian pemompaan spin, injeksi spin, dan efek spin seebeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sinyal spin Seebeck sejati dari efek Nernst anomali (ANE) dalam percobaan spin caloritronics.</p>
  <h4>Poin bahasan</h4><ul><li>Efek Nernst anomali terjadi langsung di dalam logam feromagnetik akibat gradien suhu dan medan magnet.</li><li>Untuk memisahkan SSE murni, digunakan isolator magnetik seperti YIG atau konfigurasi gradien suhu yang terkarakterisasi ketat.</li><li>Arah sinyal ISHE-SSE selalu tegak lurus baik terhadap arah gradien suhu maupun arah magnetisasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E<sub>ANE</sub> = &minus;N<sub>ANE</sub> (&nabla;T &times; M).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesamaan tanda pembalikan tegangan V saat magnetisasi M dibalik dari +x ke &minus;x. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada SSE, saat M dibalik 180&deg;, tegangan terukur berubah tanda: V(&minus;M) = &minus;V(+M), sehingga komponen ganjil V<sub>odd</sub> = [V(+M) &minus; V(&minus;M)] / 2 mengisolasi efek magnetik dari offset termoelektrik Seebeck biasa. Latihan: jika V(+M) = +18 &mu;V dan V(&minus;M) = &minus;14 &mu;V, hitung komponen magnetik murni dan offset biasa (hasil: V<sub>odd</sub> = 16 &mu;V; offset = +2 &mu;V).</p>
  <h4>Batas Cakupan</h4><p>Rincian kuantifikasi konduktansi termal antarmuka Kapitza berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Efek Spin Seebeck (SSE) dan Spintronics Termis (Spin Caloritronics)) dan menjadi landasan langsung bagi Bab 16 (Spintronics Semikonduktor dan Masalah Ketidaksesuaian Konduktivitas).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan tegangan termal mentah tanpa merata-ratakan simetri ganjil terhadap pembalikan medan magnet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Spintronics Semikonduktor dan Masalah Ketidaksesuaian Konduktivitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji tantangan mengintegrasikan injeksi spin feromagnetik ke dalam platform semikonduktor (Si, GaAs) dan solusi penghalang terowongan.</p>
  <details>
  <summary><h3>A. Masalah Ketidaksesuaian Konduktivitas (Schmidt et al., 2000)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas masalah ketidaksesuaian konduktivitas (schmidt et al., 2000) pada kajian spintronics semikonduktor dan masalah ketidaksesuaian konduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan alasan mengapa injeksi spin langsung dari logam FM ke semikonduktor difusif menghasilkan polarisasi spin mendekati nol (&lt;0,1%).</p>
  <h4>Poin bahasan</h4><ul><li>Konduktivitas logam feromagnetik (&sigma;<sub>FM</sub> &approx; 10<sup>7</sup> S/m) sekitar 10<sup>4</sup>&ndash;10<sup>5</sup> kali lebih besar daripada semikonduktor terdoping (&sigma;<sub>SC</sub> &approx; 10<sup>2</sup>&ndash;10<sup>3</sup> S/m).</li><li>Dalam rezim difusif, hambatan spin didominasi sepenuhnya oleh semikonduktor sehingga asimetri spin logam lenyap.</li><li>Akibatnya polarisasi arus injeksi P<sub>inj</sub> &approx; (&beta;<sub>FM</sub> &sigma;<sub>SC</sub> / &sigma;<sub>FM</sub>) &lt;&lt; 1%.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio hambatan spin: r<sub>FM</sub> / r<sub>SC</sub> = (&rho;<sub>FM</sub> l<sub>sf,FM</sub>) / (&rho;<sub>SC</sub> l<sub>sf,SC</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung polarisasi arus injeksi P<sub>inj</sub> pada kontak ohmik langsung Co/Si tanpa penghalang terowongan. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 7, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan &rho;<sub>FM</sub> = 10<sup>&minus;7</sup> &Omega;&middot;m, l<sub>sf,FM</sub> = 10 nm (r<sub>FM</sub> = 10<sup>&minus;15</sup> &Omega;&middot;m<sup>2</sup>), sedangkan &rho;<sub>SC</sub> = 10<sup>&minus;3</sup> &Omega;&middot;m, l<sub>sf,SC</sub> = 1 &mu;m (r<sub>SC</sub> = 10<sup>&minus;9</sup> &Omega;&middot;m<sup>2</sup>). Maka r<sub>FM</sub>/r<sub>SC</sub> = 10<sup>&minus;6</sup> sehingga efisiensi injeksi kurang dari 0,0001%. Latihan: hitung rasio yang sama jika &rho;<sub>SC</sub> diturunkan ke 10<sup>&minus;5</sup> &Omega;&middot;m (hasil: 10<sup>&minus;4</sup>, masih sangat kecil).</p>
  <h4>Batas Cakupan</h4><p>Semikonduktor magnetik encer (DMS seperti GaMnAs) dibahas singkat pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 15 (Pemompaan Spin, Injeksi Spin, dan Efek Spin Seebeck) dan menjadi landasan langsung bagi Subbab B (Solusi Penghalang Terowongan (Rashba, 2000)).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menginjeksikan spin ke dalam silikon dengan membuat kontak Schottky ohmik murni tanpa lapisan isolator tipis.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Penghalang Terowongan (Rashba, 2000)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas solusi penghalang terowongan (rashba, 2000) pada kajian spintronics semikonduktor dan masalah ketidaksesuaian konduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana menyisipkan lapisan isolator tipis (Al<sub>2</sub>O<sub>3</sub> atau MgO) memulihkan polarisasi injeksi spin ke semikonduktor.</p>
  <h4>Poin bahasan</h4><ul><li>Dengan menambahkan resistansi terowongan bergantung spin r<sub>c</sub> yang sebanding atau lebih besar dari r<sub>SC</sub>, penghalang tersebut mengambil alih kendali resistansi.</li><li>Hal ini memulihkan efisiensi injeksi spin hingga puluhan persen ke dalam Si dan GaAs.</li><li>Namun jika r<sub>c</sub> terlalu besar, waktu hidup spin dan impedansi perangkat menjadi kurang praktis untuk logika cepat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jendela optimum: r<sub>SC</sub> &le; r<sub>c</sub> &le; r<sub>SC</sub> (l<sub>sf,SC</sub> / d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai produk RA penghalang MgO optimum agar r<sub>c</sub> cocok dengan r<sub>SC</sub> = 10<sup>&minus;9</sup> &Omega;&middot;m<sup>2</sup>. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 7, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Konversi satuan: 1 &Omega;&middot;&mu;m<sup>2</sup> = 10<sup>&minus;12</sup> &Omega;&middot;m<sup>2</sup>. Maka r<sub>SC</sub> = 10<sup>&minus;9</sup> &Omega;&middot;m<sup>2</sup> setara dengan RA = 1.000 &Omega;&middot;&mu;m<sup>2</sup> (jauh lebih besar dibanding MTJ memori 10 &Omega;&middot;&mu;m<sup>2</sup>). Latihan: konversikan RA = 500 &Omega;&middot;&mu;m<sup>2</sup> ke satuan &Omega;&middot;m<sup>2</sup> (hasil: 5 &times; 10<sup>&minus;10</sup> &Omega;&middot;m<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Efek bias terowongan pada suhu ruang Si spin-LED hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Masalah Ketidaksesuaian Konduktivitas (Schmidt et al., 2000)) dan menjadi landasan langsung bagi Subbab C (Semikonduktor Magnetik Encer (GaMnAs) dan Batas Suhu Curie).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai RA ultra-rendah (1 &Omega;&middot;&mu;m<sup>2</sup>) untuk injeksi spin ke dalam semikonduktor ber-resistivitas tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Semikonduktor Magnetik Encer (GaMnAs) dan Batas Suhu Curie</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas semikonduktor magnetik encer (gamnas) dan batas suhu curie pada kajian spintronics semikonduktor dan masalah ketidaksesuaian konduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas potensi dan keterbatasan historis Ga<sub>1&minus;x</sub>Mn<sub>x</sub>As sebagai bahan injektor spin bermasukan semikonduktor.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi Mn (~5%&ndash;8%) pada GaAs menghasilkan feromagnetisme yang dimediasi lubang (p-type).</li><li>Keunggulannya adalah kecocokan konduktivitas langsung dengan GaAs dan kemampuan mengatur T<sub>C</sub> dengan medan listrik (gerbang).</li><li>Kelemahan utamanya adalah T<sub>C</sub> maksimum masih di bawah suhu ruang (~190&ndash;200 K), jauh dari ambang 300 K.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rekor T<sub>C</sub> Ga<sub>1&minus;x</sub>Mn<sub>x</sub>As: ~190&ndash;200 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih suhu Curie GaMnAs terhadap syarat minimum perangkat komersial suhu ruang (300 K + margin 85&deg;C). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T<sub>C</sub> = 200 K, GaMnAs berada 100 K di bawah suhu ruang (300 K) dan 158 K di bawah suhu kerja chip 85&deg;C (358 K). Karena itu fokus industri beralih ke MTJ logam CoFeB/MgO (T<sub>C</sub> &gt; 1.000 K). Latihan: hitung selisih suhu dalam derajat Celsius antara T<sub>C</sub> = 190 K dan 27&deg;C (hasil: &minus;110&deg;C).</p>
  <h4>Batas Cakupan</h4><p>Klaim feromagnetisme suhu ruang oksida encer (ZnO:Co) yang masih kontroversial tidak dijadikan acuan utama.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Solusi Penghalang Terowongan (Rashba, 2000)) dan menjadi landasan langsung bagi Subbab D (Konsep Spin-FET Datta-Das dan Modulasi Presesi Spin).</p>
  <h4>Kesalahan umum</h4><p>Menganggap GaMnAs telah siap dipakai sebagai elektroda memori MRAM suhu ruang.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Spin-FET Datta-Das dan Modulasi Presesi Spin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas konsep spin-fet datta-das dan modulasi presesi spin pada kajian spintronics semikonduktor dan masalah ketidaksesuaian konduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep klasik transistor efek medan spin Datta-Das (1990) yang memutar spin elektron di saluran semikonduktor melalui kopling Rashba.</p>
  <h4>Poin bahasan</h4><ul><li>Injektor FM1 memancarkan elektron terpolarisasi spin ke saluran 2DEG berkopling spin-orbit Rashba kuat.</li><li>Tegangan gerbang V<sub>g</sub> mengatur parameter Rashba &alpha;<sub>R</sub> sehingga memutar sudut presesi spin &Delta;&theta; selama elektron menempuh jarak L.</li><li>Detektor FM2 mengubah sudut spin akhir menjadi arus keluaran tinggi (ON) atau rendah (OFF).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;&theta; = (2 m* &alpha;<sub>R</sub> L) / &hbar;<sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut presesi spin &Delta;&theta; pada saluran InAs sepanjang L = 1,0 &mu;m untuk nilai parameter Rashba tipikal. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 8, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk InAs (m* = 0,023 m<sub>e</sub> = 2,095 &times; 10<sup>&minus;32</sup> kg) dan &alpha;<sub>R</sub> = 1,0 &times; 10<sup>&minus;11</sup> eV&middot;m (1,602 &times; 10<sup>&minus;30</sup> J&middot;m) sepanjang L = 1,0 &mu;m, diperoleh &Delta;&theta; = 2(2,095 &times; 10<sup>&minus;32</sup>)(1,602 &times; 10<sup>&minus;30</sup>)(10<sup>&minus;6</sup>) / (1,055 &times; 10<sup>&minus;34</sup>)<sup>2</sup> = 6,03 rad (1,92&pi; rad, cukup untuk membalik spin &gt;180&deg;). Latihan: hitung panjang L yang diperlukan untuk tepat &Delta;&theta; = &pi; rad (hasil: 0,52 &mu;m).</p>
  <h4>Batas Cakupan</h4><p>Rintangan praktis penghamburan acak di saluran dan efisiensi injeksi menahan komersialisasi Spin-FET.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Semikonduktor Magnetik Encer (GaMnAs) dan Batas Suhu Curie) dan menjadi landasan langsung bagi Subbab E (Spintronics 2D: Grafena dan Dikalkogenida Logam Transisi).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelebaran distribusi sudut presesi akibat hamburan difusif (menuntut transport kuasi-balistik).</p>
  </details>
  <details>
  <summary><h3>E. Spintronics 2D: Grafena dan Dikalkogenida Logam Transisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas spintronics 2d: grafena dan dikalkogenida logam transisi pada kajian spintronics semikonduktor dan masalah ketidaksesuaian konduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan grafena (l<sub>sf</sub> sangat panjang &gt;10 &mu;m) dan TMD (MoS<sub>2</sub>, WSe<sub>2</sub>, SOC kuat) sebagai kanal spintronics generasi mendatang.</p>
  <h4>Poin bahasan</h4><ul><li>Grafena memiliki atom karbon ringan (Z = 6) sehingga interaksi spin-orbitnya sangat lemah dan l<sub>sf</sub> dapat mencapai &gt;10 &mu;m pada suhu ruang.</li><li>Sebaliknya, TMD beratom berat (W, Mo) menyediakan kopling spin-orbit kuat yang mampu menyerap dan memodulasi spin via gerbang listrik.</li><li>Heterostruktur grafena/TMD menggabungkan transport jarak jauh dengan sakelar spin-orbit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Panjang difusi spin grafena suhu ruang: l<sub>sf</sub> &approx; 2&ndash;20 &mu;m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jarak maksimum sinyal spin meluruh ke 1/e antara saluran Cu (l<sub>sf</sub> = 350 nm) dan grafena (l<sub>sf</sub> = 10 &mu;m). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Grafena mempertahankan 36,8% (1/e) akumulasi spin hingga jarak 10 &mu;m, yaitu 10.000/350 = 28,6 kali lebih jauh dibanding kawat tembaga murni. Latihan: hitung sisa fraksi sinyal spin pada grafena (l<sub>sf</sub> = 10 &mu;m) di jarak L = 5 &mu;m (hasil: exp(&minus;0,5) = 60,7%).</p>
  <h4>Batas Cakupan</h4><p>Topik penguncian spin-valley pada TMD monoatomik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Konsep Spin-FET Datta-Das dan Modulasi Presesi Spin) dan menjadi landasan langsung bagi Bab 17 (Material Baru: Paduan Heusler Half-Metallic dan Antiferomagnetik Spintronics).</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang difusi spin grafena selalu sependek silikon terdoping berat (~200 nm).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Material Baru: Paduan Heusler Half-Metallic dan Antiferomagnetik Spintronics</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi elektroda berpolarisasi spin 100% (paduan Heusler) serta peluang spintronics berbasis antiferomagnetik yang kebal medan luar dan bekerja pada frekuensi THz.</p>
  <details>
  <summary><h3>A. Paduan Heusler Half-Metallic (Co2MnSi, Co2FeAl)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas paduan heusler half-metallic (co2mnsi, co2feal) pada kajian material baru: paduan heusler half-metallic dan antiferomagnetik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami struktur pita elektronik logam-setengah (half-metal) yang bersifat konduktor untuk satu spin dan isolator untuk spin lawannya.</p>
  <h4>Poin bahasan</h4><ul><li>Secara teoretis, half-metal memiliki polarisasi spin 100% di energi Fermi (P = 1), menjanjikan TMR sangat tinggi.</li><li>Paduan Heusler penuh seperti Co<sub>2</sub>MnSi (fasa L2<sub>1</sub>) memiliki T<sub>C</sub> sangat tinggi (~985 K) dan momen magnetik tepat 5 &mu;<sub>B</sub>/unit formula.</li><li>Namun pada suhu ruang, ketidakteraturan kisi (antisite) dan eksitasi magnon menurunkan TMR efektif ke kisaran 200%&ndash;350%.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan Slater-Pauling Heusler penuh: M<sub>t</sub> = Z<sub>t</sub> &minus; 24 (&mu;<sub>B</sub>/f.u.).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung momen magnetik teoritis per unit formula untuk Co<sub>2</sub>MnSi (Co: 9, Mn: 7, Si: 4 elektron valensi). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah elektron valensi total Z<sub>t</sub> = 2(9) + 7 + 4 = 29. Menurut aturan Slater-Pauling, M<sub>t</sub> = 29 &minus; 24 = 5,0 &mu;<sub>B</sub>/f.u. (sesuai pengamatan eksperimen ~5,0 &mu;<sub>B</sub>). Latihan: hitung M<sub>t</sub> untuk Co<sub>2</sub>FeSi (Fe = 8 elektron valensi) (hasil: 2(9)+8+4&minus;24 = 6,0 &mu;<sub>B</sub>/f.u.).</p>
  <h4>Batas Cakupan</h4><p>Sintesis fasa L2<sub>1</sub> murni tanpa cacat B2/A2 menuntut suhu anil &gt;500&deg;C.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 16 (Spintronics Semikonduktor dan Masalah Ketidaksesuaian Konduktivitas) dan menjadi landasan langsung bagi Subbab B (Spintronics Antiferomagnetik (AFM): Kecepatan THz dan Tanpa Medan Bocor).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan nilai TMR tak hingga pada suhu ruang dari paduan Heusler tanpa mengontrol derajat keteraturan atomik L2<sub>1</sub>.</p>
  </details>
  <details>
  <summary><h3>B. Spintronics Antiferomagnetik (AFM): Kecepatan THz dan Tanpa Medan Bocor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas spintronics antiferomagnetik (afm): kecepatan thz dan tanpa medan bocor pada kajian material baru: paduan heusler half-metallic dan antiferomagnetik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan fundamental mengganti feromagnet dengan antiferomagnet (CuMnAs, Mn<sub>3</sub>Sn) sebagai elemen aktif penyimpanan informasi.</p>
  <h4>Poin bahasan</h4><ul><li>Antiferomagnet tidak memiliki magnetisasi neto sehingga bebas medan bocor magnetostatik dan kebal terhadap medan magnet luar pengganggu.</li><li>Frekuensi dinamika spinnya dipacu oleh medan pertukaran H<sub>ex</sub> (ratusan tesla), menghasilkan operasi terahertz (THz), 1.000 kali lebih cepat daripada FM (GHz).</li><li>Pembacaan keadaan memori AFM memanfaatkan efek AMR atau Hall anomali (pada AFM non-kolinear Mn<sub>3</sub>Sn).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi AFM: f<sub>AFMR</sub> = (&gamma; / 2&pi;) &radic;(2 H<sub>ex</sub> H<sub>A</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi resonansi antiferomagnetik f<sub>AFMR</sub> dari medan pertukaran &mu;<sub>0</sub>H<sub>ex</sub> = 200 T dan medan anisotropi &mu;<sub>0</sub>H<sub>A</sub> = 0,50 T. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan &gamma;/(2&pi;) = 28 GHz/T, f<sub>AFMR</sub> = 28 &times; &radic;(2 &times; 200 &times; 0,50) = 28 &times; &radic;200 = 396 GHz (0,40 THz). Latihan: hitung f<sub>AFMR</sub> bila &mu;<sub>0</sub>H<sub>A</sub> = 2,0 T dengan H<sub>ex</sub> sama (hasil: 792 GHz).</p>
  <h4>Batas Cakupan</h4><p>Tantangan utama AFM kolinear adalah rendahnya amplitudo sinyal pembacaan AMR (~0,1%&ndash;1%).</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Paduan Heusler Half-Metallic (Co2MnSi, Co2FeAl)) dan menjadi landasan langsung bagi Subbab C (Antiferomagnetik Non-Kolinear (Mn3Sn, Mn3Ir) dan TMR Antiferomagnetik).</p>
  <h4>Kesalahan umum</h4><p>Mencoba membaca keadaan antiferomagnet kolinear dengan sensor medan magnet luar biasa (yang hanya peka terhadap magnetisasi neto).</p>
  </details>
  <details>
  <summary><h3>C. Antiferomagnetik Non-Kolinear (Mn3Sn, Mn3Ir) dan TMR Antiferomagnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas antiferomagnetik non-kolinear (mn3sn, mn3ir) dan tmr antiferomagnetik pada kajian material baru: paduan heusler half-metallic dan antiferomagnetik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas penemuan efek Hall anomali besar dan efek TMR pada kristal antiferomagnetik non-kolinear meski momen netonya mendekati nol.</p>
  <h4>Poin bahasan</h4><ul><li>Pada kristal heksagonal Mn<sub>3</sub>Sn dengan tatanan spin segitiga terfrustrasi 120&deg;, kelengkungan Berry dalam ruang momentum menimbulkan efek Hall anomali besar.</li><li>Sambungan terowongan antiferomagnetik (AFM-MTJ) berbasis Mn<sub>3</sub>Pt atau Mn<sub>3</sub>Sn mulai didemonstrasikan dengan sinyal TMR terdeteksi.</li><li>Hal ini memadukan ketahanan gangguan AFM dengan kemudahan baca elektrik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Momen neto Mn<sub>3</sub>Sn: ~0,002 &mu;<sub>B</sub>/Mn (hampir nol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan momen magnetik neto Mn<sub>3</sub>Sn dengan besi feromagnetik murni (2,2 &mu;<sub>B</sub>/Fe). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio momen neto Mn<sub>3</sub>Sn terhadap Fe adalah 0,002 / 2,2 = 9,1 &times; 10<sup>&minus;4</sup> (&lt;0,1%), artinya medan bocor antar-sel memori menyusut lebih dari 1.000 kali lipat. Latihan: hitung jarak pemisah minimum jika medan dipol (&prop; m/r<sup>3</sup>) dijaga sama (hasil: berkurang faktor 1000<sup>1/3</sup> = 10 kali lebih rapat).</p>
  <h4>Batas Cakupan</h4><p>Teknologi AFM-MTJ masih berada pada tahap riset laboratorium awal.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Spintronics Antiferomagnetik (AFM): Kecepatan THz dan Tanpa Medan Bocor) dan menjadi landasan langsung bagi Subbab D (Isolator Topologis sebagai Sumber Torsi Spin-Orbit Raksasa).</p>
  <h4>Kesalahan umum</h4><p>Menganggap efek Hall anomali hanya mungkin muncul pada bahan bermagnetisasi spontan besar.</p>
  </details>
  <details>
  <summary><h3>D. Isolator Topologis sebagai Sumber Torsi Spin-Orbit Raksasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas isolator topologis sebagai sumber torsi spin-orbit raksasa pada kajian material baru: paduan heusler half-metallic dan antiferomagnetik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemanfaatan keadaan permukaan Dirac ter-kunci spin-momentum pada isolator topologis (Bi<sub>2</sub>Se<sub>3</sub>, Bi<sub>2</sub>Te<sub>3</sub>) untuk pembalikan magnetisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Pada permukaan isolator topologis (TI), spin elektron terkunci tegak lurus terhadap arah momentumnya.</li><li>Arus listrik permukaan menghasilkan efisiensi konversi muatan-ke-spin jauh melampaui logam berat (sudut Hall spin efektif &gt; 1).</li><li>Tantangan utama TI adalah resistivitas tinggi yang membuat sebagian arus merembes ke lapisan logam FM di atasnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi SOT TI dilaporkan mencapai &theta;<sub>SH,eff</sub> &approx; 1&ndash;3 (jauh di atas Pt ~0,1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penurunan arus kritis J<sub>c</sub> secara teoritis jika &theta;<sub>SH,eff</sub> naik dari 0,15 (&beta;-Ta) menjadi 1,5 (Bi<sub>2</sub>Se<sub>3</sub>) pada ketebalan konstan. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena J<sub>c</sub> &prop; 1/&theta;<sub>SH,eff</sub>, kenaikan 10 kali lipat pada sudut Hall spin efektif menurunkan rapat arus kritis sebesar 10 kali lipat (dari misalnya 5 MA/cm<sup>2</sup> menjadi 0,5 MA/cm<sup>2</sup>). Latihan: hitung penurunan daya Joule (I<sup>2</sup>R) jika arus turun 10 kali dengan resistansi saluran tetap (hasil: 100 kali lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Kompatibilitas suhu anil CMOS (400&deg;C) pada Bi<sub>2</sub>Se<sub>3</sub> masih menjadi kendala pabrikasi.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Antiferomagnetik Non-Kolinear (Mn3Sn, Mn3Ir) dan TMR Antiferomagnetik) dan menjadi landasan langsung bagi Subbab E (Magnetisme 2D van der Waals (CrI3, Fe3GeTe2)).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi tinggi &theta;<sub>SH,eff</sub> = 2 otomatis berarti daya tulis sistem lebih rendah tanpa memperhitungkan resistivitas tinggi TI.</p>
  </details>
  <details>
  <summary><h3>E. Magnetisme 2D van der Waals (CrI3, Fe3GeTe2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas magnetisme 2d van der waals (cri3, fe3gete2) pada kajian material baru: paduan heusler half-metallic dan antiferomagnetik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan keluarga MTJ ultra-tipis berbasis kristal magnetik dua dimensi yang menghasilkan TMR ekstrem pada suhu kriogenik.</p>
  <h4>Poin bahasan</h4><ul><li>Pada bilayer CrI<sub>3</sub> (lapisan isolator antiferomagnetik 2D), medan magnet kecil membalik tatanan antarlapis dari AP ke P.</li><li>Struktur grafena/CrI<sub>3</sub>/grafena sebagai filter spin MTJ melaporkan TMR &gt; 10.000% pada suhu 2 K.</li><li>Fe<sub>3</sub>GeTe<sub>2</sub> (FGT) menunjukkan feromagnetisme 2D metalik yang T<sub>C</sub>-nya dapat disetel hingga mendekati suhu ruang melalui gerbang ionik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Efek filter spin ganda: TMR &approx; exp(2&kappa;<sub>&darr;</sub>t) &minus; exp(2&kappa;<sub>&uarr;</sub>t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perbandingan konduktansi G<sub>P</sub>/G<sub>AP</sub> jika TMR pada MTJ CrI<sub>3</sub> mencapai 10.000%. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari TMR = (G<sub>P</sub> &minus; G<sub>AP</sub>)/G<sub>AP</sub> = 100, diperoleh G<sub>P</sub> / G<sub>AP</sub> = 101 kali lipat. Latihan: hitung rasio G<sub>P</sub>/G<sub>AP</sub> jika TMR = 1.900% (hasil: 20 kali).</p>
  <h4>Batas Cakupan</h4><p>Ketidakstabilan kimia CrI<sub>3</sub> di udara terbuka menuntut enkapsulasi h-BN.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Isolator Topologis sebagai Sumber Torsi Spin-Orbit Raksasa) dan menjadi landasan langsung bagi Bab 18 (Kontrol Magnetisme dengan Medan Listrik (VCMA)).</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai TMR 10.000% pada CrI<sub>3</sub> sudah dicapai pada suhu ruang (faktanya terbatas pada suhu kriogenik rendah).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kontrol Magnetisme dengan Medan Listrik (VCMA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode penulisan memori ultra-hemat energi (orde femtojoule) menggunakan tegangan listrik tanpa arus tunel melalui efek anisotropi magnetik terkendali tegangan (VCMA).</p>
  <details>
  <summary><h3>A. Mekanisme Fisika VCMA pada Antarmuka Fe/MgO</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mekanisme fisika vcma pada antarmuka fe/mgo pada kajian kontrol magnetisme dengan medan listrik (vcma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana medan listrik E melintasi penghalang MgO mengubah pengisian orbital 3d Fe di antarmuka sehingga memodulasi K<sub>i</sub>.</p>
  <h4>Poin bahasan</h4><ul><li>Akumulasi atau deplesi elektron pada orbital 3d<sub>z<sup>2</sup></sub> dan 3d<sub>xz/yz</sub> akibat medan listrik menggeser energi anisotropi antarmuka K<sub>i</sub>.</li><li>Perubahan energi ini bersifat linear terhadap medan listrik: &Delta;K<sub>i</sub> = &xi; E = &xi; (V / t<sub>MgO</sub>).</li><li>Koefisien VCMA tipikal &xi; pada Fe/MgO berkisar 30&ndash;100 fJ/(V&middot;m).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;K<sub>eff</sub> = (&xi; / t<sub>F</sub>) (V / t<sub>MgO</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penurunan energi anisotropi antarmuka &Delta;K<sub>i</sub> saat tegangan V = 1,0 V diberikan pada penghalang MgO setebal 1,5 nm dengan &xi; = 60 fJ/(V&middot;m). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Medan listrik E = 1,0 / (1,5 &times; 10<sup>&minus;9</sup>) = 6,67 &times; 10<sup>8</sup> V/m. Maka &Delta;K<sub>i</sub> = (60 &times; 10<sup>&minus;15</sup>) &times; (6,67 &times; 10<sup>8</sup>) = 4,0 &times; 10<sup>&minus;5</sup> J/m<sup>2</sup> (0,040 mJ/m<sup>2</sup>). Latihan: hitung &Delta;K<sub>i</sub> jika &xi; dinaikkan ke 150 fJ/(V&middot;m) dengan medan listrik sama (hasil: 0,10 mJ/m<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Efek magnetoelektrik ionik (migrasi oksigen) jauh lebih lambat daripada VCMA elektronik murni.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 17 (Material Baru: Paduan Heusler Half-Metallic dan Antiferomagnetik Spintronics) dan menjadi landasan langsung bagi Subbab B (Pembalikan Presesi (Precessional Switching) VCMA).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan VCMA bekerja dengan memanaskan antarmuka (VCMA elektronik bekerja pada skala sub-nanodetik dengan disipasi sangat kecil).</p>
  </details>
  <details>
  <summary><h3>B. Pembalikan Presesi (Precessional Switching) VCMA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pembalikan presesi (precessional switching) vcma pada kajian kontrol magnetisme dengan medan listrik (vcma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja pulsa tegangan pendek tepat setengah periode presesi untuk membalik lapisan bebas dari 0&deg; ke 180&deg;.</p>
  <h4>Poin bahasan</h4><ul><li>Saat tegangan VCMA diterapkan, K<sub>eff</sub> sementara ditekan ke nol sehingga magnetisasi berpresesi mengelilingi medan dalam-bidang bias H<sub>bias</sub>.</li><li>Jika pulsa dimatikan tepat setelah setengah putaran presesi (t<sub>p</sub> = &pi;/&omega;), magnetisasi jatuh ke keadaan berlawanan.</li><li>Energi tulisnya hanya berupa pengisian kapasitor E = &frac12;CV<sup>2</sup> (orde beberapa femtojoule per bit).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Durasi pulsa tepat: t<sub>p</sub> = &pi; / (&gamma; &mu;<sub>0</sub> H<sub>bias</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung durasi pulsa VCMA ideal pada medan bias &mu;<sub>0</sub>H<sub>bias</sub> = 50 mT dan energi kapasitor sel berkapasitansi C = 1 fF pada V = 1,0 V. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan &gamma; = 1,76 &times; 10<sup>11</sup> rad/(s&middot;T), diperoleh t<sub>p</sub> = &pi; / (1,76 &times; 10<sup>11</sup> &times; 0,050) = 0,357 ns (357 ps). Energi pengisian kapasitor adalah E = 0,5 &times; 10<sup>&minus;15</sup> &times; 1<sup>2</sup> = 0,5 fJ (hampir 1.000 kali lebih rendah daripada STT-MRAM). Latihan: hitung t<sub>p</sub> jika &mu;<sub>0</sub>H<sub>bias</sub> = 100 mT (hasil: 0,178 ns).</p>
  <h4>Batas Cakupan</h4><p>Ketidakpastian jendela waktu pulsa sub-nanodetik meningkatkan sensitivitas tingkat kesalahan tulis (WER).</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Mekanisme Fisika VCMA pada Antarmuka Fe/MgO) dan menjadi landasan langsung bagi Subbab C (Desain Penghalang MgO Lebih Tebal untuk VCMA-MRAM).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pulsa VCMA terlalu panjang (beberapa ns) sehingga magnetisasi berpresesi melewati 180&deg; dan kembali ke keadaan semula.</p>
  </details>
  <details>
  <summary><h3>C. Desain Penghalang MgO Lebih Tebal untuk VCMA-MRAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas desain penghalang mgo lebih tebal untuk vcma-mram pada kajian kontrol magnetisme dengan medan listrik (vcma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan target RA antara STT-MRAM (5&ndash;15 &Omega;&middot;&mu;m<sup>2</sup>) dan VCMA-MRAM (&gt;100&ndash;1.000 &Omega;&middot;&mu;m<sup>2</sup>).</p>
  <h4>Poin bahasan</h4><ul><li>Pada STT-MRAM, penghalang harus tipis agar arus besar dapat menembus untuk menciptakan torsi.</li><li>Pada VCMA-MRAM, arus terowongan justru menjadi rugi kebocoran parasitik; penghalang dibuat lebih tebal (1,5&ndash;2,0 nm) guna memblokir arus.</li><li>Hal ini membuat konsumsi daya tulis turun drastis meski pembacaan menjadi lebih lambat karena RC besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rugi kebocoran: P<sub>bocor</sub> = V<sup>2</sup> / R<sub>MTJ</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan daya disipasi kebocoran pada V = 1,0 V antara sel STT (R = 5 k&Omega;) dan sel VCMA (R = 500 k&Omega;). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel STT: P = 1/5.000 = 200 &mu;W. Pada sel VCMA: P = 1/500.000 = 2,0 &mu;W (100 kali lebih hemat daya). Latihan: hitung energi kebocoran selama pulsa 0,5 ns pada sel VCMA 500 k&Omega; (hasil: 1,0 fJ).</p>
  <h4>Batas Cakupan</h4><p>Trade-off antara kecepatan baca (RA rendah) dan hemat daya tulis (RA tinggi) diatasi melalui skema hybrid SOT+VCMA.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Pembalikan Presesi (Precessional Switching) VCMA) dan menjadi landasan langsung bagi Subbab D (Sinergi VCMA dengan STT dan SOT (Voltage-Assisted Switching)).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tumpukan MgO ultra-tipis 0,8 nm untuk VCMA sehingga arus bocor memanaskan sel sebelum tegangan cukup tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Sinergi VCMA dengan STT dan SOT (Voltage-Assisted Switching)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sinergi vcma dengan stt dan sot (voltage-assisted switching) pada kajian kontrol magnetisme dengan medan listrik (vcma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana tegangan VCMA yang menurunkan penghalang energi E<sub>b</sub> sementara saat tulis dapat menekan arus kritis SOT/STT secara tajam.</p>
  <h4>Poin bahasan</h4><ul><li>Dengan menerapkan pulsa VCMA kecil bersamaan pulsa tulis SOT, K<sub>eff</sub> turun sehingga J<sub>c,SOT</sub> jauh lebih kecil.</li><li>Setelah pulsa dimatikan, kestabilan termal penuh &Delta; &gt; 80 langsung pulih.</li><li>Pendekatan hibrida ini memecahkan dilema retensi data tinggi vs arus tulis rendah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>K<sub>eff</sub>(V) = K<sub>eff</sub>(0) &minus; (&xi; / (t<sub>F</sub> t<sub>MgO</sub>)) V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persen pengurangan arus kritis SOT jika pulsa VCMA menurunkan &mu;<sub>0</sub>H<sub>k,eff</sub> dari 0,40 T menjadi 0,15 T. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan J<sub>c</sub> sebanding dengan H<sub>k,eff</sub>, penurunan dari 0,40 T ke 0,15 T memangkas arus tulis sebesar (0,40&minus;0,15)/0,40 = 62,5%. Latihan: hitung sisa fraksi arus jika H<sub>k,eff</sub> ditekan menjadi 0,10 T (hasil: 25%).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain rangkaian driver tegangan pulsa ganda CMOS berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Desain Penghalang MgO Lebih Tebal untuk VCMA-MRAM) dan menjadi landasan langsung bagi Subbab E (Target Riset Koefisien VCMA Tinggi (&gt;300 fJ/V&middot;m)).</p>
  <h4>Kesalahan umum</h4><p>Menganggap efek VCMA hanya dapat dipakai sebagai mekanisme pembalikan tunggal tanpa bisa dipadukan dengan SOT.</p>
  </details>
  <details>
  <summary><h3>E. Target Riset Koefisien VCMA Tinggi (&gt;300 fJ/V&middot;m)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas target riset koefisien vcma tinggi (&gt;300 fj/v&middot;m) pada kajian kontrol magnetisme dengan medan listrik (vcma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kebutuhan rekayasa antarmuka (penyisipan logam berat Ir, Ru, Pt atau oksida MgO/VO<sub>x</sub>) untuk mendorong &xi; melampaui 300 fJ/(V&middot;m).</p>
  <h4>Poin bahasan</h4><ul><li>Nilai &xi; standar Fe/MgO (~30&ndash;60 fJ/(V&middot;m)) belum cukup tinggi untuk menekan penghalang &Delta; = 80 ke nol pada tegangan &lt;1 V di sel sub-20 nm.</li><li>Menambah lapisan penyisip ultra-tipis ber-SOC kuat seperti Ir di antarmuka terbukti meningkatkan &xi; di atas 100&ndash;300 fJ/(V&middot;m).</li><li>Syarat wajib lainnya adalah menjaga TMR tetap tinggi dan tegangan tembus V<sub>BD</sub> tidak turun.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Target praktis komersial: &xi; &gt; 300 fJ/(V&middot;m) pada sel sub-20 nm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perubahan energi total &Delta;E<sub>b</sub> = &xi; E A pada sel diameter 20 nm (A = 314 nm<sup>2</sup>) saat E = 0,8 GV/m dan &xi; = 300 fJ/(V&middot;m). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>&Delta;E<sub>b</sub> = (300 &times; 10<sup>&minus;15</sup>)(0,8 &times; 10<sup>9</sup>)(3,14 &times; 10<sup>&minus;16</sup>) = 7,54 &times; 10<sup>&minus;20</sup> J. Dibanding k<sub>B</sub>T (300 K) = 4,14 &times; 10<sup>&minus;21</sup> J, penurunan kestabilan termal adalah &Delta;(&Delta;) = 18,2 (diperlukan peningkatan lebih lanjut atau bantuan SOT untuk &Delta; = 60). Latihan: hitung &Delta;(&Delta;) bila diameter sel adalah 40 nm (hasil: 72,8).</p>
  <h4>Batas Cakupan</h4><p>Rekayasa oksida feroelektrik (BFO/PZT) disinggung sebagai alternatif non-volatil terpisah.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Sinergi VCMA dengan STT dan SOT (Voltage-Assisted Switching)) dan menjadi landasan langsung bagi Bab 19 (Komputasi Neuromorfik dan Aplikasi Probabilistik Spintronics).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim penyisipan lapisan logam berat tebal (&gt;1 nm) di antara Fe dan MgO untuk menaikkan &xi; tanpa menyadari hal tersebut menghancurkan TMR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Komputasi Neuromorfik dan Aplikasi Probabilistik Spintronics</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan paradigma baru pemanfaatan sifat non-linier dan stokastik sambungan terowongan magnetik (MTJ) untuk kecerdasan buatan hemat energi.</p>
  <details>
  <summary><h3>A. Superparamagnetic MTJ dan p-Bits (Probabilistic Bits)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas superparamagnetic mtj dan p-bits (probabilistic bits) pada kajian komputasi neuromorfik dan aplikasi probabilistik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep menurunkan kestabilan termal &Delta; sengaja menjadi ~1&ndash;3 agar sel MTJ berfluktuasi acak secara termal sebagai p-bit.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk memori tradisional, &Delta; &ge; 60 wajib guna mencegah pembalikan acak.</li><li>Sebaliknya, untuk p-bit (komputasi probabilistik), lapisan bebas dibuat ultra-tipis/kecil sehingga fluktuasi termal membolak-balik keadaan P dan AP.</li><li>Arus bias kecil menggeser rasio probabilitas antara 0 dan 1 mengikuti fungsi sigmoid.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Laju transisi Néel-Arrhenius: f = f<sub>0</sub> exp(&minus;&Delta;); P(1) = &sigma;(I<sub>bias</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi fluktuasi acak rata-rata f pada p-bit MTJ dengan f<sub>0</sub> = 1 GHz dan &Delta; = 2,0 vs sel memori dengan &Delta; = 60. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada &Delta; = 2,0: f = 10<sup>9</sup> &times; exp(&minus;2) = 135 MHz (berfluktuasi jutaan kali per detik). Pada &Delta; = 60: f = 10<sup>9</sup> &times; exp(&minus;60) = 8,8 &times; 10<sup>&minus;18</sup> Hz (stabil miliaran tahun). Latihan: hitung f jika &Delta; = 4,0 dengan f<sub>0</sub> = 1 GHz (hasil: 18,3 MHz).</p>
  <h4>Batas Cakupan</h4><p>Arsitektur perangkat keras mesin Ising berskala besar dibahas pada ranah teknik komputer (Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 18 (Kontrol Magnetisme dengan Medan Listrik (VCMA)) dan menjadi landasan langsung bagi Subbab B (Jaringan Osilator Torsi Spin (STNO) untuk Pengenalan Pola).</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai p-bit superparamagnetik untuk penyimpanan data permanen (data hilang seketika akibat fluktuasi termal).</p>
  </details>
  <details>
  <summary><h3>B. Jaringan Osilator Torsi Spin (STNO) untuk Pengenalan Pola</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas jaringan osilator torsi spin (stno) untuk pengenalan pola pada kajian komputasi neuromorfik dan aplikasi probabilistik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana resonansi non-linier dan sinkronisasi fasa antar-STNO digunakan untuk melakukan komputasi reservoir (reservoir computing).</p>
  <h4>Poin bahasan</h4><ul><li>Satu STNO tunggal yang diberi arus modulasi waktu mampu bertindak sebagai jaringan saraf rekuren melalui teknik multiplexing waktu.</li><li>Penelitian menunjukkan akurasi tinggi (&gt;99%) pada pengenalan suara digit lisan menggunakan satu elemen MTJ nano.</li><li>Sinkronisasi timbal-balik beberapa STNO memperluas kapasitas komputasi paralel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skala waktu relaksasi amplitudo STNO: &tau;<sub>rel</sub> &approx; 1 / (&alpha; &omega;<sub>FMR</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu relaksasi amplitudo &tau;<sub>rel</sub> pada STNO berfrekuensi f = 5 GHz dengan redaman &alpha; = 0,01. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan &omega; = 2&pi; &times; 5 &times; 10<sup>9</sup> = 3,14 &times; 10<sup>10</sup> rad/s, diperoleh &tau;<sub>rel</sub> = 1 / (0,01 &times; 3,14 &times; 10<sup>10</sup>) = 3,18 ns. Latihan: hitung &tau;<sub>rel</sub> jika frekuensi naik ke 10 GHz (hasil: 1,59 ns).</p>
  <h4>Batas Cakupan</h4><p>Algoritma pelatihan bobot regresi linear di luar lingkup fisika zat padat.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Superparamagnetic MTJ dan p-Bits (Probabilistic Bits)) dan menjadi landasan langsung bagi Subbab C (MTJ sebagai Sinaps Buatan (Multi-Level Memristor)).</p>
  <h4>Kesalahan umum</h4><p>Menganggap STNO hanya mampu berperan sebagai sumber frekuensi RF murni tanpa potensi komputasi non-linier.</p>
  </details>
  <details>
  <summary><h3>C. MTJ sebagai Sinaps Buatan (Multi-Level Memristor)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mtj sebagai sinaps buatan (multi-level memristor) pada kajian komputasi neuromorfik dan aplikasi probabilistik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas cara memanfaatkan keadaan magnetik antara (intermediate resistance states) pada MTJ atau sel SOT sebagai bobot sinaps analog.</p>
  <h4>Poin bahasan</h4><ul><li>Dengan mengatur sudut relatif atau fraksi domain di dalam sel MTJ berdiameter &gt;50 nm, resistansi dapat diatur secara bertahap di antara R<sub>P</sub> dan R<sub>AP</sub>.</li><li>Keunggulan utamanya adalah daya tahan siklus sangat tinggi (&gt;10<sup>12</sup>) dibanding memristor oksida filamen (~10<sup>6</sup>).</li><li>Ketepatan bobot analog dibatasi oleh rentang dinamis R<sub>AP</sub>/R<sub>P</sub> (perlu TMR tinggi).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio dinamis jendela resistansi: R<sub>AP</sub> / R<sub>P</sub> = 1 + TMR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung langkah resolusi resistansi rata-rata jika sel MTJ (R<sub>P</sub> = 1 k&Omega;, TMR = 200%) dibagi ke dalam 8 tingkat bobot sinaps merata. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>R<sub>AP</sub> = 3,0 k&Omega;, sehingga rentang total R<sub>AP</sub> &minus; R<sub>P</sub> = 2,0 k&Omega;. Untuk 8 tingkat (7 interval), langkah rata-ratanya adalah 2.000 / 7 = 285,7 &Omega; per tingkat. Latihan: hitung langkah rata-rata jika TMR = 350% pada R<sub>P</sub> = 1 k&Omega; untuk 8 tingkat (hasil: 500 &Omega;).</p>
  <h4>Batas Cakupan</h4><p>Model sinaps berbasis gerak dinding domain secara spesifik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Jaringan Osilator Torsi Spin (STNO) untuk Pengenalan Pola) dan menjadi landasan langsung bagi Subbab D (Pembangkit Bilangan Acak Murni (TRNG) Berbasis MTJ).</p>
  <h4>Kesalahan umum</h4><p>Memilih MTJ TMR rendah (20%) untuk sinaps multi-level sehingga batas antar-tingkat tertutup derau termal.</p>
  </details>
  <details>
  <summary><h3>D. Pembangkit Bilangan Acak Murni (TRNG) Berbasis MTJ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pembangkit bilangan acak murni (trng) berbasis mtj pada kajian komputasi neuromorfik dan aplikasi probabilistik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemanfaatan sifat stokastik intrinsik pembalikan STT atau p-bit untuk menghasilkan deret bit acak kriptografi berdaya ultra-rendah.</p>
  <h4>Poin bahasan</h4><ul><li>Ketika pulsa arus STT tepat di sekitar I<sub>c</sub> diberikan, peluang pembalikan menjadi tepat 50% (ditentukan derau termal kuantum-klasik).</li><li>Tidak seperti pembangkit acak semu (PRNG) perangkat lunak, TRNG MTJ tidak dapat diprediksi secara deterministik.</li><li>Konsumsi energi per bit acak dapat mencapai beberapa femtojoule dengan ukuran fisik &lt;0,01 &mu;m<sup>2</sup>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P(switch) = 1 &minus; exp(&minus;(&tau;<sub>p</sub> / &tau;<sub>0</sub>) exp[&minus;&Delta;(1 &minus; I / I<sub>c0</sub>)]).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus bias I/I<sub>c0</sub> agar peluang switch mendekati 50% pada pulsa &tau;<sub>p</sub> = 10 ns, &tau;<sub>0</sub> = 1 ns, dan &Delta; = 60. Sumber: Bandyopadhyay &amp; Cahay (2015, Bab 10, ISBN 978-1-482-25556-0).</p>
  <h4>Contoh &amp; latihan</h4><p>Agar P = 0,5, maka exp(&minus;10 &times; exp(&minus;&Delta;(1&minus;x))) = 0,5, sehingga 10 exp(&minus;60(1&minus;x)) = ln 2 = 0,693, memberi exp(&minus;60(1&minus;x)) = 0,0693 dan 60(1&minus;x) = 2,67. Jadi 1&minus;x = 0,0445 atau I/I<sub>c0</sub> = 0,956. Latihan: hitung rasio I/I<sub>c0</sub> bila &Delta; = 40 dengan &tau;<sub>p</sub>/&tau;<sub>0</sub> sama (hasil: 0,933).</p>
  <h4>Batas Cakupan</h4><p>Uji statistik kriptografi NIST SP 800-22 berada pada ranah keamanan siber (Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (MTJ sebagai Sinaps Buatan (Multi-Level Memristor)) dan menjadi landasan langsung bagi Subbab E (Efisiensi Energi Komputasi In-Memory (CIM) Spintronics).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi bias umpan balik untuk menjaga distribusi bit acak tetap tepat 50:50 terhadap pergeseran suhu.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Energi Komputasi In-Memory (CIM) Spintronics</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efisiensi energi komputasi in-memory (cim) spintronics pada kajian komputasi neuromorfik dan aplikasi probabilistik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan energi arsitektur pemrosesan di dalam memori (MRAM crossbar) dibanding arsitektur von Neumann konvensional.</p>
  <h4>Poin bahasan</h4><ul><li>Pada arsitektur von Neumann, pemindahan data antara memori DRAM/Flash dan prosesor mengonsumsi &gt;90% energi total AI.</li><li>Arsitektur Compute-in-Memory mengeksekusi perkalian matriks-vektor langsung di tempat data tersimpan lewat hukum Ohm dan Kirchhoff.</li><li>Sifat non-volatil MTJ memungkinkan daya siaga dinolkan secara instan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hukum Ohm/Kirchhoff larik: I<sub>kolom,j</sub> = &Sigma;<sub>i</sub> G<sub>ij</sub> V<sub>baris,i</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus keluaran kolom untuk sel 3-baris pada V = [0,1; 0,2; 0,1] V dengan konduktansi G = [0,2; 0,1; 0,2] mS. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>I<sub>kolom</sub> = (0,1)(0,2) + (0,2)(0,1) + (0,1)(0,2) = 0,02 + 0,02 + 0,02 = 0,06 mA (60 &mu;A). Operasi perkalian-akumulasi (MAC) selesai dalam satu siklus waktu tunda RC. Latihan: hitung I<sub>kolom</sub> jika V<sub>2</sub> diubah menjadi 0,3 V (hasil: 80 &mu;A).</p>
  <h4>Batas Cakupan</h4><p>Konversi analog-ke-digital (ADC) di tepi larik memakan bagian besar anggaran daya chip.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Pembangkit Bilangan Acak Murni (TRNG) Berbasis MTJ) dan menjadi landasan langsung bagi Subbab F (Perbandingan Arsitektur Neuromorfik: MTJ vs Memristor Oksida vs PCM).</p>
  <h4>Kesalahan umum</h4><p>Menghitung keuntungan energi CIM hanya dari energi switching MTJ tanpa memasukkan daya sirkuit baca ADC.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Arsitektur Neuromorfik: MTJ vs Memristor Oksida vs PCM</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan arsitektur neuromorfik: mtj vs memristor oksida vs pcm pada kajian komputasi neuromorfik dan aplikasi probabilistik spintronics.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perbandingan kualitatif-kuantitatif antara sel spintronics MTJ, RRAM oksida, dan memori perubahan fasa (PCM) untuk aplikasi AI tepi.</p>
  <h4>Poin bahasan</h4><ul><li>MTJ unggul mutlak pada daya tahan siklus (&gt;10<sup>12</sup>) dan kecepatan tulis (sub-10 ns).</li><li>PCM dan RRAM menawarkan rasio resistansi OFF/ON lebih tinggi (&gt;100&times;) untuk pemrosesan analog.</li><li>Pemilihan teknologi ditentukan oleh beban kerja: pelatihan sering (MTJ) vs inferensi jarang ubah (PCM/RRAM).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga metrik komparasi: Endurance, Rasio R<sub>OFF</sub>/R<sub>ON</sub>, dan Energi Tulis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi total siklus maksimum dalam 5 tahun kerja bagi chip pelatihan AI tepi yang menulis bobot 10.000 kali per detik. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Total detik dalam 5 tahun &approx; 1,577 &times; 10<sup>8</sup> s. Pada laju 10<sup>4</sup> tulis/s, dibutuhkan 1,58 &times; 10<sup>12</sup> siklus tulis. Angka ini menghancurkan batas PCM (~10<sup>8</sup>) dan RRAM (~10<sup>6</sup>&ndash;10<sup>9</sup>), tetapi masih dapat dilayani oleh STT/SOT-MRAM (&gt;10<sup>12</sup>&ndash;10<sup>15</sup>). Latihan: hitung total siklus dalam 1 tahun pada laju 10<sup>3</sup> tulis/s (hasil: 3,15 &times; 10<sup>10</sup> siklus).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi biaya wafer komersial bukan fokus utama buku fisika ini.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab E (Efisiensi Energi Komputasi In-Memory (CIM) Spintronics) dan menjadi landasan langsung bagi Bab 20 (Sintesis Perbandingan GMR vs TMR dan Peta Lanjut Studi).</p>
  <h4>Kesalahan umum</h4><p>Memilih memristor RRAM atau PCM untuk buffer pembaruan bobot frekuensi tinggi tanpa memeriksa batas ketahanan siklusnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis Perbandingan GMR vs TMR dan Peta Lanjut Studi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh kerangka konseptual magnetoresistensi spintronics dari model dua-arus Mott hingga perangkat memori, sensor, dan komputasi modern.</p>
  <details>
  <summary><h3>A. Matriks Perbandingan Lengkap AMR, CIP-GMR, CPP-GMR, dan TMR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas matriks perbandingan lengkap amr, cip-gmr, cpp-gmr, dan tmr pada kajian sintesis perbandingan gmr vs tmr dan peta lanjut studi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sembilan parameter fisik: mekanisme, material spacer, rasio MR 300 K, produk RA, sensitivitas medan, skala panjang pembatas, tegangan bias, kepekaan suhu, dan aplikasi utama.</p>
  <h4>Poin bahasan</h4><ul><li>AMR (1&ndash;3%) bergantung sudut arus-magnetisasi; CIP-GMR (5&ndash;20%) bergantung hamburan difusif spin pada &lambda;<sub>mfp</sub>.</li><li>CPP-GMR (20&ndash;50% Heusler) dibatasi l<sub>sf</sub> dengan RA sangat kecil; TMR MgO (200&ndash;600%) memanfaatkan terowongan kuantum koheren &Delta;<sub>1</sub>.</li><li>Setiap teknologi tetap memiliki ceruk aplikasi optimal berdasarkan impedansi dan rasio sinyal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang RA khas: CPP-GMR (~0,05&ndash;0,1 &Omega;&middot;&mu;m<sup>2</sup>) &lt;&lt; TMR read head (~1 &Omega;&middot;&mu;m<sup>2</sup>) &lt; STT-MRAM (~10 &Omega;&middot;&mu;m<sup>2</sup>) &lt;&lt; VCMA (&gt;500 &Omega;&middot;&mu;m<sup>2</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih teknologi magnetoresistensi terbaik untuk tiga skenario berbeda: sensor sudut otomotif, kepala baca 1 Tbit/in<sup>2</sup>, dan sel memori eMRAM. Sumber: Chappert, Fert &amp; Van Dau (2007) &amp; Fert &amp; Van Dau (2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk eMRAM sub-30 nm, syarat R ~ 5&ndash;10 k&Omega; cocok dengan CMOS, sehingga dipilih TMR MgO ber-RA ~10 &Omega;&middot;&mu;m<sup>2</sup> (CPP-GMR terlalu rendah impedansinya). Untuk sensor sudut tanpa syarat sub-50 nm, GMR atau TMR RA menengah cocok. Latihan: tentukan RA ideal untuk sel MTJ luas 0,001 &mu;m<sup>2</sup> agar resistansi R = 5 k&Omega; (hasil: 5,0 &Omega;&middot;&mu;m<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan skyrmion magnetik dan domain wall racetrack memory berada di luar cakupan utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Bab 19 (Komputasi Neuromorfik dan Aplikasi Probabilistik Spintronics) dan menjadi landasan langsung bagi Subbab B (Sintesis Mekanisme Pembalikan Magnetisasi: Oersted vs STT vs SOT vs VCMA).</p>
  <h4>Kesalahan umum</h4><p>Memaksa satu jenis tumpukan (misal TMR RA 100 &Omega;&middot;&mu;m<sup>2</sup>) untuk semua aplikasi mulai dari kepala baca hingga STT-MRAM.</p>
  </details>
  <details>
  <summary><h3>B. Sintesis Mekanisme Pembalikan Magnetisasi: Oersted vs STT vs SOT vs VCMA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sintesis mekanisme pembalikan magnetisasi: oersted vs stt vs sot vs vcma pada kajian sintesis perbandingan gmr vs tmr dan peta lanjut studi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan empat generasi metode penulisan bit magnetik berdasarkan energi per bit, kecepatan pulsa, jumlah terminal, dan batas skala.</p>
  <h4>Poin bahasan</h4><ul><li>Oersted: 3 terminal/kawat silang, &gt;10 pJ/bit, tidak skalabel di bawah 65 nm.</li><li>STT: 2 terminal, 0,1&ndash;1 pJ/bit, 5&ndash;20 ns, skalabel namun arus melewati penghalang MgO.</li><li>SOT: 3 terminal, ~0,1 pJ/bit, &lt;1 ns, bebas keausan oksida. VCMA: ~1&ndash;10 fJ/bit, sub-ns, perlu presisi durasi pulsa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan energi tulis antar-generasi: ~10<sup>4</sup> fJ (Oersted) &rarr; ~300 fJ (STT) &rarr; ~100 fJ (SOT) &rarr; ~1 fJ (VCMA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio penghematan energi saat beralih dari Toggle-MRAM (10 pJ) ke STT-MRAM (0,3 pJ) lalu ke VCMA-MRAM (1 fJ). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Toggle ke STT hemat 10 / 0,3 = 33,3 kali lipat. STT ke VCMA hemat 300 / 1 = 300 kali lipat (total 10.000 kali lebih hemat dari Toggle ke VCMA). Latihan: hitung penghematan total daya chip bila 10<sup>9</sup> operasi tulis dilakukan per detik menggunakan VCMA 2 fJ dibanding STT 0,4 pJ (hasil: turun dari 400 &mu;W menjadi 2 &mu;W).</p>
  <h4>Batas Cakupan</h4><p>Analisis kelayakan produksi massal VCMA dan SOT masih berkembang.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab A (Matriks Perbandingan Lengkap AMR, CIP-GMR, CPP-GMR, dan TMR) dan menjadi landasan langsung bagi Subbab C (Tiga Hukum Penskalaan Penting pada Perangkat Spintronics Nano).</p>
  <h4>Kesalahan umum</h4><p>Memilih generasi teknologi hanya dari energi per bit tanpa mengevaluasi luas transistor sel dan margin kesalahan tulis.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Hukum Penskalaan Penting pada Perangkat Spintronics Nano</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas tiga hukum penskalaan penting pada perangkat spintronics nano pada kajian sintesis perbandingan gmr vs tmr dan peta lanjut studi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum hukum penskalaan kritis saat ukuran sel MTJ diperkecil dari 100 nm menuju 10 nm.</p>
  <h4>Poin bahasan</h4><ul><li>1. Kestabilan termal &Delta; = K<sub>eff</sub>V/(k<sub>B</sub>T) menyusut sebanding luas penampang A &prop; D<sup>2</sup>.</li><li>2. Resistansi perangkat R = RA/A melonjak sebanding 1/D<sup>2</sup> sehingga RA wajib diturunkan agar impedansi tetap cocok.</li><li>3. Efek pinggir kerusakan magnetik (dead layer) mengambil porsi lebih besar dari volume aktif saat D &lt; 20 nm.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika diameter D turun faktor 2 (mis. 40 nm &rarr; 20 nm): A turun 4&times;, R naik 4&times;, &Delta; turun 4&times;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penyesuaian K<sub>eff</sub>t<sub>F</sub> dan RA yang wajib dilakukan agar &Delta; = 60 dan R<sub>P</sub> = 5 k&Omega; tetap konstan saat diameter sel turun dari 40 nm ke 20 nm. Sumber: Chappert, Fert &amp; Van Dau (2007) &amp; Fert &amp; Van Dau (2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Agar &Delta; tetap sama saat luas turun 4 kali, produk K<sub>eff</sub>t<sub>F</sub> wajib ditingkatkan 4 kali lipat. Agar R<sub>P</sub> tetap sama, nilai RA wajib diturunkan 4 kali lipat (mis. dari 20 menjadi 5 &Omega;&middot;&mu;m<sup>2</sup>). Latihan: hitung faktor penyesuaian jika diameter turun dari 30 nm ke 15 nm (hasil: K<sub>eff</sub>t<sub>F</sub> &times;4; RA &divide;4).</p>
  <h4>Batas Cakupan</h4><p>Penskalaan bentuk elips in-plane menghadapi batas lebih berat dibanding silinder p-MTJ.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab B (Sintesis Mekanisme Pembalikan Magnetisasi: Oersted vs STT vs SOT vs VCMA) dan menjadi landasan langsung bagi Subbab D (Batas Cakupan Eksplisit terhadap Dinamika Dinding Domain).</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan diameter litografi MTJ secara langsung dengan resep tumpukan film yang sama tanpa menyesuaikan RA dan K<sub>eff</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan Eksplisit terhadap Dinamika Dinding Domain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas batas cakupan eksplisit terhadap dinamika dinding domain pada kajian sintesis perbandingan gmr vs tmr dan peta lanjut studi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas cakupan buku ini: tidak membahas secara mendalam fisika gerak dinding domain (domain wall motion) maupun memori racetrack.</p>
  <h4>Poin bahasan</h4><ul><li>Dalam spintronics, gerak dinding domain oleh arus (STT/SOT-driven DW motion) adalah cabang riset tersendiri (mis. racetrack memory Parkin).</li><li>Buku 36 memusatkan perhatian penuh pada efek magnetoresistensi (GMR, TMR), struktur katup spin, MTJ, MRAM, dan kepala baca.</li><li>Konsep dasar dinding domain feromagnetik telah diuraikan pada Buku 32 (Feromagnetisme dan Domain Magnetik).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fokus Buku 36: Elemen domain tunggal/SAF untuk GMR, TMR, MRAM, dan sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan lima topik riset spintronics ke dalam kelompok yang tercakup di Buku 36 vs di luar cakupan (Buku 32 atau lanjutan). Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Tercakup: (1) GMR CIP/CPP, (2) Exchange bias &amp; katup spin, (3) TMR MgO &amp; STT/SOT-MRAM. Di luar cakupan mendalam: (4) Dinamika kecepatan Walker breakdown dinding domain, (5) Lebar domain Bloch/Néel klasik (Buku 32). Latihan: sebutkan buku rujukan di rumpun yang sama untuk mempelajari energi dinding domain statis (hasil: Buku 32).</p>
  <h4>Batas Cakupan</h4><p>Penyebutan singkat efek dinding domain hanya muncul sebatas pembanding sinaps analog atau noise Barkhausen.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab C (Tiga Hukum Penskalaan Penting pada Perangkat Spintronics Nano) dan menjadi landasan langsung bagi Subbab E (Arah Riset Terbuka: Antarmuka Kuantum dan Spintronics Hemat Energi).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan mekanisme pembalikan koheren sel p-MTJ sub-30 nm dengan kecepatan rambatan dinding domain kawat panjang.</p>
  </details>
  <details>
  <summary><h3>E. Arah Riset Terbuka: Antarmuka Kuantum dan Spintronics Hemat Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas arah riset terbuka: antarmuka kuantum dan spintronics hemat energi pada kajian sintesis perbandingan gmr vs tmr dan peta lanjut studi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan gambaran ringkas mengenai batas masa depan spintronics: integrasi antiferomagnetik, VCMA, isolator topologis, dan hibrida superkonduktor-feromagnet.</p>
  <h4>Poin bahasan</h4><ul><li>Tantangan besar pertama: mencapai pembalikan VCMA atau SOT-MRAM bebas medan luar dengan koefisien efisiensi sangat tinggi di suhu 400&deg;C BEOL.</li><li>Tantangan kedua: mendorong teknologi spintronics antiferomagnetik menuju amplitudo baca elektrik sekelas TMR (&gt;50%).</li><li>Tantangan ketiga: mengeksplorasi antarmuka superkonduktor-feromagnet (menggabungkan Buku 34&ndash;36) untuk komputasi kriogenik ultra-hemat daya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta riset 3 pilar: Ultra-low-power (VCMA) &bull; Ultra-fast (AFM THz) &bull; Hybrid (S/F &amp; 2D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang satu pertanyaan riset eksperimental yang menggabungkan materi Buku 36 dengan konsep antarmuka pada Buku 34. Sumber: Fert &amp; Van Dau (2019, C. R. Physique 20, 817).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pertanyaan riset: Bagaimana pengaruh rasio ketebalan penghalang MgO terhadap arus superkonduktor triplet ber-spin terpolarisasi pada sambungan Josephson hibrida Nb/CoFe/MgO/CoFe/Nb? Variabel ukur: I<sub>c</sub>R<sub>n</sub> terhadap ketebalan dan sudut relatif kedua CoFe. Latihan: sebutkan satu keunggulan dan satu tantangan spintronics AFM THz untuk chip masa depan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat panduan praktis komputasi DFT atau fabrikasi cleanroom terperinci.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab D (Batas Cakupan Eksplisit terhadap Dinamika Dinding Domain) dan menjadi landasan langsung bagi Subbab F (Ringkasan Desain Kurikulum dan Evaluasi Penguasaan Buku 36).</p>
  <h4>Kesalahan umum</h4><p>Menganggap fisika spintronics telah jenuh setelah penemuan TMR MgO 2004.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Desain Kurikulum dan Evaluasi Penguasaan Buku 36</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas ringkasan desain kurikulum dan evaluasi penguasaan buku 36 pada kajian sintesis perbandingan gmr vs tmr dan peta lanjut studi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan rubrik ringkas tiga capaian kompetensi inti Buku 36 beserta panduan transisi menuju buku berikutnya pada rumpun Magnetisme dan Superkonduktivitas.</p>
  <h4>Poin bahasan</h4><ul><li>Kompetensi 1: Menganalisis model dua-arus Mott, rangkaian P/AP, geometri CIP/CPP, serta osilasi IEC/SAF pada katup spin.</li><li>Kompetensi 2: Menghitung rasio TMR Julliere, produk RA, pemfilteran simetri MgO(001), dan dependensi bias/suhu/derau.</li><li>Kompetensi 3: Mengevaluasi arus kritis STT/SOT, kestabilan termal &Delta;, arsitektur MRAM, kepala baca, dan sensor magnetik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bobot evaluasi: GMR &amp; Katup Spin (30%) + TMR &amp; MgO (35%) + STT/SOT/Aplikasi (35%) = 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun latihan sintesis akhir: desain satu sel p-MTJ berdiameter 25 nm untuk eMRAM industri 10 tahun retensi pada 300 K. Sumber: Bandyopadhyay &amp; Cahay (2015), Chappert et al. (2007), Fert &amp; Van Dau (2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah cek: (1) Luas A = &pi;(12,5 nm)<sup>2</sup> = 491 nm<sup>2</sup>. (2) Target R<sub>P</sub> = 8 k&Omega; &rArr; RA = 8.000 &times; 4,91&times;10<sup>&minus;4</sup> = 3,93 &Omega;&middot;&mu;m<sup>2</sup>. (3) Target &Delta; = 60 pada 300 K (k<sub>B</sub>T = 4,14&times;10<sup>&minus;21</sup> J) &rArr; E<sub>b</sub> = 2,48&times;10<sup>&minus;19</sup> J &rArr; K<sub>eff</sub>t<sub>F</sub> = E<sub>b</sub>/A = 0,506 mJ/m<sup>2</sup>. (4) Dengan &alpha; = 0,008 dan &eta; = 0,65, arus kritis I<sub>c0</sub> &approx; (4e/&hbar;)(&alpha;/&eta;)k<sub>B</sub>T&Delta; = 18,6 &mu;A. Latihan: ulangi langkah (2) dan (3) bila diameter diperkecil ke 20 nm (hasil: RA = 2,51 &Omega;&middot;&mu;m<sup>2</sup>; K<sub>eff</sub>t<sub>F</sub> = 0,791 mJ/m<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Transisi berikutnya pada rumpun ini akan melanjutkan ke kajian magnetisme/superkonduktivitas lanjutan sesuai daftar Master Tracker.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari konsep pada Subbab E (Arah Riset Terbuka: Antarmuka Kuantum dan Spintronics Hemat Energi) dan menjadi landasan langsung bagi kajian lanjutan di rumpun Magnetisme dan Superkonduktivitas.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke perancangan sistem MRAM tanpa melakukan cek konsistensi simultan antara ukuran D, nilai RA, dan kestabilan termal &Delta;.</p>
  </details>
</details>

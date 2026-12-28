<h1>Plasma: Keadaan Materi Keempat</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Buku pengantar komprehensif rumpun Fisika Plasma: definisi plasma dan syarat perilaku kolektif; suhu elektronvolt dan non-ekuilibrium; <em>quasi-neutrality</em> (n_i ≈ n_e), plasma berdebu, dan batas aproksimasi plasma; derivasi serta makna panjang Debye (λ_D) dan <em>shielding</em>; parameter plasma (N_D), kopling Γ, logaritma Coulomb, dan resistivitas Spitzer; kesetimbangan ionisasi Saha, foto-ionisasi, dan rekombinasi; <em>bulk plasma</em> vs <em>edge plasma</em>, kriteria Bohm, dan hukum Child–Langmuir; gerak partikel tunggal dalam medan E dan B (siklotron, drift E×B, ∇B, cermin magnetik, dan β plasma); persamaan dua-fluida, difusi ambipolar, dan pengantar MHD; lucutan gas laboratorium (glow, arc, CCP/ICP, DBD, ECR); plasma di alam semesta (Matahari, angin matahari, aurora, ionosfer, petir); aplikasi modern (fusi, semikonduktor, propulsi listrik, medis, diagnostik optik); tumbukan biner, distribusi Maxwellian/non-Maxwellian, neraca radiasi, konduktivitas anisotropik, sejarah, dan komputasi PIC pengantar. TIDAK membahas elektrostatika dasar (milik rumpun Elektrostatika, Buku 24) dan tidak membahas derivasi penuh gelombang Langmuir (milik Buku 26).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>Chen, F. F. (2016, cetak koreksi 2018). <em>Introduction to Plasma Physics and Controlled Fusion</em> (3rd ed.). Springer. ISBN 978-3-319-22308-7, DOI <code>10.1007/978-3-319-22309-4</code>.</li>

  <li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (5th ed.). Cambridge University Press. (Edisi ke-4, 2017: DOI <code>10.1017/9781108333511</code>).</li>

</ul>

<details>
<summary><h2>Bab 1: Definisi Plasma dan Gas Terionisasi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini mendefinisikan plasma sebagai keadaan materi keempat yang bersifat kuasi-netral dan menunjukkan perilaku kolektif, serta membedakannya dari gas netral terionisasi lemah.</p>

  <details>
  <summary><h3>A. Pengertian plasma dan syarat perilaku kolektif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji pengertian plasma dan syarat perilaku kolektif sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga kriteria utama plasma menurut Chen (2016): ukuran sistem jauh lebih besar dari panjang Debye (λ_D ≪ L), jumlah partikel dalam bola Debye besar (N_D ≫ 1), dan frekuensi plasma jauh melampaui laju tumbukan netral (ω_p·τ &gt; 1).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengidentifikasi tiga kriteria utama plasma menurut Chen (2016): ukuran sistem jauh lebih besar dari panjang Debye (λ_D ≪ L), jumlah partikel dalam bola Debye besar (N_D ≫ 1), dan frekuensi plasma jauh melampaui laju tumbukan netral (ω_p·τ &gt; 1).</li>

    <li>Konsep dan besaran kunci: Panjang Debye λ_D (m); ukuran karakteristik L (m); parameter plasma N_D.</li>

    <li>Metode analisis dan verifikasi: Uji setiap gas terionisasi terhadap ketiga ketidaksamaan tersebut.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang Debye λ_D (m); ukuran karakteristik L (m); parameter plasma N_D; frekuensi plasma ω_p (rad/s); waktu tumbukan rata-rata τ (s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap gas terionisasi terhadap ketiga ketidaksamaan tersebut; bila salah satu tidak terpenuhi (misalnya nyala lilin kecil atau api gas bertekanan rendah), perilaku kolektif tidak dominan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lilin menyala memiliki n_e ≈ 10¹⁶ m⁻³ dan T ≈ 0,1 eV sehingga λ_D ≈ 2,3×10⁻⁵ m (≪ L), tetapi laju tumbukan dengan molekul udara sangat tinggi (ω_p·τ &lt; 1), menjadikannya gas terionisasi lemah. Latihan: evaluasi ketiga syarat untuk plasma ionosfer bumi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan hukum elektrostatika dasar milik rumpun Elektrostatika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan seluruh pembahasan karakteristik plasma Bab 2–5 sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap gas yang berpijar atau mengandung sedikit ion otomatis sebagai plasma sejati tanpa mengecek kriteria kolektif.</p>

  </details>

  <details>
  <summary><h3>B. Konsep suhu dalam plasma: elektronvolt (eV) dan non-ekuilibrium</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji konsep suhu dalam plasma: elektronvolt (ev) dan non-ekuilibrium sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konversi standar suhu energi k_B·T ke satuan elektronvolt (1 eV ≈ 11.605 K) serta mengapa plasma dapat memiliki T_e ≫ T_i ≫ T_gas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan konversi standar suhu energi k_B·T ke satuan elektronvolt (1 eV ≈ 11.605 K) serta mengapa plasma dapat memiliki T_e ≫ T_i ≫ T_gas.</li>

    <li>Konsep dan besaran kunci: Suhu elektron T_e (eV atau K); suhu ion T_i; suhu gas netral T_g.</li>

    <li>Metode analisis dan verifikasi: Gunakan faktor konversi T(K) = 11.605 × T(eV).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu elektron T_e (eV atau K); suhu ion T_i; suhu gas netral T_g; konstanta Boltzmann k_B = 1,38×10⁻²³ J/K; 1 eV = 1,602×10⁻¹⁹ J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor konversi T(K) = 11.605 × T(eV); bedakan plasma termal (ekuilibrium termodinamika lokal, T_e ≈ T_i ≈ T_g) dari plasma dingin/non-termal (T_e ~ 1–5 eV sementara T_g ≈ 300 K).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabung lampu neon (fluorescent) berisi plasma dingin dengan suhu elektron T_e ≈ 2 eV (~23.000 K), tetapi karena massa elektron sangat kecil dan rapat gas rendah, kaca lampu tetap hangat disentuh (T_g ≈ 320 K). Latihan: konversikan suhu inti Matahari 1,5×10⁷ K ke keV.</p>

  <h4>Batas Cakupan</h4>
  <p>Termodinamika gas ideal netral dibahas pada bidang Fisika Termal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong perhitungan energi ionisasi Saha (Bab 6A) dan panjang Debye (Bab 3A). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suhu elektron 2 eV di dalam tabung neon berarti seluruh dinding kaca akan meleleh pada 23.000 K.</p>

  </details>

  <details>
  <summary><h3>C. Derajat ionisasi dan perbedaan plasma penuh vs parsial</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji derajat ionisasi dan perbedaan plasma penuh vs parsial sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi ionisasi α_i = n_i / (n_i + n_n) untuk mengklasifikasikan plasma berionisasi lemah (α_i ≪ 1) terhadap plasma terionisasi penuh (α_i ≈ 1).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung fraksi ionisasi α_i = n_i / (n_i + n_n) untuk mengklasifikasikan plasma berionisasi lemah (α_i ≪ 1) terhadap plasma terionisasi penuh (α_i ≈ 1).</li>

    <li>Konsep dan besaran kunci: Rapat ion n_i (m⁻³); rapat atom netral n_n (m⁻³); derajat ionisasi α_i.</li>

    <li>Metode analisis dan verifikasi: Hitung α_i dari pengukuran rapat muatan dan tekanan gas awal (n_n = p / k_B·T_g).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rapat ion n_i (m⁻³); rapat atom netral n_n (m⁻³); derajat ionisasi α_i; tumbukan Coulomb vs tumbukan elektron–netral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung α_i dari pengukuran rapat muatan dan tekanan gas awal (n_n = p / k_B·T_g); gunakan model tumbukan Coulomb bila α_i melampaui beberapa persen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Plasma laboratorium pemrosesan chip (etching RF pada 1 Pa) memiliki n_n ≈ 2,4×10²⁰ m⁻³ dan n_e ≈ 10¹⁶ m⁻³, memberi derajat ionisasi sangat kecil α_i ≈ 4×10⁻⁵—namun sudah sangat reaktif secara kimiawi. Latihan: hitung α_i untuk gas pada 100 Pa dengan n_i = 10¹⁷ m⁻³.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail kimia radikal permukaan etsa dibahas pada Teknik Material/Semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan definisi rapat partikel dengan kondisi tumbukan pada Bab 1A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap plasma berderajat ionisasi rendah (&lt; 0,1%) tidak memiliki sifat kolektif elektromagnetik yang kuat.</p>

  </details>

  <details>
  <summary><h3>D. Rentang tujuh orde besaran: peta (n_e, T_e) plasma semesta</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji rentang tujuh orde besaran: peta (n_e, t_e) plasma semesta sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi plasma dari angin matahari, ionosfer, nyala api, tabung lucutan, tokamak fusi, hingga bintang katai putih pada diagram logaritmik n_e vs T_e.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memetakan posisi plasma dari angin matahari, ionosfer, nyala api, tabung lucutan, tokamak fusi, hingga bintang katai putih pada diagram logaritmik n_e vs T_e.</li>

    <li>Konsep dan besaran kunci: Diagram fase log(n_e) vs log(T_e); garis panjang Debye konstan; garis parameter plasma N_D konstan.</li>

    <li>Metode analisis dan verifikasi: Plotkan pasangan (n_e, T_e) setiap lingkungan untuk segera mengetahui apakah plasma bersifat klasik ideal, kolisional, magnetisasi kuat, atau terdegenerasi kuantum.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram fase log(n_e) vs log(T_e); garis panjang Debye konstan; garis parameter plasma N_D konstan; batas degenerasi kuantum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plotkan pasangan (n_e, T_e) setiap lingkungan untuk segera mengetahui apakah plasma bersifat klasik ideal, kolisional, magnetisasi kuat, atau terdegenerasi kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rapat elektron merentang lebih dari 20 orde besaran dari medium antarbintang (~10⁶ m⁻³) hingga inti fusi inersial (&gt; 10³⁰ m⁻³), sementara suhu membentang dari 0,1 eV hingga puluhan keV. Latihan: tempatkan posisi petir dan angin matahari pada peta (n_e, T_e).</p>

  <h4>Batas Cakupan</h4>
  <p>Plasma terdegenerasi kuantum ekstrem di bintang neutron diulas pada Astrofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks lintas skala sebelum membahas contoh alam dan lab pada Bab 11–12. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan plasma bintang yang berdensitas ultra-tinggi dengan plasma ruang angkasa tanpa memeriksa garis degenerasi kuantum.</p>

  </details>

  <details>
  <summary><h3>E. Mengapa plasma disebut keadaan materi keempat?</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji mengapa plasma disebut keadaan materi keempat? sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pergeseran kualitatif dari padat → cair → gas → plasma akibat energi ikat ionisasi melampaui gaya tarik kohesif dan dominasi gaya jarak jauh elektromagnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan pergeseran kualitatif dari padat → cair → gas → plasma akibat energi ikat ionisasi melampaui gaya tarik kohesif dan dominasi gaya jarak jauh elektromagnetik.</li>

    <li>Konsep dan besaran kunci: Gaya tumbukan biner jarak pendek (gas) vs gaya Coulomb jarak jauh (plasma); energi ionisasi E_i; konduktivitas listrik tinggi..</li>

    <li>Metode analisis dan verifikasi: Bandingkan energi termal rata-rata per partikel (3/2 k_B·T) terhadap energi ionisasi gas (mis. H = 13,6 eV, Ar = 15,8 eV).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya tumbukan biner jarak pendek (gas) vs gaya Coulomb jarak jauh (plasma); energi ionisasi E_i; konduktivitas listrik tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan energi termal rata-rata per partikel (3/2 k_B·T) terhadap energi ionisasi gas (mis. H = 13,6 eV, Ar = 15,8 eV); ingat bahwa ionisasi parsial yang berarti sudah muncul di ekor distribusi Maxwellian jauh di bawah E_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu ~1 eV (~11.600 K), walaupun energi rata-rata jauh di bawah 13,6 eV, fraksi kecil atom hidrogen tetap terionisasi kuat karena ekor energi tinggi distribusi Maxwellian dan tekanan rendah. Latihan: urutkan transisi fase dari es hingga plasma hidrogen.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori transisi fase kuantum padat–cair.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menyambung ke prinsip kuasi-netralitas pada Bab 2A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan plasma hanya terbentuk bila k_B·T tepat sama atau melebihi energi ionisasi 13,6 eV.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kuasi-Netralitas (Quasi-Neutrality)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mengapa plasma mempertahankan kesetimbangan rapat muatan positif dan negatif secara makroskopis (n_i ≈ n_e) serta batas waktu dan ruang tempat asumsi ini berlaku.</p>

  <details>
  <summary><h3>A. Konsep dasar n_i ≈ n_e dan ion bermuatan ganda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji konsep dasar n_i ≈ n_e dan ion bermuatan ganda sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kondisi netralitas makroskopis untuk plasma satu spesies ion maupun multi-spesies dengan tingkat muatan Z_j.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merumuskan kondisi netralitas makroskopis untuk plasma satu spesies ion maupun multi-spesies dengan tingkat muatan Z_j.</li>

    <li>Konsep dan besaran kunci: Rapat muatan bersih ρ_c = e(Σ Z_j n_j − n_e); quasi-neutrality n_e ≈ Σ Z_j n_j; fluktuasi muatan relatif |n_i − n_e|/n_e ≪ 1..</li>

    <li>Metode analisis dan verifikasi: Gunakan persamaan hukum Gauss untuk menunjukkan bahwa ketidakseimbangan muatan sangat kecil sekalipun sudah membangkitkan medan listrik pemulih yang sangat kuat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rapat muatan bersih ρ_c = e(Σ Z_j n_j − n_e); quasi-neutrality n_e ≈ Σ Z_j n_j; fluktuasi muatan relatif |n_i − n_e|/n_e ≪ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan hukum Gauss untuk menunjukkan bahwa ketidakseimbangan muatan sangat kecil sekalipun sudah membangkitkan medan listrik pemulih yang sangat kuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apabila dalam bola plasma berjari-jari 1 cm dengan n_e = 10¹⁸ m⁻³ seluruh elektron tergeser hilang hanya 1% (Δn = 10¹⁶ m⁻³), potensial listrik di tepi bola langsung melompat hingga ~60 kV! Latihan: hitung tegangan di permukaan bola bila Δn hanya 0,01%.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kuasi-netralitas tidak berlaku di lapisan selubung dinding (sheath) yang dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hukum Gauss (Griffiths 2024) dengan dinamika kolektif Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetarakan kuasi-netralitas dengan medan listrik bernilai nol mutlak (E = 0); plasma kuasi-netral tetap dapat menyimpan medan E lemah.</p>

  </details>

  <details>
  <summary><h3>B. Kapan kuasi-netralitas boleh dipakai dalam persamaan fluida?</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji kapan kuasi-netralitas boleh dipakai dalam persamaan fluida? sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan praktis pendekatan plasma (plasma approximation): mengasumsikan n_i = n_e di persamaan kontinuitas namun tetap membiarkan ∇·E ≠ 0 pada persamaan Poisson.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menetapkan aturan praktis pendekatan plasma (plasma approximation): mengasumsikan n_i = n_e di persamaan kontinuitas namun tetap membiarkan ∇·E ≠ 0 pada persamaan Poisson.</li>

    <li>Konsep dan besaran kunci: Plasma approximation; pemisahan skala panjang L ≫ λ_D; pemisahan skala waktu τ ≫ 1/ω_p..</li>

    <li>Metode analisis dan verifikasi: Uji rasio λ_D/L dan (ω_p·τ)⁻¹: bila keduanya jauh lebih kecil dari 1, terapkan kuasi-netralitas untuk menyederhanakan sistem persamaan diferensial plasma.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plasma approximation; pemisahan skala panjang L ≫ λ_D; pemisahan skala waktu τ ≫ 1/ω_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji rasio λ_D/L dan (ω_p·τ)⁻¹: bila keduanya jauh lebih kecil dari 1, terapkan kuasi-netralitas untuk menyederhanakan sistem persamaan diferensial plasma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam analisis gelombang akustik ion berfrekuensi rendah (ω ≪ ω_pe), elektron bergerak cukup cepat untuk hampir sepenuhnya menetralkan penumpukan ion sehingga n_i ≈ n_e sah digunakan. Latihan: mengapa kuasi-netralitas gagal pada osilasi elektron frekuensi ω_pe?</p>

  <h4>Batas Cakupan</h4>
  <p>Osilasi elektron frekuensi tinggi (gelombang Langmuir) dibahas penuh pada Blueprint Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan penyederhanaan analisis selubung (Bab 7A) dan transpor makroskopis. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan n_i = n_e secara kaku ke dalam persamaan Poisson lalu keliru menyimpulkan ∇·E = 0 di seluruh plasma.</p>

  </details>

  <details>
  <summary><h3>C. Plasma non-netral dan berkas partikel bermuatan murni</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji plasma non-netral dan berkas partikel bermuatan murni sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan pengecualian khusus seperti perangkap Penning berisi elektron murni atau berkas elektron dalam ruang vakum yang melanggar kuasi-netralitas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengenalkan pengecualian khusus seperti perangkap Penning berisi elektron murni atau berkas elektron dalam ruang vakum yang melanggar kuasi-netralitas.</li>

    <li>Konsep dan besaran kunci: Perangkap elektron/positron; frekuensi rotasi Brillouin; ruang vakum EBW.</li>

    <li>Metode analisis dan verifikasi: Bedakan sistem non-netral (satu tanda muatan terperangkap medan magnet eksternal) dari plasma kuasi-netral umum.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perangkap elektron/positron; frekuensi rotasi Brillouin; ruang vakum EBW; tolakan muatan ruang (space charge).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan sistem non-netral (satu tanda muatan terperangkap medan magnet eksternal) dari plasma kuasi-netral umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berkas elektron di dalam tabung pengelasan EBW mengandung muatan negatif murni sehingga saling menolak secara radial dan wajib difokuskan terus oleh lensa magnetik. Latihan: sebutkan dua contoh sistem partikel bermuatan non-netral di laboratorium.</p>

  <h4>Batas Cakupan</h4>
  <p>Perangkap antimateri energi tinggi dibahas terpisah pada Fisika Partikel.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas berlakunya kuasi-netralitas Bab 2A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan setiap kumpulan ion atau elektron di laboratorium dengan plasma kuasi-netral.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran rapat plasma n_e dan n_i secara eksperimental</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji pengukuran rapat plasma n_e dan n_i secara eksperimental sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas penggunaan probe elektrostatis Langmuir untuk mengukur rapat ion/elektron serta menguji keseimbangan muatan lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan secara ringkas penggunaan probe elektrostatis Langmuir untuk mengukur rapat ion/elektron serta menguji keseimbangan muatan lokal.</li>

    <li>Konsep dan besaran kunci: Karakteristik I-V probe Langmuir; arus jenuh ion I_sat; suhu elektron dari kemiringan log(I_e)..</li>

    <li>Metode analisis dan verifikasi: Hitung rapat ion n_i dari arus jenuh ion I_sat ≈ 0,6·e·n_i·A_p·√(k_B T_e / M) dengan asumsi kuasi-netralitas di tepi pre-sheath.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karakteristik I-V probe Langmuir; arus jenuh ion I_sat; suhu elektron dari kemiringan log(I_e).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rapat ion n_i dari arus jenuh ion I_sat ≈ 0,6·e·n_i·A_p·√(k_B T_e / M) dengan asumsi kuasi-netralitas di tepi pre-sheath.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada probe seluas A_p = 10⁻⁵ m² dalam plasma argon (T_e = 3 eV, c_s ≈ 2,7×10³ m/s) dengan I_sat = 2,6 mA, diperoleh n_i ≈ 6×10¹⁷ m⁻³. Latihan: sebutkan satu faktor gangguan yang dapat merusak akurasi probe Langmuir.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori detail probe Langmuir dengan medan magnet kuat dibahas pada diagnostik plasma lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kuasi-netralitas Bab 2A dengan fenomena Bohm sheath pada Bab 7C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang probe terlalu besar dibanding volume bejana hingga justru menguras muatan dan mengubah suhu plasma yang sedang diukur.</p>

  </details>

  <details>
  <summary><h3>E. Plasma berdebu (dusty plasma) dan peran muatan butiran</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji plasma berdebu (dusty plasma) dan peran muatan butiran sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas syarat kuasi-netralitas saat partikel debu padat bermuatan negatif berukuran mikron ikut melayang di dalam plasma (cincin Saturnus, reaktor etsa).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memperluas syarat kuasi-netralitas saat partikel debu padat bermuatan negatif berukuran mikron ikut melayang di dalam plasma (cincin Saturnus, reaktor etsa).</li>

    <li>Konsep dan besaran kunci: Rapat debu n_d; muatan rata-rata debu Z_d (10³–10⁴ e); syarat kuasi-netralitas diperluas n_i = n_e + Z_d·n_d..</li>

    <li>Metode analisis dan verifikasi: Hitung fraksi elektron bebas yang terserap ke permukaan butiran debu (Havnes parameter P = Z_d·n_d/n_e) untuk menilai apakah dinamika kolektif debu mendominasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rapat debu n_d; muatan rata-rata debu Z_d (10³–10⁴ e); syarat kuasi-netralitas diperluas n_i = n_e + Z_d·n_d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung fraksi elektron bebas yang terserap ke permukaan butiran debu (Havnes parameter P = Z_d·n_d/n_e) untuk menilai apakah dinamika kolektif debu mendominasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam reaktor plasma pemrosesan semikonduktor, butiran debu silika dapat menyerap ribuan elektron bebas sehingga menyebabkan n_e jauh lebih kecil daripada n_i dan mengubah potensial plasma secara drastis. Latihan: mengapa debu dalam plasma umumnya bermuatan negatif?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori kristal plasma Coulomb 2D hanya disinggung ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan mengantar konsep perisai elektrostatis Debye pada Bab 3. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kontribusi muatan Z_d·n_d ketika menganalisis kesetimbangan muatan di plasma berdebu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Panjang Debye (λ_D) dan Perisai Elektrostatis (Shielding)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan secara lengkap panjang perisai Debye dari persamaan Poisson–Boltzmann dan mendemonstrasikan bagaimana plasma memotong jangkauan gaya Coulomb jarak jauh.</p>

  <details>
  <summary><h3>A. Derivasi potensial tersaring Debye–Hückel dari Poisson–Boltzmann</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji derivasi potensial tersaring debye–hückel dari poisson–boltzmann sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan potensial di sekitar muatan uji +Q di dalam plasma bermuatan elektron isothermal Maxwellian.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menurunkan persamaan potensial di sekitar muatan uji +Q di dalam plasma bermuatan elektron isothermal Maxwellian.</li>

    <li>Konsep dan besaran kunci: Persamaan Poisson ∇²φ = −e(n_i − n_e)/ε₀; distribusi Boltzmann n_e = n₀·exp(eφ/k_B T_e); pendekatan linear eφ ≪ k_B T_e..</li>

    <li>Metode analisis dan verifikasi: Substitusikan deret Taylor pertama exp(eφ/k_B T_e) ≈ 1 + eφ/k_B T_e ke persamaan Poisson untuk memperoleh d²φ/dr² + (2/r)dφ/dr = φ/λ_D², lalu selesaikan menuju φ(r) = (Q/4πε₀r)·exp(−r/λ_D).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Poisson ∇²φ = −e(n_i − n_e)/ε₀; distribusi Boltzmann n_e = n₀·exp(eφ/k_B T_e); pendekatan linear eφ ≪ k_B T_e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan deret Taylor pertama exp(eφ/k_B T_e) ≈ 1 + eφ/k_B T_e ke persamaan Poisson untuk memperoleh d²φ/dr² + (2/r)dφ/dr = φ/λ_D², lalu selesaikan menuju φ(r) = (Q/4πε₀r)·exp(−r/λ_D).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak tepat r = λ_D, potensial listrik suatu muatan uji sudah teredam menjadi e⁻¹ ≈ 36,8% dari nilai potensial Coulomb telanjang di vakum; pada r = 5λ_D tersisa kurang dari 0,7%. Latihan: periksa syarat validitas linierisasi eφ ≪ k_B T_e.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada elektron bergerak bebas dengan ion latar seragam; koreksi perisai ion dibahas di Bab 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada bab 1.4 Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perisai Debye langsung memotong medan menjadi nol tepat di r = λ_D seperti dinding logam ideal.</p>

  </details>

  <details>
  <summary><h3>B. Rumus praktis dan perhitungan numerik panjang Debye λ_D</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji rumus praktis dan perhitungan numerik panjang debye λ_d sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang Debye menggunakan konstanta SI maupun rumus cepat laboratorium (T_e dalam eV dan n_e dalam m⁻³ atau cm⁻³).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung panjang Debye menggunakan konstanta SI maupun rumus cepat laboratorium (T_e dalam eV dan n_e dalam m⁻³ atau cm⁻³).</li>

    <li>Konsep dan besaran kunci: λ_D = √(ε₀·k_B·T_e / n_e·e²); rumus praktis λ_D ≈ 7430 · √(T_e[eV] / n_e[m⁻³]) meter..</li>

    <li>Metode analisis dan verifikasi: Masukkan T_e dalam eV dan n_e dalam m⁻³.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_D = √(ε₀·k_B·T_e / n_e·e²); rumus praktis λ_D ≈ 7430 · √(T_e[eV] / n_e[m⁻³]) meter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan T_e dalam eV dan n_e dalam m⁻³; amati bahwa menaikkan suhu memperpanjang λ_D (gerak termal melawan pengumpulan elektron), sedangkan menaikkan rapat elektron memperpendek λ_D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Plasma fusi tokamak (n_e = 10²⁰ m⁻³, T_e = 10.000 eV) memiliki λ_D ≈ 74,3 μm, sementara plasma angin matahari (n_e = 10⁷ m⁻³, T_e = 10 eV) memiliki λ_D ≈ 7,4 m. Latihan: hitung λ_D untuk ionosfer bumi (n_e = 10¹² m⁻³, T_e = 0,2 eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup panjang screening relativistik elektron degenerate.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus derivasi Bab 3A ke seluruh rentang peta (n_e, T_e) Bab 1D. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai suhu T_e dalam Kelvin ke rumus praktis 7430√(T_e/n_e) yang dirancang khusus untuk satuan elektronvolt (eV).</p>

  </details>

  <details>
  <summary><h3>C. Makna fisis: kompetisi energi elektrostatis dan gerak termal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji makna fisis: kompetisi energi elektrostatis dan gerak termal sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa elektron tidak menempel jatuh seluruhnya ke permukaan muatan uji positif untuk menetralkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan secara intuitif mengapa elektron tidak menempel jatuh seluruhnya ke permukaan muatan uji positif untuk menetralkannya.</li>

    <li>Konsep dan besaran kunci: Energi kinetik termal ~k_B T_e; ketebalan lapisan transisi perisai; keseimbangan difusi dan drift..</li>

    <li>Metode analisis dan verifikasi: Uraikan bagaimana elektron berkecepatan tinggi mampu melompat keluar dari sumur potensial sehingga awan penetral tersebar selebar kira-kira λ_D.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi kinetik termal ~k_B T_e; ketebalan lapisan transisi perisai; keseimbangan difusi dan drift.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan bagaimana elektron berkecepatan tinggi mampu melompat keluar dari sumur potensial sehingga awan penetral tersebar selebar kira-kira λ_D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di sekeliling muatan +Q, energi potensial elektrostatis eφ(r) sama besar dengan energi termal rata-rata k_B T_e tepat di sekitar batas dalam zona perisai. Latihan: prediksi perubahan tebal λ_D apabila plasma tiba-tiba dipanaskan 4 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan potensial non-linier muatan kuat Z≫1 berada di ranah riset lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan panjang Debye dengan selubung dinding plasma (sheath) pada Bab 7A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu dingin membuat perisai makin tebal (padahal sebaliknya: makin dingin, elektron makin mudah terkumpul rapat sehingga λ_D mengecil).</p>

  </details>

  <details>
  <summary><h3>D. Peran ion bergerak dalam panjang Debye efektif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji peran ion bergerak dalam panjang debye efektif sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang Debye total saat ion juga cukup cepat untuk ikut menyesuaikan diri dalam perisai termal plasma (1/λ_D,tot² = 1/λ_De² + 1/λ_Di²).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung panjang Debye total saat ion juga cukup cepat untuk ikut menyesuaikan diri dalam perisai termal plasma (1/λ_D,tot² = 1/λ_De² + 1/λ_Di²).</li>

    <li>Konsep dan besaran kunci: λ_De (elektron); λ_Di (ion); hubungan saat T_e = T_i (λ_D,tot = λ_De / √2).</li>

    <li>Metode analisis dan verifikasi: Gunakan λ_De saja pada fenomena berfrekuensi tinggi (ion dianggap diam karena jauh lebih berat), dan gunakan λ_D,tot pada kesetimbangan statis atau frekuensi sangat rendah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>λ_De (elektron); λ_Di (ion); hubungan saat T_e = T_i (λ_D,tot = λ_De / √2); peran rasio massa pada fenomena cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan λ_De saja pada fenomena berfrekuensi tinggi (ion dianggap diam karena jauh lebih berat), dan gunakan λ_D,tot pada kesetimbangan statis atau frekuensi sangat rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma ekuilibrium T_e = T_i dengan satu jenis ion tunggal (Z = 1), kontribusi ion memperpendek panjang perisai efektif sebesar faktor 1/√2 ≈ 0,707 dibanding elektron saja. Latihan: hitung λ_D,tot untuk plasma He²⁺ (Z = 2) pada T_i = T_e.</p>

  <h4>Batas Cakupan</h4>
  <p>Plasma pasangan elektron–positron (m_e = m_p) dibahas ringkas sebagai kasus simetri sempurna.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan derivasi Bab 3A menurut Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung λ_De + λ_Di (yang seharusnya dijumlahkan adalah kebalikan kuadratnya).</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan λ_D terhadap jarak rata-rata antar-partikel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji perbandingan λ_d terhadap jarak rata-rata antar-partikel sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan jarak antar-elektron (a_e ≈ n_e⁻¹/³) dari panjang Debye untuk memastikan keabsahan statistik kontinum bola Debye.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan jarak antar-elektron (a_e ≈ n_e⁻¹/³) dari panjang Debye untuk memastikan keabsahan statistik kontinum bola Debye.</li>

    <li>Konsep dan besaran kunci: Jarak antar-partikel d ≈ n_e⁻¹/³; syarat idealitas λ_D ≫ d; perbandingan terhadap radius Landau klasik (b_0)..</li>

    <li>Metode analisis dan verifikasi: Hitung rasio λ_D / d untuk menilai apakah interaksi elektrostatis didominasi oleh gaya kolektif lemah jarak jauh (plasma ideal) atau tumbukan biner kuat (strongly coupled plasma).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak antar-partikel d ≈ n_e⁻¹/³; syarat idealitas λ_D ≫ d; perbandingan terhadap radius Landau klasik (b_0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio λ_D / d untuk menilai apakah interaksi elektrostatis didominasi oleh gaya kolektif lemah jarak jauh (plasma ideal) atau tumbukan biner kuat (strongly coupled plasma).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma pemrosesan semikonduktor (n_e = 10¹⁶ m⁻³, T_e = 3 eV), jarak antar-partikel d ≈ 4,6 μm sedangkan λ_D ≈ 129 μm (λ_D/d ≈ 28), sehingga perilaku kolektif statistik sangat sah. Latihan: hitung rasio λ_D/d untuk bintang katai putih.</p>

  <h4>Batas Cakupan</h4>
  <p>Plasma kopling kuat (Γ &gt; 1) hanya dikenalkan secara konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan mengantar langsung ke parameter plasma N_D pada Bab 4A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics (3rd ed.) &amp; Griffiths (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi fluid-kontinum pada plasma sangat padat dingin di mana λ_D lebih kecil daripada jarak antar-partikel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Parameter Plasma (N_D) dan Kopling Elektrostatis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi jumlah partikel di dalam bola Debye, parameter kopling Γ, serta perbedaan mendasar antara plasma ideal lemah-terkopling dan plasma terkopling kuat.</p>

  <details>
  <summary><h3>A. Definisi parameter plasma N_D dan syarat statistik bola Debye</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji definisi parameter plasma n_d dan syarat statistik bola debye sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah total elektron yang berada di dalam satu bola berjari-jari panjang Debye (bola Debye) untuk menjamin keberlakuan konsep perisai halus.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung jumlah total elektron yang berada di dalam satu bola berjari-jari panjang Debye (bola Debye) untuk menjamin keberlakuan konsep perisai halus.</li>

    <li>Konsep dan besaran kunci: Volume bola Debye (4/3)·π·λ_D³; parameter plasma N_D = n_e · (4/3)πλ_D³; syarat N_D ≫ 1..</li>

    <li>Metode analisis dan verifikasi: Gunakan rumus N_D ≈ 1,38×10⁶ · T_e^(3/2) / n_e^(1/2) (dengan T_e dalam K, n_e dalam cm⁻³ atau sesuaikan ke SI).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Volume bola Debye (4/3)·π·λ_D³; parameter plasma N_D = n_e · (4/3)πλ_D³; syarat N_D ≫ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus N_D ≈ 1,38×10⁶ · T_e^(3/2) / n_e^(1/2) (dengan T_e dalam K, n_e dalam cm⁻³ atau sesuaikan ke SI); pastikan nilainya minimal puluhan hingga miliaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Plasma tokamak (n_e = 10²⁰ m⁻³, T_e = 10 keV) memiliki N_D ≈ 1,7×10⁸ partikel per bola Debye (plasma sangat ideal), menjamin konsep perisai statistik bekerja mulus. Latihan: hitung N_D untuk plasma tabung neon (n_e = 10¹⁷ m⁻³, T_e = 2 eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Beberapa literatur memakai definisi alternatif g = 1/N_D sebagai parameter plasma; selalu periksa konvensi sumber.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan rasio λ_D/d dari Bab 3E sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara konvensi N_D (harus ≫ 1) dan g = 1/N_D (harus ≪ 1) saat membaca dua buku teks berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Parameter kopling Γ dan plasma ideal vs kopling kuat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji parameter kopling γ dan plasma ideal vs kopling kuat sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rasio energi potensial elektrostatis antar-tetangga terhadap energi kinetik termal (Γ = E_pot / E_kin).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan rasio energi potensial elektrostatis antar-tetangga terhadap energi kinetik termal (Γ = E_pot / E_kin).</li>

    <li>Konsep dan besaran kunci: Jarak Wigner-Seitz a = (3/4πn)^(1/3); Γ = e² / (4πε₀ a k_B T); Γ ≪ 1 (ideal) vs Γ ≥ 1 (kopling kuat)..</li>

    <li>Metode analisis dan verifikasi: Hitung Γ dan hubungkan langsung dengan N_D: terbukti bahwa Γ ∝ N_D^(−2/3).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak Wigner-Seitz a = (3/4πn)^(1/3); Γ = e² / (4πε₀ a k_B T); Γ ≪ 1 (ideal) vs Γ ≥ 1 (kopling kuat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Γ dan hubungkan langsung dengan N_D: terbukti bahwa Γ ∝ N_D^(−2/3); jika Γ &gt; 170, ion dapat mengkristal membentuk struktur kisi (kristal Wigner/Coulomb).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma debu laboratorium berisi mikrosfer ber-muatan besar (Z_d ≈ 5000 e) pada suhu kamar, nilai Γ dapat menembus angka ratusan hingga membentuk kisi kristal 2D yang terlihat dengan kamera mikroskop. Latihan: hitung Γ untuk angin matahari.</p>

  <h4>Batas Cakupan</h4>
  <p>Dinamika molekul plasma kopling kuat ekstrem diulas pada riset astrofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep energi Bab 1B dengan peta plasma Bab 1D. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap plasma bertekanan tinggi dingin di inti planet raksasa tetap mematuhi hukum gas ideal Γ ≪ 1.</p>

  </details>

  <details>
  <summary><h3>C. Logaritma Coulomb (ln Λ) dan tumbukan sudut kecil</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji logaritma coulomb (ln λ) dan tumbukan sudut kecil sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dalam plasma ideal, ribuan tumbukan jarak jauh berbelokan kecil mendominasi dibanding satu tumbukan biner frontal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan mengapa dalam plasma ideal, ribuan tumbukan jarak jauh berbelokan kecil mendominasi dibanding satu tumbukan biner frontal.</li>

    <li>Konsep dan besaran kunci: Parameter tumbukan b_min (90° deflection) vs b_max (λ_D); Λ = λ_D / b_min = 9·N_D; nilai khas ln Λ ≈ 10–20..</li>

    <li>Metode analisis dan verifikasi: Gunakan estimasi kasar ln Λ ≈ 10–20 pada banyak plasma klasik untuk menghitung frekuensi tumbukan elektron–ion dan resistivitas Spitzer.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter tumbukan b_min (90° deflection) vs b_max (λ_D); Λ = λ_D / b_min = 9·N_D; nilai khas ln Λ ≈ 10–20.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan estimasi kasar ln Λ ≈ 10–20 pada banyak plasma klasik untuk menghitung frekuensi tumbukan elektron–ion dan resistivitas Spitzer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena logaritma tumbuh sangat lambat, perubahan N_D sebesar 1000 kali lipat hanya mengubah ln Λ sekitar +6,9, membuat rumus transpor plasma cukup tahan terhadap ketidakpastian kecil. Latihan: hitung ln Λ jika N_D = 10⁷.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi kuantum de Broglie untuk b_min pada suhu ultra-tinggi dibahas di fisika fusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat perhitungan waktu tumbukan dan resistivitas Spitzer pada Bab 5C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai penampang lintang tumbukan bola keras atom netral untuk menghitung hambatan listrik plasma panas terionisasi penuh.</p>

  </details>

  <details>
  <summary><h3>D. Resistivitas Spitzer: mengapa plasma makin panas makin konduktif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji resistivitas spitzer: mengapa plasma makin panas makin konduktif sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis ketergantungan resistivitas plasma terhadap suhu (η_S ∝ T_e^(−3/2)) yang justru kebalikan dari logam konduktor padat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis ketergantungan resistivitas plasma terhadap suhu (η_S ∝ T_e^(−3/2)) yang justru kebalikan dari logam konduktor padat.</li>

    <li>Konsep dan besaran kunci: Resistivitas Spitzer η_S ≈ 5,2×10⁻⁵ · (Z ln Λ) / T_e[eV]^(3/2) Ω·m; perbandingan terhadap tembaga (1,7×10⁻⁸ Ω·m)..</li>

    <li>Metode analisis dan verifikasi: Substitusikan suhu elektron T_e (eV) ke rumus Spitzer.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistivitas Spitzer η_S ≈ 5,2×10⁻⁵ · (Z ln Λ) / T_e[eV]^(3/2) Ω·m; perbandingan terhadap tembaga (1,7×10⁻⁸ Ω·m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan suhu elektron T_e (eV) ke rumus Spitzer; bandingkan konduktivitas plasma fusi pada 10 keV terhadap konduktivitas tembaga suhu ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu T_e = 10 keV (10.000 eV) dengan Z = 1 dan ln Λ = 17, resistivitas plasma mencapai η_S ≈ 8,8×10⁻¹⁰ Ω·m—sekitar 20× lebih konduktif daripada tembaga padat! Latihan: hitung η_S pada T_e = 1 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi neoklasik medan magnet tokamak tidak dibahas di buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan logaritma Coulomb Bab 4C sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kenaikan suhu selalu menaikkan hambatan listrik seperti pada kawat tungsten lampu pijar.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria waktu: frekuensi plasma ω_p terhadap laju tumbukan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji kriteria waktu: frekuensi plasma ω_p terhadap laju tumbukan sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan syarat ketiga plasma (ω_p·τ &gt; 1) dengan menghitung frekuensi osilasi alami elektron terhadap laju tumbukan atom netral.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyelesaikan syarat ketiga plasma (ω_p·τ &gt; 1) dengan menghitung frekuensi osilasi alami elektron terhadap laju tumbukan atom netral.</li>

    <li>Konsep dan besaran kunci: ω_pe = √(n_e e² / ε₀ m_e) (rad/s); f_pe ≈ 9·√n_e[m⁻³] Hz; frekuensi tumbukan ν_en = n_n σ_en v_th..</li>

    <li>Metode analisis dan verifikasi: Bandingkan nilai ω_pe terhadap ν_en.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_pe = √(n_e e² / ε₀ m_e) (rad/s); f_pe ≈ 9·√n_e[m⁻³] Hz; frekuensi tumbukan ν_en = n_n σ_en v_th.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai ω_pe terhadap ν_en; bila ω_pe ≫ ν_en, elektron mampu menyelesaikan banyak siklus osilasi elektrostatis sebelum terganggu tumbukan atom netral.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ionosfer ketinggian 300 km (n_e = 10¹² m⁻³), f_pe ≈ 9 MHz sedangkan laju tumbukan udara sangat rendah (~10³ s⁻¹), sehingga syarat ω_p·τ ≫ 1 terpenuhi luar biasa baik. Latihan: hitung f_pe untuk plasma tokamak n_e = 10²⁰ m⁻³.</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi gelombang Langmuir lengkap dan relasi dispersi dibahas khusus pada Blueprint Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi pengantar resmi menuju Buku 26. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan perbandingan ω_pe vs ν_en sehingga keliru mengklasifikasikan nyala api bertekanan atmosfer sebagai plasma kolektif penuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Persamaan Saha dan Ionisasi dalam Kesetimbangan Termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas keseimbangan termodinamika ionisasi–rekombinasi melalui persamaan Saha, ketergantungannya pada suhu dan kerapatan, serta batas berlakunya di luar ekuilibrium.</p>

  <details>
  <summary><h3>A. Pengantar persamaan Saha untuk kesetimbangan ionisasi tunggal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji pengantar persamaan saha untuk kesetimbangan ionisasi tunggal sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio kerapatan atom terionisasi terhadap atom netral (n_i / n_n) sebagai fungsi suhu T dan energi ionisasi E_i.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung rasio kerapatan atom terionisasi terhadap atom netral (n_i / n_n) sebagai fungsi suhu T dan energi ionisasi E_i.</li>

    <li>Konsep dan besaran kunci: Persamaan Saha: n_i/n_n ≈ (2,4×10²¹ / n_i)·T^(3/2)·exp(−E_i / k_B T) (satuan SI: m⁻³, K); fungsi partisi g_i/g_n..</li>

    <li>Metode analisis dan verifikasi: Perhatikan bahwa selain suhu, tekanan/kerapatan rendah justru mendorong ionisasi lebih tinggi (karena ion dan elektron makin jarang bertemu untuk berekombinasi).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Saha: n_i/n_n ≈ (2,4×10²¹ / n_i)·T^(3/2)·exp(−E_i / k_B T) (satuan SI: m⁻³, K); fungsi partisi g_i/g_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa selain suhu, tekanan/kerapatan rendah justru mendorong ionisasi lebih tinggi (karena ion dan elektron makin jarang bertemu untuk berekombinasi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di udara atmosfer permukaan laut (n_n ≈ 2,5×10²⁵ m⁻³, E_i ≈ 14,5 eV) pada suhu kamar T = 300 K, persamaan Saha memberi rasio ionisasi ~10⁻¹²²—membuktikan hampir nol ionisasi termal alami tanpa radiasi kosmik. Latihan: prediksi tren α_i bila n_n diturunkan 10⁶ kali lipat pada suhu sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus ionisasi ganda (He → He⁺ → He²⁺) disinggung secara ringkas pada Bab 5C.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada bab 1.1 Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan persamaan Saha mentah-mentah pada plasma dingin non-ekuilibrium (seperti lampu neon) yang sebenarnya dikendalikan tumbukan elektron.</p>

  </details>

  <details>
  <summary><h3>B. Persaingan faktor eksponensial vs kerapatan pada bintang &amp; atmosfer</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji persaingan faktor eksponensial vs kerapatan pada bintang &amp; atmosfer sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa bintang memiliki plasma padat pada suhu ribuan–jutaan Kelvin, sementara atmosfer luar (ionosfer) tetap terionisasi pada suhu jauh lebih rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan mengapa bintang memiliki plasma padat pada suhu ribuan–jutaan Kelvin, sementara atmosfer luar (ionosfer) tetap terionisasi pada suhu jauh lebih rendah.</li>

    <li>Konsep dan besaran kunci: Faktor Boltzmann exp(−E_i/k_B T); laju rekombinasi tiga benda; kepadatan partikel rendah..</li>

    <li>Metode analisis dan verifikasi: Evaluasi nilai α_i = n_i/(n_i+n_n) pada tiga suhu berbeda (3000 K, 6000 K, 15.000 K) untuk menunjukkan transisi ionisasi tajam berbentuk kurva S (sigmoid).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Boltzmann exp(−E_i/k_B T); laju rekombinasi tiga benda; kepadatan partikel rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi nilai α_i = n_i/(n_i+n_n) pada tiga suhu berbeda (3000 K, 6000 K, 15.000 K) untuk menunjukkan transisi ionisasi tajam berbentuk kurva S (sigmoid).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fotosfer Matahari bersuhu ~5800 K (0,5 eV) sudah memiliki ratusan juta ion logam ringan yang mudah terionisasi (Na, K, Fe) dan menyediakan elektron bebas pembentuk opasitas optik bintang. Latihan: hitung perbandingan exp(−E_i/k_B T) untuk H (13,6 eV) pada 3000 K vs 10.000 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Model atmosfer bintang detail dibahas pada bidang Astrofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data suhu Bab 1B dengan plasma astronomi Bab 11A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh atom dalam plasma fotosfer Matahari 5800 K sudah terionisasi 100%.</p>

  </details>

  <details>
  <summary><h3>C. Ionisasi bertingkat dan hukum keseimbangan termal lokal (LTE)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji ionisasi bertingkat dan hukum keseimbangan termal lokal (lte) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami syarat Local Thermodynamic Equilibrium (LTE): laju tumbukan mendominasi laju emisi radiasi sehingga distribusi populasi energi mematuhi Boltzmann–Saha.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memahami syarat Local Thermodynamic Equilibrium (LTE): laju tumbukan mendominasi laju emisi radiasi sehingga distribusi populasi energi mematuhi Boltzmann–Saha.</li>

    <li>Konsep dan besaran kunci: Batas kepadatan McWhirter; ionisasi bertingkat (Z = 1, 2, ...); model koronal (non-LTE) untuk kerapatan rendah..</li>

    <li>Metode analisis dan verifikasi: Periksa apakah rapat elektron mencukupi untuk memenuhi batas LTE.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas kepadatan McWhirter; ionisasi bertingkat (Z = 1, 2, ...); model koronal (non-LTE) untuk kerapatan rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah rapat elektron mencukupi untuk memenuhi batas LTE; pada plasma sangat renggang seperti korona matahari, gunakan keseimbangan koronal (ionisasi tumbukan vs rekombinasi radiatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Korona matahari memiliki suhu sangat tinggi (&gt; 10⁶ K) namun kerapatannya sangat rendah (~10¹⁴ m⁻³), sehingga tidak berada dalam kesetimbangan termal lokal (LTE) melainkan keseimbangan koronal. Latihan: bedakan kondisi LTE di inti busur las vs non-LTE di lampu neon.</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi persamaan statistik kesetimbangan kuantum (rate equations) berada di ranah Spektroskopi Plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan persamaan Saha Bab 5A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu ionisasi Saha untuk menaksir suhu korona matahari atau lampu lucutan gas bertekanan rendah.</p>

  </details>

  <details>
  <summary><h3>D. Proses ionisasi non-termal: foto-ionisasi dan tumbukan elektron</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji proses ionisasi non-termal: foto-ionisasi dan tumbukan elektron sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan mekanisme utama penciptaan plasma selain pemanasan: radiasi UV matahari (pembentuk ionosfer) dan percepatan elektron oleh medan listrik (lucutan gas).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan mekanisme utama penciptaan plasma selain pemanasan: radiasi UV matahari (pembentuk ionosfer) dan percepatan elektron oleh medan listrik (lucutan gas).</li>

    <li>Konsep dan besaran kunci: Foto-ionisasi (hν ≥ E_i); ionisasi tumbukan elektron; pengionan sinar kosmik.</li>

    <li>Metode analisis dan verifikasi: Bandingkan energi foton UV ekstrem (λ &lt; 100 nm → E &gt; 12,4 eV) terhadap ambang ionisasi gas atmosfer (O₂, N₂, O) untuk menjelaskan lapisan-lapisan ionosfer (D, E, F).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Foto-ionisasi (hν ≥ E_i); ionisasi tumbukan elektron; pengionan sinar kosmik; laju pembangkitan ion.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan energi foton UV ekstrem (λ &lt; 100 nm → E &gt; 12,4 eV) terhadap ambang ionisasi gas atmosfer (O₂, N₂, O) untuk menjelaskan lapisan-lapisan ionosfer (D, E, F).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinar UV matahari berpanjang gelombang 80 nm membawa energi foton E = hc/λ ≈ 15,5 eV, cukup untuk mengionisasi atom oksigen (13,6 eV) dan menciptakan lapisan F ionosfer pada ketinggian 200–400 km. Latihan: hitung panjang gelombang maksimum foton untuk mengionisasi gas Argon (15,8 eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia reaksi atmosfer atas rinci dibahas pada Geofisika/Ilmu Lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan batas persamaan Saha Bab 5A. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ionosfer terbentuk akibat panas udara yang sangat tinggi oleh cahaya matahari (sebenarnya murni dominasi foto-ionisasi).</p>

  </details>

  <details>
  <summary><h3>E. Mekanisme rekombinasi dan peluruhan plasma (afterglow)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji mekanisme rekombinasi dan peluruhan plasma (afterglow) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hilangnya pasangan elektron–ion melalui rekombinasi radiatif, disosiatif, tiga-benda, serta difusi ke dinding bejana.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan hilangnya pasangan elektron–ion melalui rekombinasi radiatif, disosiatif, tiga-benda, serta difusi ke dinding bejana.</li>

    <li>Konsep dan besaran kunci: Rekombinasi tiga benda (∝ n_e²); rekombinasi disosiatif (molekular); difusi ambipolar ke dinding.</li>

    <li>Metode analisis dan verifikasi: Evaluasi faktor mana yang paling cepat memadamkan plasma: pada tekanan rendah dan bejana kecil dominan difusi ke dinding.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekombinasi tiga benda (∝ n_e²); rekombinasi disosiatif (molekular); difusi ambipolar ke dinding; waktu hidup plasma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi faktor mana yang paling cepat memadamkan plasma: pada tekanan rendah dan bejana kecil dominan difusi ke dinding; pada tekanan tinggi dominan rekombinasi tiga benda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Begitu daya listrik lampu neon dimatikan, plasma mengalami fase afterglow selama beberapa ratus mikrodetik hingga elektron dan ion menyatu kembali atau lenyap di dinding kaca. Latihan: sebutkan perbedaan antara rekombinasi radiatif dan disosiatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Kinetika reaksi plasma kimia industri kompleks berada di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan pemahaman dinamika bulk vs edge pada Bab 7. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira begitu sumber daya listrik dimatikan, seluruh muatan dalam plasma hilang seketika dalam waktu nol detik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bulk Plasma vs Edge Plasma dan Pembentukan Sheath</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas batas pertemuan antara plasma kuasi-netral (bulk) dengan dinding padat yang menyerap muatan, kriteria kecepatan Bohm, dan pembentukkan lapisan selubung (sheath).</p>

  <details>
  <summary><h3>A. Mengapa dinding yang berinteraksi dengan plasma bermuatan negatif?</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji mengapa dinding yang berinteraksi dengan plasma bermuatan negatif? sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa karena elektron jauh lebih ringan dan cepat daripada ion (v_the ≫ v_thi), dinding terisolasi mula-mula menerima lebih banyak elektron hingga terbangun potensial negatif penahan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bahwa karena elektron jauh lebih ringan dan cepat daripada ion (v_the ≫ v_thi), dinding terisolasi mula-mula menerima lebih banyak elektron hingga terbangun potensial negatif penahan.</li>

    <li>Konsep dan besaran kunci: Kecepatan termal v_th = √(k_B T / m); rasio kecepatan elektron/ion √(M_i/m_e); potensial mengambang (floating potential V_f)..</li>

    <li>Metode analisis dan verifikasi: Samakan fluks elektron dan fluks ion ke dinding pada keadaan tunak untuk menurunkan selisih potensial plasma terhadap dinding V_p − V_f ≈ (k_B T_e / 2e)·ln(M_i / 2π m_e).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan termal v_th = √(k_B T / m); rasio kecepatan elektron/ion √(M_i/m_e); potensial mengambang (floating potential V_f).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan fluks elektron dan fluks ion ke dinding pada keadaan tunak untuk menurunkan selisih potensial plasma terhadap dinding V_p − V_f ≈ (k_B T_e / 2e)·ln(M_i / 2π m_e).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk plasma Argon (M_i ≈ 40 u ≈ 73.000 m_e) dengan T_e = 3 eV, tegangan jatuh di selubung mengambang sekitar 4,7 × 3 ≈ 14 V sehingga dinding menjadi negatif ~14 V dibanding bulk plasma. Latihan: hitung rasio v_the/v_thi untuk plasma Hidrogen.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek emisi elektron sekunder dari dinding panas dibahas di riset dinding tokamak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik batas rusaknya kuasi-netralitas Bab 2A sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira potensial plasma berada di bawah potensial dinding tanah (pada umumnya bulk plasma adalah titik potensial paling positif dalam ruang).</p>

  </details>

  <details>
  <summary><h3>B. Struktur tiga zona: Bulk Plasma, Pre-Sheath, dan Sheath</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji struktur tiga zona: bulk plasma, pre-sheath, dan sheath sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan perbedaan skala panjang, kuat medan listrik, serta keberlakuan kuasi-netralitas pada inti plasma, lapisan akselerasi awal (pre-sheath), dan selubung ruang muatan (sheath).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memetakan perbedaan skala panjang, kuat medan listrik, serta keberlakuan kuasi-netralitas pada inti plasma, lapisan akselerasi awal (pre-sheath), dan selubung ruang muatan (sheath).</li>

    <li>Konsep dan besaran kunci: Tebal sheath (beberapa λ_D); tebal pre-sheath (skala ukuran bejana/mfp); jatuh potensial pre-sheath (~0,5·k_B T_e/e)..</li>

    <li>Metode analisis dan verifikasi: Gunakan pembagian tiga wilayah ini sebagai kerangka analisis: kuasi-netral penuh di bulk, sedikit penurunan potensial di pre-sheath untuk mempercepat ion, dan lonjakan medan listrik kuat di sheath.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal sheath (beberapa λ_D); tebal pre-sheath (skala ukuran bejana/mfp); jatuh potensial pre-sheath (~0,5·k_B T_e/e).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pembagian tiga wilayah ini sebagai kerangka analisis: kuasi-netral penuh di bulk, sedikit penurunan potensial di pre-sheath untuk mempercepat ion, dan lonjakan medan listrik kuat di sheath.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaktor plasma etsa berdiameter 30 cm dengan λ_D = 0,1 mm, wilayah bulk mengisi 99% volume ruang sedangkan lapisan sheath setebal ~0,5–2 mm tepat menempel di atas wafer silikon. Latihan: bandingkan besar medan listrik di bulk vs di sheath.</p>

  <h4>Batas Cakupan</h4>
  <p>Model sheath radio-frekuensi (RF sheath) berosilasi tidak diuraikan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan panjang Debye Bab 3B ke geometri wadah nyata. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keberadaan pre-sheath yang wajib ada untuk mempercepat ion sebelum masuk ke perisai dinding.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria Bohm dan kecepatan akustik ion (c_s)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji kriteria bohm dan kecepatan akustik ion (c_s) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan batas kecepatan minimum yang harus dimiliki ion saat memasuki tepi selubung (v_0 ≥ c_s) agar profil potensial sheath monoton stabil tanpa osilasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menurunkan batas kecepatan minimum yang harus dimiliki ion saat memasuki tepi selubung (v_0 ≥ c_s) agar profil potensial sheath monoton stabil tanpa osilasi.</li>

    <li>Konsep dan besaran kunci: Kecepatan Bohm/akustik ion c_s = √(k_B T_e / M_i) (pada T_i ≪ T_e); kriteria Bohm u_0 ≥ √(k_B T_e / M_i)..</li>

    <li>Metode analisis dan verifikasi: Substitusikan energi kinetik awal ion (½ M u_0²) pada tepi selubung ke persamaan Poisson–Boltzmann lalu terapkan syarat agar rapat ion melampaui rapat elektron di dalam sheath (dn_i/dφ &gt; dn_e/dφ).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan Bohm/akustik ion c_s = √(k_B T_e / M_i) (pada T_i ≪ T_e); kriteria Bohm u_0 ≥ √(k_B T_e / M_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan energi kinetik awal ion (½ M u_0²) pada tepi selubung ke persamaan Poisson–Boltzmann lalu terapkan syarat agar rapat ion melampaui rapat elektron di dalam sheath (dn_i/dφ &gt; dn_e/dφ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma Argon dengan T_e = 4 eV, ion wajib dipercepat hingga kecepatan Bohm c_s ≈ √(4 × 1,6×10⁻¹⁹ / 6,63×10⁻²⁶) ≈ 3,1×10³ m/s (energi setara ~2 eV) sebelum masuk ke tepi sheath. Latihan: hitung c_s untuk plasma Helium pada T_e = 2 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus plasma ion negatif atau multi-spesies ion kompleks dibahas pada literatur lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada bab 8.2 Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suhu T_i yang menentukan kecepatan jatuh ion di kriteria Bohm (padahal ditentukan terutama oleh suhu elektron T_e).</p>

  </details>

  <details>
  <summary><h3>D. Hukum Child–Langmuir untuk sheath bertegangan tinggi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji hukum child–langmuir untuk sheath bertegangan tinggi sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara ketebalan selubung s, arus ion J_i, dan tegangan bias dinding V_0 pada selubung bertegangan sangat negatif (eV_0 ≫ k_B T_e).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung hubungan antara ketebalan selubung s, arus ion J_i, dan tegangan bias dinding V_0 pada selubung bertegangan sangat negatif (eV_0 ≫ k_B T_e).</li>

    <li>Konsep dan besaran kunci: Hukum Child–Langmuir J_i = (4/9)ε₀√(2e/M_i)·(V_0^(3/2)/s²); skala ketebalan s ≈ λ_D·(eV_0/k_B T_e)^(3/4)..</li>

    <li>Metode analisis dan verifikasi: Gunakan rumus penskalaan tersebut untuk memperkirakan ketebalan lapisan sheath yang menumbuk wafer atau target sputtering saat tegangan bias dinaikkan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Child–Langmuir J_i = (4/9)ε₀√(2e/M_i)·(V_0^(3/2)/s²); skala ketebalan s ≈ λ_D·(eV_0/k_B T_e)^(3/4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus penskalaan tersebut untuk memperkirakan ketebalan lapisan sheath yang menumbuk wafer atau target sputtering saat tegangan bias dinaikkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan bias pada dinding dinaikkan hingga 100 kali suhu elektron (eV_0/k_B T_e = 100), ketebalan sheath melebar menjadi sekitar 30 kali panjang Debye (s ≈ 30·λ_D). Latihan: hitung perubahan arus ion bila V_0 digandakan pada tebal s tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek tumbukan ion di dalam sheath tekanan tinggi (Collisional sheath) dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong aplikasi sputtering dan etsa semikonduktor pada Bab 12B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai ketebalan sheath 1·λ_D untuk elektroda bias tinggi ratusan volt.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh interaksi tepi (edge plasma) pada reaktor fusi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji pengaruh interaksi tepi (edge plasma) pada reaktor fusi sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana zona batas di sekeliling plasma panas tokamak (scrape-off layer / SOL) mengarahkan panas dan partikel menuju pelat divertor tahan panas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bagaimana zona batas di sekeliling plasma panas tokamak (scrape-off layer / SOL) mengarahkan panas dan partikel menuju pelat divertor tahan panas.</li>

    <li>Konsep dan besaran kunci: Last Closed Flux Surface (LCFS); Scrape-Off Layer (SOL); pelat divertor tungsten.</li>

    <li>Metode analisis dan verifikasi: Pahami bahwa kestabilan inti fusi sangat ditentukan oleh pengontrolan kotoran (impurity) yang terkelupas akibat tumbukan ion edge plasma terhadap dinding reaktor.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Last Closed Flux Surface (LCFS); Scrape-Off Layer (SOL); pelat divertor tungsten; beban panas (MW/m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami bahwa kestabilan inti fusi sangat ditentukan oleh pengontrolan kotoran (impurity) yang terkelupas akibat tumbukan ion edge plasma terhadap dinding reaktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaktor fusi modern seperti ITER, pelat divertor tungsten dirancang sanggup menahan beban panas kontinu 10 MW/m² dari aliran partikel yang dibuang dari wilayah edge plasma. Latihan: bedakan fungsi bulkhead bulk vs divertor edge.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekayasa material tahan radiasi neutron dibahas di rumpun Material Nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan menghubungkan fisika sheath laboratorium ke skala fusi. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran dinding bejana dan mengasumsikan plasma panas hanya dikendalikan oleh medan magnet internal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Gerak Partikel Tunggal dalam Medan Listrik dan Magnet</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dasar lintasan partikel bermuatan di dalam medan E dan B statis: gerak siklotron, drift E×B, dan pantulan cermin magnetik sebagai fondasi fisika plasma termagnetisasi.</p>

  <details>
  <summary><h3>A. Gerak siklotron (girasi Larmor) dalam medan magnet seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji gerak siklotron (girasi larmor) dalam medan magnet seragam sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi sudut siklotron (ω_c) dan jari-jari Larmor (r_L) dari keseimbangan gaya Lorentz terhadap gaya sentripetal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung frekuensi sudut siklotron (ω_c) dan jari-jari Larmor (r_L) dari keseimbangan gaya Lorentz terhadap gaya sentripetal.</li>

    <li>Konsep dan besaran kunci: ω_c = |q|B / m (rad/s); r_L = m·v_perp / (|q|B) (m); frekuensi elektron f_ce ≈ 28·B[T] GHz..</li>

    <li>Metode analisis dan verifikasi: Tentukan arah perputaran menggunakan kaidah tangan kanan (elektron dan ion berputar berlawanan arah mengelilingi garis medan B).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_c = |q|B / m (rad/s); r_L = m·v_perp / (|q|B) (m); frekuensi elektron f_ce ≈ 28·B[T] GHz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan arah perputaran menggunakan kaidah tangan kanan (elektron dan ion berputar berlawanan arah mengelilingi garis medan B); hitung rasio r_Li/r_Le pada suhu sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada medan magnet tokamak B = 5 T dan energi 10 keV, jari-jari Larmor elektron sangat kecil (~0,05 mm) sedangkan ion deuterium mencapai beberapa milimeter. Latihan: hitung f_ce dan r_L elektron berkecepatan 10⁶ m/s di medan magnet bumi B = 50 μT.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek relativistik untuk partikel GeV dibahas pada fisika akselerator.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada bab 2.2 Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda arah rotasi ion positif dan elektron yang justru krusial bagi arah arus diamagnetik.</p>

  </details>

  <details>
  <summary><h3>B. Drift E × B yang bebas muatan dan bebas massa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji drift e × b yang bebas muatan dan bebas massa sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kehadiran medan listrik E tegak lurus terhadap medan magnet B menggeser pusat pemandu (guiding center) elektron dan ion ke arah dan kecepatan yang persis sama.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membuktikan bahwa kehadiran medan listrik E tegak lurus terhadap medan magnet B menggeser pusat pemandu (guiding center) elektron dan ion ke arah dan kecepatan yang persis sama.</li>

    <li>Konsep dan besaran kunci: Kecepatan drift v_E = (E × B) / B² (m/s); arah tegak lurus E dan B; tidak bergantung q, m, maupun v..</li>

    <li>Metode analisis dan verifikasi: Gunakan perkalian silang E×B untuk menemukan arah pergeseran bersama plasma.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan drift v_E = (E × B) / B² (m/s); arah tegak lurus E dan B; tidak bergantung q, m, maupun v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perkalian silang E×B untuk menemukan arah pergeseran bersama plasma; perhatikan bahwa karena elektron dan ion bergeser sama cepat, drift E×B tidak menghasilkan arus listrik bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di magnetosfer dengan E = 10 mV/m dan B = 50 μT, plasma hanyut dengan kecepatan v_E = 0,01 / (5×10⁻⁵) = 200 m/s tegak lurus kedua medan tanpa memisahkan muatan. Latihan: buktikan bahwa satuan (V/m)/T setara dengan m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku apabila frekuensi perubahan E mendekati frekuensi siklotron ion.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari mekanisme penggerak motor propulsi plasma Hall thruster (Bab 12C). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ion positif bergerak searah medan E seperti di ruang tanpa magnet; di medan B kuat, keduanya justru hanyut tegak lurus E.</p>

  </details>

  <details>
  <summary><h3>C. Drift gradien-B dan drift kelengkungan (curvature drift)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji drift gradien-b dan drift kelengkungan (curvature drift) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pergeseran partikel akibat ketidakseragaman medan magnet spasial yang memicu pemisahan muatan karena bergantung pada tanda q.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan pergeseran partikel akibat ketidakseragaman medan magnet spasial yang memicu pemisahan muatan karena bergantung pada tanda q.</li>

    <li>Konsep dan besaran kunci: v_∇B = ±(½ v_perp r_L)(B×∇B)/B²; v_R = (m v_∥² / q B²)(R_c×B)/R_c²; pemisahan muatan vertikal di torus..</li>

    <li>Metode analisis dan verifikasi: Identifikasi tanda muatan ±q pada rumus drift: elektron dan ion bergeser berlawanan arah sehingga menciptakan medan listrik polarisasi yang berbahaya bagi pengurungan torus murni.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_∇B = ±(½ v_perp r_L)(B×∇B)/B²; v_R = (m v_∥² / q B²)(R_c×B)/R_c²; pemisahan muatan vertikal di torus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi tanda muatan ±q pada rumus drift: elektron dan ion bergeser berlawanan arah sehingga menciptakan medan listrik polarisasi yang berbahaya bagi pengurungan torus murni.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam medan magnet toroidal murni tanpa puntiran (helical twist), drift ∇B dan kelengkungan memisahkan ion ke atas dan elektron ke bawah, memicu drift E×B ke luar yang menghancurkan kurungan plasma dalam milidetik. Latihan: jelaskan mengapa tokamak membutuhkan arus plasma internal.</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi tensor lintasan adiabatik lanjutan diulas di literatur fusi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan ketidakseragaman medan dengan kebutuhan desain tokamak/stellarator (Bab 12A). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira drift ∇B bersifat bebas tanda muatan seperti drift E×B.</p>

  </details>

  <details>
  <summary><h3>D. Momen magnetik μ dan prinsip cermin magnetik (magnetic mirror)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji momen magnetik μ dan prinsip cermin magnetik (magnetic mirror) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kekekalan invariansi adiabatik pertama μ = ½mv_perp²/B serta bagaimana partikel dipantulkan kembali oleh penyempitan garis medan magnet.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menunjukkan kekekalan invariansi adiabatik pertama μ = ½mv_perp²/B serta bagaimana partikel dipantulkan kembali oleh penyempitan garis medan magnet.</li>

    <li>Konsep dan besaran kunci: Momen magnetik μ (J/T); rasio cermin R_m = B_max / B_min; kerucut lolos (loss cone) sin²θ_m = 1 / R_m..</li>

    <li>Metode analisis dan verifikasi: Hitung sudut pitch kritis θ_m dari rasio medan maksimum terhadap minimum.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Momen magnetik μ (J/T); rasio cermin R_m = B_max / B_min; kerucut lolos (loss cone) sin²θ_m = 1 / R_m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sudut pitch kritis θ_m dari rasio medan maksimum terhadap minimum; partikel dengan sudut θ &gt; θ_m terpantul terperangkap, sedangkan yang lebih kecil lolos keluar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sabuk radiasi Van Allen bumi dengan rasio medan kutub–ekuator R_m = 20, partikel bermuatan dengan sudut datang lebih dari arcsin(1/√20) ≈ 12,9° akan memantul bolak-balik di antara dua belahan bumi. Latihan: hitung fraksi sudut lolos bila R_m diperbesar ke 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Invariansi adiabatik kedua dan ketiga hanya disinggung sekilas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mekanisme perangkap sabuk Van Allen dan aurora pada Bab 11C. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cermin magnetik sanggup menahan 100% partikel tanpa kebocoran kerucut lolos (loss cone).</p>

  </details>

  <details>
  <summary><h3>E. Peran magnetisasi plasma: parameter Hall dan rasio β</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji peran magnetisasi plasma: parameter hall dan rasio β sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi perbandingan tekanan termal plasma terhadap tekanan medan magnet (β) untuk menentukan apakah plasma atau magnet yang mengatur gerak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengkuantifikasi perbandingan tekanan termal plasma terhadap tekanan medan magnet (β) untuk menentukan apakah plasma atau magnet yang mengatur gerak.</li>

    <li>Konsep dan besaran kunci: Beta plasma β = (n k_B T) / (B² / 2μ₀); parameter Hall ω_c·τ; rezim low-β vs high-β..</li>

    <li>Metode analisis dan verifikasi: Hitung β: jika β ≪ 1 (tokamak, korona), medan magnet kaku mengarahkan gerak plasma.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beta plasma β = (n k_B T) / (B² / 2μ₀); parameter Hall ω_c·τ; rezim low-β vs high-β.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung β: jika β ≪ 1 (tokamak, korona), medan magnet kaku mengarahkan gerak plasma; jika β ≫ 1 (angin matahari), aliran plasma menyeret garis medan magnet ikut bergerak (frozen-in field).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Plasma tokamak memiliki tekanan ~10⁵ Pa pada medan 5 T (tekanan magnet ~10⁷ Pa), menghasilkan β ≈ 0,01–0,05 (low-β). Latihan: hitung tekanan medan magnet B = 1 T dalam atmosfer (atm).</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan MHD lengkap dibahas pada bab-bab fisika fusi lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi panduan kunci saat membedah plasma surya serta ruang angkasa Bab 11. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 2 pada penyebut tekanan magnet B²/(2μ₀) dalam satuan SI.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Persamaan Fluida Plasma dan Gambaran Makroskopis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani gerak partikel tunggal ke gambaran fluida makroskopis dua-fluida (elektron dan ion) melalui persamaan kontinuitas dan momentum.</p>

  <details>
  <summary><h3>A. Persamaan kontinuitas dan kekekalan muatan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji persamaan kontinuitas dan kekekalan muatan sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan hubungan perubahan kerapatan partikel lokal terhadap divergensi fluks aliran dan laju sumber/hilang ionisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merumuskan hubungan perubahan kerapatan partikel lokal terhadap divergensi fluks aliran dan laju sumber/hilang ionisasi.</li>

    <li>Konsep dan besaran kunci: ∂n/∂t + ∇·(n·u) = S − L; fluks partikel Γ = n·u; arus J = e(n_i u_i − n_e u_e)..</li>

    <li>Metode analisis dan verifikasi: Gabungkan persamaan kontinuitas elektron dan ion untuk membuktikan persamaan kekekalan muatan listrik ∂ρ_c/∂t + ∇·J = 0.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>∂n/∂t + ∇·(n·u) = S − L; fluks partikel Γ = n·u; arus J = e(n_i u_i − n_e u_e).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan persamaan kontinuitas elektron dan ion untuk membuktikan persamaan kekekalan muatan listrik ∂ρ_c/∂t + ∇·J = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam saluran tabung silinder stasioner (∂/∂t = 0) tanpa ionisasi lokal, fluks partikel total yang melintasi setiap penampang melintang harus tetap konstan. Latihan: turunkan persamaan kontinuitas 1D untuk aliran tunak.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi penuh fungsi distribusi kinetik Vlasov–Boltzmann tidak diturunkan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada bab 3.3 Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kecepatan aliran fluida rata-rata u dengan kecepatan acak termal partikel v_th.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan momentum dua-fluida dan tekanan termal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji persamaan momentum dua-fluida dan tekanan termal sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan keseimbangan gaya Lorentz, gradien tekanan (∇p), serta gaya gesekan tumbukan antar-spesies di dalam fluida elektron dan ion.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menuliskan keseimbangan gaya Lorentz, gradien tekanan (∇p), serta gaya gesekan tumbukan antar-spesies di dalam fluida elektron dan ion.</li>

    <li>Konsep dan besaran kunci: m n [∂u/∂t + (u·∇)u] = q n (E + u×B) − ∇p − m n ν u; hukum keadaan adiabatik/isotermal..</li>

    <li>Metode analisis dan verifikasi: Gunakan persamaan momentum untuk menjelaskan bagaimana perbedaan kerapatan menimbulkan gradien tekanan yang memicu aliran atau arus listrik di dalam plasma.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m n [∂u/∂t + (u·∇)u] = q n (E + u×B) − ∇p − m n ν u; hukum keadaan adiabatik/isotermal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan momentum untuk menjelaskan bagaimana perbedaan kerapatan menimbulkan gradien tekanan yang memicu aliran atau arus listrik di dalam plasma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tidak ada medan listrik dan magnet, elektron yang terdorong gradien tekanan mengalami perlambatan eksponensial akibat tumbukan dengan atom netral dalam waktu karakteristik τ = 1/ν. Latihan: identifikasi arti fisik tiap suku pada persamaan momentum Euler.</p>

  <h4>Batas Cakupan</h4>
  <p>Viskositas anisotropik penuh Braginskii dibahas pada tingkat pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong penurunan drift diamagnetik (Bab 8C) dan gelombang plasma (Buku 26). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku konveksi non-linier (u·∇)u ketika menganalisis gelombang beramplitudo besar.</p>

  </details>

  <details>
  <summary><h3>C. Drift diamagnetik akibat gradien tekanan tegak lurus B</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji drift diamagnetik akibat gradien tekanan tegak lurus b sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan timbulnya arus fluida makroskopis tegak lurus gradien kerapatan dan medan magnet walaupun pusat pemandu partikel tidak bergeser.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan timbulnya arus fluida makroskopis tegak lurus gradien kerapatan dan medan magnet walaupun pusat pemandu partikel tidak bergeser.</li>

    <li>Konsep dan besaran kunci: v_D = −(∇p × B) / (q n B²); arus diamagnetik J_D = (B × ∇p) / B²; pengurangan medan B di dalam plasma..</li>

    <li>Metode analisis dan verifikasi: Amati arah gerak: makin rapat plasma di inti, makin banyak orbit Larmor yang melintas dari sisi dalam sehingga menimbulkan aliran arus melingkar yang sedikit melemahkan medan magnet luar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_D = −(∇p × B) / (q n B²); arus diamagnetik J_D = (B × ∇p) / B²; pengurangan medan B di dalam plasma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati arah gerak: makin rapat plasma di inti, makin banyak orbit Larmor yang melintas dari sisi dalam sehingga menimbulkan aliran arus melingkar yang sedikit melemahkan medan magnet luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tepi plasma silinder dengan gradien kerapatan ke dalam, elektron dan ion menghasilkan arus diamagnetik berlawanan yang bersama-sama memperkuat sifat tolak-magnet (diamagnetisme). Latihan: mengapa drift diamagnetik tidak tampak pada analisis partikel tunggal?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi suhu gradien ∇T disertakan pada analisis lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7A dengan keseimbangan tekanan magnet pada Bab 7E. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua arus tegak lurus medan magnet disebabkan oleh perpindahan pusat pemandu partikel.</p>

  </details>

  <details>
  <summary><h3>D. Difusi bebas, koefisien difusi, dan difusi ambipolar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji difusi bebas, koefisien difusi, dan difusi ambipolar sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa elektron yang bergerak jauh lebih cepat tidak melarikan diri duluan saat plasma berdifusi keluar, melainkan menarik ion ikut bersama melalui medan E ambipolar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan mengapa elektron yang bergerak jauh lebih cepat tidak melarikan diri duluan saat plasma berdifusi keluar, melainkan menarik ion ikut bersama melalui medan E ambipolar.</li>

    <li>Konsep dan besaran kunci: Koefisien difusi D = k_B T / (mν); mobilitas μ = |q|/(mν); koefisien ambipolar D_a ≈ D_i(1 + T_e/T_i)..</li>

    <li>Metode analisis dan verifikasi: Hitung D_a dari kesetaraan fluks Γ_e = Γ_i: akibat tarikan medan listrik ambipolar, elektron melambat sementara ion dipercepat hingga keduanya keluar bersamaan dengan laju kira-kira dua kali laju difusi ion bebas (bila T_e = T_i).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien difusi D = k_B T / (mν); mobilitas μ = |q|/(mν); koefisien ambipolar D_a ≈ D_i(1 + T_e/T_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung D_a dari kesetaraan fluks Γ_e = Γ_i: akibat tarikan medan listrik ambipolar, elektron melambat sementara ion dipercepat hingga keduanya keluar bersamaan dengan laju kira-kira dua kali laju difusi ion bebas (bila T_e = T_i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma dingin dengan T_e = 10·T_i, elektron panas menyeret ion keluar dengan laju efektif sekitar 11× lebih cepat daripada difusi ion murni tanpa medan ambipolar. Latihan: turunkan hubungan D_a untuk kasus T_e ≫ T_i.</p>

  <h4>Batas Cakupan</h4>
  <p>Difusi anomali turbulen Bohm di medan magnet dibahas di bab-bab fusi lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kecepatan termal Bab 6A dengan transpor partikel keluar tabung lucutan. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kehilangan partikel plasma dengan memakai koefisien difusi elektron bebas D_e yang melanggar kuasi-netralitas.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar Magnetohidrodinamika (MHD) satu-fluida</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji pengantar magnetohidrodinamika (mhd) satu-fluida sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan fluida elektron dan ion menjadi satu cairan konduktif tunggal bermassa rapat ρ_m yang terikat pada medan magnet (frozen-in flux).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menggabungkan fluida elektron dan ion menjadi satu cairan konduktif tunggal bermassa rapat ρ_m yang terikat pada medan magnet (frozen-in flux).</li>

    <li>Konsep dan besaran kunci: Rapat massa ρ_m ≈ n M_i; arus total J; persamaan gaya keseimbangan J×B = ∇p.</li>

    <li>Metode analisis dan verifikasi: Gunakan model MHD untuk mempelajari perilaku skala besar matahari, badai magnetosfer, dan kestabilan makroskopis pengurungan tokamak.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rapat massa ρ_m ≈ n M_i; arus total J; persamaan gaya keseimbangan J×B = ∇p; hukum Ohm ideal E + v×B = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model MHD untuk mempelajari perilaku skala besar matahari, badai magnetosfer, dan kestabilan makroskopis pengurungan tokamak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondisi kesetimbangan statis (J×B = ∇p), garis medan magnet dan garis arus listrik selalu terletak di atas permukaan tekanan konstan (magnetic flux surfaces). Latihan: sebutkan dua asumsi utama penyederhanaan dari dua-fluida menuju MHD ideal.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori ketidakstabilan MHD (kink, sausage, ballooning) diulas penuh pada buku fisika fusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menjadi jembatan bagi pemahaman plasma ruang angkasa Bab 11. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan MHD ideal untuk menjelaskan fenomena frekuensi sangat tinggi atau efek rekoneksi magnetik resistif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Lucutan Gas Laboratorium dan Pembentukan Plasma Buatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik praktis menyalakan dan memelihara plasma di laboratorium: lucutan DC glow, busur termal (arc), serta plasma frekuensi radio (RF/ICP/CCP).</p>

  <details>
  <summary><h3>A. Profil ruang lucutan DC glow discharge (tabung neon)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji profil ruang lucutan dc glow discharge (tabung neon) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan struktur terang-gelap karakteristik di antara katoda dan anoda: ruang gelap Crookes, cahaya negatif, ruang gelap Faraday, dan kolom positif.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memetakan struktur terang-gelap karakteristik di antara katoda dan anoda: ruang gelap Crookes, cahaya negatif, ruang gelap Faraday, dan kolom positif.</li>

    <li>Konsep dan besaran kunci: Katoda/anoda; negative glow; positive column.</li>

    <li>Metode analisis dan verifikasi: Identifikasi fungsi tiap daerah: di dekat katoda terjadi percepatan elektron primer penyebab ionisasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Katoda/anoda; negative glow; positive column; jatuh tegangan katoda; tekanan kerja tipikal 10–1000 Pa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi fungsi tiap daerah: di dekat katoda terjadi percepatan elektron primer penyebab ionisasi; kolom positif bertindak sebagai jembatan plasma kuasi-netral yang memancarkan cahaya neon.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lampu neon tanda toko bekerja pada rezim glow discharge berarus miliampere dan tegangan ratusan hingga ribuan volt, menghasilkan cahaya merah-oranye khas dari eksitasi atom Neon. Latihan: sebutkan perbedaan peran negative glow vs positive column.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail transisi emisi spektrum atom dibahas pada Fisika Atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hukum Paschen (Buku 24) dengan plasma laboratorium dingin (Bab 1B). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuh tegangan tinggi glow discharge dengan asumsi arus selalu aman seperti senter baterai.</p>

  </details>

  <details>
  <summary><h3>B. Transisi dari glow discharge ke arc discharge (busur termal)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji transisi dari glow discharge ke arc discharge (busur termal) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kenaikan arus melewati batas memicu pemanasan katoda, emisi termionik massal, penurunan tegangan, dan transisi menuju plasma termal berdensitas tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bagaimana kenaikan arus melewati batas memicu pemanasan katoda, emisi termionik massal, penurunan tegangan, dan transisi menuju plasma termal berdensitas tinggi.</li>

    <li>Konsep dan besaran kunci: Emisi termionik katoda; karakter resistansi negatif V-I; suhu inti busur (6.000–30.000 K).</li>

    <li>Metode analisis dan verifikasi: Gunakan kurva karakteristik tegangan terhadap arus (V-I): glow discharge membutuhkan tegangan tinggi pada arus rendah, sedangkan arc beroperasi pada tegangan rendah (20–50 V) namun arus puluhan–ratusan ampere.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Emisi termionik katoda; karakter resistansi negatif V-I; suhu inti busur (6.000–30.000 K); aplikasi las &amp; pemotong plasma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kurva karakteristik tegangan terhadap arus (V-I): glow discharge membutuhkan tegangan tinggi pada arus rendah, sedangkan arc beroperasi pada tegangan rendah (20–50 V) namun arus puluhan–ratusan ampere.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Obor pemotong plasma industri beroperasi pada rezim arc discharge terkompresi yang mampu memanaskan gas pembawa melebihi 20.000 K untuk memotong pelat baja tebal secara presisi. Latihan: bandingkan T_e dan T_g pada glow vs arc discharge.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasional mekanis pengelasan busur terendam (SAW) berada di Blueprint Buku 44.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan hubungan fisis antara plasma dingin dan plasma termal Bab 1B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sumber daya tegangan konstan tanpa pembatas arus (ballast) langsung ke lucutan gas sehingga arus melonjak liar menjadi busur.</p>

  </details>

  <details>
  <summary><h3>C. Plasma RF: Capacitively Coupled (CCP) vs Inductively Coupled (ICP)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji plasma rf: capacitively coupled (ccp) vs inductively coupled (icp) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua sumber plasma standar industri semikonduktor frekuensi 13,56 MHz tanpa kontak elektroda logam yang mengontaminasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan dua sumber plasma standar industri semikonduktor frekuensi 13,56 MHz tanpa kontak elektroda logam yang mengontaminasi.</li>

    <li>Konsep dan besaran kunci: Frekuensi ISM 13,56 MHz; CCP (dua pelat sejajar, n_e ~10¹⁵–10¹⁶ m⁻³); ICP (koil induksi luar, n_e ~10¹⁷–10¹⁸ m⁻³)..</li>

    <li>Metode analisis dan verifikasi: Pilih CCP ketika membutuhkan tegangan bias tinggi dan kontrol energi ion sederhana.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi ISM 13,56 MHz; CCP (dua pelat sejajar, n_e ~10¹⁵–10¹⁶ m⁻³); ICP (koil induksi luar, n_e ~10¹⁷–10¹⁸ m⁻³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih CCP ketika membutuhkan tegangan bias tinggi dan kontrol energi ion sederhana; pilih ICP ketika membutuhkan rapat plasma sangat tinggi independen dari tegangan bias wafer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pembuat mikroprosesor modern memakai sumber ICP untuk membangkitkan plasma padat bertekanan rendah (1 Pa) guna mengukir parit nano berukuran di bawah 10 nm secara tegak lurus. Latihan: sebutkan satu keunggulan besar sumber RF dibanding DC untuk bahan isolator.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain rangkaian penyesuai impedansi (matching network) RF dibahas pada Teknik Elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong aplikasi sputtering dan etsa semikonduktor pada Bab 12B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fenomena pemuatan kapasitif pada substrat isolator saat mencoba menggunakan lucutan DC murni.</p>

  </details>

  <details>
  <summary><h3>D. Dielectric Barrier Discharge (DBD) pada tekanan atmosfer</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji dielectric barrier discharge (dbd) pada tekanan atmosfer sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan teknik menyalakan plasma dingin non-termal tepat di tekanan udara normal 1 atm tanpa berubah menjadi busur panas menggunakan penghalang isolator.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan teknik menyalakan plasma dingin non-termal tepat di tekanan udara normal 1 atm tanpa berubah menjadi busur panas menggunakan penghalang isolator.</li>

    <li>Konsep dan besaran kunci: Lapisan dielektrik (kaca/kuarsa/keramik); mikro-lucutan (micro-discharges); ozonisasi air &amp; sterilisasi medis..</li>

    <li>Metode analisis dan verifikasi: Beri tegangan AC/pulsa beberapa kV di antara dua elektroda yang terpisah isolator.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan dielektrik (kaca/kuarsa/keramik); mikro-lucutan (micro-discharges); ozonisasi air &amp; sterilisasi medis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tegangan AC/pulsa beberapa kV di antara dua elektroda yang terpisah isolator; muatan yang menempel di isolator otomatis memadamkan mikro-lucutan sebelum sempat memanas menjadi arc.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Generator ozon industri dan perangkat sterilisasi luka plasma dingin (plasma jet medis) bekerja memakai prinsip DBD pada udara ruang 1 atm dengan suhu gas tetap aman disentuh kulit. Latihan: jelaskan fungsi fisis lapisan kaca penghalang pada DBD.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi medis klinis dibahas pada bidang Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi sumber plasma laboratorium dari vakum hingga atmosfer. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan lapisan dielektrik isolator pada tegangan kV atmosfer yang langsung memicu ledakan busur listrik.</p>

  </details>

  <details>
  <summary><h3>E. Microwave plasma (ECR) dan sumber elektron berdensitas tinggi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji microwave plasma (ecr) dan sumber elektron berdensitas tinggi sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan pemanasan resonansi siklotron elektron (ECR) dengan menyamakan frekuensi gelombang mikro (2,45 GHz) terhadap ω_ce dalam medan magnet 87,5 mT.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengenalkan pemanasan resonansi siklotron elektron (ECR) dengan menyamakan frekuensi gelombang mikro (2,45 GHz) terhadap ω_ce dalam medan magnet 87,5 mT.</li>

    <li>Konsep dan besaran kunci: Frekuensi microwave 2,45 GHz; medan resonansi B = 0,0875 T (875 Gauss); penyerapan energi tanpa elektroda..</li>

    <li>Metode analisis dan verifikasi: Hitung medan magnet resonansi dari ω = eB/m_e → B = 2π·f·m_e/e.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi microwave 2,45 GHz; medan resonansi B = 0,0875 T (875 Gauss); penyerapan energi tanpa elektroda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung medan magnet resonansi dari ω = eB/m_e → B = 2π·f·m_e/e; elektron berputar serentak menyerap energi gelombang mikro secara sangat efisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada f = 2,45 GHz, nilai medan magnet resonansi adalah B = (2π × 2,45×10⁹ × 9,11×10⁻³¹) / 1,602×10⁻¹⁹ = 0,0875 T, dipakai luas untuk deposisi film berlian sintetis (CVD). Latihan: hitung medan B resonansi bila digunakan frekuensi 5,8 GHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Pandu gelombang transmisi microwave berdaya tinggi dibahas di rumpun Gelombang EM.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan frekuensi siklotron Bab 7A dengan pembangkitan plasma modern. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan sumber ECR pada tekanan gas terlalu tinggi sehingga tumbukan merusak kondisi resonansi elektron.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Plasma di Alam Semesta: Bintang, Angin Matahari, dan Aurora</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dominasi plasma (&gt; 99% materi barionik terlihat) di alam: fotosfer dan korona bintang, angin matahari, magnetosfer, ionosfer, dan petir.</p>

  <details>
  <summary><h3>A. Matahari: inti fusi, fotosfer, dan paradoks panas korona</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji matahari: inti fusi, fotosfer, dan paradoks panas korona sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan parameter plasma ekstrem di tiga zona matahari: inti padat fusi (15 juta K), fotosfer padat (5800 K), dan korona renggang (&gt; 1 juta K).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan parameter plasma ekstrem di tiga zona matahari: inti padat fusi (15 juta K), fotosfer padat (5800 K), dan korona renggang (&gt; 1 juta K).</li>

    <li>Konsep dan besaran kunci: T_inti ≈ 1,3 keV, n_e ≈ 10³² m⁻³; T_korona ≈ 100–200 eV, n_e ≈ 10¹⁴ m⁻³; loop magnetik dan flare..</li>

    <li>Metode analisis dan verifikasi: Bandingkan nilai panjang Debye dan β plasma di permukaan fotosfer (high-β) versus korona atas (low-β, dikuasai garis medan magnet).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_inti ≈ 1,3 keV, n_e ≈ 10³² m⁻³; T_korona ≈ 100–200 eV, n_e ≈ 10¹⁴ m⁻³; loop magnetik dan flare.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai panjang Debye dan β plasma di permukaan fotosfer (high-β) versus korona atas (low-β, dikuasai garis medan magnet).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prominensa dan suar matahari (solar flare) melepaskan energi magnetik tersimpan melalui rekoneksi magnetik sebesar miliaran megaton TNT dalam hitungan menit. Latihan: sebutkan ciri pembeda antara fotosfer dan korona matahari.</p>

  <h4>Batas Cakupan</h4>
  <p>Model reaksi proton–proton fusi nuklir bintang dibahas mendalam pada Astrofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan peta skala plasma (Bab 1D) dan parameter β (Bab 7E). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suhu korona matahari lebih dingin dibanding fotosfernya karena jaraknya lebih jauh dari inti.</p>

  </details>

  <details>
  <summary><h3>B. Angin matahari, heliosfer, dan interaksi dengan Bumi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji angin matahari, heliosfer, dan interaksi dengan bumi sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan aliran supersonik plasma hidrogen-helium yang berembus kontinu dari korona matahari membawa medan magnet antarplanet (IMF) ke seluruh tata surya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan aliran supersonik plasma hidrogen-helium yang berembus kontinu dari korona matahari membawa medan magnet antarplanet (IMF) ke seluruh tata surya.</li>

    <li>Konsep dan besaran kunci: Kecepatan angin matahari (~300–800 km/s); kerapatan di orbit bumi (~5–10 cm⁻³); bow shock dan magnetopause..</li>

    <li>Metode analisis dan verifikasi: Hitung tekanan dinamis angin matahari (ρ_m v²) terhadap tekanan magnet dipol bumi (B²/2μ₀) untuk memperkirakan jarak batas magnetopause di sekitar 10 jari-jari bumi (10 R_E).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan angin matahari (~300–800 km/s); kerapatan di orbit bumi (~5–10 cm⁻³); bow shock dan magnetopause.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tekanan dinamis angin matahari (ρ_m v²) terhadap tekanan magnet dipol bumi (B²/2μ₀) untuk memperkirakan jarak batas magnetopause di sekitar 10 jari-jari bumi (10 R_E).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada badai geomagnetik besar (Coronal Mass Ejection / CME), lonjakan kerapatan dan kecepatan angin matahari menekan magnetopause mendekati orbit satelit geostasioner (6,6 R_E). Latihan: hitung perkiraan waktu tempuh CME berkecepatan 1000 km/s dari Matahari ke Bumi (1 AU = 1,5×10⁸ km).</p>

  <h4>Batas Cakupan</h4>
  <p>Dinamika badai geomagnetik terhadap jaringan listrik dibahas di bidang 04 KELISTRIKAN.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan konsep frozen-in MHD (Bab 8E) pada skala antarplanet. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang antarplanet benar-benar kosong hampa tanpa partikel bermuatan atau medan magnet.</p>

  </details>

  <details>
  <summary><h3>C. Sabuk radiasi Van Allen dan fisika cahaya aurora</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji sabuk radiasi van allen dan fisika cahaya aurora sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan perangkap cermin magnetik (Bab 7D) dengan tumbukan elektron energetik ke atom oksigen dan nitrogen di atmosfer atas kutub yang menyala sebagai aurora.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghubungkan perangkap cermin magnetik (Bab 7D) dengan tumbukan elektron energetik ke atom oksigen dan nitrogen di atmosfer atas kutub yang menyala sebagai aurora.</li>

    <li>Konsep dan besaran kunci: Sabuk dalam (proton) &amp; luar (elektron); emisi hijau O (557,7 nm); merah O (630 nm).</li>

    <li>Metode analisis dan verifikasi: Telusuri lintasan partikel bermuatan masuk melalui daerah kutub tempat garis medan magnet bumi mengerucut masuk ke kerucut lolos atmosfer.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sabuk dalam (proton) &amp; luar (elektron); emisi hijau O (557,7 nm); merah O (630 nm); ungu/biru N₂⁺; ketinggian 100–300 km.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri lintasan partikel bermuatan masuk melalui daerah kutub tempat garis medan magnet bumi mengerucut masuk ke kerucut lolos atmosfer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Warna hijau zamrud yang paling umum pada aurora borealis maupun australis dipancarkan oleh atom oksigen tereksitasi pada ketinggian ~100–150 km. Latihan: mengapa aurora jarang terlihat di daerah khatulistiwa?</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia transisi kuantum terlarang oksigen dibahas pada Fisika Atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan mekanisme magnetic mirror Bab 7D dengan emisi spektrum plasma nyata. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cahaya aurora disebabkan oleh gesekan es atau pantulan es di kutub bumi.</p>

  </details>

  <details>
  <summary><h3>D. Ionosfer bumi dan lapisan pemantul gelombang radio</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji ionosfer bumi dan lapisan pemantul gelombang radio sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan struktur vertikal lapisan D, E, dan F ionosfer yang dikendalikan oleh keseimbangan foto-ionisasi UV matahari pada siang hari dan rekombinasi pada malam hari.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan struktur vertikal lapisan D, E, dan F ionosfer yang dikendalikan oleh keseimbangan foto-ionisasi UV matahari pada siang hari dan rekombinasi pada malam hari.</li>

    <li>Konsep dan besaran kunci: Lapisan D (60–90 km, hilang malam); E (90–150 km); F1/F2 (150–400 km, n_e maks. ~10¹² m⁻³).</li>

    <li>Metode analisis dan verifikasi: Hitung frekuensi plasma puncak f_p ≈ 9√n_e[m⁻³] Hz untuk mengetahui batas maksimum frekuensi radio gelombang pendek (HF) yang mampu dipantulkan kembali ke permukaan bumi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan D (60–90 km, hilang malam); E (90–150 km); F1/F2 (150–400 km, n_e maks. ~10¹² m⁻³); frekuensi kritis f_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung frekuensi plasma puncak f_p ≈ 9√n_e[m⁻³] Hz untuk mengetahui batas maksimum frekuensi radio gelombang pendek (HF) yang mampu dipantulkan kembali ke permukaan bumi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan rapat puncak lapisan F2 siang hari n_e = 10¹² m⁻³, frekuensi kritis adalah f_p = 9 MHz; gelombang radio AM/HF di bawah frekuensi itu terpantul melintasi benua, sedangkan sinyal GPS (1,5 GHz) menembus lurus. Latihan: jelaskan mengapa siaran radio AM malam hari sering terdengar lebih jauh.</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi pemantulan indeks bias plasma lengkap dibahas khusus pada Blueprint Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung menuju pembahasan gelombang Langmuir dan radio di Buku 26. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap frekuensi sinyal satelit telekomunikasi/GPS dipantulkan oleh ionosfer seperti radio gelombang pendek.</p>

  </details>

  <details>
  <summary><h3>E. Plasma di Bumi: petir, api ekstrem, dan re-entry pesawat antariksa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji plasma di bumi: petir, api ekstrem, dan re-entry pesawat antariksa sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum contoh plasma berdensitas tinggi alami dan buatan di dalam atmosfer bawah bumi beserta karakteristik suhunya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merangkum contoh plasma berdensitas tinggi alami dan buatan di dalam atmosfer bawah bumi beserta karakteristik suhunya.</li>

    <li>Konsep dan besaran kunci: Kanal petir (~30.000 K, n_e ~10²³ m⁻³); selubung plasma re-entry (~10.000 K); radio blackout..</li>

    <li>Metode analisis dan verifikasi: Analisis mengapa kapsul antariksa yang masuk kembali ke atmosfer mengalami pemutusan komunikasi radio (blackout): selubung udara terionisasi memiliki f_p di atas frekuensi transmisi radio.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kanal petir (~30.000 K, n_e ~10²³ m⁻³); selubung plasma re-entry (~10.000 K); radio blackout.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis mengapa kapsul antariksa yang masuk kembali ke atmosfer mengalami pemutusan komunikasi radio (blackout): selubung udara terionisasi memiliki f_p di atas frekuensi transmisi radio.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat wahana antariksa menembus atmosfer pada kecepatan hipersonik &gt; Mach 20, gelombang kejut mengionisasi udara hingga membentuk lapisan plasma yang memblokir sinyal komunikasi selama beberapa menit. Latihan: bandingkan rapat elektron petir terhadap ionosfer.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembentukan stepped leader dan proteksi petir telah dibahas penuh pada Blueprint Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung kesinambungan isi Buku 24 (Elektrostatika) dan Buku 25 (Plasma). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pemadaman sinyal saat re-entry disebabkan oleh kerusakan mekanis antena akibat panas belaka.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi Plasma Modern: Fusi, Semikonduktor, dan Propulsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tiga pilar teknologi masa depan berbasis plasma: reaktor fusi magnetik, fabrikasi cip nanometer, serta mesin pendorong antariksa.</p>

  <details>
  <summary><h3>A. Pengurungan fusi magnetik: Tokamak, Stellarator, dan kriteria Lawson</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji pengurungan fusi magnetik: tokamak, stellarator, dan kriteria lawson sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kebutuhan menggabungkan plasma deuterium-tritium (D-T) di suhu &gt; 10 keV dengan mengurungnya dalam ruang toroidal agar terhindar dari kontak dinding.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan kebutuhan menggabungkan plasma deuterium-tritium (D-T) di suhu &gt; 10 keV dengan mengurungnya dalam ruang toroidal agar terhindar dari kontak dinding.</li>

    <li>Konsep dan besaran kunci: Kriteria Lawson triple product n·T·τ_E ≥ 3×10²¹ m⁻³·keV·s; tokamak (arus plasma internal); stellarator (koil 3D rumit)..</li>

    <li>Metode analisis dan verifikasi: Hitung perkalian tiga parameter kunci (rapat, suhu, waktu kurungan energi) untuk menilai seberapa dekat sebuah eksperimen fusi dengan titik penyalaan mandiri (ignition).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria Lawson triple product n·T·τ_E ≥ 3×10²¹ m⁻³·keV·s; tokamak (arus plasma internal); stellarator (koil 3D rumit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perkalian tiga parameter kunci (rapat, suhu, waktu kurungan energi) untuk menilai seberapa dekat sebuah eksperimen fusi dengan titik penyalaan mandiri (ignition).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tokamak modern seperti ITER menargetkan n_e ≈ 10²⁰ m⁻³, T ≈ 15 keV, dan waktu kurungan energi τ_E ≈ 3–4 detik guna menghasilkan faktor penguatan daya Q ≥ 10 (500 MW fusi dari 50 MW pemanas). Latihan: bandingkan pendekatan fusi magnetik (MCF) vs fusi inersial laser (ICF).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain superkonduktor Nb₃Sn dan selimut pembiak tritium berada di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan gerak partikel toroidal Bab 7C dan edge plasma Bab 6E. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suhu tinggi saja sudah cukup menghasilkan fusi bersih tanpa memenuhi nilai rapat n dan waktu kurungan τ_E.</p>

  </details>

  <details>
  <summary><h3>B. Pemrosesan plasma untuk industri semikonduktor (etching &amp; deposition)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji pemrosesan plasma untuk industri semikonduktor (etching &amp; deposition) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana ion dipercepat melintasi sheath (Bab 6D) untuk mengukir struktur nanometer tegak lurus (anisotropic RIE) dan menumbuhkan lapisan tipis (PECVD/sputtering).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan bagaimana ion dipercepat melintasi sheath (Bab 6D) untuk mengukir struktur nanometer tegak lurus (anisotropic RIE) dan menumbuhkan lapisan tipis (PECVD/sputtering).</li>

    <li>Konsep dan besaran kunci: Reactive Ion Etching (RIE); sputter deposition; PECVD.</li>

    <li>Metode analisis dan verifikasi: Atur tekanan rendah agar panjang bebas rata-rata (mean free path) ion lebih panjang daripada tebal sheath sehingga ion menumbuk wafer secara lurus tegak tanpa membelok ke samping.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reactive Ion Etching (RIE); sputter deposition; PECVD; penembakan ion vertikal terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur tekanan rendah agar panjang bebas rata-rata (mean free path) ion lebih panjang daripada tebal sheath sehingga ion menumbuk wafer secara lurus tegak tanpa membelok ke samping.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa teknik etsa plasma anisotropik, industri tidak akan mampu memproduksi transistor FinFET dan GAA berlebar di bawah 5 nm pada miliaran ponsel pintar saat ini. Latihan: bedakan etsa kimia basah isotropik dari etsa plasma anisotropik.</p>

  <h4>Batas Cakupan</h4>
  <p>Resep gas kimia fluorokarbon spesifik tiap node cip bersifat rahasia industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung teori sheath Bohm dan hukum Child–Langmuir Bab 6C–6D. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan tekanan gas terlalu tinggi saat RIE sehingga ion bertabrakan di dalam sheath dan mengukir dinding miring.</p>

  </details>

  <details>
  <summary><h3>C. Propulsi antariksa listrik: Ion Thruster dan Hall Effect Thruster</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji propulsi antariksa listrik: ion thruster dan hall effect thruster sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan impuls spesifik (I_sp) sangat tinggi dari percepatan elektrostatis ion xenon/kripton dibanding roket kimia konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan keunggulan impuls spesifik (I_sp) sangat tinggi dari percepatan elektrostatis ion xenon/kripton dibanding roket kimia konvensional.</li>

    <li>Konsep dan besaran kunci: Impuls spesifik I_sp (2000–4000 s vs roket kimia ~300–450 s); drift E×B penahan elektron (Hall); katoda penetral..</li>

    <li>Metode analisis dan verifikasi: Gunakan persamaan roket Tsiolkovsky Δv = I_sp·g₀·ln(m₀/m_f) untuk menghitung penghematan massa bahan bakar luar biasa pada misi satelit orbit geostasioner dan antarplanet.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Impuls spesifik I_sp (2000–4000 s vs roket kimia ~300–450 s); drift E×B penahan elektron (Hall); katoda penetral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan roket Tsiolkovsky Δv = I_sp·g₀·ln(m₀/m_f) untuk menghitung penghematan massa bahan bakar luar biasa pada misi satelit orbit geostasioner dan antarplanet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin Hall thruster berdaya 1,5 kW menghasilkan gaya dorong sangat kecil (~80 mN, setara berat satu koin besar) tetapi bisa menyala nonstop selama ribuan jam dengan efisiensi propelan 5×–10× lebih irit dari roket kimia. Latihan: mengapa katoda penetral wajib ada di luar nosel thruster?</p>

  <h4>Batas Cakupan</h4>
  <p>Desain mekanis tangki gas xenon bertekanan tinggi dibahas di Teknik Penerbangan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan drift E×B (Bab 7B) secara cerdas di teknologi antariksa. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ion thruster dapat dipakai untuk meluncurkan roket langsung dari permukaan bumi (gaya dorongnya jauh lebih kecil daripada berat sendiri).</p>

  </details>

  <details>
  <summary><h3>D. Aplikasi plasma tekanan atmosfer: ozon, medis, dan lingkungan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji aplikasi plasma tekanan atmosfer: ozon, medis, dan lingkungan sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau pemanfaatan plasma dingin DBD untuk membunuh bakteri, dekomposisi polutan udara/air, serta aktivasi permukaan polimer sebelum pengeleman.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meninjau pemanfaatan plasma dingin DBD untuk membunuh bakteri, dekomposisi polutan udara/air, serta aktivasi permukaan polimer sebelum pengeleman.</li>

    <li>Konsep dan besaran kunci: Spesies reaktif oksigen &amp; nitrogen (RONS); sterilisasi suhu ruang; modifikasi hidrofilik permukaan plastik..</li>

    <li>Metode analisis dan verifikasi: Evaluasi waktu paparan dan jarak nosel plasma terhadap objek biologis agar membunuh mikroba tanpa menyebabkan kerusakan termal jaringan sehat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesies reaktif oksigen &amp; nitrogen (RONS); sterilisasi suhu ruang; modifikasi hidrofilik permukaan plastik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi waktu paparan dan jarak nosel plasma terhadap objek biologis agar membunuh mikroba tanpa menyebabkan kerusakan termal jaringan sehat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perlakuan plasma udara selama beberapa detik mampu mengubah permukaan plastik polipropilena hidrofobik menjadi sangat mudah dibasahi tinta atau lem tanpa menggunakan pelarut kimia beracun. Latihan: sebutkan dua keuntungan sterilisasi plasma dibanding autoklaf uap panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji klinis keamanan obat/terapi plasma diatur oleh otoritas kesehatan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi sumber DBD pada Bab 9D. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan efektivitas plasma dingin permukaan dengan kemampuan penetrasi radiasi gamma untuk mensterilkan bagian dalam kotak tebal.</p>

  </details>

  <details>
  <summary><h3>E. Diagnostik plasma optik: spektroskopi emisi dan interferometri</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji diagnostik plasma optik: spektroskopi emisi dan interferometri sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan cara mengukur suhu, rapat elektron, dan komposisi kimia plasma ekstrem tanpa menyentuh menggunakan pancaran cahaya dan gelombang mikro.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengenalkan cara mengukur suhu, rapat elektron, dan komposisi kimia plasma ekstrem tanpa menyentuh menggunakan pancaran cahaya dan gelombang mikro.</li>

    <li>Konsep dan besaran kunci: Optical Emission Spectroscopy (OES); garis Balmer hidrogen; interferometri fase laser/microwave.</li>

    <li>Metode analisis dan verifikasi: Gunakan perbandingan intensitas garis spektrum (line ratio) untuk menaksir T_e dan pergeseran fasa interferometri Δφ ∝ ∫ n_e dl untuk menghitung kerapatan elektron terintegrasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optical Emission Spectroscopy (OES); garis Balmer hidrogen; interferometri fase laser/microwave; hamburan Thomson.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan intensitas garis spektrum (line ratio) untuk menaksir T_e dan pergeseran fasa interferometri Δφ ∝ ∫ n_e dl untuk menghitung kerapatan elektron terintegrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada inti tokamak bersuhu 150 juta Kelvin di mana setiap probe padat akan langsung menguap seketika, hamburan laser Thomson menjadi satu-satunya cara akurat mengukur profil T_e dan n_e. Latihan: bandingkan keunggulan diagnostik non-invasif vs probe Langmuir.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori pelebaran garis spektrum Stark/Doppler diulas pada Spektroskopi Lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan melengkapi pembahasan probe kontak Bab 2D. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan suhu inti plasma hanya dari emisi cahaya pinggir yang tercampur gas dingin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Energetika, Tumbukan Biner, dan Penampang Lintang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendalami mekanisme tumbukan elektron–netral, elektron–ion, dan pertukaran muatan yang mengendalikan laju ionisasi serta hambatan listrik di dalam plasma.</p>

  <details>
  <summary><h3>A. Penampang lintang tumbukan σ dan panjang bebas rata-rata λ_mfp</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji penampang lintang tumbukan σ dan panjang bebas rata-rata λ_mfp sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak rata-rata yang ditempuh partikel sebelum bertumbukan berdasarkan kerapatan target dan luas penampang efektif σ.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung jarak rata-rata yang ditempuh partikel sebelum bertumbukan berdasarkan kerapatan target dan luas penampang efektif σ.</li>

    <li>Konsep dan besaran kunci: σ (m²); λ_mfp = 1 / (n_t · σ); laju tumbukan ν = n_t · σ · v.</li>

    <li>Metode analisis dan verifikasi: Hitung λ_mfp untuk gas argon tekanan 1 Pa dan 100 Pa.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ (m²); λ_mfp = 1 / (n_t · σ); laju tumbukan ν = n_t · σ · v; ketergantungan energi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung λ_mfp untuk gas argon tekanan 1 Pa dan 100 Pa; bandingkan terhadap ukuran tabung reaktor untuk menentukan apakah aliran bersifat kolisional atau bebas-tumbukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tekanan 1 Pa (n_n ≈ 2,4×10²⁰ m⁻³) dengan σ ≈ 10⁻¹⁹ m², panjang bebas rata-rata elektron sekitar λ_mfp ≈ 4,2 cm—sebanding dengan tebal ruang plasma mini. Latihan: hitung λ_mfp pada 100 Pa.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mekanika kuantum pergeseran fasa hamburan parsial tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong pemodelan kriteria tumbukan ω_p·τ (Bab 1A) sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ukuran penampang tumbukan σ selalu konstan sama dengan luas lingkaran atom keras di semua energi elektron.</p>

  </details>

  <details>
  <summary><h3>B. Tumbukan elastis vs inelastis (eksitasi dan ionisasi)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji tumbukan elastis vs inelastis (eksitasi dan ionisasi) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tumbukan yang hanya mengubah arah momentum dari tumbukan yang menyerap energi kinetik elektron untuk mengeksitasi atau melepaskan elektron terikat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan tumbukan yang hanya mengubah arah momentum dari tumbukan yang menyerap energi kinetik elektron untuk mengeksitasi atau melepaskan elektron terikat.</li>

    <li>Konsep dan besaran kunci: Fraksi transfer energi elastis (2 m_e/M_i); ambang eksitasi; ambang ionisasi.</li>

    <li>Metode analisis dan verifikasi: Evaluasi mengapa elektron sangat tidak efisien mendinginkan dirinya lewat tumbukan elastis dengan atom berat (kehilangan energi hanya ~10⁻⁴ per tumbukan), sehingga energi utama dilepas lewat eksitasi cahaya.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi transfer energi elastis (2 m_e/M_i); ambang eksitasi; ambang ionisasi; emisi cahaya lucutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi mengapa elektron sangat tidak efisien mendinginkan dirinya lewat tumbukan elastis dengan atom berat (kehilangan energi hanya ~10⁻⁴ per tumbukan), sehingga energi utama dilepas lewat eksitasi cahaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam plasma Argon (M_i/m_e ≈ 73.000), satu elektron hanya memindahkan ~0,003% energinya per tumbukan elastis—penyebab utama mengapa T_e tetap jauh melampaui T_gas. Latihan: hitung rasio transfer energi untuk Helium.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar lengkap tabel tingkat energi atomik merujuk pangkalan data NIST.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara mikroskopis sifat non-ekuilibrium T_e ≫ T_g pada Bab 1B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tumbukan elastis elektron–gas segera menyamakan suhu elektron dengan suhu ruang.</p>

  </details>

  <details>
  <summary><h3>C. Tumbukan pertukaran muatan (charge exchange) pada ion cepat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji tumbukan pertukaran muatan (charge exchange) pada ion cepat sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana ion cepat bertabrakan dengan atom netral lambat dan saling menukar satu elektron sehingga menghasilkan atom netral cepat dan ion lambat baru.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan bagaimana ion cepat bertabrakan dengan atom netral lambat dan saling menukar satu elektron sehingga menghasilkan atom netral cepat dan ion lambat baru.</li>

    <li>Konsep dan besaran kunci: Resonant charge exchange; hilangnya momentum ion terarah; pemanasan dinding dan kehilangan energi netral..</li>

    <li>Metode analisis dan verifikasi: Identifikasi dampak charge exchange pada akselerator ion dan zona edge tokamak: partikel netral yang terbentuk bebas menembus medan magnet dan keluar membawa energi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resonant charge exchange; hilangnya momentum ion terarah; pemanasan dinding dan kehilangan energi netral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi dampak charge exchange pada akselerator ion dan zona edge tokamak: partikel netral yang terbentuk bebas menembus medan magnet dan keluar membawa energi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam mesin Ion Thruster atau edge plasma tokamak, proses pertukaran muatan menjadi jalur utama pendinginan ion energetik menjadi atom netral yang lepas. Latihan: jelaskan perbedaan efek medan magnet sebelum dan sesudah charge exchange.</p>

  <h4>Batas Cakupan</h4>
  <p>Tumbukan fusi nuklir D–T tidak dikelompokkan sebagai charge exchange.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan edge plasma Bab 6E. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ion bermuatan positif selalu terpantul utuh oleh medan magnet tanpa risiko kehilangan muatan.</p>

  </details>

  <details>
  <summary><h3>D. Tumbukan Coulomb jarak jauh dan waktu perlambatan elektron</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji tumbukan coulomb jarak jauh dan waktu perlambatan elektron sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana gaya listrik 1/r² menyebabkan partikel bermuatan saling membelokkan lintasan pada jarak jauh hingga batas panjang Debye.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis bagaimana gaya listrik 1/r² menyebabkan partikel bermuatan saling membelokkan lintasan pada jarak jauh hingga batas panjang Debye.</li>

    <li>Konsep dan besaran kunci: Parameter tumbukan b; waktu perlambatan τ_ei; frekuensi ν_ei ∝ n_e·Z²·ln Λ / T_e^(3/2)..</li>

    <li>Metode analisis dan verifikasi: Gunakan rumus ν_ei untuk membuktikan bahwa elektron berkecepatan tinggi (runaway electrons) mengalami gesekan Coulomb makin kecil sehingga dapat terus berakselerasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter tumbukan b; waktu perlambatan τ_ei; frekuensi ν_ei ∝ n_e·Z²·ln Λ / T_e^(3/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus ν_ei untuk membuktikan bahwa elektron berkecepatan tinggi (runaway electrons) mengalami gesekan Coulomb makin kecil sehingga dapat terus berakselerasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fenomena runaway electron pada tokamak terjadi ketika medan listrik toroidal melampaui ambang kritis Dreicer sehingga elektron cepat lepas kendali hingga energi MeV. Latihan: jelaskan mengapa laju tumbukan Coulomb turun tajam seiring kenaikan T_e.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan Fokker–Planck penuh diulas di teori kinetik plasma lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman resistivitas Spitzer Bab 4D menurut Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai laju tumbukan konstan tanpa memasukkan faktor ketergantungan suhu T_e^(−3/2).</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan laju reaksi terintegrasi (rate coefficient K)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji perhitungan laju reaksi terintegrasi (rate coefficient k) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan koefisien laju reaksi ⟨σv⟩ dengan merata-ratakan perkalian penampang lintang dan kecepatan terhadap distribusi Maxwellian.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merumuskan koefisien laju reaksi ⟨σv⟩ dengan merata-ratakan perkalian penampang lintang dan kecepatan terhadap distribusi Maxwellian.</li>

    <li>Konsep dan besaran kunci: Laju reaksi R = n_e·n_n·⟨σv⟩ (m⁻³/s); ambang energi efektif; aproksimasi Arrhenius..</li>

    <li>Metode analisis dan verifikasi: Pahami bahwa walaupun suhu rata-rata T_e di bawah energi ionisasi, integrasi terhadap ekor distribusi energi tinggi tetap menghasilkan laju reaksi ionisasi yang menopang plasma.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju reaksi R = n_e·n_n·⟨σv⟩ (m⁻³/s); ambang energi efektif; aproksimasi Arrhenius.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami bahwa walaupun suhu rata-rata T_e di bawah energi ionisasi, integrasi terhadap ekor distribusi energi tinggi tetap menghasilkan laju reaksi ionisasi yang menopang plasma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plasma etsa industri bersuhu 3 eV, laju ionisasi argon bergantung sangat tajam pada fraksi kecil elektron berekor energi di atas 15,8 eV. Latihan: tafsirkan kurva ⟨σv⟩ sebagai fungsi T_e untuk reaksi ionisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi numerik tabel cross-section spesifik merujuk pangkalan data LXCat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab tumbukan dan mengantar ke kesetimbangan daya lucutan gas. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan σ(v_rata) langsung dengan v_rata tanpa melakukan perataan integral distribusi kecepatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Distribusi Kecepatan Maxwellian dan Non-Maxwellian</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bentuk fungsi distribusi kecepatan elektron dan ion di dalam plasma, suhu efektif, serta penyimpangan umum pada plasma bertekanan rendah.</p>

  <details>
  <summary><h3>A. Distribusi kecepatan Maxwell–Boltzmann 1D dan 3D</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji distribusi kecepatan maxwell–boltzmann 1d dan 3d sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kerapatan peluang kecepatan partikel dalam plasma ekuilibrium serta membedakan kecepatan paling mungkin, rata-rata, dan RMS.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung kerapatan peluang kecepatan partikel dalam plasma ekuilibrium serta membedakan kecepatan paling mungkin, rata-rata, dan RMS.</li>

    <li>Konsep dan besaran kunci: f(v) = n(m/2πk_B T)^(3/2) exp(−mv²/2k_B T); v_mp = √(2k_B T/m); v_rms = √(3k_B T/m)..</li>

    <li>Metode analisis dan verifikasi: Gunakan fungsi distribusi 3D untuk menghitung fraksi partikel di atas batas kecepatan tertentu atau fluks partikel acak satu arah Γ = ¼·n·v_avg.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f(v) = n(m/2πk_B T)^(3/2) exp(−mv²/2k_B T); v_mp = √(2k_B T/m); v_rms = √(3k_B T/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fungsi distribusi 3D untuk menghitung fraksi partikel di atas batas kecepatan tertentu atau fluks partikel acak satu arah Γ = ¼·n·v_avg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada T_e = 2 eV, kecepatan rata-rata elektron adalah v_avg = √(8k_B T_e / πm_e) ≈ 9,5×10⁵ m/s (~0,3% kecepatan cahaya!). Latihan: hitung v_mp dan v_rms elektron pada T_e = 1 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi relativistik Maxwell–Jüttner untuk plasma MeV tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan fluks dinding Bab 6A sesuai Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kecepatan termal acak rata-rata 1D (v_avg) dengan akar kecepatan kuadrat rata-rata 3D (v_rms).</p>

  </details>

  <details>
  <summary><h3>B. Ekor berenergi tinggi dan perannya pada ionisasi serta cahaya</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji ekor berenergi tinggi dan perannya pada ionisasi serta cahaya sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa hanya segelintir elektron di bagian ekor kanan kurva Maxwellian (&gt; 10–15 eV) yang bertanggung jawab penuh menyalakan eksitasi cahaya dan ionisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis mengapa hanya segelintir elektron di bagian ekor kanan kurva Maxwellian (&gt; 10–15 eV) yang bertanggung jawab penuh menyalakan eksitasi cahaya dan ionisasi.</li>

    <li>Konsep dan besaran kunci: Probabilitas ekor P(E &gt; E_i); kurva EEPF (Electron Energy Probability Function); eksponensial peluruhan..</li>

    <li>Metode analisis dan verifikasi: Plotkan ln[f(E)/√E] terhadap energi E.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas ekor P(E &gt; E_i); kurva EEPF (Electron Energy Probability Function); eksponensial peluruhan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plotkan ln[f(E)/√E] terhadap energi E; garis lurus menandakan distribusi Maxwellian murni dengan kemiringan −1/(k_B T_e).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu elektron 2 eV dan energi ionisasi 15 eV, fraksi elektron berenergi di atas 15 eV hanya sekitar 10⁻³ namun sudah cukup memelihara nyala plasma secara kontinu. Latihan: prediksi dampak jika bagian ekor terpotong oleh tumbukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode Druyvesteyn untuk pengukuran EEDF dengan probe Langmuir dibahas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan rate coefficient ⟨σv⟩ pada bab sebelumnya. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan plasma tidak bisa berpijar bila suhu T_e lebih rendah dari energi foton cahaya yang dipancarkan.</p>

  </details>

  <details>
  <summary><h3>C. Distribusi Druyvesteyn dan plasma non-Maxwellian</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji distribusi druyvesteyn dan plasma non-maxwellian sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan distribusi Druyvesteyn (ekor meluruh cepat seperti exp(−E²)) yang muncul pada gas bertekanan menengah ketika tumbukan elektron–netral mendominasi tumbukan elektron–elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan distribusi Druyvesteyn (ekor meluruh cepat seperti exp(−E²)) yang muncul pada gas bertekanan menengah ketika tumbukan elektron–netral mendominasi tumbukan elektron–elektron.</li>

    <li>Konsep dan besaran kunci: EEDF Druyvesteyn; deplesi ekor energi tinggi; efek medan listrik DC/RF konstan.</li>

    <li>Metode analisis dan verifikasi: Evaluasi perbandingan laju tumbukan elektron–elektron (ν_ee) terhadap laju kehilangan energi tumbukan elastis/inelastis untuk mengetahui apakah plasma mendekati Maxwellian atau Druyvesteyn.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EEDF Druyvesteyn; deplesi ekor energi tinggi; efek medan listrik DC/RF konstan; suhu efektif T_eff.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi perbandingan laju tumbukan elektron–elektron (ν_ee) terhadap laju kehilangan energi tumbukan elastis/inelastis untuk mengetahui apakah plasma mendekati Maxwellian atau Druyvesteyn.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam reaktor pemrosesan argon berderajat ionisasi sangat rendah, ekor EEDF kerap lebih tipis dibanding Maxwellian murni karena elektron cepat langsung kehilangan energi saat mengeksitasi atom. Latihan: bandingkan dampak Maxwellian vs Druyvesteyn terhadap laju ionisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian persamaan Boltzmann dua-suku (BOLSIG+) dibahas pada literatur komputasi plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kehati-hatian saat memakai asumsi Maxwellian sederhana pada plasma dingin. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menganggap plasma pemrosesan industri mengikuti distribusi Maxwellian sempurna tanpa memverifikasi kurva logaritmik I-V probe.</p>

  </details>

  <details>
  <summary><h3>D. Anisotropi suhu (T_∥ vs T_⊥) dalam medan magnet kuat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji anisotropi suhu (t_∥ vs t_⊥) dalam medan magnet kuat sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana plasma terkurung medan magnet dengan sedikit tumbukan dapat memiliki suhu berbeda di sepanjang garis medan (T_∥) dan tegak lurus medan (T_⊥).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bagaimana plasma terkurung medan magnet dengan sedikit tumbukan dapat memiliki suhu berbeda di sepanjang garis medan (T_∥) dan tegak lurus medan (T_⊥).</li>

    <li>Konsep dan besaran kunci: Bi-Maxwellian distribution; efek pemanasan selektif ECRH/ICRH; ketidakstabilan cermin/selang api (firehose)..</li>

    <li>Metode analisis dan verifikasi: Pisahkan perhitungan energi kinetik menjadi dua komponen ⟨E_∥⟩ = ½k_B T_∥ dan ⟨E_⊥⟩ = k_B T_⊥ ketika menganalisis plasma surya atau ruang angkasa yang hampir bebas tumbukan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bi-Maxwellian distribution; efek pemanasan selektif ECRH/ICRH; ketidakstabilan cermin/selang api (firehose).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan perhitungan energi kinetik menjadi dua komponen ⟨E_∥⟩ = ½k_B T_∥ dan ⟨E_⊥⟩ = k_B T_⊥ ketika menganalisis plasma surya atau ruang angkasa yang hampir bebas tumbukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan wahana antariksa pada angin matahari kerap mencatat T_⊥ &gt; T_∥ di sekitar korona dan T_∥ &gt; T_⊥ dekat orbit bumi akibat pengembangan adiabatik radial. Latihan: hitung perbandingan derajat kebebasan gerak sejajar vs tegak lurus B.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis tensor tekanan Chew-Goldberger-Low berada di tingkat pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan gerak girasi Larmor Bab 7A dengan angin matahari. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu nilai suhu skalar tunggal untuk memprediksi stabilitas gelombang dalam plasma anisotropik.</p>

  </details>

  <details>
  <summary><h3>E. Energi tekanan termal plasma dan persamaan keadaan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji energi tekanan termal plasma dan persamaan keadaan sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan rapat energi kinetik termal terhadap tekanan gas plasma ideal p = n k_B T serta indeks adiabatik γ = (N+2)/N.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghubungkan rapat energi kinetik termal terhadap tekanan gas plasma ideal p = n k_B T serta indeks adiabatik γ = (N+2)/N.</li>

    <li>Konsep dan besaran kunci: Indeks adiabatik γ (5/3 untuk 3D, 2 untuk 2D, 3 untuk 1D); plasma isotermal (γ = 1) untuk elektron cepat..</li>

    <li>Metode analisis dan verifikasi: Pilih indeks γ yang sesuai dimensi kompresi gelombang: γ = 3 untuk osilasi cepat elektrostatis elektron 1D sepanjang garis medan, γ = 5/3 untuk kompresi lambat 3D.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks adiabatik γ (5/3 untuk 3D, 2 untuk 2D, 3 untuk 1D); plasma isotermal (γ = 1) untuk elektron cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih indeks γ yang sesuai dimensi kompresi gelombang: γ = 3 untuk osilasi cepat elektrostatis elektron 1D sepanjang garis medan, γ = 5/3 untuk kompresi lambat 3D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbedaan nilai γ = 3 pada kompresi cepat 1D inilah yang memunculkan faktor angka 3 di dalam relasi dispersi gelombang Langmuir (ω² = ω_pe² + 3k²v_th²) pada Buku 26! Latihan: hitung nilai γ untuk gas diatomik dan bandingkan dengan plasma monoatomik.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi tekanan radiasi foton pada interior bintang sangat panas dibahas di Astrofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan parameter kunci bagi penurunan gelombang Langmuir pada Blueprint Buku 26. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai γ = 5/3 untuk kompresi adiabatik elektron 1D frekuensi tinggi sehingga koefisien termal gelombang Langmuir meleset.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keseimbangan Daya, Radiasi, dan Pendinginan Plasma</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sumber pemanasan plasma (pemanasan Ohmik, RF, berkas netral) serta mekanisme kehilangan energi utama lewat radiasi Bremsstrahlung, siklotron, dan emisi garis.</p>

  <details>
  <summary><h3>A. Pemanasan Ohmik (Joule) dan batas efisiensinya di suhu tinggi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji pemanasan ohmik (joule) dan batas efisiensinya di suhu tinggi sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa pemanasan arus listrik langsung (P_Ω = η_S J²) sangat efektif memanaskan plasma awal namun makin lemah saat suhu melonjak ke tingkat fusi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis mengapa pemanasan arus listrik langsung (P_Ω = η_S J²) sangat efektif memanaskan plasma awal namun makin lemah saat suhu melonjak ke tingkat fusi.</li>

    <li>Konsep dan besaran kunci: Daya Ohmik P_Ω = η_S·J² (W/m³); ketergantungan η_S ∝ T_e^(−3/2); batas suhu Ohmik tokamak (~1–2 keV)..</li>

    <li>Metode analisis dan verifikasi: Substitusikan resistivitas Spitzer ke rumus pemanasan Joule.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya Ohmik P_Ω = η_S·J² (W/m³); ketergantungan η_S ∝ T_e^(−3/2); batas suhu Ohmik tokamak (~1–2 keV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan resistivitas Spitzer ke rumus pemanasan Joule; perhatikan bahwa batas maksimum arus plasma (stabilitas Kruskal–Shafranov) membatasi P_Ω maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memanaskan plasma fusi melewati 2 keV menuju 15 keV, reaktor tokamak tidak dapat mengandalkan pemanasan Ohmik semata dan wajib menambah gelombang mikro (ECRH/ICRH) atau injeksi berkas netral. Latihan: hitung rasio penurunan P_Ω saat T_e naik 10 kali lipat pada arus tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian desain antena pemanas RF tokamak dibahas di rekayasa fusi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan resistivitas Spitzer dari Bab 4D. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cukup menaikkan arus listrik terus-menerus untuk mencapai suhu penyalaan fusi.</p>

  </details>

  <details>
  <summary><h3>B. Radiasi Bremsstrahlung (radiasi pengereman elektron–ion)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji radiasi bremsstrahlung (radiasi pengereman elektron–ion) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kehilangan daya radiasi kontinu akibat percepatan/deselerasi elektron saat melewati medan listrik ion bermuatan Z.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung kehilangan daya radiasi kontinu akibat percepatan/deselerasi elektron saat melewati medan listrik ion bermuatan Z.</li>

    <li>Konsep dan besaran kunci: Daya Bremsstrahlung P_B ∝ n_e n_i Z² √T_e; efek mematikan kotoran nomor atom tinggi (Z_eff)..</li>

    <li>Metode analisis dan verifikasi: Perhatikan ketergantungan kuadrat terhadap muatan ion (Z²): bahkan sedikit pengotor logam berat (mis. tungsten Z = 74) mampu mendinginkan inti plasma fusi secara drastis.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya Bremsstrahlung P_B ∝ n_e n_i Z² √T_e; efek mematikan kotoran nomor atom tinggi (Z_eff).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan ketergantungan kuadrat terhadap muatan ion (Z²): bahkan sedikit pengotor logam berat (mis. tungsten Z = 74) mampu mendinginkan inti plasma fusi secara drastis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu fusi tetap, satu ion besi (Z = 26) memancarkan radiasi Bremsstrahlung hampir 676× lebih kuat dibanding satu ion hidrogen (Z = 1). Latihan: hitung kenaikan radiasi bila 1% kotoran oksigen (Z = 8) masuk ke plasma hidrogen murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi faktor Gaunt kuantum hanya disebut secara konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kebersihan dinding edge plasma Bab 6E dengan keberhasilan fusi. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira radiasi Bremsstrahlung terutama disebabkan oleh ion ringan hidrogen murni dalam plasma bersih.</p>

  </details>

  <details>
  <summary><h3>C. Radiasi garis atom (line radiation) dan rekombinasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji radiasi garis atom (line radiation) dan rekombinasi sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pancaran spektrum diskrit yang muncul dari eksitasi elektron terikat pada plasma berionisasi parsial dan dingin dibanding kontinum Bremsstrahlung.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan pancaran spektrum diskrit yang muncul dari eksitasi elektron terikat pada plasma berionisasi parsial dan dingin dibanding kontinum Bremsstrahlung.</li>

    <li>Konsep dan besaran kunci: Garis spektrum emisi (Balmer H_α 656 nm, Argon biru); pendinginan radiatif pada tepi plasma; efisiensi lampu neon..</li>

    <li>Metode analisis dan verifikasi: Manfaatkan garis emisi optik untuk dua hal berbeda: sebagai sumber cahaya pada lampu/display dan sebagai pendingin terencana (radiative divertor) untuk melindungi dinding fusi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis spektrum emisi (Balmer H_α 656 nm, Argon biru); pendinginan radiatif pada tepi plasma; efisiensi lampu neon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan garis emisi optik untuk dua hal berbeda: sebagai sumber cahaya pada lampu/display dan sebagai pendingin terencana (radiative divertor) untuk melindungi dinding fusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam reaktor fusi, gas pengotor ringan (nitrogen/neon) sengaja disuntikkan sedikit ke zona divertor tepi agar kelebihan energi panas terbuang sebagai radiasi cahaya merata sebelum menghantam pelat tungsten. Latihan: sebutkan warna khas emisi plasma Hidrogen, Neon, dan Argon.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori transisi dipol listrik mekanika kuantum dibahas di Fisika Atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong diagnostik optik OES pada Bab 11E. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan radiasi garis selalu merugikan pada seluruh bagian reaktor plasma.</p>

  </details>

  <details>
  <summary><h3>D. Radiasi siklotron/sinkrotron di dalam medan magnet kuat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji radiasi siklotron/sinkrotron di dalam medan magnet kuat sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan hilangnya energi elektron yang terus berputar melingkar mengelilingi garis medan magnet dengan percepatan sentripetal tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan hilangnya energi elektron yang terus berputar melingkar mengelilingi garis medan magnet dengan percepatan sentripetal tinggi.</li>

    <li>Konsep dan besaran kunci: Daya siklotron P_c ∝ n_e B² T_e; pemantulan dinding logam reaktor; efek dominan di suhu sangat tinggi (&gt; 50 keV)..</li>

    <li>Metode analisis dan verifikasi: Bandingkan nilai P_c terhadap P_B: pada suhu fusi D–T (10–20 keV), Bremsstrahlung mendominasi, tetapi pada bahan bakar fusi alternatif bersuhu ekstrem (D–³He &gt; 50 keV), radiasi siklotron menjadi hambatan besar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya siklotron P_c ∝ n_e B² T_e; pemantulan dinding logam reaktor; efek dominan di suhu sangat tinggi (&gt; 50 keV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai P_c terhadap P_B: pada suhu fusi D–T (10–20 keV), Bremsstrahlung mendominasi, tetapi pada bahan bakar fusi alternatif bersuhu ekstrem (D–³He &gt; 50 keV), radiasi siklotron menjadi hambatan besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dinding reaktor fusi dipoles/dirancang reflektif untuk memantulkan sebagian besar gelombang radiasi siklotron kembali ke plasma guna menekan rugi panas bersih. Latihan: mengapa ion tidak memancarkan radiasi siklotron sebesar elektron pada suhu sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan Liénard–Wiechert relativistik dibahas pada Elektrodinamika Lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan gerak girasi Larmor Bab 7A dengan neraca daya fusi. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ion berat menyumbang radiasi siklotron setara elektron di dalam tokamak.</p>

  </details>

  <details>
  <summary><h3>E. Neraca daya total dan waktu kurungan energi τ_E</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji neraca daya total dan waktu kurungan energi τ_e sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum persamaan kesetimbangan energi global P_in = P_loss = W / τ_E untuk mengukur seberapa baik suatu sistem menahan panas plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merangkum persamaan kesetimbangan energi global P_in = P_loss = W / τ_E untuk mengukur seberapa baik suatu sistem menahan panas plasma.</li>

    <li>Konsep dan besaran kunci: Energi termal tersimpan W = ∫(3/2)(n_e T_e + n_i T_i) dV; waktu kurungan energi τ_E (s); kondisi steady-state..</li>

    <li>Metode analisis dan verifikasi: Hitung τ_E dengan membagi energi termal total plasma terhadap daya pemanas masuk total pada keadaan tunak.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi termal tersimpan W = ∫(3/2)(n_e T_e + n_i T_i) dV; waktu kurungan energi τ_E (s); kondisi steady-state.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung τ_E dengan membagi energi termal total plasma terhadap daya pemanas masuk total pada keadaan tunak; makin panjang τ_E, makin tinggi efisiensi isolasi termal sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada eksperimen fusi JET/ITER, energi termal ratusan megajoule wajib dipertahankan selama beberapa detik (τ_E ≈ 1–4 s) meski suhunya 10× lebih panas daripada inti matahari. Latihan: hitung τ_E untuk plasma berenergi tersimpan 10 MJ dengan rugi daya 5 MW.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum penskalaan empiris τ_E tokamak (IPB98) dibahas di literatur rekayasa fusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab energetika dan langsung menyambung ke kriteria Lawson pada bab aplikasi fusi. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan waktu kurungan energi τ_E dengan waktu kurungan partikel τ_p (keduanya berbeda akibat konduksi panas tanpa perpindahan massa).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Arus Listrik, Konduktivitas, dan Medan Magnet Terinduksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perilaku konduksi listrik plasma baik tanpa medan magnet maupun dalam kondisi anisotropik dengan medan magnet kuat (konduktivitas paralel, Pedersen, dan Hall).</p>

  <details>
  <summary><h3>A. Hukum Ohm sederhana dalam plasma tak termagnetisasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji hukum ohm sederhana dalam plasma tak termagnetisasi sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konduktivitas listrik DC plasma (σ_dc) dari keseimbangan percepatan medan E terhadap perlambatan tumbukan elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung konduktivitas listrik DC plasma (σ_dc) dari keseimbangan percepatan medan E terhadap perlambatan tumbukan elektron.</li>

    <li>Konsep dan besaran kunci: J = σ_dc · E; σ_dc = n_e e² / (m_e ν); mobilitas elektron μ_e = e / (m_e ν)..</li>

    <li>Metode analisis dan verifikasi: Gunakan persamaan gaya gerak stasioner m_e ν u_e = −e E untuk memperoleh J = −e n_e u_e = σ_dc E.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J = σ_dc · E; σ_dc = n_e e² / (m_e ν); mobilitas elektron μ_e = e / (m_e ν).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan gaya gerak stasioner m_e ν u_e = −e E untuk memperoleh J = −e n_e u_e = σ_dc E; perhatikan hubungan terbalik dengan frekuensi tumbukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Plasma ionosfer ketinggian tinggi yang jarang bertumbukan memiliki konduktivitas sejajar medan magnet yang sangat luar biasa besar dibanding udara di permukaan laut. Latihan: hitung σ_dc bila n_e = 10¹⁶ m⁻³ dan ν = 10⁷ s⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek medan bolak-balik (AC conductivity) frekuensi tinggi dibahas pada Blueprint Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan persamaan momentum dua-fluida Bab 8B. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi tumbukan elektron–netral pada plasma berionisasi sangat lemah.</p>

  </details>

  <details>
  <summary><h3>B. Konduktivitas anisotropik: Paralel, Pedersen, dan Hall</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji konduktivitas anisotropik: paralel, pedersen, dan hall sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana medan magnet kuat membatasi gerak elektron melintang garis medan sehingga menciptakan tiga komponen konduktivitas berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan bagaimana medan magnet kuat membatasi gerak elektron melintang garis medan sehingga menciptakan tiga komponen konduktivitas berbeda.</li>

    <li>Konsep dan besaran kunci: σ_∥ (sejajar B, bebas hambatan magnet); σ_P (Pedersen, searah E_⊥); σ_H (Hall, searah E×B)..</li>

    <li>Metode analisis dan verifikasi: Hitung komponen konduktivitas menggunakan parameter Hall ω_ce·τ_e: saat ω_ce·τ_e ≫ 1, arus sejajar jauh lebih mudah mengalir daripada arus melintang medan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_∥ (sejajar B, bebas hambatan magnet); σ_P (Pedersen, searah E_⊥); σ_H (Hall, searah E×B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung komponen konduktivitas menggunakan parameter Hall ω_ce·τ_e: saat ω_ce·τ_e ≫ 1, arus sejajar jauh lebih mudah mengalir daripada arus melintang medan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di lapisan E ionosfer bumi tempat ion sering bertumbukan dengan udara netral sementara elektron terikat berputar pada medan B, arus Hall mengalir sangat kuat membentuk electrojet khatulistiwa dan kutub. Latihan: bandingkan besar relatif σ_∥, σ_P, dan σ_H ketika B → ∞.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail matriks tensor konduktivitas 3×3 dibahas pada Elektrodinamika Lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan drift E×B (Bab 7B) dengan arus listrik atmosfer. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai konduktivitas skalar tunggal untuk memodelkan arus ionosfer yang melintasi garis medan magnet bumi.</p>

  </details>

  <details>
  <summary><h3>C. Arus sepanjang garis medan (Birkeland currents) di magnetosfer</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji arus sepanjang garis medan (birkeland currents) di magnetosfer sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan jalur arus raksasa jutaan ampere yang mengalir bebas sepanjang garis medan magnet bumi menghubungkan magnetosfer dengan lapisan ionosfer kutub.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan jalur arus raksasa jutaan ampere yang mengalir bebas sepanjang garis medan magnet bumi menghubungkan magnetosfer dengan lapisan ionosfer kutub.</li>

    <li>Konsep dan besaran kunci: Field-Aligned Currents (FAC / Birkeland currents); koneksi magnetosfer–ionosfer; pemicu aurora..</li>

    <li>Metode analisis dan verifikasi: Gunakan sifat konduktivitas σ_∥ yang sangat tinggi untuk memahami mengapa garis medan magnet bumi bertindak seperti kabel konduktor raksasa di angkasa.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Field-Aligned Currents (FAC / Birkeland currents); koneksi magnetosfer–ionosfer; pemicu aurora.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat konduktivitas σ_∥ yang sangat tinggi untuk memahami mengapa garis medan magnet bumi bertindak seperti kabel konduktor raksasa di angkasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan satelit mengonfirmasi arus Birkeland membawa jutaan ampere energi listrik dari angin matahari turun langsung ke cincin oval aurora kutub utara dan selatan. Latihan: jelaskan mengapa arus ini hampir tanpa hambatan tegangan jatuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Topologi lengkap badai substorm magnetosfer dibahas di Geofisika Ruang Angkasa.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan sabuk Van Allen dan aurora pada bab alam semesta. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang hampa antara magnetosfer dan ionosfer terisolasi secara elektrik satu sama lain.</p>

  </details>

  <details>
  <summary><h3>D. Efek kulit (skin depth) dalam plasma dan penetrasi medan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji efek kulit (skin depth) dalam plasma dan penetrasi medan sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kedalaman penetrasi gelombang elektromagnetik atau medan RF frekuensi tinggi ke dalam permukaan plasma padat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung kedalaman penetrasi gelombang elektromagnetik atau medan RF frekuensi tinggi ke dalam permukaan plasma padat.</li>

    <li>Konsep dan besaran kunci: Skin depth tanpa tumbukan δ_p = c / ω_pe; frekuensi kerja ω &lt; ω_pe; atenuasi eksponensial E(x) = E_0 e^(−x/δ_p)..</li>

    <li>Metode analisis dan verifikasi: Hitung δ_p dari kerapatan elektron n_e.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skin depth tanpa tumbukan δ_p = c / ω_pe; frekuensi kerja ω &lt; ω_pe; atenuasi eksponensial E(x) = E_0 e^(−x/δ_p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung δ_p dari kerapatan elektron n_e; bila ukuran plasma jauh lebih besar dari δ_p, medan elektromagnetik luar hanya mampu memanaskan kulit tipis di tepi luar plasma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaktor ICP berkerapatan n_e = 10¹⁸ m⁻³ (f_pe ≈ 9 GHz), kedalaman penetrasi kulit δ_p = c / ω_pe ≈ 5,3 mm, sehingga energi RF 13,56 MHz terserap kuat di lapisan pinggir. Latihan: hitung δ_p untuk plasma tokamak n_e = 10²⁰ m⁻³.</p>

  <h4>Batas Cakupan</h4>
  <p>Propagasi gelombang penuh dan indeks bias plasma diulas di Blueprint Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting menuju gelombang dan pemantulan plasma Buku 26. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira skin depth plasma sama dengan skin depth logam konduktor murni yang hanya bergantung pada resistivitas.</p>

  </details>

  <details>
  <summary><h3>E. Teorema Alfvén (frozen-in field) dan rekoneksi magnetik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji teorema alfvén (frozen-in field) dan rekoneksi magnetik sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan garis medan magnet terikat rapat ikut mengalir bersama fluida plasma konduktivitas sangat tinggi, serta kapan garis tersebut putus dan menyambung ulang (rekoneksi).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan kapan garis medan magnet terikat rapat ikut mengalir bersama fluida plasma konduktivitas sangat tinggi, serta kapan garis tersebut putus dan menyambung ulang (rekoneksi).</li>

    <li>Konsep dan besaran kunci: Bilangan Reynolds magnetik R_m = μ₀ σ L v; R_m ≫ 1 (frozen-in); lapis arus tipis.</li>

    <li>Metode analisis dan verifikasi: Hitung bilangan Reynolds magnetik R_m untuk mengevaluasi dominasi konveksi terhadap difusi magnetik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds magnetik R_m = μ₀ σ L v; R_m ≫ 1 (frozen-in); lapis arus tipis; pelepasan energi flare.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bilangan Reynolds magnetik R_m untuk mengevaluasi dominasi konveksi terhadap difusi magnetik; amati bahwa rekoneksi terjadi hanya di lapisan sangat tipis tempat resistivitas kembali berarti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam angin matahari maupun korona, R_m melampaui 10⁸ sehingga garis medan magnet terseret kaku oleh plasma; ketika dua arah medan berlawanan tertekan rapat, rekoneksi magnetik memicu letupan flare dahsyat. Latihan: sebutkan satu dampak rekoneksi magnetik bagi sistem satelit bumi.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan resistif MHD Sweet–Parker dan Petschek dibahas di riset fisika surya.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab konduktivitas dengan konsep paling sentral dalam fisika plasma ruang angkasa. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap garis medan magnet tidak pernah bisa berubah topologinya di dalam plasma panas berkonduktivitas tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Sejarah Penemuan, Evolusi Riset, dan Tantangan Terbuka</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tonggak sejarah kelahiran ilmu fisika plasma dari eksperimen tabung gas Crookes dan istilah Langmuir hingga tantangan rekayasa fusi komersial masa kini.</p>

  <details>
  <summary><h3>A. Penemuan sinar katoda, Crookes, dan penamaan oleh Langmuir (1928)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji penemuan sinar katoda, crookes, dan penamaan oleh langmuir (1928) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri asal-usul konsep &#x27;radiant matter&#x27; oleh William Crookes (1879) hingga penciptaan istilah &#x27;plasma&#x27; oleh Irving Langmuir pada tahun 1928.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menelusuri asal-usul konsep &#x27;radiant matter&#x27; oleh William Crookes (1879) hingga penciptaan istilah &#x27;plasma&#x27; oleh Irving Langmuir pada tahun 1928.</li>

    <li>Konsep dan besaran kunci: Tabung lucutan vakum; radiasi katoda; analogi pembawa muatan seperti plasma darah.</li>

    <li>Metode analisis dan verifikasi: Hubungkan perkembangan eksperimen laboratorium kaca sederhana abad ke-19 dengan lahirnya fisika kuantitatif osilasi elektron kolektif di awal abad ke-20.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabung lucutan vakum; radiasi katoda; analogi pembawa muatan seperti plasma darah; probe elektrostatis pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan perkembangan eksperimen laboratorium kaca sederhana abad ke-19 dengan lahirnya fisika kuantitatif osilasi elektron kolektif di awal abad ke-20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Langmuir menamai zat berpijar di dalam tabung lucutan sebagai &#x27;plasma&#x27; karena kemiripannya dengan cairan plasma darah yang membawa berbagai partikel berbeda (sel darah/elektron/ion) secara seimbang. Latihan: sebutkan dua kontribusi besar Langmuir pada fisika plasma.</p>

  <h4>Batas Cakupan</h4>
  <p>Biografi rinci ilmuwan tidak diulas penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan konteks historis bagi seluruh konsep dasar Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira istilah &#x27;plasma&#x27; dalam fisika memiliki hubungan kimia atau biologis dengan plasma darah manusia.</p>

  </details>

  <details>
  <summary><h3>B. Era perlombaan fusi termonuklir dan lahirnya Tokamak</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji era perlombaan fusi termonuklir dan lahirnya tokamak sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum perjalanan riset fusi magnetik dari konsep pinch dan stellarator (Spitzer, 1951) menuju terobosan tokamak T-3 Soviet (1968) dan proyek internasional ITER.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merangkum perjalanan riset fusi magnetik dari konsep pinch dan stellarator (Spitzer, 1951) menuju terobosan tokamak T-3 Soviet (1968) dan proyek internasional ITER.</li>

    <li>Konsep dan besaran kunci: Konfigurasi Z-pinch; stellarator; tokamak (toroidal chamber with magnetic coils).</li>

    <li>Metode analisis dan verifikasi: Amati peningkatan nilai triple product n·T·τ_E sepanjang dekade: kemajuan pesat terjadi setiap kali ketidakstabilan makroskopis baru dipahami dan dikendalikan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi Z-pinch; stellarator; tokamak (toroidal chamber with magnetic coils); proyek global ITER dan startup fusi swasta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati peningkatan nilai triple product n·T·τ_E sepanjang dekade: kemajuan pesat terjadi setiap kali ketidakstabilan makroskopis baru dipahami dan dikendalikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sejak tahun 1970 hingga 2000, nilai triple product fusi magnetik meningkat lebih dari satu juta kali lipat—laju perkembangan yang sempat melampaui Hukum Moore semikonduktor. Latihan: bandingkan keunggulan historis desain tokamak vs stellarator.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis bisnis dan jadwal komersialisasi startup energi swasta berada di luar cakupan teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan teknis kriteria Lawson pada bab aplikasi. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira riset fusi tidak pernah membuat kemajuan berarti selama lima dekade terakhir.</p>

  </details>

  <details>
  <summary><h3>C. Perkembangan fisika plasma antariksa dan era satelit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji perkembangan fisika plasma antariksa dan era satelit sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas lonjakan pemahaman magnetosfer, angin matahari, dan sabuk Van Allen sejak peluncuran satelit pertama (Explorer 1, 1958) hingga misi Parker Solar Probe.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengulas lonjakan pemahaman magnetosfer, angin matahari, dan sabuk Van Allen sejak peluncuran satelit pertama (Explorer 1, 1958) hingga misi Parker Solar Probe.</li>

    <li>Konsep dan besaran kunci: Penemuan sabuk radiasi Van Allen (1958); bukti langsung angin matahari (Mariner 2, 1962); pengamatan in-situ korona..</li>

    <li>Metode analisis dan verifikasi: Kaitkan setiap lompatan teori fisika plasma ruang angkasa (seperti teori Alfvén dan Parker) dengan data pengukuran langsung dari instrumen luar angkasa.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penemuan sabuk radiasi Van Allen (1958); bukti langsung angin matahari (Mariner 2, 1962); pengamatan in-situ korona.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaitkan setiap lompatan teori fisika plasma ruang angkasa (seperti teori Alfvén dan Parker) dengan data pengukuran langsung dari instrumen luar angkasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Wahana Parker Solar Probe modern melesat masuk langsung ke dalam atmosfer luar korona matahari untuk mengukur gelombang Alfvén dan rekoneksi magnetik secara in-situ. Latihan: sebutkan dua perbedaan antara riset plasma laboratorium vs observasi antariksa.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail misi teknik kedirgantaraan wahana antariksa tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung dengan bab plasma di alam semesta. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap plasma luar angkasa dapat sepenuhnya ditiru dalam tabung laboratorium kecil tanpa efek skala R_m besar.</p>

  </details>

  <details>
  <summary><h3>D. Tantangan ilmiah terbuka: turbulensi, transpor anomali, dan material</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji tantangan ilmiah terbuka: turbulensi, transpor anomali, dan material sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga hambatan terbesar fisika plasma modern: prediksi turbulensi skala mikro, pengelolaan beban panas divertor fusi, dan kestabilan rekoneksi cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengidentifikasi tiga hambatan terbesar fisika plasma modern: prediksi turbulensi skala mikro, pengelolaan beban panas divertor fusi, dan kestabilan rekoneksi cepat.</li>

    <li>Konsep dan besaran kunci: Transpor anomali (jauh melebihi difusi klasik); erosi material dinding; akselerasi sinar kosmik..</li>

    <li>Metode analisis dan verifikasi: Pahami bahwa banyak fenomena plasma modern bersifat sangat non-linier dan membutuhkan superkomputer serta simulasi Particle-in-Cell (PIC).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transpor anomali (jauh melebihi difusi klasik); erosi material dinding; akselerasi sinar kosmik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami bahwa banyak fenomena plasma modern bersifat sangat non-linier dan membutuhkan superkomputer serta simulasi Particle-in-Cell (PIC).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam tokamak, laju kebocoran panas aktual akibat turbulensi elektrostatis skala kecil kerap 10×–100× lebih besar daripada prediksi teori difusi klasik tumbukan biner. Latihan: jelaskan mengapa turbulensi fluida plasma lebih rumit daripada turbulensi udara biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma komputasi paralel superkomputer dibahas di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas model klasik dengan peluang riset kontemporer. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh hukum dasar plasma sudah tuntas dipahami dan tinggal urusan manufaktur saja.</p>

  </details>

  <details>
  <summary><h3>E. Peran fisika plasma dalam transisi energi dan teknologi abad ke-21</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji peran fisika plasma dalam transisi energi dan teknologi abad ke-21 sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai dampak strategis teknologi plasma terhadap chip AI, manufaktur bersih, penjelajahan antariksa dalam, dan potensi listrik bebas karbon.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menilai dampak strategis teknologi plasma terhadap chip AI, manufaktur bersih, penjelajahan antariksa dalam, dan potensi listrik bebas karbon.</li>

    <li>Konsep dan besaran kunci: Semikonduktor nanometer; elektrifikasi propulsi; fusi bersih.</li>

    <li>Metode analisis dan verifikasi: Sintesis seluruh subbab menjadi peta dampak teknologi lintas disiplin yang menghubungkan riset dasar ke produk nyata masyarakat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semikonduktor nanometer; elektrifikasi propulsi; fusi bersih; plasma lingkungan ramah iklim.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sintesis seluruh subbab menjadi peta dampak teknologi lintas disiplin yang menghubungkan riset dasar ke produk nyata masyarakat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa pemahaman fisika plasma presisi (sheath, ICP, EEDF), tidak akan ada komputer canggih yang sanggup memodelkan iklim, obat-obatan, maupun menjalankan kecerdasan buatan hari ini. Latihan: pilih satu aplikasi plasma paling berdampak di Indonesia.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kebijakan ekonomi energi nasional berada di luar cakupan fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab sejarah dan tantangan menuju bab sintesis akhir. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap fisika plasma hanya relevan bagi reaktor fusi raksasa dan jauh dari kehidupan sehari-hari.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Komputasi Plasma Pengantar dan Eksperimen Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar praktis metode simulasi numerik plasma (Particle-in-Cell / fluida) serta perancangan pengamatan eksperimen plasma aman skala kampus.</p>

  <details>
  <summary><h3>A. Pengantar metode simulasi Particle-in-Cell (PIC)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji pengantar metode simulasi particle-in-cell (pic) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan siklus empat langkah utama algoritma PIC untuk melacak jutaan makropartikel bermuatan tanpa menghitung gaya pasangan N².</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan siklus empat langkah utama algoritma PIC untuk melacak jutaan makropartikel bermuatan tanpa menghitung gaya pasangan N².</li>

    <li>Konsep dan besaran kunci: Makropartikel; kisi grid spasial (Δx &lt; λ_D); penempatan muatan ke kisi.</li>

    <li>Metode analisis dan verifikasi: Patuhi syarat kestabilan numerik utama: ukuran sel grid wajib lebih kecil dari panjang Debye (Δx ≤ 0,5–1 λ_D) dan langkah waktu wajib lebih kecil dari periode osilasi plasma (ω_pe·Δt ≤ 0,2).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Makropartikel; kisi grid spasial (Δx &lt; λ_D); penempatan muatan ke kisi; pemecah persamaan Poisson; dorong partikel (Boris pusher).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Patuhi syarat kestabilan numerik utama: ukuran sel grid wajib lebih kecil dari panjang Debye (Δx ≤ 0,5–1 λ_D) dan langkah waktu wajib lebih kecil dari periode osilasi plasma (ω_pe·Δt ≤ 0,2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika simulasi memakai sel grid Δx &gt; 2·λ_D, muncul fenomena pemanasan numerik tak fisis (finite-grid instability) yang membuat suhu plasma naik liar tanpa sumber panas. Latihan: hitung Δt maksimum aman untuk simulasi plasma dengan f_pe = 10 GHz.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi kode paralel GPU/MPI dibahas pada bidang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan parameter fundamental λ_D dan ω_pe dengan aturan kestabilan komputasi. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ukuran langkah waktu Δt terlalu besar demi mempercepat simulasi hingga perhitungan meledak secara numerik.</p>

  </details>

  <details>
  <summary><h3>B. Validasi eksperimen plasma: bola plasma meja dan lampu fluorescent</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji validasi eksperimen plasma: bola plasma meja dan lampu fluorescent sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pengamatan kualitatif dan semi-kuantitatif aman memakai globe plasma komersial dan tabung neon untuk memverifikasi perilaku kolektif dan medan RF.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang pengamatan kualitatif dan semi-kuantitatif aman memakai globe plasma komersial dan tabung neon untuk memverifikasi perilaku kolektif dan medan RF.</li>

    <li>Konsep dan besaran kunci: Globe plasma (DBD frekuensi tinggi); efek jalur kapasitif saat disentuh tangan; penyalaan tabung neon nirkabel di dekat medan..</li>

    <li>Metode analisis dan verifikasi: Uji jarak nyala maksimum tabung neon terpisah dari bola plasma untuk memetakan peluruhan medan listrik AC frekuensi tinggi terhadap jarak.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Globe plasma (DBD frekuensi tinggi); efek jalur kapasitif saat disentuh tangan; penyalaan tabung neon nirkabel di dekat medan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji jarak nyala maksimum tabung neon terpisah dari bola plasma untuk memetakan peluruhan medan listrik AC frekuensi tinggi terhadap jarak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mendekatkan tangan ke permukaan kaca bola plasma menarik seluruh filamen ungu menjadi satu berkas terang akibat berkurangnya impedansi jalur kapasitif menuju bumi melalui tubuh manusia. Latihan: jelaskan mengapa kawat neon tanpa kabel bisa menyala di dekat bola plasma.</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari memodifikasi catu daya tegangan tinggi komersial tanpa pengawasan laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan jembatan visual bagi konsep DBD (Bab 9D) dan plasma dingin (Bab 1B). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap filamen terang di dalam bola plasma sebagai panas terbakar yang identik dengan petir udara terbuka.</p>

  </details>

  <details>
  <summary><h3>C. Analisis spektrum optik sederhana memakai spektrometer genggam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji analisis spektrum optik sederhana memakai spektrometer genggam sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan identifikasi gas pengisi (Argon, Neon, Helium, Hidrogen) dari sidik jari garis emisi cahaya pada tabung lucutan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mempraktikkan identifikasi gas pengisi (Argon, Neon, Helium, Hidrogen) dari sidik jari garis emisi cahaya pada tabung lucutan.</li>

    <li>Konsep dan besaran kunci: Panjang gelombang emisi khas; kisi difraksi; kalibrasi piksel spektrometer.</li>

    <li>Metode analisis dan verifikasi: Arahkan serat spektrometer ke kolom positif tabung lucutan, rekam kurva intensitas terhadap panjang gelombang, lalu cocokkan puncak utama terhadap tabel standar atomik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang emisi khas; kisi difraksi; kalibrasi piksel spektrometer; perbandingan intensitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arahkan serat spektrometer ke kolom positif tabung lucutan, rekam kurva intensitas terhadap panjang gelombang, lalu cocokkan puncak utama terhadap tabel standar atomik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Garis kuat pada 656,3 nm (merah terang H_α) dan 486,1 nm (biru-hijau H_β) langsung mengonfirmasi keberadaan gas hidrogen atomik di dalam tabung lucutan. Latihan: bedakan spektrum kontinu lampu pijar dari spektrum garis tabung neon.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis profil pelebaran Doppler beresolusi tinggi dibahas pada spektroskopi laboratorium lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan pengantar diagnostik optik OES (Bab 11E). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganalisis spektrum cahaya lampu LED putih rumah tangga dengan asumsi sama seperti spektrum emisi plasma gas murni.</p>

  </details>

  <details>
  <summary><h3>D. Panduan keselamatan eksperimen plasma dan tegangan tinggi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji panduan keselamatan eksperimen plasma dan tegangan tinggi sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur kerja aman laboratorium fisika plasma kampus: isolasi tegangan tinggi, deteksi kebocoran ozon/UV, serta bahaya vakum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun prosedur kerja aman laboratorium fisika plasma kampus: isolasi tegangan tinggi, deteksi kebocoran ozon/UV, serta bahaya vakum.</li>

    <li>Konsep dan besaran kunci: Perlindungan kacamata UV (radiasi UV dari Argon/merkuri); ventilasi ozon; pelindung tabung kaca implosi.</li>

    <li>Metode analisis dan verifikasi: Periksa grounding bodi logam sistem vakum, pasang interlock pintu kabinet tegangan tinggi, dan gunakan pelindung mata anti-UV saat mengamati plasma kuarsa terbuka.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perlindungan kacamata UV (radiasi UV dari Argon/merkuri); ventilasi ozon; pelindung tabung kaca implosi; LOTO sumber daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa grounding bodi logam sistem vakum, pasang interlock pintu kabinet tegangan tinggi, dan gunakan pelindung mata anti-UV saat mengamati plasma kuarsa terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Busur plasma terbuka berbahan gas Argon memancarkan radiasi UV-C kuat yang mampu memicu kerusakan kornea mata dalam beberapa menit jika dilihat tanpa kacamata polikarbonat pelindung UV. Latihan: buat checklist keselamatan 5 poin sebelum menyalakan tabung vakum.</p>

  <h4>Batas Cakupan</h4>
  <p>Regulasi keselamatan listrik industri skala pabrik berada di bidang 04 KELISTRIKAN.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perspektif eksperimental yang bertanggung jawab. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengamati plasma busur kuarsa bening tanpa pelindung mata dengan anggapan hanya cahaya tampak yang berbahaya.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi pemodelan sederhana: kalkulator parameter plasma Python</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji integrasi pemodelan sederhana: kalkulator parameter plasma python sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang kerangka skrip komputasi singkat yang menerima input (n_e, T_e, B, M_i) dan langsung menghitung seluruh parameter penting plasma beserta pemeriksaan 3 kriteria.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang kerangka skrip komputasi singkat yang menerima input (n_e, T_e, B, M_i) dan langsung menghitung seluruh parameter penting plasma beserta pemeriksaan 3 kriteria.</li>

    <li>Konsep dan besaran kunci: Input SI (m⁻³, eV, T, u); output λ_D, N_D, f_pe, f_ce, r_L, c_s, β; validasi syarat plasma..</li>

    <li>Metode analisis dan verifikasi: Tulis fungsi modular terpisah untuk tiap besaran, tambahkan uji pengecekan otomatis (assert) terhadap data acuan Chen (2016), lalu gunakan untuk membandingkan 4 lingkungan plasma berbeda.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Input SI (m⁻³, eV, T, u); output λ_D, N_D, f_pe, f_ce, r_L, c_s, β; validasi syarat plasma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis fungsi modular terpisah untuk tiap besaran, tambahkan uji pengecekan otomatis (assert) terhadap data acuan Chen (2016), lalu gunakan untuk membandingkan 4 lingkungan plasma berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah skrip Python 40 baris mampu langsung memverifikasi apakah angka eksperimen baru berada pada rezim plasma ideal, magnetisasi kuat, atau mendekati ambang batas tumbukan. Latihan: sebutkan 3 kasus uji batas (edge case) untuk memverifikasi kode kalkulator plasma.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi MHD 3D skala penuh di luar lingkup bab pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab komputasi dan mendukung latihan sintesis pada bab penutup. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi satuan suhu dari eV ke Joule (×1,602×10⁻¹⁹) saat memprogram rumus di Python.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Persiapan Menuju Gelombang dan Osilasi Plasma (Buku 26)</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh besaran karakteristik fundamental plasma dan menjembatani transisi langsung menuju osilasi muatan serta gelombang Langmuir pada Buku 26.</p>

  <details>
  <summary><h3>A. Ringkasan besaran karakteristik: λ_D, ω_pe, ω_ce, r_L, N_D</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji ringkasan besaran karakteristik: λ_d, ω_pe, ω_ce, r_l, n_d sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan peta terpadu lima skala panjang dan frekuensi inti fisika plasma yang wajib dikuasai sebelum melangkah ke dinamika gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyajikan peta terpadu lima skala panjang dan frekuensi inti fisika plasma yang wajib dikuasai sebelum melangkah ke dinamika gelombang.</li>

    <li>Konsep dan besaran kunci: Skala ruang (r_L, λ_D, L); skala waktu (ω_pe⁻¹, ω_ce⁻¹, τ); parameter tak berdimensi (N_D, β, ω_p·τ)..</li>

    <li>Metode analisis dan verifikasi: Susun lembar rujukan cepat satu halaman berisi rumus eksak SI, rumus praktis dalam eV/Tesla, serta nilai khas untuk 4 contoh plasma nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala ruang (r_L, λ_D, L); skala waktu (ω_pe⁻¹, ω_ce⁻¹, τ); parameter tak berdimensi (N_D, β, ω_p·τ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun lembar rujukan cepat satu halaman berisi rumus eksak SI, rumus praktis dalam eV/Tesla, serta nilai khas untuk 4 contoh plasma nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbandingan teratur membuktikan plasma ionosfer, tokamak, angin matahari, dan reaktor etsa masing-masing beroperasi di sudut berbeda ruang parameter namun tetap mematuhi hukum elektromagnetisme yang sama. Latihan: hitung kelima besaran untuk plasma etsa Ar (n_e = 10¹⁶ m⁻³, T_e = 3 eV, B = 0,01 T).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan derivasi gelombang elektromagnetik kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–11 berdasarkan Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan satuan cm⁻³ (CGS) dan m⁻³ (SI) ketika memakai rumus praktis lintas literatur.</p>

  </details>

  <details>
  <summary><h3>B. Latihan sintesis kuantitatif identifikasi plasma sejati</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji latihan sintesis kuantitatif identifikasi plasma sejati sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kemampuan pembaca menentukan apakah suatu media terionisasi memenuhi ketiga kriteria plasma dan berada di rezim ideal atau non-ideal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguji kemampuan pembaca menentukan apakah suatu media terionisasi memenuhi ketiga kriteria plasma dan berada di rezim ideal atau non-ideal.</li>

    <li>Konsep dan besaran kunci: Checklist 3 kriteria (λ_D ≪ L, N_D ≫ 1, ω_p·τ &gt; 1); evaluasi derajat ionisasi; klasifikasi termal vs non-termal..</li>

    <li>Metode analisis dan verifikasi: Lakukan perhitungan bertahap dari data (n_e, T_e, n_n, L, B) untuk menerbitkan kesimpulan klasifikasi plasma yang terukur.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist 3 kriteria (λ_D ≪ L, N_D ≫ 1, ω_p·τ &gt; 1); evaluasi derajat ionisasi; klasifikasi termal vs non-termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan perhitungan bertahap dari data (n_e, T_e, n_n, L, B) untuk menerbitkan kesimpulan klasifikasi plasma yang terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analisis contoh nyala busur las TIG (n_e ≈ 10²³ m⁻³, T_e ≈ 1,2 eV, L ≈ 5 mm) membuktikan bahwa ketiga syarat terpenuhi kuat sehingga busur las adalah plasma termal kolisional ideal. Latihan: evaluasi air garam dapur bermuatan ion Na⁺/Cl⁻—mengapa bukan plasma?</p>

  <h4>Batas Cakupan</h4>
  <p>Elektrolit cair ionik dibahas di bidang Kimia Fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 1–4 secara menyeluruh. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut larutan garam berair sebagai plasma hanya karena mengandung ion bebas positif dan negatif yang kuasi-netral.</p>

  </details>

  <details>
  <summary><h3>C. Gambaran awal osilasi elektron kolektif (jembatan ke Buku 26)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji gambaran awal osilasi elektron kolektif (jembatan ke buku 26) sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana pergeseran kecil lempeng elektron relatif terhadap ion latar diam menciptakan gaya pemulih harmonik berfrekuensi ω_pe.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menunjukkan bagaimana pergeseran kecil lempeng elektron relatif terhadap ion latar diam menciptakan gaya pemulih harmonik berfrekuensi ω_pe.</li>

    <li>Konsep dan besaran kunci: Pergeseran δx; medan pemulih E = e n_e δx / ε₀; persamaan harmonik d²(δx)/dt² + ω_pe² δx = 0..</li>

    <li>Metode analisis dan verifikasi: Turunkan frekuensi alami osilasi plasma ω_pe = √(n_e e²/ε₀ m_e) dengan memadukan hukum Gauss dan hukum kedua Newton pada satu lempeng elektron.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran δx; medan pemulih E = e n_e δx / ε₀; persamaan harmonik d²(δx)/dt² + ω_pe² δx = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan frekuensi alami osilasi plasma ω_pe = √(n_e e²/ε₀ m_e) dengan memadukan hukum Gauss dan hukum kedua Newton pada satu lempeng elektron.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sifat osilasi frekuensi tinggi ini membuat gelombang EM dengan frekuensi ω &lt; ω_pe terhalang/terpantul keluar (cutoff), menjadi dasar pemantulan sinyal radio oleh ionosfer. Latihan: hitung ω_pe bila kerapatan elektron dilipatgandakan 4×.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek tekanan termal yang mengubah osilasi stasioner menjadi gelombang Langmuir merambat dibahas tuntas pada Blueprint Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung resmi penutup Buku 25 menuju pembuka Buku 26. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi osilasi plasma ω_pe bergantung pada ukuran fisik wadah atau panjang gelombang awal.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa miskonsepsi umum tentang plasma</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji daftar periksa miskonsepsi umum tentang plasma sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan kekeliruan yang sering muncul saat belajar fisika plasma untuk pertama kali.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meluruskan kekeliruan yang sering muncul saat belajar fisika plasma untuk pertama kali.</li>

    <li>Konsep dan besaran kunci: Mitos plasma harus ultra-panas; mitos kuasi-netral berarti E=0; mitos k_B T = E_i untuk ionisasi.</li>

    <li>Metode analisis dan verifikasi: Bandingkan setiap pernyataan mitos dengan bukti rumus dan angka nyata yang telah diverifikasi sepanjang Bab 1–11.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mitos plasma harus ultra-panas; mitos kuasi-netral berarti E=0; mitos k_B T = E_i untuk ionisasi; mitos api lilin = plasma penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan setiap pernyataan mitos dengan bukti rumus dan angka nyata yang telah diverifikasi sepanjang Bab 1–11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memahami bahwa plasma dingin dapat bertahan di suhu kamar gas dan bahwa E tidak selalu nol di plasma kuasi-netral menghemat banyak kesalahan analisis saat masuk ke topik gelombang dan sheath. Latihan: susun 3 pertanyaan konseptual untuk menguji pemahaman diri.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sejarah panjang penemuan istilah plasma oleh Irving Langmuir (1928) secara naratif penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan fondasi konseptual sebelum melompat ke analisis gelombang. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap plasma sebagai &#x27;gas biasa yang sedikit menyala&#x27; dan melupakan sifat kolektif elektromagnetiknya.</p>

  </details>

  <details>
  <summary><h3>E. Peta jalan studi lanjutan: Gelombang, Ketidakstabilan, dan Kinetika</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji peta jalan studi lanjutan: gelombang, ketidakstabilan, dan kinetika sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memandu pembaca memilih urutan buku lanjutan yang tepat: Buku 26 (Osilasi &amp; Gelombang Langmuir), gelombang EM dalam plasma, MHD, hingga teori kinetik Vlasov.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memandu pembaca memilih urutan buku lanjutan yang tepat: Buku 26 (Osilasi &amp; Gelombang Langmuir), gelombang EM dalam plasma, MHD, hingga teori kinetik Vlasov.</li>

    <li>Konsep dan besaran kunci: Pendekatan partikel tunggal → fluida dua spesies → MHD → teori kinetik (Landau damping)..</li>

    <li>Metode analisis dan verifikasi: Petakan pertanyaan fisika mana yang cukup dijawab oleh model fluida sederhana dan mana yang menuntut teori kinetik fungsi distribusi kecepatan f(r,v,t).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan partikel tunggal → fluida dua spesies → MHD → teori kinetik (Landau damping).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan pertanyaan fisika mana yang cukup dijawab oleh model fluida sederhana dan mana yang menuntut teori kinetik fungsi distribusi kecepatan f(r,v,t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Efek peredaman gelombang tanpa tumbukan (Landau damping) tidak dapat ditangkap oleh persamaan fluida sederhana dan membutuhkan pengenalan teori kinetik di buku lanjutan. Latihan: susun rencana belajar 4 minggu melanjutkan ke Blueprint Buku 26.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori kinetik penuh tidak diulas dalam buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian 18 bab (91 subbab) Blueprint Buku 25 berdasarkan Chen (2016/2018). <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke rumus kinetik Vlasov kompleks tanpa menguasai makna fisik panjang Debye dan frekuensi plasma.</p>

  </details>

  <details>
  <summary><h3>F. Daftar periksa verifikasi satuan dan konsistensi rujukan Buku 25</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji daftar periksa verifikasi satuan dan konsistensi rujukan buku 25 sebagai fondasi fisika plasma kuasi-netral dan kolektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh konstanta fisika (ε₀, e, m_e, k_B), konversi 1 eV = 11.605 K, dan persamaan karakteristik konsisten di seluruh 18 bab sebelum produksi naskah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memastikan seluruh konstanta fisika (ε₀, e, m_e, k_B), konversi 1 eV = 11.605 K, dan persamaan karakteristik konsisten di seluruh 18 bab sebelum produksi naskah.</li>

    <li>Konsep dan besaran kunci: Konsistensi SI vs CGS; verifikasi nilai eksak rumus praktis λ_D ≈ 7430√(T_e[eV]/n_e[m⁻³]) dan f_pe ≈ 9√n_e[m⁻³]; rujukan silang Buku 24 &amp; 26..</li>

    <li>Metode analisis dan verifikasi: Lakukan pemeriksaan dimensi (analisis satuan) pada setiap persamaan baru dan pastikan tidak ada pencampuran satuan cm⁻³ ke rumus SI.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi SI vs CGS; verifikasi nilai eksak rumus praktis λ_D ≈ 7430√(T_e[eV]/n_e[m⁻³]) dan f_pe ≈ 9√n_e[m⁻³]; rujukan silang Buku 24 &amp; 26.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan dimensi (analisis satuan) pada setiap persamaan baru dan pastikan tidak ada pencampuran satuan cm⁻³ ke rumus SI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan akhir memastikan konversi suhu eV ke Kelvin, faktor 2μ₀ pada β plasma, serta rumus frekuensi plasma selaras penuh dengan Chen (2016/2018). Latihan: uji dimensi satuan pada rumus panjang Debye λ_D.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata letak dan desain ilustrasi akhir penerbit berada di luar lingkup blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab (91 subbab) Blueprint Buku 25 dengan kesiapan penuh menuju produksi naskah akhir. <strong>Sumber:</strong> Chen (2016/2018), Introduction to Plasma Physics and Controlled Fusion (3rd ed.), Springer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus praktis dari buku teks CGS (cm⁻³) ke naskah SI (m⁻³) tanpa mengonversi faktor 10³ atau 10⁶.</p>

  </details>

</details>

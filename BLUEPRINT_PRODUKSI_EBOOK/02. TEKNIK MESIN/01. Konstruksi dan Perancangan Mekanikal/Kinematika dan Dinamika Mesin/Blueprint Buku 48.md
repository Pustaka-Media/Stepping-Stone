<h1>Empat Batang, Seribu Gerak: Mekanisme Taut dan Metode Instant Center</h1>

<h2>Identitas Buku</h2>

<ul>
  <li><strong>Bidang</strong>: 02. TEKNIK MESIN</li>
  <li><strong>Cabang</strong>: 01. Konstruksi dan Perancangan Mekanikal</li>
  <li><strong>Rumpun</strong>: Kinematika dan Dinamika Mesin</li>
  <li><strong>Nomor Buku</strong>: 48</li>
  <li><strong>Judul Buku</strong>: <em>Empat Batang, Seribu Gerak: Mekanisme Taut dan Metode Instant Center</em></li>
  <li><strong>Jenis Dokumen</strong>: Blueprint Produksi Buku (bukan naskah jadi)</li>
  <li><strong>Target Pembaca</strong>: Mahasiswa Teknik Mesin tingkat dasar-menengah, teknisi perancangan mekanikal, dan praktisi otomasi industri.</li>
  <li><strong>Prasyarat</strong>: Pemahaman dasar trigonometri, vektor planar, serta pengenalan posisi, kecepatan, dan percepatan mekanisme (Buku 47).</li>
  <li><strong>Satuan &amp; Konvensi</strong>: Satuan SI (<code>mm</code>, <code>m</code>, <code>rad/s</code>, <code>rad/s²</code>, <code>m/s</code>, <code>m/s²</code>, <code>N</code>, <code>N·m</code>, dan derajat <code>°</code> untuk sudut geometri mekanisme).</li>
  <li><strong>Struktur</strong>: 20 Bab, 103 Subbab, 103 Brief lengkap (8 label baku berurutan: 7 wajib + 1 opsional).</li>
  <li><strong>Variasi Rumpun</strong>: Buku 47 = 18 Bab | Buku 48 = 20 Bab | Buku 49 = 18 Bab.</li>
</ul>

<h2>Tujuan &amp; Ruang Lingkup Buku</h2>

<p>Buku ini membangun fondasi utuh analisis dan sintesis mekanisme empat batang planar (<em>four-bar linkage</em>) beserta metode pusat sesaat kecepatan (<em>instant center</em> / IC). Pembaca dibimbing mulai dari verifikasi derajat kebebasan (Kutzbach), klasifikasi Hukum Grashof dan inversi rangka, evaluasi sudut transmisi minimum (γ<sub>min</sub>) dan posisi toggle, teorema Kennedy–Aronhold serta peta enam pusat sesaat, sintesis grafis dua hingga tiga kedudukan, hingga studi kasus mekanisme wiper, engsel pintu, suspensi <em>double-wishbone</em>, kemudi Ackermann, dan pengunci <em>toggle</em> industri.</p>
<p>Fokus kendali mutu Teknik Mesin mencakup prinsip rekayasa mekanisme, pemilihan material awal dan toleransi pin/bushing, konsistensi satuan SI, kondisi operasi lingkungan, analisis keselamatan titik jepit (<em>pinch point</em>) beserta pelindung mekanis (<em>guarding</em>), serta penegasan batas antara metode grafis kertas manual dan pemodelan CAD/dinamika mesin lanjutan.</p>

<h2>Daftar Bab Buku 48</h2>

<details>
<summary><h2>Bab 1: Anatomi Rantai Empat Batang dan Derajat Kebebasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur dasar mekanisme empat batang planar sebagai rantai kinematik tertutup yang paling fundamental dalam rekayasa mesin. Pembahasan mencakup identifikasi empat tautan, pasangan kinematik putar, kriteria mobilitas Kutzbach-Grübler, konvensi penomoran dan satuan SI, serta syarat perakitan geometris.</p>
  <details>
  <summary><h3>A. Empat tautan dasar: rangka, engkol, penghubung, dan pengayun</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada empat tautan dasar: rangka, engkol, penghubung, dan pengayun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi mekanis dan notasi standar keempat tautan pada mekanisme empat batang planar.</p>
  <h4>Poin bahasan</h4><p>Rangka tetap (link 1 / ground / frame) sebagai acuan koordinat; tautan masukan/penggerak (link 2 / crank atau input rocker); batang penghubung (link 3 / coupler) yang mengalami gerak planar umum; tautan keluaran (link 4 / rocker atau follower); penamaan panjang L₁, L₂, L₃, L₄ dalam mm atau m.</p>
  <h4>Definisi &amp; notasi</h4><p>Link 1 (d atau L₁): ground; Link 2 (a atau L₂): input; Link 3 (b atau L₃): coupler; Link 4 (c atau L₄): output; sendi putar (revolute joint) O₂, A, B, O₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai dua tumpuan tetap pada sasis sebagai O₂ dan O₄ dengan jarak L₁. 2. Identifikasi tautan terhubung ke aktuator sebagai L₂ (O₂A). 3. Tetapkan batang mengambang antara A dan B sebagai L₃ (coupler). 4. Tetapkan tautan keluaran O₄B sebagai L₄. 5. Ukur seluruh panjang antar-pusat sendi (center-to-center) dalam mm (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme kipas kaca (wiper) memiliki jarak tumpuan L₁ = 240 mm, engkol L₂ = 60 mm, penghubung L₃ = 220 mm, dan pengayun L₄ = 120 mm. Latihan: sketsa dan beri label O₂, A, B, O₄ beserta L₁–L₄ pada engsel kap mobil tipe empat batang.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tautan kaku ideal planar tanpa kelenturan elastis atau kelonggaran bantalan; analisis tegangan dan beban gaya menjadi milik Buku 56.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi notasi untuk seluruh Bab 2–20 dan melanjutkan konsep dasar posisi-kecepatan dari Buku 47 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Mengukur panjang tautan dari ujung terluar pelat logam alih-alih jarak antar-sumbu lubang pin (center-to-center).</p>
  </details>
  <details>
  <summary><h3>B. Sendi putar (revolute), pasangan rendah, dan kelonggaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sendi putar (revolute), pasangan rendah, dan kelonggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat kinematik sendi putar ideal terhadap sambungan nyata ber-pin atau bantalan rol beserta pengaruh toleransi celah.</p>
  <h4>Poin bahasan</h4><p>Definisi pasangan rendah (lower pair / kontak permukaan) vs pasangan tinggi (higher pair); sendi putar 1 DOF (j₁ = 1); pengaruh clearance radial pada pin terhadap backlash dan tumbukan; pemilihan material busing perunggu atau bantalan bola untuk meminimalkan keausan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sendi revolute (R): membatasi 2 translasi planar dan mengizinkan 1 rotasi relatif; celah radial c_r = (D_lubang − d_pin)/2 dalam μm atau mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi setiap sendi pada empat batang merupakan pasangan revolute penuh (1 DOF). 2. Periksa orientasi sumbu pin agar sejajar satu sama lain (menghindari binding). 3. Tetapkan toleransi pasak/lubang (mis. ISO H7/f6 untuk putaran lancar) pada gambar produksi (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sendi O₂ berdiameter nominal 20 mm memakai lubang H7 (20,000–20,021 mm) dan pin f6 (19,967–19,980 mm), menghasilkan celah diametral 0,020–0,054 mm. Latihan: jelaskan dampak kinematik jika salah satu pin mengalami celah 0,5 mm pada putaran 1.200 rpm.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan umur fatik bantalan dan tribologi pelumasan rinci dirujuk ke rumpun Elemen Mesin dan Tribologi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan asumsi sendi ideal sebelum menghitung mobilitas pada Subbab 1.C dan toleransi ketelitian pada Bab 20 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketidaksejajaran sumbu keempat pin yang menyebabkan mekanisme terkunci secara fisik meski hitungan planar menunjukkan M = 1.</p>
  </details>
  <details>
  <summary><h3>C. Derajat kebebasan (DOF) dengan persamaan Kutzbach-Grübler</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada derajat kebebasan (dof) dengan persamaan kutzbach-grübler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mobilitas planar mekanisme empat batang dan mendeteksi kasus struktur kaku atau kendala berlebih (overconstrained).</p>
  <h4>Poin bahasan</h4><p>Rumus mobilitas planar M = 3(n − 1) − 2j₁ − j₂; pembuktian n = 4, j₁ = 4, j₂ = 0 menghasilkan M = 1; perbandingan dengan rangka tiga batang (M = 0, struktur) dan rantai lima batang (M = 2, butuh dua aktuator); kasus pengecualian geometris seperti linkage paralelogram ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>M: derajat kebebasan; n: jumlah tautan termasuk rangka; j₁: jumlah sendi 1-DOF (penuh); j₂: jumlah sendi 2-DOF (setengah/kontak rol-selip).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah total tautan kaku n (pastikan ground dihitung satu kali). 2. Cacah semua sendi 1-DOF (j₁) dan sendi 2-DOF (j₂). 3. Substitusi ke M = 3(n − 1) − 2j₁ − j₂. 4. Konfirmasi apakah ada kendala redundan geometris jika M = 0 tetapi gerak tetap terjadi (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat batang standar (n = 4, j₁ = 4, j₂ = 0) memberi M = 3(3) − 2(4) = 1 (satu masukan menggerakkan seluruh rantai). Rantai 6 batang Watt (n = 6, j₁ = 7, j₂ = 0) memberi M = 3(5) − 14 = 1. Latihan: hitung M untuk mekanisme lima batang berengsel (jawaban: M = 2).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk mekanisme planar; mekanisme spasial memakai rumus Kutzbach 3D dengan konstanta 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat sebelum menganalisis inversi pada Bab 3–4 dan rantai enam batang pada Bab 16 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Menghitung rangka tetap sebagai dua tautan terpisah karena terdapat dua tumpuan O₂ dan O₄ sehingga keliru mendapat n = 5 dan M = 4.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi sudut, sistem koordinat, dan satuan SI</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konvensi sudut, sistem koordinat, dan satuan si.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan sistem sumbu Kartesius kanan, arah sudut positif berlawanan jarum jam (CCW), dan satuan SI konsisten untuk seluruh analisis mekanisme.</p>
  <h4>Poin bahasan</h4><p>Sumbu X positif searah garis O₂O₄ (atau horizontal); pengukuran θ₂, θ₃, θ₄ CCW dari sumbu +X; konversi rpm ke rad/s (ω = 2πN/60); satuan panjang m/mm, kecepatan m/s, percepatan m/s², percepatan sudut rad/s².</p>
  <h4>Definisi &amp; notasi</h4><p>ω (rad/s) = (2π/60) × N (rpm); α = dω/dt (rad/s²); v = ω × r (m/s); 1 rev = 2π rad = 360°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Letakkan titik asal di sendi masukan O₂. 2. Arahkan sumbu +X ke O₄ (sudut rangka θ₁ = 0°). 3. Ukur seluruh sudut tautan CCW dari +X. 4. Konversikan seluruh kecepatan putar rpm ke rad/s sebelum perhitungan kinematik (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: engkol berputar pada N = 300 rpm CCW memiliki ω₂ = 2π(300)/60 = 10π ≈ 31,42 rad/s. Untuk L₂ = 0,08 m, kecepatan linier pin A adalah v_A = ω₂L₂ = 2,51 m/s. Latihan: konversi putaran 180 rpm searah jarum jam (CW) menjadi ω₂ bertanda dalam rad/s (jawaban: −18,85 rad/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas dinamika rotasi dan torsi (N·m) yang dibahas pada Buku 56.</p>
  <h4>Keterkaitan</h4><p>Standar notasi wajib untuk poligon kecepatan (Bab 8), percepatan (Bab 9), dan verifikasi skala (Bab 12) (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai rpm langsung ke rumus v = ωr tanpa mengonversinya ke rad/s sehingga hasil meleset sebesar faktor 60/(2π) ≈ 9,55.</p>
  </details>
  <details>
  <summary><h3>E. Syarat perakitan tertutup (closure) dan cabang konfigurasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada syarat perakitan tertutup (closure) dan cabang konfigurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan keempat panjang tautan mampu dirakit secara geometris serta mengenali dua cabang perakitan (terbuka vs menyilang).</p>
  <h4>Poin bahasan</h4><p>Ketidaksamaan segitiga tergeneralisasi: tautan terpanjang L_max ≤ jumlah tiga tautan lainnya; kasus batas L_max = jumlah tiga lainnya (rantai kolinear kaku); dua konfigurasi perakitan untuk satu nilai θ₂: open (terbuka) dan crossed (menyilang).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat perakitan: l ≤ s + p + q; dengan s = terpendek, l = terpanjang, p dan q = dua tautan menengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan panjang keempat tautan: s ≤ p ≤ q ≤ l. 2. Cek syarat l ≤ s + p + q. 3. Jika l lebih besar dari jumlah tiga tautan lainnya, mekanisme mustahil dirakit. 4. Pada konfigurasi terpasang, identifikasi apakah sambungan berada di cabang terbuka atau menyilang (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panjang (50, 100, 120, 300) mm memiliki l = 300 mm yang melebihi 50 + 100 + 120 = 270 mm (300 melebihi 270 mm), sehingga tidak dapat dirakit. Untuk (60, 120, 150, 180) mm, 180 ≤ 330 sehingga dapat dirakit dan memiliki dua cabang. Latihan: tentukan apakah (40, 80, 90, 210) mm mampu dirakit atau terkunci kolinear.</p>
  <h4>Batas Cakupan</h4><p>Belum mengklasifikasikan apakah tautan mampu berputar penuh (lihat Bab 2 tentang Hukum Grashof).</p>
  <h4>Keterkaitan</h4><p>Gerbang awal sebelum uji Grashof pada Bab 2 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cabang perakitan kedua (crossed) saat merancang atau mensimulasikan linkage sehingga sudut keluaran berlawanan dengan pemasangan aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Hukum Grashof dan Klasifikasi Rotasi Mekanisme</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah Hukum Grashof untuk menentukan apakah minimal satu tautan dalam rantai empat batang dapat berputar penuh 360° relatif terhadap rangka. Pembahasan mencakup ketiga kelas Grashof (Kelas I, II, III), titik perubahan (change-point), dan contoh desain terukur.</p>
  <details>
  <summary><h3>A. Pernyataan matematis dan makna fisik Hukum Grashof</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pernyataan matematis dan makna fisik hukum grashof.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pertidaksamaan S + L ≤ P + Q untuk mengklasifikasikan kemampuan rotasi penuh rantai empat batang.</p>
  <h4>Poin bahasan</h4><p>Definisi S (terpendek), L (terpanjang), serta P dan Q (dua tautan lainnya); makna fisik bahwa apabila S + L ≤ P + Q, minimal satu tautan mampu melakukan rotasi penuh 360° relatif terhadap tautan tetangganya.</p>
  <h4>Definisi &amp; notasi</h4><p>S = min(L₁, L₂, L₃, L₄); L = max(L₁, L₂, L₃, L₄); P, Q = dua panjang sisa; syarat Grashof: S + L ≤ P + Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan keempat panjang tautan dari terkecil ke terbesar. 2. Hitung S + L dan P + Q dalam satuan yang sama. 3. Bandingkan S + L terhadap P + Q. 4. Catat posisi tautan terpendek S terhadap rangka tetap (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: L₁ = 200 mm, L₂ = 70 mm, L₃ = 180 mm, L₄ = 140 mm memberi S = 70, L = 200, P = 140, Q = 180. Uji: S + L = 270 ≤ P + Q = 320 (Grashof terpenuhi!). Karena S adalah input L₂, mekanisme ini adalah crank-rocker. Latihan: uji Grashof untuk (50, 90, 120, 170) mm.</p>
  <h4>Batas Cakupan</h4><p>Hukum Grashof hanya memeriksa kemampuan rotasi geometris, bukan kecukupan sudut transmisi atau bebas tabrakan fisik.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan syarat perakitan dari Subbab 1.E dan menjadi kunci klasifikasi inversi pada Bab 3–4 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan L₁ + L₂ lalu membandingkan dengan L₃ + L₄ alih-alih selalu mengurutkan panjang terpendek dan terpanjang terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Grashof (Kelas I) dan tiga konfigurasi inversinya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme grashof (kelas i) dan tiga konfigurasi inversinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan letak tautan terpendek S pada rantai Grashof ketat (S + L ≤ P + Q − toleransi) dengan jenis gerak masukan-keluaran.</p>
  <h4>Poin bahasan</h4><p>Jika S adalah rangka (ground) → double-crank (drag-link); jika S bersebelahan dengan rangka (input/output) → crank-rocker (atau rocker-crank); jika S berseberangan dengan rangka (coupler) → double-rocker Grashof (coupler dapat berputar penuh 360°).</p>
  <h4>Definisi &amp; notasi</h4><p>S + L ≤ P + Q dengan ketimpangan ketat (S + L ≠ P + Q): Kelas I Grashof.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan S + L ≠ P + Q dan S + L ≤ P + Q. 2. Identifikasi peran tautan S: rangka, tetangga rangka, atau coupler. 3. Tetapkan nama mekanisme dan pasangan gerak putar-penuh vs ayun (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk (S=70, P=140, Q=180, L=200) mm: jika 70 mm dijadikan rangka → double-crank; jika 70 mm dijadikan masukan → crank-rocker; jika 70 mm dijadikan coupler → double-rocker dengan coupler berputar penuh. Latihan: pilih penempatan tautan terpendek untuk menggerakkan kipas kaca berayun dari motor listrik berputar terus.</p>
  <h4>Batas Cakupan</h4><p>Uraian rinci profil gerak tiap inversi dibahas tersendiri pada Bab 3 dan Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari kriteria aljabar ke pilihan topologi desain (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua mekanisme Grashof harus berupa crank-rocker dan lupa bahwa penempatan S sebagai ground menghasilkan double-crank.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Non-Grashof (Kelas II) dan triple-rocker</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme non-grashof (kelas ii) dan triple-rocker.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas gerak ayun murni pada mekanisme yang gagal memenuhi pertidaksamaan Grashof (S + L ≥ P + Q + selisih positif).</p>
  <h4>Poin bahasan</h4><p>Pada Kelas II (S + L lebih besar daripada P + Q), tidak satu pun tautan dapat berputar penuh 360° terhadap tautan lain; keempat inversi seluruhnya berupa triple-rocker (double-rocker non-Grashof); batas sudut diperoleh dari segitiga kolinear.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas II (Non-Grashof): S + L ≥ P + Q + δ dengan δ lebih besar dari 0 (ketimpangan ketat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi bahwa S + L melampaui P + Q. 2. Simpulkan tidak ada tautan yang cocok diputar motor kontinu 360° tanpa mekanisme pengayun/aktuator linier. 3. Hitung batas sudut ayun dari hukum kosinus pada kedudukan kolinear (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (L₁=100, L₂=90, L₃=120, L₄=160) mm memberi S + L = 90 + 160 = 250 ≥ P + Q = 100 + 120 = 220 (selisih +30 mm). Seluruh tautan hanya mampu berayun. Latihan: hitung sudut ekstrem θ₂ menggunakan hukum kosinus pada dua batas kolinear yang mungkin, yaitu saat L₃ dan L₄ terlipat segaris (|L₄ − L₃| = 40 mm, memberi θ₂ ≈ 23,6°) serta saat L₂ dan L₃ terentang segaris (L₂ + L₃ = 210 mm, memberi θ₂ ≈ 47,3°).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendala torsi motor penggerak maupun peredam batas ayun.</p>
  <h4>Keterkaitan</h4><p>Membedakan mekanisme bertenaga motor putar (Bab 3) dari mekanisme pengayun terbatas seperti suspensi atau pengunci (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang motor berputar kontinu pada mekanisme Kelas II sehingga terjadi macet paksa (jamming) atau patah poros pada titik batas ayun.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme khusus (Kelas III / change-point) dan bahaya cabang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme khusus (kelas iii / change-point) dan bahaya cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kondisi kritis S + L = P + Q termasuk paralelogram, antiparalelogram, dan deltoid (layang-layang).</p>
  <h4>Poin bahasan</h4><p>Pada S + L = P + Q, seluruh tautan dapat berada pada satu garis lurus secara bersamaan (change-point); potensi berpindahnya konfigurasi secara tak terkendali dari paralelogram menjadi antiparalelogram; solusi praktis berupa penambahan batang ketiga pengarah atau roda gila.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas III (special-case Grashof): S + L = P + Q; contoh paralelogram: L₁ = L₃ dan L₂ = L₄; deltoid: dua pasang sisi berdekatan sama panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kesamaan eksak S + L = P + Q. 2. Identifikasi tipe: paralelogram, antiparalelogram, atau deltoid. 3. Rencanakan pengaman anti-toggle (roda gila berinersia atau tautan bantu offset) bila dipakai untuk transmisi daya kontinu (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paralelogram (L₁ = L₃ = 300 mm, L₂ = L₄ = 100 mm) memberi S + L = 400 = P + Q = 400. Saat θ₂ = 0° atau 180°, mekanisme dapat terlipat menjadi antiparalelogram jika tidak dijaga kopling roda batang ketiga (seperti batang kopel lokomotif uap). Latihan: rancang offset fase 90° untuk mencegah flip cabang pada paralelogram.</p>
  <h4>Batas Cakupan</h4><p>Analisis getaran akibat tumbukan saat melewati titik perubahan dirujuk ke rumpun Getaran Mekanik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan dead center dan toggle pada Bab 5 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Memilih dimensi paralelogram tepat di S + L = P + Q tanpa mekanisme pengaman fase sehingga keluaran berbalik arah secara acak di titik kolinear.</p>
  </details>
  <details>
  <summary><h3>E. Margin Grashof dan toleransi manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada margin grashof dan toleransi manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan margin keamanan dimensi agar mekanisme Grashof hasil manufaktur tidak berubah menjadi change-point akibat toleransi pemesinan.</p>
  <h4>Poin bahasan</h4><p>Perhitungan skenario terburuk (worst-case stack-up): S_max + L_max ≤ P_min + Q_min; pemilihan margin minimum (umumnya ≥ 5–10% dari S atau sesuai toleransi jarak lubang ±t); dampak keausan lubang pin terhadap penurunan margin.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin Grashof nominal: m_G = (P + Q) − (S + L); margin terburuk: m_worst = (P_min + Q_min) − (S_max + L_max).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan toleransi jarak lubang ±t pada tiap tautan (mis. ±0,5 mm pada pemotongan laser atau ±0,05 mm pada CNC). 2. Hitung m_worst = m_G − 4t. 3. Pastikan m_worst bernilai positif dan memadai terhadap defleksi elastis beban (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme nominal S = 50, P = 100, Q = 110, L = 158 mm memiliki m_G = 210 − 208 = +2 mm. Bila toleransi fabrikasi ±0,6 mm per tautan, m_worst = 2 − 4(0,6) = −0,4 mm — gagal Grashof pada kasus terburuk! Perpendek L menjadi 154 mm (m_G = +6 mm, m_worst = +3,6 mm). Latihan: hitung toleransi maksimum ±t agar (40, 80, 90, 128) tetap Grashof.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis toleransi statistik (RSS) tiga sigma secara mendalam; lihat rumpun Gambar Teknik dan Metrologi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keterkaitan nyata antara teori kinematika dan batas manufaktur Teknik Mesin (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Merancang mekanisme tepat 1 mm di atas batas Grashof tanpa memperhitungkan toleransi pengeboran empat lubang sendi.</p>
  </details>
  <details>
  <summary><h3>F. Tabel klasifikasi Barker sebagai peta lengkap 14 jenis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tabel klasifikasi barker sebagai peta lengkap 14 jenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan skema klasifikasi rasio dimensi ternormalisasi untuk memetakan variasi mekanisme empat batang secara cepat.</p>
  <h4>Poin bahasan</h4><p>Normalisasi seluruh panjang terhadap tautan rangka L₁ (atau L₂): λ₂ = L₂/L₁, λ₃ = L₃/L₁, λ₄ = L₄/L₁; kelompok GCCC (double-crank), GCRR (crank-rocker), GRCR (double-rocker Grashof), serta RRR non-Grashof dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tanpa dimensi λ_i = L_i / L₁; pengelompokan G (Grashof), R (non-Grashof), S (special/change-point).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Normalisasi panjang keempat tautan terhadap satu tautan acuan. 2. Plot titik kondisi pada peta ruang parameter atau cek tabel urutan S, L, P, Q. 3. Gunakan hasil normalisasi untuk penskalaan ukuran mekanisme tanpa mengubah sudut transmisi (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme (200, 70, 180, 140) mm memiliki rasio (1 : 0,35 : 0,90 : 0,70). Mengalikan seluruh panjang dengan faktor skala 2 menjadi (400, 140, 360, 280) mm mempertahankan kelas GCRR dan sudut transmisi yang identik. Latihan: tentukan apakah rasio (1 : 0,5 : 1,2 : 0,9) termasuk GCCC, GCRR, atau Non-Grashof.</p>
  <h4>Batas Cakupan</h4><p>Hanya klasifikasi kinematik berbasis rasio; optimasi multi-tujuan bobot/kekuatan tidak termasuk.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 2 sebelum masuk ke studi mendalam inversi di Bab 3 dan Bab 4 (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Mengubah satu panjang tautan saja saat memperbesar ukuran mekanisme tanpa menskalakan keempatnya secara proporsional.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Inversi Engkol-Pengayun (Crank-Rocker) dan Aplikasinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas profil gerak, batasan sudut ayun, serta contoh rekayasa nyata dari inversi paling populer yaitu crank-rocker (GCRR), di mana putaran kontinu motor listrik diubah menjadi gerak bolak-balik pengayun.</p>
  <details>
  <summary><h3>A. Prinsip perubahan gerak putar kontinu ke gerak ayun</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prinsip perubahan gerak putar kontinu ke gerak ayun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan geometri kerja crank-rocker ketika tautan terpendek S berperan sebagai engkol masukan L₂.</p>
  <h4>Poin bahasan</h4><p>Lingkaran penuh yang ditempuh titik A berpusat di O₂ dengan jari-jari L₂; busur bolak-balik titik B berpusat di O₄ dengan jari-jari L₄; syarat bahwa kedua titik batas ayun terjadi tepat ketika L₂ dan L₃ segaris (extended dan folded).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan A: lingkaran berpusat O₂, R = L₂; lintasan B: busur berpusat O₄, R = L₄, rentang sudut ayun Ψ = θ₄_max − θ₄_min.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi L₂ = S dan S + L ≤ P + Q. 2. Tentukan jarak maksimum O₂B_ext = L₃ + L₂ dan jarak minimum O₂B_fold = L₃ − L₂. 3. Gambar perpotongan kedua busur dengan lingkaran titik B berjari-jari L₄. 4. Ukur sudut ayun total Ψ (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: L₁ = 200 mm, L₂ = 50 mm, L₃ = 180 mm, L₄ = 120 mm. Jarak O₂B_ext = 230 mm dan O₂B_fold = 130 mm. Dengan hukum kosinus, cos(β_ext) = (200² + 120² − 230²)/(2·200·120) = 1.500/48.000 = 0,03125 ⇒ β_ext = 88,21°. cos(β_fold) = (200² + 120² − 130²)/48.000 = 37.500/48.000 = 0,78125 ⇒ β_fold = 38,62°. Rentang ayun Ψ = 88,21° − 38,62° = 49,59°. Latihan: hitung ulang Ψ bila L₂ dinaikkan menjadi 60 mm.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci sudut transmisi minimum pada mekanisme ini berada di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan klasifikasi GCRR Subbab 2.B dan menyiapkan analisis rasio waktu Bab 18 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menghitung O₂B_fold sebagai L₂ − L₃ tanpa mengambil nilai mutlak, atau lupa bahwa sudut ayun adalah selisih sudut terhadap O₄O₂.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi crank-rocker offset dan sentris</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konfigurasi crank-rocker offset dan sentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan crank-rocker sentris (sudut maju = sudut mundur = 180°) dari crank-rocker offset yang menghasilkan efek balik cepat (quick-return).</p>
  <h4>Poin bahasan</h4><p>Syarat mekanisme sentris: (L₁² + L₄²) = (L₂² + L₃²) atau jarak O₂B_ext dan O₂B_fold membentuk sudut engkol 180°; efek ketidakseimbangan sudut α dan β (α + β = 360°) menghasilkan quick-return ratio Q = α/β.</p>
  <h4>Definisi &amp; notasi</h4><p>α: sudut putar engkol untuk langkah kerja (maju); β: sudut putar engkol untuk langkah balik; rasio waktu Q = α/β.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar kedua kedudukan batas O₂A₁B₁ (extended) dan O₂A₂B₂ (folded). 2. Ukur sudut α dan β di titik O₂. 3. Hitung Q = α/β untuk arah putar yang dipilih (CCW atau CW). 4. Pastikan langkah yang lambat dipakai sebagai langkah kerja (beban tinggi) (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data Subbab 3.A (200, 50, 180, 120) mm, perbedaan sudut θ₂ di O₂ menghasilkan ketidakseimbangan sebesar α ≈ 183,8° dan β ≈ 176,2° (dari selisih φ_fold = 35,18° dan φ_ext = 31,43°, δ = 3,75°), sehingga Q = 183,75/176,25 ≈ 1,04. Latihan: identifikasi bagaimana mengubah arah putar motor menukar langkah cepat dan langkah lambat.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan optimasi sintesis rasio waktu Q tertentu dibahas mendalam pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri crank-rocker dengan kinerja produktivitas mesin industri (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua mekanisme crank-rocker otomatis memiliki waktu maju sama dengan waktu mundur.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi pada pompa angguk (pumpjack) dan mekanisme pengayun beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aplikasi pada pompa angguk (pumpjack) dan mekanisme pengayun beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pemetaan empat tautan crank-rocker pada unit pompa angguk minyak serta syarat pembatasan torsi puncak dan keamanan.</p>
  <h4>Poin bahasan</h4><p>Identifikasi walking beam sebagai pengayun L₄, pitman arm sebagai penghubung L₃, crank + counterweight sebagai L₂, dan sasis menara (Samson post) sebagai rangka L₁; fungsi pemberat penyeimbang untuk mereduksi beban puncak motor; pagar pengaman area jepit (pinch point).</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah vertikal ujung kepala kuda S_p ≈ r_beam × Ψ (rad) untuk busur kecil-menengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan komponen fisik ke L₁–L₄ dan ukur jarak antar-pin utama. 2. Hitung sudut ayun Ψ beam dan konversikan ke panjang langkah vertikal pompa. 3. Cek ruang bebas vertikal dan jarak aman pagar pelindung terhadap lintasan counterweight (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika panjang lengan pengayun pompa r_beam = 2,4 m dan sudut ayun Ψ = 45° (0,7854 rad), maka langkah vertikal ujung pompa S_p ≈ 2,4 × 0,7854 ≈ 1,88 m. Latihan: hitung panjang langkah bila sudut ayun diperbesar menjadi 52°.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tekanan reservoir, kekuatan struktur baja I-beam, dan dinamika counterweight berada di luar cakupan Buku 48.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks industri nyata untuk inversi crank-rocker (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahaya titik jepit (pinch point) antara pitman arm dan rangka saat merancang tata letak keselamatan mesin.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi pada wiper kendaraan dan mesin pengaduk laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aplikasi pada wiper kendaraan dan mesin pengaduk laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan desain sudut ayun besar (90°–120° pada wiper) terhadap sudut ayun kecil (30°–50°) beserta pemilihan material ringan.</p>
  <h4>Poin bahasan</h4><p>Target sapuan kaca sudut besar; pemilihan baja tahan karat atau paduan aluminium/polimer teknis guna mengurangi beban inersia saat pembalikan arah gerak; kebisingan dan keausan pada titik balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi siklus f = N/60 (Hz); kecepatan sudut rata-rata pengayun ω₄_avg = 2Ψf (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan target sudut sapuan Ψ dan frekuensi kerja f (siklus/detik). 2. Pilih proporsi L₁–L₄ yang menghasilkan Ψ dengan sudut transmisi aman (γ_min ≥ 40°). 3. Periksa kecepatan puncak bilah karet dan tegangan kelelahan pin pivot (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: wiper berayun Ψ = 110° (1,92 rad) pada 60 siklus/menit (f = 1 Hz) memiliki kecepatan sudut rata-rata ω₄_avg = 2 × 1,92 × 1 = 3,84 rad/s. Bila panjang lengan 0,45 m, laju ujung bilah rata-rata 1,73 m/s. Latihan: hitung laju rata-rata pada mode cepat 90 siklus/menit.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan aerodinamika kaca dan daya motor listrik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan trade-off sudut ayun besar terhadap risiko sudut transmisi memburuk di Bab 5 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Memilih engkol L₂ terlalu panjang mendekati batas Grashof demi mengejar sapuan 120° sehingga wiper tersendat di titik ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Daftar cek kelayakan awal crank-rocker untuk desain produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar cek kelayakan awal crank-rocker untuk desain produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist rekayasa lima poin sebelum melanjutkan analisis kecepatan dan percepatan crank-rocker.</p>
  <h4>Poin bahasan</h4><p>1) Mobilitas M = 1; 2) Margin Grashof positif termasuk toleransi; 3) Rentang ayun Ψ sesuai spesifikasi; 4) Ruang bebas rotasi penuh 360° bagi L₂; 5) Tidak ada benturan fisik antar-tautan (offset bidang kerja Z).</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist kelayakan: M = 1, m_worst positif, Ψ_aktual ≈ Ψ_target, clearance radial ≥ 10 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi perhitungan Grashof dan margin toleransi. 2. Gambar amplop sapuan lingkaran penuh L₂ beserta kepala baut dan counterweight. 3. Rencanakan penempatan bidang tautan bertingkat (layering pada sumbu Z) agar L₂, L₃, dan L₄ tidak bertabrakan (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika L₂ = 60 mm dan lebar pelat 30 mm (jari-jari ujung 15 mm), jari-jari ruang bebas minimum sekitar sumbu O₂ adalah 60 + 15 + 10 = 85 mm. Latihan: buat rencana penumpukan bidang Z (ground, crank, coupler, rocker) untuk mencegah tabrakan pin.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup pemilihan diameter pin berdasarkan tegangan geser (milik Buku 56).</p>
  <h4>Keterkaitan</h4><p>Gerbang mutu desain sebelum berpindah ke inversi lain pada Bab 4 (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Menggambar keempat batang pada satu bidang datar tanpa offset sumbu Z sehingga dalam kenyataan engkol menabrak rangka atau pengayun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Inversi Engkol Ganda dan Pengayun Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua inversi Grashof lainnya yaitu double-crank (drag-link) dan double-rocker Grashof, beserta variasi gerak non-linier kecepatan sudut keluaran terhadap masukan konstan.</p>
  <details>
  <summary><h3>A. Double-crank (drag-link) saat tautan terpendek menjadi rangka</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada double-crank (drag-link) saat tautan terpendek menjadi rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis profil putaran kontinu tak seragam (non-uniform rotation) pada mekanisme double-crank (GCCC).</p>
  <h4>Poin bahasan</h4><p>Syarat L₁ = S dan S + L ≤ P + Q; baik L₂ maupun L₄ mampu berputar penuh 360°, tetapi dengan rasio kecepatan sudut sesaat ω₄/ω₂ yang bervariasi; penggunaan sebagai penggerak awal pemotong putar atau mekanisme quick-return putar.</p>
  <h4>Definisi &amp; notasi</h4><p>L₁ = S; ω₂ konstan ⇒ ω₄(θ₂) berubah periodik dengan nilai rata-rata ω₄_avg = ω₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan tautan rangka L₁ merupakan tautan terpendek. 2. Pastikan kedua engkol L₂ dan L₄ serta coupler L₃ memenuhi S + L ≤ P + Q. 3. Periksa sudut transmisi sepanjang putaran penuh 360° (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme drag-link (L₁=60, L₂=120, L₃=140, L₄=130) mm memberi S = 60 = L₁, L = 140, S + L = 200 ≤ P + Q = 120 + 130 = 250 (margin +50 mm). Kedua engkol berputar penuh 360°. Latihan: jelaskan mengapa saat L₂ = 120 mm melewati posisi sejajar O₄O₂, laju sudut ω₄ mencapai nilai ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup penurunan rumus kecepatan sudut lewat pusat sesaat (Bab 6 &amp; 17).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan klasifikasi Kelas I dari Subbab 2.B (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Memilih L₁ terlalu kecil secara ekstrem sehingga bantalan O₂ dan O₄ bertumpuk secara fisik atau sudut transmisi jatuh di bawah 30°.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik rasio kecepatan sudut tidak seragam pada drag-link</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada karakteristik rasio kecepatan sudut tidak seragam pada drag-link.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pemanfaatan variasi laju sudut keluaran drag-link untuk menggerakkan slider-crank seri guna memperoleh langkah kerja lambat.</p>
  <h4>Poin bahasan</h4><p>Ketika engkol keluaran drag-link dihubungkan seri ke engkol mekanisme sekunder (enam batang), putaran konstan motor berubah menjadi putaran tak seragam sehingga langkah balik menjadi jauh lebih cepat; fluktuasi kecepatan puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ketidakseragaman δ_ω = (ω₄_max − ω₄_min) / ω₄_avg.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot atau hitung rasio ω₄/ω₂ untuk θ₂ = 0° hingga 360°. 2. Tentukan lokasi sudut saat ω₄ minimum (cocok untuk langkah pemotongan/pengepresan). 3. Periksa percepatan sudut puncak agar tidak menimbulkan beban kejut berlebih pada gearbox (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila drag-link diputar motor konstan ω₂ = 10 rad/s menghasilkan ω₄_min = 4,5 rad/s dan ω₄_max = 18,5 rad/s, maka rasio ketidakseragaman δ_ω = (18,5 − 4,5)/10 = 1,40. Latihan: identifikasi potensi getaran torsi akibat fluktuasi ω₄ sebesar itu tanpa flywheel.</p>
  <h4>Batas Cakupan</h4><p>Analisis getaran torsional dan ukuran roda gila dirujuk ke Buku 56 dan rumpun Getaran Mekanik.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar konseptual bagi rangkaian mekanisme enam batang pada Bab 16 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua engkol pada drag-link berputar serentak dengan ω₄ = ω₂ sepanjang putaran seperti pada paralelogram.</p>
  </details>
  <details>
  <summary><h3>C. Double-rocker Grashof saat tautan terpendek menjadi coupler</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada double-rocker grashof saat tautan terpendek menjadi coupler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis gerak mekanisme GRCR ketika batang penghubung L₃ adalah tautan terpendek dan mampu berputar penuh relatif terhadap kedua pengayun.</p>
  <h4>Poin bahasan</h4><p>Baik tautan masukan L₂ maupun keluaran L₄ hanya berayun bolak-balik, namun coupler L₃ berputar penuh 360°; contoh praktis pada engsel lipat mekanis, penjepit khusus, dan mekanisme pemindah sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>L₃ = S; kedua engkol O₂A dan O₄B hanya berayun pada rentang sudut terbatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi L₃ sebagai tautan terpendek. 2. Pastikan kedua engkol L₂ dan L₄ tidak memiliki tabrakan dengan rangka L₁. 3. Manfaatkan rotasi penuh L₃ relatif terhadap sambungan untuk aplikasi pembalikan orientasi 180° atau gerak ayun terkoordinasi (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (L₁=200, L₂=140, L₃=60, L₄=160) mm memberi S = 60 = L₃, S + L = 260 ≤ P + Q = 300. Kedua lengan 140 mm dan 160 mm hanya berayun, sementara batang 60 mm berputar penuh relatif terhadap keduanya. Latihan: gambarkan dua posisi ekstrem pengayun masukan pada konfigurasi ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas optimasi sintesis tiga posisi secara mendalam (lihat Bab 10).</p>
  <h4>Keterkaitan</h4><p>Melengkapi tiga inversi Grashof utama (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang motor putar 360° langsung pada poros O₂ mekanisme GRCR sehingga poros mengunci ketika mencapai batas ayun.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan double-rocker Grashof vs non-Grashof (triple-rocker)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan double-rocker grashof vs non-grashof (triple-rocker).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tegas sifat gerak dan batas sudut antara double-rocker Kelas I (GRCR) dan double-rocker Kelas II (non-Grashof).</p>
  <h4>Poin bahasan</h4><p>Pada GRCR, coupler dapat berputar penuh sehingga satu siklus penuh mencakup perputaran 360° L₃; pada Kelas II (triple-rocker), tidak satu pun tautan berputar penuh, termasuk sudut relatif antar-tautan; contoh umum pada sistem kemudi Ackermann dan suspensi.</p>
  <h4>Definisi &amp; notasi</h4><p>GRCR: L₃ = S dan S + L ≤ P + Q; Triple-rocker: S + L ≥ P + Q + δ (δ positif).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung S + L dan P + Q. 2. Jika S + L ≤ P + Q dan S adalah coupler, klasifikasikan sebagai GRCR. 3. Jika S + L melampaui P + Q, klasifikasikan sebagai triple-rocker non-Grashof. 4. Sesuaikan jenis aktuator (silinder hidrolik/pneumatik atau motor servo terbatas) untuk triple-rocker (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme kemudi Ackermann (L₁=1.500 mm, L₂=L₄=180 mm, L₃=1.350 mm) memiliki S + L = 180 + 1.500 = 1.680 ≥ P + Q = 180 + 1.350 = 1.530 → triple-rocker non-Grashof, cocok digerakkan rack-and-pinion berlangkah terbatas. Latihan: periksa apakah lengan suspensi double-wishbone termasuk GRCR atau non-Grashof.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinematika sudut ban tiga dimensi (camber/caster/toe) pada suspensi kendaraan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan singkat aplikasi suspensi dan kemudi di Bab 19 (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Mengklasifikasikan setiap mekanisme dengan dua lengan berayun sebagai 'double-rocker biasa' tanpa memeriksa apakah S + L ≤ P + Q.</p>
  </details>
  <details>
  <summary><h3>E. Matriks perbandingan pemilihan inversi untuk kebutuhan mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada matriks perbandingan pemilihan inversi untuk kebutuhan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan keputusan pemilihan antara crank-rocker, double-crank, double-rocker Grashof, dan triple-rocker.</p>
  <h4>Poin bahasan</h4><p>Pemetaan berdasarkan jenis penggerak (motor kontinu vs silinder linier), jenis keluaran (ayun, putar tak seragam, lintasan coupler), kebutuhan pengembalian cepat, dan risiko titik mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria matriks: input, output, kelas Grashof, posisi S, catatan risiko dead center.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan jenis aktuator masukan yang tersedia. 2. Tetapkan profil keluaran yang dibutuhkan. 3. Pilih inversi sesuai matriks. 4. Lanjutkan ke evaluasi sudut transmisi Bab 5 (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pengayak bergetar bertenaga motor AC 1.450 rpm membutuhkan crank-rocker (masukan putar, keluaran ayun), sedangkan penjepit las pneumatik memakai triple-rocker (masukan langkah terbatas, keluaran jepit mengunci). Latihan: tentukan inversi paling tepat untuk meja putar indeks bertahap mekanis.</p>
  <h4>Batas Cakupan</h4><p>Hanya pemilihan topologi mekanisme tautan murni; perbandingan dengan cam-follower berada di buku terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok klasifikasi mekanisme (Bab 1–4) sebelum masuk ke kualitas transmisi gaya di Bab 5 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Memilih mekanisme linkage rumit saat kebutuhan putar-ke-putar seragam dapat dipenuhi jauh lebih sederhana oleh pasangan roda gigi atau sabuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sudut Transmisi dan Kedudukan Mati (Dead Center)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis mutu penyaluran gaya murni secara geometris melalui sudut transmisi γ serta mengidentifikasi kedudukan mati (dead center / toggle position) yang menentukan apakah mekanisme berjalan mulus atau macet.</p>
  <details>
  <summary><h3>A. Definisi sudut transmisi γ dan sudut tekan μ</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada definisi sudut transmisi γ dan sudut tekan μ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan sudut transmisi γ antara coupler dan pengayun keluaran serta hubungannya dengan komponen gaya efektif penggerak.</p>
  <h4>Poin bahasan</h4><p>Sudut lancip/tumpul γ pada sendi B antara batang penghubung L₃ dan tautan keluaran L₄; sudut tekan α_p = |90° − γ|; penguraian gaya coupler F₃ menjadi komponen tangensial F_t = F₃ sin γ (menghasilkan torsi) dan komponen radial F_r = F₃ cos γ (hanya menekan bantalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi efektif T₄ = F₃ × L₄ × sin γ; gaya beban bantalan O₄: F_r = F₃ × cos γ; sudut deviasi δ_γ = |γ − 90°|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur sudut dalam antara garis L₃ dan garis L₄ di sendi keluaran B. 2. Konversi menjadi sudut lancip efektif γ_eff = min(γ, 180° − γ). 3. Hitung efisiensi komponen torsi sin γ_eff dan gaya tumpuan cos γ_eff (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila gaya coupler F₃ = 500 N dan L₄ = 0,15 m, pada γ = 90° torsi T₄ = 75,0 N·m (gaya radial = 0). Pada γ = 30°, torsi anjlok menjadi 37,5 N·m sedangkan gaya radial melonjak menjadi 433 N (86,6% gaya terbuang menekan bantalan!). Latihan: hitung perbandingan torsi dan gaya bantalan pada γ = 45°.</p>
  <h4>Batas Cakupan</h4><p>Analisis gesekan kering bantalan dan perhitungan kekuatan pin dibahas di Buku 56 dan rumpun Tribologi.</p>
  <h4>Keterkaitan</h4><p>Indeks mutu desain terpenting yang wajib diperiksa pada setiap sintesis (Bab 10 &amp; Bab 15) (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut luar yang besar (mis. 150°) secara langsung pada teks laporan alih-alih melaporkan sudut lancip efektif 30°.</p>
  </details>
  <details>
  <summary><h3>B. Rumus kosinus sudut transmisi ekstrem γ_min dan γ_max</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rumus kosinus sudut transmisi ekstrem γ_min dan γ_max.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara analitik nilai minimum dan maksimum sudut transmisi pada mekanisme crank-rocker dalam satu putaran penuh engkol.</p>
  <h4>Poin bahasan</h4><p>Ekstrem sudut transmisi crank-rocker terjadi tepat ketika engkol L₂ segaris dengan rangka L₁ (θ₂ = 0° memberikan jarak terpendek L₁ − L₂, dan θ₂ = 180° memberikan jarak terjauh L₁ + L₂); rumus hukum kosinus untuk γ₁ dan γ₂.</p>
  <h4>Definisi &amp; notasi</h4><p>cos γ₁ = [L₃² + L₄² − (L₁ − L₂)²] / (2L₃L₄); cos γ₂ = [L₃² + L₄² − (L₁ + L₂)²] / (2L₃L₄).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak O₂O₄ ± L₂ yaitu d_min = L₁ − L₂ dan d_max = L₁ + L₂. 2. Masukkan d_min dan d_max ke hukum kosinus untuk mendapat γ₁ dan γ₂. 3. Ubah setiap sudut tumpul menjadi sudut lancip (180° − γ) jika melampaui 90°. 4. Ambil nilai terkecil sebagai γ_min (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: L₁ = 200, L₂ = 50, L₃ = 180, L₄ = 120 mm. Pada θ₂ = 0° (d = 150): cos γ₁ = (32.400 + 14.400 − 22.500)/43.200 = 0,5625 ⇒ γ₁ = 55,77°. Pada θ₂ = 180° (d = 250): cos γ₂ = (46.800 − 62.500)/43.200 = −0,3634 ⇒ γ₂ = 111,31° (sudut lancipnya 180° − 111,31° = 68,69°). Jadi γ_min = 55,77° (sangat baik!). Latihan: hitung γ_min bila L₁ diperpendek menjadi 160 mm.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini berlaku khusus untuk crank-rocker; untuk double-crank tetap perlu cek θ₂ = 0° dan 180° dengan L₁ sebagai S.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus utama untuk latihan Bab 15 (Menentukan Sudut Transmisi Terkecil) (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut transmisi minimum selalu terjadi pada θ₂ = 180° dan lupa memeriksa θ₂ = 0°.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria desain praktis γ_min ≥ 40° dan dampak keausan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kriteria desain praktis γ_min ≥ 40° dan dampak keausan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kelayakan desain mekanisme menggunakan ambang batas industri sudut transmisi minimum.</p>
  <h4>Poin bahasan</h4><p>Pedoman umum rekayasa mesin: γ_min ≥ 40° (ideal ≥ 45°–50°) untuk mekanisme penggerak umum dan kecepatan tinggi; ambang ≥ 30° hanya dapat ditoleransi pada kecepatan sangat rendah atau dengan pelumasan prima dan beban ringan; risiko self-locking akibat gesekan pada γ terlalu kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks mutu: γ_min ≥ 45° (baik sekali), 40° ≤ γ_min ≤ 45° (diterima), γ_min ≤ 35° (rawan macet/keausan tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan γ_min hasil Subbab 5.B dengan batas 40° (atau 45° untuk tugas berat). 2. Jika gagal, perbesar L₄ atau ubah rasio L₁/L₂ sambil menjaga syarat Grashof. 3. Periksa ulang rentang ayun Ψ setelah perubahan panjang (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila mekanisme (200, 80, 180, 100) mm diuji: d_max = 280 mm memberi cos γ₂ = (32.400 + 10.000 − 78.400)/36.000 = −1 (tepat pada batas kolinear: 280 = 180 + 100, menghasilkan γ₂ = 180° atau sudut lancip 0° sehingga mekanisme mengunci). Mekanisme ini wajib dirancang ulang. Latihan: usulkan perubahan pada L₄ agar γ_min melampaui 40°.</p>
  <h4>Batas Cakupan</h4><p>Nilai ambang pasti dapat bergantung pada koefisien gesek bantalan spesifik (μ = tan φ_g) dalam analisis gaya dinamik.</p>
  <h4>Keterkaitan</h4><p>Tolak ukur kelayakan pada seluruh sintesis Bab 10, 15, dan 20 (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan desain dengan γ_min = 18° hanya karena di layar CAD terlihat masih dapat bergerak tanpa memperhitungkan gesekan sendi nyata.</p>
  </details>
  <details>
  <summary><h3>D. Kedudukan mati (dead center) dan posisi toggle</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kedudukan mati (dead center) dan posisi toggle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dua kedudukan mati pada crank-rocker beserta perbedaan fungsinya sebagai titik batas ayun atau pengunci gaya.</p>
  <h4>Poin bahasan</h4><p>Definisi dead center / toggle saat dua tautan bergerak segaris lurus (0° atau 180°); pada crank-rocker, bila L₂ yang menggerakkan, tidak ada dead center; tetapi bila L₄ yang mendorong balik L₂, mekanisme terkunci pada posisi extended dan folded; pemanfaatan positif posisi toggle pada tang jepit (vise-grip) dan mesin press.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi toggle crank-rocker: θ₃ = θ₄ (extended) atau θ₃ = θ₄ ± 180° (folded); keuntungan mekanis teoretis MA → ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah masukan berada di L₂ (engkol) atau L₄ (pengayun). 2. Jika masukan di L₄, tandai dua posisi L₂ dan L₃ segaris sebagai titik kunci mekanis (dead center). 3. Manfaatkan posisi mendekati toggle hanya jika menginginkan gaya jepit sangat besar dari gaya dorong kecil (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tang jepit (vise-grip) memanfaatkan posisi hampir segaris antara dua tautan (sudut deviasi ~2°–5°) sehingga gaya tangan 100 N dapat menghasilkan gaya jepit lebih dari 1.000 N akibat penguatan rasio geometri. Latihan: bedakan mengapa pedal mesin jahit butuh roda gila untuk melewati dead center.</p>
  <h4>Batas Cakupan</h4><p>Analisis batas luluh pin akibat lonjakan gaya di dekat toggle dibahas dalam Kekuatan Material dan Buku 56.</p>
  <h4>Keterkaitan</h4><p>Mengeksplorasi sisi positif dan risiko posisi kolinear pada mekanisme nyata (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua posisi kolinear selalu berbahaya dan melupakan manfaat mekanisnya pada alat penjepit dan pengunci pintu.</p>
  </details>
  <details>
  <summary><h3>E. Metode pengamanan dan pemulihan saat mendekati dead center</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada metode pengamanan dan pemulihan saat mendekati dead center.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme pengaman agar gerak tetap lancar melewati zona sudut transmisi rendah atau titik mati.</p>
  <h4>Poin bahasan</h4><p>Pemasangan roda gila (flywheel) berinersia untuk menyimpan energi kinetik melewati dead center; penggunaan pegas balik atau tata letak dua mekanisme bersudut fase 90°; penentuan pembatas mekanis (hard stop) agar mekanisme tidak terlipat ke cabang berlawanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Beda sudut fase dua mekanisme paralel: Δθ₂ = 90° (kuadratur) memastikan salah satu selalu memiliki γ mendekati 90°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi titik sudut rawan macet (γ rendah atau toggle). 2. Pilih solusi paling ringkas: (a) koreksi dimensi L₁–L₄, (b) tambah hard stop, atau (c) pasang pasangan mekanisme beda fase 90°. 3. Pastikan tidak ada bahaya titik jepit baru di sekitar stopper (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua batang penghubung lokomotif uap dipasang beda fase 90° antara roda kiri dan kanan sehingga ketika satu sisi berada di dead center (0°/180°), sisi seberangnya berada pada 90° dengan torsi transmisi maksimum. Latihan: jelaskan penempatan bumper karet (hard stop) untuk mencegah tang jepit over-center terlalu jauh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan ukuran flywheel secara kuantitatif (momen inersia dan koefisien fluktuasi kecepatan).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 sebagai bekal kendali kualitas sebelum masuk ke metode Instant Center di Bab 6 (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan motor berdaya lebih besar untuk memaksa mekanisme melewati toggle alih-alih memperbaiki geometri sudut transmisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Metode Pusat Sesaat (Instant Center) dan Teorema Kennedy</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konsep pusat kecepatan sesaat (instantaneous center of velocity / IC) dan Teorema Aronhold-Kennedy sebagai metode analisis kecepatan yang elegan, cepat, dan bebas gambar poligon yang rumit.</p>
  <details>
  <summary><h3>A. Definisi fisik pusat sesaat kecepatan (IC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada definisi fisik pusat sesaat kecepatan (ic).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan makna geometris pusat sesaat I_ij sebagai titik bersama pada dua benda tegar i dan j yang memiliki kecepatan absolut sama pada saat itu.</p>
  <h4>Poin bahasan</h4><p>Setiap gerak planar benda tegar pada satu instan dapat dipandang sebagai rotasi murni sesaat terhadap satu titik I; sifat bahwa v_{I_ij} pada tautan i sama persis dengan v_{I_ij} pada tautan j; perbedaan pusat sesaat tetap (O₂, O₄) dan bergerak (A, B, serta I₁₃ dan I₂₄).</p>
  <h4>Definisi &amp; notasi</h4><p>I_ij = I_ji: pusat sesaat antara tautan i dan j; v(I_ij ∈ i) = v(I_ij ∈ j); kecepatan titik P pada tautan i terhadap ground: v_P = ω_i × r_{P/I_{1i}}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih dua tautan i dan j yang ingin diketahui gerak relatifnya. 2. Cari titik (nyata atau perpanjangan bidang benda tegar) yang memiliki vektor kecepatan absolut identik di keduanya. 3. Jika satu tautan adalah ground (1), maka titik I_{1j} memiliki kecepatan absolut nol pada instan tersebut (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme empat batang, titik A memiliki kecepatan yang sama baik sebagai bagian dari L₂ maupun L₃, sehingga I₂₃ = A. Titik O₂ diam pada L₁ maupun L₂, sehingga I₁₂ = O₂. Latihan: sebutkan semua pusat sesaat yang langsung terlihat pada engsel tetap dan engsel bergerak empat batang.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kecepatan sesaat (instan); pusat sesaat kecepatan TIDAK umumnya merupakan pusat percepatan nol!</p>
  <h4>Keterkaitan</h4><p>Konsep inti Bab 6, Bab 7, dan perbandingan metode pada Bab 17 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Menganggap percepatan titik I_{13} selalu bernilai nol hanya karena kecepatannya sesaat sama dengan nol.</p>
  </details>
  <details>
  <summary><h3>B. Penghitungan jumlah total pusat sesaat N = n(n−1)/2</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penghitungan jumlah total pusat sesaat n = n(n−1)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung banyaknya seluruh pasangan pusat sesaat untuk rantai kinematik dengan n tautan agar tidak ada satu pun yang terlewat.</p>
  <h4>Poin bahasan</h4><p>Rumus kombinasi pasangan unik C(n, 2) = n(n−1)/2; penerapan pada empat batang (N = 6), lima batang (N = 10), enam batang (N = 15); pemilahan antara pusat primer (langsung dari sendi) dan pusat sekunder (dicari dengan Teorema Kennedy).</p>
  <h4>Definisi &amp; notasi</h4><p>N = n(n − 1) / 2; untuk n = 4: {I₁₂, I₁₃, I₁₄, I₂₃, I₂₄, I₃₄}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cacah jumlah tautan kaku n termasuk rangka tetap. 2. Hitung N = n(n−1)/2. 3. Daftarkan semua pasangan indeks i dan j unik. 4. Tandai sendi putar nyata sebagai pusat primer; sisanya adalah pusat yang harus dicari (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat batang (n = 4) memiliki N = 4×3/2 = 6 pusat sesaat: 4 primer (I₁₂=O₂, I₂₃=A, I₃₄=B, I₁₄=O₄) dan 2 yang harus dicari (I₁₃ dan I₂₄). Untuk enam batang (n = 6), N = 6×5/2 = 15 (7 primer dan 8 sekunder). Latihan: hitung total pusat sesaat untuk mekanisme 8 batang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas mekanisme dengan kontak gelinding-selip spasial.</p>
  <h4>Keterkaitan</h4><p>Langkah pembukuan wajib sebelum menerapkan diagram lingkaran Kennedy (Subbab 6.D) (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Mencari pasangan duplikat I₃₁ padahal I₃₁ adalah titik yang sama persis dengan I₁₃.</p>
  </details>
  <details>
  <summary><h3>C. Pernyataan dan pembuktian Teorema Aronhold-Kennedy</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pernyataan dan pembuktian teorema aronhold-kennedy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara singkat mengapa tiga pusat sesaat bagi sembarang tiga benda tegar planar harus selalu terletak segaris lurus (kolinear).</p>
  <h4>Poin bahasan</h4><p>Pembuktian kontradiksi berdasarkan arah vektor kecepatan yang tegak lurus terhadap jari-jari dari masing-masing pusat sesaat; penerapan pada tiga tautan (1, 2, 3) yang menghasilkan garis bantu I₁₂–I₂₃ memuat I₁₃.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang tiga benda tegar planar i, j, k: titik I_ij, I_jk, dan I_ik selalu kolinear (terletak pada satu garis lurus).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih tiga benda i, j, k. 2. Andaikan I_jk tidak berada pada garis I_ij–I_ik; maka kecepatan I_jk sebagai anggota j (tegak lurus I_ij–I_jk) tidak sejajar dengan kecepatannya sebagai anggota k (tegak lurus I_ik–I_jk). 3. Kontradiksi dengan definisi v_j(I_jk) = v_k(I_jk), sehingga ketiga titik wajib segaris (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menemukan I₁₃ pada empat batang, tinjau tiga tautan (1, 2, 3) → I₁₃ segaris dengan I₁₂–I₂₃ (garis O₂A). Tinjau pula (1, 4, 3) → I₁₃ segaris dengan I₁₄–I₃₄ (garis O₄B). Titik potong kedua garis itulah I₁₃! Latihan: tuliskan dua triplet tautan untuk mencari I₂₄.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk gerak planar sejajar bidang XY; tidak berlaku langsung pada mekanisme spasial 3D.</p>
  <h4>Keterkaitan</h4><p>Landasan teoretis seluruh prosedur konstruksi grafis Bab 7 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan empat titik sekaligus atau memilih dua triplet yang tidak sama-sama mengandung pusat sesaat yang dicari.</p>
  </details>
  <details>
  <summary><h3>D. Diagram lingkaran (circle diagram) sebagai alat pembukuan IC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada diagram lingkaran (circle diagram) sebagai alat pembukuan ic.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan diagram lingkaran berlabel angka tautan 1..n untuk melacak pusat yang sudah ditemukan dan merencanakan garis potong Kennedy secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembuatan lingkaran berjari-jari bebas dengan n titik bernomor merata di kelilingnya; menarik garis utuh untuk pusat yang sudah diketahui; menggambar garis putus-putus untuk pusat yang dicari; mengenali diagonal yang membagi dua segitiga utuh sebagai pasangan triplet Kennedy.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul = tautan (1, 2, ..., n); rusuk utuh = IC diketahui; rusuk putus-putus = IC target yang ditutup dua segitiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar lingkaran dan beri nomor 1 sampai n di sekelilingnya. 2. Hubungkan rusuk utuh untuk seluruh pusat primer (sendi). 3. Pilih rusuk target yang menjadi sisi bersama dari DUA segitiga dengan sisi-sisi lainnya sudah utuh. 4. Tarik garis bantu sesuai kedua segitiga tersebut pada gambar mekanisme, lalu jadikan rusuk target utuh (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada empat batang (segiempat 1-2-3-4 dengan 4 sisi keliling utuh), diagonal 1–3 membelah segitiga (1-2-3) dan (1-4-3). Jadi I₁₃ berada di perpotongan garis I₁₂–I₂₃ dan I₁₄–I₃₄. Diagonal 2–4 membelah segitiga (1-2-4) dan (2-3-4). Latihan: gambarkan diagram lingkaran 6 batang Watt dan tandai pasangan pertama yang dapat ditemukan.</p>
  <h4>Batas Cakupan</h4><p>Alat bantu grafis/pencatatan; ketelitian letak tetap bergantung pada skala gambar mekanisme.</p>
  <h4>Keterkaitan</h4><p>Prosedur praktis yang menghilangkan tebakan pada Bab 7 dan Bab 16 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menggambar rusuk di diagram lingkaran dengan mengira itu adalah posisi fisik tautan pada mekanisme.</p>
  </details>
  <details>
  <summary><h3>E. Teorema rasio kecepatan sudut ω_j / ω_i dari pusat sesaat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada teorema rasio kecepatan sudut ω_j / ω_i dari pusat sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar dan arah kecepatan sudut keluaran ω₄ secara langsung menggunakan jarak dari pusat sesaat bersama I₂₄ ke titik tetap O₂ dan O₄.</p>
  <h4>Poin bahasan</h4><p>Rumus rasio ω₄ / ω₂ = |O₂I₂₄| / |O₄I₂₄|; aturan tanda arah putar: jika I₂₄ berada DI LUAR segmen O₂O₄, maka L₂ dan L₄ berputar searah; jika I₂₄ berada DI ANTARA O₂ dan O₄, maka keduanya berputar berlawanan arah.</p>
  <h4>Definisi &amp; notasi</h4><p>ω₄ / ω₂ = + (O₂I₂₄ / O₄I₂₄) bila I₂₄ di luar O₂O₄; negatif bila I₂₄ di antara O₂ dan O₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Temukan lokasi eksak titik I₂₄ pada perpotongan garis O₂O₄ dan garis AB (coupler). 2. Ukur jarak O₂I₂₄ dan O₄I₂₄ dengan satuan yang sama (mm atau m). 3. Hitung besar |ω₄| = |ω₂| × (O₂I₂₄ / O₄I₂₄). 4. Tentukan arah putar (CCW/CW) dari posisi I₂₄ terhadap segmen O₂O₄ (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika O₂O₄ = 200 mm, ω₂ = 10 rad/s CCW, dan I₂₄ terletak 100 mm di sebelah kiri O₂ (di luar segmen O₂O₄), maka O₂I₂₄ = 100 mm dan O₄I₂₄ = 300 mm. Sehingga ω₄ = 10 × (100/300) = 3,33 rad/s CCW (searah dengan ω₂). Latihan: hitung ω₄ bila I₂₄ berada tepat 80 mm di kanan O₂ (di dalam O₂O₄).</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi kecepatan sudut sesaat pada satu posisi; percepatan sudut α₄ membutuhkan analisis Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti perbandingan cepat Bab 17 (Pusat Sesaat vs Poligon Kecepatan) (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Membalik pecahan menjadi O₄I₂₄ / O₂I₂₄ — selalu ingat bahwa tautan dengan jarak LEBIH DEKAT ke I₂₄ berputar LEBIH CEPAT.</p>
  </details>
  <details>
  <summary><h3>F. Pusat sesaat di tak hingga pada gerak translasi atau batang sejajar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pusat sesaat di tak hingga pada gerak translasi atau batang sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kasus khusus saat dua garis bantu Kennedy saling sejajar sehingga titik potong I_ij berada di tak hingga.</p>
  <h4>Poin bahasan</h4><p>Bila tautan L₂ dan L₄ sejajar (mis. paralelogram), maka I₁₃ berada di tak hingga ke arah garis L₂ dan L₄; makna fisik bahwa coupler L₃ mengalami translasi murni sesaat (ω₃ = 0) sehingga semua titik pada L₃ berkecepatan sama; arah kecepatan tegak lurus terhadap arah menuju I₁₃.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika garis a ∥ b, maka I_ij → ∞ sepanjang arah garis a; ω₃ = 0 ⇒ v_P = v_A = v_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Deteksi apakah dua garis Kennedy sejajar sempurna. 2. Nyatakan pusat sesaat berada di tak hingga pada arah kemiringan garis tersebut. 3. Simpulkan gerak relatif murni translasi dengan vektor kecepatan tegak lurus terhadap garis sejajar itu (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada paralelogram (L₁ = L₃ = 300 mm, L₂ = L₄ = 100 mm), garis O₂A selalu sejajar O₄B sehingga I₁₃ berada di tak hingga. Akibatnya ω₃ = 0 pada setiap instan dan kecepatan setiap titik coupler sama persis dengan v_A. Latihan: tentukan posisi I₂₄ pada paralelogram tersebut (jawaban: I₂₄ berada di tak hingga searah garis O₂O₄ sehingga ω₄ = ω₂).</p>
  <h4>Batas Cakupan</h4><p>Kasus hampir sejajar (sudut perpotongan ≤ 5°) yang rentan galat dibahas khusus pada Bab 20 (Subbab 20.A dan 20.B).</p>
  <h4>Keterkaitan</h4><p>Menutup teori Bab 6 dan mempersiapkan konstruksi penuh di Bab 7 (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Berhenti mengerjakan atau mengira terjadi kesalahan gambar ketika dua garis konstruksi Kennedy tampak sejajar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Menemukan Pusat Sesaat dengan Garis Bantu Sendi dan Perpanjangannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi panduan langkah demi langkah konstruksi grafis penemuan seluruh pusat sesaat sekunder pada mekanisme empat batang maupun mekanisme bertaut lainnya menggunakan perpanjangan garis sendi dan garis gerak.</p>
  <details>
  <summary><h3>A. Konstruksi eksak I₁₃ dari perpotongan garis O₂A dan O₄B</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konstruksi eksak i₁₃ dari perpotongan garis o₂a dan o₄b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi titik pusat sesaat coupler I₁₃ pada gambar skala mekanisme empat batang secara teliti.</p>
  <h4>Poin bahasan</h4><p>Dua triplet penentu I₁₃: (1-2-3) memberi garis melalui I₁₂ (O₂) dan I₂₃ (A); (1-4-3) memberi garis melalui I₁₄ (O₄) dan I₃₄ (B); perpanjangan kedua tautan L₂ dan L₄ hingga berpotongan.</p>
  <h4>Definisi &amp; notasi</h4><p>I₁₃ = garis(O₂, A) ∩ garis(O₄, B).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tarik garis lurus tipis melalui pusat O₂ dan pusat A, perpanjang melampaui kedua ujung. 2. Tarik garis lurus tipis melalui pusat O₄ dan pusat B. 3. Tandai titik potongnya sebagai I₁₃. 4. Hitung besar ω₃ = v_A / |A–I₁₃| (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila v_A = 2,0 m/s dan jarak terukur |A–I₁₃| = 0,40 m, maka laju sudut coupler ω₃ = 2,0 / 0,40 = 5,0 rad/s. Arah putar ω₃ ditentukan agar garis putar dari I₁₃ ke A menghasilkan arah v_A yang sama. Latihan: tentukan posisi I₁₃ dan ω₃ untuk posisi O₂=(0,0), A=(60,80), B=(200,100), O₄=(240,0) mm dengan ω₂ = 10 rad/s CCW.</p>
  <h4>Batas Cakupan</h4><p>Hanya posisi sesaat tertentu; saat θ₂ berubah, lokasi I₁₃ berpindah membentuk kurva centrode.</p>
  <h4>Keterkaitan</h4><p>Prosedur grafis langsung dari Teorema Kennedy Bab 6 (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak dari O₂ ke I₁₃ alih-alih dari A ke I₁₃ saat menghitung ω₃ = v_A / r.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi eksak I₂₄ dari perpotongan garis O₂O₄ dan AB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konstruksi eksak i₂₄ dari perpotongan garis o₂o₄ dan ab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan pusat sesaat relatif antara tautan masukan L₂ dan tautan keluaran L₄ secara cepat pada gambar mekanisme.</p>
  <h4>Poin bahasan</h4><p>Triplet (1-2-4) memberi garis O₂O₄ (garis rangka); triplet (2-3-4) memberi garis AB (perpanjangan coupler); identifikasi apakah I₂₄ berada di sisi kiri, di tengah, atau di sisi kanan segmen O₂O₄.</p>
  <h4>Definisi &amp; notasi</h4><p>I₂₄ = garis(O₂, O₄) ∩ garis(A, B).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perpanjang garis penghubung sumbu tetap O₂O₄ ke kiri dan kanan. 2. Perpanjang garis coupler AB hingga memotong garis O₂O₄. 3. Tandai titik potong sebagai I₂₄. 4. Gunakan jarak O₂I₂₄ dan O₄I₂₄ untuk menghitung ω₄/ω₂ (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada O₂=(0,0), O₄=(240,0), A=(60,80), B=(200,100) mm, persamaan garis AB memiliki gradien (100−80)/(200−60) = 20/140 = 1/7. Garis memotong y = 0 saat x = 60 − 80×7 = −500 mm (di luar kiri O₂). Jadi O₂I₂₄ = 500 mm, O₄I₂₄ = 740 mm, ω₄/ω₂ = +500/740 ≈ +0,676 (searah). Latihan: uji hasil tersebut menggunakan koordinat saat θ₂ = 90°.</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis kecepatan sudut rasio; bukan lokasi gaya reaksi sendi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 7.A dan dipakai langsung pada verifikasi Bab 17 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Memakai jarak dari A ke I₂₄ alih-alih dari O₂ dan O₄ ke I₂₄ pada rumus rasio kecepatan sudut.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung kecepatan sembarang titik coupler P dari I₁₃</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghitung kecepatan sembarang titik coupler p dari i₁₃.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besar dan arah kecepatan absolut titik penggarap P pada batang penghubung langsung melalui jarak ke pusat sesaat I₁₃.</p>
  <h4>Poin bahasan</h4><p>Karena seluruh titik pada L₃ berotasi sesaat terhadap I₁₃, besar v_P berbanding lurus dengan jarak |P–I₁₃| dan arahnya tegak lurus terhadap garis P–I₁₃ searah ω₃.</p>
  <h4>Definisi &amp; notasi</h4><p>v_P / v_A = |P–I₁₃| / |A–I₁₃|; v_P ⊥ (P–I₁₃).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan lokasi I₁₃ (Subbab 7.A). 2. Ukur jarak |A–I₁₃| dan |P–I₁₃| pada gambar berskala. 3. Hitung v_P = v_A × (|P–I₁₃| / |A–I₁₃|). 4. Gambar vektor v_P tegak lurus terhadap garis P–I₁₃ mengikuti arah putar ω₃ (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ω₃ = 5 rad/s CW dan titik coupler P berada pada jarak |P–I₁₃| = 0,28 m dari I₁₃, maka v_P = 5 × 0,28 = 1,40 m/s. Bila sudut garis P–I₁₃ adalah 60° dari horizontal, maka arah v_P adalah 60° − 90° = −30° (CW). Latihan: verifikasi bahwa kecepatan titik B dari metode I₁₃ cocok dengan ω₄L₄.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi kecepatan titik P; percepatan titik P dibahas pada poligon percepatan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi kinematik untuk kurva titik penghubung (Bab 11) (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Menggambar vektor v_P tegak lurus terhadap batang AB alih-alih tegak lurus terhadap garis yang menghubungkan P dengan I₁₃.</p>
  </details>
  <details>
  <summary><h3>D. Menangani titik I₁₃ yang jatuh di luar lembar gambar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menangani titik i₁₃ yang jatuh di luar lembar gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi kendala praktis ketika sudut perpotongan garis O₂A dan O₄B kecil sehingga titik I₁₃ melampaui batas kertas A3/A4.</p>
  <h4>Poin bahasan</h4><p>Dua strategi profesional: (1) penskalaan ulang gambar mekanisme (mis. dari 1:1 menjadi 1:2 atau 1:5); (2) beralih ke metode perhitungan analitik koordinat perpotongan dua garis y = m₁x + c₁ dan y = m₂x + c₂ untuk akurasi eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Perpotongan dua garis: x_I = (c₂ − c₁) / (m₁ − m₂); hindari pembagian nol saat salah satu garis vertikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi saat perpotongan dua garis keluar dari bingkai kertas. 2. Gunakan bentuk persamaan garis parametrik atau gradien untuk menghitung koordinat (x_I, y_I) secara numerik. 3. Jika hanya butuh v_P atau ω₄, periksa apakah I₂₄ masih jatuh dekat atau gunakan poligon kecepatan Bab 8 (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis O₂A vertikal (x = 0) dan garis O₄B memiliki persamaan y = 0,25x − 60. Perpotongannya langsung terhitung x = 0, y = −60 mm tanpa memerlukan kertas besar. Latihan: hitung koordinat I₁₃ secara analitik untuk garis y = 2x dan y = 1,9x + 15.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan perangkat lunak CAD penuh (milik Buku 58).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dengan analisis batas ketelitian grafis pada Bab 12 dan Bab 20 (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Memperkirakan letak I₁₃ di luar kertas 'dengan kira-kira memakai mata' sehingga galat ω₃ melampaui 30%.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan centrode tetap dan centrode bergerak secara kualitatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan centrode tetap dan centrode bergerak secara kualitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan konsep lintasan pusat sesaat I₁₃ pada bidang tetap (fixed centrode) dan pada bidang coupler (moving centrode).</p>
  <h4>Poin bahasan</h4><p>Definisi fixed centrode (kumpulan posisi I₁₃ terhadap rangka selama satu siklus) dan moving centrode (kumpulan posisi I₁₃ terhadap coupler); sifat bahwa gerak coupler ekuivalen dengan moving centrode yang menggelinding tanpa selip di atas fixed centrode.</p>
  <h4>Definisi &amp; notasi</h4><p>Centrode tetap Γ₁ (di ruang rangka); centrode bergerak Γ₃ (terikat pada coupler).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot posisi I₁₃ minimal pada 6–8 sudut engkol θ₂ berurutan. 2. Hubungkan titik-titik tersebut menjadi kurva halus untuk membentuk centrode tetap. 3. Pahami kegunaannya dalam merancang roda gigi non-sirkular atau profil rolling (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme antiparalelogram simetris, kedua centrode membentuk sepasang elips kongruen yang menggelinding tanpa selip satu sama lain — dasar prinsip roda gigi eliptik! Latihan: jelaskan bentuk centrode pada paralelogram biasa.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar kualitatif; persamaan analitik kurva centrode tidak diperluas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok Instant Center (Bab 6–7) sebelum masuk ke poligon kecepatan grafis Bab 8 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lintasan titik coupler P (coupler curve) dengan centrode tetap I₁₃.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Diagram Poligon Kecepatan Grafis untuk Mekanisme Taut</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konstruksi poligon kecepatan (velocity polygon) sebagai metode vektor grafis standar untuk mencari kecepatan linier dan sudut seluruh tautan mekanisme empat batang sekaligus menggunakan konsep kecepatan relatif.</p>
  <details>
  <summary><h3>A. Persamaan kecepatan relatif v_B = v_A + v_{B/A}</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada persamaan kecepatan relatif v_b = v_a + v_{b/a}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan persamaan vektor kecepatan relatif antara dua titik pada batang penghubung yang sama untuk menyusun segitiga kecepatan.</p>
  <h4>Poin bahasan</h4><p>Sifat bahwa karena AB kaku, jarak AB konstan sehingga v_{B/A} selalu tegak lurus terhadap batang AB; arah v_A tegak lurus terhadap O₂A; arah v_B tegak lurus terhadap O₄B; titik kutub O_v mewakili semua titik diam di rangka.</p>
  <h4>Definisi &amp; notasi</h4><p>v_B = v_A + v_{B/A}; |v_A| = ω₂L₂; |v_{B/A}| = ω₃L₃; |v_B| = ω₄L₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih kutub kecepatan O_v (berarti kecepatan nol). 2. Tetapkan skala kecepatan k_v (mis. 1 mm = 0,05 m/s). 3. Lukis vektor v_A dari O_v tegak lurus O₂A searah ω₂ hingga titik a. 4. Dari a, tarik garis aksi v_{B/A} ⊥ AB; dari O_v, tarik garis aksi v_B ⊥ O₄B. 5. Perpotongan kedua garis memberi titik b (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: L₂ = 0,08 m, ω₂ = 10 rad/s CCW ⇒ v_A = 0,80 m/s. Dengan skala 1 cm = 0,2 m/s, panjang O_v–a adalah 4,0 cm. Bila setelah perpotongan diperoleh panjang a–b = 2,5 cm dan O_v–b = 3,2 cm, maka v_{B/A} = 0,50 m/s dan v_B = 0,64 m/s. Latihan: gambar segitiga kecepatan saat O₂A berada pada θ₂ = 90°.</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis kecepatan pada satu kedudukan mekanisme; analisis percepatan berada di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Alternatif sistematis yang selalu bekerja bahkan saat I₁₃ jatuh di luar kertas (Bab 7.D) (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Menggambar vektor v_{B/A} sejajar batang AB alih-alih tegak lurus terhadap batang AB.</p>
  </details>
  <details>
  <summary><h3>B. Membaca laju dan arah sudut ω₃ dan ω₄ dari poligon</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada membaca laju dan arah sudut ω₃ dan ω₄ dari poligon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak besar dan arah putar (CCW atau CW) dari coupler dan pengayun langsung dari arah panah vektor di poligon kecepatan.</p>
  <h4>Poin bahasan</h4><p>Rumus ω₃ = |v_{B/A}| / L₃ dan ω₄ = |v_B| / L₄; aturan pemindahan vektor v_{B/A} (ujung panah di b) ke titik B pada gambar mekanisme untuk melihat arah rotasi mengelilingi A; hal sama untuk v_B mengelilingi O₄.</p>
  <h4>Definisi &amp; notasi</h4><p>ω₃ = v_{B/A} / L₃ (rad/s); ω₄ = v_B / L₄ (rad/s); arah sesuai momen putar vektor di titik ujung relatif terhadap titik porosnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur panjang segmen a–b dan O_v–b dalam mm, lalu kalikan skala k_v. 2. Bagi v_{B/A} dengan L₃ (m) untuk ω₃, dan v_B dengan L₄ (m) untuk ω₄. 3. Pindahkan secara sejajar arah vektor a→b ke titik B pada tautan AB; amati apakah B terdorong CCW atau CW mengelilingi A (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika v_{B/A} = 0,50 m/s dan L₃ = 0,25 m, maka ω₃ = 2,0 rad/s. Bila panah a→b menunjuk ke bawah-kiri sementara B berada di kanan-atas A, maka vektor itu memutar B searah CCW mengelilingi A. Latihan: jelaskan mengapa kesalahan arah panah (membaca b→a bukan a→b) membalik tanda ω₃.</p>
  <h4>Batas Cakupan</h4><p>Pastikan seluruh panjang L₃ dan L₄ diubah ke meter (m) jika kecepatan dalam m/s.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konstruksi Subbab 8.A menjadi besaran sudut siap pakai bagi Bab 9 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Membagi kecepatan dalam m/s dengan panjang tautan dalam mm sehingga ω₃ meleset sebesar faktor 1.000.</p>
  </details>
  <details>
  <summary><h3>C. Konsep bayangan kecepatan (velocity image) untuk titik coupler P</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konsep bayangan kecepatan (velocity image) untuk titik coupler p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan vektor kecepatan titik penggarap P pada coupler segitiga ABP dengan membentuk segitiga sebangun pada poligon kecepatan.</p>
  <h4>Poin bahasan</h4><p>Karena segitiga APB kaku pada mekanisme, maka bayangan titik-titik a-p-b pada poligon kecepatan merupakan segitiga sebangun yang diputar 90° searah ω₃ terhadap segitiga APB; cara konstruksi tanpa perlu mengukur ulang panjang garis.</p>
  <h4>Definisi &amp; notasi</h4><p>Δapb ~ ΔAPB; |v_{P/A}| / |v_{B/A}| = |AP| / |AB|; |v_{P/B}| / |v_{B/A}| = |BP| / |AB|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur rasio panjang AP/AB dan BP/AB pada mekanisme. 2. Dari titik a, tarik busur berjari-jari (AP/AB)×|ab|. 3. Dari titik b, tarik busur berjari-jari (BP/AB)×|ab|. 4. Pastikan urutan huruf a→p→b berorientasi sama (CCW atau CW) dengan A→P→B pada mekanisme. 5. Tarik O_v→p untuk membaca v_P (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila |ab| = 50 mm, |AB| = 200 mm, |AP| = 120 mm, dan |BP| = 160 mm (segitiga siku-siku), maka |ap| = 30 mm dan |bp| = 40 mm. Bila panjang O_v–p terukur 36 mm pada skala 1 mm = 0,02 m/s, maka v_P = 0,72 m/s. Latihan: identifikasi bagaimana kesalahan memilih sisi perpotongan busur (bayangan cermin) merusak arah v_P.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk titik yang kaku melekat pada tautan yang sama (rigidly attached to link 3).</p>
  <h4>Keterkaitan</h4><p>Akan dibandingkan langsung dengan metode jarak I₁₃ pada Bab 17 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Memilih perpotongan kedua busur di sisi yang terbalik sehingga menghasilkan segitiga bayangan cermin yang salah orientasi.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi orientasi vektor dan kasus kecepatan nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada verifikasi orientasi vektor dan kasus kecepatan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kebenaran poligon kecepatan saat salah satu tautan melewati posisi ekstrem (dead center) di mana v_B = 0 atau v_{B/A} = 0.</p>
  <h4>Poin bahasan</h4><p>Pada dead center crank-rocker, L₂ dan L₃ segaris sehingga vektor v_A sejajar dengan garis aksi v_{B/A}; titik b berimpit dengan kutub O_v (v_B = 0, ω₄ = 0) dan seluruh kecepatan titik A menjadi kecepatan relatif terhadap B yang diam sesaat.</p>
  <h4>Definisi &amp; notasi</h4><p>Di dead center: v_B = 0 ⇒ b ≡ O_v ⇒ v_{B/A} = −v_A ⇒ ω₃ = −v_A / L₃.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah θ₂ berada pada posisi extended/folded (A, B, O₂ segaris). 2. Konfirmasi secara geometris bahwa garis aksi v_A dan v_{B/A} berimpit. 3. Pastikan b jatuh tepat pada O_v (kecepatan pengayun nol sesaat sebelum berbalik arah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dead center ketika O₂, A, B segaris dengan L₂ = 0,05 m, L₃ = 0,15 m, ω₂ = 20 rad/s CCW, maka v_A = 1,0 m/s, v_B = 0, dan ω₃ = 1,0 / 0,15 = 6,67 rad/s CW (posisi extended). Latihan: uji apa yang terjadi pada titik p coupler saat v_B = 0.</p>
  <h4>Batas Cakupan</h4><p>Pada posisi v_B = 0, percepatan B umumnya TIDAK nol (lihat Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan posisi ekstrem Bab 5.D dengan poligon kecepatan (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Berpikir poligon kecepatan rusak karena segitiga menyusut menjadi satu garis lurus pada titik dead center.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan skala poligon kecepatan agar galat grafis minimal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan skala poligon kecepatan agar galat grafis minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan faktor skala k_v dan tata letak kertas gambar sehingga sudut perpotongan vektor mudah dibaca dengan ketelitian tinggi.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi ukuran gambar poligon minimal 100–150 mm pada sisi terpanjang; menghindari skala terlalu kecil (memperbesar galat penggaris ±0,5 mm); penggunaan tabel catatan panjang dan konversi sebelum digambar.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif ≈ Δs_ukur / s_vektor; misal Δs = 0,5 mm pada vektor 100 mm memberi galat 0,5%, tetapi pada vektor 10 mm memberi galat 5%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Taksir besar v_A = ω₂L₂ dan pilih skala k_v bulat (1, 2, 5, 10 × 10^n) agar |O_v–a| berada di kisaran 40–80 mm. 2. Sisakan ruang luas di sekeliling kutub O_v sebelum menarik garis aksi. 3. Tulis jelas legenda skala dan satuan di sudut lembar gambar (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika v_A = 1,2 m/s, memilih skala 1 mm = 0,02 m/s memberi panjang O_v–a = 60 mm (nyaman dan teliti). Bila memakai 1 mm = 0,1 m/s, panjangnya hanya 12 mm sehingga galat baca ±0,5 mm memicu galat 4,2%. Latihan: tentukan skala paling ideal untuk v_A = 3,5 m/s pada kertas A4.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan galat skala mendalam dan perbandingannya dengan analitik dirinci di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutu untuk gambar poligon percepatan yang lebih padat di Bab 9 (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Memakai skala acak (mis. 1 mm = 0,037 m/s) yang menyulitkan pembacaan dan rawan salah hitung saat mengonversi balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Diagram Poligon Percepatan Grafis dan Komponen Normal-Tangensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas poligon vektor ke analisis percepatan absolut dan relatif benda tegar planar. Fokus utamanya ialah pemecahan vektor percepatan menjadi komponen normal (sentripetal) dan tangensial serta penentuan percepatan sudut α₃ dan α₄.</p>
  <details>
  <summary><h3>A. Komponen percepatan normal (a^n) dan tangensial (a^t)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada komponen percepatan normal (a^n) dan tangensial (a^t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar dan arah komponen normal serta tangensial untuk titik pada tautan berotasi tetap maupun bergerak umum.</p>
  <h4>Poin bahasan</h4><p>Percepatan normal a^n = ω²r = v²/r selalu mengarah dari titik yang bergerak menuju pusat rotasinya (sepanjang tautan); percepatan tangensial a^t = αr tegak lurus terhadap tautan searah percepatan sudut α; kebutuhan hasil kecepatan dari Bab 8 sebelum memulai poligon percepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>a^n = ω²r = v²/r (m/s², arah menuju pusat); a^t = αr (m/s², arah ⊥ tautan); a_total = sqrt((a^n)² + (a^t)²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan ω₂, ω₃, dan ω₄ sudah dihitung dari Bab 8. 2. Hitung seluruh komponen normal yang diketahui: a_A^n = ω₂²L₂, a_{B/A}^n = ω₃²L₃, dan a_B^n = ω₄²L₄. 3. Hitung a_A^t = α₂L₂ (0 jika ω₂ konstan). 4. Catat arah tiap komponen dengan panah kecil pada skema (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk L₂ = 0,08 m, ω₂ = 10 rad/s konstan (α₂ = 0), maka a_A^n = 10² × 0,08 = 8,0 m/s² (arah dari A menuju O₂) dan a_A^t = 0. Bila v_{B/A} = 0,50 m/s dan L₃ = 0,25 m, maka a_{B/A}^n = 0,50² / 0,25 = 1,0 m/s² (arah dari B menuju A). Latihan: hitung a_B^n jika v_B = 0,64 m/s dan L₄ = 0,16 m (jawaban: 2,56 m/s²).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas percepatan Coriolis (muncul bila ada sendi geser pada tautan berputar, dibahas pada Buku 49).</p>
  <h4>Keterkaitan</h4><p>Memakai langsung keluaran kecepatan dari Bab 8 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan percepatan normal menjauhi pusat rotasi (sentrifugal) atau melupakan bahwa α₂ = 0 tetap menghasilkan a_A^n ≠ 0.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan percepatan relatif dan konstruksi poligon percepatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada persamaan percepatan relatif dan konstruksi poligon percepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun poligon percepatan tertutup dari persamaan vektor empat komponen untuk menemukan titik percepatan b'.</p>
  <h4>Poin bahasan</h4><p>Persamaan vektor: a_B^n + a_B^t = a_A^n + a_A^t + a_{B/A}^n + a_{B/A}^t; pemetaan dari kutub nol O_a; dua jalur vektor bertemu di satu titik b' (empat besaran diketahui, dua magnitudo tangensial dicari).</p>
  <h4>Definisi &amp; notasi</h4><p>O_a → a' (a_A) → x (a_{B/A}^n) → b' (a_{B/A}^t); O_a → y (a_B^n) → b' (a_B^t).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih kutub O_a dan skala k_a (mis. 1 mm = 0,2 m/s²). 2. Lukis a_A^n dan a_A^t dari O_a menuju a'. 3. Dari a', lukis vektor a_{B/A}^n searah B→A, lalu tarik garis aksi a_{B/A}^t ⊥ AB. 4. Dari O_a, lukis vektor a_B^n searah B→O₄, lalu tarik garis aksi a_B^t ⊥ O₄B. 5. Perpotongan kedua garis tangensial memberi titik b' (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila vektor O_a–b' terukur sepanjang 45 mm dengan skala 1 mm = 0,2 m/s², maka besar percepatan total pin B adalah a_B = 9,0 m/s². Komponen tangensial terbaca dari segmen y–b'. Latihan: gambar urutan penjumlahan vektor apabila ω₂ mengalami perlambatan α₂ = −5 rad/s².</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk mekanisme empat batang murni dengan sendi putar (tanpa slider).</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur puncak analisis kinematika grafis (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan vektor kecepatan ke dalam skala poligon percepatan atau lupa menambahkan vektor a_{B/A}^n sebelum menarik garis aksi tangensial.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung percepatan sudut α₃ dan α₄ serta arahnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghitung percepatan sudut α₃ dan α₄ serta arahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besar dan arah percepatan sudut coupler α₃ serta pengayun α₄ dari komponen tangensial hasil poligon.</p>
  <h4>Poin bahasan</h4><p>Rumus α₃ = |a_{B/A}^t| / L₃ dan α₄ = |a_B^t| / L₄; pemindahan arah panah vektor x→b' ke titik B relatif terhadap A untuk membaca arah α₃; pemindahan y→b' ke titik B relatif terhadap O₄ untuk α₄.</p>
  <h4>Definisi &amp; notasi</h4><p>α₃ = a_{B/A}^t / L₃ (rad/s²); α₄ = a_B^t / L₄ (rad/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur panjang segmen a_{B/A}^t (x–b') dan a_B^t (y–b') lalu kalikan skala k_a. 2. Bagi dengan panjang L₃ dan L₄ dalam meter. 3. Amati arah putar vektor tangensial relatif terhadap pusat rotasinya untuk memberi tanda CCW (+) atau CW (−) (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika terukur a_B^t = 3,2 m/s² (arah ke bawah-kanan di B) dan L₄ = 0,16 m, maka α₄ = 3,2 / 0,16 = 20 rad/s². Bandingkan arah α₄ dengan arah ω₄ untuk mengetahui apakah pengayun sedang dipercepat atau diperlambat. Latihan: hitung α₃ bila a_{B/A}^t = 1,5 m/s² dan L₃ = 0,25 m.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan gaya inersia dan torsi penggerak (T = Iα) dilanjutkan di Buku 56.</p>
  <h4>Keterkaitan</h4><p>Input langsung untuk analisis beban dinamik dan pemilihan motor penggerak (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Membagi percepatan total |O_a–b'| dengan L₄ alih-alih hanya komponen tangensialnya |y–b'|.</p>
  </details>
  <details>
  <summary><h3>D. Bayangan percepatan (acceleration image) untuk titik coupler P</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada bayangan percepatan (acceleration image) untuk titik coupler p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan percepatan absolut titik penggarap P pada coupler segitiga ABP melalui segitiga sebangun a'-p'-b' pada poligon percepatan.</p>
  <h4>Poin bahasan</h4><p>Sifat kesebangunan Δa'p'b' ~ ΔAPB (diputar sebesar sudut tan⁻¹(α₃/ω₃²) dari orientasi fisik) sehingga vektor O_a→p' langsung mewakili percepatan total titik P.</p>
  <h4>Definisi &amp; notasi</h4><p>|a_{P/A}| / |a_{B/A}| = |AP| / |AB|; orientasi siklik a'→p'→b' sama dengan A→P→B.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hubungkan titik a' dan b' langsung dengan satu garis lurus (mengabaikan titik antara x). 2. Bangun segitiga Δa'p'b' yang sebangun dan berorientasi sama dengan ΔAPB menggunakan rasio sisi AP/AB dan BP/AB. 3. Tarik vektor dari O_a ke p' dan kalikan panjangnya dengan skala k_a (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila |a'b'| = 40 mm dan titik P adalah titik tengah batang AB (AP = BP = AB/2), maka p' berada tepat di titik tengah segmen garis lurus a'b'. Panjang O_a–p' × k_a memberi percepatan total titik tengah P. Latihan: jelaskan mengapa segitiga bayangan percepatan tidak boleh dibangun dari titik x (hanya ujung a' dan b').</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk titik kaku pada tautan yang sama.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung dari velocity image Subbab 8.C (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Membangun bayangan percepatan pada titik x–b' alih-alih pada garis total percepatan relatif a'–b'.</p>
  </details>
  <details>
  <summary><h3>E. Cek percepatan besar di sekitar dead center dan risiko beban kejut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada cek percepatan besar di sekitar dead center dan risiko beban kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa percepatan ekstrem sering muncul saat kecepatan mendekati nol serta dampaknya terhadap desain kekuatan mekanisme.</p>
  <h4>Poin bahasan</h4><p>Meskipun v_B = 0 di titik mati, komponen a_{B/A}^n tidak nol sehingga menghasilkan percepatan balik tinggi a_B^t; pengaruhnya pada gaya inersia F = m·a saat putaran tinggi (ω² membesar kuadratis); prinsip pengurangan massa coupler.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena a^n ∝ ω², menggandakan rpm motor melipatgandakan percepatan dan beban inersia sebesar 4 kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat poligon percepatan khusus pada kedua posisi ekstrem (dead center) dan pada posisi γ_min. 2. Identifikasi nilai percepatan sudut maksimum |α₄|_max. 3. Kurangi massa ujung coupler atau gunakan paduan aluminium/komposit pada mesin berkecepatan tinggi (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan kecepatan motor dari 300 rpm ke 600 rpm menaikkan a_A^n dari 79 m/s² menjadi 316 m/s² (4 kali lipat) untuk L₂ = 0,08 m. Latihan: hitung kenaikan gaya inersia bila massa coupler 0,5 kg dan percepatan naik dari 40 m/s² menjadi 160 m/s².</p>
  <h4>Batas Cakupan</h4><p>Perhitungan fatik baut dan rangka mesin berada di Buku 56.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil kinematika dengan batas operasional nyata Teknik Mesin (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan percepatan pada kecepatan tinggi karena mengira percepatan nol saat pengayun berhenti sesaat di ujung ayunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sintesis Tiga Titik Presisi Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sintesis kinematik grafis tingkat pengantar untuk merancang mekanisme empat batang agar suatu titik coupler atau batang penghubung melewati tiga posisi presisi yang ditentukan (motion generation &amp; path generation).</p>
  <details>
  <summary><h3>A. Pengantar tiga jenis sintesis: fungsi, lintasan, dan gerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengantar tiga jenis sintesis: fungsi, lintasan, dan gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan desain function generation, path generation, dan motion generation pada mekanisme empat batang.</p>
  <h4>Poin bahasan</h4><p>Function generation (korelasi sudut θ₄ = f(θ₂)); path generation (titik coupler P melewati lintasan C₁→C₂→C₃ tanpa peduli orientasi batang); motion generation (batang coupler lengkap melewati posisi dan orientasi P₁, P₂, P₃).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kelas sintesis: FG (θ₂→θ₄), PG (P_i), MG (P_i + orientasi θ₃_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kebutuhan fungsional dari spesifikasi mesin (hanya sudut, hanya lintasan titik, atau lintasan + sudut benda). 2. Tetapkan jumlah posisi presisi (2 atau 3 titik untuk tingkat pengantar). 3. Pilih prosedur grafis yang sesuai (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme pemindah kotak yang harus mengambil kotak mendatar di P₁, mengangkat di P₂, dan meletakkan miring 45° di P₃ adalah masalah motion generation. Latihan: klasifikasikan mekanisme pengayun kipas angin dan mekanisme pencetak stempel ke dalam FG/PG/MG.</p>
  <h4>Batas Cakupan</h4><p>Optimasi sintesis 4–5 titik presisi (teori Burmester penuh) berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Memberi kerangka kerja sebelum konstruksi lingkaran tiga titik pada Subbab 10.B–10.D (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang motion generation menggunakan metode path generation sehingga benda yang dipindahkan terbalik orientasinya.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi pusat lingkaran tetap dari tiga posisi titik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konstruksi pusat lingkaran tetap dari tiga posisi titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan pusat tumpuan tetap O₂ (atau O₄) menggunakan perpotongan garis sumbu tegak lurus (perpendicular bisector) dari tiga posisi sendi.</p>
  <h4>Poin bahasan</h4><p>Geometri dasar lingkaran melalui tiga titik tidak kolinear A₁, A₂, A₃: pusat O₂ adalah perpotongan bisektor tegak lurus segmen A₁A₂ dan A₂A₃; pengecekan jari-jari O₂A₁ = O₂A₂ = O₂A₃.</p>
  <h4>Definisi &amp; notasi</h4><p>O₂ = bisector(A₁A₂) ∩ bisector(A₂A₃); panjang engkol L₂ = |O₂A₁|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot ketiga posisi presisi titik sendi A₁, A₂, A₃. 2. Gambar garis hubung A₁A₂ lalu buat garis sumbu tegak lurus di titik tengahnya. 3. Ulangi untuk A₂A₃. 4. Perpotongan kedua bisektor adalah pusat tetap O₂; verifikasi jarak ke A₁, A₂, dan A₃ sama panjang (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga titik A₁=(0, 100), A₂=(100, 100), A₃=(100, 0) mm memiliki bisektor A₁A₂ di garis x = 50 dan bisektor A₂A₃ di garis y = 50, sehingga pusat tetap O₂ = (50, 50) mm dan jari-jari L₂ = √(50² + 50²) = 70,71 mm. Latihan: temukan O₂ untuk A₁=(0,0), A₂=(80,40), A₃=(120,0) mm.</p>
  <h4>Batas Cakupan</h4><p>Jika ketiga titik kolinear (segaris lurus), kedua bisektor sejajar dan pusat tetap jatuh di tak hingga (butuh slider, bukan engsel).</p>
  <h4>Keterkaitan</h4><p>Inti geometris sintesis tiga posisi pada Subbab 10.C (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis bisektor miring atau tidak melewati titik tengah segmen sehingga panjang tautan berubah di tiap posisi.</p>
  </details>
  <details>
  <summary><h3>C. Sintesis motion generation tiga posisi (dua pasang sendi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sintesis motion generation tiga posisi (dua pasang sendi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme empat batang lengkap (L₁, L₂, L₃, L₄) agar batang coupler bergerak tepat melalui tiga posisi dan orientasi benda C₁D₁, C₂D₂, C₃D₃.</p>
  <h4>Poin bahasan</h4><p>Memilih dua titik tetap A dan B pada benda (coupler) sehingga membentuk A₁A₂A₃ dan B₁B₂B₃; mencari O₂ dari bisektor A₁–A₂–A₃ dan O₄ dari bisektor B₁–B₂–B₃; merakit empat batang O₂–A₁–B₁–O₄.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga posisi segmen CD pada coupler ⇒ dua pusat tetap O₂, O₄ dan empat panjang tautan |O₂O₄|, |O₂A₁|, |A₁B₁|, |O₄B₁|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar benda tegar pada posisi 1, 2, dan 3 dengan dua titik acuan A dan B yang konsisten di tiap posisi. 2. Gunakan konstruksi Subbab 10.B pada A₁, A₂, A₃ untuk mendapat O₂. 3. Ulangi pada B₁, B₂, B₃ untuk mendapat O₄. 4. Ukur panjang L₁ = O₂O₄, L₂ = O₂A₁, L₃ = A₁B₁, dan L₄ = O₄B₁ (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada perancangan tutup kotak selebar A–B = 100 mm untuk tiga posisi A₁(0,0)–B₁(100,0) (0°), A₂(−10,45)–B₂(60,7;115,7) (45°), dan A₃(−20,90)–B₃(−20,190) (90°), perpotongan garis sumbu segmen A₁A₂–A₂A₃ dan B₁B₂–B₂B₃ menetapkan O₂ dan O₄; sebagai verifikasi akhir, ukur L₁ = O₂O₄, L₂ = O₂A₁, L₃ = 100 mm, dan L₄ = O₄B₁ serta periksa benturan ruang bebas. Latihan: gambar ketiga posisi panel 100 mm tersebut pada kertas milimeter berskala 1:2 lalu ukur panjang L₁–L₄ yang terbentuk.</p>
  <h4>Batas Cakupan</h4><p>Solusi ini tidak otomatis menjamin urutan lintasan (order defect) maupun bebas cabang flip (branch defect).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Subbab 10.B dengan verifikasi kelayakan Subbab 10.E (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecekan apakah ketiga posisi tercapai pada cabang perakitan yang sama (open vs crossed).</p>
  </details>
  <details>
  <summary><h3>D. Sintesis dua kedudukan pengayun (metode grafis sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sintesis dua kedudukan pengayun (metode grafis sederhana).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme crank-rocker untuk menggerakkan pengayun L₄ tepat di antara dua sudut ekstrem B₁ dan B₂ yang diminta.</p>
  <h4>Poin bahasan</h4><p>Memilih panjang pengayun L₄ dan sudut ayun Ψ untuk menentukan B₁ dan B₂; memilih titik O₂ pada perpanjangan garis B₁B₂ (untuk rasio waktu Q = 1 / sentris) atau di luar garis B₁B₂ (untuk Q ≠ 1); rumus L₂ = (O₂B₁ − O₂B₂)/2 dan L₃ = (O₂B₁ + O₂B₂)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>L₂ = |O₂B₁ − O₂B₂| / 2; L₃ = (O₂B₁ + O₂B₂) / 2; syarat Q = 1 saat O₂ kolinear dengan B₁ dan B₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan O₄, panjang L₄, dan sudut ayun Ψ untuk memplot B₁ dan B₂. 2. Pilih titik O₂ di garis B₁B₂ untuk Q = 1 (sentris). 3. Ukur jarak d₁ = |O₂B₁| dan d₂ = |O₂B₂| (dengan d₁ lebih dari d₂). 4. Hitung L₂ = (d₁ − d₂)/2 dan L₃ = (d₁ + d₂)/2. 5. Periksa Grashof dan γ_min (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diketahui d₁ = 260 mm dan d₂ = 140 mm pada garis B₁B₂. Maka engkol L₂ = (260 − 140)/2 = 60 mm dan penghubung L₃ = (260 + 140)/2 = 200 mm. Cek: d₁ = 200 + 60 = 260 (extended) dan d₂ = 200 − 60 = 140 (folded). Latihan: uji Grashof dan γ_min bila L₁ = 200 mm dan L₄ = 100 mm.</p>
  <h4>Batas Cakupan</h4><p>Untuk quick-return Q ≠ 1, penempatan O₂ di luar garis B₁B₂ diulas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur paling cepat dalam merancang penggerak pengayun produksi (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus L₂ dan L₃ sehingga engkol menjadi jauh lebih panjang daripada coupler.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan cacat hasil sintesis: branch, order, dan γ_min</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan cacat hasil sintesis: branch, order, dan γ_min.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi mekanisme hasil sintesis tiga posisi terhadap tiga cacat klasik sebelum berlanjut ke pembuatan prototipe.</p>
  <h4>Poin bahasan</h4><p>Branch defect (posisi 1–3 berada di cabang open/crossed yang berbeda sehingga tidak bisa dijangkau kontinu); order defect (urutan tercapai 1→3→2 alih-alih 1→2→3); Grashof defect &amp; sudut transmisi rendah (γ_min ≤ 35°).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga cek wajib pasca-sintesis: (1) satu cabang, (2) urutan 1–2–3 benar, (3) γ_min ≥ 40°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji pergerakan mekanisme hasil sintesis melewati posisi 1, 2, dan 3 secara berurutan (kertas/model karton atau simulasi CAD). 2. Periksa tanda sudut transmisi pada ketiga posisi. 3. Jika terjadi cacat cabang/urutan, geser lokasi pemilihan titik A atau B pada benda lalu ulangi konstruksi (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil sintesis tutup kotak yang melewati posisi 1 dan 3 dengan lancar tetapi macet di posisi 2 menandakan branch defect; menggeser titik pasang B sejauh 20 mm sering kali menyelesaikannya tanpa mengubah syarat lintasan. Latihan: buat daftar perubahan sederhana jika γ_min pada posisi 3 hanya 22°.</p>
  <h4>Batas Cakupan</h4><p>Algoritma optimasi numerik untuk menghindari ketiga cacat berada pada domain perangkat lunak Buku 58.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebagai standar verifikasi desain (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Langsung memproduksi pelat baja hasil konstruksi bisektor tanpa mengecek apakah mekanisme benar-benar mampu bergerak kontinu dari posisi 1 ke 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kurva Titik Penghubung (Coupler Curve) dan Bentuk Khasnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi ragam lintasan unik yang dapat digambar oleh titik P pada batang penghubung (coupler) tanpa perlu sistem kontrol elektronik kompleks, termasuk kurva lurus pendekatan, kurva D, dan lintasan berbentuk angka delapan.</p>
  <details>
  <summary><h3>A. Karakteristik geometris coupler curve derajat enam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada karakteristik geometris coupler curve derajat enam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sifat dasar kurva titik penghubung sebagai kurva aljabar tertutup berderajat enam pada mekanisme empat batang Grashof.</p>
  <h4>Poin bahasan</h4><p>Setiap titik P yang melekat kaku pada coupler L₃ membentuk lintasan unik bergantung pada lokasi (r_P, δ) relatif terhadap AB; variasi bentuk meliputi oval, ginjal, bulan sabit, huruf D, angka delapan, dan garis lurus mendekati rata; simetri kurva saat L₃ = L₄ dan BP = L₃.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter titik coupler: jarak AP = r_P (mm) dan sudut orientasi tetap δ terhadap garis AB (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan satu pasangan dimensi L₁–L₄ yang lolos uji Grashof dan γ_min. 2. Plot titik P untuk minimal 12 posisi sudut engkol θ₂ (tiap 30°). 3. Hubungkan berurutan dengan kurva halus untuk memeriksa kelengkungan dan kecepatan sepanjang lintasan (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme crank-rocker (L₁ = 160, L₂ = 50, L₃ = 140, L₄ = 110) mm dengan titik coupler P(r_P = 80 mm, δ_P = 30° dari garis AB), evaluasi cabang terbuka memberi P = (63,2; 78,9) mm saat θ₂ = 0° dan P = (67,2; 111,3) mm saat θ₂ = 60° (lintasan berubah dari lingkaran di A menjadi kurva oval saat P digeser menjauhi A). Latihan: hitung ulang koordinat P untuk r_P = 0 (titik A) dan r_P = 70 mm, δ_P = 0° (titik tengah AB) pada θ₂ = 0°.</p>
  <h4>Batas Cakupan</h4><p>Persamaan aljabar implisit derajat enam (polinomial orde 6) tidak diturunkan secara penuh di buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas pemahaman gerak coupler dari Bab 7.C dan Bab 8.C (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva coupler hanya berbentuk lingkaran atau elips sederhana seperti pada titik A dan B.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme mendekati garis lurus: Watt, Roberts, dan Chebyshev</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme mendekati garis lurus: watt, roberts, dan chebyshev.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga proporsi klasik mekanisme empat batang yang menghasilkan segmen lintasan coupler hampir lurus untuk gerak linier hemat biaya.</p>
  <h4>Poin bahasan</h4><p>Mekanisme Watt (titik tengah coupler antara dua pengayun sama panjang); Roberts (L₁:L₂:L₃:L₄ dengan titik P di puncak segitiga sama kaki); Chebyshev (rasio klasik 2 : 2,5 : 1 : 2,5 untuk lintasan datar panjang); penyimpangan kelurusan (straightness error).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio Chebyshev standar: L₁ = 2,0; L₂ = L₄ = 2,5; L₃ = 1,0 (titik P di tengah L₃).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih jenis mekanisme sesuai kebutuhan rasio panjang langkah lurus terhadap ukuran rangka. 2. Terapkan rasio standar (mis. Chebyshev). 3. Ukur deviasi maksimum Δy dari garis lurus ideal sepanjang rentang kerja yang diinginkan (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Chebyshev dengan skala 100 mm (L₁=200, L₂=L₄=250, L₃=100 mm), titik tengah P coupler bergerak hampir lurus sejauh ~200 mm dengan deviasi vertikal kurang dari beberapa milimeter. Latihan: bandingkan keunggulan ruang pasang antara mekanisme Watt dan Chebyshev pada rangka kompak.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme garis lurus eksak seperti Peaucellier-Lipkin (8 batang) hanya disebut sebagai perbandingan.</p>
  <h4>Keterkaitan</h4><p>Mendukung topik aplikasi mesin penggiling dan pemindah linier pada Bab 19 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan seluruh putaran 360° membentuk garis lurus sempurna padahal kelurusan hanya berlaku pada satu segmen kerja tertentu.</p>
  </details>
  <details>
  <summary><h3>C. Kurva berbentuk huruf D dan mekanisme dwell sementara</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kurva berbentuk huruf d dan mekanisme dwell sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan segmen busur lingkaran hampir sempurna pada coupler curve untuk menghasilkan jeda diam sesaat (dwell) pada pengayun sekunder.</p>
  <h4>Poin bahasan</h4><p>Konsep coupler curve tipe D yang memiliki satu sisi hampir lurus atau hampir berbentuk busur lingkaran dengan pusat O_d; bila batang penyambung kelima sepanjang jari-jari busur tersebut dipasang, keluaran akan diam hampir sempurna selama segmen itu dilalui.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi dwell Δθ_out ≤ 0,5°–1° sepanjang sudut putar engkol dwell Δθ₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari segmen busur lingkaran atau garis lurus pada kurva coupler (contoh: dari atlas Hrones-Nelson). 2. Tentukan pusat kelengkungan busur tersebut. 3. Hubungkan tautan keluaran tambahan yang berpusat di titik kelengkungan itu untuk menghasilkan mekanisme 6 batang dengan dwell (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme dwell enam batang berbasis kurva D crank-rocker (L₁ = 150, L₂ = 50, L₃ = 125, L₄ = 125) mm, segmen datar-lengkung di dekat dasar kurva memiliki jari-jari kelengkungan lokal tipikal R_c ≈ 90–110 mm yang menahan tuas keluaran nyaris diam (simpangan ≤ 1 mm) selama rentang putaran engkol Δθ₂ ≈ 50°–60° untuk pengisian botol. Latihan: jelaskan bagaimana perubahan panjang tautan penghubung dari R_c memengaruhi besar simpangan selama fase dwell dibanding mekanisme cam.</p>
  <h4>Batas Cakupan</h4><p>Perancangan penuh rantai 6 batang dwell berada di pengantar Bab 16; optimasi cam berada di buku terpisah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri coupler curve dengan fungsi otomasi mekanis (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Menganggap linkage dwell mampu menghasilkan diam eksak 0,000 mm seperti dwell pada cam — pada kenyataannya selalu ada riak sangat kecil.</p>
  </details>
  <details>
  <summary><h3>D. Titik cusp (ujung tajam) dan crunode (simpul silang)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada titik cusp (ujung tajam) dan crunode (simpul silang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dua fitur geometris khas pada coupler curve: cusp (kecepatan nol sesaat) dan crunode (lintasan memotong dirinya sendiri).</p>
  <h4>Poin bahasan</h4><p>Pada titik cusp, lintasan titik P berbalik tajam karena pada saat itu titik P berimpit tepat dengan pusat sesaat I₁₃ (sehingga v_P = 0 namun a_P ≠ 0); pada crunode, kurva angka delapan memotong satu titik dua kali dengan arah kecepatan berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat cusp: P ≡ I₁₃ ⇒ v_P = 0; syarat crunode: dua nilai θ₂ berbeda menghasilkan koordinat (x_P, y_P) yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah lintasan titik P melewati titik posisi centrode tetap (I₁₃). 2. Manfaatkan titik cusp bila aplikasi menuntut ujung langkah berhenti sesaat untuk menusuk atau menjepit. 3. Waspadai lonjakan percepatan balik di dekat titik cusp (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme penggerak film proyektor klasik memakai kurva berbentuk D dengan sudut tajam di dekat posisi kait masuk agar gigi penarik masuk tegak lurus ke lubang film. Latihan: jelaskan mengapa v_P tepat nol di titik cusp menggunakan rumus v_P = ω₃ × |P–I₁₃|.</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus kelengkungan Euler-Savary dan lingkaran Bresse tidak dibahas pada buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan centrode tetap (Bab 7.E) dengan bentuk kurva titik coupler (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan percepatan di titik cusp ikut bernilai nol hanya karena titik P berkecepatan sesaat nol.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan atlas coupler curve (Hrones-Nelson) dalam desain awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggunaan atlas coupler curve (hrones-nelson) dalam desain awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan katalog pola lintasan coupler yang telah dipetakan sebagai titik awal pemilihan proporsi empat batang.</p>
  <h4>Poin bahasan</h4><p>Konsep katalog Hrones-Nelson yang memetakan kurva coupler berbagai rasio crank-rocker beserta titik-titik waktu (dash-line tiap 5° putaran engkol untuk membaca kecepatan relatif dari kerapatan tanda); penskalaan dan rotasi pola.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan titik-titik per Δθ₂ = 5° menunjukkan kecepatan: titik rapat = lambat, titik renggang = cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan bentuk lintasan yang diinginkan dan posisi segmen lambat/cepat. 2. Cari rasio dimensi paling mendekati pada katalog kurva. 3. Skalakan ukuran rangka L₁ agar langkah aktual sesuai kebutuhan (mm). 4. Lakukan pengecekan akhir γ_min dan ruang bebas fisik (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika kurva katalog memiliki panjang langkah horizontal 1,5 × L₂ dan kita membutuhkan langkah 120 mm, maka panjang engkol yang dipilih adalah L₂ = 120/1,5 = 80 mm. Latihan: jelaskan arti deretan garis putus-putus yang sangat rapat pada salah satu sisi kurva D.</p>
  <h4>Batas Cakupan</h4><p>Katalog cetak klasik kini dilengkapi perangkat lunak optimasi di Buku 58.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum evaluasi galat metode grafis pada Bab 12 (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Menyalin rasio katalog tanpa memeriksa ulang apakah jarak antar-titik pada segmen kerja menghasilkan kecepatan sesuai batas aktuator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Skala Gambar dan Ketelitian Metode Grafis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit secara kuantitatif sumber-sumber galat pada metode grafis manual (skala gambar, ketebalan garis, sudut perpotongan tumpul/lancip) dan menetapkan ambang kapan perancang wajib beralih ke perhitungan analitik atau CAD.</p>
  <details>
  <summary><h3>A. Sumber galat geometris: ketebalan garis, pin, dan penggaris</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sumber galat geometris: ketebalan garis, pin, dan penggaris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi ketidakpastian pembacaan posisi, kecepatan, dan percepatan akibat keterbatasan instrumen gambar manual.</p>
  <h4>Poin bahasan</h4><p>Ketebalan mata pensil standar (0,3–0,5 mm); paralaks pembacaan busur derajat (±0,5°); galat titik tengah lubang jangka; akumulasi galat berantai dari gambar posisi → poligon kecepatan → poligon percepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Δs_posisi ≈ ±0,5 mm; Δθ_baca ≈ ±0,5°; galat relatif = |nilai_grafis − nilai_eksak| / |nilai_eksak| × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan pensil mekanik 0,3 mm runcing dan kertas stabil. 2. Hitung ketidakpastian posisi dalam satuan fisis (mm × faktor skala). 3. Perkirakan rambatan galat dari kecepatan ke percepatan (karena a^n = ω²r menggandakan galat relatif ω sebesar 2×!) (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila galat pembacaan poligon kecepatan memberi ω₃ meleset 3%, maka galat pada percepatan normal a_{B/A}^n = ω₃²L₃ menjadi sekitar 2 × 3% = 6%. Latihan: hitung galat posisi fisik (mm) jika gambar berskala 1:10 memiliki ketidakpastian tarik garis ±0,5 mm.</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik metrologi laboratorium tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Memberikan kesadaran ketelitian sebelum membandingkan grafis vs CAD pada Bab 13 dan Bab 20 (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil pembacaan penggaris manual hingga 4 angka di belakang koma (mis. 3,1428 m/s) yang melampaui ketelitian instrumen.</p>
  </details>
  <details>
  <summary><h3>B. Efek sudut perpotongan garis hampir sejajar terhadap galat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada efek sudut perpotongan garis hampir sejajar terhadap galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara trigonometris mengapa perpotongan garis berpotongan sudut sangat kecil (≤ 10°–15°) memperbesar galat lokasi secara drastis.</p>
  <h4>Poin bahasan</h4><p>Hubungan pergeseran titik potong Δx terhadap kesalahan jarak sejajar ε dan sudut potong α: Δx = ε / sin α; perbandingan nilai 1/sin 90° = 1, 1/sin 30° = 2, 1/sin 10° = 5,76, dan 1/sin 2° = 28,65.</p>
  <h4>Definisi &amp; notasi</h4><p>Δx = ε / sin α; faktor penguat galat F_amp = 1 / sin α (minimum tepat saat α = 90°).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur sudut lancip perpotongan dua garis bantu Kennedy atau dua garis aksi poligon kecepatan. 2. Jika α ≥ 30°, ketelitian umumnya baik (penguatan ≤ 2×). 3. Jika α ≤ 15° (penguatan ≥ 3,86×), wajib perbaiki metode atau beralih ke solusi analitik (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran garis sebesar ε = 0,5 mm pada sudut potong α = 5° menghasilkan pergeseran titik potong Δx = 0,5 / sin 5° = 5,74 mm (lebih dari 11 kali lipat!). Pada α = 60°, Δx hanya 0,58 mm. Latihan: hitung faktor penguatan galat pada sudut potong α = 3°.</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus perpotongan I₁₃ saat dua batang hampir sejajar diulas lebih lanjut di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kuantitatif untuk memutuskan kapan gambar manual tidak lagi sah (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai titik potong garis hampir sejajar sebagai angka desain final hanya karena kedua garis tampak bersentuhan di kertas.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan skala tidak seragam pada sumbu dan proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kesalahan skala tidak seragam pada sumbu dan proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan fatal penggunaan skala berbeda antara panjang tautan, vektor kecepatan, dan vektor percepatan.</p>
  <h4>Poin bahasan</h4><p>Kebolehan memakai skala berbeda antar-diagram (mis. k_L pada posisi, k_v pada kecepatan, k_a pada percepatan), tetapi kewajiban skala seragam secara isotropik (sumbu X = sumbu Y) di dalam satu diagram yang sama; bahaya mencetak PDF dengan opsi 'fit to page'.</p>
  <h4>Definisi &amp; notasi</h4><p>k_L (m/mm) ≠ k_v (m/s per mm) diperbolehkan; tetapi k_x = k_y wajib pada setiap lembar diagram.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan skala batang (scale bar 50 mm) secara grafis pada tiap lembar gambar agar cetak ulang tetap terukur. 2. Pastikan opsi cetak selalu 'Actual Size / 100%', bukan 'Fit to Page'. 3. Periksa rasio aspek sumbu X dan Y bila memakai plot komputer (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika gambar posisi dicetak 'Fit to Page' pada skala 93%, maka semua panjang terukur meleset 7% tanpa disadari kecuali ada garis referensi scale bar di kertas. Latihan: jelaskan mengapa sudut siku-siku pada poligon kecepatan terlihat miring bila skala sumbu X dan Y pada plot tidak sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi plotter dan pencetak format besar.</p>
  <h4>Keterkaitan</h4><p>Pengaman praktis bagi latihan gambar manual pada Bab 7–10 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak pada gambar dari layar monitor atau hasil cetak ter-skala menggunakan penggaris fisik tanpa mengecek scale bar.</p>
  </details>
  <details>
  <summary><h3>D. Validasi silang hasil grafis dengan persamaan analitik ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada validasi silang hasil grafis dengan persamaan analitik ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemeriksaan cepat menggunakan hukum kosinus atau metode Instant Center untuk memvalidasi kebenaran poligon grafis.</p>
  <h4>Poin bahasan</h4><p>Pembandingan angka ω₄ dari metode I₂₄ (Bab 6.E) terhadap poligon kecepatan (Bab 8.B); toleransi selisih wajar untuk pekerjaan grafis manual (≤ 2–3%); pengecekan panjang batang pada tiap posisi gambar.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih relatif = |ω₄_IC − ω₄_poligon| / |ω₄_poligon| × 100% ≤ 3% (target grafis manual).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selesaikan posisi dan kecepatan dengan satu metode utama (mis. poligon). 2. Lakukan uji silang cepat memakai metode kedua (mis. I₂₄). 3. Bila selisih melampaui 3–5%, periksa kembali arah garis tegak lurus, skala, dan sudut potong (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: metode poligon kecepatan memberi ω₄ = 3,42 rad/s sedangkan metode I₂₄ memberi ω₄ = 3,36 rad/s. Selisih relatifnya |3,36 − 3,42|/3,42 = 1,75% (diterima untuk grafis manual). Latihan: diagnosis kemungkinan penyebab jika hasil dua metode berbeda 25%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci perbandingan dua metode berada pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menanamkan budaya verifikasi rekayasa dua metode sebelum angka dipakai merancang komponen (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji silang sehingga kesalahan gambar tunggal terbawa hingga ke perhitungan gaya dan ukuran poros.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa sebelum mempercayai hasil grafis manual</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa sebelum mempercayai hasil grafis manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist ringkas untuk memverifikasi keabsahan dan konsistensi sebuah lembar kerja kinematika grafis.</p>
  <h4>Poin bahasan</h4><p>Kelengkapan scale bar dan legenda satuan SI; kesesuaian rasio panjang tautan L₁–L₄; sudut potong garis penting ≥ 20°; uji tutup poligon; uji silang minimal satu besaran kunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Lima syarat sah grafis: skala isotropik, panjang konsisten, sudut potong memadai, panah relatif berurutan, uji silang lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek seluruh label titik dan arah panah vektor. 2. Ukur ulang panjang L₁–L₄ pada gambar posisi. 3. Tandai setiap perpotongan dengan sudut ≤ 15° sebagai titik rawan galat untuk dihitung ulang secara analitik (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lembar kerja tugas akhir untuk wiper kendaraan mencantumkan scale bar 50 mm, skala k_v = 0,02 m/s/mm, sudut potong ≥ 38°, dan uji silang ω₄ berselisih 1,2% — dinyatakan sah untuk estimasi awal. Latihan: audit gambar poligon tanpa scale bar dan temukan tiga kekurangan utamanya.</p>
  <h4>Batas Cakupan</h4><p>Batas akhir penggunaan grafis kertas terhadap desain produksi dirangkum di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi transisi ke simulasi digital pada Bab 13 (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gambar kertas kasar dari sketsa bebas untuk menentukan toleransi lubang pin CNC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Jembatan Metode Grafis menuju Simulasi Multibody (Buku 58)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan bagaimana konsep klasik empat batang dan pusat sesaat diterjemahkan ke pemodelan analitik vektor loop-closure dan perangkat lunak simulasi multibody (MBS) sebagai pengantar menuju Buku 58 tanpa mengulang isi perangkat lunak tersebut.</p>
  <details>
  <summary><h3>A. Persamaan penutup loop vektor (loop-closure) sebagai bentuk analitik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada persamaan penutup loop vektor (loop-closure) sebagai bentuk analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan segiempat fisik empat batang O₂–A–B–O₄ menjadi persamaan vektor tertutup dua komponen skalar.</p>
  <h4>Poin bahasan</h4><p>Representasi vektor r₂ + r₃ − r₄ − r₁ = 0; proyeksi ke sumbu X dan Y menggunakan cos θ dan sin θ; persamaan posisi non-linier yang menjadi dasar perangkat lunak kinematika.</p>
  <h4>Definisi &amp; notasi</h4><p>L₂ cos θ₂ + L₃ cos θ₃ − L₄ cos θ₄ − L₁ = 0; L₂ sin θ₂ + L₃ sin θ₃ − L₄ sin θ₄ = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih arah keliling vektor tertutup dari O₂→A→B lalu kembali O₂→O₄→B. 2. Uraikan masing-masing vektor ke komponen sumbu X dan Y. 3. Tetapkan θ₂ sebagai variabel bebas dan θ₃, θ₄ sebagai variabel yang dicari (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk θ₂ = 0°, L₂ = 50, L₃ = 180, L₄ = 120, L₁ = 200 mm, persamaan menjadi 50 + 180 cos θ₃ − 120 cos θ₄ − 200 = 0 dan 180 sin θ₃ − 120 sin θ₄ = 0, yang diselesaikan secara analitik oleh hukum kosinus. Latihan: tuliskan kedua persamaan skalar untuk posisi θ₂ = 90°.</p>
  <h4>Batas Cakupan</h4><p>Solusi numerik Newton-Raphson dan implementasi kode penuh multibody menjadi milik Buku 58.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri grafis Bab 1–12 dengan metode komputasi modern (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Mencampur tanda positif dan negatif saat menutup loop vektor sehingga persamaan X dan Y tidak seimbang.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa pemahaman grafis tetap wajib di era simulasi CAD</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengapa pemahaman grafis tetap wajib di era simulasi cad.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran intuisi grafis dan pusat sesaat dalam memverifikasi serta mendiagnosis keluaran perangkat lunak CAD/MBS.</p>
  <h4>Poin bahasan</h4><p>Bahaya garbage-in garbage-out pada simulasi (salah definisi joint, salah cabang perakitan, lonjakan numerik di dead center); kegunaan hitungan tangan cepat (Instant Center / Grashof) sebagai sanity check keluaran grafik komputer.</p>
  <h4>Definisi &amp; notasi</h4><p>Sanity check = membandingkan output MBS (θ₄, ω₄, γ_min) dengan 1–2 titik hitung tangan (IC dan hukum kosinus).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan model CAD/MBS pada rentang 0°–360°. 2. Ambil 2 titik sampel (mis. θ₂ = 90° dan 180°). 3. Verifikasi manual nilai ω₄ dengan I₂₄ dan nilai γ_min dengan rumus kosinus. 4. Bila cocok dalam ±1%, model simulasi dapat dipercaya (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simulasi melaporkan torsi puncak melonjak 100× pada θ₂ = 180°. Uji cepat Grashof mengungkap bahwa mekanisme ternyata gagal syarat dengan selisih 0,2 mm dan tersangkut di dead center numerik. Latihan: sebutkan tiga hal yang tidak terlihat hanya dari animasi 3D tanpa plot sudut transmisi γ(θ₂).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tutorial klik-menu CAD komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan hubungan saling melengkapi antara Buku 48 dan Buku 58 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai angka gaya dan percepatan dari simulasi komputer tanpa pernah memverifikasi satuan atau kendala sendi.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan parameter mekanisme empat batang ke model MBS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemetaan parameter mekanisme empat batang ke model mbs.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel input wajib saat memindahkan rancangan empat batang dari kertas ke lingkungan simulasi multibody.</p>
  <h4>Poin bahasan</h4><p>Daftar data minimum kinematik: koordinat sendi tetap (O₂, O₄), panjang tautan L₁–L₄, sudut awal θ₂(0), konfigurasi cabang (open/crossed), profil penggerak ω₂(t); tambahan bila lanjut ke dinamika: massa, pusat massa, momen inersia.</p>
  <h4>Definisi &amp; notasi</h4><p>Input MBS kinematik: {r_O2, r_O4, L₂, L₃, L₄, cabang, θ₂(t)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversikan seluruh dimensi dan sudut ke satu sistem satuan konsisten (SI atau mm-kg-s). 2. Tetapkan mate/joint tipe revolute tanpa mengunci ganda (cegah overconstraint). 3. Pilih resolusi langkah sudut (mis. Δθ₂ = 1° atau 2° per langkah) (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menetapkan 4 revolute joint pada pelat datar 3D di CAD tanpa mengizinkan pergeseran sumbu Z sering memicu peringatan redundant constraint. Solusi: gunakan 3 revolute + 1 cylindrical/spherical atau nyatakan model 2D planar. Latihan: buat daftar parameter input untuk mekanisme pompa angguk Subbab 3.C.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan matriks massa dan solver diferensial-aljabar (DAE) dibahas pada Buku 58.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan peralihan rapi bagi pembaca yang melanjutkan ke simulasi komputer (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang L₂ dengan satuan cm sementara L₃ dalam mm di dalam tabel parameter simulasi.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi branch flip numerik dan singularitas pada solver</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada deteksi branch flip numerik dan singularitas pada solver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala melompatnya konfigurasi open↔crossed secara tiba-tiba pada simulasi di dekat titik kolinear atau change-point.</p>
  <h4>Poin bahasan</h4><p>Tanda khas pada plot output: lonjakan diskontinuitas vertikal pada kurva θ₄(θ₂), ω₄(θ₂), dan percepatan tak hingga pada sudut tertentu; cara menghindari dengan margin Grashof dan langkah sudut lebih halus.</p>
  <h4>Definisi &amp; notasi</h4><p>Diskontinuitas Δθ₄ besar dalam satu langkah kecil Δθ₂ = 1° menandakan branch flip atau singularitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kurva posisi θ₄(θ₂) dan kecepatan ω₄(θ₂) untuk seluruh 360°. 2. Pastikan kurva mulus dan kontinu tanpa patahan tajam. 3. Jika terjadi lompatan, periksa margin Grashof dan perkecil langkah waktu di sekitar sudut kritis (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah paralelogram disimulasikan tanpa guide link tiba-tiba terlipat menjadi antiparalelogram tepat di θ₂ = 180°, menyebabkan plot ω₄ melompat dari +10 rad/s ke −10 rad/s dalam satu frame. Latihan: jelaskan bagaimana margin Grashof positif mencegah singularitas solver.</p>
  <h4>Batas Cakupan</h4><p>Hanya interpretasi diagnostik output simulasi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan change-point (Bab 2.D) dengan perilaku solver numerik modern (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Memperbesar ukuran langkah simulasi (mis. 30° per frame) agar grafik terlihat 'halus' sehingga melompati titik macet aktual.</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja hibrida: sketsa grafis → analitik → CAD/MBS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alur kerja hibrida: sketsa grafis → analitik → cad/mbs.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur kerja desain mekanisme modern yang mengombinasikan kecepatan sketsa awal dengan ketelitian komputasi.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: Konseptual &amp; sintesis grafis cepat (menentukan topologi &amp; proporsi); Tahap 2: Audit cepat (Grashof, γ_min, IC); Tahap 3: Pemodelan CAD/MBS (swept envelope, interferensi, dinamika); Tahap 4: Pembuatan prototipe dan pengujian.</p>
  <h4>Definisi &amp; notasi</h4><p>Pipeline 4 tahap: Grafis → Audit Kinematik → MBS/CAD → Prototipe &amp; Uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dari sketsa tangan dan sintesis 2–3 posisi untuk menyaring ide dalam menit. 2. Lakukan cek analitik Grashof dan γ_min sebelum membuka CAD 3D. 3. Gunakan CAD/MBS untuk optimasi halus, pengecekan tabrakan, dan gambar kerja (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam proyek desain penjepit otomatis, sketsa grafis menyaring 5 konsep menjadi 1 dalam 2 jam; analisis Grashof dan γ_min mengoreksi panjang L₄ dalam 15 menit; baru setelah itu model 3D penuh dibangun untuk analisis tegangan. Latihan: terapkan alur 4 tahap ini pada desain penutup tong sampah pedal.</p>
  <h4>Batas Cakupan</h4><p>Manajemen proyek produk menyeluruh dirujuk ke rumpun Metodologi Perancangan Produk.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok inti teori &amp; metode analisis (Bab 1–13) sebelum studi kasus dan latihan terapan (Bab 14–20) (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Langsung menghabiskan berjam-jam menggambar detail baut 3D sebelum memverifikasi apakah panjang tautan dasar lolos Hukum Grashof.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Terpadu: Mekanisme Wiper dan Mekanisme Pintu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan dua studi kasus lengkap dari satu rantai empat batang: mekanisme penghapus kaca kendaraan (wiper) dan mekanisme pengatur pintu/kap, mulai dari spesifikasi gerak hingga pemeriksaan ruang bebas dan keamanan.</p>
  <details>
  <summary><h3>A. Spesifikasi gerak dan pemetaan dimensi mekanisme wiper</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spesifikasi gerak dan pemetaan dimensi mekanisme wiper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kebutuhan sapuan kaca kendaraan menjadi spesifikasi tautan crank-rocker lengkap.</p>
  <h4>Poin bahasan</h4><p>Target sudut sapuan Ψ = 100°–115°, kecepatan motor 45–60 rpm (mode normal/cepat), jarak antar-tumpuan L₁ sesuai ruang balik dashboard; pemetaan L₁–L₄ dan penentuan panjang bilah.</p>
  <h4>Definisi &amp; notasi</h4><p>Ψ_target = 105°; N_motor = 45 rpm (normal) dan 65 rpm (cepat); L₁ = 180 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan L₁ dari geometri sasis. 2. Pilih L₄ (mis. 90 mm) dan cari L₂, L₃ memakai metode dua kedudukan (Subbab 10.D) untuk Ψ ≈ 105°. 3. Uji Grashof dan γ_min (target ≥ 40°). 4. Pastikan seluruh ruang gerak tertutup pelindung dari jari pengguna (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan L₁ = 180, L₄ = 90, L₂ = 60, L₃ = 165 mm, cek Grashof: S = 60, L = 180, S + L = 240 ≤ P + Q = 90 + 165 = 255 (margin +15 mm). Sudut ekstrem: O₂B_ext = 225, O₂B_fold = 105 mm → β_ext = 108,2°, β_fold = 24,5° (sudut ayun Ψ = 83,7°). Latihan: naikkan L₂ menjadi 68 mm dan periksa kenaikan Ψ serta dampak pada γ_min.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem paralel dua lengan (tandem wiper) atau kendali motor parkir otomatis.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2, 3, 5, dan 10.D secara terpadu (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Merancang L₁–L₄ tanpa mengecek apakah motor wiper dan braket menabrak batang penghubung saat melewati posisi folded.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi kecepatan puncak dan γ_min pada mekanisme wiper</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada evaluasi kecepatan puncak dan γ_min pada mekanisme wiper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kecepatan bilah wiper dan mutu transmisi gaya pada posisi paling kritis dalam satu siklus penuh.</p>
  <h4>Poin bahasan</h4><p>Perhitungan γ₁ dan γ₂ menggunakan rumus kosinus Subbab 5.B; estimasi laju sudut puncak ω₄ menggunakan I₂₄ saat engkol tegak lurus; identifikasi risiko beban tinggi saat kaca kering atau berdebu.</p>
  <h4>Definisi &amp; notasi</h4><p>cos γ₁ = [L₃² + L₄² − (L₁ − L₂)²]/(2L₃L₄); cos γ₂ = [L₃² + L₄² − (L₁ + L₂)²]/(2L₃L₄).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung γ₁ dan γ₂ untuk ukuran wiper Subbab 14.A. 2. Ambil sudut lancip terkecil sebagai γ_min. 3. Periksa batas ≥ 40° (bila kurang, revisi L₄ atau L₃). 4. Hitung laju ujung bilah maksimum untuk beban air hujan deras (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (180, 60, 165, 90) mm: d_min = 120 ⇒ cos γ₁ = (27.225 + 8.100 − 14.400)/29.700 = 0,7045 ⇒ γ₁ = 45,2°. d_max = 240 ⇒ cos γ₂ = (35.325 − 57.600)/29.700 = −0,7500 ⇒ γ₂ = 138,6° (lancip 41,4°). Jadi γ_min = 41,4° (lulus batas praktis!). Latihan: evaluasi beban bantalan relatif saat sudut transmisi berada di 41,4° dibanding 90°.</p>
  <h4>Batas Cakupan</h4><p>Analisis gesekan karet-kaca dan daya watt motor listrik berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan rancangan Subbab 14.A dengan audit mutu Bab 5 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan wiper sudah layak hanya dari sudut ayun Ψ tanpa mengecek nilai γ_min pada kedua posisi ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme engsel pintu dan kap (multi-bar hinge) non-Grashof</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme engsel pintu dan kap (multi-bar hinge) non-grashof.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme empat batang triple-rocker agar panel pintu/kap terbuka dengan lintasan bebas tabrakan terhadap bodi.</p>
  <h4>Poin bahasan</h4><p>Keunggulan engsel empat batang dibanding engsel pin tunggal (sumbu putar semu bergerak ke luar sehingga tepi panel tidak menggesek bingkai); pemilihan sudut buka maksimum 80°–95° dan titik henti mekanis (hard stop).</p>
  <h4>Definisi &amp; notasi</h4><p>Triple-rocker non-Grashof: S + L ≥ P + Q + δ; sudut buka panel Δθ₃.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan posisi tertutup (1) dan terbuka penuh (3) panel pintu dengan posisi antara (2) bebas tabrakan. 2. Gunakan metode motion generation tiga posisi (Subbab 10.C) untuk mencari O₂ dan O₄ di dalam ruang bingkai. 3. Pastikan semua tautan tersembunyi rapi saat pintu ditutup (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada engsel kap mobil triple-rocker dengan dimensi indikatif (L₁ = 110, L₂ = 55, L₃ = 130, L₄ = 45) mm (uji non-Grashof: S + L = 45 + 130 = 175 mm melebihi P + Q = 55 + 110 = 165 mm, selisih +10 mm), rotasi panel sebesar Δθ₃ ≈ 75° mengangkat sekaligus menggeser tepi belakang kap maju ~25 mm menjauhi kaca depan. Latihan: periksa apakah ukuran (110, 55, 130, 45) mm benar-benar non-Grashof dan sketsa perbedaan lintasan terhadap engsel pin tunggal.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan gas-spring penahan beban kap berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 4.D dan 10.C pada produk sehari-hari (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Memakai engsel pin tunggal pada panel tebal berbibir rata sehingga tepi belakang panel langsung menabrak kusen saat dibuka.</p>
  </details>
  <details>
  <summary><h3>D. Aspek keselamatan: titik jepit (pinch point) dan pelindung mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aspek keselamatan: titik jepit (pinch point) dan pelindung mekanisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi seluruh zona jepit bahaya pada mekanisme empat batang wiper dan pintu serta merancang mitigasi fisiknya.</p>
  <h4>Poin bahasan</h4><p>Lokasi titik jepit utama saat dua tautan menutup menyerupai gunting (sudut antar-batang mengecil di bawah 30°); jarak aman minimum jari (standar ergonomis/keselamatan seperti ISO 13857 sebagai acuan industri); penutup (guarding) dan profil tepi tumpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona bahaya: sudut apit antar-tautan mengecil menuju 0° atau celah ke rangka ≤ 25 mm (risiko jari terjepit).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati seluruh siklus 0°–360° untuk menandai semua titik silang atau gunting antar-tautan dan antara tautan dengan rangka. 2. Tambahkan celah aman (mis. jarak offset sumbu Z cukup besar) atau pasang cover pelindung tetap. 3. Beri radius tepi tumpul pada pelat tautan (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme penutup engsel pintu furnitur, tautan digeser dan ditutup selubung pelindung plastik sehingga pengguna tidak dapat memasukkan jari ke celah antar-batang saat pintu menutup. Latihan: tandai 3 titik pinch point utama pada mekanisme pompa angguk atau wiper.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi keselamatan mesin lengkap (risk assessment ISO 12100) berada pada rumpun Rekayasa Keselamatan.</p>
  <h4>Keterkaitan</h4><p>Memenuhi standar disiplin Teknik Mesin mengenai keselamatan pengguna dan operator (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Memasang tautan logam bertepi tajam tanpa cover pengaman pada produk konsumen yang dioperasikan tangan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi perbandingan desain dan ringkasan gambar kerja awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada evaluasi perbandingan desain dan ringkasan gambar kerja awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum perbandingan kuantitatif kedua studi kasus ke dalam spesifikasi ringkas siap diteruskan ke tahap perancangan elemen mesin.</p>
  <h4>Poin bahasan</h4><p>Perbandingan: kelas Grashof, jumlah tautan/sendi, sudut kerja, γ_min, material yang disarankan (baja karbon ringan / paduan aluminium / polimer bertulang serat), dan kebutuhan toleransi pin.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel ringkas spesifikasi: {Mekanisme, Kelas, L₁–L₄, Gerak/Ψ, γ_min, Material, Pengaman}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi seluruh angka dimensi dan sudut telah melalui uji silang. 2. Cantumkan material awal yang sesuai beban inersia dan lingkungan (mis. tahan korosi untuk area hujan wiper). 3. Serahkan spesifikasi ke perancang elemen mesin untuk hitungan kekuatan pin dan baut (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ringkasan wiper menetapkan kelas GCRR (180/60/165/90 mm), γ_min = 41,4°, baja berlapis seng/bushing perunggu, sedangkan engsel kap menetapkan kelas non-Grashof, baja tahan karat dengan toleransi lubang ±0,2 mm. Latihan: tambahkan kolom perkiraan risiko kegagalan utama untuk kedua mekanisme.</p>
  <h4>Batas Cakupan</h4><p>Gambar kerja detail manufaktur (GD&amp;T penuh) dirujuk ke rumpun Gambar Teknik dan CAD.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 14 sebelum masuk ke latihan komputasi γ_min Bab 15 (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan sketsa tanpa toleransi jarak lubang maupun keterangan lingkungan operasi (basah/panas/berdebu).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Analisis Sudut Transmisi Terkecil Satu Putaran Engkol</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca melakukan audit sudut transmisi γ sepanjang satu putaran engkol penuh (0°–360°) secara analitik dan grafis, termasuk pemetaan grafik γ(θ₂), identifikasi γ_min, serta strategi perbaikan dimensi tautan.</p>
  <details>
  <summary><h3>A. Formulasi fungsi sudut transmisi γ(θ₂) pada satu siklus penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada formulasi fungsi sudut transmisi γ(θ₂) pada satu siklus penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan trigonometri sudut transmisi γ sebagai fungsi kontinu dari sudut engkol θ₂ untuk penelusuran siklus penuh 0°–360°.</p>
  <h4>Poin bahasan</h4><p>Diagonal instan d(θ₂) antara pin A dan pivot O₄; aplikasi Hukum Kosinus pada segitiga O₂AO₄ dan segitiga ABO₄; rentang θ₂ penuh 0°–360° dengan langkah evaluasi 15° atau 30°.</p>
  <h4>Definisi &amp; notasi</h4><p>d²(θ₂) = L₁² + L₂² − 2L₁L₂ cos θ₂; cos γ(θ₂) = [L₃² + L₄² − d²(θ₂)]/(2L₃L₄); γ_lancip = min(γ, 180° − γ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan L₁–L₄ yang lolos syarat Grashof. 2. Hitung d²(θ₂) untuk setiap titik sampel θ₂. 3. Hitung γ(θ₂) = arccos(...) dan konversi ke sudut lancip γ_lancip ∈ [0°, 90°]. 4. Verifikasi kedua nilai ekstrem di θ₂ = 0° dan θ₂ = 180° (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme crank-rocker L₁ = 150 mm, L₂ = 50 mm, L₃ = 140 mm, L₄ = 100 mm: saat θ₂ = 0°, d_min = 100 mm sehingga cos γ₁ = (19.600 + 10.000 − 10.000)/28.000 = 0,7000 ⇒ γ₁ = 45,6°; saat θ₂ = 180°, d_max = 200 mm sehingga cos γ₂ = (29.600 − 40.000)/28.000 = −0,3714 ⇒ γ₂ = 111,8° (lancip 68,2°). Latihan: hitung γ pada θ₂ = 90° dan bandingkan apakah nilainya berada di antara 45,6° dan 68,2°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sudut tekanan pada mekanisme bubungan (cam) maupun roda gigi.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 5.B dan menjadi fondasi grafik audit pada Subbab 15.B (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut transmisi lancip hanya bisa terjadi pada θ₂ = 180° tanpa memeriksa apakah γ₁ di θ₂ = 0° justru lebih kecil.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun tabel evaluasi dan kurva γ(θ₂) untuk deteksi titik kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyusun tabel evaluasi dan kurva γ(θ₂) untuk deteksi titik kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun tabel perhitungan sistematis dan membaca profil kurva γ(θ₂) guna memastikan tidak ada zona kemacetan tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Kolom tabel {θ₂ (°), d (mm), cos γ, γ (°), γ_lancip (°), status aman}; penandaan pita batas kritis 40° dan pita merah 30°; pemeriksaan kelanjutan cabang (open vs crossed).</p>
  <h4>Definisi &amp; notasi</h4><p>Δθ₂ = 30° menghasilkan 13 baris evaluasi (0°–360°); batas praktis industri γ_min ≥ 40° (atau ≥ 30° untuk beban ringan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat tabel 13 baris (langkah 30°). 2. Isi kolom d dan γ_lancip lalu plot sumbu mendatar θ₂ terhadap sumbu tegak γ_lancip. 3. Tandai garis batas horizontal 40°. 4. Pastikan seluruh titik berada di atas garis batas atau tandai rentang sudut berbahaya (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data Subbab 15.A (150/50/140/100 mm), saat θ₂ = 90°, d² = 150² + 50² = 25.000 mm² ⇒ d = 158,1 mm, cos γ = (29.600 − 25.000)/28.000 = 0,1643 ⇒ γ = 80,5°; seluruh kurva berada di pita aman 45,6°–90°. Latihan: lengkapi tabel untuk θ₂ = 60° dan θ₂ = 120° serta tandai nilai maksimum γ.</p>
  <h4>Batas Cakupan</h4><p>Otomasi grafik berbasis skrip pemrograman Python atau spreadsheet lanjutan dibahas di luar cakupan buku teks cetak ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan formulasi Subbab 15.A dengan interpretasi kualitas gaya Subbab 5.C (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Mengambil langkah evaluasi terlalu kasar (mis. hanya 0°, 90°, 180°) sehingga gagal memverifikasi titik puncak kurva di dekat 90°.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan γ_min dengan penggandaan gaya pin dan keausan bushing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan γ_min dengan penggandaan gaya pin dan keausan bushing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara kuantitatif bagaimana penurunan γ_min memperbesar komponen gaya radial yang membebani bantalan tanpa menghasilkan torsi berguna.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi gaya batang penghubung F₃ menjadi komponen tangensial F_t = F₃ sin γ (menghasilkan torsi rocker T₄ = F_t L₄) dan komponen radial F_r = F₃ cos γ (beban tekan/tarik murni pada pin O₄).</p>
  <h4>Definisi &amp; notasi</h4><p>F₃ = T₄ / (L₄ sin γ); faktor amplifikasi gaya FA = 1 / sin γ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan torsi beban kerja T₄ yang dibutuhkan rocker. 2. Hitung gaya batang F₃ pada γ = 90° sebagai acuan dasar. 3. Hitung ulang F₃ pada γ_min aktual. 4. Evaluasi lonjakan tegangan pin dan keausan bushing menggunakan rasio FA = 1/sin γ_min (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada γ = 90°, FA = 1,00; pada γ = 45,6° (Subbab 15.A), FA = 1,40 (+40% gaya pin); pada γ = 25°, FA = 2,37 (+137% gaya pin!). Latihan: jika T₄ = 40 N·m dan L₄ = 100 mm, hitung gaya batang F₃ pada γ = 40° dan γ = 20°.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan umur fatik bantalan gelinding (L₁₀) dan analisis pelumasan hidrodinamik dirujuk ke rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan sudut geometri γ_min ke konsekuensi mekanis nyata bagi perancang komponen (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Memilih motor lebih besar untuk mengatasi mekanisme seret akibat γ_min = 18° padahal perbaikan geometri tautan jauh lebih murah dan aman.</p>
  </details>
  <details>
  <summary><h3>D. Strategi iterasi panjang tautan untuk menaikkan γ_min</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi iterasi panjang tautan untuk menaikkan γ_min.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penyesuaian dimensi L₁–L₄ yang terarah agar γ_min naik melewati ambang 40° tanpa merusak syarat sudut ayun Ψ yang diinginkan.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas perubahan terhadap L₂ (memperkecil L₂ menurunkan rentang d_max − d_min), L₄ (menyesuaikan simetri sudut), dan rasio L₃/L₁; trade-off antara γ_min tinggi dan ruang gerak kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang variasi diagonal Δd = d_max − d_min = 2L₂; target perbaikan γ_min ≥ 40° sambil menjaga ΔΨ ≤ ±3°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi posisi penyumbang γ_min (θ₂ = 0° atau 180°). 2. Jika γ₁ terlalu kecil, tingkatkan L₃ atau L₄ secara moderat. 3. Jika γ₂ terlalu kecil, kurangi L₂ atau tingkatkan L₄. 4. Uji ulang Grashof, Ψ, dan γ_min setelah setiap perubahan (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme gagal (180/70/145/90 mm), d_max = 250 mm memberi cos γ₂ = (21.025 + 8.100 − 62.500)/26.100 = −1,279 (bahkan tidak bisa dirakit!). Dengan memperbesar L₄ menjadi 110 mm dan L₃ = 165 mm, d_max = 250 memberi cos γ₂ = (27.225 + 12.100 − 62.500)/36.300 = −0,638 ⇒ γ₂ = 129,7° (lancip 50,3°). Latihan: uji berapa nilai γ₁ pada desain revisi (180/70/165/110 mm).</p>
  <h4>Batas Cakupan</h4><p>Optimasi multi-objektif non-linier menggunakan algoritma genetika atau pemrograman kuadratik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil audit Bab 15.B–C dengan sintesis revisi praktis (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Mengubah satu panjang tautan secara acak tanpa memeriksa ulang apakah mekanisme masih lolos uji perakitan S + L ≤ P + Q.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mandiri audit γ_min dan daftar periksa kelulusan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan mandiri audit γ_min dan daftar periksa kelulusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuntaskan satu kasus audit sudut transmisi lengkap untuk membuktikan penguasaan evaluasi satu putaran engkol.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi uji mandiri untuk dua set mekanisme berbeda (pompa langkah pendek vs tuas ayun lebar); kriteria kelulusan: Grashof benar, γ₁ dan γ₂ akurat, rekomendasi perbaikan terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus uji A: (L₁=200, L₂=65, L₃=185, L₄=115) mm; Kasus uji B: (L₁=160, L₂=60, L₃=140, L₄=95) mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Klasifikasikan kelas Grashof masing-masing kasus. 2. Hitung d_min, d_max, γ₁, γ₂, dan γ_min. 3. Hitung faktor amplifikasi gaya FA = 1/sin γ_min. 4. Berikan keputusan Lulus (≥ 40°) atau Revisi beserta satu usulan perubahan panjang (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Kasus A, S + L = 65 + 200 = 265 ≤ 185 + 115 = 300 (Grashof crank-rocker); d_min = 135 mm, d_max = 265 mm; cos γ₁ = (34.225 + 13.225 − 18.225)/42.550 = 0,6868 ⇒ γ₁ = 46,6°; cos γ₂ = (47.450 − 70.225)/42.550 = −0,5353 ⇒ γ₂ = 122,4° (lancip 57,6°). Jadi γ_min = 46,6° (LULUS). Latihan: selesaikan Kasus B secara lengkap dengan format sama.</p>
  <h4>Batas Cakupan</h4><p>Pengujian dinamika torsi inersia kecepatan tinggi berada pada buku kelanjutan seri Dinamika Mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan audit empat batang murni sebelum memperluas ke mekanisme enam batang pada Bab 16 (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan satuan mm dan derajat pada laporan evaluasi atau melewatkan pemeriksaan faktor amplifikasi gaya FA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengantar Mekanisme Enam Batang sebagai Gabungan Dua Rantai Empat Batang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan rantai kinematika enam batang planar berderajat kebebasan satu (M = 1) sebagai perluasan alami dari rantai empat batang, membedakan topologi Watt dan Stephenson, serta merancang peta 15 pusat sesaatnya.</p>
  <details>
  <summary><h3>A. Kriteria Kutzbach dan alasan kebutuhan enam batang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kriteria kutzbach dan alasan kebutuhan enam batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan empat batang tidak lagi memadai dan memverifikasi bahwa rantai enam batang dengan 7 sendi pin tetap memiliki satu derajat kebebasan (M = 1).</p>
  <h4>Poin bahasan</h4><p>Keterbatasan mekanisme empat batang (mis. sulit menghasilkan dwell panjang atau dua keluaran gerak terkoordinasi); struktur biner (4 batang) dan terner (2 batang) dalam rantai enam batang; rumus Kutzbach planar.</p>
  <h4>Definisi &amp; notasi</h4><p>M = 3(n − 1) − 2j₁ − j₂; untuk n = 6, j₁ = 7, j₂ = 0 ⇒ M = 3(5) − 2(7) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi jumlah batang biner dan terner (tidak ada batang kuaterner pada rantai enam batang M = 1). 2. Verifikasi Σ batang = 6 dan Σ sendi pin = 7. 3. Pastikan tidak ada sub-rantai terkunci (M_lokal = 0) seperti segitiga kaku tak sengaja (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4 batang biner (2 sendi masing-masing) + 2 batang terner (3 sendi masing-masing) memberi total ujung sendi = 4(2) + 2(3) = 14 ujung = 7 sendi pin penuh, sehingga M = 15 − 14 = 1. Latihan: uji apakah 3 batang biner + 3 batang terner mungkin membentuk mekanisme enam batang M = 1 (hitung total ujung sendi).</p>
  <h4>Batas Cakupan</h4><p>Analisis topologi rantai delapan batang atau mekanisme spasial berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus Mobilitas Subbab 1.C menuju topologi mekanisme majemuk (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan dua batang terner beserta satu batang biner membentuk loop segitiga sehingga sistem terkunci (struktur kaku lokal).</p>
  </details>
  <details>
  <summary><h3>B. Topologi Watt vs Stephenson berdasarkan susunan batang terner</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada topologi watt vs stephenson berdasarkan susunan batang terner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tepat rantai enam batang Watt dan Stephenson serta mengenali inversi utamanya dalam mesin industri.</p>
  <h4>Poin bahasan</h4><p>Rantai Watt (dua batang terner terhubung langsung oleh satu sendi pin: Watt I, Watt II); rantai Stephenson (dua batang terner terpisah oleh batang-batang biner: Stephenson I, II, III).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah topologi dasar enam batang: 2 (Watt dan Stephenson); total inversi berbeda: 2 inversi Watt + 3 inversi Stephenson = 5 mekanisme enam batang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai kedua batang terner pada diagram kinematika. 2. Jika kedua batang terner berbagi satu sendi pin langsung ⇒ klasifikasikan sebagai Watt. 3. Jika tidak berbagi sendi pin langsung ⇒ klasifikasikan sebagai Stephenson. 4. Tentukan batang mana yang dijadikan rangka tetap (ground) untuk menetapkan nomor inversinya (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme penggerak dua pintu paralel atau tuas kemudi seri sering memakai Watt II (dua loop empat batang disusun seri). Mekanisme dwell berbasis kurva coupler menggunakan Stephenson III. Latihan: gambarkan sketsa kerangka dasar Watt I dan Stephenson III lalu lingkari kedua batang ternernya.</p>
  <h4>Batas Cakupan</h4><p>Derivasi enumerasi graf kinematika lengkap (metode Crossley/Grübler) diserahkan pada mata kuliah Kinematika Lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembacaan peta gerak enam batang sebelum menghitung pusat sesaat Subbab 16.C (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Salah mengira Watt dan Stephenson dibedakan oleh jumlah batang padahal keduanya sama-sama memiliki 6 batang dan 7 sendi pin.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan 15 pusat sesaat dengan lingkaran Kennedy untuk enam batang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemetaan 15 pusat sesaat dengan lingkaran kennedy untuk enam batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah pusat sesaat pada mekanisme enam batang dan memetakan urutan pencarian pusat sesaat yang tidak dapat dilihat langsung.</p>
  <h4>Poin bahasan</h4><p>Jumlah pasangan batang N = n(n − 1)/2 = 6(5)/2 = 15 pusat sesaat; 7 pusat sesaat primer (pada 7 sendi pin); 8 pusat sesaat sekunder yang dicari lewat perpotongan garis Kennedy.</p>
  <h4>Definisi &amp; notasi</h4><p>N = 15 titik IC; n_primer = 7; n_sekunder = 8; titik sudut pada poligon/lingkaran Kennedy berjumlah 6 titik (1–6).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar lingkaran dengan 6 simpul berlabel 1 sampai 6. 2. Tarik 7 tali busur penuh untuk ketujuh sendi pin fisik. 3. Cari tali busur kosong yang membentuk diagonal bersama dua segitiga tertutup. 4. Tarik dua garis kolinear di diagram mekanisme untuk mendapatkan perpotongan IC baru; ulangi hingga 15 titik lengkap (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada konfigurasi Watt II (loop 1-2-3-4 dan loop 1-4-5-6), IC₁₄ langsung ditemukan dari loop pertama, lalu digunakan sebagai jembatan penghubung untuk menemukan kecepatan masukan pada loop kedua (batang 5 dan 6). Latihan: gambar lingkaran Kennedy untuk Watt I dan identifikasi 3 IC sekunder pertama yang dapat dicari.</p>
  <h4>Batas Cakupan</h4><p>Metode matriks analitik untuk menemukan pusat sesaat mekanisme kompleks tidak dicakup dalam buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung metode Subbab 6.D pada mekanisme n = 6 (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis bantu sembarang tanpa memverifikasi bahwa kedua segitiga di dalam lingkaran Kennedy benar-benar berbagi sisi target.</p>
  </details>
  <details>
  <summary><h3>D. Strategi dekomposisi menjadi dua loop empat batang berurutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi dekomposisi menjadi dua loop empat batang berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis posisi dan kecepatan mekanisme enam batang dengan memecahnya menjadi dua sub-masalah empat batang yang diselesaikan secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Urutan solusi seri (Watt II, Stephenson III): keluaran sudut/kecepatan loop pertama (mis. rocker batang 4 atau titik coupler C) menjadi masukan langsung bagi loop kedua (batang 5 dan 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Loop 1: (O₂–A–B–O₄) → output θ₄, ω₄ atau v_C; Loop 2: input dari Loop 1 → output θ₆, ω₆.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi sub-rantai empat batang pertama yang memuat engkol penggerak dan rangka tetap. 2. Selesaikan posisi dan kecepatan Loop 1 memakai metode Bab 3 &amp; 8. 3. Gunakan hasil titik sambung atau sudut output Loop 1 sebagai input Loop 2. 4. Periksa konsistensi skala gambar pada kedua loop (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin pemotong karton tipe Stephenson III, titik coupler C dari empat batang bawah menggerakkan link penghubung 5 menuju pisau ayun 6; gerak dwell pendek terjadi ketika titik C melewati busur lingkaran yang berpusat di titik engsel pisau saat berhenti. Latihan: uraikan mekanisme engsel bagasi mobil enam batang menjadi Loop 1 dan Loop 2.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme enam batang non-serial (loop terkopel serentak seperti Stephenson II) membutuhkan penyelesaian persamaan simultan yang berada di luar cakupan bab pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kemampuan analisis empat batang Bab 3–13 sebagai blok bangunan sistem lebih besar (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan Loop 2 terlebih dahulu padahal kecepatan titik penghubung belum diketahui dari Loop 1.</p>
  </details>
  <details>
  <summary><h3>E. Contoh aplikasi enam batang: mekanisme dwell dan pengangkat industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada contoh aplikasi enam batang: mekanisme dwell dan pengangkat industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi keunggulan fungsional mekanisme enam batang dibanding empat batang pada kasus nyata otomasi industri dan mesin kemasan.</p>
  <h4>Poin bahasan</h4><p>Single-dwell (berhenti sejenak satu kali per putaran engkol) menggunakan busur coupler hampir melingkar; penguatan gaya mekanis tinggi pada alat penjepit (toggle-compound press) dua tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi dwell dinyatakan dalam rentang sudut engkol Δθ₂_dwell (mis. 40°–60°); variasi gerak output selama dwell toleransi ≤ 0,5 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan kebutuhan jeda kerja (dwell) atau lintasan bertahap mesin. 2. Pilih coupler curve yang memiliki ruas mendekati busur lingkaran (jari-jari R_c) atau garis lurus (Subbab 11.B). 3. Pasang batang penghubung 5 sepanjang R_c dari titik coupler ke tuas output 6. 4. Uji toleransi simpangan selama rentang dwell (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin pengisian botol otomatis, lengan pengisi menggunakan mekanisme dwell enam batang agar nozel berhenti selama ~50° putaran engkol di atas leher botol untuk proses injeksi cairan tanpa menghentikan poros motor utama. Latihan: sebutkan dua keuntungan mekanisme dwell enam batang dibanding sistem motor stepper untuk lini produksi berkecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Sintesis cam-follower sebagai alternatif penghasil dwell presisi tinggi dirujuk ke buku Mekanisme Bubungan pada rumpun yang sama.</p>
  <h4>Keterkaitan</h4><p>Menutup perluasan enam batang sebelum membandingkan ketelitian metode pusat sesaat vs poligon kecepatan pada Bab 17 (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan dwell absolut (0,000 mm) dari mekanisme taut murni padahal selalu ada deviasi kecil dari busur lingkaran sejati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Perbandingan Metode Pusat Sesaat vs Poligon Kecepatan untuk ω₄ dan v_P</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara langsung dua metode grafis-analitik utama—metode pusat sesaat (IC) dan metode poligon kecepatan relatif—dari segi jumlah langkah, informasi yang dihasilkan, potensi kesalahan, dan kriteria pemilihan di lapangan.</p>
  <details>
  <summary><h3>A. Studi komparatif perhitungan ω₄ pada satu konfigurasi yang sama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi komparatif perhitungan ω₄ pada satu konfigurasi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan sudut rocker ω₄ pada satu mekanisme empat batang yang sama menggunakan metode pusat sesaat dan metode poligon kecepatan, lalu memverifikasi kesamaan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Data tunggal crank-rocker (L₁–L₄, θ₂, ω₂); solusi jalur 1 via rasio jarak ke I₂₄; solusi jalur 2 via poligon kecepatan vektor (v_A, v_B/A, v_B); pemeriksaan deviasi relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur IC: ω₄ = ω₂ · (I₁₂I₂₄)/(I₁₄I₂₄); Jalur Poligon: ω₄ = v_B / L₄; Δ% = |ω₄,IC − ω₄,pol|/ω₄,pol × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar konfigurasi mekanisme berskala tepat satu kali. 2. Kerjakan Jalur IC untuk mendapatkan ω₄ beserta arah putar. 3. Kerjakan Jalur Poligon pada kertas terpisah untuk memperoleh v_A, v_B/A, dan v_B lalu hitung ω₄. 4. Bandingkan kedua nilai; target selisih ≤ 2% pada gambar manual teliti (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada L₁ = 160, L₂ = 50, L₃ = 140, L₄ = 110 mm dengan θ₂ = 60° dan ω₂ = 10 rad/s CCW, hasil analitik referensi cabang terbuka memberi θ₃ = 28,17°, θ₄ = 96,04°, dan ω₄ = 10 × (50/110) × sin(28,17° − 60°)/sin(28,17° − 96,04°) ≈ 2,59 rad/s CCW (cabang menyilang memberi −4,08 rad/s CW); pengukuran gambar teliti via IC memberi ~2,57 rad/s dan poligon memberi ~2,61 rad/s (selisih ≈ 1,5%). Latihan: terapkan kedua metode pada θ₂ = 120° dan periksa tanda arah putar ω₄ (apakah berbalik arah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode aljabar bilangan kompleks yang dijelaskan pada buku lanjutan dinamika mekanisme.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode Bab 6–8 (IC) dan pengingat vektor Buku 47 untuk audit silang mandiri (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Menyalin hasil metode pertama ke metode kedua sehingga fungsi pemeriksaan silang (cross-check) menjadi tidak bermakna.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan kecepatan titik coupler P: efektivitas I₁₃ vs metode bayangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menentukan kecepatan titik coupler p: efektivitas i₁₃ vs metode bayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi dan ketelitian pencarian vektor kecepatan v_P pada titik coupler sembarang memakai I₁₃ terhadap metode bayangan kecepatan (velocity image).</p>
  <h4>Poin bahasan</h4><p>Jalur IC memakai jari-jari putar P–I₁₃ dan ω₃ = v_A / (A–I₁₃); jalur poligon memakai segitiga kecepatan mirip a–b–p terhadap segitiga fisik A–B–P (teorema bayangan kecepatan).</p>
  <h4>Definisi &amp; notasi</h4><p>v_P = ω₃ · (P–I₁₃) ⊥ (P–I₁₃); kesebangunan segitiga poligon: Δabp ∼ ΔABP (orientasi sudut yang sama).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk mencari kecepatan 1 titik coupler saja pada satu posisi, ukur jarak P–I₁₃ dari gambar dan hitung v_P langsung. 2. Jika harus mencari kecepatan 3–5 titik sekaligus pada batang penghubung yang sama, gunakan poligon dengan bayangan segitiga Δabp. 3. Pastikan arah rotasi puncak p terhadap garis a–b identik dengan orientasi P terhadap A–B (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada batang penghubung dengan pin A, B dan titik lengan pemotong P membentuk segitiga 30°, metode IC langsung menemukan arah dan besar v_P tanpa menggambar segitiga poligon tambahan; namun ketika mengevaluasi 4 titik semprot berbeda sekaligus, bayangan poligon jauh lebih ringkas dan tidak mengotori sketsa mekanisme. Latihan: gambar bayangan kecepatan titik P dan verifikasi arahnya tegak lurus terhadap garis P–I₁₃.</p>
  <h4>Batas Cakupan</h4><p>Analisis percepatan Coriolis untuk sendi geser pada coupler berada di luar lingkup perbandingan ini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan sinergi antara Subbab 7.C (kecepatan coupler via IC) dan analisis kinematika grafis klasik (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Membalik orientasi segitiga bayangan p ke sisi berlawanan dari garis a–b sehingga arah vektor kecepatan v_P meleset jauh.</p>
  </details>
  <details>
  <summary><h3>C. Kelebihan dan keterbatasan metode pusat sesaat (IC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kelebihan dan keterbatasan metode pusat sesaat (ic).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara objektif kondisi di mana metode pusat sesaat unggul mutlak maupun saat ia kehilangan kepraktisan.</p>
  <h4>Poin bahasan</h4><p>Keunggulan: sangat cepat untuk satu variabel skalar (ω₄ atau v_P tunggal), tidak memerlukan skala poligon vektor terpisah, memberi intuisi visual titik diam sesaat. Keterbatasan: tidak langsung menghasilkan percepatan (a ≠ α × r karena pusat sesaat terus berpindah!), serta sensitif saat dua batang hampir sejajar sehingga I₁₃ atau I₂₄ jauh di luar kertas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi rawan singularitas grafis: sudut perpotongan dua garis proyeksi φ kurang dari 15° (titik IC melayang jauh).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa dulu sudut perpotongan kedua garis pembentuk I₁₃ dan I₂₄. 2. Jika sudut ≥ 20° dan titik jatuh di dalam area gambar, pilih metode IC. 3. Jika target meliputi analisis percepatan linear/sudut, segera alihkan ke metode vektor poligon atau analitik (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada posisi crank-rocker saat engkol O₂A sejajar dengan batang rocker O₄B, I₁₃ tidak dapat ditemukan secara grafis di kertas A4 karena terletak di tak hingga (∞). Saat itu, ω₃ = 0 dan batang 3 mengalami gerak translasi murni (v_A = v_B). Latihan: sebutkan mengapa rumus a_P = α₃ × r_{P/I₁₃} secara umum SALAH jika diterapkan pada pusat sesaat kecepatan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lengkap pusat sesaat percepatan (inflection circle/Bresse circle) berada di luar lingkup buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi analisis batas ketelitian pusat sesaat pada Bab 20.A (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Memakai titik I₁₃ untuk menghitung percepatan titik P seolah-olah I₁₃ merupakan engsel tetap yang tidak bergerak terhadap rangka.</p>
  </details>
  <details>
  <summary><h3>D. Kelebihan dan keterbatasan metode poligon kecepatan relatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kelebihan dan keterbatasan metode poligon kecepatan relatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi ruang lingkup penggunaan metode poligon kecepatan ketika dibutuhkan data lengkap vektor relatif maupun persiapan menuju analisis percepatan.</p>
  <h4>Poin bahasan</h4><p>Keunggulan: selalu menghasilkan seluruh kecepatan relatif (v_B/A, v_C/B), mudah dilanjutkan langsung ke poligon percepatan (karena komponen normal a_n = v_rel² / L memakai hasil poligon kecepatan), bebas masalah titik IC di tak hingga. Keterbatasan: butuh ruang kertas dua kali lipat dan rentan akumulasi galat skala bila banyak tautan.</p>
  <h4>Definisi &amp; notasi</h4><p>a_{B/A}^n = (v_{B/A})² / L₃; ketelitian grafis tipikal poligon manual ±1%–3%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan poligon kecepatan setiap kali tugas menuntut analisis percepatan setelahnya. 2. Pilih skala kecepatan yang mengisi minimal 60% lebar area gambar guna menekan galat baca penggaris. 3. Tandai asal kutub O_v secara tegas dan gunakan garis tebal khusus untuk vektor absolut (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada desain lengan pemukul cepat yang memerlukan gaya inersia dinamis (m·a_G), perancang harus memiliki vektor a_G sehingga lebih efisien membangun poligon kecepatan sejak awal dibanding mencari IC. Latihan: identifikasi tiga situasi kerja di mana poligon kecepatan lebih menguntungkan dibanding IC.</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika gaya inersia lanjutan (metode D'Alembert / matriks) dirujuk ke buku Dinamika Mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan pemilihan metode Bab 17.C dengan tabel keputusan praktis Subbab 17.E (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Memakai skala poligon terlalu kecil sehingga panjang vektor v_B/A hanya 8 mm dan galat pembacaan ±0,5 mm menimbulkan kesalahan lebih dari 6%.</p>
  </details>
  <details>
  <summary><h3>E. Matriks keputusan pemilihan metode untuk praktik rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada matriks keputusan pemilihan metode untuk praktik rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan keputusan cepat bagi teknisi dan mahasiswa untuk memilih metode IC, poligon kecepatan, atau perhitungan analitik sesuai kondisi masalah.</p>
  <h4>Poin bahasan</h4><p>Kriteria pemilihan: target output (ω₄ tunggal vs profil percepatan penuh), posisi tautan (normal vs hampir sejajar), jumlah iterasi sudut (1 posisi vs 360° penuh), dan ketersediaan perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: 1 posisi cepat → IC; lanjut percepatan → Poligon; evaluasi 360° penuh → Analitik/CAD.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tanyakan apakah hanya 1–2 kecepatan yang dicari pada 1 posisi (pilih IC). 2. Tanyakan apakah titik IC jatuh di luar lembar kerja (alihkan ke Poligon). 3. Tanyakan apakah perlu puluhan posisi untuk grafik atau optimasi (alihkan ke rumus analitik). 4. Lakukan audit silang kedua metode minimal pada 1 posisi kritis (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mengaudit cepat prototipe penjepit manual di bengkel hanya untuk memastikan kecepatan rahang pada posisi mengunci, metode IC selesai dalam 3 menit dengan penggaris. Namun saat mengoptimasi mesin pengemas berkecepatan 300 siklus/menit, model analitik/CAD wajib digunakan. Latihan: pilih metode paling tepat untuk 4 skenario tugas desain mekanisme yang berbeda dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan perangkat lunak MBS komersial spesifik tidak dievaluasi dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan metodologis Bab 17 sebelum masuk ke rasio waktu maju-mundur Bab 18 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu metode favorit untuk semua jenis masalah tanpa menimbang risiko singularitas dan kebutuhan data lanjutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Rasio Waktu Maju-Mundur (Quick-Return Ratio) dan Sintesis Offset Crank-Rocker</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme balik cepat (quick-return) pada crank-rocker tak simetris (offset), merumuskan hubungan sudut ketidakseimbangan δ dan rasio waktu Q, serta menyajikan prosedur sintesis geometris dan analitis lengkap.</p>
  <details>
  <summary><h3>A. Asal fisik ketidakseimbangan waktu pada crank-rocker offset</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada asal fisik ketidakseimbangan waktu pada crank-rocker offset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara geometris mengapa sudut sapuan maju (cutting/advance stroke) membutuhkan putaran engkol lebih besar daripada langkah balik (return stroke).</p>
  <h4>Poin bahasan</h4><p>Perbandingan posisi ekstrem inner/outer dead center yang tidak berjarak 180° pada putaran engkol ketika garis perpanjangan engkol dan batang penghubung tidak kolinear terhadap sumbu gerak tetap; sudut ketidakseimbangan δ.</p>
  <h4>Definisi &amp; notasi</h4><p>α + β = 360°; δ = |α − β| / 2 = |180° − β| (sehingga β = 180° − δ dan α = 180° + δ, serta sudut selisih α − β = 2δ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar lingkaran engkol berpusat di O₂ dengan jari-jari L₂. 2. Tandai dua posisi ekstrem B₁ dan B₂ rocker pada busur berpusat O₄ dengan jari-jari L₄. 3. Tarik garis lurus O₂B₁ dan O₂B₂ hingga memotong lingkaran engkol di A₁ dan A₂. 4. Ukur sudut putaran engkol maju α dan balik β (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika langkah potong maju memerlukan α = 210° putaran engkol dan langkah balik kosong hanya memerlukan β = 150°, maka sudut ketidakseimbangan adalah δ = 30°. Waktu maju 1,40 kali lebih lama dibanding waktu balik tanpa mengubah kecepatan motor! Latihan: periksa apakah crank-rocker segaris dengan O₂B₁ dan O₂B₂ simetris memiliki δ = 0° (Q = 1).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme quick-return tipe slotting/Whitworth menggunakan sendi geser dibahas dalam buku Slider-Crank dan Inversi (Buku 49).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan sintesis dua posisi Bab 10.D menuju desain gerak asimetris berproduktivitas tinggi (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan motor harus dibalik atau dipercepat secara elektronik untuk mendapatkan gerak balik cepat.</p>
  </details>
  <details>
  <summary><h3>B. Rasio waktu Q dan konversi target sudut α, β</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rasio waktu q dan konversi target sudut α, β.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai rasio waktu maju-mundur Q dari sudut engkol α dan β serta menyelesaikan kebalikannya dari target Q mesin produksi.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio waktu (Time Ratio / Quick-Return Ratio) Q = t_maju / t_balik = α / β dengan asumsi ω₂ konstan; rentang praktis mesin pemotong/pengumpan Q = 1,2–1,6.</p>
  <h4>Definisi &amp; notasi</h4><p>Q = α / β = (180° + δ) / (180° − δ); δ = 180° · (Q − 1)/(Q + 1); α = 360° · Q/(Q + 1); β = 360° / (Q + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan rasio Q yang diinginkan sesuai rasio kecepatan kerja terhadap kecepatan balik. 2. Hitung sudut ketidakseimbangan δ, sudut maju α, dan sudut balik β. 3. Pastikan ω₂ benar-benar konstan (beban motor/flywheel memadai). 4. Catat batas praktis: Q lebih dari 1,8 sering memicu γ_min turun tajam di bawah 40° (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk target Q = 1,50, δ = 180° × (0,5 / 2,5) = 36°; sehingga α = 216° dan β = 144° (cek: 216 + 144 = 360°, 216/144 = 1,50). Latihan: hitung α, β, dan δ untuk mesin gergaji ayun yang memerlukan Q = 1,35.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi kecepatan sudut motor menggunakan roda gila (flywheel) yang berada pada buku Dinamika Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung prosedur konstruksi grafis sintesis offset pada Subbab 18.C (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi α dan β sehingga mesin justru melangkah maju cepat (memotong terlalu cepat) dan kembali lambat.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur sintesis grafis offset crank-rocker (metode busur)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prosedur sintesis grafis offset crank-rocker (metode busur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun dimensi L₁, L₂, L₃, L₄ untuk spesifikasi target sudut ayun Ψ dan rasio waktu Q secara tepat di atas lembar gambar.</p>
  <h4>Poin bahasan</h4><p>Metode sintesis dua kedudukan ber-rasio waktu (timing synthesis) berdasarkan posisi titik B₁ dan B₂ yang terhubung ke poros O₂ pada sudut pertemuan α − 180° = δ (atau 180° − β).</p>
  <h4>Definisi &amp; notasi</h4><p>Input: L₄, Ψ, Q → δ = 180°(Q − 1)/(Q + 1). Sudut ΔB₁O₂B₂ = δ; konstruksi lokasi O₂ pada busur/lingkaran konstruksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar rocker O₄B₁ dan O₄B₂ sepanjang L₄ dengan sudut apit Ψ. 2. Hubungkan B₁–B₂. 3. Pada titik B₁ tarik garis konstruksi membentuk sudut (90° − δ) terhadap B₁B₂ dan buat garis sumbu tegak lurus B₁B₂ untuk menentukan pusat lingkaran konstruksi C (tempat titik O₂ bersemayam). 4. Pilih satu posisi O₂ pada busur tersebut agar jarak L₁ proporsional dan γ_min baik. 5. Ukur L₂ = (O₂B₂ − O₂B₁)/2 dan L₃ = (O₂B₂ + O₂B₁)/2 (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk L₄ = 100 mm, Ψ = 60°, dan Q = 1,25 (δ = 20°), B₁B₂ = 100 mm (segitiga sama sisi); titik O₂ dipilih di bagian kiri bawah busur yang berpotongan pada sudut 20° terhadap tali B₁B₂, menghasilkan sepasang nilai (L₁, L₂, L₃, L₄) unik yang menjamin Ψ = 60° dan Q = 1,25 tepat. Latihan: gambar ulang konstruksi untuk Ψ = 50° dan δ = 15°.</p>
  <h4>Batas Cakupan</h4><p>Optimasi memilih titik O₂ paling optimum di sepanjang busur lingkaran konstruksi menggunakan komputasi dibahas pada literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memperluas sintesis dua kedudukan simetris Subbab 10.D ke kasus asimetris berwaktu (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Salah arah saat mengukur sudut δ dari sisi dalam atau luar tali B₁B₂ sehingga mekanisme yang dihasilkan malah menghasilkan Q kurang dari 1 atau tidak bisa dirakit.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Grashof, arah putar engkol, dan audit γ_min desain quick-return</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada verifikasi grashof, arah putar engkol, dan audit γ_min desain quick-return.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan mekanisme offset hasil sintesis benar-benar dapat berputar penuh 360° dengan arah putaran engkol yang benar dan γ_min aman.</p>
  <h4>Poin bahasan</h4><p>Pentingnya arah putar motor (CW vs CCW) karena menukar arah putar membalik rasio waktu dari Q menjadi 1/Q; pengecekan ulang Grashof serta γ₁ dan γ₂ akibat sifat asimetris offset.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek 1: S + L ≤ P + Q; Cek 2: putaran engkol menempuh busur α saat rocker bergerak dari B₁ → B₂ (kerja); Cek 3: γ_min ≥ 40°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji syarat Grashof hasil ukur/hitung L₁–L₄. 2. Pastikan arah putaran motor CW atau CCW dicantumkan jelas pada gambar kerja (karena kebalikannya membuat langkah maju justru cepat!). 3. Hitung γ₁ dan γ₂ pada d_min dan d_max. 4. Bila γ_min kurang dari 40°, geser titik O₂ sepanjang busur konstruksi dan hitung ulang (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sebuah rancangan quick-return Q = 1,50, memutar motor berlawanan dari tanda panah gambar kerja menghasilkan langkah potong cepat 144° dan balik lambat 216° (Q_efektif = 0,67!). Hal ini sering memicu mata pisau patah saat produksi awal. Latihan: tentukan tanda panah arah putar engkol CW/CCW yang benar pada hasil sketsa Subbab 18.C.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi torsi lonjakan dinamis pada langkah balik cepat tidak dibahas secara mendalam di bab ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan hasil sintesis Bab 18.C kembali ke audit kendali mutu Bab 5 dan Bab 15 (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Lupa mencantumkan arah putar motor wajib pada gambar perakitan mekanisme quick-return.</p>
  </details>
  <details>
  <summary><h3>E. Latihan perancangan quick-return untuk mesin pemotong/pengumpan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan perancangan quick-return untuk mesin pemotong/pengumpan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan satu tugas desain offset crank-rocker lengkap mulai dari target produktivitas hingga tabel dimensi terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi industri ringan: mesin pengumpan pelat tipis (feeder) dengan gerak ayun Ψ = 45°, rasio waktu Q = 1,40, kecepatan poros 60 rpm (1 siklus/detik).</p>
  <h4>Definisi &amp; notasi</h4><p>Q = 1,40 ⇒ δ = 30°, α = 210°, β = 150°; waktu maju t_maju = 0,583 s, waktu balik t_balik = 0,417 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung δ, α, β, t_maju, dan t_balik. 2. Tetapkan panjang lengan pengumpan L₄ = 120 mm. 3. Konstruksi posisi O₂ dan tentukan L₁, L₂, L₃. 4. Laporkan uji Grashof, γ_min, serta arah putar wajib engkol (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan Ψ = 45° dan L₄ = 120 mm, panjang tali B₁B₂ = 2 × 120 × sin(22,5°) = 91,8 mm; waktu balik 0,417 s memberikan kecepatan rata-rata langkah balik 1,40× lebih cepat dari langkah dorong pelat. Latihan: evaluasi dampak jika target Q dinaikkan dari 1,40 ke 1,70 terhadap penurunan ruang gerak dan γ_min.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kontrol elektronik sensor posisi maupun pengaman listrik mesin feeder.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok desain kinematika fungsional sebelum studi kasus kendaraan dan industri Bab 19 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung durasi langkah maju/balik tanpa memverifikasi apakah ruang gerak O₂–A menabrak meja kerja atau braket pengumpan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Empat Batang pada Suspensi, Kemudi Ackermann, dan Pengunci Pintu Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan penerapan langsung mekanisme empat batang pada tiga sistem nyata bertekanan kerja tinggi: suspensi roda independen double-wishbone, geometri kemudi Ackermann, dan pengunci toggle pintu industri.</p>
  <details>
  <summary><h3>A. Suspensi roda independen double-wishbone sebagai mekanisme empat batang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada suspensi roda independen double-wishbone sebagai mekanisme empat batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan suspensi double-wishbone (SLA) kendaraan sebagai rantai empat batang planar dan membaca pengaruh panjang lengan terhadap sudut camber roda.</p>
  <h4>Poin bahasan</h4><p>Rangka sasis = L₁, lengan ayun bawah (lower control arm) = L₂, knuckle/spindle roda = L₃, lengan ayun atas (upper control arm) = L₄; mengapa lengan atas dibuat lebih pendek (Short-Long Arm / SLA) agar camber tetap negatif saat roda mengayun naik (jounce).</p>
  <h4>Definisi &amp; notasi</h4><p>Δθ₃ = perubahan sudut camber roda; pusat sesaat badan roda terhadap sasis I₁₃ = Instant Center suspensi; Roll Center (RC) dari perpotongan garis kontak ban ke I₁₃.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar penampang depan satu roda beserta titik engsel lengan atas-bawah. 2. Identifikasi titik I₁₃ (perpotongan perpanjangan kedua lengan wishbone). 3. Tarik garis dari titik pusat tapak ban (contact patch) menuju I₁₃; perpotongannya dengan sumbu tengah kendaraan adalah tinggi Roll Center. 4. Analisis arah perubahan camber saat roda bergerak naik 50 mm (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suspensi SLA dengan lengan atas 25% lebih pendek dari lengan bawah, saat mobil menikung dan bodi miring, sisi luar suspensi tertekan sehingga ban memperoleh camber negatif ringan (~−0,5° sampai −1,5°), mempertahankan kontak tapak ban lebih rata dengan aspal. Latihan: sketsa apa yang terjadi pada sudut camber jika kedua lengan sama panjang dan sejajar (parallelogram).</p>
  <h4>Batas Cakupan</h4><p>Analisis pegas koil, peredam kejut (damper), dan dinamika kendali penuh kendaraan dibahas pada rumpun Teknik Otomotif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep pusat sesaat Bab 6–7 dan inversi empat batang pada otomotif nyata (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua lengan suspensi double-wishbone harus sejajar dan sama panjang pada semua jenis mobil penumpang.</p>
  </details>
  <details>
  <summary><h3>B. Geometri kemudi Ackermann untuk menghindari selip ban saat berbelok</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada geometri kemudi ackermann untuk menghindari selip ban saat berbelok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi kinematika Ackermann menggunakan mekanisme empat batang trapesium kemudi dan mengevaluasi perbedaannya terhadap roda paralel.</p>
  <h4>Poin bahasan</h4><p>Trapesium kemudi (poros depan = L₁, kedua steering arm = L₂ dan L₄ sama panjang, tie-rod = L₃ lebih pendek dari L₁); syarat semua sumbu roda berpotongan di satu titik pusat belok sesaat (Instant Center kendaraan).</p>
  <h4>Definisi &amp; notasi</h4><p>cot δ_o − cot δ_i = W / L_wb (dengan δ_i = sudut belok roda dalam, δ_o = sudut belok roda luar, W = lebar jarak kingpin, L_wb = jarak sumbu roda/wheelbase).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan jarak sumbu roda L_wb dan lebar jarak kingpin W kendaraan. 2. Tetapkan target sudut belok roda dalam δ_i (mis. 35°). 3. Hitung sudut ideal roda luar δ_o dengan persamaan Ackermann. 4. Bandingkan hasil trapesium empat batang aktual terhadap nilai ideal tersebut (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mobil kota dengan L_wb = 2.500 mm dan W = 1.400 mm (W/L_wb = 0,56), bila roda dalam berbelok δ_i = 30° (cot 30° = 1,732), maka cot δ_o = 1,732 + 0,560 = 2,292 ⇒ δ_o = 23,6°. Selisih sudut 6,4° ini mencegah ban menyeret aspal saat parkir. Latihan: hitung sudut δ_o ideal jika δ_i = 40°.</p>
  <h4>Batas Cakupan</h4><p>Efek slip angle ban elastis pada kecepatan tinggi dan mekanisme rack-and-pinion modern berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran pusat sesaat kecepatan pada keselamatan belok dan keausan ban (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan tie-rod tepat sama panjang dengan jarak kingpin sehingga kedua roda selalu berbelok paralel dan ban luar menggerus permukaan jalan saat belok tajam.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme pengunci pintu industri dan klem toggle over-center</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme pengunci pintu industri dan klem toggle over-center.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme pengunci pintu ruang uji/lemari listrik berbasis posisi toggle over-center agar pintu tetap terkunci mandiri di bawah tekanan internal.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi empat batang non-Grashof / triple-rocker saat dua tautan melewati garis lurus (posisi singular/dead center) lalu bertumpu pada pembatas mekanis (over-center stop 3°–5°); prinsip penguncian sendiri (self-locking).</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut over-center Δθ_lock ≈ 2°–5° melewati posisi kolinear (θ = 180°); rasio gaya jepit teoretis MA = F_jepit / F_tangan → tinggi saat mendekati kolinear.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan gaya dorong balik dari segel karet pintu atau tekanan dalam ruang. 2. Susun batang engkol dan batang penghubung agar hampir segaris saat pintu menutup penuh. 3. Tambahkan sudut henti berlebih 3° terhadap garis lurus sehingga gaya balik pintu justru menekan tuas ke stopper, bukan membuka pintu. 4. Sediakan pegangan ergonomis dan ruang bebas jari (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pintu ruang dingin (cold room) atau klem meja las (toggle clamp), dorongan tangan ~40 N di gagang menghasilkan gaya tekan ratusan newton ke segel karet karena jarak lengan efektif menuju nol di dekat posisi segaris; getaran mesin tidak dapat membukanya tanpa tarikan sengaja ke arah berlawanan. Latihan: hitung keuntungan mekanis ideal bila sudut tautan masih 6° sebelum segaris dibanding 3°.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kekuatan lentur baut pin dan sertifikasi ruang bertekanan tinggi merujuk ke standar ASME/EN pada rumpun Elemen Mesin dan Bejana Tekan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan posisi toggle Bab 5.D secara sengaja sebagai fitur keamanan penguncian (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan stopper tepat 1° sebelum posisi kolinear sehingga getaran ringan langsung melepaskan kuncian pintu.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi toleransi lubang, keausan pin, dan kelonggaran (backlash)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada evaluasi toleransi lubang, keausan pin, dan kelonggaran (backlash).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi bagaimana toleransi manufaktur dan keausan pin pada suspensi, kemudi, dan pengunci memengaruhi keakuratan fungsi mekanisme.</p>
  <h4>Poin bahasan</h4><p>Pengaruh kelonggaran radial (radial clearance c) pada 4 sendi pin terhadap total kelonggaran ujung (play/backlash); pemilihan material tahan aus (bushing perunggu, polimer PTFE/POM, atau baja keras) sesuai kondisi lingkungan kerja (debu, air, garam jalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi gerak ujung tipikal ≈ akumulasi kelonggaran 4 sendi pin (skenario terburuk Δ_play ≈ Σ c_i · faktor tuas).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi beban statis/dinamis dan kondisi lingkungan (basah/kering/berdebu). 2. Tetapkan suaian lubang-poros sesuai standar ISO (mis. H7/g6 untuk pin presisi berpelumas, celah lebih longgar untuk pengunci pintu debu). 3. Rencanakan jadwal inspeksi keausan pin pada titik beban tertinggi (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme kemudi Ackermann, kelonggaran 0,25 mm di tiap ujung tie-rod dan sendi kingpin dapat memicu gerak bebas setir yang terasa jelas oleh pengemudi serta memicu keausan ban tidak merata (feathering). Sebaliknya pada engsel pintu pagar gudang, toleransi ±0,5 mm dengan pin baja berlapis seng sudah sangat memadai. Latihan: identifikasi bagian mana dari ketiga kasus Bab 19 yang menuntut toleransi suaian paling ketat.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan rinci rantai dimensi GD&amp;T 3D dirujuk ke rumpun Metrologi dan Gambar Teknik.</p>
  <h4>Keterkaitan</h4><p>Memenuhi standar disiplin Teknik Mesin mengenai material, toleransi, dan kondisi operasi nyata (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan toleransi presisi mahal ±0,01 mm pada klem manual bengkel yang tidak membutuhkannya, atau sebaliknya memakai pin longgar pada sistem kemudi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan lingkungan operasi dan keselamatan tiga aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan perbandingan lingkungan operasi dan keselamatan tiga aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan desain, risiko kegagalan, dan protokol keselamatan untuk suspensi, kemudi Ackermann, serta pengunci pintu industri.</p>
  <h4>Poin bahasan</h4><p>Perbandingan: jenis rantai empat batang, kondisi beban (impak vs statis), suhu/lingkungan (air, lumpur, korosi), potensi titik jepit, dan standar pemeliharaan pencegahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks perbandingan: {Aplikasi, Kelas/Posisi Kritis, Lingkungan Operasi, Risiko Kegagalan Utama, Mitigasi Keselamatan}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat skenario gagal kritis tiap aplikasi (mis. ball joint lepas, tie-rod bengkok, kunci pintu macet). 2. Tetapkan faktor keamanan desain dan elemen pengaman (cotter pin, mur pengunci nilon, pelindung jari). 3. Susun instruksi inspeksi visual periodik bagi teknisi lapangan (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suspensi &amp; kemudi, mur pengunci dilengkapi cotter pin/pengaman ganda karena kegagalan satu pin menyebabkan hilangnya kendali kendaraan; pada pengunci pintu industri, tuas diberi selubung karet agar tangan pekerja tidak terjepit atau tergelincir saat melepas tegangan toggle. Latihan: tambahkan kolom jenis pelumasan yang tepat untuk masing-masing aplikasi.</p>
  <h4>Batas Cakupan</h4><p>Dokumen prosedur standar operasi (SOP) perawatan armada lengkap berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori mekanisme ke tanggung jawab rekayasa keselamatan sebelum bab audit akhir Bab 20 (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Merancang sambungan mekanis pengunci toggle berenergi tinggi tanpa memikirkan jalur pelepasan yang aman dari jangkauan lenting tuas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Ketelitian Pusat Sesaat pada Batang Hampir Sejajar, Batas Metode Grafis, dan Audit Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengulas sumber galat numerik-grafis paling sering terjadi ketika dua batang hampir sejajar, menetapkan batas tegas metode kertas manual untuk desain produksi, serta menutup buku dengan daftar cek audit akhir proyek empat batang.</p>
  <details>
  <summary><h3>A. Fenomena singularitas grafis saat dua tautan hampir sejajar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fenomena singularitas grafis saat dua tautan hampir sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis secara kuantitatif lonjakan galat letak titik potong pusat sesaat (IC) ketika sudut apit antara dua garis proyeksi mengecil di bawah 15°.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas posisi titik potong terhadap kesalahan gambar sudut Δφ sebesar ±1°; bagaimana garis sejajar membawa I₁₃ atau I₂₄ menuju jarak tak terhingga (∞) dan mengakibatkan estimasi ω₄ meleset tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan pergeseran titik potong δR ≈ R · (Δφ / sin φ); untuk φ = 5° dan Δφ = 1° = 0,0175 rad ⇒ Δφ/sin 5° ≈ 0,20 (galat ±20%!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur sudut apit φ di antara dua garis proyeksi (mis. perpanjangan L₂ dan L₄) saat mencari I₁₃. 2. Bila φ ≥ 25°, metode grafis manual stabil dan dapat dipercaya. 3. Bila φ kurang dari 15°, tandai hasil sebagai tidak akurat untuk perhitungan manual. 4. Alihkan ke persamaan analitik atau poligon kecepatan (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila dua garis berpotongan pada sudut tajam φ = 5° sejauh 200 mm dari engsel, kesalahan ketebalan pensil/busur 1° menggeser lokasi IC hingga ~40 mm (20%!). Sebaliknya pada sudut φ = 60°, kesalahan sudut 1° hanya menggeser IC ~4 mm (2%). Latihan: hitung rasio pengali galat (1/sin φ) untuk φ = 10°, 30°, dan 90°.</p>
  <h4>Batas Cakupan</h4><p>Derivasi analisis kondisi matriks Jacobian numerik tingkat lanjut dirujuk ke buku Metode Numerik untuk Kinematika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi catatan batas IC Bab 17.C dengan bukti kuantitatif sederhana (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang dua garis yang hampir sejajar melintasi tiga lembar kertas sambungan lalu menganggap titik silangnya presisi.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan posisi singular dan titik tak hingga pada translasi sesaat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penanganan posisi singular dan titik tak hingga pada translasi sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan makna fisis ketika I₁₃ berada di tak hingga dan cara menghitung kecepatan titik tanpa mengalami pembagian dengan nol.</p>
  <h4>Poin bahasan</h4><p>Kondisi I₁₃ → ∞ terjadi ketika L₂ dan L₄ sejajar sempurna (mis. pada parallelogram atau posisi transisi mekanisme crank-rocker); konsekuensi fisisnya adalah ω₃ = 0 dan seluruh titik pada batang 3 memiliki vektor kecepatan yang sama besar dan arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika L₂ ∥ L₄ ⇒ ω₃ = 0, sehingga v_B = v_A dan ω₄ = v_A / L₄ (dengan arah tegak lurus L₄).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kesejajaran L₂ dan L₄. 2. Hindari memakai rumus rasio jarak ke I₁₃. 3. Tetapkan kecepatan translasi murni v_A = v_B = L₂ω₂. 4. Hitung ω₄ langsung dari v_B / L₄ dan periksa kelanjutannya menggunakan mekanisme referensi (Uicker dkk., 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berbeda dari paralelogram pada Subbab 6.F, mekanisme crank-rocker tak simetris (L₁ = 160, L₂ = 50, L₃ = 140, L₄ = 110) mm hanya melintasi posisi sesaat L₂ sejajar L₄ tepat pada θ₂ = θ₄ = 120° (cek: cos ψ = [160² + (110 − 50)² − 140²]/[2·160·60] = 0,50). Pada instan itu I₁₃ → ∞, ω₃ = 0 sesaat, dan untuk ω₂ = 10 rad/s diperoleh v_A = v_B = 500 mm/s serta ω₄ = 500/110 ≈ 4,55 rad/s. Latihan: buktikan mengapa pada posisi sesaat θ₂ = 120° ini ω₃ = 0 tidak berarti batang 3 berhenti bergerak.</p>
  <h4>Batas Cakupan</h4><p>Kondisi cabang ganda pada paralelogram yang melintasi garis datar (change point) dibahas di Subbab 2.D.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan kasus khusus posisi sejajar tanpa mengorbankan konsistensi fisika (Uicker dkk., 2017).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan kecepatan v_B = 0 hanya karena ω₃ = 0 pada saat L₂ ∥ L₄, padahal batang sedang bertranslasi penuh.</p>
  </details>
  <details>
  <summary><h3>C. Batas tegas metode grafis kertas untuk desain produksi industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas tegas metode grafis kertas untuk desain produksi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan secara profesional kapan metode grafis kertas harus dihentikan dan digantikan oleh perhitungan analitik presisi, CAD, dan pengujian prototipe.</p>
  <h4>Poin bahasan</h4><p>Sumber galat manusia di kertas: ketebalan garis pensil (0,3–0,5 mm), kelembapan/penyusutan kertas, pembacaan busur derajat (±0,5°), tidak terakomodasinya defleksi elastis tautan, getaran, serta toleransi tumpukan pin.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ketelitian manual praktis: ±1%–3% (posisi/kecepatan); kebutuhan toleransi produksi modern sering menuntut ±0,01–0,1 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan metode grafis kertas hanya untuk: (a) verifikasi cepat konsep awal, (b) intuisi ruang gerak, dan (c) cek silang hasil komputer. 2. Wajib gunakan perhitungan analitik/CAD untuk: (a) gambar kerja produksi, (b) evaluasi 360° sudut transmisi, dan (c) pemeriksaan tabrakan 3D. 3. Lakukan uji fisik prototipe sebelum produksi massal (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang perancang mengonfirmasi konsep engsel empat batang di buku catatan dalam 20 menit, lalu memindahkan koordinat ke perangkat lunak CAD untuk mendapatkan gambar potong laser dengan toleransi ±0,1 mm dan memeriksa titik jepit di seluruh sudut bukaan. Latihan: sebutkan 3 risiko jika gambar grafis kertas berskala 1:1 langsung difotokopi sebagai pola potong produksi mesin industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar sertifikasi sistem manajemen mutu manufaktur (ISO 9001).</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas kompetensi buku pengantar agar pembaca bekerja sesuai kaidah rekayasa modern (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hasil ukur penggaris di kertas cetak yang mengalami pembesaran/penyusutan printer sebagai acuan dimensi perakitan akhir.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan hasil kinematika murni vs dinamika beban &amp; defleksi elastis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan hasil kinematika murni vs dinamika beban &amp; defleksi elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadarkan pembaca akan asumsi benda kaku (rigid-body) yang dipakai sepanjang buku dan pengaruh beban aktual pada mesin berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan analisis kinematika (geometri, kecepatan tanpa mempertimbangkan massa/gaya) dengan kinetika/dinamika (gaya inersia m·a, torsi penggerak, getaran, lenturan batang ramping).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya inersia sebanding dengan kuadrat kecepatan sudut: F_inersia ∼ m · L · ω₂².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kecepatan putar poros operasi N (rpm). 2. Jika putaran rendah (kurang dari 60 rpm) dan massa ringan, model kinematika murni + beban statis biasanya memadai sebagai tahap awal. 3. Jika kecepatan tinggi (ratusan–ribuan rpm), wajib lanjutkan ke analisis dinamika mesin, keseimbangan massa (balancing), dan analisis elemen hingga (FEA) (Waldron dkk., 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggandakan kecepatan mesin pengemas dari 150 rpm menjadi 300 rpm tidak hanya menggandakan gaya inersia, tetapi melipatgandakannya 4 kali lipat (2² = 4), sehingga batang penghubung yang tampak kaku pada uji tangan bisa melentur dan bergetar hebat saat produksi. Latihan: hitung rasio kenaikan gaya inersia jika kecepatan engkol naik dari 100 rpm ke 250 rpm.</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika gaya, getaran, dan keseimbangan poros disiapkan sebagai seri buku tersendiri (Dinamika Mesin).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penutup menuju disiplin kelanjutan di cabang Konstruksi dan Perancangan Mekanikal (Waldron dkk., 2016).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hasil desain kinematika murni sudah menjamin batang tidak patah atau tidak menimbulkan getaran di mesin berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar cek audit akhir proyek mekanisme empat batang (12 butir)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar cek audit akhir proyek mekanisme empat batang (12 butir).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar periksa komprehensif yang dapat langsung dipakai untuk mengaudit rancangan mekanisme empat batang sebelum masuk tahap manufaktur.</p>
  <h4>Poin bahasan</h4><p>Audit 4 lapis: (1) Mobilitas &amp; Grashof (n, j₁, M, kelas S+L vs P+Q); (2) Mutu Gerak &amp; Ruang (Ψ, Q, arah putar motor, γ_min ≥ 40°, tidak ada tabrakan); (3) Analisis Kecepatan &amp; Audit Silang (IC vs poligon, cek posisi sejajar); (4) Manufaktur &amp; Keselamatan (material, toleransi pin, pelumasan, pelindung titik jepit).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar cek 12 butir biner (Lulus / Perlu Revisi) dengan kolom nilai terukur dan bukti verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isi setiap butir berdasarkan angka terverifikasi, bukan perkiraan. 2. Pastikan tidak ada status gagal pada butir kritis (Grashof, γ_min, tabrakan, titik jepit). 3. Dokumentasikan revisi dan simpan arsip perhitungan. 4. Tanda tangani kesiapan lanjut ke gambar kerja/prototipe (Myszka, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme wiper Bab 14 (180/60/165/90 mm) melewati daftar cek dengan catatan: M = 1 (Lulus), GCRR S+L=240 ≤ P+Q=255 (Lulus), γ_min = 41,4° ≥ 40° (Lulus), cek ruang balik dashboard (Perlu CAD 3D), pelindung titik jepit (Wajib cover). Latihan: terapkan 12 butir audit ini pada desain quick-return yang Anda kerjakan di Subbab 18.E.</p>
  <h4>Batas Cakupan</h4><p>Daftar cek tidak menggantikan persetujuan insinyur berlisensi maupun pengujian kepatuhan hukum setempat untuk mesin berbahaya.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–20 ke dalam satu instrumen kendali mutu siap pakai (Myszka, 2012).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan butir cek tabrakan ruang gerak atau pelindung titik jepit karena fokus berlebihan hanya pada perhitungan sudut.</p>
  </details>
  <details>
  <summary><h3>F. Peta langkah lanjut menuju slider-crank, dinamika mesin, dan CAD 3D</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peta langkah lanjut menuju slider-crank, dinamika mesin, dan cad 3d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kelanjutan belajar terstruktur bagi pembaca setelah menuntaskan seluruh 20 bab mekanisme taut empat batang dan metode pusat sesaat.</p>
  <h4>Poin bahasan</h4><p>Transisi ke mekanisme empat batang dengan sendi geser (Slider-Crank &amp; Inversi pada Buku 49), perancangan mekanisme bubungan (Cam), roda gigi, analisis percepatan penuh &amp; dinamika inersia, serta pemodelan simulasi gerak (MBS/CAD 3D).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan seri: Buku 47 (Posisi/Kecepatan/Percepatan) → Buku 48 (Empat Batang &amp; IC) → Buku 49 (Slider-Crank &amp; Inversi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau ulang konsep lemah yang masih terlewat pada daftar cek Bab 20.E. 2. Terapkan langsung mekanisme taut dasar pada satu prototipe kayu/akrilik/karton berskala. 3. Lanjutkan ke Buku 49 untuk memahami transformasi engsel putar menjadi pasangan luncur (prismatic pair) pada mesin torak dan kompresor (Norton, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah memahami cara menentukan I₂₄ pada crank-rocker di buku ini, pembaca akan langsung mudah memahami penempatan I₂₄ di tak hingga (arah tegak lurus lintasan torak) pada mekanisme slider-crank di Buku 49. Latihan: pilih satu mekanisme di sekitar rumah atau bengkel lalu petakan bab kelanjutan mana yang perlu dipelajari untuk menganalisis bebannya.</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak menyediakan tutorial tombol per tombol untuk merek perangkat lunak CAD tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 48 dan menyambungkannya secara mulus ke Buku 49 dalam rumpun Kinematika dan Dinamika Mesin (Norton, 2020).</p>
  <h4>Kesalahan umum</h4><p>Melompat ke simulasi dinamika 3D berbayar sebelum benar-benar menguasai pembacaan derajat kebebasan, Hukum Grashof, dan sudut transmisi.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>

<ul>
  <li>Myszka, D. H. (2012, ©2011). <em>Machines and Mechanisms: Applied Kinematic Analysis</em> (4th ed.). Pearson. ISBN 978-0-13-215780-3. (Bab 1–2 mobilitas dan empat batang; Bab 4–6 posisi, kecepatan, dan metode pusat sesaat; Bab 7 analisis grafis dan batas keakuratan).</li>
  <li>Norton, R. L. (2020). <em>Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines</em> (6th ed.). McGraw-Hill Higher Education. ISBN 978-1-260-11331-0. (Bab 2 sintesis dan Grashof; Bab 3–4 sintesis grafis dan posisi; Bab 6 kecepatan dan metode instant center; studi kasus dan keselamatan titik jepit).</li>
  <li>Uicker, J. J., Jr., Pennock, G. R., &amp; Shigley, J. E. (2017). <em>Theory of Machines and Mechanisms</em> (5th ed.). Oxford University Press. ISBN 978-0-19-026450-5 (cetak 978-0-19-026448-2). (Bab 1–3 kinematika, inversi, teorema Kennedy-Aronhold; Bab 17 suspensi/kemudi dan transmisi gaya mekanisme).</li>
  <li>Waldron, K. J., Kinzel, G. L., &amp; Agrawal, S. K. (2016). <em>Kinematics, Dynamics, and Design of Machinery</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-1-118-93328-2. (Bab 1–4 topologi tautan, mekanisme enam batang Watt dan Stephenson, sintesis posisi/motion generation, dan evaluasi toleransi praktis).</li>
</ul>

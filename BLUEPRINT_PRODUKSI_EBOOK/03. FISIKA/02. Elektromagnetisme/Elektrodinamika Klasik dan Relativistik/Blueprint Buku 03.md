<h1>Potensial Skalar dan Vektor: Senjata Tersembunyi</h1>

<p><strong>Identitas Buku</strong></p>
<ul>
  <li><strong>Bidang:</strong> 03. FISIKA</li>
  <li><strong>Cabang:</strong> 02. Elektromagnetisme</li>
  <li><strong>Rumpun:</strong> Elektrodinamika Klasik dan Relativistik</li>
  <li><strong>Nomor Buku:</strong> Buku 03</li>
  <li><strong>Judul:</strong> Potensial Skalar dan Vektor: Senjata Tersembunyi</li>
  <li><strong>Sasaran Pembaca:</strong> Mahasiswa sarjana fisika dan teknik elektro tingkat menengah–lanjut, mahasiswa pascasarjana awal, serta praktisi simulasi elektromagnetik numerik.</li>
  <li><strong>Prasyarat:</strong> Kalkulus vektor (gradien, divergensi, curl, teorema Gauss dan Stokes), elektrostatika dan magnetostatika dasar, serta persamaan Maxwell dalam bentuk diferensial dan integral.</li>
  <li><strong>Batas Cakupan:</strong> Mengapa potensial lebih mudah dari medan langsung; gauge freedom dan pentingnya gauge (Coulomb, Lorenz); potensial skalar listrik dan potensial vektor magnetik; persamaan gelombang potensial; hubungan dengan energi; aplikasi praktis (simulasi FEM pengantar). TIDAK membahas elektrostatika elementer (milik rumpun Elektrostatika di cabang ini), tidak membahas relativitas (milik Buku 07 (Elektromagnetisme))</li>
  <li><strong>Sistem Satuan dan Notasi:</strong> Seluruh rumus memakai sistem satuan SI (ε₀, μ₀, c = 1/√(μ₀ε₀)). Konvensi harmonik waktu e<sup>−iωt</sup> dipakai pada bab gelombang, Helmholtz, dan kuantum (Bab 8, 11, 16), sedangkan e<sup>+jωt</sup> dipakai pada bab syarat batas impedansi, arus eddy, dan FEM (Bab 13, 17, 18).</li>
</ul>

<h2>Daftar Bab Buku 03</h2>
<ol>
  <li>Bab 1: Kedudukan Potensial dalam Elektrodinamika dan Teorema Helmholtz (5 subbab)</li>
  <li>Bab 2: Potensial Skalar Listrik Dinamis dan Batas Elektrostatika (5 subbab)</li>
  <li>Bab 3: Potensial Vektor Magnetik: Definisi, Fluks, dan Sifat Geometris (6 subbab)</li>
  <li>Bab 4: Mengapa Potensial Lebih Efisien dari Medan Langsung (5 subbab)</li>
  <li>Bab 5: Kebebasan Gauge dan Transformasi Gauge Klasik (5 subbab)</li>
  <li>Bab 6: Sejarah Gauge: Dari Maxwell dan Ludvig Lorenz (1867) hingga Weyl (1929) (6 subbab)</li>
  <li>Bab 7: Gauge Coulomb (∇ · A = 0) dan Pemisahan Medan Transversal–Longitudinal (5 subbab)</li>
  <li>Bab 8: Gauge Lorenz (∇ · A + μ₀ε₀ ∂_t V = 0) dan Persamaan Gelombang Terpisah (5 subbab)</li>
  <li>Bab 9: Kausalitas pada Gauge Coulomb versus Gauge Lorenz (6 subbab)</li>
  <li>Bab 10: Gauge Khusus Lainnya: Temporal, Multipol (Poincaré), dan Fock–Schwinger (5 subbab)</li>
  <li>Bab 11: Persamaan Gelombang Potensial dan Fungsi Green Terlambat (Retarded) (5 subbab)</li>
  <li>Bab 12: Potensial Terlambat, Muatan Bergerak, dan Pengantar Potensial Liénard–Wiechert (6 subbab)</li>
  <li>Bab 13: Syarat Batas Potensial pada Antarmuka Material (5 subbab)</li>
  <li>Bab 14: Potensial, Energi Elektromagnetik, dan Momentum Tersembunyi (5 subbab)</li>
  <li>Bab 15: Perumusan Energi Variasional dan Prinsip Hamilton untuk Potensial (6 subbab)</li>
  <li>Bab 16: Efek Kuantum Potensial: Aharonov–Bohm dan Fluks Terguantisir (5 subbab)</li>
  <li>Bab 17: Formulasi Metode Elemen Hingga (FEM) Berbasis Potensial dan Elemen Tepi Nédélec (5 subbab)</li>
  <li>Bab 18: Aplikasi Praktis FEM: Arus Eddy, Kumparan, Perisai Magnetik, dan Verifikasi Numerik (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Kedudukan Potensial dalam Elektrodinamika dan Teorema Helmholtz</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menempatkan potensial skalar dan vektor sebagai alat reformulasi persamaan Maxwell melalui teorema Helmholtz, bukan sekadar trik aljabar tambahan.</p>
  <details>
  <summary><h3>A. Dari Enam Komponen Medan ke Empat Komponen Potensial</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan jumlah variabel bebas dan persamaan terkopel saat beralih dari (E, B) ke (V, A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan jumlah persamaan diferensial parsial orde pertama pada (E, B) terhadap dua persamaan orde kedua pada (V, A).</p>
  <h4>Poin bahasan</h4><p>Delapan persamaan skalar Maxwell; enam komponen medan E dan B; dua persamaan homogen otomatis dipenuhi oleh definisi V dan A; reduksi ke empat variabel (V, Ax, Ay, Az).</p>
  <h4>Definisi &amp; notasi</h4><p>E: medan listrik (V/m); B: induksi magnetik (T); V: potensial skalar listrik (V); A: potensial vektor magnetik (T·m atau Wb/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>B = ∇ × A menjamin ∇ · B = 0 secara identik; E = −∇V − ∂A/∂t menjamin ∇ × E = −∂B/∂t secara identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang 3D tanpa simetri, sistem Maxwell memerlukan 6 komponen fungsi yang saling terkopel dalam 8 persamaan PDE orde pertama. Dengan (V, A), jumlah fungsi turun menjadi 4 (pengurangan 33% derajat variabel) dan 2 persamaan homogen langsung lenyap. Latihan: tunjukkan bahwa untuk medan statik (∂/∂t = 0) dengan simetri sumbu, A hanya memiliki komponen φ (A_φ) sehingga masalah vektor berubah menjadi 1 persamaan skalar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan hukum Coulomb atau Gauss dasar (milik rumpun Elektrostatika).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi pembahasan efisiensi potensial pada Bab 4 dan persamaan gelombang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira (V, A) selalu menyederhanakan semua soal tanpa perlu syarat batas atau pilihan gauge yang tepat.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10); Jackson (1999, Bab 6).</p>
  </details>
  <details>
  <summary><h3>B. Teorema Dekomposisi Helmholtz untuk Medan Vektor</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keberadaan potensial skalar dan vektor bagi medan vektor yang cukup mulus dan meluruh di tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat keberlakuan teorema Helmholtz dan menghitung komponen irotasional serta solenoidal suatu medan vektor.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi F = −∇U + ∇ × W; syarat peluruhan di tak hingga (|F| lebih cepat dari 1/r²); integrasi volume untuk U dan W; keunikan medan jika sumber dan syarat batas diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>D(r) = ∇ · F (divergensi/sumber skalar); C(r) = ∇ × F (curl/sumber pusaran); operator Laplacian ∇².</p>
  <h4>Rumus &amp; prosedur</h4><p>U(r) = (1/4π) ∫ [D(r')/|r−r'|] dτ' dan W(r) = (1/4π) ∫ [C(r')/|r−r'|] dτ', asalkan D dan C meluruh lebih cepat dari 1/r² saat r' → ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk medan Coulomb E = (q/4πε₀)(r̂/r²), ∇ · E = (q/ε₀)δ³(r) dan ∇ × E = 0, sehingga U = q/(4πε₀r) dan W = 0. Latihan: periksa apakah medan konstan F = F₀ ẑ memenuhi syarat peluruhan teorema Helmholtz pada seluruh R³.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pada domain terbatas dengan syarat batas non-nol dilanjutkan pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk memisahkan medan listrik transversal dan longitudinal pada gauge Coulomb (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan integral Helmholtz di seluruh ruang pada medan yang tidak meluruh menuju nol di tak hingga.</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 1.9); Griffiths (2024, Bab 1).</p>
  </details>
  <details>
  <summary><h3>C. Konvensi Satuan SI dan Analisis Dimensi (V, A)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi satuan SI antara potensial skalar, potensial vektor, konstanta vakum, dan medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi konsistensi dimensi setiap suku dalam definisi medan dan persamaan gelombang potensial.</p>
  <h4>Poin bahasan</h4><p>Satuan SI: V [J/C = V], A [Wb/m = V·s/m]; hubungan μ₀ε₀ = 1/c²; faktor konversi ke satuan Gaussian secara ringkas sebagai rujukan saat membaca Jackson (1999).</p>
  <h4>Definisi &amp; notasi</h4><p>ε₀ = 8,854×10⁻¹² F/m; μ₀ = 4π×10⁻⁷ H/m; c = 2,998×10⁸ m/s; satuan fluks magnetik 1 Wb = 1 T·m² = 1 V·s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan dimensi: [∇V] = V/m; [∂A/∂t] = (V·s/m)/s = V/m; [∇ × A] = (T·m)/m = T.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kawat lurus sepanjang L = 0,5 m dengan induksi B = 0,2 T yang seragam melintasi lebar w = 0,1 m, beda potensial vektor A·L bersatuan V·s = Wb, sejalan dengan fluks magnetik Φ = B·L·w = 0,01 Wb. Latihan: periksa dimensi suku μ₀ε₀ ∂V/∂t dibandingkan dengan ∇ · A.</p>
  <h4>Batas Cakupan</h4><p>Seluruh buku memakai satuan SI; konversi Gaussian hanya dicantumkan pada catatan silang pustaka.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan faktor c dan 4π saat menurunkan persamaan gelombang pada Bab 8 dan 11.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10); Jackson (1999, Lampiran Satuan).</p>
  </details>
  <details>
  <summary><h3>D. Dua Persamaan Maxwell Homogen sebagai Identitas Potensial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa hukum Gauss magnetik dan hukum Faraday otomatis terpenuhi oleh pasangan (V, A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara eksplisit bahwa ∇ · B = 0 dan ∇ × E + ∂B/∂t = 0 mengikuti identitas kalkulus vektor.</p>
  <h4>Poin bahasan</h4><p>Identitas ∇ · (∇ × A) = 0; identitas ∇ × (∇V) = 0; pertukaran turunan ruang dan waktu untuk medan kelas C²; kondisi topologi domain terhubung sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan C²: fungsi yang turunan parsial keduanya kontinu; identitas Schwarz: ∇ × (∂A/∂t) = ∂(∇ × A)/∂t.</p>
  <h4>Rumus &amp; prosedur</h4><p>∇ · B = ∇ · (∇ × A) = 0; ∇ × E = −∇ × (∇V) − ∂(∇ × A)/∂t = 0 − ∂B/∂t = −∂B/∂t.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika A(x,y,z,t) = (0, B₀ x cos ωt, 0), maka B = B₀ cos ωt ẑ dan ∇ · B = 0. Jika V = 0, E = B₀ ω x sin ωt ŷ sehingga ∇ × E = B₀ ω sin ωt ẑ = −∂B/∂t. Latihan: uji identitas Faraday untuk V = k x y dan A = α t x ŷ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas monopolo magnetik Dirac maupun modifikasi persamaan Maxwell.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dua persamaan tak homogen (Gauss listrik dan Ampère–Maxwell) pada Bab 2 dan 8.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10); Zangwill (2013, Bab 15).</p>
  </details>
  <details>
  <summary><h3>E. Peta Cakupan Buku dan Keterkaitan dengan Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas antara Buku 03, rumpun Elektrostatika, dan Buku 07 (Relativitas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan topik mana yang diselesaikan di buku ini dan mana yang dilanjutkan ke buku lain di cabang Elektromagnetisme.</p>
  <h4>Poin bahasan</h4><p>Fokus buku: potensial dinamis, kebebasan gauge, persamaan gelombang, energi, efek Aharonov–Bohm, dan FEM pengantar; penyerahan elektrostatika elementer ke rumpun Elektrostatika dan formulasi kovarian A^μ ke Buku 07.</p>
  <h4>Definisi &amp; notasi</h4><p>A^μ = (V/c, A): potensial empat-vektor (dibahas penuh di Buku 07); FEM: Metode Elemen Hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur belajar: Teorema Helmholtz → (V, A) → Kebebasan Gauge → Coulomb &amp; Lorenz → Gelombang &amp; Green → Energi → Kuantum (AB) → Numerik (FEM).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika menghitung kapasitansi pelat sejajar statik murni tanpa perubahan waktu, gunakan metode rumpun Elektrostatika. Ketika memodelkan arus eddy 3D pada trafo 50 Hz, gunakan formulasi A–V dari Bab 17–18 buku ini. Latihan: klasifikasikan 4 masalah fisika (solenoid DC, antena dipol, transformasi Lorentz A^μ, kumparan induksi) ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tensor medan F^μν maupun transformasi Lorentz potensial (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantarkan pembaca ke potensial skalar dinamis pada Bab 2.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10); Jackson (1999, Bab 6 &amp; 11).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Potensial Skalar Listrik Dinamis dan Batas Elektrostatika</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas potensial skalar dari kasus statik ke rezim berubah terhadap waktu, tempat E tidak lagi konservatif.</p>
  <details>
  <summary><h3>A. Mengapa E = −∇V Gagal Saat Medan Magnetik Berubah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara langsung kegagalan potensial skalar murni akibat hukum Faraday.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi ketika medan listrik memiliki komponen non-konservatif sehingga memerlukan ∂A/∂t.</p>
  <h4>Poin bahasan</h4><p>Hukum Faraday diferensial dan integral; integral garis tertutup ∮ E · dl = −dΦ_B/dt; ketidakbergantungan jalur hilang saat ∂B/∂t ≠ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_B = ∫ B · da: fluks magnetik (Wb); ε = ∮ E · dl: gaya gerak listrik induksi (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>∇ × E = −∂B/∂t ≠ 0 ⇒ E bukan gradien fungsi skalar tunggal; harus ditulis E = −∇V − ∂A/∂t.</p>
  <h4>Contoh &amp; latihan</h4><p>Di luar solenoid panjang berjari-jari R = 5 cm dengan dB/dt = 2 T/s, ggl induksi pada loop r = 10 cm adalah ε = −π(0,05 m)²(2 T/s) = −1,57×10⁻² V, sehingga E_φ = −0,025 V/m meskipun ∮(−∇V)·dl = 0. Latihan: hitung E_φ pada r = 8 cm jika dB/dt = 5 T/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau rezim Faraday non-relativistik tanpa perambatan gelombang penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan fisik diperkenalkannya potensial vektor A pada Bab 3.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 7 &amp; 10); Zangwill (2013, Bab 14).</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Gauss untuk Potensial (V, A) Umum</h3></summary>
  <p><strong>Catatan:</strong> Menyubstitusikan E = −∇V − ∂A/∂t ke hukum Gauss listrik tanpa memilih gauge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan diferensial terkopel pertama antara V dan A.</p>
  <h4>Poin bahasan</h4><p>Substitusi langsung ke ∇ · E = ρ/ε₀; munculnya suku kopling ∂(∇ · A)/∂t; bentuk Poisson pulih ketika ∂(∇ · A)/∂t = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ: rapat muatan bebas (C/m³); ε₀: permitivitas vakum.</p>
  <h4>Rumus &amp; prosedur</h4><p>∇²V + ∂(∇ · A)/∂t = −ρ/ε₀ (berlaku pada sembarang pilihan gauge).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu gauge memenuhi ∇ · A = 0 (gauge Coulomb), persamaan langsung tereduksi menjadi ∇²V = −ρ/ε₀ meskipun ρ(r,t) berubah terhadap waktu! Latihan: periksa apakah fungsi V(r,t) = q(t)/(4πε₀r) memenuhi persamaan ini bila ∇ · A = 0.</p>
  <h4>Batas Cakupan</h4><p>Solusi eksplisit pada medium dielektrik linear hanya disinggung sekilas; fokus utama di vakum.</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu dari dua persamaan utama untuk pemisahan gauge pada Bab 7 dan 8.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.1.1); Jackson (1999, Bab 6.2).</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Ampère–Maxwell dalam Variabel (V, A)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kedua yang masih terkopel antara V dan A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan gelombang umum terkopel dengan memakai identitas ∇ × (∇ × A).</p>
  <h4>Poin bahasan</h4><p>Identitas vektor curl-of-curl; substitusi E dan B ke ∇ × B = μ₀J + μ₀ε₀ ∂E/∂t; pengelompokan suku gradien dari (∇ · A + μ₀ε₀ ∂V/∂t).</p>
  <h4>Definisi &amp; notasi</h4><p>J: rapat arus listrik (A/m²); □ ≡ ∇² − (1/c²)∂²/∂t²: operator d'Alembertian (konvensi tanda +,−,−,− untuk ruang-waktu atau ∇² − μ₀ε₀∂²/∂t²).</p>
  <h4>Rumus &amp; prosedur</h4><p>(∇²A − μ₀ε₀ ∂²A/∂t²) − ∇(∇ · A + μ₀ε₀ ∂V/∂t) = −μ₀J.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kasus magnetostatik (∂/∂t = 0) dengan ∇ · A = 0, persamaan menyusut menjadi persamaan Poisson vektor ∇²A = −μ₀J. Latihan: turunkan tanda setiap suku ketika mengganti B = ∇ × A ke hukum Ampère–Maxwell.</p>
  <h4>Batas Cakupan</h4><p>Belum memilih kondisi gauge; pemisahan dibahas pada Bab 7 dan 8.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung dari persamaan Gauss pada Subbab 2B.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.1.1); Jackson (1999, Bab 6.2).</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Beda Potensial Skalar pada Medan Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pembacaan voltmeter ideal pada rangkaian statik versus rangkaian dengan fluks berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pembacaan voltmeter bergantung pada jalur kabel saat ∂B/∂t ≠ 0.</p>
  <h4>Poin bahasan</h4><p>Voltmeter mengukur ∫ E · dl sepanjang kabelnya; contoh paradoks dua voltmeter identik di sekitar solenoid AC (Lewin/Faraday); hubungan dengan −∂A/∂t.</p>
  <h4>Definisi &amp; notasi</h4><p>V_ukur = ∫_jalur E · dl = (V_a − V_b) − ∫_jalur (∂A/∂t) · dl.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih pembacaan dua jalur C₁ dan C₂ yang membentuk loop tertutup: ΔV_ukur = ∮ E · dl = −dΦ_B/dt.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua resistor R₁ = 100 Ω dan R₂ = 900 Ω dirangkai melingkari inti trafo dengan dΦ_B/dt = 1 V. Arus loop I = 1 mA, sehingga voltmeter di sisi R₁ membaca +0,1 V sementara di sisi R₂ membaca −0,9 V—selisihnya tepat 1,0 V. Latihan: hitung kedua pembacaan bila R₁ = R₂ = 500 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan rangkaian frekuensi tinggi atau saluran transmisi penuh.</p>
  <h4>Keterkaitan</h4><p>Menegaskan bahwa hanya kombinasi gauge-invarian E yang terukur secara lokal.</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 14.3); Griffiths (2024, Bab 7).</p>
  </details>
  <details>
  <summary><h3>E. Batas Kuasi-Statik Elektrostatika dan Kriteria Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan suku −∂A/∂t dapat diabaikan dibandingkan −∇V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rasio |∂A/∂t| / |∇V| memakai ukuran sistem L dan panjang gelombang λ.</p>
  <h4>Poin bahasan</h4><p>Kriteria L ≪ λ (atau ωL/c ≪ 1); beda batas kuasi-elektrostatik (EQS) dan kuasi-magnetostatik (MQS); contoh frekuensi daya 50 Hz versus gelombang mikro 2,4 GHz.</p>
  <h4>Definisi &amp; notasi</h4><p>ω = 2πf: frekuensi sudut (rad/s); λ = c/f: panjang gelombang ruang bebas (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan orde: |∂A/∂t| / |∇V| ~ (ωL/c)² = (2πL/λ)² untuk distribusi muatan-arus koheren.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada papan PCB berukuran L = 10 cm, frekuensi f = 50 Hz memberi λ = 6.000 km sehingga (2πL/λ)² ≈ 1,1×10⁻¹⁴ (kuasi-statik murni). Pada f = 2,4 GHz (λ = 12,5 cm), 2πL/λ ≈ 5,0 sehingga suku −∂A/∂t dominan dan radiasi wajib diperhitungkan. Latihan: cari frekuensi batas agar 2πL/λ = 0,1 untuk L = 30 cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain gelombang mikro atau antena secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas elektrostatika (Buku 18+) dengan persamaan gelombang penuh (Bab 8).</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 14.12); Jackson (1999, Bab 5 &amp; 6).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Potensial Vektor Magnetik: Definisi, Fluks, dan Sifat Geometris</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi fisik dan geometris untuk potensial vektor A melalui solenoid, dipol magnetik, dan teorema Stokes.</p>
  <details>
  <summary><h3>A. Hubungan Integral A dengan Fluks Magnetik (Teorema Stokes)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan makna fisik langsung bagi sirkulasi A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan teorema Stokes untuk menghitung A pada sistem bersimetri tinggi.</p>
  <h4>Poin bahasan</h4><p>∮ A · dl = ∫ (∇ × A) · da = Φ_B; analogi dengan hukum Ampère untuk B; kepraktisan pada solenoid dan toroid.</p>
  <h4>Definisi &amp; notasi</h4><p>dl: elemen panjang lintasan tertutup; Φ_B: fluks magnetik yang dilingkupi lintasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>∮_C A · dl = Φ_B. Untuk simetri silinder dengan A = A_φ(s) φ̂: A_φ(s) = Φ_B(s) / (2πs).</p>
  <h4>Contoh &amp; latihan</h4><p>Solenoid ideal berjari-jari R = 2 cm dengan medan dalam B₀ = 0,5 T memiliki fluks total Φ_B = π(0,02)²(0,5) = 6,28×10⁻⁴ Wb. Di luar solenoid (s = 10 cm), B = 0 tetapi A_φ = Φ_B/(2πs) = 1,00×10⁻³ T·m ≠ 0! Latihan: hitung A_φ di dalam solenoid pada s = 1 cm.</p>
  <h4>Batas Cakupan</h4><p>Nilai A yang diperoleh berada pada gauge Coulomb dengan simetri sumbu.</p>
  <h4>Keterkaitan</h4><p>Fakta bahwa A ≠ 0 di daerah B = 0 menjadi inti efek Aharonov–Bohm pada Bab 16.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 5.4); Zangwill (2013, Bab 10).</p>
  </details>
  <details>
  <summary><h3>B. Rumus Integral Biot–Savart untuk Potensial Vektor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung A langsung dari distribusi arus tunak J(r').</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung A dari arus garis, arus permukaan, dan arus volume.</p>
  <h4>Poin bahasan</h4><p>Bentuk volume, permukaan, dan garis; arah A mengikuti arah arus J; keuntungan tidak adanya perkalian silang seperti pada hukum Biot–Savart untuk B.</p>
  <h4>Definisi &amp; notasi</h4><p>J: rapat arus volume (A/m²); K: rapat arus permukaan (A/m); I: arus garis (A); ℛ = |r − r'|.</p>
  <h4>Rumus &amp; prosedur</h4><p>A(r) = (μ₀/4π) ∫ [J(r')/ℛ] dτ'; untuk arus garis: A(r) = (μ₀I/4π) ∫ (dl'/ℛ).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk segmen kawat lurus berarus I = 10 A sepanjang 2L = 1 m, pada jarak tegak lurus s = 0,1 m di bidang tengah: A_z = (μ₀I/2π) ln[(L + √(L²+s²))/s] = 2×10⁻⁶ × ln(10,099) ≈ 4,62×10⁻⁶ T·m. Latihan: turunkan B_φ = −∂A_z/∂s dan bandingkan dengan hukum Biot–Savart.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk arus tunak yang meluruh cukup cepat di tak hingga dalam gauge Coulomb.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh konkret efisiensi potensial pada Bab 4.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 5.4.1); Jackson (1999, Bab 5.3).</p>
  </details>
  <details>
  <summary><h3>C. Potensial Vektor Dipol Magnetik dan Ekspansi Multipol</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi dipol magnetik A_dip sebagai suku dominan medan jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan momen dipol m dan medan jauh A_dip dari loop arus tertutup.</p>
  <h4>Poin bahasan</h4><p>Suku monopol magnetik selalu nol (∮ dl' = 0); suku dipol A_dip ∝ m × r̂ / r²; perbandingan peluruhan dengan potensial skalar listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>m = I ∫ da = ½ ∫ (r' × J) dτ': momen dipol magnetik (A·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>A_dip(r) = (μ₀/4π) (m × r̂) / r².</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah loop lingkaran berjari-jari a = 5 cm berarus I = 2 A memiliki m = Iπa² = 1,57×10⁻² A·m². Pada jarak r = 1 m di bidang ekuator (θ = 90°), A_φ = (10⁻⁷)(1,57×10⁻²)/1² = 1,57×10⁻⁹ T·m. Latihan: hitung besar B_dip pada titik yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat suku monopol dan dipol; suku kuadrupol magnetik hanya disebut secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam ekspansi multipol radiasi dan gauge Poincaré (Bab 10).</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 5.4.3); Jackson (1999, Bab 5.6).</p>
  </details>
  <details>
  <summary><h3>D. Garis Medan Potensial Vektor pada Konfigurasi 2D</h3></summary>
  <p><strong>Catatan:</strong> Interpretasi kontur A_z = konstan sebagai garis medan magnetik B pada masalah planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa kurva kontur A_z(x,y) = konstan berimpit dengan garis medan B.</p>
  <h4>Poin bahasan</h4><p>Pada geometri 2D (∂/∂z = 0), A = A_z(x,y) ẑ; B = (∂A_z/∂y) x̂ − (∂A_z/∂x) ŷ; B · ∇A_z = 0; kerapatan garis kontur mewakili besar |B|.</p>
  <h4>Definisi &amp; notasi</h4><p>A_z(x,y): potensial vektor magnetik aksial; Φ_12 = A_z(P₂) − A_z(P₁) per satuan panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>B · ∇A_z = (∂A_z/∂y)(∂A_z/∂x) − (∂A_z/∂x)(∂A_z/∂y) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kawat lurus panjang di sumbu z berarus I, A_z(s) = −(μ₀I/2π) ln(s/s₀). Kurva A_z = konstan adalah lingkaran s = konstan—tepat garis medan B! Beda fluks per meter antara s₁ = 1 cm dan s₂ = 10 cm untuk I = 5 A adalah ΔA_z = (10⁻⁶) ln(10) ≈ 2,30×10⁻⁶ Wb/m. Latihan: gambar secara kualitatif kontur A_z untuk dua kawat sejajar berarus berlawanan.</p>
  <h4>Batas Cakupan</h4><p>Sifat kontur tunggal hanya berlaku pada geometri planar 2D atau aksisimetri (s A_φ = konstan).</p>
  <h4>Keterkaitan</h4><p>Sangat penting untuk visualisasi hasil simulasi FEM 2D pada Bab 17–18.</p>
  <p><strong>Sumber:</strong> Jin (2014, Bab 4); Griffiths (2024, Bab 5.4).</p>
  </details>
  <details>
  <summary><h3>E. Syarat Batas Kontinuitas Potensial Vektor</h3></summary>
  <p><strong>Catatan:</strong> Menentukan perilaku komponen tangensial dan normal A saat melintasi batas arus permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kontinuitas A dan lonjakan turunan normalnya di permukaan berarus K.</p>
  <h4>Poin bahasan</h4><p>Fluks melalui loop sempit membuktikan A_∥ kontinu; konvensi gauge Coulomb memberi A_⊥ kontinu; lonjakan ∂A/∂n = −μ₀K.</p>
  <h4>Definisi &amp; notasi</h4><p>A_∥: komponen tangensial terhadap batas; K: rapat arus permukaan (A/m); n̂: normal permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_diatas − A_dibawah = 0; ∂A_diatas/∂n − ∂A_dibawah/∂n = −μ₀ K.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembaran arus tak hingga K = K₀ x̂ di z = 0 memberi A_x(z) = −½ μ₀ K₀ |z| + konstan: A_x kontinu di z = 0, tetapi turunannya melompat dari +½μ₀K₀ ke −½μ₀K₀ (selisih −μ₀K₀). Latihan: verifikasi bahwa B = ∇ × A memberi lompatan B_y sebesar μ₀K₀.</p>
  <h4>Batas Cakupan</h4><p>Kondisi batas material feromagnetik non-linear dibahas khusus pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat syarat batas Dirichlet/Neumann pada FEM (Bab 17).</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 5.4.2); Zangwill (2013, Bab 10).</p>
  </details>
  <details>
  <summary><h3>F. Potensial Skalar Magnetik untuk Daerah Bebas Arus</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ψ_m sebagai jalan pintas pada daerah J = 0 untuk memperjelas perbedaan dengan A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan H = −∇ψ_m sah dan kapan ia menjadi bernilai banyak.</p>
  <h4>Poin bahasan</h4><p>Jika J_f = 0, maka ∇ × H = 0 sehingga H = −∇ψ_m; persamaan Laplace untuk μ konstan; masalah topologi domain tak terhubung sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>ψ_m: potensial skalar magnetik (A); H = B/μ₀ − M: medan magnet bantu (A/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>∇ · B = 0 ⇒ ∇ · (μ H) = 0 ⇒ ∇²ψ_m = 0 pada daerah μ homogen dan J_f = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada celah udara magnet permanen (J_f = 0), ψ_m mudah diselesaikan seperti masalah elektrostatika. Sebaliknya, melingkari kawat berarus I = 10 A memberi Δψ_m = −∮ H · dl = −10 A per putaran sehingga ψ_m bernilai banyak. Latihan: jelaskan mengapa celah udara trafo dapat memakai ψ_m sementara inti berbelitan harus memakai A.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti umum A karena gagal di daerah berarus bebas.</p>
  <h4>Keterkaitan</h4><p>Dasar formulasi hibrida A–ψ_m pada simulasi FEM 3D industri (Bab 17–18).</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 13); Bíró &amp; Preis (1989).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Mengapa Potensial Lebih Efisien dari Medan Langsung</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif penyelesaian berbasis potensial versus medan langsung pada beberapa kelas masalah.</p>
  <details>
  <summary><h3>A. Menghilangkan Perkalian Silang dalam Integrasi Arus</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan langsung beban komputasi hukum Biot–Savart untuk B versus integral A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kompleksitas aljabar antara menghitung A lalu mengambil curl terhadap menghitung B secara langsung.</p>
  <h4>Poin bahasan</h4><p>Integral A bersifat sejajar arah J; tidak ada operasi cross product di dalam integrand; sangat efisien untuk superposisi multi-kumparan.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrand B: (J × ℛ̂)/ℛ²; integrand A: J/ℛ.</p>
  <h4>Rumus &amp; prosedur</h4><p>B = ∇ × [(μ₀/4π) ∫ (J/ℛ) dτ']. Untuk kawat datar di bidang xy, hanya komponen A_x, A_y yang dihitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kumparan Helmholtz dengan 2 loop berarus searah, menghitung A_φ cukup dengan 1 integral eliptik lengkap (K dan E), lalu turunan ruang memberi B_s dan B_z secara konsisten yang otomatis memenuhi ∇ · B = 0. Latihan: bandingkan jumlah suku aljabar untuk segmen kawat miring saat menghitung A versus B.</p>
  <h4>Batas Cakupan</h4><p>Keunggulan berkurang jika hanya dibutuhkan B di satu titik simetri sederhana (seperti pusat lingkaran).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 3B menuju aplikasi komputasi FEM pada Bab 17.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 5.4); Jackson (1999, Bab 5.3).</p>
  </details>
  <details>
  <summary><h3>B. Otomatisasi Batas Divergensi Nol dalam Perhitungan Numerik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa diskretisasi medan B langsung rentan menghasilkan monopolo numerik semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan penjaminan ∇ · B = 0 secara struktural saat mendiskretisasi A.</p>
  <h4>Poin bahasan</h4><p>Kesalahan pembulatan pada diskretisasi B dapat melanggar ∇ · B = 0; pada simulasi plasma/MHD hal ini menimbulkan gaya paralel tak fisis; A menjamin sifat solenoidal hingga presisi mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat divergensi δ = |∇ · B_num| · L / |B|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika B_num = ∇_h × A_h dengan operator diskret yang kompatibel (mis. elemen tepi), maka ∇_h · (∇_h × A_h) = 0 secara eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi magnetostatik 3D di grid N = 100³ sel, menyelesaikan 3 komponen B sambil memaksakan kendala ∇ · B = 0 membutuhkan pengali Lagrange tambahan (4 variabel/node). Dengan A ter-gauge, hanya 3 variabel/node dan tanpa monopolo numerik. Latihan: hitung pengurangan ukuran vektor keadaan (DOF) pada N = 200³.</p>
  <h4>Batas Cakupan</h4><p>Elemen nodal standar tetap bisa memunculkan mode semu jika tidak memakai elemen tepi (Bab 17).</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju elemen tepi Nédélec–Bossavit pada Bab 17.</p>
  <p><strong>Sumber:</strong> Jin (2014, Bab 7.5); Bíró &amp; Preis (1989).</p>
  </details>
  <details>
  <summary><h3>C. Penguraian Simetri dan Reduksi Dimensi Masalah</h3></summary>
  <p><strong>Catatan:</strong> Contoh konkret reduksi masalah vektor 3D menjadi persamaan PDE skalar tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi simetri yang mereduksi (V, A) menjadi satu fungsi skalar.</p>
  <h4>Poin bahasan</h4><p>Simetri translasi z: hanya A_z(x,y); simetri aksial: hanya A_φ(s,z) atau fungsi fluks Ψ = s A_φ; kemudahan menerapkan metode pemisahan variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi fluks magnetik Stokes: Ψ(s,z) = s A_φ(s,z) = Φ_B(s,z)/(2π).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam koordinat silinder aksisimetris: B_s = −(1/s)∂Ψ/∂z dan B_z = (1/s)∂Ψ/∂s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tokamak atau kumparan MRI silindris, menghitung dua komponen (B_s, B_z) direduksi menjadi 1 persamaan skalar Grad–Shafranov/Poisson untuk Ψ(s,z) dengan 2× lebih sedikit variabel. Latihan: buktikan bahwa B · ∇Ψ = 0 sehingga kontur Ψ = konstan membentuk permukaan fluks.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku ketika ada komponen arus azimuth dan aksial yang memecah simetri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi interpretasi kontur 2D dari Subbab 3D.</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 10); Jackson (1999, Bab 5).</p>
  </details>
  <details>
  <summary><h3>D. Kemudahan dalam Formulasi Lagrangian dan Kuantisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mekanika analitik partikel bermuatan wajib memakai (V, A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan Lagrangian partikel bermuatan L(r, v, t) dan momentum kanoniknya.</p>
  <h4>Poin bahasan</h4><p>Gaya Lorentz bergantung kecepatan sehingga tidak berasal dari potensial skalar biasa; potensial tergeneralisasi U = q(V − v · A); momentum kanonik p = mv + qA berbeda dari momentum kinetik mv.</p>
  <h4>Definisi &amp; notasi</h4><p>L: Lagrangian (J); p = ∂L/∂v: momentum kanonik (kg·m/s); H: Hamiltonian (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>L = ½mv² − qV + q(v · A); p = mv + qA; H = (p − qA)²/(2m) + qV.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron (q = −e) dalam medan magnet B = 1 T dengan A = ½(B × r), pada jari-jari r = 1 mm suku potensial |qA| = (1,602×10⁻¹⁹)(0,5×10⁻³) = 8,01×10⁻²³ kg·m/s—sebanding dengan momentum elektron berenergi ≈ 22 keV! Latihan: turunkan gaya Lorentz F = q(E + v × B) dari persamaan Euler–Lagrange.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau partikel non-relativistik; Lagrangian relativistik masuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung untuk efek Aharonov–Bohm pada Bab 16.</p>
  <p><strong>Sumber:</strong> Jackson (1999, Bab 12); Griffiths (2024, Bab 10).</p>
  </details>
  <details>
  <summary><h3>E. Kapan Medan Langsung Lebih Unggul daripada Potensial</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi jujur agar pembaca tidak terjebak menggunakan potensial pada kasus yang lebih rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kriteria praktis kapan sebaiknya bekerja langsung dengan (E, B).</p>
  <h4>Poin bahasan</h4><p>Gelombang bidang homogen (simetri bidang) lebih ringkas dengan (E, B); hukum Gauss dan Ampère integral sederhana; ketidakunikan gauge yang merepotkan pada masalah tanpa syarat batas bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang efisiensi: pilih metode dengan jumlah persamaan/derajat kebebasan efektif terkecil dan syarat batas paling alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria praktis: pakai (E, B) langsung jika hukum integral simetris menyelesaikan masalah dalam 1 baris; pakai (V, A) jika ada banyak sumber, batas kompleks, energi variasiona, atau simulasi FEM.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung E di luar bola bermuatan seragam q memerlukan 1 baris dengan hukum Gauss, sementara menghitung V lalu menurunkan −∇V memerlukan 2 langkah. Sebaliknya, memodelkan medan di sekitar inti motor listrik 3D hampir tidak mungkin dilakukan secara langsung dengan B tanpa potensial A. Latihan: bandingkan langkah untuk gelombang bidang linier di vakum.</p>
  <h4>Batas Cakupan</h4><p>Bersifat panduan metodologis; bukan larangan memakai salah satu formulasi.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan motivasi potensial sebelum masuk ke kebebasan gauge pada Bab 5.</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 15); Griffiths (2024, Bab 10).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kebebasan Gauge dan Transformasi Gauge Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah fakta bahwa pasangan (V, A) tidak unik: terdapat tak terhingga banyak pasangan berbeda yang menghasilkan (E, B) yang identik.</p>
  <details>
  <summary><h3>A. Definisi Transformasi Gauge (V, A) → (V', A')</h3></summary>
  <p><strong>Catatan:</strong> Penurunan lengkap bentuk transformasi gauge dari ketidakunikan A dan V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan aturan transformasi V' dan A' memakai fungsi skalar λ(r,t) sembarang.</p>
  <h4>Poin bahasan</h4><p>B' = B ⇒ A' − A = ∇λ; E' = E ⇒ V' − V = −∂λ/∂t; λ(r,t) adalah fungsi gauge skalar kelas C².</p>
  <h4>Definisi &amp; notasi</h4><p>λ(r,t): fungsi gauge skalar (satuan Wb = V·s = T·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>A' = A + ∇λ dan V' = V − ∂λ/∂t.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika A = 0 dan V = 0 (ruang kosong), memilih λ(x,t) = α x t memberi A' = α t x̂ dan V' = −α x. Namun B' = ∇ × A' = 0 dan E' = −∇V' − ∂A'/∂t = α x̂ − α x̂ = 0! Latihan: periksa E' dan B' untuk λ = A₀ sin(kx − ωt).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau transformasi gauge Abelian U(1) klasik; teori Yang–Mills non-Abelian tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada seluruh Bab 6 hingga Bab 10 untuk berpindah antar-gauge.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.1.2); Jackson (2002, AJP 70, 917).</p>
  </details>
  <details>
  <summary><h3>B. Invariansi Medan, Gaya Lorentz, dan Besaran Terukur</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi besaran fisis yang kebal terhadap transformasi gauge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan besaran gauge-invarian (E, B, ρ, J, S, u) dari besaran bergantung gauge (V, A, p kanonik).</p>
  <h4>Poin bahasan</h4><p>Ketidaktergantungan E, B, gaya Lorentz F, rapat energi u, dan vektor Poynting S; ketergantungan V, A, serta nilai mutlak energi potensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi gauge: sifat invariansi besaran fisis terhadap perubahan lokal λ(r,t).</p>
  <h4>Rumus &amp; prosedur</h4><p>u = ½(ε₀E² + B²/μ₀) dan S = (1/μ₀)(E × B) identik di semua gauge.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua fisikawan memakai gauge berbeda untuk antena dipol: nilai V(r,t) dan A(r,t) keduanya berbeda tajam, namun rapat daya radiasi S(r,t) yang mereka hitung di jarak jauh r = 1 km tepat sama hingga digit terakhir. Latihan: tunjukkan bahwa momentum mekanik mv invarian sedangkan momentum kanonik p = mv + qA bergeser sebesar q∇λ.</p>
  <h4>Batas Cakupan</h4><p>Perubahan fasa kuantum yang tetap memberi interferensi terukur dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci menyelesaikan paradoks kausalitas gauge Coulomb pada Bab 9.</p>
  <p><strong>Sumber:</strong> Jackson &amp; Okun (2001, RMP 73, 663); Griffiths (2024, Bab 10).</p>
  </details>
  <details>
  <summary><h3>C. Gauge sebagai Pilihan Redundansi Deskripsi, Bukan Hukum Baru</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan anggapan keliru bahwa syarat gauge menambah informasi fisika baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa memilih gauge hanya membatasi λ agar solusi PDE menjadi unik.</p>
  <h4>Poin bahasan</h4><p>Kebebasan gauge mencerminkan adanya 4 variabel untuk 2 medan vektor terikat; penetapan syarat gauge (mis. ∇ · A = f) menghasilkan persamaan Poisson/gelombang untuk λ.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi gauge: kendala tambahan yang memaksa λ memenuhi PDE tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencapai ∇ · A' = g(r,t) dari A sembarang, selesaikan ∇²λ = g − ∇ · A.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencapai gauge Coulomb (∇ · A' = 0) dari suatu A dengan ∇ · A = k₀ cos(kz), kita cukup menyelesaikan ∇²λ = −k₀ cos(kz), yang memberi λ = (k₀/k²) cos(kz). Latihan: tuliskan persamaan λ untuk mengubah gauge sembarang menuju gauge Lorenz.</p>
  <h4>Batas Cakupan</h4><p>Keunikan λ masih menyisakan kebebasan gauge residual (Subbab 5D).</p>
  <h4>Keterkaitan</h4><p>Mendasari prosedur perpindahan eksplisit Lorenz ↔ Coulomb (Bab 7–8).</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917); Zangwill (2013, Bab 15).</p>
  </details>
  <details>
  <summary><h3>D. Transformasi Gauge Residual di Dalam Satu Gauge</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa bahkan setelah memilih gauge Coulomb atau Lorenz, masih tersisa kebebasan terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan yang harus dipenuhi λ_res di dalam gauge Coulomb dan gauge Lorenz.</p>
  <h4>Poin bahasan</h4><p>Residual gauge Coulomb: ∇²λ = 0 (fungsi harmonik); residual gauge Lorenz: □λ = 0 (gelombang homogen); pengaruh syarat batas di tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Gauge residual: transformasi λ yang mempertahankan kondisi gauge semula.</p>
  <h4>Rumus &amp; prosedur</h4><p>Coulomb: ∇²λ_res = 0. Lorenz: (∇² − μ₀ε₀ ∂²/∂t²) λ_res = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam gauge Lorenz, gelombang bidang bebas λ_res = λ₀ cos(k · r − ωt) dengan ω = ck memenuhi □λ_res = 0. Akibatnya, dalam ruang vakum kita masih bisa memakai transformasi residual untuk membuat V' = 0 (gauge radiasi). Latihan: buktikan bahwa jika λ_res harmonik dan λ_res → 0 di tak hingga, maka λ_res ≡ 0 di seluruh R³.</p>
  <h4>Batas Cakupan</h4><p>Syarat batas periodik pada rongga tertutup menghasilkan moda harmonik non-nol.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam kuantisasi medan radiasi (pengantar konseptual) dan syarat keunikan FEM.</p>
  <p><strong>Sumber:</strong> Jackson (1999, Bab 6.3); Jackson (2002, AJP 70, 917).</p>
  </details>
  <details>
  <summary><h3>E. Analogi Elektrodinamika dengan Potensial Energi Mekanika</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca berpindah dari kebebasan konstanta tunggal V → V + C menuju fungsi lokal λ(r,t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan simetri pergeseran nol energi mekanik dengan transformasi gauge lokal.</p>
  <h4>Poin bahasan</h4><p>Mekanika: V' = V + C (1 konstanta global); elektrostatika: V' = V + C; elektrodinamika: λ(r,t) (fungsi kontinu bergantung ruang-waktu).</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi global (konstanta) versus transformasi lokal (fungsi ruang dan waktu).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_statik: −∇(V+C) = −∇V; E_dinamik: −∇(V − ∂λ/∂t) − ∂(A + ∇λ)/∂t = −∇V − ∂A/∂t.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam elektrostatika, menggeser nol potensial sebesar C = 100 V tidak mengubah beda potensial ΔV. Dalam elektrodinamika, pergeseran bahkan boleh berbeda di tiap titik dan waktu asalkan dikompensasi serentak oleh ∇λ pada A. Latihan: cek apakah V' = V + f(t) tanpa mengubah A termasuk transformasi gauge yang sah.</p>
  <h4>Batas Cakupan</h4><p>Analogi hanya ilustratif; di tingkat lanjut kebebasan lokal melahirkan interaksi U(1).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual ke sejarah Weyl pada Bab 6.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.1.2); Jackson &amp; Okun (2001, RMP 73, 663).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sejarah Gauge: Dari Maxwell dan Ludvig Lorenz (1867) hingga Weyl (1929)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri akar historis potensial vektor dan meluruskan salah penamaan terkenal antara Ludvig Lorenz dan Hendrik Lorentz.</p>
  <details>
  <summary><h3>A. Potensial Vektor sebagai 'Momentum Elektrotonik' Faraday–Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Asal-usul gagasan potensial vektor sebelum bentuk modern persamaan Maxwell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan makna historis istilah electrotonic state Faraday dan bagaimana Maxwell memformalkannya sebagai A.</p>
  <h4>Poin bahasan</h4><p>Eksperimen induksi Faraday (1831); formulasi matematis Maxwell (1855, 1865, 1873) yang menempatkan A sebagai pusat teori; gaya gerak listrik sebagai −∂A/∂t.</p>
  <h4>Definisi &amp; notasi</h4><p>Momentum elektrotonik: istilah klasik Maxwell untuk potensial vektor A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk Maxwell awal menggunakan 20 persamaan skalar dengan A sebagai variabel utama dan kondisi ∇ · A = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat arus pada kumparan primer berubah, Maxwell membayangkan ruang di sekelilingnya berubah keadaan elektrotoniknya (perubahan A) sehingga menginduksi arus sekunder. Latihan: bandingkan jumlah persamaan Maxwell (1865) terhadap 4 persamaan vektor Heaviside (1885).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsep potensial; tidak membahas biografi panjang tokoh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa Maxwell awalnya memilih gauge Coulomb.</p>
  <p><strong>Sumber:</strong> Jackson &amp; Okun (2001, RMP 73, 663).</p>
  </details>
  <details>
  <summary><h3>B. Ludvig Lorenz (1867) vs Hendrik Lorentz: Meluruskan Salah Atribusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bukti sejarah bahwa syarat ∇ · A + μ₀ε₀∂V/∂t = 0 dirumuskan Ludvig Lorenz 25+ tahun lebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kontribusi Ludvig Valentin Lorenz (Denmark) dari Hendrik Antoon Lorentz (Belanda).</p>
  <h4>Poin bahasan</h4><p>Makalah Lorenz (1867) tentang potensial terlambat; penggunaan kondisi 'Lorenz' oleh Heaviside dan Lorentz (1892/1903); rekomendasi Jackson &amp; Okun (2001) memakai ejaan 'gauge Lorenz'.</p>
  <h4>Definisi &amp; notasi</h4><p>Gauge Lorenz (tanpa 't'): mengacu pada L. V. Lorenz (1829–1891). Transformasi/gaya Lorentz (dengan 't'): mengacu pada H. A. Lorentz (1853–1928).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi Lorenz (1867): ∇ · A + (1/c²) ∂V/∂t = 0 (dalam SI).</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak buku teks abad ke-20 (termasuk edisi lama Griffiths dan Jackson sebelum 2001) menulis 'Lorentz gauge'. Sejak Jackson &amp; Okun (2001) dan Griffiths edisi ke-4/5, ejaan baku ilmiah bergeser ke 'Lorenz gauge'. Latihan: periksa ejaan pada dua referensi utama Anda.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penamaan historis dan akurasi bibliografi.</p>
  <h4>Keterkaitan</h4><p>Dipakai konsisten di seluruh Bab 8 dan Bab 9 buku ini.</p>
  <p><strong>Sumber:</strong> Jackson &amp; Okun (2001, RMP 73, 663); Jackson (2002, AJP 70, 917).</p>
  </details>
  <details>
  <summary><h3>C. Heaviside, Hertz, dan Penyingkiran Sementara Potensial</h3></summary>
  <p><strong>Catatan:</strong> Mengapa akhir abad ke-19 sempat menganggap (V, A) sebagai perancah matematis semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan pragmatisme Heaviside dan Hertz mempromosikan 4 persamaan medan (E, B).</p>
  <h4>Poin bahasan</h4><p>Reformulasi vektor oleh Oliver Heaviside dan Heinrich Hertz (1880-an); penghapusan A dari persamaan gelombang radio; pandangan bahwa hanya medan (E, B) yang nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Maxwell–Heaviside: empat persamaan vektor untuk (E, B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi potensial menghasilkan persamaan gelombang langsung ∇²E − μ₀ε₀∂²E/∂t² = 0 di vakum bebas sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam analisis perambatan gelombang radio di udara bebas, persamaan gelombang untuk E tidak memerlukan A sama sekali sehingga sangat disukai insinyur telekomunikasi awal. Latihan: identifikasi kelemahan pendekatan ini saat ada muatan sumber bergerak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perkembangan antena Hertzian secara eksperimental.</p>
  <h4>Keterkaitan</h4><p>Pandangan ini kelak direvisi secara dramatis oleh mekanika kuantum (Bab 16).</p>
  <p><strong>Sumber:</strong> Jackson &amp; Okun (2001, RMP 73, 663).</p>
  </details>
  <details>
  <summary><h3>D. Vladimir Fock (1926) dan Kelahiran Invariansi Fasa Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Transisi kebebasan gauge dari sekadar kemudahan klasik menjadi simetri fasa fungsi gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan hubungan antara transformasi gauge (V, A) dan perubahan fasa lokal pada ψ.</p>
  <h4>Poin bahasan</h4><p>Persamaan Schrödinger/Klein–Gordon dalam medan elektromagnetik; makalah Fock (1926) menemukan bahwa perubahan λ harus dibarengi rotasi fasa ψ → exp(iqλ/ħ)ψ.</p>
  <h4>Definisi &amp; notasi</h4><p>D_μ = ∂_μ − i(q/ħ)A_μ: turunan kovarian (pengantar konseptual); χ(r,t) = qλ(r,t)/ħ: fasa lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>ψ' = ψ exp(i q λ / ħ) saat A' = A + ∇λ dan V' = V − ∂λ/∂t.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron (q = −e) dan pergeseran fungsi gauge λ = h/(2e) ≈ 2,07×10⁻¹⁵ Wb, fasa fungsi gelombang bergeser tepat sebesar π rad (membalik tanda ψ). Latihan: hitung besar λ yang menggeser fasa elektron sebesar 2π rad.</p>
  <h4>Batas Cakupan</h4><p>Detail interferometri penuh Aharonov–Bohm disimpan untuk Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mengantarkan langsung ke prinsip gauge Hermann Weyl (1929).</p>
  <p><strong>Sumber:</strong> Jackson &amp; Okun (2001, RMP 73, 663).</p>
  </details>
  <details>
  <summary><h3>E. Hermann Weyl (1918–1929) dan Istilah 'Gauge Invariance'</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kata 'gauge' (skala/ukuran panjang) digunakan untuk transformasi fasa elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan gagasan Weyl dari invariansi skala (1918) ke invariansi fasa U(1) (1929).</p>
  <h4>Poin bahasan</h4><p>Upaya penyatuan gravitasi-elektromagnetisme Weyl (1918) yang ditolak Einstein; istilah Jerman Eichinvarianz ('kalibrasi/skala'); koreksi ke invariansi fasa elektromagnetik (1929).</p>
  <h4>Definisi &amp; notasi</h4><p>Eichinvarianz (Jerman) → gauge invariance (Inggris) → invariansi gauge (Indonesia).</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi skala awal exp(∫ A · dx) diganti faktor fasa uniter exp(i (q/ħ) ∫ A · dx).</p>
  <h4>Contoh &amp; latihan</h4><p>Istilah bahasa Inggris 'gauge' bertahan hingga kini pada fisika partikel meski maknanya bukan lagi perubahan panjang penggaris, melainkan perubahan fasa internal. Latihan: rangkum perbedaan fisis antara transformasi skala riil dan fasa kompleks.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori gravitasi konformal atau unifikasi Modern.</p>
  <h4>Keterkaitan</h4><p>Menutup sejarah klasik menuju aplikasi teknis gauge Coulomb (Bab 7).</p>
  <p><strong>Sumber:</strong> Jackson &amp; Okun (2001, RMP 73, 663).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Perbandingan Evolusi Konsep Potensial (1831–1959)</h3></summary>
  <p><strong>Catatan:</strong> Garis waktu singkat sebagai jangkar konseptual sebelum memasuki perhitungan teknis tiap gauge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan logis bagaimana status potensial naik dari alat bantu ke objek fundamental fisika.</p>
  <h4>Poin bahasan</h4><p>1831–1865 (Faraday–Maxwell: pusat teori); 1867 (Lorenz: potensial terlambat); 1885 (Heaviside–Hertz: tersingkir sementara); 1926–1929 (Fock–Weyl: simetri lokal); 1959 (Aharonov–Bohm: efek terukur).</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan status ontologis potensial: variabel utama → perancah matematis → objek fundamental kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta keterkaitan: [Maxwell] → [Lorenz 1867] → [Heaviside] → [Fock/Weyl] → [Aharonov–Bohm 1959].</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam perancangan perangkat listrik 50 Hz (Bab 18), kita memakai pandangan praktis Maxwell/Bíró–Preis; dalam fisika mesoskopik SQUID (Bab 16), kita memakai pandangan Fock/Aharonov–Bohm. Latihan: pilih satu tonggak sejarah dan jelaskan persamaan kunci yang dihasilkannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sejarah QED penuh atau Yang–Mills (1954).</p>
  <h4>Keterkaitan</h4><p>Membuka blok teknis gauge spesifik mulai Bab 7 (Gauge Coulomb).</p>
  <p><strong>Sumber:</strong> Jackson &amp; Okun (2001, RMP 73, 663); Aharonov &amp; Bohm (1959, Phys. Rev. 115, 485).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Gauge Coulomb (∇ · A = 0) dan Pemisahan Medan Transversal–Longitudinal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas gauge Coulomb sebagai pilihan klasik yang memisahkan potensial skalar sesaat dari bagian radiatif transversal.</p>
  <details>
  <summary><h3>A. Syarat Gauge Coulomb dan Reduksi Persamaan Gauss</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan ∇ · A = 0 pada persamaan potensial umum dari Bab 2B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan mengapa V dalam gauge Coulomb selalu memenuhi persamaan Poisson sesaat.</p>
  <h4>Poin bahasan</h4><p>Kondisi ∇ · A = 0; hilangnya suku ∂(∇ · A)/∂t; bentuk solusi integral Coulomb yang hanya bergantung ρ(r', t).</p>
  <h4>Definisi &amp; notasi</h4><p>V_C(r,t): potensial skalar pada gauge Coulomb; A_C(r,t): potensial vektor solenoidal.</p>
  <h4>Rumus &amp; prosedur</h4><p>∇²V_C(r,t) = −ρ(r,t)/ε₀ ⇒ V_C(r,t) = (1/4πε₀) ∫ [ρ(r',t)/|r − r'|] dτ'.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah muatan titik q = 1 nC digerakkan mendadak dari x = 0 ke x = 1 cm pada t = 0, potensial V_C di titik r = 10 cm langsung berubah pada t = 0 sesuai jarak baru (bukan t = r/c ≈ 0,33 ns). Latihan: hitung besar perubahan V_C di (0,10,0) cm sebelum dan sesudah perpindahan tersebut.</p>
  <h4>Batas Cakupan</h4><p>V_C saja bukan medan listrik terukur; suku −∂A_C/∂t memulihkan kausalitas (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan persamaan gelombang A_C pada Subbab 7B.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.1.3); Jackson (1999, Bab 6.3).</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Gelombang A_C dan Arus Transversal J_⊥</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan yang dipenuhi oleh potensial vektor pada gauge Coulomb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan J = J_∥ + J_⊥ dan menunjukkan mengapa hanya J_⊥ yang menjadi sumber gelombang A_C.</p>
  <h4>Poin bahasan</h4><p>Substitusi ∇ · A_C = 0 ke persamaan Ampère–Maxwell; penggunaan hukum kontinuitas ∂ρ/∂t = −∇ · J; pembatalan sempurna antara −μ₀ε₀ ∇(∂V_C/∂t) dan μ₀ J_∥.</p>
  <h4>Definisi &amp; notasi</h4><p>J_∥: arus longitudinal (∇ × J_∥ = 0); J_⊥: arus transversal (∇ · J_⊥ = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>(∇² − μ₀ε₀ ∂²/∂t²) A_C = −μ₀ J_⊥, dengan J_⊥ = J − J_∥ dan J_∥ = −ε₀ ∇(∂V_C/∂t).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gelombang elektromagnetik bidang di ruang hampa (ρ = 0, J = 0), V_C = 0 dan A_C memenuhi ∇²A_C − (1/c²)∂²A_C/∂t² = 0 dengan ∇ · A_C = 0 (sehingga k · A_0 = 0: hanya dua polarisasi transversal). Latihan: verifikasi bahwa ∇ · J_∥ = −∂ρ/∂t.</p>
  <h4>Batas Cakupan</h4><p>Menghitung J_⊥ secara eksplisit di seluruh ruang membutuhkan integral tak lokal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan julukan 'gauge transversal' atau 'gauge radiasi' saat ρ = 0.</p>
  <p><strong>Sumber:</strong> Jackson (1999, Bab 6.3); Jackson (2002, AJP 70, 917).</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Medan Listrik E = E_∥ + E_⊥</h3></summary>
  <p><strong>Catatan:</strong> Interpretasi geometris dekomposisi Helmholtz langsung pada medan listrik dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan komponen longitudinal E_∥ dan transversal E_⊥ dari suatu distribusi muatan-arus.</p>
  <h4>Poin bahasan</h4><p>E_∥ = −∇V_C (sumber ρ, irotasional); E_⊥ = −∂A_C/∂t (solenoidal, bebas divergensi); sifat ortogonal dalam integral energi ∫ E_∥ · E_⊥ dτ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan longitudinal (curl = 0) dan medan transversal (divergensi = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>∫_R³ E_∥ · E_⊥ dτ = −∫ (∇V_C) · E_⊥ dτ = ∫ V_C (∇ · E_⊥) dτ = 0 (integrasi parsial dengan batas nol di tak hingga).</p>
  <h4>Contoh &amp; latihan</h4><p>Energi listrik total terpecah bersih menjadi U_E = ½ε₀ ∫ |E_∥|² dτ + ½ε₀ ∫ |E_⊥|² dτ tanpa suku silang. Energi pertama adalah energi Coulomb murni antar-muatan, sedangkan energi kedua adalah energi foton radiasi. Latihan: tunjukkan syarat peluruhan V_C dan E_⊥ di tak hingga agar suku batas lenyap.</p>
  <h4>Batas Cakupan</h4><p>Pada domain terbatas dengan dinding konduktor tidak sempurna, suku batas tidak otomatis nol.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk analisis energi pada Bab 14 dan kuantisasi radiasi.</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 15.3); Jackson (1999, Bab 6.3).</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan Praktis Gauge Coulomb pada Magnetostatika dan Atom</h3></summary>
  <p><strong>Catatan:</strong> Alasan mengapa fisikawan atom dan insinyur magnet tetap menyukai gauge Coulomb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan komputasi gauge Coulomb untuk sistem muatan lambat (v ≪ c) dan energi statik.</p>
  <h4>Poin bahasan</h4><p>Hanya 2 polarisasi fisis untuk medan radiasi; interaksi Coulomb antar-elektron dalam atom terpisah tegas sebagai V_C = Σ e²/(4πε₀r_ij); pada magnetostatika, ∇²A = −μ₀J terpisah per komponen Kartesian.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi dipol listrik atomik dalam gauge Coulomb: H_int ≈ −(q/m) p · A_⊥(r,t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada magnetostatika (∂/∂t = 0): ∇²A_x = −μ₀J_x, ∇²A_y = −μ₀J_y, ∇²A_z = −μ₀J_z.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung interaksi dua elektron di atom helium, gauge Coulomb langsung memakai V = e²/(4πε₀r₁₂) tanpa membawa derajat kebebasan foton skalar dan longitudinal yang tak fisis. Latihan: jelaskan mengapa dalam magnetostatika murni, gauge Coulomb dan gauge Lorenz memberikan persamaan identik untuk A.</p>
  <h4>Batas Cakupan</h4><p>Tidak kovarian secara relativistik (perlu Buku 07 untuk perbandingan penuh dengan gauge Lorenz).</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan penggunaan ∇ · A = 0 pada FEM magnetostatik (Bab 17).</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.1.3); Zangwill (2013, Bab 15).</p>
  </details>
  <details>
  <summary><h3>E. Kelemahan Utama Gauge Coulomb untuk Masalah Radiasi Bebas</h3></summary>
  <p><strong>Catatan:</strong> Tantangan praktis menggunakan J_⊥ dan potensial skalar sesaat pada perancangan antena dan sistem berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi situasi ketika gauge Coulomb menjadi jauh lebih rumit daripada gauge Lorenz.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan menghitung arus transversal tak lokal J_⊥ di seluruh ruang; munculnya suku pembatalan superluminal antara E_∥ dan bagian longitudinal semu dari A_C; hilangnya simetri ruang-waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku tak lokal: besaran di r bergantung pada integral sumber di seluruh ruang R³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk muatan titik tunggal bergerak cepat, A_C tidak lagi memiliki bentuk tertutup sesederhana potensial Liénard–Wiechert di gauge Lorenz.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada antena dipol berosilasi frekuensi f = 300 MHz (λ = 1 m), menghitung medan jauh menggunakan gauge Lorenz hanya membutuhkan 1 integral kawat lokal A_L(r,t). Menggunakan gauge Coulomb mewajibkan kita menghitung J_⊥ di seluruh ruang termasuk di luar kawat! Latihan: identifikasi apakah gauge Coulomb cocok untuk simulasi gelombang radar 10 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulus gangguan QED dalam gauge Coulomb.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama beralih ke gauge Lorenz pada Bab 8.</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917); Griffiths (2024, Bab 10).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Gauge Lorenz (∇ · A + μ₀ε₀ ∂_t V = 0) dan Persamaan Gelombang Terpisah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan gauge Lorenz yang memisahkan sepenuhnya persamaan potensial skalar dan vektor menjadi persamaan gelombang identik.</p>
  <details>
  <summary><h3>A. Syarat Gauge Lorenz dan Dekopling Total Persamaan Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan ∇ · A + μ₀ε₀ ∂V/∂t = 0 pada dua persamaan terkopel dari Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan gelombang tak homogen terpisah untuk V dan A.</p>
  <h4>Poin bahasan</h4><p>Pemilihan ∇ · A = −μ₀ε₀ ∂V/∂t; lenyapnya suku gradien pada persamaan Ampère–Maxwell; munculnya −μ₀ε₀ ∂²V/∂t² pada persamaan Gauss.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator d'Alembertian: □² ≡ ∇² − (1/c²)∂²/∂t² (satuan m⁻²), dengan c = 1/√(μ₀ε₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>∇²V − (1/c²) ∂²V/∂t² = −ρ/ε₀;  ∇²A − (1/c²) ∂²A/∂t² = −μ₀J.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam koordinat Kartesian, empat persamaan Maxwell terkopel menyusut menjadi 4 persamaan gelombang skalar identik (satu untuk V, masing-masing satu untuk A_x, A_y, A_z) yang semuanya dapat diselesaikan dengan fungsi Green yang sama! Latihan: verifikasi bahwa menerapkan ∇ · ke persamaan A dan (1/c²)∂/∂t ke persamaan V menghasilkan hukum kontinuitas ∂ρ/∂t + ∇ · J = 0.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan bentuk kovarian empat-dimensi ∂_μ A^μ = 0 diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung untuk solusi fungsi Green terlambat pada Bab 11.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.1.4); Jackson (1999, Bab 6.3).</p>
  </details>
  <details>
  <summary><h3>B. Bukti Konsistensi Hukum Kontinuitas Muatan dengan Gauge Lorenz</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kondisi Lorenz tetap terjaga sepanjang evolusi waktu selama muatan kekal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa kombinasi f = ∇ · A + μ₀ε₀ ∂V/∂t memenuhi persamaan gelombang homogen.</p>
  <h4>Poin bahasan</h4><p>Kaitan langsung ∂ρ/∂t + ∇ · J = 0 dengan kelestarian kondisi Lorenz; ketidakmungkinan memakai gauge Lorenz jika ada sumber yang melanggar kekekalan muatan.</p>
  <h4>Definisi &amp; notasi</h4><p>f(r,t) ≡ ∇ · A + (1/c²) ∂V/∂t (satuan T).</p>
  <h4>Rumus &amp; prosedur</h4><p>□² f = −μ₀ (∇ · J + ∂ρ/∂t) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada t = 0 kita memilih kondisi awal f = 0 dan ∂f/∂t = 0 serta seluruh sumber memenuhi ∇ · J = −∂ρ/∂t, maka f(r,t) = 0 untuk semua t &gt; 0. Latihan: tunjukkan apa yang terjadi pada □²f jika suatu model hipotetis menyuntikkan muatan tanpa arus.</p>
  <h4>Batas Cakupan</h4><p>Bukan bukti adanya muatan kekal; kekekalan muatan adalah fakta eksperimental.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat uji validitas saat membuat simulasi numerik berbasis potensial.</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 15.3); Jackson (1999, Bab 6.3).</p>
  </details>
  <details>
  <summary><h3>C. Membangun Transformasi Eksplisit dari Gauge Sembarang ke Gauge Lorenz</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara konstruktif bahwa gauge Lorenz selalu dapat dicapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan gelombang untuk λ yang membawa (V, A) sembarang ke gauge Lorenz.</p>
  <h4>Poin bahasan</h4><p>Substitusi A' = A + ∇λ dan V' = V − ∂λ/∂t ke syarat Lorenz; persamaan gelombang tak homogen untuk λ.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumber efektif gauge: g(r,t) = −(∇ · A + μ₀ε₀ ∂V/∂t).</p>
  <h4>Rumus &amp; prosedur</h4><p>∇²λ − (1/c²) ∂²λ/∂t² = −(∇ · A + μ₀ε₀ ∂V/∂t).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena persamaan ini berbentuk persamaan gelombang skalar yang persis sama dengan persamaan V dan A, solusi terlambat λ(r,t) selalu ada untuk sumber terbatas. Latihan: tulis bentuk λ(r,t) dalam domain frekuensi (phasor e⁻ⁱωᵗ) untuk mengubah potensial harmonik waktu ke gauge Lorenz.</p>
  <h4>Batas Cakupan</h4><p>Keberadaan solusi memerlukan syarat peluruhan/radiasi Sommerfeld di tak hingga.</p>
  <h4>Keterkaitan</h4><p>Melengkapi transformasi eksplisit Lorenz ↔ Coulomb pada Bab 9.</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917); Griffiths (2024, Bab 10.1.4).</p>
  </details>
  <details>
  <summary><h3>D. Bentuk Harmonika Waktu (Persamaan Helmholtz) dalam Gauge Lorenz</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan gelombang menjadi bentuk phasor untuk sumber sinusoidal e⁻ⁱωᵗ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah persamaan gelombang potensial menjadi persamaan Helmholtz tak homogen.</p>
  <h4>Poin bahasan</h4><p>Substitusi ∂/∂t → −iω; bilangan gelombang k = ω/c; hubungan langsung Ã dan Ṽ melalui kondisi Lorenz aljabar Ṽ = (c²/iω) ∇ · Ã.</p>
  <h4>Definisi &amp; notasi</h4><p>k = ω/c = 2π/λ: bilangan gelombang (rad/m); Ṽ(r), Ã(r): amplitudo kompleks (phasor).</p>
  <h4>Rumus &amp; prosedur</h4><p>(∇² + k²) Ã = −μ₀ J̃;  Ṽ = (1 / (iωμ₀ε₀)) ∇ · Ã = −(ic/k) ∇ · Ã.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemodelan antena dipol di frekuensi f = 1 GHz (k ≈ 20,96 rad/m), kita cukup menyelesaikan 1 persamaan Helmholtz untuk Ã_z, lalu Ṽ langsung didapat melalui turunan pertama tanpa menyelesaikan PDE kedua! Latihan: hitung Ṽ dan Ẽ dari Ã_z untuk arus seragam pendek dz.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada rezim linier kondisi tunak sinusoidal (steady-state harmonic).</p>
  <h4>Keterkaitan</h4><p>Sangat sering dipakai dalam perangkat lunak FEM frekuensi tinggi (Bab 17).</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 15 &amp; 20); Jackson (1999, Bab 9).</p>
  </details>
  <details>
  <summary><h3>E. Simetri Perlakuan antara Potensial Skalar dan Vektor</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kesetaraan bentuk matematika V/c dan A yang memuluskan transisi ke relativitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pasangan simetris (V/c, A) dan (cρ, J) sebagai persiapan jembatan ke Buku 07.</p>
  <h4>Poin bahasan</h4><p>Penulisan ulang persamaan gelombang V/c dan A; kesamaan konstanta kopling μ₀; alasan mengapa gauge Lorenz dipilih dalam elektrodinamika relativistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan skalar–vektor ternormalisasi: (V/c, A) bersatuan T·m; (cρ, J) bersatuan A/m².</p>
  <h4>Rumus &amp; prosedur</h4><p>□²(V/c) = −μ₀(cρ) dan □²A = −μ₀J.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan normalisasi V/c, perbandingan kontribusi skalar dan vektor pada muatan bergerak v menjadi sangat transparan: karena J = ρv, maka A/ (V/c) ~ v/c. Untuk v = 0,1c, besar |A| kira-kira 10% dari V/c. Latihan: cek bahwa satuan V/c identik dengan satuan A.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan transformasi Lorentz atau tensor kovarian F^μν (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan menyiapkan analisis paradoks kausalitas pada Bab 9.</p>
  <p><strong>Sumber:</strong> Jackson (1999, Bab 11); Griffiths (2024, Bab 10 &amp; 12).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kausalitas pada Gauge Coulomb versus Gauge Lorenz</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah salah satu topik paling menantang dan indah dalam elektrodinamika klasik: mengapa E tetap kausal meski V_C berubah seketika.</p>
  <details>
  <summary><h3>A. Paradoks Potensial Coulomb Sesaat (Action-at-a-Distance Semu)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan dengan tajam tampak bertentangannya V_C(r,t) dengan batas kelajuan cahaya c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perambatan potensial bergantung gauge dari perambatan sinyal fisis terukur.</p>
  <h4>Poin bahasan</h4><p>Jika ρ(r',t) berubah di titik asal pada t = 0, V_C langsung berubah di jarak r = 1 tahun cahaya; mengapa hal ini tidak dapat dipakai mengirim pesan lebih cepat dari c.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal kausal: perubahan pada medan terukur (E, B) di r akibat sumber di r' hanya terjadi pada t ≥ |r − r'|/c.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔV_C ≠ 0 untuk t &lt; r/c, namun ΔE = −∇(ΔV_C) − ∂(ΔA_C)/∂t = 0 untuk t &lt; r/c.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamat di jarak d = 3×10⁸ m (1 detik cahaya) dari pemancar radio tidak akan melihat jarum pengukur E bergerak pada t = 0,5 s, meskipun komponen teoritis −∇V_C sudah berubah. Latihan: jelaskan mengapa E_∥ saja tidak dapat diukur secara lokal.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau elektrodinamika klasik di ruang hampa.</p>
  <h4>Keterkaitan</h4><p>Pembuktian pembatalan matematis diberikan pada Subbab 9B dan 9C.</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917); Griffiths (2024, Bab 10.1.3).</p>
  </details>
  <details>
  <summary><h3>B. Pembatalan Sempurna Suku Sesaat oleh −∂A_C/∂t</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara eksplisit bagaimana komponen longitudinal dari A_C menghapus bagian sesaat V_C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan −∂A_C/∂t yang membatalkan −∇V_C di luar kerucut cahaya.</p>
  <h4>Poin bahasan</h4><p>Menggunakan transformasi explícit Jackson (2002) dari gauge Lorenz ke gauge Coulomb; bentuk fungsi gauge χ_C(r,t); pembatalan eksak E_sesaat pada t &lt; ℛ/c.</p>
  <h4>Definisi &amp; notasi</h4><p>χ_C(r,t): fungsi gauge penghubung dari potensial Lorenz (V_L, A_L) ke Coulomb (V_C, A_C).</p>
  <h4>Rumus &amp; prosedur</h4><p>A_C = A_L + ∇χ_C dan V_C = V_L − ∂χ_C/∂t, sehingga ∇²χ_C = −∇·A_L = (1/c²)∂_t V_L. Dalam satuan SI (Jackson 2002, Pers. 3.12), fungsi gauge eksplisit dari gauge Lorenz ke gauge Coulomb adalah χ_C(r,t) = −(1/4πε₀) ∫ (d³r'/ℛ) ∫_{t−ℛ/c}^{t} ρ(r',t') dt', yang memenuhi ∂_t χ_C = V_L − V_C serta ∇²(∂_t χ_C) = (1/c²)∂_t² V_L secara eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk arus impulsif pendek di titik asal pada t = 0, bagian sesaat pada E_C = −∇V_C berbanding 1/r³ dan muncul seketika. Suku −∂A_C/∂t memiliki komponen berbanding −1/r³ tepat berlawanan tanda pada semua t &lt; r/c sehingga jumlahnya persis nol! Latihan: periksa syarat agar ∇ · A_C = 0 terpenuhi dari transformasi χ_C.</p>
  <h4>Batas Cakupan</h4><p>Derivasi lengkap memakai teorema Fourier atau metode Jackson (2002) yang dipadatkan pada intinya.</p>
  <h4>Keterkaitan</h4><p>Bukti utama atas prinsip bahwa hanya kombinasi gauge-invarian yang bersifat kausal.</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917, Bagian III).</p>
  </details>
  <details>
  <summary><h3>C. Kausalitas pada Medan Terukur: Persamaan Jefimenko sebagai Tolok Ukur</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan medan E dan B dari gauge Coulomb dan Lorenz langsung terhadap bentuk kausal eksplisit Jefimenko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa baik gauge Coulomb maupun Lorenz menghasilkan persamaan Jefimenko yang sama persis.</p>
  <h4>Poin bahasan</h4><p>Persamaan Jefimenko hanya melibatkan waktu terlambat t_r = t − ℛ/c; tidak ada suku sesaat sama sekali; bukti pamungkas ekuivalensi fisik kedua gauge.</p>
  <h4>Definisi &amp; notasi</h4><p>t_r = t − |r − r'|/c: waktu terlambat (retarded time).</p>
  <h4>Rumus &amp; prosedur</h4><p>E(r,t) = (1/4πε₀) ∫ [ (ρ(r',t_r)/ℛ²) ℛ̂ + (ρ̇(r',t_r)/(cℛ)) ℛ̂ − (J̇(r',t_r)/(c²ℛ)) ] dτ'.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila Anda membandingkan E yang diturunkan dari (V_L, A_L) pada Bab 11 dengan E dari (V_C, A_C) pada Subbab 9B untuk dipol berosilasi p(t) = p₀ cos(ωt), keduanya tepat mereduksi ke bentuk Jefimenko yang merambat pada kelajuan c. Latihan: periksa batas statik (ρ̇ = 0, J̇ = 0) dari persamaan Jefimenko.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan panjang persamaan Jefimenko secara vektor komponen demi komponen.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke solusi potensial terlambat pada Bab 11.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.2.2); Jackson (2002, AJP 70, 917).</p>
  </details>
  <details>
  <summary><h3>D. Contoh Numerik: Dipol Listrik yang Dinyalakan Mendadak</h3></summary>
  <p><strong>Catatan:</strong> Ilustrasi konkret angka demi angka atas pembatalan suku sesaat pada titik pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri tanda dan orde magnitudo komponen E_∥ dan E_⊥ pada t &lt; r/c.</p>
  <h4>Poin bahasan</h4><p>Dipol di r' = 0 naik linier p(t) = α t untuk t &gt; 0; di bidang ekuator (θ = 90°), hitung E_∥ dari −∇V_C dan E_⊥ dari −∂A_C/∂t pada t &lt; r/c.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipol p(t) = q d(t); laju arus dipol I(t) d = ṗ(t) = α.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada θ = 90° dan t &lt; r/c: E_∥ = −p(t)/(4πε₀r³) = −αt/(4πε₀r³), sementara bagian sesaat E_⊥ = +αt/(4πε₀r³) ⇒ E_total = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan α = 10⁻⁶ C·m/s (arus 1 mA melintasi 1 mm) dan r = 3 m (waktu tempuh r/c = 10 ns). Pada t = 5 ns, E_∥ = −1,66 × 10⁻⁶ V/m dan komponen sesaat E_⊥ = +1,66 × 10⁻⁶ V/m—jumlah tepat 0,0 V/m! Latihan: hitung besar E_∥ pada t = 8 ns dan verifikasi pembatalannya.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk rezim medan dekat (dipol titik ideal) sebelum muka gelombang tiba di r.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi dari pembuktian formal Subbab 9B.</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917); Zangwill (2013, Bab 15).</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Informasi Tidak Pernah Melampaui c pada Gauge Apa Pun</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan konseptual untuk menangkis klaim menyesatkan tentang sinyal superluminal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan 'non-lokalitas matematis potensial' dari 'pelanggaran kausalitas fisika'.</p>
  <h4>Poin bahasan</h4><p>Setiap detektor berinteraksi melalui gaya Lorentz F = q(E + v × B) atau fasa loop tertutup ∮ A · dl; tidak ada alat ukur lokal yang peka pada V_C murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Kausalitas Einstein: kecepatan grup sinyal pembawa informasi ≤ c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi bebas sinyal superluminal: ∀ t &lt; |r − r'|/c, δE(r,t)/δρ(r',0) = 0 dan δB(r,t)/δJ(r',0) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbedaan antara V_C dan V_L mirip dengan perbedaan dua sistem koordinat peta: mengubah garis bujur acuan seketika memindahkan semua angka koordinat kota di dunia, namun jarak fisik antar kota tidak berubah sedikit pun. Latihan: berikan argumen serupa terhadap efek Aharonov–Bohm yang bersifat non-lokal tetapi tetap kausal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas paradoks EPR/Bell pada mekanika kuantum.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan diskusi ke pilihan gauge alternatif yang praktis pada Bab 10.</p>
  <p><strong>Sumber:</strong> Jackson &amp; Okun (2001, RMP 73, 663); Jackson (2002, AJP 70, 917).</p>
  </details>
  <details>
  <summary><h3>F. Tabel Komparatif Gauge Coulomb vs Gauge Lorenz</h3></summary>
  <p><strong>Catatan:</strong> Sintesis satu halaman yang membandingkan kedua gauge utama berdasarkan seluruh aspek teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih secara cepat antara gauge Coulomb dan Lorenz berdasarkan jenis masalah.</p>
  <h4>Poin bahasan</h4><p>Perbandingan syarat, persamaan V, persamaan A, kausalitas eksplisit, kovariansi, jumlah polarisasi bebas, dan domain aplikasi utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pemilihan: sifat sumber (statik/lambat vs radiatif/cepat) dan jenis perangkat lunak/metode analisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan: Coulomb (∇·A = 0, V sesaat, 2 polarisasi fisis, ideal magnetostatik/atom); Lorenz (∇·A + c⁻²∂_t V = 0, V &amp; A terlambat, kovarian, ideal radiasi/antena).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung induktansi transformator 50 Hz, pilih gauge Coulomb. Untuk menghitung pola radiasi antena Yagi 145 MHz, pilih gauge Lorenz. Latihan: tentukan pilihan gauge terbaik untuk 3 kasus: plasma fusi, pandu gelombang radar, dan kalkulasi ikatan molekul.</p>
  <h4>Batas Cakupan</h4><p>Gauge khusus lain (temporal, multipol, aksial) ditambahkan pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup blok perbandingan dua gauge utama sebelum eksplorasi gauge khusus (Bab 10).</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10); Jackson (1999, Bab 6.3); Jackson (2002).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Gauge Khusus Lainnya: Temporal, Multipol (Poincaré), dan Fock–Schwinger</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan beberapa gauge non-standar yang sangat tajam untuk masalah spesifik seperti optika atom, simulasi waktu, dan teori medan.</p>
  <details>
  <summary><h3>A. Gauge Temporal (Weyl / Hamiltonian): V = 0</h3></summary>
  <p><strong>Catatan:</strong> Menghapus potensial skalar seluruhnya sehingga seluruh medan listrik tersimpan pada −∂A/∂t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan aturan transformasi ke gauge V = 0 dan menuliskan bentuk E serta hukum Gauss.</p>
  <h4>Poin bahasan</h4><p>Pilih ∂λ/∂t = V sehingga V' = 0; E = −∂A/∂t; hukum Gauss menjadi kendala kondisi awal ∇ · (∂A/∂t) = −ρ/ε₀; sering dipakai pada simulasi domain waktu (FEM/FDTD).</p>
  <h4>Definisi &amp; notasi</h4><p>Gauge temporal (juga disebut gauge Weyl atau Hamiltonian): V = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ(r,t) = ∫_{t₀}^{t} V(r,t') dt';  E = −∂A'/∂t;  B = ∇ × A'.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk medan elektrostatik E₀ = −∇V₀(r), dalam gauge temporal V' = 0 dan A'(r,t) = −E₀(r) t (bertumbuh linier terhadap waktu, meski E dan B tetap statik!). Latihan: periksa apakah ∇ × A' = 0 dan −∂A'/∂t = E₀ terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Pertumbuhan sekuler A' ∝ t menyulitkan stabilitas jangka panjang jika ada muatan statik.</p>
  <h4>Keterkaitan</h4><p>Diterapkan secara luas sebagai formulasi A* (modified vector potential) pada FEM arus eddy (Bab 17–18).</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917, Bagian V); Bíró &amp; Preis (1989).</p>
  </details>
  <details>
  <summary><h3>B. Gauge Multipol (Poincaré): r · A(r,t) = 0</h3></summary>
  <p><strong>Catatan:</strong> Gauge elegan yang menuliskan potensial secara langsung sebagai integral medan E dan B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan gauge Poincaré pada interaksi atom–cahaya (aproksimasi dipol).</p>
  <h4>Poin bahasan</h4><p>Syarat r · A = 0; ekspresi eksplisit V dan A dalam E dan B; munculnya interaksi −d · E langsung tanpa suku p · A dalam Hamiltonian atom.</p>
  <h4>Definisi &amp; notasi</h4><p>Gauge Poincaré / multipol / Power–Zienau–Woolley (non-relativistik).</p>
  <h4>Rumus &amp; prosedur</h4><p>V(r,t) = −r · ∫₀¹ E(ur, t) du;  A(r,t) = −r × ∫₀¹ B(ur, t) u du.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk medan seragam E(t) dan B(t), integral memberi V(r,t) = −r · E(t) dan A(r,t) = −½ (r × B(t))—persis bentuk standar potensial dipol listrik dan magnetik! Latihan: periksa bahwa r · A = 0 dan ∇ × A = B untuk B seragam.</p>
  <h4>Batas Cakupan</h4><p>Memilih titik asal r = 0 secara istimewa sehingga melanggar simetri translasi eksplisit.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk penurunan energi dipol listrik dan magnetik (Bab 14).</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917, Bagian VI); Zangwill (2013, Bab 15).</p>
  </details>
  <details>
  <summary><h3>C. Gauge Fock–Schwinger (Koordinat Relativistik) Secara Konseptual</h3></summary>
  <p><strong>Catatan:</strong> Perluasan kovarian dari gauge Poincaré sebagai pengantar ringan sebelum Buku 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gagasan dasar kondisi x^μ A_μ = 0 dan kaitannya dengan r · A = 0.</p>
  <h4>Poin bahasan</h4><p>Hubungan batas statik/lambat dari x^μ A_μ = 0 menuju r · A = 0; kegunaan dalam perhitungan gangguan medan latar konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>x^μ: empat-posisi (ct, r); A_μ: empat-potensial (dibahas penuh di Buku 07).</p>
  <h4>Rumus &amp; prosedur</h4><p>x^μ A_μ = 0 ⇔ r · A − t V = 0 (dalam konvensi tanda +,−,−,−).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ruang dengan medan magnet B konstan dan E = 0, baik gauge Poincaré maupun Fock–Schwinger menghasilkan A = ½(B × r) dan V = 0. Latihan: cek bahwa r · [½(B × r)] = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ekspansi tensorial F_μν (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gauge non-relativistik Poincaré dengan literatur lanjut.</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917, Bagian VII).</p>
  </details>
  <details>
  <summary><h3>D. Gauge Kecepatan (v-gauge) dan Interpolasi Berparameter</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan keluarga kontinu gauge yang menghubungkan Coulomb dan Lorenz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep gauge interpolasi berparameter v antara c → ∞ (Coulomb) dan v = c (Lorenz).</p>
  <h4>Poin bahasan</h4><p>Definisi ∇ · A + (1/v²) ∂V/∂t = 0; kasus khusus v = c (Lorenz), v → ∞ (Coulomb), dan v = 0 (batas temporal); makna fisik kelajuan propagasi potensial semu v.</p>
  <h4>Definisi &amp; notasi</h4><p>v: parameter kecepatan (m/s) dalam syarat v-gauge; bukan kelajuan sinyal fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>∇ · A + (1/v²) ∂V/∂t = 0 ⇒ (∇² − v⁻² ∂²/∂t²) V = −ρ/ε₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Eksperimen pikiran yang luar biasa: dalam v-gauge, potensial skalar V merambat pada kecepatan semu v = 0,5c (lebih lambat dari cahaya!), namun medan terukur E dan B tetap tepat merambat pada c! Latihan: periksa nilai batas v → ∞ dan v → c.</p>
  <h4>Batas Cakupan</h4><p>Bersifat pedagogis dan jarang dipakai untuk perhitungan teknik rutin.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali pelajaran kausalitas dari Bab 9.</p>
  <p><strong>Sumber:</strong> Jackson (2002, AJP 70, 917, Bagian IV).</p>
  </details>
  <details>
  <summary><h3>E. Gauge Penaltized dan Gauge Coulomb–Lorenz dalam Komputasi FEM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gauge diimplementasikan secara numerik untuk menghilangkan singularitas matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami fungsi suku penalti −∇(ν ∇ · A) atau gauge pohon–kotree pada solver FEM.</p>
  <h4>Poin bahasan</h4><p>Singularitas operator curl-curl karena ker(curl) = im(grad); metode gauge Coulomb dengan suku penalti (penalty term) dan metode tree-cotree gauging pada elemen tepi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel (ruang nol) operator curl: semua medan gradien ∇φ memiliki ∇ × (∇φ) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan curl-curl ter-penalti: ∇ × (ν ∇ × A) − ∇(ν_g ∇ · A) = J, dengan ν = 1/μ.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa penetapan gauge pada magnetostatik 3D, matriks sistem FEM menjadi singular (determinan nol atau condition number meledak &gt; 10¹²). Menambahkan suku penalti ν_g ≈ ν menurunkan condition number drastis sehingga solver iteratif konvergen dalam puluhan iterasi. Latihan: jelaskan mengapa elemen tepi memungkinkan tree-cotree gauging.</p>
  <h4>Batas Cakupan</h4><p>Implementasi detail kode matriks dibahas pada Bab 17–18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju blok aplikasi FEM di akhir buku.</p>
  <p><strong>Sumber:</strong> Bíró &amp; Preis (1989); Jin (2014, Bab 7.5).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Persamaan Gelombang Potensial dan Fungsi Green Terlambat (Retarded)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan persamaan gelombang tak homogen dalam gauge Lorenz menggunakan fungsi Green kausal.</p>
  <details>
  <summary><h3>A. Fungsi Green untuk Operator d'Alembertian 3D+1</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi dasar dari sumber titik impulsif δ³(r − r') δ(t − t').</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi solusi fungsi Green terlambat G_+ dan membedakannya dari fungsi Green maju G_−.</p>
  <h4>Poin bahasan</h4><p>Definisi persamaan □² G = −δ³(r − r') δ(t − t'); dua solusi matematis: G_+ (terlambat/kausal) dan G_− (maju/akausal); alasan fisis membuang G_−.</p>
  <h4>Definisi &amp; notasi</h4><p>ℛ = |r − r'|; τ = t − t'; δ: fungsi delta Dirac.</p>
  <h4>Rumus &amp; prosedur</h4><p>G_+(r,t; r',t') = δ(t − t' − ℛ/c) / (4π ℛ).</p>
  <h4>Contoh &amp; latihan</h4><p>Kilatan cahaya dari muatan impulsif di titik asal pada t' = 0 hanya tiba di bola radius ℛ = ct. Pada ℛ = 300 m, delta Dirac menyala tepat pada t = 1,00 μs. Latihan: periksa dimensi satuan [G_+] dalam SI.</p>
  <h4>Batas Cakupan</h4><p>Berlaku di ruang bebas tak terbatas R³ tanpa dinding pemantul.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menurunkan potensial terlambat pada Subbab 11B.</p>
  <p><strong>Sumber:</strong> Jackson (1999, Bab 6.4); Zangwill (2013, Bab 20).</p>
  </details>
  <details>
  <summary><h3>B. Integral Potensial Terlambat (Retarded Potentials)</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan rumus umum V(r,t) dan A(r,t) dalam gauge Lorenz untuk sembarang sumber terlokalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menginterpretasikan integral potensial terlambat untuk ρ dan J.</p>
  <h4>Poin bahasan</h4><p>Konvolusi G_+ dengan sumber ρ/ε₀ dan μ₀J; substitusi waktu terlambat t_r = t − ℛ/c; syarat konvergensi di tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>t_r = t − |r − r'|/c: waktu pancaran sumber yang sinyalnya mencapai r pada waktu t.</p>
  <h4>Rumus &amp; prosedur</h4><p>V(r,t) = (1/4πε₀) ∫ [ρ(r', t_r)/ℛ] dτ';  A(r,t) = (μ₀/4π) ∫ [J(r', t_r)/ℛ] dτ'.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sebuah bola tipis bermuatan total q(t) yang berosilasi harmonis q(t) = q₀ cos(ωt) di pusat koordinat, di jarak jauh r potensialnya adalah V(r,t) = q₀ cos(ωt − kr)/(4πε₀r). Latihan: hitung beda fasa antara pusat (r = 0) dan titik r = 2,5 m untuk frekuensi f = 60 MHz.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk medium vakum homogen isotropik.</p>
  <h4>Keterkaitan</h4><p>Dasar untuk perhitungan radiasi dipol dan muatan bergerak pada Bab 12.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.2.1); Jackson (1999, Bab 6.5).</p>
  </details>
  <details>
  <summary><h3>C. Waktu Terlambat pada Sumber Statik vs Sumber Berosilasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami transisi mulus dari integral terlambat kembali ke hukum Coulomb dan Biot–Savart.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas panjang gelombang dan ukuran sumber ketika keterlambatan dapat diabaikan.</p>
  <h4>Poin bahasan</h4><p>Jika ρ dan J tidak bergantung waktu, t_r = t dan rumus menyusut eksak ke potensial statik; ekspansi Taylor ρ(r', t_r) untuk sumber kecil d ≪ λ.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Fresnel / parameter retardasi: ωd/c = 2πd/λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ(r', t − r/c + r̂·r'/c) ≈ ρ(r', t − r/c) + (r̂·r'/c) ρ̇(r', t − r/c) + ….</p>
  <h4>Contoh &amp; latihan</h4><p>Pada antena dipol berukuran d = 1 cm yang bekerja di f = 1 MHz (λ = 300 m), parameter retardasi melintasi antena adalah 2π(0,01)/300 ≈ 2,1×10⁻⁴ rad (beda fasa lintas antena dapat diabaikan). Latihan: hitung parameter retardasi untuk antena yang sama pada f = 1 GHz.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi gagal di dalam zona sangat dekat jika d sebanding dengan ℛ.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada aproksimasi dipol listrik radiatif pada Bab 12.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.2 &amp; 11.1); Zangwill (2013, Bab 20).</p>
  </details>
  <details>
  <summary><h3>D. Kondisi Radiasi Sommerfeld di Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keunikan solusi gelombang keluar (outgoing wave) pada domain tak terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan syarat batas radiasi Sommerfeld untuk Ã(r) di ruang 3D.</p>
  <h4>Poin bahasan</h4><p>Mengapa syarat Ã → 0 saja tidak cukup untuk persamaan Helmholtz; membedakan gelombang keluar e⁺ⁱᵏʳ/r dari gelombang masuk e⁻ⁱᵏʳ/r.</p>
  <h4>Definisi &amp; notasi</h4><p>Gelombang keluar: merambat menuju r → ∞ seiring bertambahnya waktu (konvensi e⁻ⁱωᵗ).</p>
  <h4>Rumus &amp; prosedur</h4><p>lim_{r→∞} r (∂Ã/∂r − ik Ã) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Gelombang bola keluar Ã = (A₀/r) e⁺ⁱᵏʳ memberi ∂Ã/∂r − ik Ã = −A₀ e⁺ⁱᵏʳ/r², sehingga r(∂Ã/∂r − ik Ã) = −A₀ e⁺ⁱᵏʳ/r → 0. Sebaliknya, gelombang masuk e⁻ⁱᵏʳ/r menghasilkan limit −2ik A₀ e⁻ⁱᵏʳ ≠ 0. Latihan: uji syarat ini untuk solusi silinder 2D.</p>
  <h4>Batas Cakupan</h4><p>Syarat batas penyerap (ABC/PML) pada domain FEM terpotong dibahas singkat di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Mencegah refleksi semu saat memodelkan domain terbuka dalam FEM frekuensi tinggi.</p>
  <p><strong>Sumber:</strong> Jin (2014, Bab 1 &amp; 9); Jackson (1999, Bab 9).</p>
  </details>
  <details>
  <summary><h3>E. Solusi Gelombang di Domain Frekuensi dengan Fungsi Green Helmholtz</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan solusi waktu terlambat dengan transformasi Fourier-nya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk fungsi Green Helmholtz e⁺ⁱᵏℛ/(4πℛ) dan menerapkannya pada sumber arus monokromatik.</p>
  <h4>Poin bahasan</h4><p>Transformasi Fourier dari δ(t − t' − ℛ/c) menghasilkan e⁺ⁱᵏℛ; ekspresi integral phasor Ã(r) untuk antena garis.</p>
  <h4>Definisi &amp; notasi</h4><p>G_k(r, r') = e⁺ⁱᵏℛ / (4π ℛ): fungsi Green Helmholtz ruang bebas 3D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ã(r) = (μ₀/4π) ∫ [J̃(r') e⁺ⁱᵏℛ / ℛ] dτ'.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dipol Hertzian sepanjang d berarus phasor I₀ ẑ, di jarak jauh r ≫ d diperoleh Ã_z(r) ≈ (μ₀ I₀ d / 4πr) e⁺ⁱᵏʳ. Untuk I₀ = 1 A, d = 1 cm, r = 100 m, |Ã_z| = 10⁻¹¹ T·m. Latihan: hitung amplitudo medan listrik radiasi |Ẽ_θ| = ω |Ã_z| sinθ pada θ = 90° untuk f = 300 MHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode momen (MoM) atau integral batas (BEM) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persamaan Helmholtz dari Subbab 8D.</p>
  <p><strong>Sumber:</strong> Zangwill (2013, Bab 20); Jackson (1999, Bab 9).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Potensial Terlambat, Muatan Bergerak, dan Pengantar Potensial Liénard–Wiechert</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan potensial terlambat pada contoh paling ikonik: kawat yang mendadak dialiri arus dan muatan titik bergerak.</p>
  <details>
  <summary><h3>A. Contoh Analitis: Kawat Lurus Panjang yang Dinyalakan Mendadak</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan lengkap potensial vektor A(s,t) untuk arus tangga I(t) = I₀ Θ(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi batas integrasi pada z' berdasarkan syarat waktu terlambat t_r &gt; 0.</p>
  <h4>Poin bahasan</h4><p>Batas integrasi |z'| ≤ √((ct)² − s²); A_z(s,t) = 0 untuk s &gt; ct; bentuk logaritmik untuk s ≤ ct; konvergensi ke bentuk statik saat ct ≫ s.</p>
  <h4>Definisi &amp; notasi</h4><p>Θ(t): fungsi tangga Heaviside; s: jarak tegak lurus dari kawat.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_z(s,t) = (μ₀I₀/2π) ln[ (ct + √(c²t² − s²)) / s ] untuk ct &gt; s, dan 0 untuk ct &lt; s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak s = 3 m dari kawat dengan arus mendadak I₀ = 10 A, A_z tetap 0 hingga t = 10 ns. Pada t = 20 ns (ct = 6 m), ct/s = 2 sehingga A_z = 2×10⁻⁶ × ln(2 + √3) ≈ 2,63×10⁻⁶ T·m. Latihan: turunkan E_z = −∂A_z/∂t dan B_φ = −∂A_z/∂s pada ct &gt; s.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh kawat menyala serentak di kerangka lab (kasus ideal).</p>
  <h4>Keterkaitan</h4><p>Contoh paling transparan mengenai bagaimana muka gelombang silinder terbentuk dari potensial terlambat.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.2.1, Contoh 10.2).</p>
  </details>
  <details>
  <summary><h3>B. Faktor Geometris (1 − n̂ · β) pada Muatan Titik Bergerak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif mengapa mengintegralkan δ³(r' − w(t_r)) memunculkan faktor Doppler geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan faktor Jacobians (1 − n̂ · β)⁻¹ saat berpindah dari kerapatan muatan ke muatan titik.</p>
  <h4>Poin bahasan</h4><p>Efek 'kereta lewat di bawah hujan' (apparent volume of a moving charge); perbedaan muatan total ∫ ρ(r', t_r) dτ' dari q akibat retardasi.</p>
  <h4>Definisi &amp; notasi</h4><p>w(t): lintasan posisi muatan titik; β = v/c; ℛ = r − w(t_r); n̂ = ℛ/ℛ.</p>
  <h4>Rumus &amp; prosedur</h4><p>∫ ρ(r', t_r) dτ' = q / (1 − n̂ · β).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah elektron bergerak dengan β = 0,8 langsung menuju pengamat (n̂ · β = +0,8). Faktor penguat (1 − 0,8)⁻¹ = 5,0 kali lipat! Ketika menjauhi pengamat (n̂ · β = −0,8), faktor menjadi (1 + 0,8)⁻¹ = 0,556. Latihan: hitung faktor penguat untuk β = 0,99 ke arah pengamat.</p>
  <h4>Batas Cakupan</h4><p>Derivasi formal kovarian empat-dimensi tetap menjadi milik Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci langsung untuk potensial Liénard–Wiechert pada Subbab 12C.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.3.1); Jackson (1999, Bab 14.1).</p>
  </details>
  <details>
  <summary><h3>C. Potensial Liénard–Wiechert dalam Bentuk Vektor 3D</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus eksak V dan A untuk muatan titik dengan lintasan sembarang w(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus Liénard–Wiechert untuk muatan bergerak berkecepatan konstan.</p>
  <h4>Poin bahasan</h4><p>Rumus V(r,t) dan A(r,t); kaitan langsung A = (v/c²) V dalam gauge Lorenz; evaluasi pada posisi terlambat w(t_r).</p>
  <h4>Definisi &amp; notasi</h4><p>v = ẇ(t_r): kecepatan muatan tepat pada waktu terlambat t_r.</p>
  <h4>Rumus &amp; prosedur</h4><p>V(r,t) = (q / 4πε₀) [ 1 / (ℛ (1 − n̂ · β)) ];  A(r,t) = (v/c²) V(r,t).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk muatan q = 1 μC bergerak konstan v = 0,6c x̂ yang melintas di asal pada t = 0, pada titik r = 0,3 m ŷ saat t = 1 ns (sinyal keluar pada t_r &lt; 0), kita cari t_r dari c(t − t_r) = √((v t_r)² + y²). Latihan: selesaikan persamaan kuadrat untuk t_r pada kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan daya radiasi Larmor–Liénard atau radiasi sinkrotron penuh (milik buku radiasi/Buku 07).</p>
  <h4>Keterkaitan</h4><p>Contoh paling terkenal kegunaan gauge Lorenz pada fisika partikel klasik.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 10.3.1); Zangwill (2013, Bab 23).</p>
  </details>
  <details>
  <summary><h3>D. Aproksimasi Dipol Listrik pada Potensial Terlambat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan potensial terlambat A(r,t) ke momen dipol p(t) sebagai pintu masuk radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan A_dip(r,t) = (μ₀/4πr) ṗ(t − r/c) dan membandingkannya dengan potensial dipol magnetik.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi zona jauh r ≫ d dan r ≫ λ; penggunaan ∫ J dτ' = dp/dt; perbandingan magnitudo radiasi dipol listrik versus dipol magnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>p(t) = ∫ r' ρ(r',t) dτ': momen dipol listrik (C·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>A(r,t) ≈ (μ₀ / (4πr)) ṗ(t − r/c).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipol berosilasi p(t) = p₀ cos(ωt) ẑ dengan p₀ = 10⁻⁹ C·m dan f = 100 MHz (ω = 6,28×10⁸ rad/s), pada r = 10 m amplitudo |A_z| ≈ (10⁻⁷/10)(6,28×10⁻¹) = 6,28×10⁻⁹ T·m. Latihan: hitung amplitudo |B_φ| ≈ (μ₀ ω² p₀ sinθ)/(4π c r) di bidang ekuator.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau suku orde terendah (dipol listrik); detail antena lanjut di buku terpisah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 dengan estimasi energi terpancar pada Bab 14.</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 11.1.2); Jackson (1999, Bab 9.2).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Potensial Vektor Dipol Listrik vs Dipol Magnetik Radiatif</h3></summary>
  <p><strong>Catatan:</strong> Memahami hierarki kekuatan sumber radiasi melalui rasio amplitudo A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan rasio |A_MD| / |A_ED| dari ukuran sumber d dan panjang gelombang λ.</p>
  <h4>Poin bahasan</h4><p>A_MD ∝ (1/cr) m̈(t_r) × r̂; rasio orde |m|/(c|p|) ~ ωd/c = 2πd/λ untuk sumber arus koheren.</p>
  <h4>Definisi &amp; notasi</h4><p>ED: dipol listrik; MD: dipol magnetik; d: ukuran karakteristik sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>|A_MD| / |A_ED| ~ d / λ (untuk kecepatan elektron/arus v ~ ωd).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada atom dengan ukuran d ~ 10⁻¹⁰ m yang memancarkan cahaya tampak λ ~ 5×10⁻⁷ m, rasio |A_MD|/|A_ED| ~ 2×10⁻⁴ (sehingga intensitas radiasi dipol magnetik ≈ 10⁻⁸ kali dipol listrik—alasan transisi terlarang!). Latihan: bandingkan rasio tersebut untuk loop antena mikro berukuran d = 2 cm pada f = 300 MHz.</p>
  <h4>Batas Cakupan</h4><p>Suku kuadrupol listrik hanya disinggung sebagai orde yang sebanding dengan MD.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan radiasi potensial sebelum masuk ke syarat batas material (Bab 13).</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 11.1); Zangwill (2013, Bab 20).</p>
  </details>
  <details>
  <summary><h3>F. Transisi dari Potensial Terlambat 3D ke Pengantar Notasi Empat-Vektor</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta singkat ke Buku 07 tanpa mengulang materi relativitas khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pasangan besaran pada formulasi kovarian tanpa melakukan penurunan transformasi Lorentz penuh.</p>
  <h4>Poin bahasan</h4><p>Rangkuman bahwa gauge Lorenz tetap sama di semua kerangka inersia; alasan mengapa potensial Liénard–Wiechert lebih elegan ditulis sebagai A^μ = (μ₀c/4π) q u^μ / (u·ℛ).</p>
  <h4>Definisi &amp; notasi</h4><p>u^μ: empat-kecepatan; A^μ = (V/c, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi invariansi Lorentz: ∂_μ A^μ = (1/c²)∂_t V + ∇ · A = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena A^μ adalah empat-vektor, kita dapat menghitung potensial muatan bergerak konstan cukup dengan menghitung V' = q/(4πε₀r') di kerangka diamnya lalu melakukan transformasi Lorentz di Buku 07. Latihan: cek bahwa tidak ada pembahasan transformasi matriks Λ^μ_ν yang perlu diulang di sini.</p>
  <h4>Batas Cakupan</h4><p>Seluruh penurunan relativistik penuh diserahkan ke Buku 07 (Elektromagnetisme).</p>
  <h4>Keterkaitan</h4><p>Menutup blok persamaan gelombang &amp; solusi ruang bebas (Bab 11–12).</p>
  <p><strong>Sumber:</strong> Griffiths (2024, Bab 12.3); Jackson (1999, Bab 11).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Syarat Batas Potensial pada Antarmuka Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan syarat batas medan E dan B pada antarmuka dua medium menjadi syarat batas untuk potensial skalar V dan potensial vektor A, termasuk pengaruh rapat muatan permukaan, rapat arus permukaan, dan kondisi kesinambungan tangensial-normal pada batas konduktor maupun dielektrik-magnetik.</p>
  <details>
  <summary><h3>A. Kesinambungan Potensial Skalar V pada Antarmuka Material</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kekontinuan V melintasi antarmuka bermuatan dan kaitannya dengan loncatan komponen normal medan listrik E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan syarat batas potensial skalar V dan turunan normalnya pada antarmuka dua medium dielektrik atau konduktor serta menafsirkan konsekuensi fisik lapisan dwikutub permukaan.</p>
  <h4>Poin bahasan</h4><p>Integrasi garis E = −∇V − ∂A/∂t melintasi kotak tipis antarmuka; syarat batas kesinambungan V₁ = V₂ untuk medan berhingga; loncatan ε₁(∂V₁/∂n) − ε₂(∂V₂/∂n) = σ_f pada batas bebas-arus; kasus khusus lapisan dwikutub permukaan τ(r_s) yang menimbulkan loncatan V₁ − V₂ = −τ/ε₀; hubungan kondisi Dirichlet dan Neumann pada persamaan Laplace dan Poisson.</p>
  <h4>Definisi &amp; notasi</h4><p>n̂ menyatakan vektor satuan normal antarmuka mengarah dari medium 2 ke medium 1; σ_f adalah rapat muatan bebas permukaan (C/m²); τ adalah kerapatan momen dwikutub permukaan (C/m); ε₁, ε₂ adalah permitivitas listrik (F/m); V₁, V₂ adalah potensial skalar di sisi 1 dan sisi 2 antarmuka (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk antarmuka tanpa lapisan dwikutub dan ∂A/∂t berhingga: V₁|_S = V₂|_S. Dari ∇·D = ρ_f pada kasus statis atau kuasistatis: ε₁ (∂V₁/∂n) − ε₂ (∂V₂/∂n) = −σ_f (dengan tanda mengikuti arah n̂ dari medium 2 ke medium 1). Bila terdapat lapisan dwikutub permukaan τ: V₁ − V₂ = τ/ε₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Antarmuka datar z = 0 memisahkan udara (ε₁ = ε₀) dan dielektrik (ε₂ = 4ε₀) dengan rapat muatan bebas σ_f = 2,0 × 10⁻⁶ C/m² serta medan di dielektrik E₂ = −1,0 × 10⁴ ẑ V/m (∂V₂/∂z = 1,0 × 10⁴ V/m). Diperoleh ∂V₁/∂z = ε₂(∂V₂/∂z)/ε₁ − σ_f/ε₀ = 4,0 × 10⁴ − 2,26 × 10⁵ ≈ −1,86 × 10⁵ V/m, sementara V₁ = V₂ tetap kontinu di z = 0 karena tidak ada lapisan dwikutub permukaan. Latihan: turunkan loncatan ∂V/∂r pada silinder dielektrik berlapis dengan σ_f seragam.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada potensial skalar antarmuka dalam kerangka elektrodinamika makroskopik dan kondisi kuasistatis; pembahasan mikroskopik pita energi permukaan atau efek kuasi-Fermi berada di luar cakupan buku ini. Rumpun Elektrostatika membahas pemisahan variabel elektrostatika elementer.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi potensial dinamis dari Bab 2 dan mempersiapkan syarat batas potensial vektor pada subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap V tetap kontinu ketika terdapat lapisan dwikutub permukaan ideal; padahal integral garis medan listrik melintasi lapisan berketebalan δ → 0 menghasilkan loncatan V sebesar τ/ε₀.</p>
  <p><strong>Sumber:</strong> Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 2 &amp; Bab 4; Zangwill, A. (2013). Modern Electrodynamics, Cambridge University Press, Bab 3 &amp; Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Batas Potensial Vektor A dan Arus Permukaan K</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kekontinuan komponen tangensial serta normal potensial vektor A dan loncatan turunan normalnya akibat arus permukaan K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan syarat batas komponen tangensial dan normal potensial vektor A pada batas dua medium magnetik linear dan mengaitkannya dengan rapat arus permukaan bebas K_f.</p>
  <h4>Poin bahasan</h4><p>Rujukan ringkas pembuktian kekontinuan A pada antarmuka vakum dari Bab 3E yang diperluas ke lompatan permeabilitas μ₁ ≠ μ₂; hubungan kekontinuan A₁ = A₂ dalam gauge Coulomb; loncatan komponen tangensial H∥ melintasi arus permukaan K_f; translasi loncatan H∥ ke turunan normal (1/μ)∂A/∂n pada masalah 2D planar; konsekuensi pemilihan gauge terhadap kekontinuan A⊥.</p>
  <h4>Definisi &amp; notasi</h4><p>A∥ = n̂ × (A × n̂) adalah komponen tangensial potensial vektor (T·m atau Wb/m); A⊥ = n̂·A adalah komponen normal; K_f adalah rapat arus bebas permukaan (A/m); μ₁, μ₂ adalah permeabilitas magnetik (H/m); H = B/μ adalah kuat medan magnet (A/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kekontinuan komponen tangensial: n̂ × (A₁ − A₂) = 0 pada antarmuka S. Dalam masalah magnetostatika 2D dengan A = A_z(x,y)ẑ: A_{z1} = A_{z2} dan (1/μ₁)(∂A_{z1}/∂n) − (1/μ₂)(∂A_{z2}/∂n) = −K_{f,z}. Secara umum dalam 3D: n̂ × [(1/μ₁)(∇ × A₁) − (1/μ₂)(∇ × A₂)] = K_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat batas z = 0 memisahkan udara (μ₁ = μ₀) dan baja linier (μ₂ = 500μ₀) tanpa arus permukaan (K_f = 0) dengan A_z(x,z) menghasilkan B_x = ∂A_z/∂z. Jika B_{x1} = 0,10 T di udara, diperoleh ∂A_{z2}/∂z = (μ₂/μ₁) B_{x1} = 500 × 0,10 = 50 T di dalam baja sehingga garis ekwipotensial A_z membias tajam di antarmuka untuk menjaga kontinuitas komponen tangensial H. Latihan: tuliskan syarat batas untuk arus permukaan K_f = K₀ ŷ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas histeresis feromagnetik tak-linear penuh atau domain Weiss; permeabilitas μ dianggap isotropik linear per bagian (piecewise linear).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan sifat geometris fluks A dari Bab 3 dan menjadi landasan utama untuk syarat batas elemen hingga pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa A⊥ selalu kontinu untuk semua gauge; tanpa kondisi gauge seperti ∇·A = 0, fungsi gauge χ yang berbeda gradien normalnya dapat menimbulkan diskontinuitas pada A⊥.</p>
  <p><strong>Sumber:</strong> Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.), John Wiley &amp; Sons, Bab 5; Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Batas Konduktor Sempurna (PEC) dan Permukaan Magnetik Sempurna (PMC)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat batas potensial ideal PEC dan PMC yang sering digunakan dalam simulasi rongga, pandu gelombang, dan FEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan syarat batas Dirichlet homogen dan Neumann homogen untuk pasangan potensial (V, A) pada permukaan PEC dan PMC.</p>
  <h4>Poin bahasan</h4><p>Kondisi n̂ × E = 0 dan n̂ · B = 0 pada konduktor sempurna (PEC); kondisi potensial PEC n̂ × A = 0 dan V = konstan (biasanya V = 0 untuk acuan bumi); kondisi permukaan magnetik sempurna (PMC) n̂ × H = 0 dan n̂ · D = 0; translasi PMC menjadi n̂ × (∇ × A) = 0 dan ∂V/∂n = 0; pasangan syarat batas campuran dalam bidang simetri geometri untuk memangkas domain komputasi.</p>
  <h4>Definisi &amp; notasi</h4><p>PEC (Perfect Electric Conductor) adalah model batas ideal dengan konduktivitas σ → ∞ sehingga E_t = 0 dan B_n = 0 di permukaan; PMC (Perfect Magnetic Conductor) adalah dual ideal dengan H_t = 0 dan D_n = 0; n̂ adalah normal luar domain komputasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada permukaan PEC: V|_S = V_0 (konstan), n̂ × A|_S = 0, dan dalam gauge Lorenz/Coulomb dengan V_0 = 0 diperoleh ∂(n̂·A)/∂n = 0 pada batas datar. Pada permukaan PMC: ∂V/∂n|_S = 0 dan n̂ × [(1/μ)(∇ × A)]|_S = 0 (kondisi Neumann alami).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sebuah kumparan simetris terhadap bidang z = 0 yang membawa arus melingkar di bidang xy, tentukan apakah z = 0 bertindak sebagai PEC (n̂ × A = 0) atau PMC (n̂ × H = 0) bagi potensial vektor A_φ. Hitung penghematan jumlah elemen komputasi bila dua bidang simetri dipakai. Latihan: tuliskan syarat batas PEC untuk penampang rongga persegi panjang dalam 2D.</p>
  <h4>Batas Cakupan</h4><p>PEC dan PMC adalah idealisasi batas; efek kedalaman kulit hingga dan rugi permukaan konduktor nyata dianalisis dalam Bab 18 melalui formulasi arus eddy.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat batas antarmuka subbab 13A–13B ke formulasi lemah FEM pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang n̂ × A = 0 secara sembarangan pada batas pemotongan simetri kumparan di mana medan B sebenarnya tegak lurus terhadap bidang simetri (yang seharusnya merupakan batas PMC bagi A_φ).</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 7; Zangwill, A. (2013). Modern Electrodynamics, Cambridge University Press, Bab 19.</p>
  </details>
  <details>
  <summary><h3>D. Syarat Batas Impedansi dan Efek Arus Eddy Tipis</h3></summary>
  <p><strong>Catatan:</strong> Membahas transisi dari syarat batas PEC ideal menuju syarat batas impedansi Leontovich pada konduktor rugi dengan kedalaman kulit kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat batas impedansi permukaan pada frekuensi harmonik waktu dalam bentuk potensial vektor A dan menjelaskan kapan pendekatan tersebut valid.</p>
  <h4>Poin bahasan</h4><p>Asumsi kedalaman kulit δ jauh lebih kecil daripada jari-jari kelengkungan dan ketebalan konduktor; hubungan Leontovich n̂ × E = Z_s n̂ × (n̂ × H) dengan Z_s = (1 + j)/(σδ); translasi ke dalam potensial vektor dalam gauge Weyl/A* (V = 0); batas penerapan pada frekuensi rendah ketika δ ≥ ketebalan pelat; aplikasi pada pelindung magnetik tipis (thin-shell boundary).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_s = (1 + j)√(ωμ / (2σ)) adalah impedansi permukaan konduktor (Ω); δ = √(2/(ωμσ)) adalah kedalaman kulit (m); ω = 2πf adalah frekuensi sudut (rad/s); σ adalah konduktivitas listrik (S/m); konvensi harmonik waktu e^{+jωt}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam gauge potensial vektor termodifikasi (A* dengan E = −jωA*): −jω (n̂ × A*) = Z_s n̂ × [n̂ × (1/μ)(∇ × A*)]. Dengan n̂ × (n̂ × v) = −v_t, syarat batas berbentuk kondisi Robin: n̂ × [(1/μ)(∇ × A*)] = (jω/Z_s) (n̂ × A*).</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat tembaga (σ = 5,8 × 10⁷ S/m, μ = μ₀) pada frekuensi f = 10 kHz memiliki δ = √(2/(2π × 10⁴ × 4π × 10⁻⁷ × 5,8 × 10⁷)) ≈ 0,66 mm dan Z_s ≈ (1 + j) × 2,61 × 10⁻⁵ Ω. Periksa syarat validitas ketebalan pelat 5 mm (7,6δ) untuk syarat batas Leontovich. Latihan: hitung Z_s pada f = 50 Hz dan jelaskan mengapa pendekatan pelat tipis tidak lagi berlaku untuk tebal 2 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk rezim harmonik waktu linier pada konduktor baik (σ ≫ ωε) dan ketebalan t ≳ 3δ; transien tak-harmonik memerlukan pendekatan konvolusi atau pemodelan volume konduktor penuh.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan model arus eddy dan perisai magnetik praktis pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat batas impedansi Z_s untuk frekuensi 50 Hz pada pelat tipis 1 mm tanpa mengecek δ; pada baja atau aluminium tipis, medan menembus penuh pelat sehingga galat perisai bisa melampaui 50%.</p>
  <p><strong>Sumber:</strong> Bíró, O., &amp; Preis, K. (1989). On the use of the magnetic vector potential in the finite-element analysis of three-dimensional eddy currents. IEEE Trans. Magn., 25(4), 3145–3159; Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.), John Wiley &amp; Sons, Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Syarat Batas Domain Terbuka, Truncation, dan Kondisi Radiasi Sommerfeld</h3></summary>
  <p><strong>Catatan:</strong> Mengulas bagaimana menangani masalah potensial di ruang tak hingga melalui batas pemotongan buatan, kondisi asimtotik, dan lapisan penyerap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan strategi pemotongan domain untuk rezim statis (1/r) dan rezim gelombang penuh (kondisi radiasi Sommerfeld) dalam perhitungan potensial.</p>
  <h4>Poin bahasan</h4><p>Masalah ruang terbuka tanpa dinding fisik; peluruhan asimtotik V ~ 1/r dan A ~ 1/r untuk muatan dan arus terlokalisasi dalam kasus statis; syarat batas Robin orde pertama pada bola jari-jari R untuk potensial statis ∂V/∂r + V/R = 0; kondisi radiasi Sommerfeld untuk potensial gelombang harmonik lim_{r→∞} r(∂A/∂r + jkA) = 0; pengantar konsep PML (Perfectly Matched Layer) untuk mencegah pantulan numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>k = ω√(μ₀ε₀) = 2π/λ adalah bilangan gelombang ruang bebas (rad/m); R adalah jari-jari batas pemotongan domain komputasi (m); PML adalah lapisan batas penyerap anisotropik dengan refleksi teoretis nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk potensial skalar elektrostatis monopol di batas bola r = R: ∂V/∂r + (1/R)V = 0. Untuk potensial vektor gelombang keluar di ruang bebas (konvensi e^{+jωt}, berkebalikan tanda dengan konvensi e^{−iωt} pada Bab 11D): lim_{r→∞} r(∂A/∂r + jkA) = 0, dengan k = ω/c. Kondisi radiasi orde pertama (ABC) pada bola luar R: ∂A/∂r + (jk + 1/R)A = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah dipol magnetik berosilasi pada f = 300 MHz (λ = 1 m, k = 2π rad/m). Pada jarak R = 1λ, batas Dirichlet A = 0 memantulkan 100% gelombang keluar (koefisien refleksi |Γ| = 1), sedangkan ABC orde pertama ∂A/∂r + (jk + 1/R)A = 0 menihilkan suku gelombang bola 1/r eksak (e^{−jkr}/r) sehingga residunya hanya berasal dari suku medan dekat orde 1/r² (galat relatif ≈ 1/(kR)² ≈ 2,5% untuk kR = 2π). Latihan: turunkan kondisi Robin yang tepat untuk potensial dipol listrik statis yang meluruh sebagai V ~ cos θ / r².</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan matematis koordinat kompleks peregangan PML secara penuh; detail implementasi diskret PML diberikan pada literatur FEM gelombang penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan syarat batas potensial dan menghubungkan solusi gelombang Bab 11–12 dengan domain hingga simulasi Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan batas Dirichlet A = 0 terlalu dekat (misalnya R = 0,5λ) pada simulasi radiasi sehingga menciptakan gelombang berdiri buatan dan mendistorsi impedansi antena.</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 9; Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.), John Wiley &amp; Sons, Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Potensial, Energi Elektromagnetik, dan Momentum Tersembunyi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji hubungan mendalam antara potensial (V, A) dengan energi elektrostatis, magnetostatis, teorema Poynting, momentum elektromagnetik qA, serta paradoks momentum tersembunyi (hidden momentum) yang menegaskan peran gauge dalam interpretasi fisik energi dan momentum.</p>
  <details>
  <summary><h3>A. Energi Elektrostatis U_e = ½ ∫ ρV d³r dan Batas Lokalitasnya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ungkapan energi elektrostatis berbasis sumber ρV terhadap kerapatan energi medan lokal ½ε₀E².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kesetaraan energi total U_e = ½ ∫ ρV d³r = ½ε₀ ∫ E² d³r dengan integrasi parsial sekaligus menjelaskan mengapa kerapatan energi fisik tidak berada pada ½ρV.</p>
  <h4>Poin bahasan</h4><p>Penurunan kerja perakitan muatan ke dalam U_e = ½ ∫ ρV d³r; transformasi melalui hukum Gauss ρ = ε₀∇·E dan identitas divergensi; hilangnya suku permukaan ∮ V E·dS di tak hingga; perbandingan energi diri (self-energy) bola bermuatan; diskusi mengapa lokasi kerapatan energi fisik diwakili u_e = ½ε₀E² yang bebas gauge.</p>
  <h4>Definisi &amp; notasi</h4><p>U_e adalah energi elektrostatis total (J); u_e = ½ε₀E² adalah kerapatan energi medan listrik (J/m³); ρ adalah rapat muatan (C/m³); V adalah potensial skalar listrik (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>U_e = ½ ∫_Ω ρV d³r = −½ε₀ ∫_Ω V (∇²V) d³r = ½ε₀ ∫_Ω |∇V|² d³r − ½ε₀ ∮_{∂Ω} V (∇V)·dS. Untuk distribusi muatan terbatas dan V(∞) = 0, suku batas lenyap sehingga U_e = ½ε₀ ∫ E² d³r.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung energi elektrostatis bola bermuatan seragam berjari-jari R dan muatan total Q menggunakan (a) integral sumber ½ ∫ ρV d³r dengan V(r) = (Q/8πε₀R)(3 − r²/R²) dan (b) integral medan ½ε₀ ∫ E² d³r. Pastikan keduanya menghasilkan U_e = 3Q²/(20πε₀R). Latihan: periksa apakah pergeseran gauge konstan V → V + V₀ mengubah nilai U_e untuk sistem muatan total Q ≠ 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem elektrostatis dengan rapat energi terhingga dan V = 0 di tak hingga; energi diri muatan titik divergen dan memerlukan teori renormalisasi di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi potensial skalar Bab 2 dan membuka jalan menuju energi magnetostatis berbasis J·A pada subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ½ρV adalah kerapatan energi lokal di ruang; kenyataannya di luar bola bermuatan ρ = 0 tetapi energi medan listrik u_e = ½ε₀E² ≠ 0 tetap tersimpan.</p>
  <p><strong>Sumber:</strong> Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 2; Zangwill, A. (2013). Modern Electrodynamics, Cambridge University Press, Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Energi Magnetostatis U_m = ½ ∫ J·A d³r dan Invariansi Gauge</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan energi magnetostatis berbasis arus dan potensial vektor dengan energi medan B²/(2μ₀) serta memeriksa syarat invariansi gauge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan U_m = ½ ∫ J·A d³r dari kerja melawan gaya gerak listrik balik serta membuktikan invariansinya terhadap transformasi gauge untuk arus tertutup.</p>
  <h4>Poin bahasan</h4><p>Kerja penyalaan arus listrik melawan ggl induksi ε_ind = −dΦ/dt; penurunan U_m = ½ ∫ J·A d³r; pembuktian kesetaraan dengan (1/2μ₀) ∫ B² d³r melalui identitas ∇·(A × B) = B·(∇ × A) − A·(∇ × B); peran syarat batas di tak hingga; pembuktian bahwa perubahan gauge A → A + ∇χ mengubah integral sebesar ½ ∮ χ J·dS yang nol hanya untuk lup arus tertutup (∇·J = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>U_m adalah energi magnetostatis total (J); u_m = B²/(2μ₀) adalah kerapatan energi medan magnet (J/m³); J adalah rapat arus listrik (A/m²); A adalah potensial vektor magnetik (Wb/m); L adalah induktansi diri (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>U_m = ½ ∫_Ω J·A d³r = (1/2μ₀) ∫_Ω |∇ × A|² d³r − (1/2μ₀) ∮_{∂Ω} (A × B)·dS. Di bawah transformasi gauge A' = A + ∇χ: ΔU_m = ½ ∫_Ω J·∇χ d³r = ½ ∮_{∂Ω} χ J·dS − ½ ∫_Ω χ(∇·J) d³r.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah solenoida panjang berjari-jari R, panjang l ≫ R, lilitan per satuan panjang n, dan arus I memiliki A_φ = ½μ₀nIr untuk r &lt; R dan A_φ = ½μ₀nIR²/r untuk r &gt; R. Hitung energi magnetik per satuan panjang via (a) ½ ∫ J·A d³r pada dinding kawat r = R dan (b) (1/2μ₀) ∫ B² d³r di dalam solenoida; pastikan keduanya menghasilkan ½μ₀n²I²πR². Latihan: buktikan bahwa rumus induktansi timbal balik Neumann M₁₂ = (μ₀/4π) ∬ (dl₁·dl₂)/r₁₂ berasal dari suku silang ∫ J₁·A₂ d³r.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada medium magnetik linear dan arus stasioner (∇·J = 0); media feromagnetik non-linear memerlukan integral kerja δU_m = ∫ H·dB d³r.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan energi induksi kumparan dan formulasi energi fungsional FEM pada Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ungkapan ½ ∫ J·A d³r untuk segmen kawat terbuka tanpa menutup lintasan arus; hasil tersebut akan bergantung pada gauge yang dipilih dan tidak bernilai fisik.</p>
  <p><strong>Sumber:</strong> Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.), John Wiley &amp; Sons, Bab 5; Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Energi Interaksi Dinamis dan Teorema Poynting dalam Bentuk Potensial</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana usaha elektromagnetik dan fluks energi Poynting diekspresikan melalui potensial skalar dan vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ulang teorema Poynting dalam variabel (V, A) serta mengidentifikasi ketergantungan gauge pada kerapatan fluks energi alternatif versus vektor Poynting standar.</p>
  <h4>Poin bahasan</h4><p>Kerja per satuan waktu pada muatan J·E = −J·∇V − J·∂_t A; eliminasi J·∇V menggunakan persamaan kontinuitas ∇·J + ∂_t ρ = 0; perbandingan vektor Poynting standar S = (E × B)/μ₀ terhadap definisi alternatif yang memuat potensial (mis. S' = ρV v atau bentuk Slepian); sifat bahwa hanya ∇·S dan integral tertutup ∮ S·dS yang bermakna bagi laju perubahan energi lokal terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>S = (E × B)/μ₀ adalah vektor Poynting standar (W/m²); u_em = ½ε₀E² + B²/(2μ₀) adalah kerapatan energi elektromagnetik (J/m³); ∂_t u_em + ∇·S = −J·E adalah teorema Poynting lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>−J·E = J·∇V + J·∂_t A = ∇·(VJ) + V∂_t ρ + J·∂_t A. Untuk sumber harmonik maupun umum, perubahan gauge pada S tidak boleh mengubah integral daya keluar total ∮ S·dS pada permukaan tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kabel koaksial lurus yang menyalurkan arus searah I dengan beda potensial ΔV antar konduktor, bandingkan prediksi aliran energi S = (E × B)/μ₀ (yang mengalir di dielektrik) dengan definisi alternatif S_alt = V J (yang mengalir di dalam konduktor). Hitung total daya pada penampang penuh kabel dan buktikan keduanya sama-sama menghasilkan P = I ΔV. Latihan: tunjukkan bahwa selisih S − S_alt merupakan sebuah curl ∇ × G untuk kasus arus stasioner.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tensor energi-momentum kovarian Minkowski vs Abraham dalam medium dispersif; fokus pada ruang bebas dan medium isotropik linear nondispersif.</p>
  <h4>Keterkaitan</h4><p>Memperluas subbab 14A–14B ke rezim dinamis dan menghubungkan analisis energi ke momentum elektromagnetik subbab 14D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa perbedaan antara S dan S_alt membuat vektor Poynting salah; hanya bentuk S = (E × B)/μ₀ yang konsisten dengan kerapatan energi dan momentum radiasi ruang bebas.</p>
  <p><strong>Sumber:</strong> Zangwill, A. (2013). Modern Electrodynamics, Cambridge University Press, Bab 15; Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.), John Wiley &amp; Sons, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Momentum Elektromagnetik Potensial qA dalam Mekanika Klasik</h3></summary>
  <p><strong>Catatan:</strong> Membahas makna fisik qA sebagai momentum elektromagnetik tersimpan dan peranannya dalam momentum kanonik partikel bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti fisis qA sebagai momentum elektromagnetik potensial dan membuktikan hubungannya dengan integral momentum medan g = ε₀(E × B) untuk kasus muatan titik dekat magnet statis.</p>
  <h4>Poin bahasan</h4><p>Momentum mekanik p_mech = mv dan momentum kanonik p_can = mv + qA; perubahan momentum mekanik saat sumber magnetik dimatikan Δp_mech = qA_C (dalam gauge Coulomb); pembuktian kesetaraan ε₀ ∫ (E × B) d³r = qA_C(r_q) untuk muatan q yang diam di luar distribusi arus stasioner; sifat non-invariansi gauge pada A versus fisik qA_C yang dapat diukur dari impuls mekanik; keterkaitan dengan momentum sudut elektromagnetik L_em.</p>
  <h4>Definisi &amp; notasi</h4><p>g = ε₀(E × B) adalah rapat momentum medan elektromagnetik (kg/(m²·s)); p_can = mv + qA adalah momentum kanonik (kg·m/s); A_C adalah potensial vektor dalam gauge Coulomb (∇·A_C = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk muatan titik q diam di posisi r_q di sekitar distribusi arus stasioner J(r'): P_em = ε₀ ∫ (E × B) d³r = ε₀ ∫ (−∇V_q) × (∇ × A_C) d³r = q A_C(r_q) dengan syarat ∇·A_C = 0 dan peluruhan di tak hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah muatan titik q = 1,0 μC ditempatkan pada jarak r = 0,20 m di luar solenoida panjang (jari-jari R = 0,05 m, fluks magnetik Φ = 2,0 × 10⁻⁴ Wb). Dalam gauge Coulomb, A_C = (Φ/(2πr)) φ̂. Diperoleh momentum elektromagnetik tersimpan P_em = qΦ/(2πr) = (1,0 × 10⁻⁶ × 2,0 × 10⁻⁴)/(2π × 0,20) ≈ 1,59 × 10⁻¹⁰ kg·m/s arah φ̂, yang tepat sama dengan impuls mekanik saat arus solenoida dimatikan perlahan. Latihan: verifikasi bahwa impuls ini sama dengan ∫ q E_ind dt dari hukum Faraday.</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan P_em = qA_C berlaku ketat dalam gauge Coulomb untuk muatan diam dan sumber arus stasioner; untuk muatan relativistik atau gauge umum, tambahan suku divergensi dan efek retardasi harus disertakan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan paradoks momentum tersembunyi (14E) dan perumusan Lagrangian/Hamiltonian partikel bermuatan (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap momentum mekanik p_mech = mv selalu kekal saat medan magnet berosilasi; hukum kekekalan momentum yang berlaku adalah d(p_mech + P_em)/dt = 0.</p>
  <p><strong>Sumber:</strong> Konopinski, E. J. (1978). What the electromagnetic vector potential describes. Am. J. Phys., 46(5), 499–502; Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Paradoks Momentum Tersembunyi (Hidden Momentum) dan Penyelesaiannya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh klasik muatan di dekat lup arus statis untuk menjelaskan keberadaan momentum tersembunyi relativistik yang menjaga pusat energi tetap diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan paradoks ketidakseimbangan momentum elektromagnetik pada sistem muatan-magnet statis dan membuktikan bagaimana hidden momentum mekanik memulihkan kekekalan momentum total.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi muatan q di luar lup arus persegi pembawa arus I; momentum medan P_em = qA_C ≠ 0 padahal tidak ada bagian makroskopis yang bergerak; konflik dengan teorema pusat energi bahwa sistem statis harus memiliki P_total = 0; asal-usul momentum tersembunyi dari perbedaan energi relativistik elektron pembawa arus pada sisi lup berpotensial tinggi vs rendah; pembuktian P_hidden = −(m × E)/c² = −P_em; keterkaitan dengan momentum potensial pada gauge Coulomb.</p>
  <h4>Definisi &amp; notasi</h4><p>m = I a adalah momen dipol magnetik lup arus (A·m²); E adalah medan listrik eksternal di lokasi lup (V/m); P_hidden adalah momentum mekanik internal pembawa muatan akibat faktor Lorentz γ(V) dalam medan listrik statis (kg·m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dipol magnetik m dalam medan listrik seragam E: momentum elektromagnetik P_em = ε₀ ∫ (E × B) d³r = (m × E)/c² (untuk model lup arus listrik murni). Momentum tersembunyi internal pembawa arus: P_hidden = −(m × E)/c², sehingga P_total = P_em + P_hidden = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lup arus persegi (m = 1,0 A·m² mengarah ke ẑ) ditempatkan dalam medan listrik seragam E = 1,0 × 10⁶ x̂ V/m. Diperoleh P_em = (1,0 ẑ × 1,0 × 10⁶ x̂)/(9,0 × 10¹⁶) ≈ +1,11 × 10⁻¹¹ ŷ kg·m/s dan P_hidden = −P_em ≈ −1,11 × 10⁻¹¹ ŷ kg·m/s sehingga P_total = 0 (c ≈ 3,0 × 10⁸ m/s). Latihan: jelaskan secara kualitatif mengapa sisi lup berpotensial listrik lebih tinggi membawa energi relativistik elektron berbeda dari sisi berpotensial rendah.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada model lup arus murni klasik–relativistik lemah; pembahasan spin kuantum atau interaksi spin–orbit dirujuk ke teks mekanika kuantum relativistik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan menjadi jembatan konseptual menuju formulasi energi variasional dan efek kuantum potensial pada Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa momen dipol magnetik yang berasal dari spin murni memiliki hidden momentum yang sama dengan lup arus konduksi tanpa memperhatikan jenis sumber magnetik (model Gilbert vs Amperian).</p>
  <p><strong>Sumber:</strong> Shockley, W., &amp; James, R. P. (1967). 'Try simplest cases' discovery of 'hidden momentum' forces on 'magnetic currents'. Phys. Rev. Lett., 18, 876–879; Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 8 &amp; Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perumusan Energi Variasional dan Prinsip Hamilton untuk Potensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan perumusan Lagrangian, Hamiltonian, dan fungsional energi variasional untuk medan elektromagnetik dan partikel bermuatan dalam variabel potensial (V, A), yang merupakan fondasi teoretis bagi metode elemen hingga (FEM) serta mekanika kuantum.</p>
  <details>
  <summary><h3>A. Lagrangian dan Hamiltonian Partikel Bermuatan dalam Potensial (V, A)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan Lagrangian partikel nonrelativistik L = ½mv² − qV + qv·A dan Hamiltonian kopling minimalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan gaya Lorentz dari persamaan Euler–Lagrange berbasis potensial serta membentuk Hamiltonian partikel bermuatan melalui transformasi Legendre.</p>
  <h4>Poin bahasan</h4><p>Bentuk Lagrangian L(r, v, t) = ½mv² − q(V − v·A); derivasi eksplisit persamaan Euler–Lagrange yang menghasilkan m a = q(E + v × B); invariansi aksi S = ∫ L dt hingga turunan total waktu d(qχ)/dt di bawah transformasi gauge; momentum kanonik p = ∂L/∂v = mv + qA; transformasi Legendre menghasilkan Hamiltonian kopling minimal H = (p − qA)²/(2m) + qV.</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah Lagrangian partikel (J); H adalah Hamiltonian partikel (J); p = ∂L/∂v adalah momentum kanonik (kg·m/s); mv = p − qA adalah momentum kinetik/mekanik; χ(r,t) adalah fungsi gauge skalar.</p>
  <h4>Rumus &amp; prosedur</h4><p>L = ½mv² − qV + qv·A. Persamaan Euler–Lagrange: d/dt(∂L/∂v) = ∂L/∂r ⇒ d/dt(mv + qA) = −q∇V + q∇(v·A) ⇒ m a = q(−∇V − ∂A/∂t) + q(v × (∇ × A)) = q(E + v × B). Hamiltonian: H = p·v − L = (p − qA)²/(2m) + qV.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan Hamiltonian H = (p − qA)²/(2m) + qV dengan gauge Landau A = (0, Bx, 0) dan V = 0 untuk menunjukkan bahwa momentum p_y kekal dan gerak partikel tereduksi menjadi osilator harmonik 1D dengan frekuensi siklotron ω_c = |q|B/m. Latihan: buktikan bahwa perubahan gauge L' = L + q(dχ/dt) tidak mengubah persamaan gerak Euler–Lagrange.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada partikel nonrelativistik (v ≪ c) dengan medan latar (V, A) yang ditentukan; persamaan gerak relativistik kovarian dirujuk ke Buku 07 (Elektromagnetisme).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan makna momentum qA dari Bab 14D dan menjadi landasan langsung bagi persamaan Schrödinger efek Aharonov–Bohm pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menukar momentum kinetik mv dengan momentum kanonik p pada Hamiltonian sehingga menulis H = p²/(2m) + qV − qv·A secara tidak konsisten.</p>
  <p><strong>Sumber:</strong> Goldstein, H., Poole, C., &amp; Safko, J. (2002). Classical Mechanics (3rd ed.), Addison-Wesley, Bab 1 &amp; Bab 8; Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Rapat Lagrangian Medan Elektromagnetik dalam Variabel Potensial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan Maxwell tak-homogen dari variasi aksi terhadap V dan A dalam kerangka 3-vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rapat Lagrangian medan ℒ(V, A, ∇V, ∂_t A, ∇ × A) dan membuktikan bahwa variasi terhadap V menghasilkan hukum Gauss dan variasi terhadap A menghasilkan hukum Ampère–Maxwell.</p>
  <h4>Poin bahasan</h4><p>Bentuk rapat Lagrangian ℒ = ½ε₀|−∇V − ∂_t A|² − (1/2μ₀)|∇ × A|² − ρV + J·A; mengapa dua persamaan Maxwell homogen (∇·B = 0, ∇ × E + ∂_t B = 0) otomatis terpenuhi oleh representasi potensial; variasi δS = 0 terhadap V menghasilkan ∇·E = ρ/ε₀; variasi terhadap A menghasilkan ∇ × B − μ₀ε₀∂_t E = μ₀J; kendala kebebasan gauge dan degenerasi momentum kanonik π_V = ∂ℒ/∂(∂_t V) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>ℒ adalah rapat Lagrangian medan (J/m³); S = ∫ ℒ d³r dt adalah aksi (J·s); π_V = ∂ℒ/∂(∂_t V) dan π_A = ∂ℒ/∂(∂_t A) = −ε₀E adalah kerapatan momentum kanonik medan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ℒ = ½ε₀(∇V + ∂_t A)² − (1/2μ₀)(∇ × A)² − ρV + J·A. Variasi terhadap V: ∇·(∂ℒ/∂∇V) − ∂ℒ/∂V = 0 ⇒ ∇·E = ρ/ε₀. Variasi terhadap A: ∂_t(∂ℒ/∂(∂_t A)) + ∇ × (∂ℒ/∂(∇ × A)) − ∂ℒ/∂A = 0 ⇒ −ε₀∂_t E + (1/μ₀)∇ × B − J = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji variasi δS = 0 dengan mengganti V → V + δV yang lenyap di batas ruang-waktu, dan verifikasi setiap tanda pada suku integrasi parsial untuk memperoleh hukum Gauss. Latihan: periksa dimensi SI dari setiap suku pada ℒ dan pastikan semuanya berdimensi J/m³.</p>
  <h4>Batas Cakupan</h4><p>Disajikan dalam notasi vektor 3D klasik untuk menjaga konsistensi buku tanpa membahas tensor F_{μν} kovarian relativistik (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari mekanika analitik partikel (15A) menuju prinsip variasional stasioner statis dan harmonik (15C–15E).</p>
  <h4>Kesalahan umum</h4><p>Berusaha menurunkan hukum Faraday dan ∇·B = 0 dari variasi ℒ terhadap (V, A); kedua persamaan tersebut adalah identitas diferensial dari definisi potensial, bukan persamaan Euler–Lagrange.</p>
  <p><strong>Sumber:</strong> Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.), John Wiley &amp; Sons, Bab 12; Zangwill, A. (2013). Modern Electrodynamics, Cambridge University Press, Bab 24.</p>
  </details>
  <details>
  <summary><h3>C. Fungsional Energi Elektrostatis F(V) dan Prinsip Minimum Thomson</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prinsip minimum energi variasional untuk persamaan Poisson elektrostatis yang menjadi basis FEM elektrostatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa solusi sejati persamaan Poisson −∇·(ε∇V) = ρ meminimumkan fungsional energi elektrostatis F(V) terhadap semua fungsi uji yang memenuhi syarat batas Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Bentuk fungsional energi elektrostatis F(V) = ½ ∫_Ω ε|∇V|² d³r − ∫_Ω ρV d³r; pembuktian variasi pertama δF = 0 setara dengan persamaan Poisson dan syarat batas Neumann alami ε(∂V/∂n) = 0; pembuktian variasi kedua δ²F = ∫_Ω ε|∇δV|² d³r &gt; 0 (minimum global ketat); sifat konvergensi atas dari aproksimasi energi Ritz; implikasi kestabilan solusi numerik FEM elektrostatis.</p>
  <h4>Definisi &amp; notasi</h4><p>F(V) adalah fungsional energi bebas elektrostatis (J); Ω adalah domain ruang 3D; H¹(Ω) adalah ruang Sobolev fungsi terintegralkan kuadrat beserta turunan pertamanya; δV adalah variasi uji yang bernilai 0 pada batas Dirichlet Γ_D.</p>
  <h4>Rumus &amp; prosedur</h4><p>F(V) = ∫_Ω [½ε|∇V|² − ρV] d³r. Variasi pertama: δF = ∫_Ω [ε∇V·∇δV − ρδV] d³r = −∫_Ω [∇·(ε∇V) + ρ]δV d³r + ∮_{Γ_N} ε(∂V/∂n)δV dS = 0. Variasi kedua: δ²F = ∫_Ω ε|∇δV|² d³r &gt; 0 untuk δV ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kapasitor keping sejajar 1D (0 ≤ x ≤ d, V(0) = 0, V(d) = V₀, ρ = 0), uji fungsi kuadratik V_α(x) = V₀(x/d) + αx(d−x) pada fungsional F(V_α) yang menghasilkan F(V_α) = ½ε(V₀²/d) + ⅙εα²d³, sehingga nilai minimum tercapai tepat di α = 0 (solusi linier eksak). Latihan: hitung galat energi apabila α = 0,5 V₀/d².</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada medium dielektrik isotropik linier positif (ε &gt; 0) tanpa rugi konduksi; dielektrik non-linear atau anisometrik dispersif memerlukan modifikasi fungsional.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan syarat batas Bab 13A dan secara langsung menjadi prototipe formulasi lemah FEM pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan variasi uji δV ≠ 0 pada batas Dirichlet Γ_D; hal tersebut merusak pembuktian persamaan Euler–Lagrange dan menghasilkan syarat batas Neumann palsu.</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 3 &amp; Bab 4; Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Fungsional Energi Magnetostatis F(A) dan Masalah Kernel Operator Curl</h3></summary>
  <p><strong>Catatan:</strong> Membahas fungsional energi berbasis potensial vektor A dan sifat singularitas (null space) operator ∇ × (ν∇ × A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsional energi magnetostatis F(A), membuktikan persamaan Euler–Lagrange-nya, serta mengidentifikasi null space gradien yang menyebabkan matriks sistem singular bila tidak di-gauge.</p>
  <h4>Poin bahasan</h4><p>Fungsional F(A) = ∫_Ω [½ν|∇ × A|² − J·A] d³r dengan reluktivitas ν = 1/μ; penurunan persamaan ∇ × (ν∇ × A) = J dari δF = 0; keberadaan null space tak-berhingga dimensi berupa medan gradien A_null = ∇χ; mengapa F(A + ∇χ) = F(A) ketika ∇·J = 0 dan syarat batas cocok; pengantar teknik regularisasi penalty gauge Coulomb (½α|∇·A|²) dalam fungsional energi.</p>
  <h4>Definisi &amp; notasi</h4><p>ν = 1/μ adalah reluktivitas magnetik (m/H); ker(curl) = {∇χ : χ ∈ H¹(Ω)} adalah ruang nol (null space) operator curl; α &gt; 0 adalah parameter penalti gauge Coulomb.</p>
  <h4>Rumus &amp; prosedur</h4><p>F(A) = ∫_Ω [½ν|∇ × A|² − J·A] d³r. Persamaan Euler–Lagrange: ∇ × (ν∇ × A) = J dengan syarat batas alami n̂ × (ν∇ × A) = 0 pada Γ_N. Fungsional berpenalti gauge Coulomb: F_α(A) = F(A) + ½α ∫_Ω |∇·A|² d³r (umumnya α ≈ ν_avg).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan bahwa untuk A_test = A_eksak + ∇χ dengan χ menghilang di batas, perubahan ΔF = F(A_test) − F(A_eksak) = 0 asalkan ∇·J = 0, namun pada F_α perubahan bernilai ½α ∫ |∇²χ|² d³r &gt; 0 sehingga minimum menjadi unik. Latihan: periksa apakah F(A) dalam 2D planar A = A_z ẑ juga memiliki null space gradien.</p>
  <h4>Batas Cakupan</h4><p>Pada 2D planar dengan hanya satu komponen A_z(x,y), ∇·A = ∂A_z/∂z = 0 otomatis terpenuhi sehingga null space gradien hilang; masalah singularitas sepenuhnya muncul dalam 3D penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama perlunya penguncian gauge atau elemen tepi Nédélec dalam FEM 3D pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan suku penalti ½α|∇·A|² dengan elemen nodal 3D di dekat sudut tajam material berkonduktivitas atau permeabilitas kontras tinggi; pada kondisi tersebut singularitas fisik A menimbulkan galat besar karena div(A) yang sebenarnya tidak nol akibat loncatan μ.</p>
  <p><strong>Sumber:</strong> Bíró, O., &amp; Preis, K. (1989). On the use of the magnetic vector potential in the finite-element analysis of three-dimensional eddy currents. IEEE Trans. Magn., 25(4), 3145–3159; Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Variasional untuk Persamaan Gelombang Harmonik (Vector Helmholtz)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun fungsional variasional stasioner untuk potensial vektor harmonik waktu dan menjelaskan sifat ketidaktentuannya (indefinite).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsional variasional bagi persamaan curl-curl harmonik waktu dan membedakan titik stasioner pelana (saddle point) dari titik minimum energi statis.</p>
  <h4>Poin bahasan</h4><p>Persamaan curl-curl harmonik ∇ × (μ_r⁻¹ ∇ × A) − k₀² ε_r A = μ₀ J (dalam gauge A* atau setelah eliminasi V); fungsional F(A) = ½ ∫ [μ_r⁻¹|∇ × A|² − k₀² ε_r|A|²] d³r − μ₀ ∫ J·A d³r; mengapa tanda minus pada k₀² ε_r menyebabkan fungsional bersifat tak-definit (indefinite) dan solusinya merupakan titik stasioner, bukan minimum global; keberadaan frekuensi resonansi rongga dan mode semu (spurious modes).</p>
  <h4>Definisi &amp; notasi</h4><p>k₀ = ω√(μ₀ε₀) adalah bilangan gelombang vakum (rad/m); μ_r, ε_r adalah permeabilitas dan permitivitas relatif; mode semu (spurious modes) adalah solusi non-fisik dengan ∇ × A = 0 pada ω ≠ 0 akibat kegagalan ruang uji menangkap ker(curl).</p>
  <h4>Rumus &amp; prosedur</h4><p>F(A) = ½ ∫_Ω [μ_r⁻¹ (∇ × A)·(∇ × A) − k₀² ε_r A·A] d³r − μ₀ ∫_Ω J·A d³r (untuk bentuk simetris kompleks, tanpa konjugasi pada perkalian dalam Ritz). Variasi pertama δF = 0 menghasilkan ∇ × (μ_r⁻¹ ∇ × A) − k₀² ε_r A = μ₀ J.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rongga udara 1D berpanjang L (0 ≤ x ≤ L) dengan A = A_y(x)ŷ dan k₀ = ω/c, tunjukkan bahwa untuk k₀ &gt; π/L fungsional F(A_y) dapat bernilai negatif maupun positif tergantung fungsi uji, membuktikan sifat tak-definitnya. Latihan: tuliskan syarat batas alami yang muncul dari δF = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemecah sistem linier tak-definit berskala besar (seperti preconditioner multigrid); fokus pada struktur variasional fungsional Helmholtz.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis spurious modes dan elemen tepi Nédélec pada Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa fungsional vektor Helmholtz selalu definit positif seperti magnetostatika dan menyelesaikannya dengan metode Conjugate Gradient standar tanpa penyesuaian.</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 7 &amp; Bab 8; Zangwill, A. (2013). Modern Electrodynamics, Cambridge University Press, Bab 16.</p>
  </details>
  <details>
  <summary><h3>F. Formulasi Lemah (Weak Form) Galerkin sebagai Jembatan ke Diskretisasi Numerik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan diferensial parsial potensial menjadi bentuk lemah integral Galerkin yang siap didiskretisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi bentuk kuat (strong form) persamaan potensial Poisson dan curl-curl menjadi bentuk lemah (weak form) melalui perkalian fungsi uji dan integrasi parsial.</p>
  <h4>Poin bahasan</h4><p>Prosedur residu berbobot Galerkin: kalikan PDE dengan fungsi uji W dan integrasikan pada Ω; reduksi orde turunan kedua menjadi orde pertama melalui teorema Green/divergensi; pemisahan syarat batas esensial (Dirichlet) dari syarat batas alami (Neumann/Robin); definisi ruang fungsi uji H¹(Ω) untuk potensial skalar V dan H(curl; Ω) untuk potensial vektor A; kesetaraan antara titik stasioner variasional dan formulasi lemah Galerkin untuk operator simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>W adalah fungsi uji (test function); R(A) adalah residu PDE; H(curl; Ω) = {v ∈ [L²(Ω)]³ : ∇ × v ∈ [L²(Ω)]³} adalah ruang fungsi vektor yang memiliki curl terintegralkan kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk lemah curl-curl: cari A ∈ H(curl; Ω) sehingga ∀ W ∈ H(curl; Ω) (dengan n̂ × W = 0 di Γ_D) berlaku ∫_Ω ν(∇ × W)·(∇ × A) d³r + ∫_Ω jωσ W·A d³r = ∫_Ω W·J_s d³r + ∮_{Γ_N} W·[n̂ × (ν∇ × A)] dS.</p>
  <h4>Contoh &amp; latihan</h4><p>Turunkan secara lengkap bentuk lemah untuk persamaan difusi potensial magnetik 1D −d/dx(ν dA_z/dx) + jωσ A_z = J_s pada [0, L] dengan syarat batas Dirichlet A_z(0) = 0 dan Neumann dA_z/dx(L) = 0. Latihan: tunjukkan mengapa fungsi uji W harus memenuhi W(0) = 0 namun bebas di x = L.</p>
  <h4>Batas Cakupan</h4><p>Bab ini menutup pembahasan teoretis variasional sebelum memasuki diskretisasi elemen hingga berbasis mesh dan fungsi basis di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung Bab 17 (Elemen Hingga dan Elemen Tepi Nédélec).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ruang fungsi uji H¹(Ω) kontinu di semua komponen untuk potensial vektor pada antarmuka permeabilitas berbeda; ruang yang sesuai secara matematis adalah H(curl; Ω) yang hanya mewajibkan kekontinuan komponen tangensial.</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 3 &amp; Bab 7; Bíró, O., &amp; Preis, K. (1989). On the use of the magnetic vector potential in the finite-element analysis of three-dimensional eddy currents. IEEE Trans. Magn., 25(4), 3145–3159.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Efek Kuantum Potensial: Aharonov–Bohm dan Fluks Terguantisir</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bukti eksperimental dan teoretis paling terkenal bahwa potensial elektromagnetik (V, A) memiliki peran fisik mendasar dalam mekanika kuantum melalui pergeseran fase gelombang elektron, efek Aharonov–Bohm (1959), dan kuantisasi fluks magnetik pada superkonduktor.</p>
  <details>
  <summary><h3>A. Persamaan Schrödinger dalam Potensial dan Invariansi Gauge Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bagaimana transformasi gauge potensial menuntut transformasi fase lokal pada fungsi gelombang kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan invariansi gauge persamaan Schrödinger bergantung waktu ketika transformasi (V, A) disertai transformasi fase lokal fungsi gelombang ψ'(r,t) = exp(iqχ/ℏ)ψ(r,t).</p>
  <h4>Poin bahasan</h4><p>Substitusi kopling minimal p → −iℏ∇ − qA ke dalam Hamiltonian mekanika klasik Bab 15A; persamaan Schrödinger dengan potensial (V, A); transformasi gauge A' = A + ∇χ dan V' = V − ∂_t χ; keharusan transformasi fase lokal ψ' = e^{iqχ/ℏ}ψ agar rapat probabilitas |ψ|² dan arus probabilitas J_prob invarian; kaitan prinsip gauge lokal dengan asal-usul interaksi elektromagnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>ψ(r,t) adalah fungsi gelombang partikel bermuatan q; ℏ = h/(2π) ≈ 1,05457 × 10⁻³⁴ J·s adalah konstanta Planck tereduksi; J_prob = (1/m) Re[ψ*(−iℏ∇ − qA)ψ] adalah rapat arus probabilitas (m⁻²·s⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>iℏ ∂ψ/∂t = [(−iℏ∇ − qA)²/(2m) + qV] ψ. Di bawah transformasi A' = A + ∇χ, V' = V − ∂_t χ, dan ψ' = exp(iqχ/ℏ) ψ, berlaku (−iℏ∇ − qA')ψ' = exp(iqχ/ℏ)(−iℏ∇ − qA)ψ sehingga bentuk persamaan Schrödinger tetap identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan secara aljabar bahwa rapat arus probabilitas J_prob = (1/m) Re[ψ*(−iℏ∇ − qA)ψ] tidak berubah sama sekali ketika A → A + ∇χ dan ψ → exp(iqχ/ℏ)ψ. Latihan: periksa perubahan yang terjadi bila seseorang salah tanda pada eksponensial fase menjadi exp(−iqχ/ℏ).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada mekanika kuantum nonrelativistik partikel tunggal tanpa spin; perluasan Dirac/QED berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Hamiltonian Bab 15A dan menjadi dasar penurunan pergeseran fase Aharonov–Bohm (16B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa pergeseran fase lokal ψ → e^{iqχ/ℏ}ψ dapat dilakukan pada sistem bebas (A = 0) tanpa mengubah persamaan gerak; turunan spasial terhadap fase lokal justru memunculkan suku yang persis membutuhkan medan gauge A.</p>
  <p><strong>Sumber:</strong> Aharonov, Y., &amp; Bohm, D. (1959). Significance of Electromagnetic Potentials in the Quantum Theory. Phys. Rev., 115(3), 485–491; Jackson, J. D., &amp; Okun, L. B. (2001). Historical roots of gauge invariance. Rev. Mod. Phys., 73(3), 663–680.</p>
  </details>
  <details>
  <summary><h3>B. Efek Aharonov–Bohm Magnetik (1959) dan Pergeseran Fase Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran pola interferensi elektron yang mengelilingi solenoida ideal meskipun medan E = 0 dan B = 0 di sepanjang lintasan elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan pergeseran fase Δφ = (q/ℏ) ∮ A·dl = (q/ℏ)Φ_B pada interferensi dua celah di sekitar solenoida ideal dan membuktikan bahwa efeknya bersifat invarian gauge karena bergantung pada fluks tertutup.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi eksperimen dua lintasan elektron mengelilingi solenoida panjang ideal; fakta klasik bahwa gaya Lorentz F = 0 di luar solenoida karena B = 0; solusi fungsi gelombang berbasis fase e^{(iq/ℏ)∫ A·dl} pada daerah terhubung ganda (multiply connected); pergeseran fase relatif Δφ = (q/ℏ)∮ A·dl = (q/ℏ)Φ_B; pergeseran pola interferensi sebagai fungsi fluks Φ_B dengan periode Φ₀ = h/e; mengapa efek ini bukan efek lokal dari B tetapi ditentukan oleh holonomi A.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_B = ∬ B·dS = ∮ A·dl adalah fluks magnetik di dalam solenoida (Wb); Φ₀ = h/e ≈ 4,13567 × 10⁻¹⁵ Wb (T·m²) adalah kuantum fluks elektron tunggal; Δφ adalah selisih fase interferensi (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk elektron (q = −e): Δφ = (−e/ℏ) ∮ A·dl = −2π Φ_B / Φ₀, dengan Φ₀ = h/e = 2πℏ/e ≈ 4,13567 × 10⁻¹⁵ Wb. Pergeseran posisi pita terang pada layar dengan jarak antarcelah d dan jarak layar L adalah Δy = (λ_dB L / d) (Δφ / 2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah solenoida nano berjari-jari R = 50 nm menyimpan medan magnet internal B = 0,20 T. Hitung fluks magnetik Φ_B = πR²B dan pergeseran fase Δφ elektron dalam satuan radian maupun kelipatan 2π. (Φ_B ≈ 1,57 × 10⁻¹⁵ Wb, |Δφ| ≈ 2,39 rad ≈ 0,38 × 2π). Latihan: tentukan nilai B yang diperlukan agar pola interferensi tepat bergeser setengah pita terang-gelap (Δφ = π).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memusatkan perhatian pada geometri terhubung ganda ideal; kebocoran fluks (fringing field) dan dekoherensi eksperimental diulas secara ringkas pada subbab 16D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat topologis potensial vektor A dari Bab 3 dan invariansi gauge Bab 5 ke fenomena kuantum terukur.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa efek Aharonov–Bohm melanggar invariansi gauge karena A tampak langsung; nyatanya yang teramati adalah integral garis tertutup ∮ A·dl = Φ_B yang sepenuhnya invarian gauge.</p>
  <p><strong>Sumber:</strong> Aharonov, Y., &amp; Bohm, D. (1959). Significance of Electromagnetic Potentials in the Quantum Theory. Phys. Rev., 115(3), 485–491; Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Efek Aharonov–Bohm Listrik dan Kesetaraan Fisis Potensial Skalar V</h3></summary>
  <p><strong>Catatan:</strong> Mengulas varian potensial skalar di mana paket gelombang elektron melewati tabung Faraday berpotensial V(t) dengan E = 0 di dalam tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan pergeseran fase elektrik Δφ_e = −(q/ℏ) ∫ V(t) dt ketika partikel berada di dalam konduktor berpotensial seragam tanpa medan listrik.</p>
  <h4>Poin bahasan</h4><p>Desain eksperimen dua tabung logam Faraday dengan pulsa potensial V₁(t) dan V₂(t) yang hanya menyala saat paket gelombang elektron berada penuh di dalam tabung; ketiadaan gaya klasik karena E = −∇V = 0 di dalam rongga tabung; evolusi fase temporal exp(−iq/ℏ ∫ V(t) dt); selisih fase terukur Δφ_e = −(q/ℏ) ∫ [V₁(t) − V₂(t)] dt; perbandingan simetri ruang-waktu antara integral ∮ A·dl dan −∫ V dt.</p>
  <h4>Definisi &amp; notasi</h4><p>V₁(t), V₂(t) adalah pulsa tegangan sesaat pada dua tabung Faraday (V); T adalah durasi pulsa selama elektron berada di dalam tabung (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δφ_e = −(q/ℏ) ∫₀^T [V₁(t) − V₂(t)] dt. Untuk elektron (q = −e) dan selisih tegangan konstan ΔV selama waktu T: Δφ_e = (e ΔV T) / ℏ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pulsa tegangan ΔV = 1,0 μV diberikan selama T = 1,0 ns saat elektron sepenuhnya berada di dalam tabung Faraday. Hitung pergeseran fase Δφ_e = (1,602 × 10⁻¹⁹ × 10⁻⁶ × 10⁻⁹) / (1,055 × 10⁻³⁴) ≈ 1,52 rad. Latihan: hitung tegangan minimum untuk menghasilkan Δφ_e = π pada durasi pulsa T = 500 ps.</p>
  <h4>Batas Cakupan</h4><p>Sulit diisolasi dari kapasitansi parasitik dan pulsa transien di pinggir tabung (yang menghasilkan E sementara); fokus pembahasan pada prinsip teoretis dan tatanan eksperimental ideal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi efek magnetik Aharonov–Bohm (16B) sehingga pasangan (V, A) dibahas secara simetris.</p>
  <h4>Kesalahan umum</h4><p>Mengira potensial skalar hanya bermakna sebagai selisih spasial ΔV antar titik; dalam mekanika kuantum, selisih potensial V terhadap waktu pada dua lintasan yang terpisah menghasilkan interferensi terukur.</p>
  <p><strong>Sumber:</strong> Aharonov, Y., &amp; Bohm, D. (1959). Significance of Electromagnetic Potentials in the Quantum Theory. Phys. Rev., 115(3), 485–491; Jackson, J. D., &amp; Okun, L. B. (2001). Historical roots of gauge invariance. Rev. Mod. Phys., 73(3), 663–680.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Eksperimental: Chambers (1960) hingga Holografi Elektron Tonomura (1986)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau sejarah konfirmasi eksperimental efek Aharonov–Bohm serta cara mengatasi keberatan kebocoran fluks magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan bukti eksperimental klasik dan definitif efek Aharonov–Bohm dari Chambers hingga percobaan torus superkonduktor Tonomura.</p>
  <h4>Poin bahasan</h4><p>Eksperimen awal Chambers (1960) menggunakan kumis besi (iron whisker) dan kritik mengenai kemungkinan kebocoran fluks di ujung kumis; solusi definitif Tonomura dkk. (1986) memakai mikrotoroid feromagnetik (permalloy) yang dilapisi perisai superkonduktor niobium (efek Meissner) dan tembaga untuk memastikan B = 0 di luar torus; hasil pergeseran fase tepat π untuk fluks setengah-kuantum h/(2e) pada cincin superkonduktor; implikasi bagi interpretasi realitas fisik potensial dan holonomi gauge.</p>
  <h4>Definisi &amp; notasi</h4><p>Torus permalloy-niobium adalah cincin magnetik berukuran mikrometer yang tertutup rapat oleh cangkang superkonduktor Nb agar garis medan B terkurung penuh; holografi elektron adalah teknik pencitraan fase gelombang elektron.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk torus terlindung superkonduktor, fluks terperangkap terkuantisasi sebagai Φ_B = n (h/2e) dengan n bilangan bulat, sehingga pergeseran fase elektron tunggal Δφ = −(e/ℏ) Φ_B = −nπ (genap → sefase, ganjil → berlawanan fase).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada eksperimen Tonomura dkk. (1986), bandingkan pola frinji interferensi di dalam lubang torus terhadap di luar torus untuk n = genap dan n = ganjil. Jelaskan mengapa pengamatan loncatan setengah-pita (π) secara meyakinkan menyingkirkan hipotesis kebocoran medan B. Latihan: sebutkan dua sumber ketidakpastian yang harus ditekan dalam eksperimen interferometri elektron modern.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas rincian teknis pembuatan mikroskop elektron holografi atau kriogenik niobium; fokus pada validasi bukti fisika potensial.</p>
  <h4>Keterkaitan</h4><p>Secara langsung mempersiapkan pembahasan kuantisasi fluks magnetik pada superkonduktor di subbab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa eksperimen Chambers (1960) sudah sepenuhnya bebas kritik; komunitas fisika baru menerima bukti tak terbantahkan secara luas setelah torus terlindung superkonduktor Tonomura (1986).</p>
  <p><strong>Sumber:</strong> Tonomura, A., Osakabe, N., Matsuda, T., Kawasaki, T., Endo, J., Yano, S., &amp; Yamada, H. (1986). Evidence for Aharonov-Bohm effect with magnetic field completely shielded from electron wave. Phys. Rev. Lett., 56(8), 792–795; Aharonov, Y., &amp; Bohm, D. (1959). Phys. Rev., 115(3), 485–491.</p>
  </details>
  <details>
  <summary><h3>E. Kuantisasi Fluks Magnetik pada Superkonduktor dan Pengantar SQUID</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana syarat nilai-tunggal fungsi gelombang pasangan Cooper menguantisasi fluks magnetik dan menjadi prinsip kerja SQUID.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kuantisasi fluks Φ_B = n Φ₀,sc = n h/(2e) dari kondisi fase bernilai tunggal fungsi gelombang superkonduktor serta menjelaskan aplikasinya dalam magnetometer SQUID.</p>
  <h4>Poin bahasan</h4><p>Fungsi gelombang makroskopik pasangan Cooper (muatan q* = −2e) ψ = √n_s e^{iθ}; syarat arus super J_s = 0 di dalam ketebalan superkonduktor menghasilkan ℏ∇θ = q*A; integrasi garis tertutup mengelilingi lubang cincin superkonduktor mensyaratkan ∮ ∇θ·dl = 2πn; penurunan kuantum fluks superkonduktor Φ₀,sc = h/(2e) ≈ 2,06783 × 10⁻¹⁵ Wb; aplikasi dasar pada interferensi kuantum superkonduktor (SQUID) untuk mendeteksi medan magnet ultra-lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>q* = −2e adalah muatan pasangan Cooper (C); Φ₀,sc = h/(2e) ≈ 2,06783 × 10⁻¹⁵ Wb adalah kuantum fluks magnetik superkonduktor (fluxon); θ(r) adalah fase makroskopik parameter orde.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_s = (q* n_s / m*)(ℏ∇θ − q*A) = 0 di pedalaman cincin tebal ⇒ ∮ A·dl = (ℏ/q*) ∮ ∇θ·dl = (ℏ/q*)(2πn) ⇒ |Φ_B| = n (h/2e) = n Φ₀,sc.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah cincin SQUID memiliki luas lubang efektif S = 1,0 mm² (1,0 × 10⁻⁶ m²). Hitung perubahan medan magnet ΔB yang sesuai dengan tepat satu kuantum fluks Φ₀,sc = 2,07 × 10⁻¹⁵ Wb (ΔB = 2,07 × 10⁻⁹ T = 2,07 nT). Latihan: bandingkan besarnya dengan medan magnet bumi (~50 μT) dan jelaskan mengapa SQUID mampu mengukur sinyal magnetik otak manusia (~100 fT).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika sambungan Josephson (persamaan RCSJ) atau fisika mikroskopik BCS; fokus pada kuantisasi fluks berbasis potensial vektor A.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori fisika dasar dan efek kuantum (Bab 1–16) sebelum memasuki metode numerik praktis FEM (Bab 17–18).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Φ₀ = h/e untuk cincin superkonduktor; karena pembawa muatan superkonduktor adalah pasangan Cooper (2e), kuantum fluks terukur tepat setengahnya, yaitu h/(2e).</p>
  <p><strong>Sumber:</strong> Tinkham, M. (2004). Introduction to Superconductivity (2nd ed.), Dover Publications, Bab 4; Jackson, J. D., &amp; Okun, L. B. (2001). Historical roots of gauge invariance. Rev. Mod. Phys., 73(3), 663–680.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Formulasi Metode Elemen Hingga (FEM) Berbasis Potensial dan Elemen Tepi Nédélec</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani teori potensial menuju simulasi komputasi praktis menggunakan Metode Elemen Hingga (FEM), mencakup diskretisasi domain, elemen nodal skalar untuk V, elemen tepi Nédélec–Bossavit untuk A, formulasi A–V–A, serta eliminasi spurious modes.</p>
  <details>
  <summary><h3>A. Alur Kerja FEM Elektromagnetik dan Diskretisasi Mesh</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan tahapan sistematis dari model geometri, pemilihan potensial/gauge, pembagian elemen, perakitan matriks, hingga pasca-pemrosesan medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur kerja lengkap simulasi FEM berbasis potensial mulai dari definisi PDE hingga ekstraksi medan E, B, dan energi elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Enam langkah standar FEM: (1) definisi geometri, material, dan syarat batas; (2) pemilihan formulasi potensial (V, A, atau A–V); (3) diskretisasi mesh (segitiga 2D, tetrahedron/heksahedron 3D); (4) pemilihan fungsi basis dan perakitan matriks lokal → global; (5) penyelesaian sistem linier (langsung atau iteratif); (6) pasca-pemrosesan medan B = ∇ × A, E = −∇V − ∂A/∂t, dan gaya/energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Mesh adalah partisi domain komputasi Ω menjadi elemen-elemen kecil tak tumpang tindih; DOF (Degree of Freedom) adalah variabel tak diketahui (nilai potensial nodal atau sirkulasi tepi); matriks kekakuan [K] adalah matriks global hasil integrasi fungsi basis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sistem aljabar linier global: [K]{x} = {b}, dengan {x} vektor DOF potensial dan entri matriks elemen K_{ij}^e = ∫_{Ω_e} ν(∇ × N_i)·(∇ × N_j) d³r (untuk formulasi vektor) atau K_{ij}^e = ∫_{Ω_e} ε(∇φ_i)·(∇φ_j) d³r (untuk formulasi skalar).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sebuah model kapasitor 2D yang dibagi menjadi 200 elemen segitiga linier dengan ~121 simpul (node) dan 22 simpul berada pada batas Dirichlet, tentukan ukuran matriks sistem tereduksi [K]{V} = {b} serta perkirakan kepadatan (sparsity) matriks tersebut. Latihan: sebutkan dua metrik kualitas elemen segitiga/tetrahedron (mis. aspect ratio, skewness) yang memengaruhi bilangan kondisi matriks [K].</p>
  <h4>Batas Cakupan</h4><p>Bab ini merupakan pengantar formulasi FEM berbasis potensial, bukan panduan kode lengkap pustaka perangkat lunak tertentu (seperti COMSOL, ANSYS Maxwell, atau FEniCS).</p>
  <h4>Keterkaitan</h4><p>Menerapkan bentuk lemah Galerkin dari Bab 15F dan syarat batas dari Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penyempurnaan mesh seragam di seluruh domain hingga kehabisan memori, padahal galat terbesar terkonsentrasi di sudut tajam konduktor dan lapisan kedalaman kulit δ.</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 1 &amp; Bab 4; Bíró, O., &amp; Preis, K. (1989). IEEE Trans. Magn., 25(4), 3145–3159.</p>
  </details>
  <details>
  <summary><h3>B. Elemen Nodal Skalar (Lagrange) untuk Potensial Skalar V dan A_z 2D</h3></summary>
  <p><strong>Catatan:</strong> Membahas konstruksi fungsi bentuk linier segitiga (node-based) untuk menyelesaikan persamaan Poisson potensial skalar dan magnetostatika 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi bentuk nodal linier pada elemen segitiga 2D, merakit matriks kekakuan lokal untuk persamaan Poisson, dan menerapkan syarat batas Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Koordinat luas (barycentric coordinates) L₁, L₂, L₃ pada segitiga; sifat interpolasi Kronecker δ_{ij} di simpul; kontinuitas penuh C⁰ antar-elemen; perakitan matriks elemen lokal K_{ij}^e = ε ∫_{T_e} ∇L_i·∇L_j dA secara analitik untuk segitiga linier; penerapan untuk elektrostatika V(x,y) maupun magnetostatika 2D planar A_z(x,y); keterbatasan ketidaksinambungan turunan (medan E/B konstan per elemen).</p>
  <h4>Definisi &amp; notasi</h4><p>L_i(x,y) = (a_i + b_i x + c_i y)/(2Δ_e) adalah fungsi basis nodal linier pada segitiga dengan luas Δ_e; C⁰ menyatakan kontinuitas nilai fungsi namun tidak turunan pertamanya antar-batas elemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi V^h(x,y) = ∑_{i=1}^3 V_i L_i(x,y). Gradien elemen konstan: ∇L_i = (b_i x̂ + c_i ŷ)/(2Δ_e). Matriks kekakuan lokal 3×3: K_{ij}^e = [ε / (4Δ_e)] (b_i b_j + c_i c_j), dengan b₁ = y₂ − y₃, c₁ = x₃ − x₂ (permutasi siklis).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk segitiga siku-siku dengan simpul (0,0), (1,0), dan (0,1) (luas Δ_e = 0,5, ε = ε₀, ρ = 0), matriks kekakuan lokal adalah K^e = (ε₀/2) [[2, −1, −1], [−1, 1, 0], [−1, 0, 1]], yang simetris dan memiliki jumlah tiap baris tepat 0 (konservasi fluks). Latihan: hitung vektor beban lokal {f^e} jika rapat muatan seragam ρ₀.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk medan skalar atau masalah 2D satu-komponen A_z; penerapan elemen nodal langsung pada vektor 3D di antarmuka material memicu spurious modes (dibahas pada 17C).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan fungsional minimum Thomson (15C) dan menjadi pijakan pembanding bagi elemen tepi Nédélec (17C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa menggunakan elemen nodal linier menghasilkan medan listrik E = −∇V yang kontinu antar-elemen; karena E adalah turunan pertama, nilainya bersifat konstan sepotong-sepotong dan melompat di tepi elemen.</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 4; Zangwill, A. (2013). Modern Electrodynamics, Cambridge University Press, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Elemen Tepi Nédélec–Bossavit (H(curl)) dan Eliminasi Mode Semu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa elemen nodal 3D gagal pada persamaan curl-curl dan bagaimana elemen tepi Nédélec menjamin kontinuitas tangensial serta bebas spurious modes.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sifat kontinuitas elemen nodal versus elemen tepi Nédélec orde pertama pada segitiga/tetrahedron serta menurunkan fungsi basis tepi Whitney.</p>
  <h4>Poin bahasan</h4><p>Penyebab kegagalan elemen nodal 3D: memaksakan kontinuitas normal yang tidak fisik pada batas lompatan μ atau ε, kesulitan di sudut tajam, dan kemunculan spurious modes (mode tak-fisik dengan ∇ × A = 0); konstruksi elemen tepi (Whitney 1-form) W_{ij} = L_i∇L_j − L_j∇L_i; bukti bahwa ∇·W_{ij} = 0 di dalam elemen dan komponen tangensial kontinu antar-elemen sementara komponen normal bebas melompat; derajat kebebasan (DOF) berupa sirkulasi integral garis ∫_{e_k} A·dl sepanjang tepi.</p>
  <h4>Definisi &amp; notasi</h4><p>W_{ij} = L_i∇L_j − L_j∇L_i adalah fungsi basis tepi Nédélec/Whitney orde pertama (m⁻¹); DOF tepi e_k = ∫_{e_k} A·dl adalah integral garis tangensial potensial vektor (Wb); ∇ × W_{ij} = 2 ∇L_i × ∇L_j adalah curl konstan di dalam elemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>A^h(r) = ∑_{k=1}^{N_e} a_k W_k(r). Untuk tetrahedron 3D terdapat 6 tepi (6 DOF). Integral garis sepanjang tepi lokal (p,q) memenuhi ∫_{e_{pq}} W_{ij}·dl = δ_{ip}δ_{jq} − δ_{iq}δ_{jp}. Curl elemen konstan: ∇ × W_{ij} = 2(∇L_i × ∇L_j).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga siku-siku dengan simpul (0,0), (1,0), dan (0,1), diperoleh fungsi basis tepi Whitney W₁₂ = (1 − y)x̂ + xŷ, W₂₃ = −yx̂ + xŷ, dan W₃₁ = −yx̂ + (x − 1)ŷ, dengan ∇·W₁₂ = 0 dan ∇ × W₁₂ = 2ẑ secara langsung. Latihan: verifikasi bahwa komponen tangensial W₁₂ bernilai 0 pada tepi (2,3) dan (3,1).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada elemen tepi Nédélec orde pertama (CT/LN — Constant Tangential / Linear Normal); elemen orde tinggi (LT/QN dan lainnya) dirujuk ke buku teks FEM lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjawab masalah null space dan mode semu dari Bab 15D–15E dengan tepat.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan kondisi Dirichlet n̂ × A = 0 pada batas PEC dengan menolkan semua komponen vektor di simpul sudut tajam; dengan elemen tepi Nédélec cukup menolkan DOF tepi yang terletak tepat pada permukaan PEC.</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 7; Nédélec, J. C. (1980). Mixed finite elements in R³. Numer. Math., 35, 315–341.</p>
  </details>
  <details>
  <summary><h3>D. Formulasi A–V–A dan Masalah Penentuan Gauge dalam FEM 3D</h3></summary>
  <p><strong>Catatan:</strong> Mengulas skema kopling potensial vektor magnetik A dan potensial skalar listrik V di daerah konduktor versus A di daerah udara non-konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arsitektur formulasi A–V–A untuk arus eddy 3D serta membandingkan gauge tree-cotree terhadap gauge Coulomb penalti pada sistem matriks FEM.</p>
  <h4>Poin bahasan</h4><p>Mengapa formulasi A–V diperlukan di daerah konduktor (E = −jωA − ∇V) agar kontinuitas arus ∇·J = 0 terjaga akurat; formulasi A tunggal di daerah non-konduktor (σ = 0); metode penguncian gauge tree-cotree (mengeset nol DOF tepi pada pohon rentang graf mesh) yang menghilangkan singularitas matriks statis secara eksak; perbandingan jumlah iterasi konvergensi CG/BiCGSTAB antara formulasi ber-gauge dan tanpa gauge (ungauged).</p>
  <h4>Definisi &amp; notasi</h4><p>Tree-cotree gauging adalah teknik menetapkan a_k = 0 pada seluruh tepi pohon rentang (spanning tree) dari graf mesh sehingga tidak ada vektor gradien tak-nol tersisa di ker(curl); Ω_c adalah subdomain konduktor; Ω_n adalah subdomain non-konduktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di Ω_c (konduktor, harmonik waktu): ∇ × (ν∇ × A) + σ(jωA + ∇V) = 0 dan ∇·[σ(jωA + ∇V)] = 0. Di Ω_n (non-konduktor): ∇ × (ν∇ × A) = J_s. Pada batas antar-domain Γ_{cn}, syarat kontinuitas arus n̂·σ(jωA + ∇V) = 0 berlaku alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sebuah kubus sederhana yang dibagi menjadi 1 mesh tetrahedron (4 simpul, 6 tepi), pilih satu pohon rentang (3 tepi) dan tunjukkan mengapa tersisa tepat 3 tepi cotree yang independen untuk merepresentasikan medan rotasional. Latihan: jelaskan mengapa pada daerah konduktor (jωσ ≠ 0) keberadaan suku massa σjωA membuat matriks tidak singular meski tanpa gauging eksplisit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi potensial magnetik skalar T–Ω–Ω; fokus utama tetap pada rumpun potensial vektor A dan skalar V sesuai cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kebebasan gauge Bab 5 dan 10A (gauge temporal) secara langsung ke arsitektur kode FEM industri.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan tree-cotree gauging pada masalah frekuensi tinggi penuh di luar rezim magnetostatika tanpa memperhitungkan perlambatan konvergensi solver iteratif; pada kasus arus eddy ungauged yang konsisten (∇·J_s = 0), solver Conjugate Gradient sering kali justru lebih cepat konvergen.</p>
  <p><strong>Sumber:</strong> Bíró, O., &amp; Preis, K. (1989). On the use of the magnetic vector potential in the finite-element analysis of three-dimensional eddy currents. IEEE Trans. Magn., 25(4), 3145–3159; Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi Besaran Fisik (E, B, Gaya, Induktansi) dari Solusi Potensial Numerik</h3></summary>
  <p><strong>Catatan:</strong> Membahas pasca-pemrosesan (post-processing) dari variabel potensial (V, A) menuju besaran teknik terukur dengan memperhitungkan galat diferensiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung medan magnet B, medan listrik E, energi tersimpan, induktansi diri/timbal balik, serta gaya Lorentz dan tensor tegangan Maxwell dari solusi numerik potensial.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi A menghasilkan B konstan per elemen (kehilangan satu orde akurasi dibanding A); perhitungan energi magnetik dari integral volume W_m = ½ ∫ B·H d³r yang tahan terhadap derau lokal; ekstraksi induktansi L = 2W_m / I² (berbasis energi) versus L = Φ / I (berbasis fluks A); perbandingan gaya Lorentz volumetrik J × B dengan integral permukaan tensor tegangan Maxwell T_{ij}; pentingnya konsistensi jalur integrasi di udara.</p>
  <h4>Definisi &amp; notasi</h4><p>L = 2W_m / I² adalah induktansi diri berbasis energi (H); T_{ij} = (1/μ₀)(B_i B_j − ½δ_{ij}B²) adalah tensor tegangan Maxwell magnetik (N/m²); W_m adalah energi magnetik total numerik (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi elemen: W_m = ∑_e ½ ∫_{Ω_e} ν|∇ × A^h|² d³r. Gaya neto pada benda feromagnetik/konduktor: F = ∮_S T · dS, dengan permukaan tertutup S ditempatkan sepenuhnya di udara bebas mengelilingi benda.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah induktor inti celah udara menghasilkan energi numerik W_m = 2,50 mJ saat dialiri arus I = 5,0 A. Hitung induktansi L = 2W_m/I² = 200 μH. Jika fluks rata-rata per lilitan pada N = 20 lilitan adalah 50,0 μWb, bandingkan L = NΦ/I dengan metode energi. Latihan: jelaskan mengapa menempatkan permukaan integrasi tensor tegangan Maxwell tepat di batas baja–udara menimbulkan galat gaya besar.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada metode ekstraksi pasca-pemrosesan klasik; teknik superkonvergensi patch recovery (Zienkiewicz–Zhu) hanya disinggung sebagai bacaan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tolok ukur kuantitatif untuk studi kasus praktis dan verifikasi numerik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai B dari satu titik node tepat di sudut tajam besi untuk mengevaluasi saturasi atau gaya; karena turunan tidak kontinu, angka tersebut sangat peka terhadap ukuran mesh.</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 4 &amp; Bab 7; Zangwill, A. (2013). Modern Electrodynamics, Cambridge University Press, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi Praktis FEM: Arus Eddy, Kumparan, Perisai Magnetik, dan Verifikasi Numerik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep potensial, gauge, syarat batas, dan FEM dalam studi kasus rekayasa nyata — arus eddy, desain kumparan, perisai magnetik, verifikasi konvergensi mesh terhadap solusi analitik, serta penutupan sintesis buku.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Analisis Arus Eddy pada Pelat Konduktor di Bawah Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan difusi potensial vektor A dan distribusi arus eddy J_e = −jωσA pada frekuensi rendah hingga menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan fenomena arus eddy pada pelat logam menggunakan formulasi potensial A dan menghitung kedalaman kulit δ, rapat arus induksi, serta daya rugi Joule.</p>
  <h4>Poin bahasan</h4><p>Geometri aksisimetrik kumparan lingkaran di atas pelat aluminium atau tembaga; reduksi menjadi PDE skalar untuk A_φ(r,z); peran suku difusi jωσA_φ terhadap kedalaman kulit δ; kebutuhan minimal 2–3 lapis elemen di sepanjang ketebalan 1δ; perhitungan rapat arus eddy J_φ = −jωσA_φ dan daya rugi rata-rata P_loss = ½ ∫ (|J_φ|²/σ) d³r; implikasi pemanasan induksi dan uji tak-merusak (NDT).</p>
  <h4>Definisi &amp; notasi</h4><p>δ = √(2/(ωμσ)) adalah kedalaman kulit elektromagnetik (m); J_φ = −jωσA_φ adalah rapat arus eddy harmonik (A/m²); P_loss adalah daya rugi termal rata-rata waktu (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam koordinat silinder aksisimetrik (∇·A = 0 otomatis untuk A = A_φ(r,z)φ̂): −∂/∂r[(ν/r)∂(rA_φ)/∂r] − ∂/∂z[ν ∂A_φ/∂z] + jωσA_φ = J_{s,φ}. Daya rugi disipasi: P_loss = ½ ∫_{Ω_c} σ ω² |A_φ|² d³r.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat tembaga (σ = 5,8 × 10⁷ S/m, μ = μ₀) dieksitasi pada frekuensi f = 1,0 kHz. Hitung kedalaman kulit δ = √(2/(2π × 10³ × 4π × 10⁻⁷ × 5,8 × 10⁷)) ≈ 2,09 mm. Tentukan ukuran elemen arah tebal maksimum yang disarankan (≤ 0,7 mm untuk ≥ 3 lapis/δ) dan hitung rapat arus permukaan jika |A_φ| = 1,0 × 10⁻⁴ Wb/m (|J_φ| ≈ 36,4 MA/m²). Latihan: hitung ulang δ untuk aluminium (σ = 3,5 × 10⁷ S/m) pada f = 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan konduktivitas σ konstan (mengabaikan kopling perubahan suhu termal-listrik); efek transien pemadaman mendadak tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan syarat batas kulit Bab 13D dan formulasi FEM A–V–A Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu elemen tebal pada seluruh ketebalan pelat tembaga 10 mm di frekuensi 1 kHz; interpolasi linier tidak mampu menangkap peluruhan eksponensial arus eddy sehingga rugi Joule meleset tajam.</p>
  <p><strong>Sumber:</strong> Bíró, O., &amp; Preis, K. (1989). On the use of the magnetic vector potential in the finite-element analysis of three-dimensional eddy currents. IEEE Trans. Magn., 25(4), 3145–3159; Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Pemetaan Medan dan Induktansi Kumparan Helmholtz serta Solenoida</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan simulasi potensial vektor A_φ aksisimetrik untuk memvalidasi keseragaman medan kumparan Helmholtz dan menghitung induktansinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan medan magnet pusat dan deviasi keseragaman kumparan Helmholtz hasil simulasi potensial terhadap rumus analitik Biot–Savart serta mengekstrak induktansi total.</p>
  <h4>Poin bahasan</h4><p>Geometri pasangan dua kumparan berjari-jari R terpisah jarak d = R; syarat batas sumbu simetri A_φ(0, z) = 0 (agar B_z berhingga) dan batas luar terbuka; kurva profil B_z(0, z) di sekitar titik tengah; pembuktian turunan pertama hingga ketiga d³B_z/dz³ = 0 di z = 0; perhitungan energi W_m dan induktansi total L_tot = L₁ + L₂ + 2M.</p>
  <h4>Definisi &amp; notasi</h4><p>Kumparan Helmholtz adalah sepasang kumparan lingkaran identik berjarak d = R yang membawa arus searah I dan jumlah lilitan per kumparan N; η(z) = [B_z(z) − B_z(0)] / B_z(0) adalah ketidakseragaman relatif medan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi analitik di pusat kumparan Helmholtz (z = 0): B_0 = (4/5)^{3/2} (μ₀ N I / R) ≈ 0,7155 (μ₀ N I / R). Induktansi total pasangan seri: L_tot = 2W_m / I².</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan kumparan Helmholtz dengan R = 0,20 m, N = 100 lilitan/kumparan, dan I = 2,0 A menghasilkan medan analitik di pusat B₀ = 0,7155 × (4π × 10⁻⁷ × 100 × 2,0) / 0,20 ≈ 0,899 mT. Susun kriteria penerimaan numerik |B_FEM − B₀|/B₀ &lt; 0,5% pada sumbu pusat. Latihan: hitung bagaimana pergeseran jarak antar-kumparan menjadi d = 1,2R memengaruhi profil B_z(0, z).</p>
  <h4>Batas Cakupan</h4><p>Penampang kawat diasumsikan berbentuk persegi panjang rapat arus seragam (mengabaikan efek kedekatan frekuensi tinggi / proximity effect).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan rumus ekstraksi energi/induktansi dari Bab 17E dan syarat batas sumbu simetri aksisimetrik.</p>
  <h4>Kesalahan umum</h4><p>Lupa menerapkan syarat batas Dirichlet A_φ = 0 tepat di sumbu r = 0 pada simulasi aksisimetrik; hal itu menyebabkan divergensi suku 1/r dan menghancurkan nilai medan di dekat sumbu.</p>
  <p><strong>Sumber:</strong> Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 5; Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Perisai Magnetik Feromagnetik dan Pengurangan Medan Bocor</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi efektivitas pelindung magnetik permeabilitas tinggi (mu-metal atau baja lunak) melalui pembelokan garis ekwipotensial A_z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang simulasi perisai magnetik silindris dalam 2D berbasis A_z dan menghitung faktor perisai (shielding factor) S_f sebagai fungsi permeabilitas μ_r serta ketebalan dinding t.</p>
  <h4>Poin bahasan</h4><p>Visualisasi garis ekwipotensial A_z = konstan sebagai garis medan magnet B (karena B·∇A_z = 0); mekanisme pembelokan fluks magnetik di dalam dinding μ_r ≫ 1 tanpa menghancurkan fluks; pengaruh ketebalan t dan celah (aperture) terhadap kebocoran medan; perbandingan faktor perisai analitik silinder panjang terhadap hasil FEM; kesadaran akan batas saturasi B_sat pada material nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>S_f = B_luar / B_dalam adalah faktor perisai magnetik (tak berdimensi); μ_r = μ/μ₀ adalah permeabilitas relatif dinding; a, b adalah jari-jari dalam dan luar silinder perisai (t = b − a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam 2D planar A = A_z(x,y)ẑ, garis medan B berimpit dengan kontur A_z = konstan. Faktor perisai analitik untuk silinder panjang dalam medan seragam transversal (μ_r ≫ 1, t ≪ a): S_f ≈ 1 + (μ_r t) / (2a).</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder mu-metal berjari-jari dalam a = 50 mm, tebal t = 1,0 mm, dan μ_r = 10⁴ memberikan faktor perisai S_f ≈ 1 + (10⁴ × 1,0)/(2 × 50) = 101 (redaman ~40,1 dB). Bandingkan prediksi ini terhadap hasil kontur A_z apabila terdapat celah udara sempit selebar 2 mm pada dinding samping. Sebagai perbandingan, baja lunak dengan μ_r = 1000 dan tebal t = 2,0 mm menghasilkan S_f ≈ 1 + (1000 × 2,0)/(2 × 50) = 21 (redaman ≈ 26,4 dB). Latihan: hitung ketebalan mu-metal (μ_r = 10⁴) yang diperlukan untuk mencapai S_f = 500 pada jari-jari a = 50 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kurva B–H tak-linear saturasi atau histeresis secara penuh; simulasi diasumsikan berada pada rezim linear di bawah B_sat.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan syarat batas lompatan μ pada Bab 13B dan visualisasi garis fluks dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perisai magnetik bekerja dengan 'memantulkan' medan statis seperti cermin optik; perisai statis justru menarik dan menyalurkan garis fluks B melalui dinding bereluktansi rendah.</p>
  <p><strong>Sumber:</strong> Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.), John Wiley &amp; Sons, Bab 5; Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Numerik, Analisis Konvergensi Mesh, dan Uji Kekonsistenan Gauge</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan protokol wajib untuk memvalidasi hasil simulasi potensial agar bebas dari artefak numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa verifikasi numerik (mesh independence test, perbandingan solusi analitik, uji kekonsistenan gauge, dan neraca energi) sebelum mempercayai hasil simulasi.</p>
  <h4>Poin bahasan</h4><p>Uji independensi mesh (mesh convergence study) dengan minimal 3 tingkat penyempurnaan (kasar, sedang, halus) dan evaluasi laju konvergensi log-log; perbandingan patokan analitik (benchmark masalah TEAM atau bola dielektrik/konduktor); uji invariansi gauge (bandingkan medan B dan E terhitung antara formulasi ber-gauge Coulomb dan tree-cotree/ungauged); pemeriksaan neraca daya/energi global (P_in vs P_loss + dW/dt).</p>
  <h4>Definisi &amp; notasi</h4><p>e_rel = ‖B_h − B_ref‖_2 / ‖B_ref‖_2 adalah galat norma L² relatif; h adalah ukuran karakteristik elemen maksimum (m); p adalah orde laju konvergensi dengan e_rel ≈ C h^p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua mesh berurutan (h₁, h₂) dan solusi eksak B_eksak, estimasi orde konvergensi empiris p = ln(e₁/e₂) / ln(h₁/h₂). Untuk elemen linier orde pertama pada medan mulus, diharapkan p ≈ 1 pada B (dan p ≈ 2 pada potensial A).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji konvergensi kumparan solenoida, ukuran elemen h₁ = 4,0 mm menghasilkan galat L² energi 1,6%, h₂ = 2,0 mm menghasilkan 0,41%, dan h₃ = 1,0 mm menghasilkan 0,10%. Hitung orde konvergensi empiris p = ln(1,6/0,41)/ln(2) ≈ 1,96 (konsisten dengan orde 2 untuk energi). Latihan: rancang protokol uji konsistensi gauge untuk memverifikasi apakah B dari dua pilihan penalti α yang berbeda sama dalam batas 0,1%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup validasi fisik berbasis eksperimen laboratorium (hanya verifikasi komputasi internal terhadap hukum analitik dan konvergensi).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus pemodelan FEM dan memastikan akurasi setiap studi kasus Bab 18A–18C.</p>
  <h4>Kesalahan umum</h4><p>Memercayai plot warna medan dari satu kali simulasi mesh otomatis tanpa melakukan uji penyempurnaan mesh maupun pemeriksaan kekekalan fluks dan energi.</p>
  <p><strong>Sumber:</strong> Jin, J.-M. (2014). The Finite Element Method in Electromagnetics (3rd ed.), Wiley-IEEE Press, Bab 4 &amp; Bab 7; Bíró, O., &amp; Preis, K. (1989). IEEE Trans. Magn., 25(4), 3145–3159.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Garis Ekwipotensial V, Garis Fluks A, dan Jebakan Interpretasi Plot</h3></summary>
  <p><strong>Catatan:</strong> Membahas prinsip membaca peta potensial 2D/3D secara tepat sekaligus mewaspadai artefak tampilan warna dan ketergantungan gauge plot A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kuantitas visual yang invarian gauge (kontur B, |E|, garis arus J) dari kuantitas yang bergantung gauge (plot warna komponen tunggal A_x, A_y, A_z dalam 3D).</p>
  <h4>Poin bahasan</h4><p>Keortogonalan garis ekwipotensial V terhadap garis medan listrik E pada elektrostatika; keimpitan kontur A_z = konstan dengan garis medan B pada magnetostatika 2D; jebakan membandingkan plot magnitudo |A| dari dua perangkat lunak FEM berbeda yang memakai gauge berbeda; panduan skala warna linier vs logaritmik untuk rentang dinamis besar; penandaan lokasi batas pemotongan domain (truncation) dan singularitas sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontur ekwipotensial adalah himpunan titik dengan V(r) = konstan atau A_z(r) = konstan; colormap perseptual seragam (mis. viridis) adalah skala warna yang menjaga linearitas visual besaran fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat ortogonal elektrostatika 2D: ∇V · dl = 0 sepanjang kontur V = konstan ⇒ E · dl = 0. Sifat sejajar magnetostatika 2D: ∇A_z · B = ∇A_z · (∇A_z × ẑ) = 0 ⇒ B menyinggung kurva A_z = konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua simulasi FEM 3D untuk sebuah transformator memberikan nilai fluks inti Φ dan rugi inti P identik dalam 0,1%, namun plot warna |A| di udara luar tampak sangat berbeda. Jelaskan secara ringkas mengapa kedua hasil tersebut sama-sama sahih secara fisika akibat kebebasan gauge A' = A + ∇χ. Latihan: identifikasi tiga artefak plot kontur akibat interpolasi pada mesh segitiga terlalu kasar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman perangkat lunak visualisasi grafis 3D; berfokus pada interpretasi fisis yang benar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke pelajaran dasar kebebasan gauge Bab 5 dalam konteks visualisasi rekayasa modern.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai maksimum |A| dalam 3D sebagai spesifikasi fisik perancangan kabel atau trafo tanpa menyatakan gauge dan batas referensi A = 0 yang dipakai.</p>
  <p><strong>Sumber:</strong> Jackson, J. D., &amp; Okun, L. B. (2001). Historical roots of gauge invariance. Rev. Mod. Phys., 73(3), 663–680; Zangwill, A. (2013). Modern Electrodynamics, Cambridge University Press, Bab 5.</p>
  </details>
  <details>
  <summary><h3>F. Sintesis Akhir Buku dan Jembatan ke Elektrodinamika Relativistik (Buku 07)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peran strategis potensial dari efisiensi aljabar hingga efek kuantum dan komputasi numerik, lalu memetakan kesinambungan ke buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyintesis keseluruhan perjalanan konsep potensial (V, A) dalam satu peta keputusan pemodelan dan mengarahkan pembaca menuju perumusan kovarian empat-potensial A^μ pada Buku 07.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi empat pilar buku: (1) efisiensi reduksi variabel dari 6 medan ke 4 potensial (Bab 1–4); (2) kebebasan gauge, kausalitas, dan gelombang terlambat (Bab 5–12); (3) syarat batas, energi, momentum tersembunyi, dan realitas kuantum Aharonov–Bohm (Bab 13–16); (4) komputasi rekayasa FEM berbasis elemen tepi (Bab 17–18); matriks pemilihan gauge berdasarkan masalah (statis → Coulomb, radiasi/gelombang → Lorenz, arus eddy → temporal/A*, atom → multipol); jembatan konseptual menuju 4-potensial A^μ = (V/c, A) pada Buku 07 (Elektromagnetisme).</p>
  <h4>Definisi &amp; notasi</h4><p>A^μ = (V/c, A) adalah jembatan notasi singkat menuju potensial empat-vektor relativistik (dibahas penuh di Buku 07); tidak ada penurunan transformasi Lorentz atau tensor F^{μν} di sini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan aturan gauge praktis: (i) Coulomb: ∇·A = 0 (statis, kuantisasi energi transversal); (ii) Lorenz: ∇·A + (1/c²)∂_t V = 0 (gelombang terlambat, kausalitas eksplisit); (iii) Temporal/A*: V = 0 (arus eddy harmonik/FEM konduktor).</p>
  <h4>Contoh &amp; latihan</h4><p>Susun tabel keputusan untuk 4 masalah nyata: (a) kapasitor plat sejajar, (b) antena dipol 2,4 GHz, (c) pemanas induksi 50 kHz, dan (d) interferometri elektron mengelilingi solenoida nano. Pilih potensial/gauge paling efisien beserta justifikasi fisisnya. Latihan: rancang ringkasan 1 paragraf yang menghubungkan potensial terlambat Bab 12 dengan kebutuhan kovariansi ruang-waktu.</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan buku, penurunan relativitas khusus, transformasi Lorentz untuk (V, A), serta formulasi kovarian tensor F^{μν} sepenuhnya diserahkan kepada Buku 07 (Elektromagnetisme).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 03 dan menjadi pengantar konseptual langsung menuju Buku 07 dalam rumpun Elektrodinamika Klasik dan Relativistik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu gauge selalu unggul untuk segala situasi; keahlian elektrodinamika justru terletak pada memilih gauge yang paling menyederhanakan geometri, syarat batas, dan metode numerik masalah tersebut.</p>
  <p><strong>Sumber:</strong> Jackson, J. D. (2002). From Lorenz to Coulomb and other explicit gauge transformations. Am. J. Phys., 70(9), 917–928; Griffiths, D. J. (2024). Introduction to Electrodynamics (5th ed.), Cambridge University Press, Bab 10 &amp; Bab 12.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Aharonov, Y., &amp; Bohm, D. (1959). <em>Significance of Electromagnetic Potentials in the Quantum Theory</em>. Physical Review, 115(3), 485–491. https://link.aps.org/doi/10.1103/PhysRev.115.485</li>
  <li>Bíró, O., &amp; Preis, K. (1989). <em>On the use of the magnetic vector potential in the finite-element analysis of three-dimensional eddy currents</em>. IEEE Transactions on Magnetics, 25(4), 3145–3159. https://tugraz.elsevierpure.com/en/publications/on-the-use-of-the-magnetic-vector-potential-in-the-finite-element/</li>
  <li>Goldstein, H., Poole, C., &amp; Safko, J. (2002). <em>Classical Mechanics</em> (3rd ed.). Addison-Wesley.</li>
  <li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (5th ed.). Cambridge University Press. https://assets.cambridge.org/97810093/97759/frontmatter/9781009397759_frontmatter.pdf</li>
  <li>Jackson, J. D. (1999). <em>Classical Electrodynamics</em> (3rd ed.). John Wiley &amp; Sons.</li>
  <li>Jackson, J. D. (2002). <em>From Lorenz to Coulomb and other explicit gauge transformations</em>. American Journal of Physics, 70(9), 917–928. https://doi.org/10.1119/1.1491265 (arXiv:physics/0204034)</li>
  <li>Jackson, J. D., &amp; Okun, L. B. (2001). <em>Historical roots of gauge invariance</em>. Reviews of Modern Physics, 73(3), 663–680. https://doi.org/10.1103/RevModPhys.73.663 (arXiv:hep-ph/0012061)</li>
  <li>Jin, J.-M. (2014). <em>The Finite Element Method in Electromagnetics</em> (3rd ed.). Wiley-IEEE Press.</li>
  <li>Konopinski, E. J. (1978). <em>What the electromagnetic vector potential describes</em>. American Journal of Physics, 46(5), 499–502.</li>
  <li>Nédélec, J. C. (1980). <em>Mixed finite elements in R³</em>. Numerische Mathematik, 35, 315–341.</li>
  <li>Shockley, W., &amp; James, R. P. (1967). <em>'Try simplest cases' discovery of 'hidden momentum' forces on 'magnetic currents'</em>. Physical Review Letters, 18, 876–879.</li>
  <li>Tinkham, M. (2004). <em>Introduction to Superconductivity</em> (2nd ed.). Dover Publications.</li>
  <li>Tonomura, A., Osakabe, N., Matsuda, T., Kawasaki, T., Endo, J., Yano, S., &amp; Yamada, H. (1986). <em>Evidence for Aharonov-Bohm effect with magnetic field completely shielded from electron wave</em>. Physical Review Letters, 56(8), 792–795.</li>
  <li>Zangwill, A. (2013). <em>Modern Electrodynamics</em>. Cambridge University Press. https://faculty.kashanu.ac.ir/file/download/page/1604994434-modern-electrodynamics.pdf</li>
</ol>

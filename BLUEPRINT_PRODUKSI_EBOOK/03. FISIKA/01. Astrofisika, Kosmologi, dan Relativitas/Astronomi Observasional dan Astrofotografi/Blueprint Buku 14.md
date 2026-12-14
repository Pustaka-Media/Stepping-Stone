<h1>Radio dan Inframerah: Melampaui Cahaya Tampak</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Mengapa radio dan IR: penetrasi debu; jendela atmosfer; teleskop radio: antena, interferometri pengantar (ALMA, VLA); spektroskopi radio pengantar (21 cm); inframerah dirgantara dan es/debu panas; contoh objek yang tidak terlihat cahaya tampak. TIDAK membahas teori gelombang secara mendetail (milik cabang Elektromagnetisme), TIDAK membahas radio astronomi secara instrumental mendalam, TIDAK membahas sensor kamera optik CCD/CMOS (Buku 11), TIDAK membahas spektroskopi optik bintang (Buku 13), dan TIDAK membahas pengolahan data katalog survei skala besar (Buku 15).</p>

<details>
<summary><h2>Bab 1: Peta Jendela Elektromagnetik di Luar Cahaya Tampak</h2></summary>
<p><strong>Catatan:</strong> Gelombang radio dan inframerah membuka sisi alam semesta yang dingin, berdebu, dan berenergi non-termal yang tak pernah tertangkap mata maupun kamera optik biasa.</p>
<details>
<summary><h3>A. Mengapa Astronomi Membutuhkan Radio dan Inframerah</h3></summary>
<p><strong>Brief:</strong> Cahaya tampak hanya mencakup 380–750 nm; mayoritas gas dingin dan debu semesta memancar di luar pita ini.</p>
<h4>Tujuan</h4><p>Menjelaskan alasan fisis dan observasional perlunya gelombang radio dan inframerah melengkapi pengamatan optik.</p>
<h4>Poin bahasan</h4><p>Bintang panas memuncak di UV-optik, sedangkan awan molekul dingin (T ~ 10–100 K), cakram protoplanet, dan katai coklat memuncak di inframerah hingga submilimeter. Debu antarbintang kuat menyerap cahaya tampak, tetapi IR dan radio dapat menembusnya.</p>
<h4>Definisi &amp; notasi</h4><p>Pita IR: ~0,75 μm hingga 300 μm; Submilimeter: 0,3–1 mm; Radio: λ &gt; 1 mm (ν &lt; 300 GHz); λ = c / ν (ν &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Konversi frekuensi radio ν (GHz) ke panjang gelombang λ (mm): λ(mm) ≈ 299,792 / ν(GHz) (ν &gt; 0). 2) Energi foton E = h ν membedakan transisi elektron optik (~eV), rotasi molekul (~meV), dan spin-flip radio (~μeV).</p>
<h4>Contoh &amp; latihan</h4><p>Garis H I 21 cm memiliki ν = 1,4204 GHz. Panjang gelombangnya λ = 299,792 / 1,4204 = 211,06 mm (21,1 cm), dengan energi foton h ν ≈ 5,87 μeV; gas hidrogen dingin bersuhu ~50 K dapat memancarkannya. Latihan meniru: Hitung panjang gelombang λ (mm) untuk garis molekul CO(1-0) pada frekuensi ν = 115,27 GHz. Latihan mengubah: Mengapa gas hidrogen dingin 50 K tidak mampu memancarkan garis Balmer optik Hα?</p>
<h4>Batas Cakupan</h4><p>Pengantar kebutuhan astronomi radio dan inframerah, bukan penurunan persamaan Maxwell gelombang elektromagnetik (cabang Elektromagnetisme).</p>
<h4>Keterkaitan</h4><p>Pembuka Buku 14 sebelum sumber benda dingin dan non-termal pada Subbab B.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 1; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 1.</p>
</details>
<details>
<summary><h3>B. Spektrum Benda Dingin versus Proses Emisi Non-Termal</h3></summary>
<p><strong>Brief:</strong> Radio dan inframerah berasal dari radiasi termal benda dingin atau emisi non-termal partikel relativistik.</p>
<h4>Tujuan</h4><p>Membedakan kurva spektrum termal benda hitam (Planck) dan emisi non-termal (sinkrotron) pada rentang IR dan radio.</p>
<h4>Poin bahasan</h4><p>Debu antarbintang (10–300 K) dan katai coklat (&lt; 2.000 K) memancarkan radiasi termal yang puncaknya bergeser ke inframerah jauh sesuai hukum Wien. Elektron relativistik dalam medan magnet menghasilkan sinkrotron non-termal, dengan fluks yang naik ke frekuensi radio rendah.</p>
<h4>Definisi &amp; notasi</h4><p>Hukum Wien: λ<sub>maks</sub>(μm) ≈ 2.898 / T(K) (T &gt; 0); termal mengikuti Planck B<sub>ν</sub>(T); non-termal mengikuti S<sub>ν</sub> ∝ ν<sup>α</sup> dengan α &lt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Puncak termal: λ<sub>maks</sub> = 2.898 / T (T &gt; 0). 2) Fluks S<sub>ν</sub> yang turun saat frekuensi ν naik (α ≈ −0,7) menandakan sumber non-termal; S<sub>ν</sub> yang naik seperti ν<sup>2</sup> menandakan sumber termal optis tebal.</p>
<h4>Contoh &amp; latihan</h4><p>Awan debu pembentuk bintang pada T = 30 K berpuncak di λ<sub>maks</sub> = 2.898 / 30 = 96,6 μm (inframerah jauh), nyaris tak terlihat pada cahaya tampak 0,55 μm. Sisa supernova Cas A memiliki fluks radio 2.720 Jy di 1 GHz dan 540 Jy di 10 GHz (α ≈ −0,70), menandakan sinkrotron non-termal. Latihan meniru: Hitung λ<sub>maks</sub> (μm) untuk selubung debu hangat bersuhu T = 300 K. Latihan mengubah: Mengapa galaksi jauh berdebu sering tampak sangat terang di 100 μm namun sangat redup di panjang gelombang optik 0,5 μm?</p>
<h4>Batas Cakupan</h4><p>Pengantar identifikasi spektrum termal dan non-termal; rincian Bremsstrahlung dan sinkrotron dibahas di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menyiapkan klasifikasi sumber sebelum satuan fluks Jansky pada Subbab C.</p>
<p><strong>Sumber:</strong> Bernard F. Burke, Francis Graham-Smith &amp; Peter N. Wilkinson (2019), An Introduction to Radio Astronomy (ed. 4), Bab 2; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 1.</p>
</details>
<details>
<summary><h3>C. Satuan Fluks Radio Jansky (Jy) dan Kecerahan Permukaan</h3></summary>
<p><strong>Brief:</strong> Sinyal radio kosmis amat lemah, sehingga astronom memakai Jansky, setara sepuluh pangkat minus dua puluh enam watt.</p>
<h4>Tujuan</h4><p>Mengonversi kerapatan fluks spektral antara Jansky (Jy) dan SI serta membedakan fluks total dari kecerahan permukaan.</p>
<h4>Poin bahasan</h4><p>1 Jy = 10<sup>−26</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>. Sumber terang bernilai beberapa hingga ribuan Jy; galaksi jauh terdeteksi pada skala mJy atau μJy. Untuk sumber terpecahkan secara spasial, kecerahan spektral I<sub>ν</sub> dinyatakan dalam Jy/sr atau Jy/beam.</p>
<h4>Definisi &amp; notasi</h4><p>1 Jy = 10<sup>−26</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>; S<sub>ν</sub>: kerapatan fluks spektral; I<sub>ν</sub>: kecerahan permukaan spesifik (W·m<sup>−2</sup>·Hz<sup>−1</sup>·sr<sup>−1</sup>); ΔP = S<sub>ν</sub> · A<sub>eff</sub> · Δν: daya diterima.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Daya antena berluas efektif A<sub>eff</sub> dan lebar pita Δν: P = S<sub>ν</sub> · A<sub>eff</sub> · Δν (satu polarisasi: bagi 2 dari S<sub>ν</sub> total tak terpolarisasi). 2) Magnitudo AB inframerah: m<sub>AB</sub> = −2,5 log<sub>10</sub>(S<sub>ν</sub> / 3.631 Jy) (S<sub>ν</sub> &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Teleskop dengan A<sub>eff</sub> = 1.000 m<sup>2</sup> mengamati sumber tak terpolarisasi S<sub>ν</sub> = 10 Jy (10<sup>−25</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>) pada Δν = 50 MHz (5 × 10<sup>7</sup> Hz), satu polarisasi. Daya P = 0,5 × 10<sup>−25</sup> × 1.000 × 5 × 10<sup>7</sup> = 2,5 × 10<sup>−15</sup> W (2,5 femtowatt). Latihan meniru: Hitung daya P (dalam watt) untuk sumber 4 Jy tak terpolarisasi pada satu polarisasi dengan A<sub>eff</sub> = 500 m<sup>2</sup> dan Δν = 20 MHz. Latihan mengubah: Berapakah kerapatan fluks dalam mJy untuk objek inframerah bermagnitudo AB = 18,9?</p>
<h4>Batas Cakupan</h4><p>Membahas satuan fluks dan kecerahan observasional radio-IR, bukan kalibrasi fotometri optik CCD (Buku 11/13).</p>
<h4>Keterkaitan</h4><p>Dasar definisi suhu kecerahan (brightness temperature) pada Subbab D.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 2; Thomas L. Wilson, Kristen Rohlfs &amp; Susanne Hüttemeister (2013), Tools of Radio Astronomy (ed. 6), Bab 1.</p>
</details>
<details>
<summary><h3>D. Suhu Kecerahan (Brightness Temperature) di Limit Rayleigh-Jeans</h3></summary>
<p><strong>Brief:</strong> Di frekuensi radio, energi foton jauh di bawah energi termal sehingga intensitas berbanding lurus dengan suhu.</p>
<h4>Tujuan</h4><p>Menghitung suhu kecerahan T<sub>b</sub> dari kecerahan permukaan I<sub>ν</sub> dengan pendekatan Rayleigh-Jeans dan memaknainya pada sumber non-termal.</p>
<h4>Poin bahasan</h4><p>Untuk hν &lt;&lt; k<sub>B</sub>T, fungsi Planck menjadi I<sub>ν</sub> = 2 k<sub>B</sub> T<sub>b</sub> / λ<sup>2</sup>. T<sub>b</sub> ialah suhu benda hitam yang menghasilkan intensitas sama. Pada sumber termal optis tebal, T<sub>b</sub> sama dengan suhu fisis gas; pada sinkrotron atau maser dapat mencapai 10<sup>10</sup>–10<sup>12</sup> K.</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>b</sub> = (λ<sup>2</sup> · I<sub>ν</sub>) / (2 k<sub>B</sub>): suhu kecerahan (K); k<sub>B</sub> = 1,3806 × 10<sup>−23</sup> J/K; Rayleigh-Jeans: hν / (k<sub>B</sub>T) &lt;&lt; 1 (ν &gt; 0, T &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Syarat Rayleigh-Jeans: ν(GHz) &lt;&lt; 20,84 · T(K). 2) Dari S<sub>ν</sub> (Jy) dan sudut padat berkas Ω<sub>beam</sub> (sr), I<sub>ν</sub> = S<sub>ν</sub> / Ω<sub>beam</sub> (Ω<sub>beam</sub> &gt; 0). 3) T<sub>b</sub> = c<sup>2</sup> · I<sub>ν</sub> / (2 k<sub>B</sub> ν<sup>2</sup>) (ν &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada λ = 21 cm (ν = 1,42 GHz), sumber mengisi berkas Ω<sub>beam</sub> = 1,0 × 10<sup>−4</sup> sr dengan S<sub>ν</sub> = 20 Jy (2 × 10<sup>−25</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>). Intensitas I<sub>ν</sub> = 2 × 10<sup>−21</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>·sr<sup>−1</sup>, sehingga T<sub>b</sub> = (0,211)<sup>2</sup> × 2 × 10<sup>−21</sup> / (2 × 1,3806 × 10<sup>−23</sup>) ≈ 3,22 K. Latihan meniru: Hitung T<sub>b</sub> pada λ = 10 cm jika I<sub>ν</sub> = 5,52 × 10<sup>−21</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>·sr<sup>−1</sup>. Latihan mengubah: Mengapa pendekatan Rayleigh-Jeans tidak berlaku pada pengamatan awan debu 20 K di panjang gelombang inframerah 50 μm?</p>
<h4>Batas Cakupan</h4><p>Membahas suhu kecerahan dan limit Rayleigh-Jeans radio, bukan mekanika statistik kuantum penuh.</p>
<h4>Keterkaitan</h4><p>Menghubungkan fluks (Subbab C) dengan suhu antena T<sub>A</sub> pada Bab 4E.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 2; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 5.</p>
</details>
<details>
<summary><h3>E. Peta Cakupan Buku 14 dan Keterkaitan Lintas Panjang Gelombang</h3></summary>
<p><strong>Brief:</strong> Buku ini menjembatani pengamatan radio dan inframerah tanpa mengambil alih teori elektromagnetisme murni atau rekayasa instrumen optik.</p>
<h4>Tujuan</h4><p>Memetakan alur 18 bab Buku 14 serta batasnya terhadap buku lain dalam Astronomi Observasional dan cabang Elektromagnetisme.</p>
<h4>Poin bahasan</h4><p>Bab 1–3 membahas alasan fisis, jendela atmosfer, dan penetrasi debu; Bab 4–8 teleskop radio tunggal, penerima, serta interferometri (VLA, ALMA, VLBI); Bab 9–12 spektroskopi radio (H I 21 cm, molekul), emisi kontinu, dan pulsar; Bab 13–18 detektor dan observatorium inframerah ruang angkasa, objek tersembunyi debu, serta survei multi-panjang gelombang.</p>
<h4>Definisi &amp; notasi</h4><p>Astronomi multi-wavelength menggabungkan data radio, IR, optik, dan sinar-X untuk memahami fenomena astrofisika secara utuh.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan mekanisme emisi target (debu/es dingin → IR/submm; plasma/gas H I/jet → radio). 2) Cek jendela atmosfer (Bab 2) dan syarat resolusi sudut θ(") ≈ 206.265 · λ / D (D &gt; 0) untuk memilih instrumen serta buku rujukan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mengamati galaksi aktif berdebu pada z = 1,5: garis Hα (0,6563 μm) bergeser ke λ<sub>obs</sub> = 0,6563 × (1 + 1,5) = 1,641 μm (pita H IR dekat, tembus debu sedang; detail spektroskopi bintang induk di Buku 13), sementara jet radionya diamati di 1,4 GHz (λ = 0,214 m) dengan VLA B<sub>maks</sub> = 36,4 km beresolusi θ ≈ 206.265 × 0,214 / 36.400 = 1,21 detik busur (Bab 7), lalu statistiknya diolah di Buku 15. Latihan meniru: Hitung panjang gelombang teramati garis [O III] 0,5007 μm pada z = 3,0 dan resolusi VLA pada λ = 0,06 m (B<sub>maks</sub> = 11,1 km). Latihan mengubah: Mengapa mempelajari teknik pengamatan IR dan radio (Buku 14) perlu mendahului analisis katalog survei besar (Buku 15)?</p>
<h4>Batas Cakupan</h4><p>Ringkasan peta alur Buku 14 sesuai Batas Cakupan berkas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantarkan jendela atmosfer pada Bab 2.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 1; George H. Rieke (2021), Detection of Light (ed. 3), Bab 1.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Jendela Atmosfer dan Penyerapan Lintas Pita Radio-Inframerah</h2></summary>
<p><strong>Catatan:</strong> Atmosfer Bumi dan ionosfer hanya membuka celah transmisi sempit di inframerah dan radio, menentukan di mana teleskop darat dan antariksa harus ditempatkan.</p>
<details>
<summary><h3>A. Jendela Transmisi Atmosfer di Pita NIR, MIR, FIR, dan Submilimeter</h3></summary>
<p><strong>Brief:</strong> Atmosfer memblokir sebagian besar inframerah, menyisakan beberapa jendela pengamatan dari permukaan Bumi.</p>
<h4>Tujuan</h4><p>Mengenali pita transmisi NIR, MIR, FIR, dan submilimeter serta batas keberlakuannya.</p>
<h4>Poin bahasan</h4><p>NIR (1–2,5 μm) memiliki jendela J (1,25 μm), H (1,65 μm), dan K (2,2 μm). Pada MIR (3–25 μm), celah utama ialah L (3,5 μm), M (4,8 μm), N (10 μm), dan Q (20 μm). FIR (30–300 μm) hampir sepenuhnya buram, sehingga pengamatan perlu dilakukan dari pesawat atau satelit.</p>
<h4>Definisi &amp; notasi</h4><p>Transmisi atmosfer T(λ) = exp(−τ(λ) · X), dengan τ(λ) kedalaman optik zenit dan X airmass (X ≥ 1); jendela: rentang λ dengan T(λ) &gt; 50%.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung transmisi jalur miring T(λ, X) = exp(−τ<sub>0</sub>(λ) · X), dengan X ≈ sec(z<sub>zen</sub>) (syarat cos z<sub>zen</sub> &gt; 0). 2) Pilih jendela standar (J, H, K, L, M, N, Q) sesuai suhu objek.</p>
<h4>Contoh &amp; latihan</h4><p>Di situs pegunungan kering, τ<sub>0</sub> pada K (2,2 μm) = 0,06. Pada airmass X = 1,5, T = exp(−0,06 × 1,5) = exp(−0,09) ≈ 0,914 (91,4% cahaya lolos). Di luar jendela, pada 2,7 μm, τ<sub>0</sub> &gt; 5 sehingga T &lt; 0,007 (buram). Latihan meniru: Hitung transmisi atmosfer pada airmass X = 2,0 bila τ<sub>0</sub> = 0,12 di jendela L. Latihan mengubah: Mengapa pengamatan di pita inframerah jauh 100 μm hampir mustahil dilakukan dari permukaan laut?</p>
<h4>Batas Cakupan</h4><p>Membahas jendela transmisi untuk merencanakan observasi, bukan meteorologi atmosfer Bumi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan molekul penyerap H₂O, CO₂, dan O₃ pada Subbab B.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 2; Frederick R. Chromey (2016), To Measure the Sky (ed. 2), Bab 1.</p>
</details>
<details>
<summary><h3>B. Penyerapan Uap Air (H2O), CO2, dan Ozon pada Pita Inframerah</h3></summary>
<p><strong>Brief:</strong> Getaran dan rotasi molekul triatomik atmosfer menghasilkan serapan inframerah tebal di antara jendela.</p>
<h4>Tujuan</h4><p>Memetakan molekul penyebab keburaman inframerah dan memahami parameter Precipitable Water Vapor (PWV).</p>
<h4>Poin bahasan</h4><p>Uap air (H₂O), penyerap terkuat dan paling bervariasi, memblokir celah J-H-K (1,4 dan 1,9 μm), pita 5–8 μm, serta hampir seluruh 30–300 μm. CO₂ menyerap kuat pada 2,7 μm, 4,3 μm, dan 15 μm; O₃ pada 9,6 μm, di tengah jendela N.</p>
<h4>Definisi &amp; notasi</h4><p>PWV (Precipitable Water Vapor) ialah ketebalan kolom uap air jika dikondensasikan seluruhnya menjadi air cair (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur PWV (situs baik &lt; 2 mm; Atacama &lt; 1 mm; permukaan laut 15–40 mm). 2) Gunakan τ<sub>H2O</sub> ∝ PWV · X untuk menilai jendela submilimeter dan MIR (pita M, Q).</p>
<h4>Contoh &amp; latihan</h4><p>Di permukaan laut, PWV = 25 mm dan τ<sub>H2O</sub> = 3,5 pada 350 μm (submilimeter), sehingga T = exp(−3,5) ≈ 0,03 (3%). Di Chajnantor, PWV = 0,5 mm (50× lebih kering) menurunkan kedalaman optik menjadi τ<sub>H2O</sub> = 3,5 / 50 = 0,07 dan menaikkan transmisi menjadi exp(−0,07) ≈ 93,2%. Latihan meniru: Jika PWV turun dari 4,0 mm menjadi 1,0 mm, berapakah transmisi baru bila pada PWV = 4,0 mm nilai τ<sub>H2O</sub> = 0,80? Latihan mengubah: Mengapa pita serapan O₃ di 9,6 μm tetap mengganggu meskipun teleskop ditempatkan di puncak gunung tinggi dengan PWV sangat rendah?</p>
<h4>Batas Cakupan</h4><p>Membahas dampak molekul atmosfer pada astronomi IR, bukan pemodelan iklim Bumi.</p>
<h4>Keterkaitan</h4><p>Menjelaskan celah jendela pada Subbab A dan mengantar perbandingan situs di Subbab E.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 2; Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 5.</p>
</details>
<details>
<summary><h3>C. Batas Frekuensi Rendah Ionosfer (Cutoff Plasma ~10–30 MHz)</h3></summary>
<p><strong>Brief:</strong> Ionosfer bermuatan listrik memantulkan gelombang radio berfrekuensi rendah kembali ke ruang angkasa.</p>
<h4>Tujuan</h4><p>Menghitung frekuensi potong plasma ν<sub>p</sub> dan menjelaskan dispersi serta sintilasi ionosfer pada frekuensi rendah.</p>
<h4>Poin bahasan</h4><p>Elektron bebas pada ketinggian ~100–400 km memiliki frekuensi plasma alami ν<sub>p</sub> ≈ 9 · √n<sub>e</sub> (Hz, n<sub>e</sub> dalam m<sup>−3</sup>). Gelombang kosmis dengan ν &lt; ν<sub>p</sub> dipantulkan ionosfer. Di atas ν<sub>p</sub>, misalnya 30–300 MHz pada LOFAR/MWA, ketakseragaman ionosfer tetap memicu pergeseran fase cepat dan sintilasi.</p>
<h4>Definisi &amp; notasi</h4><p>ν<sub>p</sub> ≈ 8,98 × 10<sup>−3</sup> √n<sub>e</sub>(cm<sup>−3</sup>) MHz ialah frekuensi plasma (n<sub>e</sub> &gt; 0); indeks bias n = √(1 − (ν<sub>p</sub>/ν)<sup>2</sup>) untuk ν &gt; ν<sub>p</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil kerapatan elektron puncak lapisan F, n<sub>e</sub> (umumnya 10<sup>5</sup>–10<sup>6</sup> cm<sup>−3</sup>, lebih rendah malam hari). 2) Hitung ν<sub>p</sub>(MHz) ≈ 8,98 × 10<sup>−3</sup> √n<sub>e</sub>(cm<sup>−3</sup>). 3) Pastikan ν &gt; ν<sub>p</sub> · sec(z<sub>zen</sub>) (cos z<sub>zen</sub> &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Siang hari aktif, n<sub>e</sub> lapisan F = 1,2 × 10<sup>6</sup> cm<sup>−3</sup>, sehingga ν<sub>p</sub> ≈ 8,98 × 10<sup>−3</sup> × √(1,2 × 10<sup>6</sup>) ≈ 9,84 MHz (λ ≈ 30,5 m). Malam hari, n<sub>e</sub> turun menjadi 2,5 × 10<sup>5</sup> cm<sup>−3</sup> dan batas potong menjadi 4,49 MHz, sehingga pengamatan radio panjang lebih leluasa. Latihan meniru: Hitung frekuensi plasma ν<sub>p</sub> jika kerapatan elektron puncak ionosfer tercatat n<sub>e</sub> = 4,0 × 10<sup>5</sup> cm<sup>−3</sup>. Latihan mengubah: Mengapa pengamatan radio pada λ = 100 m (3 MHz) hanya dapat dilakukan dari satelit di luar ionosfer Bumi?</p>
<h4>Batas Cakupan</h4><p>Membahas batas transmisi ionosfer bagi astronomi radio, bukan propagasi komunikasi radio terestrial.</p>
<h4>Keterkaitan</h4><p>Menentukan batas bawah jendela radio sebelum batas atas frekuensi tinggi pada Subbab D.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 1 &amp; Lampiran D; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 4.</p>
</details>
<details>
<summary><h3>D. Batas Frekuensi Tinggi Radio: O2 (60 &amp; 118 GHz) dan H2O (22 &amp; 183 GHz)</h3></summary>
<p><strong>Brief:</strong> Pada frekuensi tinggi radio hingga milimeter dan submilimeter, O₂ dan uap air kembali membatasi transmisi atmosfer.</p>
<h4>Tujuan</h4><p>Mengenali serapan troposfer H₂O dan O₂ yang membatasi pengamatan radio sentimeter hingga submilimeter.</p>
<h4>Poin bahasan</h4><p>Atmosfer hampir transparan pada 30 MHz hingga ~15 GHz, bahkan saat berawan. Serapan lemah H₂O muncul pada 22,2 GHz; serapan tebal O₂ pada 60 GHz dan 118,75 GHz, serta H₂O pada 183,3 GHz dan 325 GHz. Jendela milimeter/submilimeter tersisa di 35, 90, 230, 345, dan 850 GHz.</p>
<h4>Definisi &amp; notasi</h4><p>Jendela milimeter/submilimeter ialah pita transmisi antara garis O₂ dan H₂O, seperti 3 mm (~84–116 GHz) dan 1,3 mm (~211–275 GHz); T<sub>atm</sub> ialah suhu kecerahan emisi troposfer.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi ν<sub>obs</sub> (GHz). 2) Dekat 60, 118,8, atau 183,3 GHz, tandai pita buram dari darat. 3) Pada 230–850 GHz, periksa T<sub>sky</sub> ≈ T<sub>atm</sub> · (1 − exp(−τ<sub>0</sub> X)) (cos z<sub>zen</sub> &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Di ALMA, pita 230 GHz dengan PWV = 0,8 mm (τ<sub>0</sub> = 0,04), T<sub>atm</sub> = 270 K, dan airmass X = 1,2 menghasilkan T<sub>sky</sub> = 270 × (1 − exp(−0,048)) ≈ 12,7 K. Dekat garis H₂O 183,3 GHz, τ<sub>0</sub> = 4,0 membuat T<sub>sky</sub> mendekati 268 K dan menenggelamkan sinyal kosmis. Latihan meniru: Hitung T<sub>sky</sub> jika T<sub>atm</sub> = 260 K, τ<sub>0</sub> = 0,10, dan X = 1,5. Latihan mengubah: Mengapa teleskop radio 1,4 GHz bisa mengamati di siang hari dan cuaca mendung, sedangkan ALMA 345 GHz sangat peka terhadap awan tipis?</p>
<h4>Batas Cakupan</h4><p>Membahas batas frekuensi tinggi jendela radio dan emisi troposfer bagi pengamatan milimeter/submilimeter.</p>
<h4>Keterkaitan</h4><p>Melengkapi batas bawah ionosfer pada Subbab C dan mendasari pemilihan situs di Subbab E.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 2; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 4.</p>
</details>
<details>
<summary><h3>E. Pemilihan Situs Kering-Tinggi versus Observatorium Antariksa</h3></summary>
<p><strong>Brief:</strong> Gurun setinggi 5.000 meter menekan uap air, tetapi hanya antariksa membuka seluruh spektrum inframerah.</p>
<h4>Tujuan</h4><p>Membandingkan situs darat terbaik dengan observatorium terbang dan antariksa berdasarkan jendela transmisi.</p>
<h4>Poin bahasan</h4><p>Teleskop radio sentimeter (VLA, Effelsberg, FAST) mengutamakan lembah tenang bebas RFI. Observatorium submilimeter dan NIR/MIR darat mengejar atmosfer tipis serta PWV rendah: ALMA 5.058 m, Mauna Kea 4.205 m, Kutub Selatan 2.835 m. Pita 30–300 μm memerlukan wahana terbang (SOFIA) atau antariksa (Spitzer, Herschel, JWST).</p>
<h4>Definisi &amp; notasi</h4><p>H<sub>H2O</sub> ≈ 2 km ialah ketinggian skala saat PWV turun faktor e; situs kering-tinggi berada pada &gt; 4.000 m dengan PWV &lt; 1–2 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Taksir PWV(h) ≈ PWV(0) · exp(−h / H<sub>H2O</sub>), dengan h (km) dan H<sub>H2O</sub> ≈ 2 km. 2) Cocokkan pita: radio cm → lembah bebas RFI; submm/NIR → gunung tinggi kering; FIR 30–300 μm → ruang angkasa.</p>
<h4>Contoh &amp; latihan</h4><p>Jika PWV pada h = 0 km adalah 20 mm dan H<sub>H2O</sub> = 2,0 km, pada Chajnantor (h = 5,0 km) PWV menjadi 20 × exp(−5,0 / 2,0) = 20 × exp(−2,5) ≈ 1,64 mm, turun lebih dari 12 kali lipat. Ini membuka jendela submilimeter 345 GHz dan 650 GHz. Latihan meniru: Hitung perkiraan PWV di puncak Mauna Kea (h = 4,2 km) bila PWV di permukaan laut 22 mm dan H<sub>H2O</sub> = 2,0 km. Latihan mengubah: Mengapa teleskop radio 150 MHz tidak perlu dibangun di puncak gunung setinggi 5.000 m seperti ALMA?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip pemilihan situs observatorium radio dan inframerah, bukan logistik pembangunan teleskop.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar mekanisme penetrasi debu antarbintang pada Bab 3.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 2; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Debu Antarbintang: Hamburan, Ekstingsi, dan Penetrasi Inframerah-Radio</h2></summary>
<p><strong>Catatan:</strong> Butiran debu berukuran submikron menghalangi cahaya tampak secara drastis, tetapi justru menjadi transparan di inframerah-radio dan memancarkan kembali energi yang diserapnya.</p>
<details>
<summary><h3>A. Ketergantungan Panjang Gelombang Ekstingsi Debu A(λ)</h3></summary>
<p><strong>Brief:</strong> Efisiensi debu menghamburkan dan menyerap cahaya turun tajam saat panjang gelombang jauh melebihi ukuran butir.</p>
<h4>Tujuan</h4><p>Menjelaskan hubungan ukuran butir debu dengan penampang ekstingsi A(λ), dari UV hingga inframerah dan radio.</p>
<h4>Poin bahasan</h4><p>Butiran debu antarbintang, umumnya silikat dan grafit, berjari-jari a ~ 0,01–0,25 μm. Saat λ ~ a (UV dan optik), hamburan Mie dan serapan efisien. Saat λ &gt;&gt; a (inframerah tengah dan radio), gelombang kurang terhambur dan A(λ) turun mengikuti λ<sup>−β</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>A(λ): ekstingsi total (magnitudo) pada λ; τ<sub>d</sub>(λ) = A(λ) / 1,086: kedalaman optik; a: jejari butiran debu (μm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Rasio ukuran x = 2π a / λ (λ &gt; 0). 2) Rezim Rayleigh (λ &gt;&gt; a): penampang hamburan ∝ λ<sup>−4</sup>, serapan ∝ λ<sup>−1</sup> hingga λ<sup>−2</sup>. 3) Faktor peredupan fluks: F<sub>obs</sub> / F<sub>0</sub> = 10<sup>−0,4 A(λ)</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A<sub>V</sub> = 10 mag (0,55 μm), fluks tampak yang lolos 10<sup>−0,4 × 10</sup> = 10<sup>−4</sup> (0,01%). Di pita K (2,2 μm), A<sub>K</sub> ≈ 0,11 × A<sub>V</sub> = 1,1 mag, sehingga fluks lolos 10<sup>−0,4 × 1,1</sup> ≈ 0,363 (36,3%, atau 3.630× lebih terang). Latihan meniru: Jika A<sub>V</sub> = 15 mag dan A<sub>K</sub> = 0,11 A<sub>V</sub>, hitung persentase fluks yang lolos pada pita V dan pita K. Latihan mengubah: Mengapa hamburan cahaya oleh debu antarbintang membuat bintang latar tampak lebih merah daripada warna aslinya?</p>
<h4>Batas Cakupan</h4><p>Membahas hukum ekstingsi debu secara observasional, bukan kimia sintesis butiran debu di selubung bintang AGB.</p>
<h4>Keterkaitan</h4><p>Menjelaskan dasar fisis daya tembus inframerah dan radio pada Subbab B.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 21; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 5.</p>
</details>
<details>
<summary><h3>B. Mengapa Gelombang Inframerah dan Radio Menembus Awan Debu Tebal</h3></summary>
<p><strong>Brief:</strong> Inframerah tengah dan radio membuka jendela pengamatan pada inti awan gelap dan pusat galaksi yang pekat secara optik.</p>
<h4>Tujuan</h4><p>Membandingkan kedalaman optik debu pada pita optik, inframerah dekat, inframerah jauh, dan radio untuk memilih pita tembus optimal.</p>
<h4>Poin bahasan</h4><p>Di pusat Bima Sakti atau inti awan molekul rapat (A<sub>V</sub> ~ 30–100 mag), foton optik terserap dalam jarak fraksi parsek. Inframerah dekat (2,2 μm) mulai menembus A<sub>V</sub> ~ 30 mag; pada inframerah jauh (100 μm) dan radio milimeter (1,3 mm), τ<sub>d</sub> &lt;&lt; 1 sehingga pengamatan dapat menembus seluruh galaksi tanpa halangan.</p>
<h4>Definisi &amp; notasi</h4><p>A<sub>λ</sub> / A<sub>V</sub>: ekstingsi relatif terhadap pita V (0,55 μm); optis tipis: τ<sub>d</sub>(λ) &lt;&lt; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Estimasi A<sub>λ</sub> dari A<sub>V</sub>: A<sub>J</sub> ≈ 0,28 A<sub>V</sub>, A<sub>H</sub> ≈ 0,18 A<sub>V</sub>, A<sub>K</sub> ≈ 0,11 A<sub>V</sub>, A<sub>3,6μm</sub> ≈ 0,06 A<sub>V</sub>. 2) τ<sub>d</sub>(λ) = A(λ) / 1,086. 3) Pilih pita dengan τ<sub>d</sub>(λ) ≤ 1 untuk melihat isi awan atau objek di baliknya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk gugus bintang dalam awan dengan A<sub>V</sub> = 50 mag, pita V memiliki τ<sub>V</sub> = 50 / 1,086 ≈ 46,0 (sangat buram). Di K (2,2 μm), A<sub>K</sub> ≈ 0,11 × 50 = 5,5 mag dan τ<sub>K</sub> ≈ 5,06 (masih redup 158×). Pada 4,5 μm (Spitzer/JWST), A<sub>4,5</sub> ≈ 0,05 × 50 = 2,5 mag (10% lolos); di radio 1,3 mm (ALMA), τ<sub>d</sub> &lt; 0,01 sehingga 99% foton lolos langsung. Latihan meniru: Hitung τ<sub>K</sub> dan τ<sub>J</sub> untuk awan dengan A<sub>V</sub> = 20 mag. Latihan mengubah: Pada situasi apakah kita tetap memilih inframerah dekat (pita K) dibanding radio milimeter untuk memotret bintang di balik awan debu?</p>
<h4>Batas Cakupan</h4><p>Membandingkan daya tembus berbagai panjang gelombang terhadap debu antarbintang.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar bagi kurva pemerahan Cardelli pada Subbab C dan studi kasus Sgr A* di Bab 16C.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 21; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 5.</p>
</details>
<details>
<summary><h3>C. Efek Pemerahan dan Hukum Ekstingsi Cardelli-Clayton-Mathis</h3></summary>
<p><strong>Brief:</strong> Koreksi ekstingsi inframerah dekat memerlukan pemahaman R<sub>V</sub> dan variasi kurva antarlingkungan.</p>
<h4>Tujuan</h4><p>Menggunakan ekses warna E(J − K) dan hukum ekstingsi untuk memulihkan fluks intrinsik objek di balik debu.</p>
<h4>Poin bahasan</h4><p>Kurva ekstingsi UV-optik bergantung pada R<sub>V</sub> = A<sub>V</sub> / E(B − V), rata-rata 3,1 di medium difus hingga 5,5 di awan molekul rapat akibat koagulasi butir. Di inframerah dekat (1,2–3,5 μm), kurva lebih seragam, A(λ) ∝ λ<sup>−1,7</sup>, sehingga kecerahan sejati bintang lebih mudah dipulihkan.</p>
<h4>Definisi &amp; notasi</h4><p>E(J − K) = (J − K)<sub>obs</sub> − (J − K)<sub>0</sub>: ekses warna (mag); R<sub>V</sub> = A<sub>V</sub> / E(B − V), dengan E(B − V) ≠ 0: parameter kemiringan ekstingsi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) E(J − K) = warna teramati dikurangi warna intrinsik sesuai tipe spektral. 2) A<sub>K</sub> ≈ 0,67 · E(J − K), berdasarkan A<sub>J</sub>/A<sub>K</sub> ≈ 2,50. 3) Pulihkan magnitudo intrinsik: K<sub>0</sub> = K<sub>obs</sub> − A<sub>K</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Bintang raksasa K0 memiliki (J − K)<sub>0</sub> = 0,62 mag, J<sub>obs</sub> = 14,82 dan K<sub>obs</sub> = 11,20, sehingga (J − K)<sub>obs</sub> = 3,62 mag. E(J − K) = 3,62 − 0,62 = 3,00 mag. Maka A<sub>K</sub> ≈ 0,67 × 3,00 = 2,01 mag (setara A<sub>V</sub> ≈ 18 mag), dan K<sub>0</sub> = 11,20 − 2,01 = 9,19 mag. Latihan meniru: Jika bintang lain teramati dengan E(J − K) = 1,50 mag dan K<sub>obs</sub> = 10,80 mag, hitung A<sub>K</sub> dan K<sub>0</sub>. Latihan mengubah: Mengapa hukum ekstingsi inframerah dekat dianggap lebih universal daripada kurva ekstingsi di pita UV?</p>
<h4>Batas Cakupan</h4><p>Membahas koreksi ekstingsi dan pemerahan di inframerah dekat untuk memulihkan kecerahan.</p>
<h4>Keterkaitan</h4><p>Melanjutkan A(λ) pada Subbab A–B sebelum emisi termal debu dibahas di Subbab D.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 21; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 5.</p>
</details>
<details>
<summary><h3>D. Emisi Termal Debu Hangat dan Dingin (Modified Blackbody)</h3></summary>
<p><strong>Brief:</strong> Debu menyerap energi UV bintang lalu memancarkannya kembali sebagai inframerah jauh dan submilimeter.</p>
<h4>Tujuan</h4><p>Memodelkan modified blackbody untuk menaksir suhu T<sub>d</sub> dan massa debu.</p>
<h4>Poin bahasan</h4><p>Awan debu umumnya optis tipis di inframerah jauh dan submilimeter (τ<sub>ν</sub> &lt;&lt; 1). Efisiensi emisivitas κ<sub>ν</sub> turun pada panjang gelombang panjang, κ<sub>ν</sub> ∝ ν<sup>β</sup>, dengan β ≈ 1,5–2,0. Karena itu spektrum bukan Planck murni, melainkan modified blackbody: S<sub>ν</sub> ∝ ν<sup>β</sup> B<sub>ν</sub>(T<sub>d</sub>).</p>
<h4>Definisi &amp; notasi</h4><p>β: indeks emisivitas debu (umumnya 1,5–2,0); κ<sub>ν</sub> = κ<sub>0</sub> (ν / ν<sub>0</sub>)<sup>β</sup>: opasitas massa (cm<sup>2</sup>/g); M<sub>d</sub>: massa total debu.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Optis tipis: S<sub>ν</sub> = (M<sub>d</sub> · κ<sub>ν</sub> · B<sub>ν</sub>(T<sub>d</sub>)) / D<sup>2</sup>, dengan D &gt; 0. 2) Ekor Rayleigh-Jeans (λ &gt;&gt; hc/(k<sub>B</sub>T<sub>d</sub>)): kemiringan log S<sub>ν</sub> terhadap log ν adalah 2 + β. 3) Rasio fluks dua pita FIR, misalnya 160 μm / 350 μm, membatasi T<sub>d</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk awan dengan T<sub>d</sub> = 20 K dan β = 1,8, fluks diukur pada λ<sub>1</sub> = 850 μm (353 GHz) dan λ<sub>2</sub> = 450 μm (667 GHz). Pada limit Rayleigh-Jeans, rasio fluks mendekati (667/353)<sup>2+1,8</sup> = (1,89)<sup>3,8</sup> ≈ 11,2, sedikit lebih rendah setelah koreksi Planck penuh; ini memungkinkan penentuan β dan M<sub>d</sub>. Latihan meniru: Jika β = 2,0 pada ekor Rayleigh-Jeans, berapa faktor kenaikan fluks S<sub>ν</sub> saat frekuensi digandakan 2×? Latihan mengubah: Mengapa dua pengamatan hanya di wilayah Rayleigh-Jeans (850 μm dan 1,3 mm) sulit memisahkan suhu T<sub>d</sub> dari indeks β tanpa data di dekat puncak 100–250 μm?</p>
<h4>Batas Cakupan</h4><p>Membahas model observasional modified blackbody untuk menaksir suhu dan massa debu dari data FIR-submm.</p>
<h4>Keterkaitan</h4><p>Menghubungkan penyerapan debu (Subbab A–C) dengan emisi molekul PAH pada Subbab E.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 24; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 5.</p>
</details>
<details>
<summary><h3>E. Pita Emisi PAH (Polycyclic Aromatic Hydrocarbons) di 3,3–12,7 μm</h3></summary>
<p><strong>Brief:</strong> Butiran debu terkecil menyerap satu foton UV, lalu memancarkan rangkaian pita inframerah tengah yang tajam.</p>
<h4>Tujuan</h4><p>Mengidentifikasi pita PAH utama (3,3; 6,2; 7,7; 8,6; 11,3; 12,7 μm) sebagai pelacak pembentukan bintang masif.</p>
<h4>Poin bahasan</h4><p>PAH tersusun dari puluhan hingga ratusan atom karbon dalam cincin benzena. Kapasitas panasnya kecil, sehingga satu foton UV dari bintang muda O/B memanaskan molekul hingga ~1.000 K (stochastic heating). Pendinginan vibrasional menghasilkan pita emisi khas 3,3; 6,2; 7,7; 8,6; 11,3; dan 12,7 μm, yang mendominasi spektrum galaksi aktif membentuk bintang.</p>
<h4>Definisi &amp; notasi</h4><p>PAH: Polycyclic Aromatic Hydrocarbons; stochastic heating: pemanasan non-kesetimbangan oleh satu foton pada partikel nanometer; PDR: Photodissociation Region.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi pita MIR: 3,3 μm (regangan C-H); 6,2 dan 7,7 μm (getaran cincin C-C); 11,3 μm (lenturan C-H luar bidang). 2) Bandingkan pita terionisasi (6,2/7,7 μm) dengan pita netral (11,3 μm) untuk menilai medan UV lokal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada daerah PDR terang, spektrograf MIR mengukur intensitas pita PAH I(7,7 μm) = 1,90 × 10<sup>−12</sup> W/m<sup>2</sup> dan I(11,3 μm) = 5,0 × 10<sup>−13</sup> W/m<sup>2</sup>, memberi rasio I(7,7)/I(11,3) = 1,90 × 10<sup>−12</sup> / (5,0 × 10<sup>−13</sup>) = 3,80 (menandakan dominasi PAH terionisasi). Jika molekul PAH berjumlah N<sub>atom</sub> = 60 menyerap satu foton UV 9,3 eV, suhunya melonjak sesaat sebesar ΔT ≈ 9,3 / (3 × 60 × 8,617 × 10<sup>−5</sup>) = 600 K. Latihan meniru: Hitung rasio I(7,7)/I(11,3) jika terukur I(7,7) = 1,4 × 10<sup>−12</sup> W/m<sup>2</sup> dan I(11,3) = 7,0 × 10<sup>−13</sup> W/m<sup>2</sup>. Latihan mengubah: Mengapa pita emisi PAH sering menghilang di bagian paling dalam inti daerah H II yang terionisasi penuh?</p>
<h4>Batas Cakupan</h4><p>Membahas identifikasi observasional pita PAH di inframerah tengah, bukan kimia kuantum orbital π aromatik.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 tentang debu dan mengantar ke antena parabola tunggal sebagai perangkat utama astronomi radio pada Bab 4.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 24; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 1 &amp; Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Antena Parabola Tunggal dan Prinsip Dasar Teleskop Radio</h2></summary>
<p><strong>Catatan:</strong> Berbeda dengan lensa dan cermin optik, teleskop radio memakai reflektor logam raksasa yang mengumpulkan gelombang panjang dan memfokuskannya ke corong umpan.</p>
<details>
<summary><h3>A. Geometri Parabola Tunggal (Prime Focus versus Cassegrain)</h3></summary>
<p><strong>Brief:</strong> Gelombang radio dipantulkan permukaan parabola menuju fokus, tempat horn umpan dan penerima elektronik dingin.</p>
<h4>Tujuan</h4><p>Membandingkan fokus utama (prime focus) dan fokus sekunder (Cassegrain/Gregorian) pada antena parabola tunggal.</p>
<h4>Poin bahasan</h4><p>Reflektor parabola memantulkan gelombang sejajar sumbu ke fokus. Prime focus menempatkan penerima di depan cermin utama, tetapi perawatan sulit dan rentan spillover dari tanah. Cassegrain memakai sub-reflektor hiperbolik untuk memantulkan sinyal ke puncak cermin utama, sehingga penerima berat berpendingin kriogenik lebih mudah dipasang.</p>
<h4>Definisi &amp; notasi</h4><p>Prime focus: fokus di depan reflektor utama; Cassegrain: fokus melalui sub-reflektor hiperbolik ke belakang piringan; f/D: rasio panjang fokus terhadap diameter.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan jarak fokus f dari persamaan parabola z = r<sup>2</sup> / (4 f) (syarat f &gt; 0). 2) Evaluasi f/D (umumnya 0,3–0,5 untuk pencahayaan feed efisien pada prime focus) dan pilih konfigurasi feed untuk meminimalkan halangan (aperture blockage).</p>
<h4>Contoh &amp; latihan</h4><p>Piringan radio berdiameter D = 64 m (seperti Parkes) dengan f/D = 0,41 memiliki fokus utama f = 0,41 × 64 = 26,24 m. Di tepi piringan (r = 32 m), kedalaman mangkuknya z = 32<sup>2</sup> / (4 × 26,24) = 1.024 / 104,96 ≈ 9,76 m. Latihan meniru: Hitung kedalaman mangkuk z di tepi parabola berdiameter D = 30 m dengan f/D = 0,40. Latihan mengubah: Apa keuntungan utama konfigurasi off-axis (seperti Green Bank Telescope 100 m) dibanding fokus simetris?</p>
<h4>Batas Cakupan</h4><p>Membahas geometri optik reflektor teleskop radio piringan tunggal, bukan struktur baja mekanik.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar geometri piringan tunggal sebelum perhitungan batas difraksi sudut pada Subbab B.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 8.</p>
</details>
<details>
<summary><h3>B. Resolusi Sudut Difraksi Radio dan Perbandingan dengan Optik</h3></summary>
<p><strong>Brief:</strong> Panjang gelombang radio puluhan ribu kali lebih besar daripada cahaya tampak, sehingga teleskop radio tunggal perlu jauh lebih besar untuk menyamai ketajaman optik.</p>
<h4>Tujuan</h4><p>Menghitung batas resolusi sudut difraksi θ ≈ 1,22 λ/D pada teleskop radio tunggal dan membandingkannya dengan teleskop optik.</p>
<h4>Poin bahasan</h4><p>Difraksi apertur membatasi semua teleskop: θ<sub>HPBW</sub> ≈ 1,02–1,22 λ/D (radian), bergantung pada taper tepi. Pada λ = 550 nm, teleskop optik 20 cm mencapai ~0,69 detik busur. Pada λ = 21 cm, piringan 100 m hanya mencapai ~9 menit busur, hampir seribu kali lebih buram daripada teleskop optik kecil.</p>
<h4>Definisi &amp; notasi</h4><p>θ<sub>HPBW</sub>: lebar sudut setengah daya maksimum (FWHM) berkas; λ: panjang gelombang (m); D: diameter apertur (m).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung θ ≈ 1,22 λ / D (radian; iluminasi seragam) atau ~1,15 λ / D (taper Gaussian standar; syarat D &gt; 0). 2) Konversi: θ(") = θ(rad) × 206.265; θ(') = θ(") / 60.</p>
<h4>Contoh &amp; latihan</h4><p>Teleskop Effelsberg berdiameter D = 100 m mengamati garis H I 21 cm (λ = 0,211 m) dengan faktor iluminasi 1,15. Lebar berkasnya θ<sub>HPBW</sub> = 1,15 × 0,211 / 100 = 2,427 × 10<sup>−3</sup> rad, atau 2,427 × 10<sup>−3</sup> × 206.265 ≈ 500,5" ≈ 8,34 menit busur. Menyamai resolusi 1" pada λ = 21 cm memerlukan piringan D ≈ 50 km, mustahil dibangun. Latihan meniru: Hitung θ<sub>HPBW</sub> (dalam detik busur) untuk teleskop ALMA tunggal berdiameter D = 12 m di λ = 1,3 mm (0,0013 m) memakai faktor 1,15. Latihan mengubah: Mengapa keterbatasan resolusi piringan tunggal mendorong lahirnya interferometri radio?</p>
<h4>Batas Cakupan</h4><p>Membahas batas resolusi difraksi piringan tunggal sebagai motivasi interferometri.</p>
<h4>Keterkaitan</h4><p>Menghubungkan geometri piringan (Subbab A) dengan interferometri (Bab 6) dan luas efektif (Subbab C).</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 6.</p>
</details>
<details>
<summary><h3>C. Luas Efektif (A_eff), Efisiensi Apertur, dan Persamaan Ruze</h3></summary>
<p><strong>Brief:</strong> Tidak seluruh luas piringan menangkap sinyal; ketidakrataan akibat angin dan gravitasi menurunkan efisiensi pada frekuensi tinggi.</p>
<h4>Tujuan</h4><p>Menghitung A<sub>eff</sub> dari efisiensi apertur η<sub>A</sub> dan menaksir batas frekuensi antena dengan persamaan Ruze.</p>
<h4>Poin bahasan</h4><p>Luas efektif A<sub>eff</sub> = η<sub>A</sub> · A<sub>geom</sub> lebih kecil daripada luas geometris π(D/2)<sup>2</sup> akibat taper iluminasi, penyangga feed, dan cacat reflektor. Persamaan Ruze menunjukkan simpangan permukaan RMS σ menurunkan efisiensi eksponensial saat mendekati λ/16; teleskop milimeter memerlukan panel berpresisi mikrometer.</p>
<h4>Definisi &amp; notasi</h4><p>A<sub>eff</sub> = η<sub>A</sub> · π (D/2)<sup>2</sup>: luas efektif (m<sup>2</sup>); η<sub>A</sub>: efisiensi apertur (umumnya 0,5–0,7); σ: simpangan permukaan RMS reflektor (m).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Faktor rugi Ruze: η<sub>surf</sub> = exp[−(4π σ / λ)<sup>2</sup>] (syarat λ &gt; 0). 2) Batas praktis: λ<sub>min</sub> ≈ 16 σ (η<sub>surf</sub> ≈ 0,54) atau 20 σ. 3) A<sub>eff</sub> = η<sub>0</sub> · η<sub>surf</sub> · π (D/2)<sup>2</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Teleskop submilimeter D = 15 m (A<sub>geom</sub> = 176,7 m<sup>2</sup>, η<sub>0</sub> = 0,70) memiliki σ = 25 μm (2,5 × 10<sup>−5</sup> m). Pada λ = 850 μm (8,5 × 10<sup>−4</sup> m), η<sub>surf</sub> = exp[−(4π × 25 / 850)<sup>2</sup>] = exp(−0,1366) ≈ 0,872, sehingga A<sub>eff</sub> = 0,70 × 0,872 × 176,7 ≈ 107,9 m<sup>2</sup>. Latihan meniru: Hitung η<sub>surf</sub> pada λ = 450 μm untuk piringan yang sama (σ = 25 μm). Latihan mengubah: Mengapa teleskop radio 21 cm dapat memakai jaring kawat kasar dengan lubang beberapa sentimeter, sedangkan antena ALMA perlu panel aluminium CNC presisi tinggi?</p>
<h4>Batas Cakupan</h4><p>Membahas efisiensi apertur dan toleransi permukaan reflektor, bukan desain mesin CNC panel.</p>
<h4>Keterkaitan</h4><p>Menghubungkan diameter antena dengan konversi fluks ke suhu antena pada Subbab E.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 6 &amp; Bab 7; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 8.</p>
</details>
<details>
<summary><h3>D. Pola Berkas Antena (Main Beam vs Sidelobes) dan Beam Solid Angle</h3></summary>
<p><strong>Brief:</strong> Lobus samping antena dapat menangkap sinyal terang Matahari, galaksi, atau pemancar Bumi, bukan hanya arah bidikan.</p>
<h4>Tujuan</h4><p>Menafsirkan pola respon sudut P<sub>n</sub>(θ, φ), menghitung beam solid angle Ω<sub>A</sub>, dan efisiensi berkas utama.</p>
<h4>Poin bahasan</h4><p>Pola daya ternormalisasi P<sub>n</sub>(θ, φ) memiliki main beam, sidelobes, serta kebocoran belakang (backlobes/spillover). Integral pola daya di seluruh bola langit adalah antenna solid angle Ω<sub>A</sub>. Teori antena menyatakan A<sub>eff</sub> · Ω<sub>A</sub> = λ<sup>2</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Ω<sub>A</sub> = ∬<sub>4π</sub> P<sub>n</sub>(θ, φ) dΩ: antenna solid angle (sr); Ω<sub>MB</sub>: sudut padat berkas utama; η<sub>MB</sub> = Ω<sub>MB</sub> / Ω<sub>A</sub> (syarat Ω<sub>A</sub> &gt; 0): efisiensi berkas utama.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Berkas Gaussian: Ω<sub>MB</sub> ≈ 1,133 · θ<sub>HPBW</sub><sup>2</sup> (rad). 2) Resiprositas: A<sub>eff</sub> = λ<sup>2</sup> / Ω<sub>A</sub> (Ω<sub>A</sub> &gt; 0). 3) Bandingkan Ω<sub>MB</sub> dan Ω<sub>A</sub> untuk menilai kontribusi sidelobes.</p>
<h4>Contoh &amp; latihan</h4><p>Piringan radio pada λ = 0,21 m memiliki berkas Gaussian θ<sub>HPBW</sub> = 0,010 rad (34,4'). Sudut padat berkas utama Ω<sub>MB</sub> ≈ 1,133 × (0,010)<sup>2</sup> = 1,133 × 10<sup>−4</sup> sr. Jika η<sub>MB</sub> = 0,75, maka Ω<sub>A</sub> = 1,133 × 10<sup>−4</sup> / 0,75 = 1,511 × 10<sup>−4</sup> sr dan A<sub>eff</sub> = (0,21)<sup>2</sup> / (1,511 × 10<sup>−4</sup>) ≈ 291,9 m<sup>2</sup>. Latihan meniru: Hitung Ω<sub>MB</sub> (dalam sr) jika θ<sub>HPBW</sub> = 0,004 rad. Latihan mengubah: Bagaimana sidelobes dapat memunculkan sinyal palsu garis H I 21 cm saat mengamati langit kosong pada siang hari?</p>
<h4>Batas Cakupan</h4><p>Membahas interpretasi pola berkas antena untuk pengamatan radio, bukan sintesis array elektromagnetik.</p>
<h4>Keterkaitan</h4><p>Menyiapkan Ω<sub>A</sub> dan A<sub>eff</sub> untuk merumuskan suhu antena T<sub>A</sub> pada Subbab E.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 6.</p>
</details>
<details>
<summary><h3>E. Suhu Antena (T_A) dan Hubungannya dengan Fluks Sumber (S_ν)</h3></summary>
<p><strong>Brief:</strong> Astronom radio mengukur sinyal langit dalam Kelvin suhu antena, setara dengan daya termal resistor pada suhu tersebut.</p>
<h4>Tujuan</h4><p>Mengonversi fluks sumber titik S<sub>ν</sub> (Jy) dan suhu antena T<sub>A</sub> (K), serta menentukan gain antena (K/Jy).</p>
<h4>Poin bahasan</h4><p>Resistor bersuhu T menghasilkan daya derau P = k<sub>B</sub> T Δν. Daya sumber langit dinyatakan sebagai suhu antena setara T<sub>A</sub>. Untuk sumber titik tak terpolarisasi yang jauh lebih kecil daripada berkas, satu polarisasi menangkap S<sub>ν</sub>/2, sehingga T<sub>A</sub> = (A<sub>eff</sub> · S<sub>ν</sub>) / (2 k<sub>B</sub>). Sensitivitas atau gain Γ = A<sub>eff</sub> / (2 k<sub>B</sub>) bersatuan K/Jy.</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>A</sub> = (A<sub>eff</sub> · S<sub>ν</sub>) / (2 k<sub>B</sub>): suhu antena (K); Γ = T<sub>A</sub> / S<sub>ν</sub> = A<sub>eff</sub> / (2 k<sub>B</sub>) (K/Jy); 1 Jy = 10<sup>−26</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>, k<sub>B</sub> = 1,3806 × 10<sup>−23</sup> J/K.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Γ(K/Jy) = A<sub>eff</sub>(m<sup>2</sup>) / 2.761,3 (dari 2 k<sub>B</sub> / 10<sup>−26</sup> = 2.761,3). 2) Sumber titik: T<sub>A</sub> = Γ · S<sub>ν</sub>. 3) Sumber luas yang mengisi berkas penuh: T<sub>A</sub> = η<sub>MB</sub> · T<sub>b</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>FAST dengan diameter iluminasi efektif D<sub>eff</sub> = 300 m (A<sub>geom</sub> = 70.686 m<sup>2</sup>) dan η<sub>A</sub> = 0,63 memiliki A<sub>eff</sub> ≈ 44.532 m<sup>2</sup>. Gain-nya Γ = 44.532 / 2.761,3 ≈ 16,13 K/Jy. Untuk sumber titik redup S<sub>ν</sub> = 0,05 Jy (50 mJy), kenaikan suhu antena T<sub>A</sub> = 16,13 × 0,05 ≈ 0,806 K. Latihan meniru: Hitung gain Γ (K/Jy) dan T<sub>A</sub> untuk sumber 5 Jy pada teleskop berluas efektif A<sub>eff</sub> = 1.380,6 m<sup>2</sup>. Latihan mengubah: Mengapa sumber titik yang sama menghasilkan T<sub>A</sub> lebih besar pada piringan 100 m daripada piringan 25 m?</p>
<h4>Batas Cakupan</h4><p>Membahas konversi fluks dan suhu antena untuk sumber titik maupun sumber luas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 tentang antena dan menghubungkannya dengan derau penerima T<sub>sys</sub> pada Bab 5.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 8.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Penerima Radio, Radiometer, dan Persamaan Sensitivitas</h2></summary>
<p><strong>Catatan:</strong> Sinyal kosmis selemah femtowatt harus diperkuat jutaan kali oleh rangkaian elektronik tanpa tenggelam dalam derau termal penerima itu sendiri.</p>
<details>
<summary><h3>A. Arsitektur Penerima Superheterodin dan Penguat Low-Noise (LNA)</h3></summary>
<p><strong>Brief:</strong> Penerima radio menurunkan sinyal GHz ke frekuensi perantara agar mudah diolah dan didigitalkan.</p>
<h4>Tujuan</h4><p>Menjelaskan feed horn, LNA kriogenik, mixer, local oscillator (LO), dan filter IF.</p>
<h4>Poin bahasan</h4><p>Sinyal dari feed horn masuk ke LNA transistor HEMT yang didinginkan hingga ~15–20 K untuk menekan derau termal; tahap pertama menentukan 80%+ mutu sinyal. Mixer mencampur sinyal RF dengan LO, menghasilkan IF stabil pada rentang MHz–GHz untuk spektrometer digital.</p>
<h4>Definisi &amp; notasi</h4><p>LNA: Low-Noise Amplifier; LO: Local Oscillator (frekuensi ν<sub>LO</sub>); IF: Intermediate Frequency (ν<sub>IF</sub> = |ν<sub>RF</sub> − ν<sub>LO</sub>|); Penerima SIS: mixer Superconductor-Insulator-Superconductor untuk gelombang mm/submm.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Frekuensi IF: ν<sub>IF</sub> = |ν<sub>RF</sub> − ν<sub>LO</sub>|. 2) Upper Sideband: ν<sub>RF</sub> = ν<sub>LO</sub> + ν<sub>IF</sub>; Lower Sideband: ν<sub>RF</sub> = ν<sub>LO</sub> − ν<sub>IF</sub>. 3) Aturan Friis: T<sub>rx</sub> ≈ T<sub>1</sub> + T<sub>2</sub>/G<sub>1</sub> (G<sub>1</sub> &gt;&gt; 1); derau T<sub>1</sub> pada LNA pertama penting.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk garis CO(1-0), ν<sub>RF</sub> = 115,27 GHz dan ν<sub>LO</sub> = 110,27 GHz menghasilkan ν<sub>IF</sub> = |115,27 − 110,27| = 5,00 GHz (Upper Sideband), yang mudah disalurkan ke korelator. Jika LNA pertama T<sub>1</sub> = 15 K, G<sub>1</sub> = 1.000 (30 dB), dan tahap kedua T<sub>2</sub> = 500 K, kontribusi tahap kedua hanya 500/1.000 = 0,5 K. Latihan meniru: Jika ν<sub>LO</sub> = 1,35 GHz dan sinyal masuk pada ν<sub>RF</sub> = 1,42 GHz, berapakah ν<sub>IF</sub>-nya? Latihan mengubah: Mengapa penguat LNA harus diletakkan sedekat mungkin dengan feed horn dan didinginkan dengan helium cair?</p>
<h4>Batas Cakupan</h4><p>Membahas blok penerima radio astronomi, bukan desain transistor RF tingkat komponen.</p>
<h4>Keterkaitan</h4><p>Menjelaskan asal suhu penerima T<sub>rx</sub>, penyusun suhu sistem T<sub>sys</sub> pada Subbab B.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 4 &amp; Bab 5; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 6.</p>
</details>
<details>
<summary><h3>B. Komponen Suhu Sistem (T_sys = T_rx + T_sky + T_spill + T_CMB)</h3></summary>
<p><strong>Brief:</strong> Derau latar yang bersaing dengan sinyal bintang berasal dari langit, tanah sekitar antena, dan elektronik penerima.</p>
<h4>Tujuan</h4><p>Menguraikan komponen T<sub>sys</sub> dan dominansinya pada berbagai pita frekuensi radio.</p>
<h4>Poin bahasan</h4><p>Suhu sistem T<sub>sys</sub> menjumlahkan derau penerima T<sub>rx</sub>, radiasi latar kosmik T<sub>CMB</sub> (2,725 K), emisi sinkrotron Bima Sakti T<sub>gal</sub> (dominan di bawah ~400 MHz), atmosfer T<sub>sky</sub> (dominan di atas ~20 GHz), serta radiasi tanah 300 K yang masuk lewat sidelobes (T<sub>spill</sub>).</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>sys</sub> = T<sub>rx</sub> + T<sub>spill</sub> + T<sub>sky</sub> + T<sub>gal</sub> + T<sub>CMB</sub> (K); SEFD = T<sub>sys</sub> / Γ = (2 k<sub>B</sub> T<sub>sys</sub>) / A<sub>eff</sub> (Jy; A<sub>eff</sub> &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jumlahkan komponen derau relevan pada frekuensi observasi untuk memperoleh T<sub>sys</sub>. 2) Jika τ<sub>0</sub> tidak nol, koreksi atmosfer: T<sub>sys</sub>* ≈ (T<sub>rx</sub> + T<sub>spill</sub>) · exp(τ<sub>0</sub> X) + T<sub>sky</sub>_eff. 3) SEFD = T<sub>sys</sub> / Γ (Γ &gt; 0) mengukur mutu teleskop.</p>
<h4>Contoh &amp; latihan</h4><p>Pada L-band (1,4 GHz), piringan 100 m (Γ = 2,0 K/Jy) memiliki T<sub>rx</sub> = 15 K, T<sub>spill</sub> = 4 K, T<sub>sky</sub> = 3 K, T<sub>gal</sub> = 1 K, dan T<sub>CMB</sub> = 2,7 K. Maka T<sub>sys</sub> = 15 + 4 + 3 + 1 + 2,7 = 25,7 K dan SEFD = 25,7 / 2,0 = 12,85 Jy. Latihan meniru: Hitung T<sub>sys</sub> dan SEFD jika T<sub>rx</sub> = 20 K, T<sub>spill</sub> = 5 K, T<sub>sky</sub> = 10 K, T<sub>gal</sub> + T<sub>CMB</sub> = 3 K, serta gain antena Γ = 1,5 K/Jy. Latihan mengubah: Mengapa pada pengamatan frekuensi rendah 150 MHz, mendinginkan LNA dari 30 K ke 10 K hampir tidak menurunkan T<sub>sys</sub> secara berarti?</p>
<h4>Batas Cakupan</h4><p>Membahas anggaran suhu derau sistem pada pengamatan radio.</p>
<h4>Keterkaitan</h4><p>Menyiapkan T<sub>sys</sub> sebagai pembilang persamaan radiometer ideal pada Subbab C.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 4.</p>
</details>
<details>
<summary><h3>C. Persamaan Radiometer Ideal untuk Sensitivitas ΔT dan ΔS</h3></summary>
<p><strong>Brief:</strong> Derau radio Gaussian acak dapat ditekan dengan memperlebar pita dan memperpanjang integrasi.</p>
<h4>Tujuan</h4><p>Menghitung derau RMS ΔT<sub>rms</sub> dan batas deteksi fluks ΔS<sub>rms</sub> dengan persamaan radiometer ideal.</p>
<h4>Poin bahasan</h4><p>Derau termal T<sub>sys</sub> berfluktuasi acak. Perataan pada lebar pita Δν (Hz) dan waktu τ (detik) mengumpulkan N ≈ Δν · τ sampel independen, sehingga simpangan baku suhu turun sebesar √(Δν · τ). Dengan demikian, sinyal yang jauh lebih lemah daripada T<sub>sys</sub> dapat dideteksi.</p>
<h4>Definisi &amp; notasi</h4><p>ΔT<sub>rms</sub> = T<sub>sys</sub> / √(Δν · τ · n<sub>pol</sub>) (Δν &gt; 0, τ &gt; 0); n<sub>pol</sub> = 1 atau 2 polarisasi; ΔS<sub>rms</sub> = SEFD / √(2 Δν τ) untuk 2 polarisasi (Δν &gt; 0, τ &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan Δν: puluhan-ratusan MHz untuk kontinum, atau lebar kanal Δν<sub>ch</sub> beberapa kHz untuk garis. 2) ΔT<sub>rms</sub> = T<sub>sys</sub> / √(n<sub>pol</sub> · Δν · τ). 3) ΔS<sub>rms</sub> = ΔT<sub>rms</sub> / Γ (Γ &gt; 0); periksa ambang 5σ.</p>
<h4>Contoh &amp; latihan</h4><p>Pengamatan kontinum 1,4 GHz memakai 2 polarisasi (n<sub>pol</sub> = 2), T<sub>sys</sub> = 25 K, Δν = 100 MHz (10<sup>8</sup> Hz), τ = 100 s, dan Γ = 2,0 K/Jy. Maka ΔT<sub>rms</sub> = 25 / √(2 × 10<sup>8</sup> × 100) = 25 / (1,414 × 10<sup>5</sup>) ≈ 1,77 × 10<sup>−4</sup> K (0,177 mK), setara ΔS<sub>rms</sub> = 1,77 × 10<sup>−4</sup> / 2,0 ≈ 8,8 × 10<sup>−5</sup> Jy (88 μJy). Latihan meniru: Jika pengamatan yang sama dipakai untuk spektroskopi dengan lebar kanal tunggal Δν<sub>ch</sub> = 10 kHz (10<sup>4</sup> Hz), berapakah ΔT<sub>rms</sub> dan ΔS<sub>rms</sub> per kanal? Latihan mengubah: Berapa kali lipat waktu integrasi τ harus diperpanjang jika kita ingin menekan derau ΔS<sub>rms</sub> menjadi sepersepuluhnya?</p>
<h4>Batas Cakupan</h4><p>Membahas sensitivitas radiometer ideal dan waktu integrasi, bukan derau non-Gaussian.</p>
<h4>Keterkaitan</h4><p>Menetapkan batas ideal sebelum pembahasan pengurangan gain drift lewat switching pada Subbab D.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 6.</p>
</details>
<details>
<summary><h3>D. Teknik Switching (Dicke, Frequency, Position) untuk Meredam Gain Drift</h3></summary>
<p><strong>Brief:</strong> Perubahan penguatan akibat fluktuasi suhu dapat mengaburkan sinyal lemah jika tidak dibandingkan dengan referensi.</p>
<h4>Tujuan</h4><p>Memilih Dicke, ON-OFF position, atau frequency switching untuk mengurangi instabilitas penguatan penerima.</p>
<h4>Poin bahasan</h4><p>Pada radiometer daya total, ΔG/G meniru perubahan sinyal langit. Dicke switching membandingkan antena cepat dengan beban referensi dingin; position switching (ON-OFF) mengarahkan teleskop bergantian ke sumber dan langit kosong; frequency switching menggeser LO beberapa MHz agar garis tetap di dalam pita.</p>
<h4>Definisi &amp; notasi</h4><p>ΔG/G: instabilitas penguatan fraksional; faktor radiometer k<sub>sw</sub>: penalti derau akibat pembagian waktu, misalnya k<sub>sw</sub> = 2 untuk Dicke atau ON-OFF dengan 50% waktu ON.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk garis sempit, pilih frequency switching: garis terus diamati dan SNR lebih tinggi dengan faktor √2; untuk kontinum atau garis lebar, pilih position switching (ON-OFF). 2) Hitung selisih T<sub>ON</sub> − T<sub>OFF</sub> yang bebas gain drift, lalu kurangi latar.</p>
<h4>Contoh &amp; latihan</h4><p>Mengamati garis sempit Δν<sub>ch</sub> = 25 kHz dengan penerima T<sub>sys</sub> = 30 K selama waktu total τ<sub>tot</sub> = 120 s: pada position switching ON-OFF (τ<sub>ON</sub> = τ<sub>OFF</sub> = 60 s, selisih derau naik √2), ΔT<sub>rms</sub> = 2 · 30 / √(25.000 × 120) = 60 / 1.732 = 34,6 mK. Sebaliknya, frequency switching in-band (geser +1,5 MHz di dalam pita 4 MHz tiap 1 s) menjaga target tetap teramati 100% waktu, memberi ΔT<sub>rms</sub> = √2 · 30 / 1.732 = 24,5 mK (hemat waktu 2 kali lipat). Latihan meniru: Hitung ΔT<sub>rms</sub> ON-OFF dan frequency switching in-band jika T<sub>sys</sub> = 40 K, Δν<sub>ch</sub> = 50 kHz, dan τ<sub>tot</sub> = 80 s. Latihan mengubah: Mengapa frequency switching gagal dipakai pada garis spektrum ekstragalaksi yang lebarnya 6 MHz?</p>
<h4>Batas Cakupan</h4><p>Membahas switching untuk pengamatan piringan tunggal, bukan desain sakelar ferit gelombang mikro.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan akurasi radiometer (Subbab C) sebelum pembahasan RFI pada Subbab E.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 4 &amp; Bab 8; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 6.</p>
</details>
<details>
<summary><h3>E. Interferensi Frekuensi Radio (RFI) dan Zona Tenang Radio</h3></summary>
<p><strong>Brief:</strong> Sinyal ponsel, radar, dan satelit jauh lebih kuat daripada sumber kosmis, sehingga observatorium perlu melindungi pita spektrum.</p>
<h4>Tujuan</h4><p>Mengenali RFI terestrial dan satelit serta mitigasi spektral dan spasial pada pengamatan radio.</p>
<h4>Poin bahasan</h4><p>Ponsel, Wi-Fi, radar, dan konstelasi satelit dapat mencapai ribuan hingga jutaan Jy di teleskop dan menjenuhkan LNA. Mitigasi mencakup Radio Quiet Zone, seperti Green Bank atau Murchison; pita ITU-R terproteksi, seperti 1.400–1.427 MHz untuk H I; serta flagging kanal frekuensi sempit tercemar.</p>
<h4>Definisi &amp; notasi</h4><p>RFI: Radio Frequency Interference; Radio Quiet Zone (RQZ): wilayah dengan pembatasan ketat pemancar radio; Flagging: menandai dan membuang kanal waktu-frekuensi tercemar RFI.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bandingkan daya RFI dengan titik kompresi 1-dB LNA. 2) Periksa pita proteksi (1.400–1.427 MHz, 1.660–1.670 MHz, 22,21–22,5 GHz). 3) Hitung persentase pita yang hilang akibat flagging sebelum menghitung ΔS<sub>rms</sub> akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Observatorium L-band berpita 300 MHz (1,2–1,5 GHz) mengalami RFI satelit navigasi dan radar pada 30% kanal. Flagging menyisakan Δν<sub>bersih</sub> = 0,70 × 300 = 210 MHz; derau kontinum naik √(300 / 210) ≈ 1,195 (+19,5%), selama LNA tidak mengalami kompresi non-linear. Latihan meniru: Jika 36% kanal frekuensi dibuang akibat RFI dari pita awal 250 MHz, berapa persen kenaikan ΔS<sub>rms</sub>-nya? Latihan mengubah: Mengapa konstelasi satelit orbit rendah (LEO) menjadi tantangan lebih besar daripada pemancar terestrial bagi situs Radio Quiet Zone?</p>
<h4>Batas Cakupan</h4><p>Membahas dampak dan mitigasi RFI astronomi radio, bukan regulasi hukum telekomunikasi internasional.</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan teleskop radio tunggal (Bab 4–5) dan mengantar interferometri dua elemen pada Bab 6.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 1 &amp; Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Dasar Interferometri Radio Dua Elemen</h2></summary>
<p><strong>Catatan:</strong> Dengan menggabungkan sinyal dari dua antena terpisah secara koheren, astronom memperoleh resolusi sudut setara teleskop raksasa seukuran jarak antar-antena tersebut.</p>
<details>
<summary><h3>A. Keterbatasan Piringan Tunggal dan Ide Dasar Interferometer</h3></summary>
<p><strong>Brief:</strong> Interferometri menggabungkan secara elektronik sampel muka gelombang dari beberapa titik terpisah, bukan membangun satu mangkuk baja puluhan kilometer.</p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana garis dasar B antara dua antena menggantikan tepi cermin tunggal raksasa untuk membentuk resolusi sudut.</p>
<h4>Poin bahasan</h4><p>Bab 4B menunjukkan bahwa resolusi 1" pada λ = 21 cm memerlukan cermin 50 km. Interferometer meniru dua sub-apertur di tepi cermin itu: antena berjarak B mengukur beda fase secara koheren di korelator. Namun, sensitivitas kecerahan permukaan tetap bergantung pada luas total antena yang terisi.</p>
<h4>Definisi &amp; notasi</h4><p>Baseline vector (B): vektor jarak 3D antara pusat fase antena (m); korelator: prosesor yang mengalikan dan merata-ratakan sinyal kedua antena.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur baseline proyeksi B<sub>proj</sub> tegak lurus arah sumber. 2) Taksir jarak rumbai Δθ ≈ λ / B<sub>proj</sub> (rad), dengan B<sub>proj</sub> &gt; 0. 3) Bandingkan luas total N · A<sub>eff</sub> dengan resolusi efektif λ / B<sub>max</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Dua antena berdiameter 25 m terpisah B = 1.000 m, mengamati pada λ = 0,21 m. Resolusinya setara piringan 1.000 m: θ ≈ 0,21 / 1.000 × 206.265 ≈ 43,3 detik busur, 40× lebih tajam daripada satu piringan 25 m yang berkasnya 29 menit busur. Latihan meniru: Berapakah skala resolusi λ/B (detik busur) dua antena berjarak B = 36 km pada λ = 0,06 m (5 GHz)? Latihan mengubah: Mengapa dua antena interferometer tidak bisa mendeteksi emisi seragam yang jauh lebih luas daripada pemisahan rumbai minimumnya?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip pengantar interferometri radio dua elemen, bukan interferometri optik intensitas.</p>
<h4>Keterkaitan</h4><p>Menjawab keterbatasan resolusi Bab 4B dan menyiapkan geometri jeda waktu pada Subbab B.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 9; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 9.</p>
</details>
<details>
<summary><h3>B. Jeda Geometris (Geometric Delay) dan Rumbai Interferensi (Fringes)</h3></summary>
<p><strong>Brief:</strong> Gelombang dari arah miring tiba di antena pada waktu berbeda, menghasilkan interferensi sinus saat sumber melintasi langit.</p>
<h4>Tujuan</h4><p>Menurunkan jeda geometris τ<sub>g</sub> dan fase rumbai φ bagi sumber bersudut θ terhadap bidang tengah baseline.</p>
<h4>Poin bahasan</h4><p>Untuk sumber bersudut θ dari garis normal baseline B, gelombang menempuh jarak ekstra B sin θ ke antena kedua. Jeda geometrisnya τ<sub>g</sub> = (B sin θ) / c dan beda fasenya φ = 2π ν τ<sub>g</sub> = (2π B / λ) sin θ. Rotasi Bumi mengubah θ sehingga keluaran korelator berosilasi membentuk rumbai interferensi (fringes).</p>
<h4>Definisi &amp; notasi</h4><p>τ<sub>g</sub> = (B · ŝ) / c = (B sin θ) / c: jeda geometris (detik); R(τ<sub>g</sub>) ∝ cos(2π ν τ<sub>g</sub>): respons rumbai korelator untuk sumber titik.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung τ<sub>g</sub> = (B sin θ) / c. 2) Hitung φ = 2π (B sin θ) / λ, dengan λ &gt; 0. 3) Jarak sudut antar-puncak rumbai Δθ ≈ λ / (B cos θ), dengan B cos θ &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Dua antena berjarak B = 300 m ke timur-barat mengamati sumber pada λ = 0,20 m (ν = 1,5 GHz), θ = 30° dari zenit. Jeda τ<sub>g</sub> = (300 × sin 30°) / 2,998 × 10<sup>8</sup> = 150 / 2,998 × 10<sup>8</sup> ≈ 500,3 nanodetik. Jarak rumbai Δθ ≈ 0,20 / (300 × cos 30°) = 0,20 / 259,8 = 7,70 × 10<sup>−4</sup> rad ≈ 158,8 detik busur. Latihan meniru: Hitung τ<sub>g</sub> (dalam ns) jika B = 600 m dan θ = 15°. Latihan mengubah: Apa yang terjadi pada amplitudo rumbai jika ukuran sudut sumber jauh lebih lebar daripada jarak antar-rumbai Δθ?</p>
<h4>Batas Cakupan</h4><p>Membahas geometri interferensi satu dan dua dimensi dasar pada korelator perkalian.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar matematika fungsi visibilitas kompleks pada Subbab C.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 9.</p>
</details>
<details>
<summary><h3>C. Fungsi Visibilitas Kompleks V(u, v) dan Teorema Van Cittert-Zernike</h3></summary>
<p><strong>Brief:</strong> Korelator kompleks mengukur amplitudo dan fase rumbai, yang merupakan transformasi Fourier 2D citra kecerahan langit.</p>
<h4>Tujuan</h4><p>Menghubungkan visibilitas kompleks V(u, v) pada koordinat baseline (u, v) dengan kecerahan langit I(l, m).</p>
<h4>Poin bahasan</h4><p>Untuk membedakan sumber simetris dan sumber bergeser, korelator mengalikan sinyal sefase (cos) dan kuadratur (sin), menghasilkan V(u, v) = |V| exp(i φ<sub>V</sub>). Koordinat (u, v) ialah proyeksi baseline dalam panjang gelombang: u = B<sub>x</sub>/λ, v = B<sub>y</sub>/λ. Teorema Van Cittert-Zernike menyatakan V(u, v) adalah transformasi Fourier I(l, m).</p>
<h4>Definisi &amp; notasi</h4><p>u, v: baseline terproyeksi dalam satuan λ; l, m: kosinus arah sudut langit (rad); V(u, v) = ∬ I(l, m) e<sup>−2πi(ul + vm)</sup> dl dm: visibilitas kompleks (Jy).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ubah baseline fisik ke panjang gelombang: u = B<sub>E</sub>/λ, v = B<sub>N</sub>/λ, dengan λ &gt; 0. 2) Untuk sumber titik pusat fase (l = 0, m = 0), |V| = S<sub>total</sub> dan φ<sub>V</sub> = 0. 3) Sumber bergeser atau ganda memodulasi |V(u, v)| dan φ<sub>V</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Sumber ganda memiliki dua titik sama terang, S<sub>1</sub> = S<sub>2</sub> = 1,0 Jy, terpisah Δl = 2,0 × 10<sup>−4</sup> rad (41,3") ke timur. Pada u = 1 / (2 Δl) = 1 / (4,0 × 10<sup>−4</sup>) = 2.500 λ, misalnya B = 500 m pada λ = 0,20 m, rumbai berlawanan fase 180° dan |V| = 2 |cos(π u Δl)| menjadi 0 Jy (fringe null). Latihan meniru: Pada baseline u berapakah (dalam satuan λ) dua sumber titik berjarak 10" (4,85 × 10<sup>−5</sup> rad) mencapai fringe null pertama? Latihan mengubah: Bagaimana perbedaan |V(u)| antara sumber titik tunggal tak terpecahkan dibanding piringan seragam berdiameter θ<sub>s</sub>?</p>
<h4>Batas Cakupan</h4><p>Membahas makna fisis transformasi Fourier visibilitas dan Teorema Van Cittert-Zernike pada bidang datar.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi pengisian bidang (u, v) dan sintesis apertur pada Bab 7.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 9 &amp; Bab 10; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 9.</p>
</details>
<details>
<summary><h3>D. Resolusi Efektif Panjang Baseline dan Medan Pandang Primary Beam</h3></summary>
<p><strong>Brief:</strong> Antena terjauh menentukan detail terkecil, sedangkan diameter tiap piringan membatasi area langit yang terlihat sekaligus.</p>
<h4>Tujuan</h4><p>Membedakan peran B<sub>max</sub> (synthesized beam), B<sub>min</sub> (skala sudut terbesar), dan diameter piringan D (primary beam).</p>
<h4>Poin bahasan</h4><p>Tiga skala sudut interferometer: (1) medan pandang primary beam piringan, θ<sub>PB</sub> ≈ 1,2 λ / D; (2) ketajaman citra dari synthesized beam baseline terjauh, θ<sub>syn</sub> ≈ λ / B<sub>max</sub>; (3) struktur lebih luas dari θ<sub>LAS</sub> ≈ λ / B<sub>min</sub> tak terdeteksi (missing short spacings).</p>
<h4>Definisi &amp; notasi</h4><p>θ<sub>PB</sub> ≈ 1,2 λ / D: medan pandang; θ<sub>syn</sub> ≈ λ / B<sub>max</sub>: resolusi sintetis; θ<sub>LAS</sub> ≈ λ / B<sub>min</sub>: Largest Angular Scale terekam, dengan D, B<sub>max</sub>, B<sub>min</sub> &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung θ<sub>PB</sub> dari D. 2) Hitung θ<sub>syn</sub> dari B<sub>max</sub>. 3) Periksa θ<sub>LAS</sub> dari B<sub>min</sub>; jika target lebih lebar, tambahkan data piringan tunggal.</p>
<h4>Contoh &amp; latihan</h4><p>Larik ALMA 12 m (D = 12 m), λ = 1,3 mm (0,0013 m), B<sub>min</sub> = 15 m dan B<sub>max</sub> = 1.500 m: θ<sub>PB</sub> ≈ 1,2 × 0,0013 / 12 × 206.265 ≈ 26,8"; θ<sub>syn</sub> ≈ 0,0013 / 1.500 × 206.265 ≈ 0,18"; θ<sub>LAS</sub> ≈ 0,0013 / 15 × 206.265 ≈ 17,9". Awan lebih besar hilang tanpa larik kompak ACA 7 m. Latihan meniru: Hitung θ<sub>PB</sub> dan θ<sub>syn</sub> (detik busur) untuk larik VLA (D = 25 m) pada konfigurasi B (B<sub>max</sub> = 11,1 km) di λ = 0,06 m. Latihan mengubah: Mengapa piringan tunggal berdiameter sangat besar tidak selalu menghasilkan medan pandang lebih luas pada interferometer?</p>
<h4>Batas Cakupan</h4><p>Membahas tiga skala sudut interferometer dengan pendekatan medan datar.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ukuran piringan (Bab 4) dengan desain konfigurasi larik pada Bab 7.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 10; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 9.</p>
</details>
<details>
<summary><h3>E. Pelacakan Penundaan (Delay Tracking) dan Koreksi Fase Troposfer</h3></summary>
<p><strong>Brief:</strong> Korelator mengompensasi jeda geometris yang berubah tiap detik dan mengukur fase uap air dengan kuasar kalibrator.</p>
<h4>Tujuan</h4><p>Menjelaskan kompensasi delay, batas bandwidth smearing, dan kalibrasi fase atmosfer pada interferometer.</p>
<h4>Poin bahasan</h4><p>Dengan lebar pita terbatas Δν, rumbai koheren hanya jika |Δτ| &lt;&lt; 1 / Δν. Korelator menerapkan penundaan digital waktu nyata mengikuti sumber (delay tracking). Uap air troposfer dan ionosfer juga menggeser fase acak tiap antena; koreksinya memakai pengamatan berkala kuasar titik kalibrator fase.</p>
<h4>Definisi &amp; notasi</h4><p>Delay tracking: kompensasi elektronik agar τ<sub>g</sub> ≈ τ<sub>inst</sub> di pusat medan; kalibrator fase: sumber titik terang dekat target untuk memantau φ<sub>atm</sub>(t); bandwidth smearing: pengaburan radial akibat Δν<sub>ch</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) τ<sub>coh</sub> ≈ 1 / Δν, dengan Δν &gt; 0; jaga |Δτ| &lt;&lt; τ<sub>coh</sub>. 2) Siklus kalibrasi, misalnya 10 menit target -&gt; 2 menit kuasar berjarak sudut &lt; 10°. 3) ALMA submm memakai WVR untuk mengoreksi fase tiap detik.</p>
<h4>Contoh &amp; latihan</h4><p>Korelator dengan Δν<sub>ch</sub> = 2 MHz (2 × 10<sup>6</sup> Hz) memiliki τ<sub>coh</sub> = 1 / (2 × 10<sup>6</sup>) = 500 ns. Selisih jeda 100 ns akibat posisi sumber melemahkan rumbai dan memanjangkan citra radial di tepi peta; channelization ke kanal sempit mencegahnya. Latihan meniru: Hitung waktu koherensi τ<sub>coh</sub> (dalam ns) bila pita pengamatan dibagi ke kanal selebar Δν<sub>ch</sub> = 125 kHz. Latihan mengubah: Mengapa siklus pemantauan kuasar kalibrator fase pada ALMA 345 GHz jauh lebih sering (setiap ~1–2 menit) dibanding VLA 1,4 GHz (setiap ~15–20 menit)?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip dasar koreksi delay dan kalibrasi fase interferometer.</p>
<h4>Keterkaitan</h4><p>Menutup dasar interferometri dua elemen dan mengantar sintesis apertur penuh (VLA dan ALMA) pada Bab 7.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 9 &amp; Bab 10; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 9.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Sintesis Apertur, Bidang (u, v), dan Pencitraan Radio (VLA dan ALMA)</h2></summary>
<p><strong>Catatan:</strong> Interferometer mengisi bidang frekuensi spasial secara bertahap lewat rotasi Bumi sebelum mentransformasikan visibilitas menjadi citra langit.</p>
<details>
<summary><h3>A. Rotasi Bumi dan Pengisian Bidang Frekuensi Spasial (u, v)</h3></summary>
<p><strong>Brief:</strong> Satu pasangan antena mengukur satu komponen Fourier sesaat, tetapi rotasi Bumi memutar proyeksi garis dasar sepanjang malam.</p>
<h4>Tujuan</h4><p>Menjelaskan lintasan elips vektor garis dasar terproyeksi (u, v) akibat rotasi Bumi.</p>
<h4>Poin bahasan</h4><p>Koordinat (u, v) menyatakan komponen garis dasar, dalam satuan panjang gelombang, yang tegak lurus arah sumber. Saat Bumi berotasi dengan laju sudut ω<sub>⊕</sub>, proyeksi berubah tiap jam; N(N − 1)/2 pasangan antena menelusuri busur elips. Teknik ini disebut sintesis rotasi Bumi.</p>
<h4>Definisi &amp; notasi</h4><p>u, v: koordinat garis dasar terproyeksi (λ &gt; 0); B: vektor garis dasar fisik; N: jumlah antena (N ≥ 2).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jumlah pasangan independen: N<sub>pair</sub> = N(N − 1)/2. 2) Untuk garis dasar timur-barat murni B<sub>EW</sub>, lintasannya elips dengan sumbu semi-mayor B<sub>EW</sub>/λ dan semi-minor (B<sub>EW</sub>/λ) sin δ, dengan δ deklinasi sumber.</p>
<h4>Contoh &amp; latihan</h4><p>Larik N = 27 antena (seperti VLA) mengamati pada λ = 0,21 m, dengan garis dasar timur-barat maksimum B<sub>EW</sub> = 1.050 m dan deklinasi δ = 30°. Jumlah pasangan sesaat N<sub>pair</sub> = 27 × 26 / 2 = 351. Sumbu semi-mayor elips terluar u<sub>maks</sub> = 1.050 / 0,21 = 5.000 λ, sedangkan semi-minornya v<sub>maks</sub> = 5.000 × sin(30°) = 2.500 λ. Latihan meniru: Hitung jumlah pasangan garis dasar dan u<sub>maks</sub> untuk larik N = 10 antena dengan B<sub>EW</sub> = 600 m pada λ = 0,06 m. Latihan mengubah: Mengapa sumber radio di ekuator langit (δ = 0°) menghasilkan lintasan garis lurus di bidang (u, v) untuk larik timur-barat murni?</p>
<h4>Batas Cakupan</h4><p>Membahas geometri pengisian bidang (u, v), bukan penurunan penuh transformasi koordinat matriks rotasi 3D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan interferometri dua elemen Bab 6 menuju pembentukan citra radio pada Subbab B.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 10.</p>
</details>
<details>
<summary><h3>B. Dirty Beam, Dirty Map, dan Algoritma Dekonvolusi CLEAN</h3></summary>
<p><strong>Brief:</strong> Sampel bidang (u, v) yang terbatas menimbulkan sidelobe yang dibersihkan melalui dekonvolusi iteratif.</p>
<h4>Tujuan</h4><p>Memahami hubungan Fourier visibilitas-citra kotor dan prinsip algoritma CLEAN.</p>
<h4>Poin bahasan</h4><p>Transformasi Fourier balik visibilitas menghasilkan dirty map, yaitu konvolusi kecerahan langit sejati dengan respons titik interferometer (dirty beam). Celah bidang (u, v) menimbulkan sidelobe kuat yang mengaburkan sumber redup. CLEAN berulang kali mencari puncak terang, mengurangi fraksi dirty beam (loop gain), lalu memulihkan citra dengan clean beam Gaussian.</p>
<h4>Definisi &amp; notasi</h4><p>I<sub>dirty</sub> = I<sub>true</sub> ∗ B<sub>dirty</sub>: citra kotor; γ: loop gain (0 &lt; γ ≤ 1, lazimnya 0,1); B<sub>clean</sub>: berkas pemulihan Gaussian tanpa sidelobe.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cari piksel puncak I<sub>maks</sub> pada residu. 2) Kurangi γ · I<sub>maks</sub> · B<sub>dirty</sub> yang berpusat di sana dan simpan komponen titik. 3) Ulangi hingga residu di bawah ambang derau, lalu konvolusikan komponen dengan B<sub>clean</sub> dan tambahkan residu akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Sumber titik berfluks 100 mJy menghasilkan puncak dirty map 100 mJy/beam dan sidelobe pertama 25 mJy/beam (rasio 25%). Dengan loop gain γ = 0,1, iterasi pertama mengambil komponen 0,1 × 100 = 10 mJy; puncak tersisa 90 mJy dan sidelobe residu 22,5 mJy/beam. Setelah 30 iterasi, puncak tersisa 100 × (0,9)<sup>30</sup> = 4,24 mJy. Komponen terkumpul dipulihkan dengan clean beam. Latihan meniru: Hitung sisa puncak setelah 10 iterasi CLEAN untuk sumber 50 mJy dengan loop gain γ = 0,2. Latihan mengubah: Apa risiko memilih loop gain γ mendekati 1 pada citra dengan banyak sumber berdekatan?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip CLEAN klasik (Högbom), bukan varian komputasi multi-skala lanjut.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar pengaturan bobot visibilitas pada Subbab C.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 10; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 10.</p>
</details>
<details>
<summary><h3>C. Pembobotan Visibilitas: Natural, Uniform, dan Briggs</h3></summary>
<p><strong>Brief:</strong> Pembobotan bidang (u, v) menyeimbangkan kepekaan deteksi dan ketajaman resolusi sudut.</p>
<h4>Tujuan</h4><p>Membandingkan dampak pembobotan Natural, Uniform, dan Briggs pada resolusi sudut serta derau citra.</p>
<h4>Poin bahasan</h4><p>Titik (u, v) biasanya padat di pusat (garis dasar pendek) dan jarang di tepi (garis dasar panjang). Natural memberi bobot seragam per visibilitas, memaksimalkan rasio sinyal terhadap derau (SNR), tetapi melebarkan berkas. Uniform membobot terbalik terhadap kepadatan sel, menajamkan resolusi tetapi menaikkan derau. Briggs (parameter robust R) menjadi kompromi.</p>
<h4>Definisi &amp; notasi</h4><p>w<sub>i</sub>: bobot tiap visibilitas; R: parameter robust Briggs (−2 mendekati Uniform, +2 mendekati Natural).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pilih Natural untuk emisi luas redup, Uniform untuk memisahkan komponen kompak berdekatan, atau Briggs R ≈ 0 sampai 0,5 sebagai kompromi seimbang.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk survei filamen gas netral redup, Natural memberi derau RMS 0,40 mJy/beam dan berkas 8,0 detik busur; Uniform menajamkan berkas menjadi 4,5 detik busur, tetapi derau naik menjadi 0,72 mJy/beam. Sumber berpuncak 2,0 mJy/beam memiliki SNR 2,0 / 0,40 = 5,0 (Natural), dibanding 2,0 / 0,72 = 2,78 (Uniform), nyaris di bawah ambang 3σ. Latihan meniru: Hitung perubahan SNR untuk sumber 3,6 mJy/beam jika derau RMS naik dari 0,45 mJy/beam (Natural) ke 0,90 mJy/beam (Uniform). Latihan mengubah: Pembobotan mana yang paling tepat untuk memetakan struktur cincin debu rapat di sekitar bintang muda yang sangat terang?</p>
<h4>Batas Cakupan</h4><p>Membahas kompromi SNR dan resolusi skema pembobotan, bukan skrip perangkat lunak reduksi data.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pemahaman pengoperasian larik nyata seperti VLA dan ALMA pada Subbab D dan E.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 10.</p>
</details>
<details>
<summary><h3>D. Very Large Array (VLA): Konfigurasi Larik Sentimeter</h3></summary>
<p><strong>Brief:</strong> VLA menggeser 27 antena di rel berbentuk Y untuk menyesuaikan resolusi dan medan pandang.</p>
<h4>Tujuan</h4><p>Menjelaskan arsitektur, rentang frekuensi, dan empat konfigurasi utama Karl G. Jansky Very Large Array (VLA).</p>
<h4>Poin bahasan</h4><p>VLA di New Mexico memiliki 27 antena parabola berdiameter 25 m dan beroperasi pada 74 MHz hingga 50 GHz (panjang gelombang sentimeter hingga meter). Antena berpindah di tiga lengan rel berbentuk Y dalam konfigurasi A (garis dasar maksimum 36,4 km), B (11,1 km), C (3,4 km), dan D (1,03 km). Kombinasinya menangkap struktur luas dan detail halus.</p>
<h4>Definisi &amp; notasi</h4><p>D<sub>ant</sub> = 25 m: diameter antena VLA; B<sub>maks</sub>: garis dasar maksimum (1,03–36,4 km); θ<sub>HPBW</sub> ≈ 1,22 λ / B<sub>maks</sub> (B<sub>maks</sub> &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Resolusi sintesis VLA: θ(rad) ≈ λ / B<sub>maks</sub>, atau θ(″) ≈ 206.265 · λ(m) / B<sub>maks</sub>(m) (B<sub>maks</sub> &gt; 0). 2) Medan pandang primer antena tunggal: θ<sub>PB</sub> ≈ 1,22 λ / D<sub>ant</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 1,4 GHz (λ = 0,214 m), VLA konfigurasi A (B<sub>maks</sub> = 36.400 m) mencapai θ ≈ 206.265 × 0,214 / 36.400 = 1,21 detik busur; konfigurasi D (B<sub>maks</sub> = 1.030 m) mencapai 206.265 × 0,214 / 1.030 = 42,8 detik busur. Medan pandang primer antena 25 m ialah θ<sub>PB</sub> ≈ 206.265 × 1,22 × 0,214 / 25 = 2.154 detik busur (35,9 menit busur). Latihan meniru: Hitung resolusi sudut VLA konfigurasi B (B<sub>maks</sub> = 11.100 m) pada λ = 0,06 m (5 GHz). Latihan mengubah: Mengapa pengamatan awan molekul luas lebih cocok memakai konfigurasi D daripada konfigurasi A?</p>
<h4>Batas Cakupan</h4><p>Membahas spesifikasi pengantar VLA dan pemilihan konfigurasi, bukan desain korelator digital.</p>
<h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi larik milimeter/submilimeter ALMA pada Subbab E.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 10.</p>
</details>
<details>
<summary><h3>E. Atacama Large Millimeter/submillimeter Array (ALMA)</h3></summary>
<p><strong>Brief:</strong> Di ketinggian 5.000 meter, ALMA mengurangi dampak uap air atmosfer untuk mengamati kelahiran planet dan galaksi purba.</p>
<h4>Tujuan</h4><p>Menjelaskan lokasi Chajnantor, susunan antena ALMA, dan kemampuan pita milimeter hingga submilimeter.</p>
<h4>Poin bahasan</h4><p>ALMA menempatkan 66 antena di ketinggian 5.058 m (Chajnantor, Cile) untuk menekan serapan uap air: 50 antena 12 m larik utama, 4 antena 12 m Total Power, dan 12 antena 7 m ACA (Atacama Compact Array). Beroperasi pada 35-950 GHz (λ = 0,32-8,6 mm) dengan garis dasar hingga 16 km, gabungan larik utama dan ACA mengatasi missing short spacings sekaligus mencapai resolusi sub-detik busur.</p>
<h4>Definisi &amp; notasi</h4><p>PWV: uap air terpresipitasi atmosfer (di Chajnantor sering &lt; 1 mm); garis dasar ALMA: 150 m hingga 16 km; ACA: larik kompak 7 m.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Resolusi maksimum ALMA pada panjang gelombang submilimeter λ dan garis dasar B<sub>maks</sub> = 16.000 m: θ(″) ≈ 206.265 · λ(m) / 16.000.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pita 7 ALMA (ν = 345 GHz, λ = 0,87 mm = 8,7 × 10<sup>−4</sup> m) dan garis dasar terpanjang B<sub>maks</sub> = 16.000 m, resolusi θ ≈ 206.265 × 8,7 × 10<sup>−4</sup> / 16.000 = 0,0112 detik busur (11,2 milidetik busur). Pada jarak 140 pc di Taurus, skala fisiknya 0,0112 × 140 = 1,57 AU, cukup tajam untuk melihat celah planet di cakram protoplanet. Latihan meniru: Hitung resolusi sudut ALMA dalam milidetik busur pada λ = 1,3 mm (230 GHz) dengan B<sub>maks</sub> = 16 km. Latihan mengubah: Mengapa ALMA tetap membutuhkan 12 antena 7 m (ACA) selain 50 antena 12 m utama?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip operasi dan jangkauan ALMA, bukan detail penerima SIS kriogenik.</p>
<h4>Keterkaitan</h4><p>Menjembatani interferometri lokal menuju interferometri lintas benua (VLBI) pada Bab 8.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 9; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 10.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Interferometri Garis Dasar Sangat Panjang (VLBI) dan Astrometri Radio</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan teleskop di berbagai benua tanpa kabel mengubah seluruh planet Bumi menjadi satu lensa raksasa beresolusi mikrodetik busur.</p>
<details>
<summary><h3>A. Arsitektur VLBI: Jam Atom H-Maser dan Perekaman Independen</h3></summary>
<p><strong>Brief:</strong> Kabel koaksial atau serat optik tak praktis melintasi samudra. VLBI merekam sinyal dan stempel waktu jam atom untuk dikorelasikan kemudian.</p>
<h4>Tujuan</h4><p>Menjelaskan interferometri tanpa koneksi langsung, memakai standar waktu Hydrogen Maser dan korelator terpusat.</p>
<h4>Poin bahasan</h4><p>Jarak antar-stasiun VLBI mencapai ribuan kilometer, sehingga sinyal tidak dikirim ke korelator secara waktu nyata. Tiap stasiun mengunci osilator lokal ke jam atom Hydrogen Maser (stabilitas Δν/ν ~ 10<sup>−15</sup>), mendigitalkan sinyal, lalu merekamnya bersama penanda waktu GPS ke cakram keras berkecepatan tinggi. Media atau aliran data dikirim ke korelator pusat untuk menyelaraskan tundaan geometris.</p>
<h4>Definisi &amp; notasi</h4><p>Δφ<sub>jam</sub> = 2π ν<sub>obs</sub> Δt<sub>jam</sub>: kesalahan fase akibat pergeseran jam. Syarat koherensi: Δφ<sub>jam</sub> &lt;&lt; 1 rad selama integrasi koheren t<sub>coh</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Batas kesalahan waktu untuk fase koheren (Δφ &lt; 0,5 rad): Δt<sub>maks</sub> &lt; 0,5 / (2π ν<sub>obs</sub>) (ν<sub>obs</sub> &gt; 0). 2) Pergeseran jam H-maser: δt = (Δν/ν) · t<sub>coh</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ν<sub>obs</sub> = 230 GHz (2,3 × 10<sup>11</sup> Hz), stabilitas jam H-maser 10<sup>−14</sup> selama t<sub>coh</sub> = 10 s menghasilkan δt = 10<sup>−14</sup> × 10 = 10<sup>−13</sup> s. Pergeseran fase Δφ = 2π × 2,3 × 10<sup>11</sup> × 10<sup>−13</sup> = 0,145 rad (sekitar 8,3°), di bawah batas 1 radian. Latihan meniru: Hitung pergeseran fase Δφ pada ν<sub>obs</sub> = 43 GHz untuk waktu koheren t<sub>coh</sub> = 60 s jika stabilitas jam 10<sup>−14</sup>. Latihan mengubah: Mengapa pengamatan VLBI di frekuensi 230 GHz memiliki waktu integrasi koheren jauh lebih pendek daripada di 5 GHz?</p>
<h4>Batas Cakupan</h4><p>Membahas sinkronisasi waktu dan perekaman VLBI, bukan protokol transfer data jaringan e-VLBI.</p>
<h4>Keterkaitan</h4><p>Sinkronisasi ini menjadi syarat resolusi mikrodetik busur pada Subbab B.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 9.</p>
</details>
<details>
<summary><h3>B. Resolusi Mikrodetik Busur dan Event Horizon Telescope (EHT)</h3></summary>
<p><strong>Brief:</strong> Dengan garis dasar seukuran diameter Bumi pada panjang gelombang 1,3 milimeter, EHT memotret bayangan lubang hitam supermasif.</p>
<h4>Tujuan</h4><p>Menghitung resolusi sudut VLBI global dan menjelaskan pencitraan bayangan lubang hitam M87* serta Sgr A*.</p>
<h4>Poin bahasan</h4><p>Event Horizon Telescope (EHT) menggabungkan teleskop milimeter lintas benua, termasuk ALMA, IRAM 30 m, JCMT, SPT, pada λ = 1,3 mm (230 GHz). Garis dasar maksimum mendekati diameter Bumi (~11.000 km), menghasilkan resolusi ~20–25 mikrodetik busur (μas), cukup untuk memecahkan cincin emisi foton M87* (16,8 Mpc) dan Sgr A* (8,2 kpc).</p>
<h4>Definisi &amp; notasi</h4><p>1 μas = 10<sup>−6</sup> detik busur = 4,848 × 10<sup>−12</sup> rad; R<sub>S</sub> = 2 G M / c<sup>2</sup>: jari-jari Schwarzschild; θ<sub>bayangan</sub> ≈ 5,2 R<sub>g</sub> / D, dengan R<sub>g</sub> = G M / c<sup>2</sup> (D &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Resolusi VLBI: θ(μas) ≈ 2,06265 × 10<sup>11</sup> · λ(m) / B(m) (B &gt; 0). 2) Ukuran sudut bayangan bermassa M pada jarak D: θ<sub>bayangan</sub> ≈ 10,4 G M / (c<sup>2</sup> D) (D &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk B = 1,07 × 10<sup>7</sup> m dan λ = 1,3 × 10<sup>−3</sup> m, resolusi EHT adalah θ ≈ 2,06265 × 10<sup>11</sup> × 1,3 × 10<sup>−3</sup> / (1,07 × 10<sup>7</sup>) = 25,1 μas. M87* bermassa 6,5 × 10<sup>9</sup> M<sub>☉</sub> (R<sub>g</sub> ≈ 9,6 × 10<sup>12</sup> m), pada D = 16,8 Mpc (5,18 × 10<sup>23</sup> m), memiliki diameter bayangan θ<sub>bayangan</sub> ≈ 10,4 × 9,6 × 10<sup>12</sup> / (5,18 × 10<sup>23</sup>) = 1,93 × 10<sup>−10</sup> rad = 39,8 μas, terpecahkan oleh berkas EHT 25 μas. Latihan meniru: Hitung resolusi sudut VLBI global (B = 10.000 km) pada λ = 0,87 mm (345 GHz). Latihan mengubah: Mengapa teleskop optik terbesar di Bumi tidak dapat memotret cincin Sgr A* meskipun berdiameter 39 m?</p>
<h4>Batas Cakupan</h4><p>Membahas resolusi VLBI dan aplikasi EHT, bukan penurunan persamaan metrik Kerr relativitas umum.</p>
<h4>Keterkaitan</h4><p>Mengantar pembahasan target kompak berenergi tinggi lain, yaitu maser kosmik pada Subbab C.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 10 &amp; 16; James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3.</p>
</details>
<details>
<summary><h3>C. Maser Kosmik sebagai Target Titik Terang untuk VLBI</h3></summary>
<p><strong>Brief:</strong> Maser molekul di selubung bintang dan daerah pembentuk bintang bersuhu kecerahan ekstrem, ideal untuk pelacakan VLBI.</p>
<h4>Tujuan</h4><p>Menjelaskan kegunaan maser kosmik (H<sub>2</sub>O, OH, CH<sub>3</sub>OH) sebagai suar kompak untuk VLBI.</p>
<h4>Poin bahasan</h4><p>Maser astrofisika menghasilkan emisi garis radio teramplifikasi secara terstimulasi dari ukuran hanya beberapa satuan astronomi (AU). Karena kompak dan bersuhu kecerahan T<sub>b</sub> = 10<sup>9</sup> hingga 10<sup>14</sup> K, titik maser tetap terdeteksi pada garis dasar ribuan kilometer, saat emisi debu atau gas luas sudah menghilang (resolved out).</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>b</sub>: suhu kecerahan efektif (K); ukuran sudut θ<sub>m</sub> = d / D (D &gt; 0); garis umum: OH (1,665 GHz), CH<sub>3</sub>OH (6,7 &amp; 12,2 GHz), H<sub>2</sub>O (22,235 GHz).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukuran sudut spot maser dari ukuran linier d (AU) dan jarak D (kpc): θ<sub>m</sub>(mas) = d(AU) / D(kpc) (D &gt; 0). 2) Bandingkan dengan batas resolusi berkas VLBI.</p>
<h4>Contoh &amp; latihan</h4><p>Titik maser air H<sub>2</sub>O (22,235 GHz, λ = 1,35 cm), berukuran d = 2,0 AU dan berjarak D = 4,0 kpc, memiliki θ<sub>m</sub> = 2,0 / 4,0 = 0,50 milidetik busur (mas). VLBA (B<sub>maks</sub> = 8.600 km) pada λ = 0,0135 m memberi resolusi θ ≈ 206.265 × 0,0135 / (8,6 × 10<sup>6</sup>) = 0,000324 detik busur = 0,324 mas. Spot terdeteksi dengan SNR sangat tinggi dan posisinya dapat diukur hingga akurasi mikrodetik busur. Latihan meniru: Hitung ukuran sudut (mas) spot maser metanol 1,5 AU pada jarak 3,0 kpc. Latihan mengubah: Mengapa emisi termal awan molekul di sekitar maser tidak terdeteksi oleh garis dasar VLBI?</p>
<h4>Batas Cakupan</h4><p>Membahas maser sebagai target astrometri VLBI; inversi populasi maser dibahas di Bab 10.</p>
<h4>Keterkaitan</h4><p>Maser menjadi alat ukur paralaks trigonometri dan gerak diri pada Subbab D.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 15; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 14.</p>
</details>
<details>
<summary><h3>D. Paralaks Trigonometri dan Gerak Diri Lengan Galaksi Bima Sakti</h3></summary>
<p><strong>Brief:</strong> Astrometri VLBI mengukur jarak langsung hingga belasan kiloparsek menembus debu bidang Galaksi, yang menghalangi teleskop optik Gaia.</p>
<h4>Tujuan</h4><p>Menghitung jarak kosmis dan kecepatan tangensial dari paralaks serta gerak diri VLBI pada sumber maser.</p>
<h4>Poin bahasan</h4><p>Dengan teknik phase-referencing, VLBI mengukur posisi sudut maser relatif terhadap kuasar latar belakang selama satu tahun atau lebih, dengan akurasi ~10 μas. Metode ini bebas asumsi luminositas dan menembus debu tebal piringan Bima Sakti, sehingga dapat memetakan lengan spiral dan menentukan kecepatan rotasi Galaksi.</p>
<h4>Definisi &amp; notasi</h4><p>p: paralaks tahunan (detik busur); D(pc) = 1 / p(") (p &gt; 0); μ: gerak diri (mas/tahun); v<sub>t</sub>(km/s) = 4,74 · μ("/tahun) · D(pc).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jarak dari paralaks: D(kpc) = 1 / p(mas) (p &gt; 0). 2) Kecepatan tangensial di bidang langit: v<sub>t</sub>(km/s) = 4,74 · μ(mas/tahun) · D(kpc).</p>
<h4>Contoh &amp; latihan</h4><p>Proyek BeSSeL mengukur paralaks maser air pada daerah pembentuk bintang jauh, p = 0,125 mas (125 μas), dan gerak diri μ = 4,20 mas/tahun. Jarak langsung D = 1 / 0,125 = 8,0 kpc (sekitar 26.100 tahun cahaya, dekat pusat Galaksi). Kecepatan tangensial v<sub>t</sub> = 4,74 × 4,20 × 8,0 = 159,3 km/s. Latihan meniru: Hitung jarak (kpc) dan kecepatan tangensial jika paralaks p = 0,200 mas dan gerak diri μ = 3,50 mas/tahun. Latihan mengubah: Apa keunggulan phase-referencing terhadap kuasar latar belakang dalam pengukuran paralaks VLBI?</p>
<h4>Batas Cakupan</h4><p>Membahas astrometri radio VLBI untuk jarak dan kinematika Galaksi, bukan pengolahan katalog astrometri optik Gaia.</p>
<h4>Keterkaitan</h4><p>Menghubungkan peran kuasar sebagai kerangka acuan langit tetap pada Subbab E.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 14; James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3.</p>
</details>
<details>
<summary><h3>E. Kerangka Acuan Langit Internasional (ICRF) dan Geodesi Kuasar</h3></summary>
<p><strong>Brief:</strong> Kuasar radio miliaran tahun cahaya jauhnya nyaris tak bergeser, menjadi jangkar peta langit dan pengukuran gerak lempeng tektonik.</p>
<h4>Tujuan</h4><p>Menjelaskan penggunaan kuasar radio untuk mendefinisikan ICRF serta mengukur pergeseran benua dan variasi rotasi Bumi.</p>
<h4>Poin bahasan</h4><p>Kuasar kosmologis bergerak sudut kurang dari beberapa mikrodetik busur per abad; ratusannya membentuk International Celestial Reference Frame (ICRF). VLBI mengamati kuasar yang sama dari antena di dua lempeng tektonik. Perubahan panjang garis dasar antartahun mengungkap pergeseran benua dan perubahan panjang hari (LOD) hingga skala milimeter.</p>
<h4>Definisi &amp; notasi</h4><p>ICRF: kerangka inersia langit dari posisi kuasar VLBI; ΔB: perubahan panjang garis dasar (mm/tahun); UT1: waktu rotasi Bumi sejati.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pergeseran linier dari perubahan tundaan geometris Δτ: ΔB ≈ c · Δτ. 2) Gerak diri kuasar pada jarak kosmologis D<sub>A</sub> = 1 Gpc: μ = v<sub>t</sub> / (4,74 · D<sub>A</sub>) (D<sub>A</sub> &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Jet kuasar pada D<sub>A</sub> = 1,0 × 10<sup>9</sup> pc dengan kecepatan tangensial v<sub>t</sub> = 300 km/s memiliki gerak diri μ = 300 / (4,74 × 10<sup>9</sup>) = 6,33 × 10<sup>−8</sup> detik busur/tahun = 0,063 μas/tahun, jauh di bawah ambang pengukuran tahunan sehingga dianggap titik tetap. Perubahan tundaan geometris VLBI antar-benua Δτ = 100 pikodetik (10<sup>−10</sup> s) setara pergeseran lempeng c · Δτ = 3 × 10<sup>8</sup> × 10<sup>−10</sup> = 0,030 m (30 mm). Latihan meniru: Berapa pergeseran jarak (mm) yang terukur oleh VLBI jika tundaan sinyal berubah Δτ = 50 ps? Latihan mengubah: Mengapa kuasar terpilih untuk ICRF harus memiliki struktur inti kompak tanpa jet besar yang berubah cepat?</p>
<h4>Batas Cakupan</h4><p>Membahas kerangka acuan kuasar dan geodesi VLBI, bukan algoritma pemodelan ionosfer-troposfer geodesi.</p>
<h4>Keterkaitan</h4><p>Menutup teknik pencitraan kontinum sebelum spektroskopi garis radio pada Bab 9.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 9; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 10.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Spektroskopi Radio Pengantar: Garis Hidrogen Netral 21 cm</h2></summary>
<p><strong>Catatan:</strong> Transisi balik-spin atom hidrogen netral pada 1420 MHz menjadi pelacak utama struktur dan dinamika gas dingin di seluruh alam semesta.</p>
<details>
<summary><h3>A. Mekanisme Transisi Spin-Flip 1420,406 MHz</h3></summary>
<p><strong>Brief:</strong> Pembalikan spin elektron relatif terhadap proton melepaskan foton berenergi amat kecil pada panjang gelombang 21,1 sentimeter.</p>
<h4>Tujuan</h4><p>Menjelaskan asal kuantum garis emisi H I 21 cm dan perannya mendeteksi hidrogen dingin antarbintang.</p>
<h4>Poin bahasan</h4><p>Pada keadaan dasar hidrogen (n = 1), spin proton dan elektron sejajar (energi lebih tinggi, F = 1) atau berlawanan arah (lebih rendah, F = 0). Transisi hiperhalus F = 1 ke F = 0 melepaskan foton pada ν<sub>0</sub> = 1.420,40575 MHz (λ<sub>0</sub> = 21,106 cm). Walau peluang transisi spontan kecil (A<sub>10</sub> = 2,869 × 10<sup>−15</sup> s<sup>−1</sup>), kelimpahan hidrogen membuat garis ini mudah diamati.</p>
<h4>Definisi &amp; notasi</h4><p>ν<sub>0</sub> = 1.420,406 MHz: frekuensi diam garis H I; λ<sub>0</sub> = 21,106 cm; A<sub>10</sub> = 2,869 × 10<sup>−15</sup> s<sup>−1</sup> (waktu paruh ~11 juta tahun).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Suhu ekuivalen energi hiperhalus: T<sub>*</sub> = h ν<sub>0</sub> / k<sub>B</sub> ≈ 0,0682 K. 2) T<sub>gas</sub> (~50–8.000 K) jauh melebihi T<sub>*</sub>; tumbukan mengisi tingkat F = 1 sesuai bobot statistik g<sub>1</sub>/g<sub>0</sub> = 3.</p>
<h4>Contoh &amp; latihan</h4><p>Pada awan hidrogen bersuhu T = 70 K, n<sub>1</sub>/n<sub>0</sub> = (g<sub>1</sub>/g<sub>0</sub>) exp(−T<sub>*</sub>/T) = 3 × exp(−0,0682 / 70) = 3 × 0,99903 = 2,997, sehingga sekitar 75% atom siap memancarkan garis 21 cm. Untuk n<sub>H</sub> = 20 cm<sup>−3</sup> dan panjang awan 10 pc (3,086 × 10<sup>19</sup> cm), laju emisi per cm<sup>2</sup> kolom tetap besar. Latihan meniru: Hitung energi foton 21 cm dalam eV menggunakan h = 4,1357 × 10<sup>−15</sup> eV·s dan ν<sub>0</sub> = 1,4204 × 10<sup>9</sup> Hz. Latihan mengubah: Mengapa waktu paruh ~11 juta tahun tidak menghalangi astronom mengamati garis 21 cm dengan mudah?</p>
<h4>Batas Cakupan</h4><p>Pengantar observasional fisika transisi 21 cm, bukan perhitungan QED struktur hiperhalus.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar suhu spin dan transfer radiasi 21 cm pada Subbab B.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 7; Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 8.</p>
</details>
<details>
<summary><h3>B. Suhu Spin, Kedalaman Optis, dan Batas Optis Tipis</h3></summary>
<p><strong>Brief:</strong> Kecerahan garis 21 cm bergantung pada suhu eksitasi spin dan penyerapan kembali foton oleh gas.</p>
<h4>Tujuan</h4><p>Menghubungkan suhu kecerahan teramati T<sub>b</sub>(v) dengan suhu spin T<sub>s</sub> dan kedalaman optis τ<sub>ν</sub>.</p>
<h4>Poin bahasan</h4><p>Dalam limit Rayleigh-Jeans, T<sub>b</sub>(v) = (T<sub>s</sub> − T<sub>bg</sub>)(1 − e<sup>−τ(v)</sup>), dengan T<sub>bg</sub> suhu kontinum latar, misalnya CMB 2,725 K. Untuk gas optis tipis (τ &lt;&lt; 1) dan T<sub>s</sub> &gt;&gt; T<sub>bg</sub>, T<sub>b</sub>(v) ≈ T<sub>s</sub> · τ(v), sebanding dengan jumlah atom sepanjang garis pandang.</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>s</sub>: suhu spin (K); T<sub>bg</sub>: suhu latar (K); τ(v): kedalaman optis pada kecepatan v; batas tipis: τ &lt;&lt; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Terhadap kontinum: ΔT<sub>b</sub>(v) = (T<sub>s</sub> − T<sub>bg</sub>)(1 − e<sup>−τ(v)</sup>). 2) T<sub>s</sub> &gt; T<sub>bg</sub> menghasilkan emisi; T<sub>s</sub> &lt; T<sub>bg</sub> (misalnya gas dingin di depan sumber radio terang) menghasilkan penyerapan.</p>
<h4>Contoh &amp; latihan</h4><p>Awan H I dengan T<sub>s</sub> = 100 K dan kedalaman optis puncak τ = 0,20 diamati terhadap CMB T<sub>bg</sub> = 2,73 K. ΔT<sub>b</sub> = (100 − 2,73)(1 − e<sup>−0,20</sup>) = 97,27 × 0,1813 = 17,6 K (emisi). Di depan kuasar dengan T<sub>bg</sub> = 500 K, ΔT<sub>b</sub> = (100 − 500)(0,1813) = −72,5 K (penyerapan). Latihan meniru: Hitung ΔT<sub>b</sub> jika T<sub>s</sub> = 120 K, T<sub>bg</sub> = 2,73 K, dan τ = 0,10. Latihan mengubah: Pada kondisi apakah garis emisi 21 cm mengalami saturasi sehingga tidak lagi mencerminkan jumlah gas secara linier?</p>
<h4>Batas Cakupan</h4><p>Transfer radiasi radio satu dimensi untuk garis 21 cm, bukan spektrum optik bintang (Buku 13).</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat penurunan kerapatan kolom N<sub>HI</sub> pada Subbab C.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 12; Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 8.</p>
</details>
<details>
<summary><h3>C. Menghitung Kerapatan Kolom dan Massa Gas H I (N<sub>HI</sub>)</h3></summary>
<p><strong>Brief:</strong> Integral profil suhu kecerahan terhadap kecepatan radial menghitung atom hidrogen sepanjang garis pandang.</p>
<h4>Tujuan</h4><p>Menghitung kerapatan kolom N<sub>HI</sub> dan massa gas hidrogen netral M<sub>HI</sub> pada batas optis tipis.</p>
<h4>Poin bahasan</h4><p>Pada kondisi optis tipis (τ &lt;&lt; 1), suhu spin saling meniadakan dalam hubungan τ dan kerapatan kolom. Integrasi ΔT<sub>b</sub>(v) terhadap kecepatan Doppler v (km/s) memberi N<sub>HI</sub> = 1,823 × 10<sup>18</sup> ∫ T<sub>b</sub>(v) dv (cm<sup>−2</sup>). Untuk galaksi tak terpecahkan, fluks terintegrasi ∫ S<sub>ν</sub> dv (Jy·km/s) dan jarak D (Mpc) memberi massa total H I.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>HI</sub>: atom H I per cm<sup>2</sup> sepanjang garis pandang; ∫ T<sub>b</sub> dv: integral garis (K·km/s); D: jarak (Mpc, syarat D &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kolom tipis: N<sub>HI</sub>(cm<sup>−2</sup>) = 1,823 × 10<sup>18</sup> ∫ T<sub>b</sub>(v) dv (v dalam km/s). 2) Massa: M<sub>HI</sub> / M<sub>☉</sub> = 2,356 × 10<sup>5</sup> · D(Mpc)<sup>2</sup> · ∫ S<sub>ν</sub>(v) dv (S<sub>ν</sub> dalam Jy, v dalam km/s).</p>
<h4>Contoh &amp; latihan</h4><p>Awan H I berprofil Gaussian memiliki puncak T<sub>b</sub> = 25 K dan lebar penuh setengah maksimum Δv = 12 km/s; integralnya ∫ T<sub>b</sub> dv = 1,064 × T<sub>b</sub> × Δv = 319,2 K·km/s. Maka N<sub>HI</sub> = 1,823 × 10<sup>18</sup> × 319,2 = 5,82 × 10<sup>20</sup> cm<sup>−2</sup>. Untuk galaksi spiral pada D = 15 Mpc dengan fluks 18 Jy·km/s, M<sub>HI</sub> = 2,356 × 10<sup>5</sup> × 15<sup>2</sup> × 18 = 9,54 × 10<sup>8</sup> M<sub>☉</sub>. Latihan meniru: Hitung M<sub>HI</sub> (dalam M<sub>☉</sub>) untuk galaksi pada jarak D = 10 Mpc dengan fluks terintegrasi ∫ S<sub>ν</sub> dv = 12 Jy·km/s. Latihan mengubah: Apa akibatnya pada estimasi N<sub>HI</sub> jika awan ternyata optis tebal (τ ≈ 2) namun tetap dihitung dengan rumus optis tipis?</p>
<h4>Batas Cakupan</h4><p>Rumus kuantitatif standar untuk gas H I optis tipis, bukan koreksi kedalaman optis kompleks.</p>
<h4>Keterkaitan</h4><p>Menyediakan alat ukur distribusi dan kinematika gas Galaksi pada Subbab D.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 7; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 12.</p>
</details>
<details>
<summary><h3>D. Pemetaan Lengan Spiral dan Kurva Rotasi Bima Sakti</h3></summary>
<p><strong>Brief:</strong> Pergeseran Doppler 21 cm mengungkap kecepatan orbit gas dan menjadi bukti materi gelap.</p>
<h4>Tujuan</h4><p>Menggunakan metode titik singgung dari spektrum H I 21 cm untuk membangun kurva rotasi Bima Sakti.</p>
<h4>Poin bahasan</h4><p>Tata surya berada dalam piringan Bima Sakti, R<sub>0</sub> ≈ 8,2 kpc dari pusat, dengan V<sub>0</sub> ≈ 220–235 km/s. Pada bujur l (0° &lt; l &lt; 90° atau 270° &lt; l &lt; 360°), garis 21 cm memisahkan awan menurut kecepatan radial. Kecepatan maksimum v<sub>r,maks</sub> berasal dari titik singgung pada R = R<sub>0</sub> |sin l|; hasilnya menunjukkan kurva rotasi tetap datar di luar piringan optik.</p>
<h4>Definisi &amp; notasi</h4><p>l: bujur Galaksi (derajat); R<sub>0</sub> ≈ 8,2 kpc: jarak Matahari ke pusat; V<sub>0</sub>: rotasi lokal; v<sub>r,maks</sub>: kecepatan radial ekstrem pada l.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jarak titik singgung: R = R<sub>0</sub> |sin l| (0° &lt; l &lt; 90°). 2) Rotasi pada R: V(R) = v<sub>r,maks</sub> + V<sub>0</sub> sin l (kuadran I, 0° &lt; l &lt; 90°).</p>
<h4>Contoh &amp; latihan</h4><p>Pada l = 30° (kuadran I), R<sub>0</sub> = 8,2 kpc dan V<sub>0</sub> = 220 km/s; spektrum menunjukkan v<sub>r,maks</sub> = +105 km/s. Jarak titik singgung R = 8,2 × sin(30°) = 4,1 kpc. Kecepatan rotasi pada R = 4,1 kpc ialah V(4,1 kpc) = 105 + 220 × sin(30°) = 105 + 110 = 215 km/s. Latihan meniru: Hitung R (kpc) dan V(R) untuk bujur l = 45° jika terukur v<sub>r,maks</sub> = +68 km/s (pakai R<sub>0</sub> = 8,2 kpc, V<sub>0</sub> = 220 km/s). Latihan mengubah: Mengapa metode titik singgung tidak dapat digunakan untuk menentukan R pada kuadran II dan III (90° &lt; l &lt; 270°)?</p>
<h4>Batas Cakupan</h4><p>Metode kinematika H I pengantar dengan rotasi sirkular sederhana, bukan pemodelan non-sirkular bar Galaksi.</p>
<h4>Keterkaitan</h4><p>Menjembatani kinematika Bima Sakti dengan survei H I galaksi lain pada Subbab E.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 14; James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 7.</p>
</details>
<details>
<summary><h3>E. Survei H I Ekstragalaksi dan Hubungan Tully-Fisher</h3></summary>
<p><strong>Brief:</strong> Profil 21 cm bertanduk ganda galaksi spiral jauh mengukur kecepatan rotasi dan jarak kosmis.</p>
<h4>Tujuan</h4><p>Menjelaskan profil tanduk ganda H I galaksi luar dan penggunaannya dalam hubungan Tully-Fisher.</p>
<h4>Poin bahasan</h4><p>Berkas teleskop radio tunggal yang mengamati seluruh piringan spiral jauh merekam gas yang mendekat dan menjauh pada kurva rotasi datar sebagai profil bertanduk ganda (double-horned profile). Lebar pada 20% atau 50% puncak (W<sub>50</sub>), dikoreksi inklinasi i, memberi v<sub>maks</sub> = W<sub>50</sub> / (2 sin i). Hubungan Tully-Fisher mengaitkan v<sub>maks</sub> dengan luminositas galaksi.</p>
<h4>Definisi &amp; notasi</h4><p>W<sub>50</sub>: lebar garis pada 50% puncak (km/s); i: inklinasi (0° muka, 90° samping; sin i &gt; 0); z = (ν<sub>0</sub> − ν<sub>obs</sub>)/ν<sub>obs</sub> (ν<sub>obs</sub> &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kecepatan terkoreksi: v<sub>maks</sub> = W<sub>50</sub> / (2 sin i) (sin i &gt; 0). 2) Pergeseran merah H I: z = (1.420,406 − ν<sub>obs</sub>) / ν<sub>obs</sub> (ν<sub>obs</sub> &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Galaksi dengan i = 60° memiliki ν<sub>obs</sub> = 1.400,0 MHz dan W<sub>50</sub> = 346 km/s. Pergeseran merahnya z = (1.420,406 − 1.400,0) / 1.400,0 = 0,01458 (kecepatan resesi cz ≈ 4.370 km/s). Kecepatan rotasi maksimum v<sub>maks</sub> = 346 / (2 × sin 60°) = 346 / 1,732 = 199,8 km/s; hubungan Tully-Fisher memberi estimasi luminositas dan jarak. Latihan meniru: Hitung v<sub>maks</sub> untuk galaksi dengan W<sub>50</sub> = 280 km/s dan inklinasi i = 45°. Latihan mengubah: Mengapa koreksi inklinasi menjadi sangat tidak akurat untuk galaksi yang hampir tampak muka (i &lt; 15°)?</p>
<h4>Batas Cakupan</h4><p>Prinsip spektroskopi H I ekstragalaksi, bukan survei katalog optik-IR skala besar (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menutup bahasan garis atom H I sebelum beralih ke garis molekul radio pada Bab 10.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 7; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 16.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Garis Molekul Radio, Maser Astrofisika, dan Garis Rekombinasi</h2></summary>
<p><strong>Catatan:</strong> Di luar hidrogen netral, transisi rotasi molekul di pita milimeter dan garis rekombinasi radio melacak awan dingin pembentuk bintang dan daerah terionisasi.</p>
<details>
<summary><h3>A. Molekul CO (115,27 GHz) sebagai Pelacak Hidrogen Molekuler (H<sub>2</sub>)</h3></summary>
<p><strong>Brief:</strong> H<sub>2</sub> simetris tidak memancar di awan dingin 10 K, sehingga dilacak melalui karbon monoksida (CO).</p>
<h4>Tujuan</h4><p>Menjelaskan ketiadaan transisi dipol listrik H<sub>2</sub> dan peran garis rotasi CO(1-0) sebagai pelacak.</p>
<h4>Poin bahasan</h4><p>H<sub>2</sub> diatomik homonuklir simetris memiliki momen dipol listrik permanen nol. Transisi kuadrupol terendahnya memerlukan energi setara ~510 K, jauh di atas suhu awan dingin (10–20 K). CO asimetris memiliki momen dipol 0,11 Debye; transisi rotasi J = 1 → 0 pada 115,271 GHz (λ = 2,60 mm), dengan suhu eksitasi 5,5 K, mudah dirangsang tumbukan H<sub>2</sub>.</p>
<h4>Definisi &amp; notasi</h4><p>J: bilangan kuantum rotasi; ν<sub>CO(1-0)</sub> = 115,271 GHz; E<sub>1</sub>/k<sub>B</sub> = 5,53 K: energi J = 1 di atas dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Frekuensi transisi rotor linier kaku: ν<sub>J→J−1</sub> = 2 B<sub>rot</sub> J (B<sub>rot</sub>: konstanta rotasi). 2) Dari ν<sub>1→0</sub> = 115,27 GHz, diperoleh ν<sub>2→1</sub> ≈ 230,54 GHz dan ν<sub>3→2</sub> ≈ 345,80 GHz.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan B<sub>rot</sub> CO = 57,636 GHz, J = 1 → 0 berada pada 2 × 57,636 × 1 = 115,272 GHz (λ = 2,60 mm), sedangkan J = 2 → 1 pada 2 × 57,636 × 2 = 230,544 GHz (λ = 1,30 mm). Energi eksitasi J = 2 ialah E<sub>2</sub>/k<sub>B</sub> = 3 × 5,53 = 16,6 K, terjangkau di awan hangat 20–50 K. Latihan meniru: Hitung perkiraan frekuensi transisi J = 3 → 2 molekul CO menggunakan pendekatan rotor kaku (B<sub>rot</sub> = 57,636 GHz). Latihan mengubah: Mengapa molekul isotopolog <sup>13</sup>CO (110,20 GHz) sering dipakai bersama <sup>12</sup>CO (115,27 GHz)?</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip pelacakan CO di radio milimeter, bukan kimia kuantum molekul kompleks.</p>
<h4>Keterkaitan</h4><p>Menyiapkan konversi intensitas CO menjadi massa awan melalui faktor X<sub>CO</sub> pada Subbab B.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 5; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 14.</p>
</details>
<details>
<summary><h3>B. Faktor Konversi X<sub>CO</sub> dan Penentuan Massa Awan Molekul</h3></summary>
<p><strong>Brief:</strong> Meski CO(1-0) umumnya optis tebal, intensitas terintegrasinya berkorelasi dengan massa awan molekul raksasa.</p>
<h4>Tujuan</h4><p>Menghitung kerapatan kolom H<sub>2</sub> dan massa awan menggunakan faktor empiris X<sub>CO</sub>.</p>
<h4>Poin bahasan</h4><p>Garis <sup>12</sup>CO(1-0) hampir selalu optis tebal di awan molekul raksasa (GMC). Namun, gumpalan dengan kecepatan berbeda memungkinkan radiasi lolos, sementara lebar garis mencerminkan massa virial awan. Secara empiris di Bima Sakti, N(H<sub>2</sub>) sebanding dengan W<sub>CO</sub> = ∫ T<sub>b</sub> dv melalui X<sub>CO</sub> ≈ 2,0 × 10<sup>20</sup> cm<sup>−2</sup> (K·km/s)<sup>−1</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>W<sub>CO</sub> = ∫ T<sub>b</sub>(v) dv (K·km/s); X<sub>CO</sub> ≈ 2,0 × 10<sup>20</sup> cm<sup>−2</sup> (K·km/s)<sup>−1</sup>; μ<sub>He</sub> = 1,36: koreksi massa helium.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kerapatan kolom: N(H<sub>2</sub>) = X<sub>CO</sub> · W<sub>CO</sub>. 2) Massa gas molekul pada luasan A<sub>awan</sub> (cm<sup>2</sup>): M<sub>mol</sub> = μ<sub>He</sub> · 2 m<sub>H</sub> · N(H<sub>2</sub>) · A<sub>awan</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Awan dengan luas proyeksi A<sub>awan</sub> = 100 pc<sup>2</sup> (9,52 × 10<sup>38</sup> cm<sup>2</sup>) dan W<sub>CO</sub> rata-rata = 15 K·km/s memiliki N(H<sub>2</sub>) = 2,0 × 10<sup>20</sup> × 15 = 3,0 × 10<sup>21</sup> cm<sup>−2</sup>. Massa H<sub>2</sub> efektif termasuk helium ialah 1,36 × 2 × 1,6735 × 10<sup>−27</sup> kg = 4,55 × 10<sup>−27</sup> kg. Maka M<sub>mol</sub> = 4,55 × 10<sup>−27</sup> × 3,0 × 10<sup>21</sup> × 9,52 × 10<sup>38</sup> = 1,30 × 10<sup>34</sup> kg ≈ 6.530 M<sub>☉</sub>. Latihan meniru: Hitung N(H<sub>2</sub>) untuk W<sub>CO</sub> = 24 K·km/s dengan X<sub>CO</sub> standar. Latihan mengubah: Mengapa nilai X<sub>CO</sub> cenderung lebih tinggi di galaksi kerdil bermetalisitas rendah?</p>
<h4>Batas Cakupan</h4><p>Fokus pada aplikasi X<sub>CO</sub> standar, bukan pemodelan LVG (Large Velocity Gradient) non-LTE.</p>
<h4>Keterkaitan</h4><p>Menyambung ke pelacakan gas panas dan terionisasi melalui garis rekombinasi radio pada Subbab C.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 5 &amp; 19; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 14.</p>
</details>
<details>
<summary><h3>C. Garis Rekombinasi Radio (RRL) di Daerah H II</h3></summary>
<p><strong>Brief:</strong> Rekombinasi elektron dan proton pada n ~ 100 menghasilkan gelombang radio melalui lompatan kecil antar-tingkat.</p>
<h4>Tujuan</h4><p>Menjelaskan asal Hnα dan penggunaannya mengukur kecepatan serta suhu elektron daerah H II yang terhalang debu.</p>
<h4>Poin bahasan</h4><p>Di sekitar bintang muda masif, elektron bebas berekombinasi ke tingkat tinggi (n = 40 hingga n = 250), lalu turun bertahap. Transisi Δn = 1, disebut Hnα, misalnya H109α dari n = 110 ke n = 109, memancarkan radio sentimeter hingga milimeter. RRL menembus debu tebal, tidak seperti garis Hα optik, sehingga dapat mengukur kecepatan dan suhu elektron T<sub>e</sub>.</p>
<h4>Definisi &amp; notasi</h4><p>Hnα: transisi n + 1 → n pada hidrogen; R<sub>H</sub> = 3,28805 × 10<sup>15</sup> Hz: konstanta Rydberg; syarat n ≥ 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Frekuensi rekombinasi: ν<sub>n</sub> = R<sub>H</sub> · [1/n<sup>2</sup> − 1/(n + 1)<sup>2</sup>] ≈ 2 R<sub>H</sub> / n<sup>3</sup> (n &gt;&gt; 1). 2) Rasio garis terhadap kontinum memberi T<sub>e</sub> (tipikal ~7.000–10.000 K).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk H109α (n = 109 ke 110), frekuensi eksak ialah ν = 3,28805 × 10<sup>15</sup> × (1/109<sup>2</sup> − 1/110<sup>2</sup>) = 3,28805 × 10<sup>15</sup> × (8,4168 × 10<sup>−5</sup> − 8,2645 × 10<sup>−5</sup>) = 5,0089 GHz (λ = 5,99 cm), di pita C radio. Pendekatan 2 R<sub>H</sub> / n<sup>3</sup> memberi 6,576 × 10<sup>15</sup> / 109<sup>3</sup> = 5,078 GHz (selisih ~1,4%). Latihan meniru: Hitung frekuensi eksak garis rekombinasi H92α (n = 92 ke 93) dalam GHz. Latihan mengubah: Mengapa RRL lebih unggul daripada garis optik Hα untuk memetakan daerah H II di piringan dalam Bima Sakti?</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip RRL di daerah H II, bukan pelebaran Stark pada n sangat besar.</p>
<h4>Keterkaitan</h4><p>Melengkapi spektrum emisi dengan penyerapan dan pengukuran medan magnet pada Subbab D.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 7; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 13.</p>
</details>
<details>
<summary><h3>D. Spektroskopi Penyerapan 21 cm dan Efek Zeeman Radio</h3></summary>
<p><strong>Brief:</strong> Pemisahan spektrum oleh medan magnet memberi cara langsung mengukur kuat medan magnet awan antarbintang.</p>
<h4>Tujuan</h4><p>Menjelaskan pemisahan H I dingin melalui penyerapan latar terang dan pengukuran medan magnet lewat efek Zeeman.</p>
<h4>Poin bahasan</h4><p>Di depan kontinum radio terang, seperti kuasar atau daerah H II, H I dingin membentuk garis penyerapan tajam. Medan sejajar garis pandang B<sub>||</sub> memecah tingkat F = 1 menjadi tiga sub-tingkat dan garis 21 cm menjadi dua komponen terpolarisasi sirkular berlawanan, RCP dan LCP, dengan selisih Δν<sub>Z</sub>. Selisih kurva Stokes V (RCP − LCP) berbanding lurus dengan B<sub>||</sub>.</p>
<h4>Definisi &amp; notasi</h4><p>B<sub>||</sub>: medan sejajar garis pandang (μG); Δν<sub>Z</sub> = 2,8 Hz/μG · B<sub>||</sub> untuk H I 21 cm; Stokes V = I<sub>RCP</sub> − I<sub>LCP</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pemisahan Zeeman H I: Δν<sub>Z</sub>(Hz) = 2,8 · B<sub>||</sub>(μG). 2) Selisih kecepatan ekuivalen: Δv<sub>Z</sub>(m/s) = c · Δν<sub>Z</sub> / ν<sub>0</sub> (ν<sub>0</sub> = 1,4204 × 10<sup>9</sup> Hz).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk medan garis pandang B<sub>||</sub> = 20 μG, pemisahan RCP dan LCP ialah Δν<sub>Z</sub> = 2,8 × 20 = 56 Hz. Ini setara Δv<sub>Z</sub> = 2,9979 × 10<sup>8</sup> × 56 / (1,4204 × 10<sup>9</sup>) = 11,8 m/s (0,0118 km/s), jauh di bawah lebar termal garis (~1–3 km/s). Karena itu, pengukuran memerlukan profil diferensial Stokes V yang presisi. Latihan meniru: Hitung pemisahan frekuensi Δν<sub>Z</sub> (Hz) dan Δv<sub>Z</sub> (m/s) untuk medan magnet B<sub>||</sub> = 50 μG pada garis 21 cm. Latihan mengubah: Mengapa pengukuran efek Zeeman pada garis OH (1,665 GHz) lebih mudah dideteksi daripada pada garis H I 21 cm?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengukuran Zeeman radio, bukan penurunan mekanika kuantum faktor Landé.</p>
<h4>Keterkaitan</h4><p>Menekankan pentingnya kalibrasi skala kecepatan presisi pada Subbab E.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 12; Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 8.</p>
</details>
<details>
<summary><h3>E. Kalibrasi Kecepatan Doppler dan Kerangka Local Standard of Rest (LSR)</h3></summary>
<p><strong>Brief:</strong> Rotasi dan orbit Bumi menggeser frekuensi garis harian, sehingga spektrum perlu dikalibrasi ke kerangka standar.</p>
<h4>Tujuan</h4><p>Mengonversi frekuensi radio menjadi kecepatan Doppler dan menjelaskan koreksi ke kerangka LSR.</p>
<h4>Poin bahasan</h4><p>Pengamat bergerak karena rotasi Bumi (~0,46 km/s di ekuator), revolusi mengelilingi Matahari (~29,8 km/s), serta gerak khusus Matahari (~20 km/s menuju Hercules). Agar pengamatan antarbulan dapat dibandingkan, kecepatan toposentris dikoreksi ke Local Standard of Rest (LSR), kerangka yang mengikuti orbit melingkar rata-rata di sekitar pusat Galaksi.</p>
<h4>Definisi &amp; notasi</h4><p>v<sub>rad</sub> = c · (ν<sub>0</sub> − ν<sub>obs</sub>) / ν<sub>0</sub>: konvensi radio, dengan syarat ν<sub>0</sub> &gt; 0; LSR: kerangka standar lokal Galaksi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Konvensi radio (v &lt;&lt; c): v<sub>radio</sub> = c · (ν<sub>0</sub> − ν<sub>obs</sub>) / ν<sub>0</sub> (ν<sub>0</sub> &gt; 0). 2) LSR: v<sub>LSR</sub> = v<sub>topo</sub> + Δv<sub>rot</sub> + Δv<sub>orb</sub> + Δv<sub>pec</sub> (proyeksi ke target).</p>
<h4>Contoh &amp; latihan</h4><p>Pada 14 Juni, garis CO(1-0) (ν<sub>0</sub> = 115,2712 GHz) teramati pada ν<sub>obs</sub> = 115,2597 GHz, memberi v<sub>topo</sub> = 299.792 × (115,2712 − 115,2597) / 115,2712 = +29,91 km/s. Jika Bumi menjauhi sumber sehingga Δv<sub>orb</sub> = −18,40 km/s, dan gerak khusus Matahari menuju sumber +5,10 km/s membuat v<sub>helio</sub> bergeser −5,10 km/s sehingga koreksinya Δv<sub>pec</sub> = +5,10 km/s, maka v<sub>LSR</sub> = 29,91 − 18,40 + 5,10 = +16,61 km/s. Latihan meniru: Hitung v<sub>radio</sub> (km/s) jika garis H I 1.420,406 MHz teramati pada 1.420,264 MHz. Latihan mengubah: Apa perbedaan konvensi kecepatan radio dan konvensi kecepatan optik?</p>
<h4>Batas Cakupan</h4><p>Fokus pada konvensi kecepatan radio dan LSR praktis, bukan algoritma ephemeris JPL penuh.</p>
<h4>Keterkaitan</h4><p>Menyiapkan interpretasi profil garis kompleks dari aliran gas pada Subbab F.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 7; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 12.</p>
</details>
<details>
<summary><h3>F. Menafsirkan Profil Garis: Inversi P Cygni, Sayap Kecepatan, dan Outflow</h3></summary>
<p><strong>Brief:</strong> Profil spektrum molekul merekam gerak gas, termasuk keruntuhan menuju protobintang dan semburan keluar.</p>
<h4>Tujuan</h4><p>Mengidentifikasi tanda outflow bipolar dan keruntuhan gravitasi (infall) pada profil garis molekul radio.</p>
<h4>Poin bahasan</h4><p>Awan tenang menghasilkan garis Gaussian simetris. Di sekitar bintang muda, semburan bipolar berkecepatan tinggi membentuk sayap lebar pada kedua sisi puncak; peta spasial memisahkannya menjadi lobus biru (mendekat) dan merah (menjauh). Materi runtuh yang menyerap emisi sisi depan menghasilkan profil P Cygni terbalik, dengan puncak biru lebih terang daripada merah.</p>
<h4>Definisi &amp; notasi</h4><p>Sayap garis: emisi rendah pada |v − v<sub>LSR</sub>| &gt; 5–50 km/s; P Cygni terbalik: puncak biru &gt; merah akibat self-absorption.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Momentum outflow dari massa sayap M<sub>wing</sub> dan Δv = |v − v<sub>LSR</sub>|: P<sub>out</sub> = Σ M<sub>wing</sub> · Δv. 2) Rasio puncak biru terhadap merah membantu mendiagnosis infall.</p>
<h4>Contoh &amp; latihan</h4><p>Spektrum CO(2-1) protobintang dengan v<sub>LSR</sub> = +8,0 km/s memiliki inti sempit (FWHM 2,5 km/s) dan sayap dari −22 km/s hingga +38 km/s. Kecepatan maksimum outflow ialah Δv<sub>maks</sub> = 38 − 8,0 = 30 km/s. Jika lobus biru bermassa 0,4 M<sub>☉</sub> dengan Δv rata-rata 12 km/s, momentumnya P = 0,4 × 12 = 4,8 M<sub>☉</sub>·km/s. Latihan meniru: Tentukan rentang kecepatan relatif Δv untuk sayap merah jika v<sub>LSR</sub> = +12 km/s dan sayap membentang hingga +45 km/s. Latihan mengubah: Mengapa pengamatan garis optis tipis (seperti C<sup>18</sup>O) diperlukan untuk memastikan bahwa asimetri puncak ganda berasal dari penyerapan diri dan bukan dua awan terpisah?</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi kinematis profil molekul radio, bukan simulasi hidrodinamika jet protobintang.</p>
<h4>Keterkaitan</h4><p>Menutup spektroskopi garis sebelum pembahasan emisi kontinum radio pada Bab 11.</p>
<p><strong>Sumber:</strong> Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 14; Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Mekanisme Emisi Kontinum Radio: Termal Bremsstrahlung dan Sinkrotron</h2></summary>
<p><strong>Catatan:</strong> Spektrum kontinu radio memisahkan plasma panas yang memancar secara termal dari elektron berkecepatan cahaya yang berpilin di medan magnet.</p>
<details>
<summary><h3>A. Radiasi Termal Free-Free (Bremsstrahlung) di Daerah H II</h3></summary>
<p><strong>Brief:</strong> Elektron bebas yang dibelokkan ion positif di nebula panas memancarkan kontinum radio tanpa garis spektrum.</p>
<h4>Tujuan</h4><p>Menjelaskan emisi free-free termal dan perubahan spektrum dari optis tebal ke tipis.</p>
<h4>Poin bahasan</h4><p>Di daerah H II bersuhu T<sub>e</sub> ~ 10<sup>4</sup> K, elektron bebas dipercepat Coulomb saat melintasi ion H<sup>+</sup>, tanpa tertangkap, lalu memancarkan Bremsstrahlung. Pada frekuensi rendah, τ<sub>ff</sub> ∝ ν<sup>−2,1</sup> &gt;&gt; 1 dan spektrum Rayleigh-Jeans S<sub>ν</sub> ∝ ν<sup>+2</sup>. Di atas frekuensi belok ν<sub>t</sub> saat τ<sub>ff</sub> ≈ 1, spektrum hampir datar: S<sub>ν</sub> ∝ ν<sup>−0,1</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>EM = ∫ n<sub>e</sub><sup>2</sup> dl (pc·cm<sup>−6</sup>): ukuran emisi; τ<sub>ff</sub>: kedalaman optis free-free; T<sub>e</sub>: suhu elektron (K, T<sub>e</sub> &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kedalaman optis radio: τ<sub>ff</sub> ≈ 8,235 × 10<sup>−2</sup> · T<sub>e</sub><sup>−1,35</sup> · ν(GHz)<sup>−2,1</sup> · EM (T<sub>e</sub> &gt; 0, ν &gt; 0). 2) Frekuensi turnover ν<sub>t</sub> memenuhi τ<sub>ff</sub> = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Daerah H II kompak memiliki T<sub>e</sub> = 10.000 K dan EM = 1,0 × 10<sup>7</sup> pc·cm<sup>−6</sup>. Pada ν = 5,0 GHz, τ<sub>ff</sub> ≈ 8,235 × 10<sup>−2</sup> × (10<sup>4</sup>)<sup>−1,35</sup> × 5,0<sup>−2,1</sup> × 10<sup>7</sup> = 8,235 × 10<sup>−2</sup> × 3,981 × 10<sup>−6</sup> × 0,03405 × 10<sup>7</sup> = 0,112 (optis tipis). Turnover saat τ<sub>ff</sub> = 1 terjadi pada ν<sub>t</sub> = (0,112 × 5,0<sup>2,1</sup>)<sup>1/2,1</sup> = 1,76 GHz. Latihan meniru: Hitung τ<sub>ff</sub> pada ν = 1,4 GHz untuk daerah H II dengan T<sub>e</sub> = 8.000 K dan EM = 5,0 × 10<sup>5</sup> pc·cm<sup>−6</sup>. Latihan mengubah: Mengapa suhu kecerahan T<sub>b</sub> suatu nebula termal tidak pernah dapat melebihi suhu elektron fisisnya T<sub>e</sub>?</p>
<h4>Batas Cakupan</h4><p>Membahas interpretasi spektrum Bremsstrahlung, bukan penurunan penampang lintang kuantum faktor Gaunt.</p>
<h4>Keterkaitan</h4><p>Menyiapkan klasifikasi kuantitatif dengan indeks spektral α pada Subbab B.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 4; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 10.</p>
</details>
<details>
<summary><h3>B. Indeks Spektral Radio (α) sebagai Diagnostik Sumber</h3></summary>
<p><strong>Brief:</strong> Fluks pada dua frekuensi radio dapat membedakan jenis mesin fisis sumber.</p>
<h4>Tujuan</h4><p>Menghitung indeks spektral α dari dua fluks radio untuk mengklasifikasikan sumber termal dan non-termal.</p>
<h4>Poin bahasan</h4><p>Kerapatan fluks kontinum radio dimodelkan S<sub>ν</sub> ∝ ν<sup>α</sup>. α ≈ +2,0 menandakan benda hitam Rayleigh-Jeans atau free-free optis tebal, seperti bintang angin padat atau planet; α ≈ −0,1 menandakan free-free optis tipis di daerah H II; α ≈ −0,7 hingga −1,0 menandakan sinkrotron pada sisa supernova atau galaksi aktif; α &lt; −1,5 sering menandakan pulsar atau galaksi radio ber-redshift amat tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>α = ln(S<sub>2</sub> / S<sub>1</sub>) / ln(ν<sub>2</sub> / ν<sub>1</sub>): indeks spektral (S<sub>1</sub> &gt; 0, S<sub>2</sub> &gt; 0, ν<sub>1</sub> &gt; 0, ν<sub>2</sub> &gt; 0, ν<sub>1</sub> ≠ ν<sub>2</sub>).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Indeks spektral: α = log<sub>10</sub>(S<sub>2</sub> / S<sub>1</sub>) / log<sub>10</sub>(ν<sub>2</sub> / ν<sub>1</sub>). 2) Prediksi fluks frekuensi ketiga: S<sub>3</sub> = S<sub>1</sub> (ν<sub>3</sub> / ν<sub>1</sub>)<sup>α</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Sumber tak dikenal memiliki S<sub>1</sub> = 120 mJy pada ν<sub>1</sub> = 1,4 GHz dan S<sub>2</sub> = 45 mJy pada ν<sub>2</sub> = 5,0 GHz. Indeksnya α = log<sub>10</sub>(45 / 120) / log<sub>10</sub>(5,0 / 1,4) = (−0,4260) / (0,5528) = −0,77. Nilai α ≈ −0,77 menunjukkan dominasi radiasi sinkrotron non-termal, bukan daerah H II. Latihan meniru: Hitung indeks spektral α untuk sumber dengan S<sub>1</sub> = 15 mJy di 1,4 GHz dan S<sub>2</sub> = 13,2 mJy di 5,0 GHz, lalu tentukan jenis emisinya. Latihan mengubah: Bagaimana bentuk spektrum komposit sebuah galaksi pembentuk bintang yang memiliki emisi sinkrotron sekaligus free-free?</p>
<h4>Batas Cakupan</h4><p>Membahas indeks spektral radio dua-titik, bukan analisis Bayesian kurva multi-komponen.</p>
<h4>Keterkaitan</h4><p>Menjembatani klasifikasi empiris menuju fisika sinkrotron pada Subbab C.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 4 &amp; 5; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 2.</p>
</details>
<details>
<summary><h3>C. Radiasi Sinkrotron Relativistik di Sisa Supernova dan Jet AGN</h3></summary>
<p><strong>Brief:</strong> Elektron berenergi GeV dari gelombang kejut supernova atau lubang hitam berputar pada medan magnet dan memancarkan radio.</p>
<h4>Tujuan</h4><p>Menjelaskan spektrum hukum pangkat sinkrotron dari elektron relativistik dengan distribusi N(E) ∝ E<sup>−p</sup>.</p>
<h4>Poin bahasan</h4><p>Partikel bermuatan dengan γ &gt;&gt; 1 yang berpilin dalam medan magnet B memancarkan radiasi sekitar frekuensi kritis ν<sub>c</sub> ∝ γ<sup>2</sup> B. Untuk elektron dengan N(E) dE ∝ E<sup>−p</sup> dE, biasanya p ≈ 2,4 dari akselerasi kejut Fermi, superposisi emisi menghasilkan indeks sinkrotron α = −(p − 1) / 2.</p>
<h4>Definisi &amp; notasi</h4><p>γ = E / (m<sub>e</sub> c<sup>2</sup>): faktor Lorentz; p: indeks distribusi energi elektron; α = −(p − 1)/2; ν<sub>maks</sub> ≈ 0,29 ν<sub>c</sub>: frekuensi puncak spektrum satu elektron.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hubungkan indeks energi p dengan indeks spektral radio α: p = 1 − 2 α. 2) Frekuensi puncak spektrum sinkrotron satu elektron: ν<sub>maks</sub>(MHz) ≈ 4,2 · B(μG) · E(GeV)<sup>2</sup> (sudut pitch rata-rata, dengan ν<sub>maks</sub> ≈ 0,29 ν<sub>c</sub>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada sisa supernova dengan B = 100 μG, elektron berenergi E = 2,0 GeV memancarkan puncak spektrumnya di ν<sub>maks</sub> ≈ 4,2 × 100 × 2,0<sup>2</sup> = 1.680 MHz = 1,68 GHz. Jika indeks spektral sisa supernova tersebut α = −0,65, maka indeks distribusi energi elektronnya adalah p = 1 − 2(−0,65) = 2,30. Latihan meniru: Hitung indeks energi elektron p untuk jet AGN dengan α = −0,80. Latihan mengubah: Mengapa spektrum sinkrotron di frekuensi sangat tinggi (&gt; puluhan GHz) sering melengkung ke bawah?</p>
<h4>Batas Cakupan</h4><p>Membahas hubungan spektrum sinkrotron dan energi elektron, bukan elektrodinamika relativistik penuh.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan batas kerapatan energi melalui Synchrotron Self-Absorption pada Subbab D.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 5; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 2.</p>
</details>
<details>
<summary><h3>D. Synchrotron Self-Absorption (SSA) dan Batas Suhu Kecerahan</h3></summary>
<p><strong>Brief:</strong> Sumber sinkrotron padat menyerap fotonnya sendiri pada frekuensi rendah, membentuk puncak spektrum terbalik.</p>
<h4>Tujuan</h4><p>Menjelaskan SSA dan spektrum yang naik seperti ν<sup>+2,5</sup> pada frekuensi rendah.</p>
<h4>Poin bahasan</h4><p>Seperti plasma termal menyerap foton free-free, elektron relativistik dalam sumber sinkrotron kompak, misalnya inti kuasar atau supernova muda, menyerap kembali foton sinkrotron. Karena γ ∝ ν<sup>1/2</sup>, suhu efektif naik bersama frekuensi. Pada rezim SSA optis tebal, fluks mengikuti S<sub>ν</sub> ∝ ν<sup>+5/2</sup>, lebih curam daripada ν<sup>2</sup> benda hitam.</p>
<h4>Definisi &amp; notasi</h4><p>ν<sub>SSA</sub>: frekuensi puncak saat kedalaman optis SSA ~1; T<sub>b,maks</sub> ≈ 10<sup>12</sup> K: batas Compton terbalik sumber sinkrotron stasioner.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Rezim SSA optis tebal: α = +2,5. 2) Estimasi medan magnet dari ν<sub>p</sub> (GHz), S<sub>p</sub> (Jy), dan θ (mas): B ∝ θ<sup>4</sup> ν<sub>p</sub><sup>5</sup> S<sub>p</sub><sup>−2</sup> (S<sub>p</sub> &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Inti galaksi aktif kompak (Gigahertz-Peaked Spectrum) naik dari 0,15 Jy di 0,5 GHz menjadi 0,85 Jy di 1,0 GHz, dengan α = log<sub>10</sub>(0,85/0,15) / log<sub>10</sub>(2) = +2,50; spektrum memuncak di 2,5 GHz lalu turun dengan α = −0,75 di atas 5 GHz. Kemiringan rendah +2,50 mencirikan SSA dan membatasi ukuran sudut inti pada skala milidetik busur. Latihan meniru: Jika sebuah sumber SSA memiliki fluks 0,20 Jy di 1,0 GHz, perkirakan fluksnya di 2,0 GHz selama masih berada di rezim optis tebal (α = +2,5). Latihan mengubah: Bagaimana cara membedakan kemiringan optis tebal SSA (ν<sup>2,5</sup>) dari free-free optis tebal (ν<sup>2,0</sup>) secara observasional?</p>
<h4>Batas Cakupan</h4><p>Membahas ciri spektrum SSA dan batas suhu kecerahan ~10<sup>12</sup> K, bukan penurunan koefisien absorpsi Einstein elektron relativistik.</p>
<h4>Keterkaitan</h4><p>Melengkapi analisis kontinum radio dengan polarisasi dan efek medan magnet pada Subbab E.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 5; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 16.</p>
</details>
<details>
<summary><h3>E. Polarisasi Linier Sinkrotron dan Rotasi Faraday</h3></summary>
<p><strong>Brief:</strong> Rotasi polarisasi gelombang sinkrotron radio mengungkap kerapatan elektron dan medan magnet antarbintang.</p>
<h4>Tujuan</h4><p>Menghitung Rotation Measure (RM) dari perubahan sudut polarisasi terhadap panjang gelombang kuadrat (λ<sup>2</sup>).</p>
<h4>Poin bahasan</h4><p>Elektron yang berpilin pada medan teratur menghasilkan sinkrotron terpolarisasi linier hingga ~70%. Saat melintasi plasma antarbintang bermedan B<sub>||</sub>, perbedaan indeks bias komponen sirkular kiri dan kanan memutar sudut χ sebanding λ<sup>2</sup>. Rotasi Faraday ini memiliki kemiringan RM, yang mengukur integral n<sub>e</sub> B<sub>||</sub> sepanjang garis pandang.</p>
<h4>Definisi &amp; notasi</h4><p>χ(λ) = χ<sub>0</sub> + RM · λ<sup>2</sup>: sudut polarisasi (rad); RM = 0,812 ∫ n<sub>e</sub>(cm<sup>−3</sup>) B<sub>||</sub>(μG) dl(pc) (rad/m<sup>2</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>1) RM dari dua sudut polarisasi: RM = (χ<sub>2</sub> − χ<sub>1</sub>) / (λ<sub>2</sub><sup>2</sup> − λ<sub>1</sub><sup>2</sup>) (λ<sub>1</sub> ≠ λ<sub>2</sub>). 2) Medan rata-rata sejajar jika DM diketahui: &lt;B<sub>||</sub>&gt;(μG) = 1,232 · RM / DM (DM &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Lobus radio pada λ<sub>1</sub> = 0,06 m (5 GHz) dan λ<sub>2</sub> = 0,21 m (1,4 GHz) memiliki χ<sub>1</sub> = 0,40 rad dan χ<sub>2</sub> = 2,42 rad; ambiguitas nπ teratasi dari pita rapat. RM = (2,42 − 0,40) / (0,21<sup>2</sup> − 0,06<sup>2</sup>) = 2,02 / (0,0441 − 0,0036) = +49,9 rad/m<sup>2</sup>. Nilai positif menandakan medan magnet rata-rata mengarah menuju pengamat. Latihan meniru: Hitung RM (rad/m<sup>2</sup>) jika χ berubah sebesar +1,20 rad antara λ<sub>1</sub> = 0,10 m dan λ<sub>2</sub> = 0,20 m. Latihan mengubah: Apa yang terjadi pada sinyal polarisasi teleskop berkas lebar jika arah medan magnet di dalam sumber berubah-ubah acak di dalam berkas (beam depolarization)?</p>
<h4>Batas Cakupan</h4><p>Membahas pemetaan medan magnet kosmis melalui Rotasi Faraday, bukan tensor dielektrik plasma dingin (cabang Elektromagnetisme).</p>
<h4>Keterkaitan</h4><p>Menghubungkan RM langsung dengan Dispersion Measure (DM) pada pengamatan pulsar di Bab 12.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 5; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 11.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Pulsar dan Transien Radio Cepat</h2></summary>
<p><strong>Catatan:</strong> Bintang neutron berotasi cepat menyapu langit dengan berkas radio bak mercusuar, menjadikan medium antarbintang sebagai prisma waktu bagi sinyal kosmis.</p>
<details>
<summary><h3>A. Mekanisme Emisi Mercusuar Pulsar dan Profil Pulsa</h3></summary>
<p><strong>Brief:</strong> Kemiringan sumbu rotasi dan magnetik bintang neutron menghasilkan denyut radio teratur hingga ribuan kali per detik.</p>
<h4>Tujuan</h4><p>Menjelaskan model mercusuar, periode rotasi, dan kestabilan profil rata-rata dibanding pulsa tunggal.</p>
<h4>Poin bahasan</h4><p>Pulsar adalah bintang neutron bermedan magnet ekstrem (10<sup>8</sup>–10<sup>15</sup> G) yang memancarkan radio koheren dari kutub magnetik. Sumbu magnetik yang miring membuat pengamat menerima satu atau dua pulsa tiap putaran P, dari 1,4 milidetik hingga ~10 detik. Pulsa tunggal bervariasi acak, tetapi penjumlahan ratusan hingga ribuan pulsa menghasilkan profil rata-rata (integrated pulse profile) yang amat stabil.</p>
<h4>Definisi &amp; notasi</h4><p>P: periode rotasi (s); P-dot (dP/dt): laju perlambatan (s/s); W: lebar pulsa; Duty cycle = W / P (P &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Umur karakteristik: τ<sub>c</sub> = P / (2 · dP/dt) (dP/dt &gt; 0). 2) Medan magnet permukaan dipol: B<sub>s</sub>(G) ≈ 3,2 × 10<sup>19</sup> · (P · dP/dt)<sup>1/2</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Pulsar Kepiting (PSR B0531+21) memiliki P = 0,0334 s dan dP/dt = 4,21 × 10<sup>−13</sup> s/s. Umur karakteristiknya τ<sub>c</sub> = 0,0334 / (2 × 4,21 × 10<sup>−13</sup>) = 3,97 × 10<sup>10</sup> s ≈ 1.258 tahun, dekat dengan catatan supernova 1054 M. Medan permukaannya B<sub>s</sub> ≈ 3,2 × 10<sup>19</sup> × (0,0334 × 4,21 × 10<sup>−13</sup>)<sup>1/2</sup> = 3,79 × 10<sup>12</sup> G. Latihan meniru: Hitung umur karakteristik (dalam tahun) sebuah pulsar milidetik dengan P = 0,005 s dan dP/dt = 2,0 × 10<sup>−20</sup> s/s. Latihan mengubah: Mengapa pulsar radio tampak memiliki suhu kecerahan T<sub>b</sub> &gt; 10<sup>25</sup> K sehingga emisinya dipastikan bersifat koheren?</p>
<h4>Batas Cakupan</h4><p>Membahas fenomenologi dan parameter pulsar radio, bukan struktur inti neutron supranuklir.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pemahaman tentang dispersi denyut pulsar oleh elektron antarbintang pada Subbab B.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 6; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 15.</p>
</details>
<details>
<summary><h3>B. Dispersi Plasma Antarbintang dan Dispersion Measure (DM)</h3></summary>
<p><strong>Brief:</strong> Plasma antarbintang memperlambat gelombang radio berfrekuensi rendah lebih kuat daripada yang berfrekuensi tinggi.</p>
<h4>Tujuan</h4><p>Menghitung tundaan dispersi Δt antarfrekuensi dan kerapatan elektron terintegrasi (DM).</p>
<h4>Poin bahasan</h4><p>Dalam plasma elektron bebas dengan frekuensi plasma ν<sub>p</sub> (~kHz), kecepatan grup radio ialah v<sub>g</sub> = c [1 − (ν<sub>p</sub>/ν)<sup>2</sup>]<sup>1/2</sup>. Karena itu, frekuensi rendah tiba lebih lambat daripada frekuensi tinggi. Tundaan berbanding lurus dengan DM = ∫ n<sub>e</sub> dl dan selisih ν<sup>−2</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>DM = ∫ n<sub>e</sub> dl (pc·cm<sup>−3</sup>): kolom elektron bebas; k<sub>DM</sub> = 4,1488 × 10<sup>3</sup> MHz<sup>2</sup>·pc<sup>−1</sup>·cm<sup>3</sup>·s: konstanta dispersi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tundaan antara ν<sub>1</sub> &lt; ν<sub>2</sub> (MHz): Δt(s) = 4.148,8 · DM · (ν<sub>1</sub><sup>−2</sup> − ν<sub>2</sub><sup>−2</sup>) (ν<sub>1</sub>, ν<sub>2</sub> &gt; 0). 2) Jarak: D(pc) ≈ DM / &lt;n<sub>e</sub>&gt; (dengan &lt;n<sub>e</sub>&gt; ≈ 0,03 cm<sup>−3</sup> di bidang Galaksi).</p>
<h4>Contoh &amp; latihan</h4><p>Pulsar dengan DM = 50 pc·cm<sup>−3</sup> diamati pada 400 MHz hingga 600 MHz. Sinyal 400 MHz tiba Δt = 4.148,8 × 50 × (400<sup>−2</sup> − 600<sup>−2</sup>) = 207.440 × (6,25 × 10<sup>−6</sup> − 2,778 × 10<sup>−6</sup>) = 0,720 s (720 ms) lebih lambat. Jika &lt;n<sub>e</sub>&gt; = 0,025 cm<sup>−3</sup>, jaraknya D ≈ 50 / 0,025 = 2.000 pc (2,0 kpc). Latihan meniru: Hitung Δt (dalam milidetik) antara ν<sub>1</sub> = 1.200 MHz dan ν<sub>2</sub> = 1.500 MHz untuk pulsar dengan DM = 30 pc·cm<sup>−3</sup>. Latihan mengubah: Apa yang terjadi pada pulsa jika penerima tidak memecah pita lebar menjadi kanal-kanal frekuensi sempit sebelum menjumlahkan sinyal?</p>
<h4>Batas Cakupan</h4><p>Membahas dispersi observasional pada sinyal pulsar, bukan penurunan lengkap relasi dispersi plasma magnetik.</p>
<h4>Keterkaitan</h4><p>Dispersi menjadi masalah teknis yang diatasi dengan de-dispersion pada Subbab C.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 6; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 2.</p>
</details>
<details>
<summary><h3>C. Teknik Incoherent dan Coherent De-Dispersion</h3></summary>
<p><strong>Brief:</strong> Tanpa kompensasi pergeseran dispersi tiap kanal, pulsa milidetik melebar dan dapat hilang dalam derau.</p>
<h4>Tujuan</h4><p>Membedakan penggeseran kanal incoherent de-dispersion dari pembalikan fase coherent de-dispersion, termasuk pelebaran intrakanal.</p>
<h4>Poin bahasan</h4><p>Incoherent de-dispersion membagi pita menjadi ratusan atau ribuan kanal selebar Δν<sub>ch</sub>, menggeser deret waktu tiap kanal menurut kurva ν<sup>−2</sup> untuk DM uji, lalu menjumlahkannya. Pelebaran intrakanal Δt<sub>ch</sub> tetap tersisa. Untuk pulsar milidetik berpresisi tinggi, coherent de-dispersion membalik fungsi transfer fase plasma pada tegangan mentah (baseband), sehingga pelebaran intrakanal hilang total.</p>
<h4>Definisi &amp; notasi</h4><p>Δν<sub>ch</sub>: lebar kanal frekuensi (MHz); Δt<sub>ch</sub>: sisa pelebaran waktu di dalam kanal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pelebaran intrakanal: Δt<sub>ch</sub>(s) ≈ 8.297,6 · DM · Δν<sub>ch</sub>(MHz) / ν(MHz)<sup>3</sup> (ν &gt; 0). 2) Bandingkan dengan P; jika Δt<sub>ch</sub> ≥ P, gunakan kanal lebih sempit atau coherent de-dispersion.</p>
<h4>Contoh &amp; latihan</h4><p>Pulsar ber-DM = 100 pc·cm<sup>−3</sup> diamati pada ν = 350 MHz dengan kanal Δν<sub>ch</sub> = 0,5 MHz. Pelebaran dalam kanal ialah Δt<sub>ch</sub> ≈ 8.297,6 × 100 × 0,5 / 350<sup>3</sup> = 414.880 / 4,2875 × 10<sup>7</sup> = 9,68 × 10<sup>−3</sup> s = 9,68 ms. Karena melebihi periode pulsar P = 3 ms, pulsa terhapus total jika hanya memakai kanal 0,5 MHz tanpa coherent de-dispersion. Latihan meniru: Hitung lebar kanal maksimum Δν<sub>ch</sub> (MHz) agar Δt<sub>ch</sub> ≤ 0,2 ms pada ν = 1.400 MHz untuk DM = 80 pc·cm<sup>−3</sup>. Latihan mengubah: Mengapa coherent de-dispersion membutuhkan daya komputasi dan laju perekaman data jauh lebih besar daripada incoherent de-dispersion?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip kompensasi dispersi radio, bukan implementasi kode GPU/FFT pada backend pulsar.</p>
<h4>Keterkaitan</h4><p>Hamburan multipath yang tersisa tidak dapat dihapus dengan de-dispersion dan dibahas pada Subbab D.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 6; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 15.</p>
</details>
<details>
<summary><h3>D. Hamburan Multipath (Scattering) dan Scintillation Antarbintang</h3></summary>
<p><strong>Brief:</strong> Ketidakseragaman elektron membelokkan radio ke banyak lintasan, membentuk ekor pulsa dan kelap-kelip intensitas.</p>
<h4>Tujuan</h4><p>Menjelaskan ekor hamburan τ<sub>s</sub> terhadap frekuensi (∝ ν<sup>−4</sup>) dan kaitannya dengan sintilasi difraktif.</p>
<h4>Poin bahasan</h4><p>Turbulensi kerapatan elektron membuat gelombang menempuh lintasan berbeda; lintasan panjang tiba terlambat dan membentuk ekor eksponensial berwaktu τ<sub>s</sub> ∝ ν<sup>−4</sup> (atau ν<sup>−4,4</sup> untuk turbulensi Kolmogorov). Hamburan tak dapat dibalik dengan de-dispersion dan membatasi pengamatan pulsar jauh pada frekuensi rendah. Interferensi lintasan juga menimbulkan scintillation dalam waktu dan frekuensi.</p>
<h4>Definisi &amp; notasi</h4><p>τ<sub>s</sub>: waktu karakteristik hamburan; Δν<sub>scint</sub> ≈ 1 / (2π τ<sub>s</sub>): lebar pita dekorrelasi sintilasi (τ<sub>s</sub> &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Penskalaan hamburan: τ<sub>s</sub>(ν<sub>2</sub>) ≈ τ<sub>s</sub>(ν<sub>1</sub>) · (ν<sub>1</sub> / ν<sub>2</sub>)<sup>4</sup> (ν<sub>2</sub> &gt; 0). 2) Lebar pita sintilasi: Δν<sub>scint</sub> = 1 / (2π τ<sub>s</sub>).</p>
<h4>Contoh &amp; latihan</h4><p>Pulsar dekat pusat Galaksi mengalami τ<sub>s</sub> = 160 ms pada ν<sub>1</sub> = 1,0 GHz. Pada ν<sub>2</sub> = 4,0 GHz, τ<sub>s</sub>(4 GHz) ≈ 160 × (1,0 / 4,0)<sup>4</sup> = 160 / 256 = 0,625 ms, sehingga pulsa tajam kembali terlihat. Pada 4,0 GHz, lebar pita sintilasi difraktifnya Δν<sub>scint</sub> = 1 / (2π × 0,000625) = 255 Hz. Latihan meniru: Jika τ<sub>s</sub> = 12 ms pada 600 MHz, berapakah perkiraan τ<sub>s</sub> pada 1.200 MHz? Latihan mengubah: Mengapa pencarian pulsar di sekitar pusat Galaksi Sgr A* hampir selalu dilakukan pada frekuensi tinggi (≥ 8 GHz) ketimbang 350 MHz?</p>
<h4>Batas Cakupan</h4><p>Membahas efek observasional hamburan dan sintilasi, bukan teori statistik turbulensi Kolmogorov.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pencarian pulsa terdispersi dengan penemuan Fast Radio Bursts pada Subbab E.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 6; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 4 &amp; 15.</p>
</details>
<details>
<summary><h3>E. Fast Radio Bursts (FRB) dan Pengukuran Materi Antar-Galaksi dari DM</h3></summary>
<p><strong>Brief:</strong> Ledakan radio milidetik dari galaksi jauh membawa tanda dispersi yang menimbang elektron terionisasi di ruang antargalaksi.</p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana DM berlebih menunjukkan asal ekstragalaksi FRB dan mengukur barion kosmik melalui hubungan Macquart.</p>
<h4>Poin bahasan</h4><p>Fast Radio Bursts (FRB) adalah kilatan radio amat terang berdurasi beberapa milidetik (fluks beberapa Jy), dengan DM melebihi kontribusi maksimum Bima Sakti (DM<sub>MW</sub>) pada arah tersebut. Kelebihannya berasal dari Medium Antar-Galaksi (IGM) terionisasi dan galaksi induk. Pergeseran merah z galaksi induk menunjukkan hubungan linier DM<sub>IGM</sub> terhadap z (relasi Macquart) dan membantu memecahkan masalah 'barion hilang'.</p>
<h4>Definisi &amp; notasi</h4><p>DM<sub>total</sub> = DM<sub>MW</sub> + DM<sub>IGM</sub> + DM<sub>host</sub> / (1 + z); kontribusi IGM sekitar DM<sub>IGM</sub> ≈ 850–1.000 · z (pc·cm<sup>−3</sup>) untuk z &lt; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kontribusi ekstragalaksi: DM<sub>eks</sub> = DM<sub>total</sub> − DM<sub>MW</sub>. 2) Perkiraan redshift, dengan DM<sub>host</sub>/(1+z) ≈ 50 pc·cm<sup>−3</sup>: z ≈ (DM<sub>eks</sub> − 50) / 900.</p>
<h4>Contoh &amp; latihan</h4><p>FRB di lintang galaksi tinggi memiliki DM<sub>total</sub> = 520 pc·cm<sup>−3</sup>, sedangkan model Bima Sakti memberi DM<sub>MW</sub> = 40 pc·cm<sup>−3</sup>. Maka DM<sub>eks</sub> = 520 − 40 = 480 pc·cm<sup>−3</sup>. Setelah kontribusi tipikal galaksi induk 50 pc·cm<sup>−3</sup> dikurangkan, z ≈ (480 − 50) / 900 = 0,48, setara jarak kosmologis sekitar 2 Gpc. Latihan meniru: Hitung perkiraan redshift z untuk sebuah FRB dengan DM<sub>total</sub> = 780 pc·cm<sup>−3</sup> dan DM<sub>MW</sub> = 60 pc·cm<sup>−3</sup> (asumsikan kontribusi host teramati 50 pc·cm<sup>−3</sup>). Latihan mengubah: Mengapa FRB pengulang (repeater) sangat memudahkan penentuan galaksi induknya lewat interferometri?</p>
<h4>Batas Cakupan</h4><p>Membahas observasi FRB dan pemanfaatan DM untuk studi IGM, bukan teori pemicu magnetar.</p>
<h4>Keterkaitan</h4><p>Menutup Astronomi Radio (Bab 3–12) sebelum Astronomi Inframerah pada Bab 13.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 15 &amp; 17; James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Astronomi Inframerah Dekat dan Tengah (NIR-MIR): Latar Termal dan Detektor</h2></summary>
<p><strong>Catatan:</strong> Mengamati langit inframerah dari Bumi ibarat memotret kunang-kunang di dalam oven yang berpijar: atmosfer dan teleskop sendiri memancarkan latar termal kuat.</p>
<details>
<summary><h3>A. Pita Fotometri Inframerah: J, H, K, L, M, N, dan Q</h3></summary>
<p><strong>Brief:</strong> Jendela transmisi uap air atmosfer membagi spektrum inframerah darat menjadi pita standar 1,2-20 mikrometer.</p>
<h4>Tujuan</h4><p>Mengidentifikasi panjang gelombang pusat pita baku J-Q dan batas serapan atmosfer.</p>
<h4>Poin bahasan</h4><p>Di antara pita serapan rapat H<sub>2</sub>O dan CO<sub>2</sub> atmosfer (Bab 2) terdapat jendela transparan sistem fotometri inframerah: J (1,25 μm), H (1,65 μm), K (2,20 μm) di NIR; L (3,5 μm), M (4,8 μm), N (10,5 μm), Q (20 μm) di MIR. Di atas 25 μm, atmosfer nyaris buram, kecuali di ketinggian sangat tinggi dan kering.</p>
<h4>Definisi &amp; notasi</h4><p>λ<sub>eff</sub>: panjang gelombang efektif filter; F<sub>0</sub>: fluks referensi Vega nol (Jy); m<sub>IR</sub> = −2,5 log<sub>10</sub>(S<sub>ν</sub> / F<sub>0</sub>), dengan S<sub>ν</sub> &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Konversi magnitudo Vega pita K (F<sub>0,K</sub> = 655 Jy): S<sub>ν</sub>(Jy) = 655 · 10<sup>−0,4 K</sup>. 2) Indeks warna (J − K) menandai pemerahan debu atau ekses inframerah debu panas.</p>
<h4>Contoh &amp; latihan</h4><p>Bintang muda di awan molekul bermagnitudo K = 10,0 mag. Dengan titik nol pita K (F<sub>0,K</sub> = 655 Jy), kerapatan fluksnya S<sub>ν</sub> = 655 × 10<sup>−0,4 × 10,0</sup> = 655 × 10<sup>−4</sup> = 0,0655 Jy (65,5 mJy). Jika magnitudo J = 13,5 mag, indeks warna (J − K) = 3,5 mag menandakan selubung debu panas atau ekstingsi sangat tebal. Latihan meniru: Hitung kerapatan fluks (mJy) objek bermagnitudo K = 12,5 mag dengan F<sub>0,K</sub> = 655 Jy. Latihan mengubah: Mengapa definisi magnitudo Vega berbeda jauh nilai F<sub>0</sub>-nya antara pita J (1.600 Jy) dan pita N (38 Jy), sedangkan sistem AB memakai F<sub>0</sub> seragam 3.631 Jy?</p>
<h4>Batas Cakupan</h4><p>Membahas pita inframerah standar dan konversi fluks, bukan kalibrasi filter optik UBVRI (Buku 11/13).</p>
<h4>Keterkaitan</h4><p>Menyiapkan konteks sumber derau latar NIR dan MIR pada Subbab B.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 2 &amp; 3; George H. Rieke (2021), Detection of Light (ed. 3), Bab 1.</p>
</details>
<details>
<summary><h3>B. Pijar Udara OH (Airglow) dan Latar Termal Teleskop</h3></summary>
<p><strong>Brief:</strong> Di bawah 2,3 mikrometer langit malam dipenuhi garis emisi OH; di atas 3 mikrometer, cermin teleskop berpendar.</p>
<h4>Tujuan</h4><p>Membedakan latar dominan pita NIR (OH airglow) dan MIR (emisi termal cermin serta atmosfer ~280 K).</p>
<h4>Poin bahasan</h4><p>Pada J dan H (1–2 μm), latar terkuat ialah garis sempit radikal OH (airglow) di ketinggian ~87 km, akibat reaksi ozon-hidrogen dan berubah tiap beberapa menit. Di atas λ &gt; 2,3 μm (K<sub>s</sub> panjang hingga L, M, N), radiasi benda hitam lingkungan (T ≈ 280 K, puncak Wien ~10 μm) dari atmosfer dan cermin mendominasi.</p>
<h4>Definisi &amp; notasi</h4><p>ε: emisivitas efektif cermin dan atmosfer (0 &lt; ε ≤ 1); B<sub>λ</sub>(T): fungsi Planck; BLIP: sensitivitas dibatasi derau foton latar (Background-Limited).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Puncak emisi termal pada T = 285 K: λ<sub>maks</sub> = 2.898 / 285 = 10,17 μm. 2) Rasio emisi latar λ = 10 μm terhadap λ = 2,2 μm diperoleh dari perbandingan fungsi Planck B<sub>λ</sub>(285 K).</p>
<h4>Contoh &amp; latihan</h4><p>Di observatorium bersuhu T = 285 K, pada λ = 2,2 μm, h c / (λ k<sub>B</sub> T) = 14.388 / (2,2 × 285) = 22,95, sehingga e<sup>22,95</sup> − 1 ≈ 9,27 × 10<sup>9</sup>. Pada λ = 10 μm, faktornya e<sup>14.388 / (10 × 285)</sup> − 1 = e<sup>5,05</sup> − 1 = 154,8. Karena itu, kecerahan termal pita N (10 μm) jutaan kali pita K, sering melampaui bintang target. Latihan meniru: Hitung faktor eksponensial (e<sup>x</sup> − 1) dengan x = 14.388 / (λ · T) pada T = 280 K untuk pita L (λ = 3,5 μm). Latihan mengubah: Mengapa teleskop inframerah modern menggunakan penyangga cermin sekunder tipis dengan emisivitas serendah mungkin?</p>
<h4>Batas Cakupan</h4><p>Membahas asal fisis latar langit NIR-MIR secara observasional, bukan kimia fotokimia atmosfer atas.</p>
<h4>Keterkaitan</h4><p>Menjelaskan perlunya pengurangan latar nodding dan chopping pada Subbab C.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 2; George H. Rieke (2021), Detection of Light (ed. 3), Bab 1.</p>
</details>
<details>
<summary><h3>C. Teknik Pengurangan Latar: Dithering, Nodding, dan Chopping</h3></summary>
<p><strong>Brief:</strong> Untuk mengisolasi bintang dari latar termal yang berubah cepat, teleskop mengayun antara target dan langit kosong ratusan kali.</p>
<h4>Tujuan</h4><p>Menjelaskan dithering (NIR), nodding teleskop, dan chopping cermin sekunder (MIR) untuk menghilangkan latar.</p>
<h4>Poin bahasan</h4><p>Di NIR, latar OH berubah dalam hitungan menit; dithering menggeser bintang sedikit pada detektor di antara pajanan pendek, lalu median citra langit dikurangkan. Di MIR (5–20 μm), latar termal berubah dalam milidetik dan jauh lebih kuat daripada sinyal. Cermin sekunder digetarkan (~1–10 Hz) antara target dan langit terdekat (chopping), disertai pergeseran teleskop (nodding) untuk membatalkan gradien termal cermin.</p>
<h4>Definisi &amp; notasi</h4><p>Chopping: modulasi sudut cermin sekunder (~1–10 Hz); Nodding: penggeseran seluruh teleskop tiap ~30–60 s dalam pola ABBA.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pengurangan ganda chop-nod pola A-B: S<sub>net</sub> = [(A<sub>on</sub> − A<sub>off</sub>) − (B<sub>off</sub> − B<sub>on</sub>)] / 2. 2) Latar cermin statis (offset) sama di A dan B, sehingga pengurangan ganda meniadakan offset teleskop dan latar langit.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 10 μm, sinyal saat chop ke target di nod A ialah A<sub>on</sub> = 10.050 satuan (sumber +50, langit +8.000, offset optik +2.000); saat ke langit A<sub>off</sub> = 10.020 (langit +8.000, offset optik +2.020 akibat kemiringan cermin sekunder). Selisih chop A menyisakan offset −20, sehingga sinyal palsu A = +30. Setelah nod ke B, target berada di berkas lawan: B<sub>off</sub> = 9.980 dan B<sub>on</sub> = 10.050 (selisih −70). Pengurangan ganda menghasilkan S<sub>net</sub> = [30 − (−70)] / 2 = +50 satuan sinyal bintang murni! Latihan meniru: Hitung S<sub>net</sub> jika selisih chop di nod A adalah +42 dan di nod B adalah −38. Latihan mengubah: Mengapa teknik chopping sulit diterapkan pada sumber berstruktur luas yang ukurannya melebihi sudut lemparan cermin sekunder?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip pengurangan latar waktu nyata di IR, bukan kontrol servo aktuator piezoelektrik cermin.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan detektor yang membaca sinyal cepat tersebut pada Subbab D.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 3 &amp; 6; George H. Rieke (2021), Detection of Light (ed. 3), Bab 4.</p>
</details>
<details>
<summary><h3>D. Detektor Inframerah: Fotodioda HgCdTe/InSb dan Bolometer</h3></summary>
<p><strong>Brief:</strong> CCD silikon tak peka di atas 1,1 mikrometer; astronom memakai semikonduktor celah pita sempit dan termometer bolometer mikroskopis.</p>
<h4>Tujuan</h4><p>Membandingkan deteksi foton pada larik semikonduktor (HgCdTe, InSb, Si:As) dengan deteksi termal bolometer.</p>
<h4>Poin bahasan</h4><p>Celah pita silikon (E<sub>g</sub> = 1,12 eV) membatasi CCD hingga λ ≈ 1,1 μm. NIR hingga 2,5–5 μm memakai fotodioda HgCdTe (MCT, E<sub>g</sub> dapat disetel) dan InSb (batas 5,4 μm); MIR 5–28 μm memakai detektor pengotor Si:As (BIB). Di atas 30 μm hingga submilimeter, foton terlalu lemah untuk membebaskan elektron; bolometer mengubah radiasi menjadi panas dan mengukur ΔT pada hambatan termistor.</p>
<h4>Definisi &amp; notasi</h4><p>λ<sub>c</sub>(μm) = h c / E<sub>g</sub> ≈ 1,240 / E<sub>g</sub>(eV): panjang gelombang potong semikonduktor (E<sub>g</sub> &gt; 0); NEP: Noise Equivalent Power (W/Hz<sup>1/2</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Panjang gelombang potong: λ<sub>c</sub>(μm) = 1,2398 / E<sub>g</sub>(eV), dengan E<sub>g</sub> &gt; 0. 2) Kenaikan suhu bolometer: ΔT = P / G, dengan G &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Detektor Indium Antimonida (InSb) pada suhu kriogenik memiliki E<sub>g</sub> = 0,23 eV. Panjang gelombang potong maksimum pembangkit pasangan elektron-lubang ialah λ<sub>c</sub> = 1,2398 / 0,23 = 5,39 μm, ideal untuk pita J hingga M (1–5 μm). Bolometer submilimeter dengan konduktansi termal G = 1,0 × 10<sup>−11</sup> W/K yang menyerap P = 2,0 × 10<sup>−15</sup> W mengalami kenaikan suhu ΔT = 2,0 × 10<sup>−4</sup> K. Latihan meniru: Hitung panjang gelombang potong λ<sub>c</sub> (μm) untuk detektor HgCdTe dengan E<sub>g</sub> = 0,496 eV (dirancang untuk pita K). Latihan mengubah: Mengapa detektor fotokonduktor Si:As tidak cocok bekerja pada suhu ruang 300 K?</p>
<h4>Batas Cakupan</h4><p>Membahas fisika detektor IR dan batas panjang gelombang, bukan arsitektur sirkuit pembacaan CMOS optik (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa detektor dan optik IR perlu didinginkan kriogenik pada Subbab E.</p>
<p><strong>Sumber:</strong> George H. Rieke (2021), Detection of Light (ed. 3), Bab 2, 3, &amp; 8; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 6.</p>
</details>
<details>
<summary><h3>E. Pendinginan Kriogenik: Nitrogen Cair, Helium Cair, dan Arus Gelap</h3></summary>
<p><strong>Brief:</strong> Tanpa pendinginan mendekati nol mutlak, elektron termal detektor membanjiri sinyal kosmis jauh lebih cepat daripada cahaya bintang.</p>
<h4>Tujuan</h4><p>Menjelaskan hubungan eksponensial arus gelap terhadap suhu dan memilih pendingin kriogenik untuk tiap pita IR.</p>
<h4>Poin bahasan</h4><p>Pada detektor bercelah pita sempit E<sub>g</sub>, agitasi termal pada T menghasilkan arus gelap sebanding dengan exp(−E<sub>g</sub> / 2 k<sub>B</sub> T) atau exp(−E<sub>g</sub> / k<sub>B</sub> T). Rumah instrumen dan filter juga harus didinginkan dalam dewar vakum agar tak berpendar. NIR (1–2,5 μm) memakai nitrogen cair (LN<sub>2</sub>, 77 K); InSb 5 μm memerlukan ~30–50 K; Si:As MIR memakai helium cair (~4–7 K); bolometer submilimeter didinginkan hingga 0,1–0,3 K.</p>
<h4>Definisi &amp; notasi</h4><p>I<sub>dark</sub> ∝ T<sup>3/2</sup> exp(−E<sub>g</sub> / (2 k<sub>B</sub> T)): laju arus gelap semikonduktor intrinsik; 77 K: titik didih LN<sub>2</sub>; 4,2 K: titik didih LHe.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Suhu kerja maksimum agar energi termal jauh di bawah celah pita: T<sub>maks</sub> &lt; E<sub>g</sub> / (25 k<sub>B</sub>), dengan E<sub>g</sub> dalam eV dan k<sub>B</sub> = 8,617 × 10<sup>−5</sup> eV/K. 2) Pilih nitrogen cair (77 K) atau helium cair (4,2 K) sesuai T<sub>maks</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Detektor MIR untuk λ = 25 μm memiliki energi eksitasi efektif E<sub>a</sub> ≈ 1,24 / 25 = 0,0496 eV. Agar eksitasi termal tak membanjiri sinyal (E<sub>a</sub> / (k<sub>B</sub> T) ≥ 30), T<sub>maks</sub> = 0,0496 / (30 × 8,617 × 10<sup>−5</sup>) = 19,2 K; praktiknya didinginkan ke ~6 K dengan helium cair. Pada nitrogen cair 77 K, rasio E<sub>a</sub> / (k<sub>B</sub> T) turun menjadi 7,5 sehingga arus gelap melonjak jutaan kali. Latihan meniru: Hitung suhu maksimum T<sub>maks</sub> (dengan syarat E<sub>g</sub> / (k<sub>B</sub> T) ≥ 30) untuk detektor pita K dengan E<sub>g</sub> = 0,496 eV. Latihan mengubah: Selain detektor, mengapa cermin dan kotak spektrograf di dalam instrumen MIR juga harus ditempatkan dalam ruang kriogenik?</p>
<h4>Batas Cakupan</h4><p>Membahas termodinamika pendinginan kriogenik instrumen IR, bukan desain mekanis katup dewar atau cryo-cooler.</p>
<h4>Keterkaitan</h4><p>Menjembatani instrumen darat dengan keharusan meluncurkan teleskop inframerah ke ruang angkasa pada Bab 14.</p>
<p><strong>Sumber:</strong> George H. Rieke (2021), Detection of Light (ed. 3), Bab 3 &amp; 8; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Inframerah Dirgantara: Teleskop Antariksa dan Terbang Tinggi</h2></summary>
<p><strong>Catatan:</strong> Membawa teleskop inframerah melampaui atmosfer Bumi menghilangkan serapan uap air sekaligus memadamkan pijar termal langit jutaan kali lipat.</p>
<details>
<summary><h3>A. Keunggulan Pengamatan Ruang Angkasa vs Observatorium Terbang Tinggi</h3></summary>
<p><strong>Brief:</strong> Di luar atmosfer, pita inframerah 1 hingga 1.000 mikrometer terbuka tanpa gangguan uap air atau turbulensi.</p>
<h4>Tujuan</h4><p>Membandingkan kepekaan dan akses spektral balon, pesawat terbang, dan teleskop antariksa.</p>
<h4>Poin bahasan</h4><p>Pesawat di ketinggian 12–14 km berada di atas 99% uap air, membuka sebagian jendela submilimeter dan inframerah jauh, tetapi teleskopnya bersuhu ~220–240 K. Balon mencapai 35–40 km selama beberapa hari hingga minggu dengan latar lebih rendah. Hanya teleskop antariksa bebas serapan atmosfer dan dapat didinginkan hingga beberapa kelvin.</p>
<h4>Definisi &amp; notasi</h4><p>PWV: kolom uap air (darat kering ~1 mm; pesawat 13 km ~0,01 mm; ruang angkasa = 0); T<sub>tel</sub>: suhu optik teleskop (K).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bandingkan emisi latar teleskop pada λ = 20 μm antara teleskop hangat darat (280 K) dan teleskop dingin antariksa (40 K) memakai hukum Wien/Planck.</p>
<h4>Contoh &amp; latihan</h4><p>Pada λ = 20 μm, Spitzer bersuhu 5,5 K atau pasif 40 K memiliki eksponen Planck x = 14.388 / (20 × 40) = 18,0 (latar sangat gelap, e<sup>18</sup> ≈ 6,5 × 10<sup>7</sup>). Teleskop pesawat 240 K memiliki x = 14.388 / (20 × 240) = 3,00 (e<sup>3</sup> − 1 = 19,1); latar termalnya lebih dari tiga juta kali lebih terang, sehingga teleskop kecil di ruang angkasa lebih peka terhadap sumber titik redup. Latihan meniru: Hitung eksponen Planck x = 14.388 / (λ · T) pada λ = 10 μm untuk teleskop dingin JWST bersuhu T = 45 K dibanding teleskop darat T = 285 K. Latihan mengubah: Apa kelebihan utama observatorium terbang tinggi dibanding teleskop antariksa dalam hal pembaruan instrumen?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip fisis perbandingan latar ruang angkasa dan dirgantara, bukan regulasi penerbangan atau peluncuran roket.</p>
<h4>Keterkaitan</h4><p>Mengantar sejarah misi inframerah kriogenik pionir pada Subbab B.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 2; George H. Rieke (2021), Detection of Light (ed. 3), Bab 1.</p>
</details>
<details>
<summary><h3>B. Pionir Ruang Angkasa: IRAS, ISO, dan Spitzer Space Telescope</h3></summary>
<p><strong>Brief:</strong> Tiga misi kriogenik helium cair pertama memetakan langit inframerah dan debu dari galaksi purba hingga piringan planet muda.</p>
<h4>Tujuan</h4><p>Merangkum kontribusi ilmiah dan desain pendinginan kriogenik IRAS, ISO, dan Spitzer.</p>
<h4>Poin bahasan</h4><p>IRAS (1983, cermin 0,57 m, 12–100 μm) memetakan 96% langit dan menemukan ratusan ribu sumber, termasuk ULIRG dan cakram debu Vega. ISO (ESA, 1995–1998, 0,60 m, 2,5–240 μm) memakai spektroskopi resolusi tinggi untuk mengungkap uap air dan silikat kristal di luar tata surya. Spitzer (NASA, 2003–2020, 0,85 m, 3,6–160 μm) memakai orbit Earth-trailing dan helium cair hingga 2009, lalu beroperasi hangat pada 3,6 &amp; 4,5 μm.</p>
<h4>Definisi &amp; notasi</h4><p>Orbit Earth-trailing: orbit heliosentris menjauhi Bumi (~0,1 AU/tahun) untuk menghindari panas Bumi; umur kriogenik dibatasi penguapan LHe.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Resolusi batas difraksi: θ(") = 251.643 · λ(m) / D(m) (D &gt; 0). 2) Umur LHe: t = M<sub>He</sub> · L<sub>vap</sub> / Q<sub>tot</sub> (Q<sub>tot</sub> &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Spitzer berdiameter D = 0,85 m pada λ = 24 μm (2,4 × 10<sup>−5</sup> m) memiliki resolusi θ = 251.643 × 2,4 × 10<sup>−5</sup> / 0,85 = 7,11 detik busur. Pada λ = 160 μm, resolusinya 47,4 detik busur; survei ini rentan kebingungan sumber (confusion limit) akibat galaksi latar bertumpang-tindih. Latihan meniru: Hitung resolusi batas difraksi IRAS (D = 0,57 m) pada panjang gelombang terpanjangnya λ = 100 μm. Latihan mengubah: Mengapa menempatkan Spitzer di orbit Earth-trailing jauh lebih menguntungkan untuk umur helium cair daripada di orbit rendah Bumi (LEO)?</p>
<h4>Batas Cakupan</h4><p>Merangkum desain observasional dan warisan sains IRAS, ISO, dan Spitzer.</p>
<h4>Keterkaitan</h4><p>Batas cermin &lt; 1 m kemudian diatasi Herschel dan SOFIA pada Subbab C.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 2 &amp; 6; George H. Rieke (2021), Detection of Light (ed. 3), Bab 8.</p>
</details>
<details>
<summary><h3>C. Herschel Space Observatory dan Pesawat Stratosfer SOFIA</h3></summary>
<p><strong>Brief:</strong> Cermin antariksa 3,5 meter dan Boeing 747SP stratosfer membantu astronom memetakan air serta debu dingin semesta.</p>
<h4>Tujuan</h4><p>Menjelaskan jangkauan Herschel 55–672 μm dan peran unik pesawat SOFIA.</p>
<h4>Poin bahasan</h4><p>Herschel (ESA, 2009–2013) membawa cermin 3,5 m bersuhu pasif ~85 K ke L2. Instrumen PACS, SPIRE, dan HIFI didinginkan ke 0,3–2 K dengan helium superfluid; pengamatan 70–500 μm menembus wilayah kelahiran bintang yang gelap. SOFIA (2010–2022) membawa teleskop 2,5 m di Boeing 747SP pada 12–14 km, memungkinkan penggantian spektrograf berkala serta pengamatan garis [C II] 158 μm dan H<sub>2</sub>O.</p>
<h4>Definisi &amp; notasi</h4><p>Titik L2 Matahari-Bumi: ~1,5 juta km di sisi malam Bumi; FIR-Submm Herschel: 55–672 μm.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada λ = 160 μm, rasio resolusi difraksi Herschel (D = 3,5 m) terhadap Spitzer (D = 0,85 m) = 3,5 / 0,85 ≈ 4,1 kali lebih tajam.</p>
<h4>Contoh &amp; latihan</h4><p>Pada λ = 250 μm (2,5 × 10<sup>−4</sup> m), cermin Herschel 3,5 m mencapai θ = 251.643 × 2,5 × 10<sup>−4</sup> / 3,5 = 18,0 detik busur. Luas pengumpul cahayanya (π R<sup>2</sup>) adalah (3,5 / 0,85)<sup>2</sup> = 17,0 kali Spitzer, sehingga Herschel dapat memecahkan filamen gas dingin dalam awan molekul yang sebelumnya tampak kabur. Latihan meniru: Hitung resolusi difraksi teleskop SOFIA (D = 2,5 m efektif) pada garis [C II] λ = 158 μm. Latihan mengubah: Apa kelemahan teleskop hangat ~85 K milik Herschel pada panjang gelombang di bawah 50 μm dibanding Spitzer yang bersuhu 5,5 K?</p>
<h4>Batas Cakupan</h4><p>Membahas kemampuan sains dan batas difraksi Herschel serta SOFIA, bukan riwayat manajerial program misi.</p>
<h4>Keterkaitan</h4><p>Mengantar teleskop inframerah generasi terbaru JWST pada Subbab D.</p>
<p><strong>Sumber:</strong> George H. Rieke (2021), Detection of Light (ed. 3), Bab 8 &amp; 9; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 2.</p>
</details>
<details>
<summary><h3>D. James Webb Space Telescope (JWST): Cermin 6,5 m di Titik L2</h3></summary>
<p><strong>Brief:</strong> Delapan belas segmen berilium berlapis emas memantulkan inframerah untuk mengamati bintang pertama dan atmosfer eksoplanet.</p>
<h4>Tujuan</h4><p>Menjelaskan cermin tersegmentasi, pelapisan emas, cakupan 0,6–28 μm, dan orbit halo JWST di L2.</p>
<h4>Poin bahasan</h4><p>Cermin primer JWST berdiameter 6,5 m, luas ~25,4 m<sup>2</sup>, terdiri atas 18 segmen heksagonal berilium berlapis emas ~100 nm. Emas memantulkan ~98% inframerah di atas 0,8 μm, lebih baik daripada aluminium untuk λ &gt; 1 μm; cahaya tampak biru terserap sehingga cermin tampak keemasan. Di orbit halo L2, NIRCam, NIRSpec, NIRISS, dan MIRI mencakup 0,6–28,3 μm.</p>
<h4>Definisi &amp; notasi</h4><p>D<sub>eff</sub> = 6,5 m; luas efektif A ≈ 25,4 m<sup>2</sup>; L2 berjarak 1,5 juta km dari Bumi agar Matahari, Bumi, dan Bulan berada di satu sisi perisai.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Batas difraksi JWST: θ(") = 251.643 · λ(m) / 6,5 pada λ = 2,0 μm dan λ = 10,0 μm. 2) Hα pada z = 10: λ<sub>obs</sub> = 0,656 · (1 + z) = 7,22 μm (wilayah MIRI).</p>
<h4>Contoh &amp; latihan</h4><p>Pada λ = 2,0 μm (2,0 × 10<sup>−6</sup> m), JWST 6,5 m mencapai θ = 251.643 × 2,0 × 10<sup>−6</sup> / 6,5 = 0,077 detik busur, hampir setajam Hubble di optik, tetapi pada inframerah. Untuk galaksi z = 12, batas Lyman-α (0,1216 μm) bergeser menjadi λ<sub>obs</sub> = 0,1216 × (1 + 12) = 1,58 μm (pita H NIRCam), sehingga cahaya UV bintang pertama masuk ke inframerah dekat. Latihan meniru: Hitung resolusi difraksi JWST pada λ = 15 μm (MIRI) dan panjang gelombang teramati garis [O III] 0,5007 μm dari galaksi pada z = 9. Latihan mengubah: Mengapa lapisan emas tidak digunakan sebagai pelapis cermin utama Teleskop Antariksa Hubble?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip optik-inframerah dan orbit JWST, bukan prosedur pelipatan mekanis segmen.</p>
<h4>Keterkaitan</h4><p>Menguraikan manajemen termal ekstrem JWST pada Subbab E.</p>
<p><strong>Sumber:</strong> George H. Rieke (2021), Detection of Light (ed. 3), Bab 1 &amp; 3; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 6.</p>
</details>
<details>
<summary><h3>E. Perisai Panas Lima Lapis dan Pendingin Aktif Cryocooler MIRI</h3></summary>
<p><strong>Brief:</strong> Lima lembaran berjarak vakum memisahkan sisi Matahari 383 K dari sisi dingin 40 K, memungkinkan misi tanpa helium cair.</p>
<h4>Tujuan</h4><p>Menjelaskan radiasi bertingkat sunshield JWST dan cryocooler tertutup yang mendinginkan detektor MIRI ke 6,7 K.</p>
<h4>Poin bahasan</h4><p>JWST memakai perisai Kapton berlapis aluminium dan silikon seukuran lapangan tenis, tanpa tangki helium cair yang habis dalam beberapa tahun. Lima lapisan terpisah vakum memancarkan panas ke samping, menurunkan suhu dari ~383 K menjadi &lt; 45 K; pendinginan pasif cukup bagi NIRCam/NIRSpec pada ~39 K. MIRI (5–28 μm) membutuhkan 6,7 K, dicapai dengan pendingin helium siklus tertutup (pulse-tube cryocooler) bertenaga surya.</p>
<h4>Definisi &amp; notasi</h4><p>ε<sub>eff</sub>: emisivitas efektif antar-lapisan; q ∝ ε<sub>eff</sub> σ (T<sub>1</sub><sup>4</sup> − T<sub>2</sub><sup>4</sup>); cryocooler tertutup: pendingin mekanis tanpa penguapan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk N sekat identik, q<sub>N</sub> ≈ q<sub>0</sub> / (N + 1). 2) Dengan T panas 383 K dan reduksi daya termal 10<sup>5</sup> kali oleh 5 lapis miring, T<sub>dingin</sub> ≈ T<sub>panas</sub> / (10<sup>5</sup>)<sup>1/4</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan T<sub>panas</sub> = 383 K (110 °C), perisai lima lapis berbentuk V yang membuang panas ke ruang hampa dapat mereduksi fluks radiasi ~3 × 10<sup>4</sup> kali. Suhu kesetimbangan menjadi T<sub>dingin</sub> ≈ 383 / (30.000)<sup>0,25</sup> = 383 / 13,16 ≈ 29–40 K, bergantung pada panas balik dari bus. Pada ~40 K, latar teleskop tidak membatasi instrumen NIR; cryocooler MIRI memompa ~50 miliwatt ke 6,7 K tanpa menghabiskan kriogen. Latihan meniru: Jika sebuah perisai mereduksi daya radiasi yang diteruskan sebesar 10.000 kali dari sisi panas T<sub>1</sub> = 320 K, berapakah perkiraan suhu sisi dingin T<sub>2</sub>? Latihan mengubah: Mengapa susunan lima lapis terpisah ruang hampa jauh lebih efektif menahan panas daripada satu lembaran tebal setebal gabungan kelimanya?</p>
<h4>Batas Cakupan</h4><p>Membahas perpindahan panas radiatif dan pendingin tertutup, bukan rincian termodinamika siklus Brayton/pulse-tube.</p>
<h4>Keterkaitan</h4><p>Menutup teknologi dirgantara sebelum kimia dan debu inframerah pada Bab 15.</p>
<p><strong>Sumber:</strong> George H. Rieke (2021), Detection of Light (ed. 3), Bab 3 &amp; 8; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Es Antarbintang, Debu Panas, dan Kimia Inframerah Daerah Pembentukan Bintang</h2></summary>
<p><strong>Catatan:</strong> Spektrum inframerah menyimpan sidik jari getaran molekul es beku, butiran silikat, dan molekul organik PAH di tempat lahirnya bintang dan planet.</p>
<details>
<summary><h3>A. Pita Penyerapan Es Antarbintang: H<sub>2</sub>O, CO, CO<sub>2</sub>, dan CH<sub>3</sub>OH</h3></summary>
<p><strong>Brief:</strong> Di inti awan molekul bersuhu di bawah 20 kelvin, molekul membeku pada butiran debu dan membentuk mantel es yang menyerap cahaya inframerah latar.</p>
<h4>Tujuan</h4><p>Mengidentifikasi panjang gelombang pita serapan getaran utama mantel es dan menghitung kerapatan kolom es dari kedalaman optis.</p>
<h4>Poin bahasan</h4><p>Cahaya inframerah protobintang atau bintang latar yang menembus awan dingin diserap oleh ikatan mantel es pada panjang gelombang khas NIR-MIR: regangan O–H H<sub>2</sub>O di 3,05 μm, regangan C≡O CO di 4,67 μm, regangan asimetris CO<sub>2</sub> di 4,27 μm dan tekukan di 15,2 μm, serta CH<sub>3</sub>OH di 3,53 dan 9,7 μm. Profil pita 3,05 μm membedakan es amorf dingin dari es kristal hangat.</p>
<h4>Definisi &amp; notasi</h4><p>τ(ν) = −ln(I<sub>obs</sub> / I<sub>kont</sub>): kedalaman optis (I<sub>kont</sub> &gt; 0); A<sub>band</sub>: kekuatan pita terintegrasi (cm/molekul, A<sub>band</sub> &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kedalaman optis: τ(ν) = ln(I<sub>kont</sub> / I<sub>obs</sub>) (I<sub>obs</sub> &gt; 0). 2) Kerapatan kolom es dari integral terhadap bilangan gelombang ν̃ = 1/λ (cm<sup>−1</sup>): N<sub>es</sub>(cm<sup>−2</sup>) = [∫ τ(ν̃) dν̃] / A<sub>band</sub> (A<sub>band</sub> &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Spektrum JWST protobintang menunjukkan serapan es CO pada λ = 4,67 μm (ν̃ = 2.141 cm<sup>−1</sup>) dengan ∫ τ(ν̃) dν̃ = 11,0 cm<sup>−1</sup>. Untuk A<sub>band</sub> = 1,1 × 10<sup>−17</sup> cm/molekul, N(CO) = 11,0 / (1,1 × 10<sup>−17</sup>) = 1,0 × 10<sup>18</sup> cm<sup>−2</sup>. Jika N(H<sub>2</sub>O) ~ 5 × 10<sup>18</sup> cm<sup>−2</sup> dari pita 3,05 μm, rasio es CO/H<sub>2</sub>O ~20%. Latihan meniru: Hitung kerapatan kolom es H<sub>2</sub>O jika integral kedalaman optis pita 3,05 μm bernilai 100 cm<sup>−1</sup> dan A<sub>band</sub> = 2,0 × 10<sup>−16</sup> cm/molekul. Latihan mengubah: Bagaimana profil pita es CO<sub>2</sub> di 15,2 μm berubah jika mantel es mulai menghangat akibat kelahiran bintang di dekatnya?</p>
<h4>Batas Cakupan</h4><p>Membahas identifikasi spektrum serapan es padat, bukan kimia kuantum katalisis permukaan butiran debu.</p>
<h4>Keterkaitan</h4><p>Melengkapi analisis komposisi mantel es dengan inti mineral silikat dan PAH pada Subbab B.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 21 &amp; 23; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 5.</p>
</details>
<details>
<summary><h3>B. Mineralogi Debu Silikat (9,7 &amp; 18 μm) dan Kristalisasi Cakram</h3></summary>
<p><strong>Brief:</strong> Inti butiran debu silikat amorf meninggalkan fitur lebar 9,7 dan 18 mikrometer yang berubah tajam menjadi puncak kristal forsterit saat terpanaskan.</p>
<h4>Tujuan</h4><p>Membedakan fitur getaran debu silikat amorf (9,7 dan 18 μm) dari silikat kristal serta debu karbon alifatik di daerah pembentukan bintang.</p>
<h4>Poin bahasan</h4><p>Butiran debu batuan tersusun atas silikat amorf (Mg,Fe)SiO<sub>4</sub> yang menghasilkan fitur lebar tanpa struktur halus pada 9,7 μm (regangan ikatan Si-O) dan 18 μm (tekukan O-Si-O), tampak sebagai serapan pada awan dingin atau emisi pada atmosfer cakram hangat. Di cakram protoplanet bagian dalam yang terpanaskan di atas ~900-1.000 K (annealing), silikat amorf mengkristal menjadi forsterit (Mg<sub>2</sub>SiO<sub>4</sub>) dan enstatit dengan puncak tajam di 11,3; 23,5; dan 33,5 μm. Untuk emisi molekul organik PAH yang menyertai fotodisosiasi, lihat Bab 3E.</p>
<h4>Definisi &amp; notasi</h4><p>Silikat amorf: puncak lebar 9,7 &amp; 18 μm; Silikat kristal (forsterit/enstatit): puncak sempit 11,3 &amp; 23,5 μm; τ<sub>9,7</sub>: kedalaman optis pita silikat; F<sub>11,3</sub>/F<sub>9,8</sub>: rasio bentuk pengukur kristalisasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Estimasi kedalaman optis silikat di 9,7 μm dari kontinum lokal: τ<sub>9,7</sub> = ln(F<sub>kont</sub> / F<sub>obs</sub>) (F<sub>obs</sub> &gt; 0). 2) Konversi ke ekstingsi visual rata-rata di medium difus: A<sub>V</sub> ≈ 18,5 · τ<sub>9,7</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Spektrum MIR sebuah protobintang menunjukkan cekungan serapan silikat 9,7 μm dengan fluks kontinum terinterpolasi F<sub>kont</sub> = 0,85 Jy dan dasar pita F<sub>obs</sub> = 0,17 Jy. Kedalaman optisnya adalah τ<sub>9,7</sub> = ln(0,85 / 0,17) = ln(5,0) = 1,61, setara ekstingsi visual A<sub>V</sub> ≈ 18,5 × 1,61 = 29,8 mag. Latihan meniru: Hitung τ<sub>9,7</sub> dan perkiraan A<sub>V</sub> jika F<sub>kont</sub> = 1,20 Jy dan F<sub>obs</sub> = 0,40 Jy. Latihan mengubah: Mengapa silikat kristal sering terdeteksi pula pada komet dingin di tata surya luar meski annealing butuh suhu &gt; 900 K?</p>
<h4>Batas Cakupan</h4><p>Membahas diagnostik spektral IR silikat amorf dan kristal, bukan emisi PAH (Bab 3E) ataupun sintesis organik astrobiologi secara penuh.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pemodelan distribusi suhu debu panas di cakram protoplanet pada Subbab C.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 23 &amp; 24; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 5.</p>
</details>
<details>
<summary><h3>C. Debu Panas di Cakram Protoplanet dan Ekses Inframerah</h3></summary>
<p><strong>Brief:</strong> Cincin debu bersuhu beragam di sekitar bintang muda menghasilkan inframerah jauh melebihi fotosfer bintang telanjang.</p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana gradien suhu T(r) cakram menciptakan ekses inframerah lebar dari NIR hingga FIR.</p>
<h4>Poin bahasan</h4><p>Bintang deret utama telanjang mendekati benda hitam fotosfer (~3.000–10.000 K) dan meredup curam (∝ λ<sup>−4</sup>) di inframerah. Pada bintang muda seperti T Tauri, suhu cakram gas dan debu turun dari batas sublimasi (~1.500 K pada ~0,1 AU) hingga ~20 K di bagian luar (~100 AU). Superposisi emisi cincin menghasilkan ekses inframerah datar pada 2–100 μm, sementara planet muda dapat membentuk lekukan MIR dengan membersihkan debu.</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>sub</sub> ≈ 1.500 K: suhu sublimasi silikat; T(r) ∝ r<sup>−q</sup> (q ≈ 0,5–0,75); ekses IR: fluks di atas model fotosfer.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jari-jari kesetimbangan debu benda hitam beralbedo nol: r(AU) ≈ (L<sub>*</sub> / L<sub>☉</sub>)<sup>1/2</sup> · (280 K / T<sub>debu</sub>)<sup>2</sup> (T<sub>debu</sub> &gt; 0). 2) Puncak tiap radius: λ<sub>maks</sub> = 2.898 / T(r).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk bintang muda bermassa matahari dengan L<sub>*</sub> = 4 L<sub>☉</sub>, debu pada r = 1,0 AU bersuhu T<sub>debu</sub> ≈ 280 × 4<sup>0,25</sup> / 1,0<sup>0,5</sup> = 396 K dan memuncak pada λ<sub>maks</sub> = 2.898 / 396 = 7,3 μm (MIR). Batas sublimasi silikat T<sub>sub</sub> = 1.500 K berada di r<sub>in</sub> ≈ 2 × (280 / 1.500)<sup>2</sup> = 0,070 AU, menghasilkan ekses NIR di ~2 μm. Latihan meniru: Hitung suhu perkiraan debu benda hitam dan puncak λ<sub>maks</sub> (μm) pada jarak r = 9,0 AU dari bintang ber-luminositas L<sub>*</sub> = 1,0 L<sub>☉</sub>. Latihan mengubah: Bagaimana terbentuknya planet raksasa yang menyapu bersih celah debu di zona 5–10 AU memengaruhi bentuk SED inframerah tengah (cakram transisi)?</p>
<h4>Batas Cakupan</h4><p>Membahas struktur suhu cakram dari SED inframerah secara pengantar, bukan simulasi transfer radiasi Monte Carlo 2D.</p>
<h4>Keterkaitan</h4><p>Menyambung ke pelacakan gas panas dan kejut di sekitar cakram lewat garis emisi IR pada Subbab D.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 5; Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 24.</p>
</details>
<details>
<summary><h3>D. Garis Emisi Gas Inframerah: H<sub>2</sub> Rovibrasional, [Ne II], dan [Fe II]</h3></summary>
<p><strong>Brief:</strong> Spektroskopi inframerah menangkap gas hangat ratusan hingga ribuan kelvin yang terguncang jet dan angin bintang, berbeda dari radio yang melihat gas dingin.</p>
<h4>Tujuan</h4><p>Menjelaskan asal dan fungsi diagnostik garis H<sub>2</sub> (2,12 μm), [Ne II] (12,81 μm), dan [Fe II] (1,64 μm).</p>
<h4>Poin bahasan</h4><p>Gas terlalu panas untuk CO atau terlalu berdebu untuk optik memancarkan garis IR: H<sub>2</sub> 1-0 S(1) pada λ = 2,122 μm melacak gas molekul 1.000–2.000 K yang dipanaskan kejut atau fluoresensi UV; [Ne II] 12,81 μm menandai gas terionisasi sinar-X/EUV di permukaan cakram; [Fe II] 1,644 μm melacak kejut cepat pada jet bintang muda dan sisa supernova.</p>
<h4>Definisi &amp; notasi</h4><p>Transisi rovibrasional mengubah tingkat vibrasi v dan rotasi J sekaligus; struktur halus ialah transisi antar-tingkat spin-orbit keadaan dasar ion.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan rasio garis [Fe II] dari tingkat atas sama dengan nilai intrinsik F<sub>1,257</sub> / F<sub>1,644</sub> ≈ 1,36 untuk mengukur langsung ekstingsi debu A<sub>V</sub>. 2) Gunakan lebar dan pergeseran Doppler [Ne II] 12,81 μm untuk mendeteksi angin fotoevaporasi cakram.</p>
<h4>Contoh &amp; latihan</h4><p>Garis [Fe II] 1,257 μm dan 1,644 μm berasal dari tingkat energi atas sama, dengan rasio intrinsik F<sub>1,257</sub> / F<sub>1,644</sub> = 1,36. Jika rasio teramati pada jet protobintang turun menjadi 0,45 akibat debu, selisih magnitudo diferensial Δm = −2,5 log<sub>10</sub>(0,45 / 1,36) = +1,20 mag antara J dan H, sehingga ekstingsi visual A<sub>V</sub> ≈ 10 mag dapat ditentukan tanpa model suhu gas. Latihan meniru: Hitung Δm antara 1,257 μm dan 1,644 μm jika rasio teramati adalah 0,68 (rasio intrinsik 1,36). Latihan mengubah: Mengapa garis rotasi murni H<sub>2</sub> pada 17,0 μm dan 28,2 μm menjadi pelacak gas hangat 100–500 K yang sangat penting di JWST?</p>
<h4>Batas Cakupan</h4><p>Membahas diagnostik garis gas IR di daerah pembentuk bintang, bukan seluruh konstanta spektroskopi atom.</p>
<h4>Keterkaitan</h4><p>Menggabungkan debu, es, dan garis gas untuk klasifikasi evolusi bintang muda pada Subbab E.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 5 &amp; 17; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 4.</p>
</details>
<details>
<summary><h3>E. Klasifikasi SED Protobintang (Kelas 0, I, II, dan III)</h3></summary>
<p><strong>Brief:</strong> Kemiringan spektrum energi 2–24 mikrometer memetakan evolusi dari kepompong debu gelap hingga sistem yang bersih dari gas.</p>
<h4>Tujuan</h4><p>Mengklasifikasikan tahap evolusi Objek Bintang Muda (YSO) dari indeks spektral inframerah α<sub>IR</sub> dan suhu bolometrik T<sub>bol</sub>.</p>
<h4>Poin bahasan</h4><p>Lada (1987) dan Andre (1993) mengelompokkan Objek Bintang Muda (YSO) dari bentuk SED pada 2–24 μm memakai α<sub>IR</sub> = d log(λ F<sub>λ</sub>) / d log(λ). Kelas 0 tak terdeteksi pada λ &lt; 10 μm dan didominasi selubung submilimeter; Kelas I memiliki α<sub>IR</sub> &gt; +0,3 dan selubung dominan; Kelas II −1,6 ≤ α<sub>IR</sub> ≤ −0,3 menandai bintang T Tauri bercakram optis tebal; Kelas III α<sub>IR</sub> &lt; −1,6 menandai cakram tipis atau hilang.</p>
<h4>Definisi &amp; notasi</h4><p>α<sub>IR</sub> = d log<sub>10</sub>(λ F<sub>λ</sub>) / d log<sub>10</sub>(λ); λ F<sub>λ</sub> = ν F<sub>ν</sub> (W·m<sup>−2</sup> atau Jy·Hz); Kelas Datar: −0,3 ≤ α<sub>IR</sub> ≤ +0,3.</p>
<h4>Rumus &amp; prosedur</h4><p>1) α<sub>IR</sub> antara 2,2 μm dan 24 μm: log<sub>10</sub>(λ<sub>2</sub> F<sub>λ2</sub> / λ<sub>1</sub> F<sub>λ1</sub>) / log<sub>10</sub>(λ<sub>2</sub> / λ<sub>1</sub>) (λ<sub>1</sub> ≠ λ<sub>2</sub>, fluks &gt; 0). 2) Petakan α<sub>IR</sub> ke Kelas I, Flat, II, atau III.</p>
<h4>Contoh &amp; latihan</h4><p>Bintang muda memiliki S<sub>ν</sub> = 0,040 Jy pada λ<sub>1</sub> = 2,2 μm dan 0,250 Jy pada λ<sub>2</sub> = 24 μm. Karena ν S<sub>ν</sub> ∝ S<sub>ν</sub> / λ, nilainya 0,040 / 2,2 = 0,0182 dan 0,250 / 24 = 0,0104. Maka α<sub>IR</sub> = log<sub>10</sub>(0,0104 / 0,0182) / log<sub>10</sub>(24 / 2,2) = (−0,243) / (1,038) = −0,23, kategori Flat-spectrum (transisi Kelas I ke Kelas II). Latihan meniru: Tentukan α<sub>IR</sub> dan kelas YSO jika S<sub>ν</sub>(2,2 μm) = 0,50 Jy dan S<sub>ν</sub>(24 μm) = 0,10 Jy. Latihan mengubah: Mengapa objek Kelas 0 tidak dapat diklasifikasikan memakai indeks α<sub>IR</sub> antara 2,2 dan 24 μm?</p>
<h4>Batas Cakupan</h4><p>Membahas klasifikasi empiris SED protobintang, bukan perhitungan laju akresi hidrodinamika.</p>
<h4>Keterkaitan</h4><p>Menjembatani daerah pembentuk bintang dengan katalog objek tak terlihat pada Bab 16.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 1 &amp; 5; Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 24.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Objek yang Tak Terlihat di Cahaya Tampak: Dari Katai Coklat hingga Pusat Galaksi</h2></summary>
<p><strong>Catatan:</strong> Radio dan inframerah menyingkap populasi kosmis tersembunyi yang terlalu dingin, terlalu redup, atau terkubur di balik tirai debu tebal.</p>
<details>
<summary><h3>A. Katai Coklat Tipe L, T, dan Y</h3></summary>
<p><strong>Brief:</strong> Bintang gagal ini tak cukup masif membakar hidrogen, lalu mendingin sepanjang hidup hingga bersuhu seperti oven rumah tangga atau suhu ruang.</p>
<h4>Tujuan</h4><p>Menjelaskan mengapa katai coklat, khususnya tipe T dan Y, nyaris tak terlihat di optik dan memuncak di inframerah dekat hingga tengah.</p>
<h4>Poin bahasan</h4><p>Katai coklat bermassa di bawah batas pembakaran hidrogen (~0,075 M<sub>☉</sub> = 78 M<sub>Jup</sub>) mendingin dari tipe L (2.200–1.300 K, debu awan silikat), T (1.300–550 K, serapan CH<sub>4</sub> dan H<sub>2</sub>O kuat), hingga Y (&lt; 550 K, hingga ~250 K pada WISE 0855−0714, pita NH<sub>3</sub>). Pada 500 K, puncak radiasi 5,8 μm dan hampir tak ada foton optik.</p>
<h4>Definisi &amp; notasi</h4><p>Batas pembakaran H: ~75–78 M<sub>Jup</sub>; deuterium: ~13 M<sub>Jup</sub>; tipe T: serapan CH<sub>4</sub> di pita H dan K.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Puncak emisi termal: λ<sub>maks</sub>(μm) ≈ 2.898 / T<sub>eff</sub> (T<sub>eff</sub> &gt; 0). 2) Kontras energi foton optik (0,55 μm) terhadap IR (4,5 μm) diperkirakan dengan faktor Wien e<sup>−hc/(λ k_B T)</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Katai coklat tipe Y WISE 0855−0714 bersuhu efektif T<sub>eff</sub> ≈ 250 K (−23 °C). Puncak emisi λ<sub>maks</sub> = 2.898 / 250 = 11,6 μm (MIR), tetapi masih terdeteksi jelas satelit WISE/JWST pada pita W2 (4,6 μm). Di pita tampak V (0,55 μm), faktor Wien exp(−14.388 / (0,55 × 250)) = exp(−104,6) ≈ 3,6 × 10<sup>−46</sup>, sehingga tak terlihat oleh mata maupun teleskop optik terbesar. Latihan meniru: Hitung λ<sub>maks</sub> (μm) untuk katai coklat tipe T bersuhu T<sub>eff</sub> = 900 K. Latihan mengubah: Mengapa katai coklat tipe T memiliki warna (J − K) lebih biru daripada tipe L yang lebih panas?</p>
<h4>Batas Cakupan</h4><p>Membahas pengamatan IR katai coklat, bukan struktur interior degenerasi elektron bintang bermassa rendah.</p>
<h4>Keterkaitan</h4><p>Memperluas daftar objek dingin tersembunyi ke inti awan gelap pembentuk bintang pada Subbab B.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 1 &amp; 4; George H. Rieke (2021), Detection of Light (ed. 3), Bab 1.</p>
</details>
<details>
<summary><h3>B. Protobintang Kelas 0 dan Inti Gelap (Bok Globules)</h3></summary>
<p><strong>Brief:</strong> Barnard 68 tampak seperti lubang kosong pada foto optik, tetapi inframerah dan submilimeter menyingkap bintang di baliknya.</p>
<h4>Tujuan</h4><p>Menjelaskan tampilan Bok globules di optik dan cara emisi submilimeter/radio mengungkap protobintang Kelas 0 di dalamnya.</p>
<h4>Poin bahasan</h4><p>Bok globules ialah inti awan molekul kecil dan padat (kerapatan &gt; 10<sup>4</sup> cm<sup>−3</sup>, A<sub>V</sub> = 20–100 mag) yang menghalangi cahaya bintang latar pada citra optik. Pada inframerah dekat (2,2 μm, A<sub>K</sub> ≈ 0,11 A<sub>V</sub>), bintang latar menembus tepian awan dan membantu mengukur profil kerapatan debu. Protobintang Kelas 0 di pusat, berselubung ~15–30 K, terang di inframerah jauh (100 μm), submilimeter (ALMA), dan radio outflow CO.</p>
<h4>Definisi &amp; notasi</h4><p>Bok globule: awan gelap terisolasi bermassa ~1–50 M<sub>☉</sub>; rasio ekstingsi IR: A<sub>K</sub> ≈ 0,112 A<sub>V</sub>, A<sub>24μm</sub> ≈ 0,04 A<sub>V</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pelemahan cahaya bintang latar di V dan pita K untuk ekstingsi A<sub>V</sub>: F / F<sub>0</sub> = 10<sup>−0,4 A_λ</sup>. 2) Tentukan deteksi protobintang pada 2,2 μm atau perlunya pengamatan submilimeter.</p>
<h4>Contoh &amp; latihan</h4><p>Pada inti Bok globule Barnard 68, penghitungan bintang latar di NIR mengukur ekstingsi puncak A<sub>V</sub> = 35 mag. Di optik V (0,55 μm), cahaya bintang latar melemah 10<sup>−0,4 × 35</sup> = 10<sup>−14</sup> kali (hilang total), sedangkan di pita K (2,2 μm) A<sub>K</sub> = 0,112 × 35 = 3,92 mag (pelemahan 10<sup>−1,57</sup> ≈ 1/37 kali) sehingga peta bintang latar masih menembus tepian inti. Dengan rasio standar N(H<sub>2</sub>) ≈ 9,4 × 10<sup>20</sup> · A<sub>V</sub> cm<sup>−2</sup>, kerapatan kolom intinya bernilai N(H<sub>2</sub>) ≈ 9,4 × 10<sup>20</sup> × 35 = 3,29 × 10<sup>22</sup> cm<sup>−2</sup>. Latihan meniru: Hitung A<sub>K</sub> dan kerapatan kolom N(H<sub>2</sub>) untuk awan gelap dengan A<sub>V</sub> = 25 mag. Latihan mengubah: Mengapa bagian luar Bok globule tampak memancarkan sinar tersebar tipis (cloudshine) di pita J dan H?</p>
<h4>Batas Cakupan</h4><p>Membahas pengamatan IR dan submilimeter inti awan gelap, bukan teori instabilitas Jeans keruntuhan awan.</p>
<h4>Keterkaitan</h4><p>Menerapkan daya tembus IR serupa ke arah Pusat Galaksi Bima Sakti pada Subbab C.</p>
<p><strong>Sumber:</strong> Bruce T. Draine (2011), Physics of the Interstellar and Intergalactic Medium, Bab 21 &amp; 24; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 1.</p>
</details>
<details>
<summary><h3>C. Pusat Galaksi Bima Sakti dan Lubang Hitam Sgr A* (A<sub>V</sub> ~ 30 mag)</h3></summary>
<p><strong>Brief:</strong> Debu setebal 30 magnitudo di piringan Bima Sakti membutakan teleskop optik ke pusat galaksi, tetapi pita K dan radio dapat menembusnya.</p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana IR dekat dan radio VLBI mengungkap bintang S-stars serta lubang hitam bermassa 4 juta massa matahari di pusat Bima Sakti.</p>
<h4>Poin bahasan</h4><p>Pusat Galaksi di Sagittarius, berjarak ~8,2 kpc, terhalang debu dengan A<sub>V</sub> ≈ 30 mag, yang melemahkan cahaya tampak satu triliun kali. Di K (2,2 μm, A<sub>K</sub> ≈ 2,5–3,3 mag), optika adaptif Keck dan VLT-GRAVITY melacak orbit elips S2 mengelilingi Sgr A* dengan periode 16 tahun, membuktikan massa 4,3 × 10<sup>6</sup> M<sub>☉</sub> terkonsentrasi dalam ruang lebih kecil dari orbitnya. Di radio, EHT memotret sumber kompak Sgr A* yang memancarkan sinkrotron.</p>
<h4>Definisi &amp; notasi</h4><p>Sgr A*: sumber radio kompak di pusat Bima Sakti, A<sub>V</sub> ≈ 30 mag; S2: bintang masif yang mendekati Sgr A* hingga ~120 AU.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Massa pusat dari hukum Kepler III, dengan setengah sumbu panjang a (AU) dan periode P (tahun): M / M<sub>☉</sub> = a(AU)<sup>3</sup> / P(tahun)<sup>2</sup> (P &gt; 0). 2) Bandingkan transmisi optik dan K untuk A<sub>V</sub> = 30 mag.</p>
<h4>Contoh &amp; latihan</h4><p>Pada D = 8,28 kpc, S2 memiliki setengah sumbu panjang sudut 0,125 detik busur (a = 0,125 × 8.280 = 1.035 AU) dan periode P = 16,05 tahun. Hukum Kepler III memberi M = 1.035<sup>3</sup> / 16,05<sup>2</sup> = 1,109 × 10<sup>9</sup> / 257,6 = 4,30 × 10<sup>6</sup> M<sub>☉</sub>. Presisi astrometri ini dimungkinkan karena ekstingsi di K (2,2 μm) turun dari 30 mag menjadi ~3,0 mag, setara transmisi ~6,3%. Latihan meniru: Hitung faktor pelemahan cahaya di pita V jika A<sub>V</sub> = 30 mag dan di pita K jika A<sub>K</sub> = 3,0 mag. Latihan mengubah: Mengapa gas terionisasi sekitar Sgr A* hanya bisa dipetakan lewat garis radio/IR seperti [Ne II] 12,8 μm dan RRL, bukan garis optik Hα?</p>
<h4>Batas Cakupan</h4><p>Membahas bukti observasional Sgr A* lewat IR dekat dan radio, bukan uji penuh presesi Schwarzschild relativitas umum.</p>
<h4>Keterkaitan</h4><p>Meluas dari pusat galaksi kita menuju galaksi starburst berdebu di alam semesta jauh pada Subbab D.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 1 &amp; 5; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 14 &amp; 16.</p>
</details>
<details>
<summary><h3>D. Ultra-Luminous Infrared Galaxies (ULIRG) dan Galaksi Submilimeter (SMG)</h3></summary>
<p><strong>Brief:</strong> Tabrakan galaksi memicu kelahiran bintang di balik debu tebal, sehingga hampir seluruh energinya muncul sebagai inframerah jauh.</p>
<h4>Tujuan</h4><p>Menjelaskan sumber energi ULIRG dan bagaimana K-correction negatif menjaga kecerlangan galaksi submilimeter pada redshift tinggi.</p>
<h4>Poin bahasan</h4><p>ULIRG memiliki L<sub>IR</sub> (8–1.000 μm) &gt; 10<sup>12</sup> L<sub>☉</sub>, tetapi tampak biasa atau redup di optik karena debu menyerap nyaris 99% cahaya bintang muda dan memancarkannya kembali pada ~40–60 K (puncak ~60–80 μm). Pada z = 2–6, galaksi serupa disebut SMG. Kurva Rayleigh-Jeans debu yang menanjak (S<sub>ν</sub> ∝ ν<sup>3,5</sup>) menggeser puncak 80 μm ke jendela 850 μm. K-correction negatif membuat SMG z = 5 hampir seterang z = 1.</p>
<h4>Definisi &amp; notasi</h4><p>ULIRG: L<sub>IR</sub> ≥ 10<sup>12</sup> L<sub>☉</sub>; LIRG: 10<sup>11</sup>–10<sup>12</sup> L<sub>☉</sub>; K-correction negatif mengimbangi peredupan jarak dengan kenaikan spektrum istirahat pada frekuensi lebih tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Laju pembentukan bintang (SFR) dari L<sub>IR</sub>, hukum Kennicutt: SFR(M<sub>☉</sub>/tahun) ≈ 1,49 × 10<sup>−10</sup> · L<sub>IR</sub>(L<sub>☉</sub>). 2) Puncak istirahat 70 μm pada redshift z: λ<sub>obs</sub> = 70 · (1 + z) μm.</p>
<h4>Contoh &amp; latihan</h4><p>Galaksi submilimeter pada z = 4,0 dengan L<sub>IR</sub> = 5,0 × 10<sup>12</sup> L<sub>☉</sub> akibat tabrakan memiliki SFR ≈ 1,49 × 10<sup>−10</sup> × 5,0 × 10<sup>12</sup> = 745 M<sub>☉</sub>/tahun, ratusan kali lebih cepat daripada Bima Sakti. Puncak debu 60 K pada istirahat (~48 μm) bergeser menjadi λ<sub>obs</sub> = 48 × (1 + 4,0) = 240 μm, di tengah pita Herschel SPIRE dan dekat pita submilimeter ALMA. Latihan meniru: Hitung perkiraan SFR untuk galaksi LIRG dengan L<sub>IR</sub> = 4,0 × 10<sup>11</sup> L<sub>☉</sub>. Latihan mengubah: Mengapa survei langit optik dalam seperti Hubble Deep Field sempat melewatkan sebagian besar pembentukan bintang masif di alam semesta awal?</p>
<h4>Batas Cakupan</h4><p>Membahas ULIRG/SMG dan K-correction submilimeter, bukan model evolusi kosmologi halo materi gelap.</p>
<h4>Keterkaitan</h4><p>Menyandingkan galaksi berdebu IR dengan raksasa radio yang juga tak tampak di optik pada Subbab E.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 1; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 16 &amp; 17.</p>
</details>
<details>
<summary><h3>E. Lobus Radio Raksasa dan Jet Relativistik AGN</h3></summary>
<p><strong>Brief:</strong> Ruang sekitar Cygnus A tampak kosong di optik, tetapi citra radio menyingkap dua lobus plasma sepanjang ratusan ribu tahun cahaya.</p>
<h4>Tujuan</h4><p>Menjelaskan struktur galaksi radio, yaitu inti, jet, hotspot, lobus, serta perbedaan morfologi Fanaroff-Riley Tipe I dan II.</p>
<h4>Poin bahasan</h4><p>AGN dengan lubang hitam supermasif menyemburkan dua jet elektron relativistik berlawanan arah hingga melampaui galaksi induk. Tumbukan jet dengan gas antargalaksi membentuk lobus radio raksasa (0,1–4 Mpc), yang bersinar lewat sinkrotron. Klasifikasi Fanaroff-Riley: FR I paling terang dekat inti, berdaya radio lebih rendah dengan jet melambat; FR II paling terang di ujung luar atau hotspot dan berdaya radio tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>FR I: puncak kecerahan di tengah (core-brightened); FR II: di tepi terluar (edge-brightened / hotspot); ukuran linier L = θ(rad) · D<sub>A</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukuran fisik proyeksi L (kpc) untuk bentangan sudut θ(") dan jarak sudut D<sub>A</sub> (Mpc): L(kpc) = θ(") · D<sub>A</sub>(Mpc) / 206,265. 2) Kelas FR ditentukan dari letak puncak terang terhadap separuh bentangan total.</p>
<h4>Contoh &amp; latihan</h4><p>Cygnus A (FR II), pada D<sub>A</sub> = 220 Mpc, memiliki dua lobus terang dengan bentangan total θ = 120 detik busur; galaksi optiknya hanya ~25 detik busur. Ukuran fisik lobus radio L = 120 × 220 / 206,265 = 128 kpc (~417.000 tahun cahaya), jauh melampaui piringan bintang. Emisi berpuncak di dua hotspot terluar, ciri FR II. Latihan meniru: Hitung ukuran fisik (kpc) lobus radio berbentangan sudut θ = 45 detik busur pada jarak sudut D<sub>A</sub> = 500 Mpc. Latihan mengubah: Mengapa lobus radio tua, setelah pasokan energi jet mati, lebih cepat menghilang di 15 GHz daripada di 150 MHz?</p>
<h4>Batas Cakupan</h4><p>Membahas morfologi radio AGN yang tak tampak di optik, bukan fisika akresi magnetohidrodinamika horizon peristiwa.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembaca memadukan data katalog survei IR dan radio lintas panjang gelombang pada Bab 17.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 5; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 16.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Survei Langit Inframerah-Radio dan Pengolahan Data Multi-Panjang Gelombang</h2></summary>
<p><strong>Catatan:</strong> Memadukan peta langit dari survei inframerah dan radio membutuhkan ketelitian menyamakan resolusi berkas serta menjaga identitas objek saat posisi tak persis berimpit.</p>
<details>
<summary><h3>A. Survei Inframerah Utama: 2MASS, WISE, dan AKARI</h3></summary>
<p><strong>Brief:</strong> Survei seluruh langit NIR dan MIR ini menjadi peta dasar sebelum astronom mengarahkan teleskop besar.</p>
<h4>Tujuan</h4><p>Membandingkan pita, resolusi sudut, dan kekuatan sains 2MASS, WISE, serta AKARI.</p>
<h4>Poin bahasan</h4><p>2MASS (1997–2001) memetakan seluruh langit dari darat pada J (1,25 μm), H (1,65 μm), K<sub>s</sub> (2,16 μm), beresolusi ~2–3 detik busur, dan mengatalogkan ~470 juta bintang serta galaksi yang bebas efek debu sedang. WISE (2009–2011, dilanjutkan NEOWISE) memetakan langit dari antariksa pada 3,4; 4,6; 12; 22 μm (W1–W4), beresolusi 6–12 detik busur, dan mengungkap katai coklat, asteroid, serta AGN berdebu. AKARI (JAXA, 2006–2011) melengkapinya hingga inframerah jauh (9–160 μm).</p>
<h4>Definisi &amp; notasi</h4><p>2MASS: Two Micron All Sky Survey; WISE: Wide-field Infrared Survey Explorer (W1=3,4; W2=4,6; W3=12; W4=22 μm). Batas kepekaan 5σ.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Warna WISE (W1 − W2) menyaring AGN berdebu: W1 − W2 &gt; 0,8 mag hampir pasti menandakan debu panas torus AGN, bukan bintang atau galaksi normal.</p>
<h4>Contoh &amp; latihan</h4><p>Sumber AllWISE memiliki W1 = 14,20 mag dan W2 = 12,85 mag, sehingga W1 − W2 = 14,20 − 12,85 = +1,35 mag (&gt; 0,8 mag). Warna MIR yang sangat merah menunjukkan emisi debu panas ~500–1.000 K, dipanaskan inti galaksi aktif (AGN) tersembunyi, meski peta optik tampak redup atau seperti galaksi biasa. Latihan meniru: Evaluasi apakah objek dengan W1 = 13,5 mag dan W2 = 13,3 mag kemungkinan merupakan AGN tersembunyi menurut kriteria warna Stern (W1 − W2 &gt; 0,8). Latihan mengubah: Mengapa 2MASS memakai filter K<sub>s</sub> (K-short, 2,16 μm) alih-alih filter K standar (2,20 μm)?</p>
<h4>Batas Cakupan</h4><p>Membahas karakteristik instrumen survei 2MASS, WISE, dan AKARI, bukan algoritma pengindeksan katalog besar (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menyiapkan padanan survei langit radio pada Subbab B.</p>
<p><strong>Sumber:</strong> Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 2 &amp; 3; George H. Rieke (2021), Detection of Light (ed. 3), Bab 1.</p>
</details>
<details>
<summary><h3>B. Survei Radio Utama: NVSS, FIRST, dan HI4PI</h3></summary>
<p><strong>Brief:</strong> Survei radio kontinum dan garis 21 cm seluruh langit melengkapi peta inframerah dengan deteksi elektron relativistik dan gas hidrogen netral.</p>
<h4>Tujuan</h4><p>Membedakan resolusi, sensitivitas struktur luas, dan tujuan ilmiah NVSS, FIRST, serta survei garis H I HI4PI.</p>
<h4>Poin bahasan</h4><p>NVSS (1,4 GHz, VLA konfigurasi D/DnC) memetakan langit utara δ &gt; −40° dengan berkas 45 detik busur; survei ini peka terhadap lobus radio luas, tetapi beresolusi kasar. FIRST (1,4 GHz, VLA konfigurasi B) beresolusi 5 detik busur untuk memisahkan inti dan jet, tetapi kehilangan struktur luas (resolved out). Untuk garis H I 21 cm, HI4PI memadukan Effelsberg 100 m dan Parkes 64 m guna memetakan seluruh bola langit pada resolusi 16,2 menit busur.</p>
<h4>Definisi &amp; notasi</h4><p>NVSS: NRAO VLA Sky Survey (θ = 45", RMS 0,45 mJy/beam); FIRST: Faint Images of the Radio Sky at Twenty-Centimeters (θ = 5", RMS 0,15 mJy/beam).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bandingkan fluks terintegrasi NVSS dan FIRST pada objek sama: jika S<sub>NVSS</sub> &gt;&gt; S<sub>FIRST</sub>, emisi luasnya hilang pada garis dasar panjang FIRST.</p>
<h4>Contoh &amp; latihan</h4><p>Galaksi radio memiliki fluks total S<sub>NVSS</sub> = 180 mJy pada berkas 45 detik busur, tetapi katalog FIRST (berkas 5 detik busur) hanya mencatat sumber pusat 35 mJy. Rasio S<sub>FIRST</sub> / S<sub>NVSS</sub> = 35 / 180 = 0,194 (19,4%) menunjukkan 80,6% emisi berasal dari lobus difus luas berskala puluhan detik busur yang terfilter hilang oleh konfigurasi B FIRST. Latihan meniru: Jika sebuah sumber kompak tak terpecahkan memiliki fluks 24 mJy di NVSS, berapakah fluks yang diharapkan di FIRST (dengan asumsi sumber non-variabel)? Latihan mengubah: Mengapa survei HI4PI memilih teleskop piringan tunggal (Effelsberg dan Parkes) daripada interferometer VLA untuk memetakan gas H I di Bima Sakti?</p>
<h4>Batas Cakupan</h4><p>Membahas fisika-observasional NVSS, FIRST, dan HI4PI, bukan teknik kueri basis data SQL/VO (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menggarisbawahi tantangan mencocokkan posisi antar-survei dengan resolusi berbeda pada Subbab C.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3 &amp; 7; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 16.</p>
</details>
<details>
<summary><h3>C. Pencocokan Silang (Cross-Matching) pada Resolusi Berbeda</h3></summary>
<p><strong>Brief:</strong> Mencocokkan titik 2MASS beresolusi 2 detik busur dengan gumpalan NVSS 45 detik busur berisiko salah jika hanya memakai radius tetap.</p>
<h4>Tujuan</h4><p>Menjelaskan tantangan pencocokan antar-panjang gelombang dan radius pencarian dari ketidakpastian posisi gabungan.</p>
<h4>Poin bahasan</h4><p>Resolusi survei membentang lebih dari satu orde besar: JWST 0,1", 2MASS 2", WISE 6", Herschel/NVSS 18"–45". Ketidakpastian posisi bergantung pada berkas θ dan rasio sinyal terhadap derau (σ<sub>pos</sub> ≈ 0,5 θ / SNR). Radius terlalu sempit membuang pasangan sejati; radius terlalu lebar menangkap kebetulan latar. Untuk dua lobus radio tanpa emisi inti, bandingkan posisi rata-rata dengan pusat galaksi optik/IR.</p>
<h4>Definisi &amp; notasi</h4><p>σ<sub>pos</sub> ≈ θ / (2 · SNR): galat posisi 1σ sumber titik (SNR &gt; 0); σ<sub>gab</sub> = (σ<sub>1</sub><sup>2</sup> + σ<sub>2</sub><sup>2</sup>)<sup>1/2</sup>: galat gabungan dua katalog.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung galat posisi: σ<sub>1</sub> ≈ θ<sub>1</sub> / (2 · SNR<sub>1</sub>), σ<sub>2</sub> ≈ θ<sub>2</sub> / (2 · SNR<sub>2</sub>). 2) Tetapkan radius pencocokan 3σ gabungan: r<sub>match</sub> = 3 · (σ<sub>1</sub><sup>2</sup> + σ<sub>2</sub><sup>2</sup>)<sup>1/2</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Sumber NVSS (θ<sub>1</sub> = 45") terdeteksi pada SNR<sub>1</sub> = 6, sehingga σ<sub>1</sub> ≈ 45 / (2 × 6) = 3,75 detik busur. Untuk katalog WISE W1 (θ<sub>2</sub> = 6,1", SNR<sub>2</sub> = 20), σ<sub>2</sub> ≈ 6,1 / 40 = 0,15 detik busur. Galat gabungan σ<sub>gab</sub> = (3,75<sup>2</sup> + 0,15<sup>2</sup>)<sup>1/2</sup> = 3,753 detik busur, maka radius pencocokan 3σ yang wajar r<sub>match</sub> = 3 × 3,753 = 11,3 detik busur (bukan 2 detik busur!). Latihan meniru: Hitung radius pencocokan 3σ gabungan jika katalog 1 memiliki θ<sub>1</sub> = 18", SNR<sub>1</sub> = 9 dan katalog 2 memiliki θ<sub>2</sub> = 6", SNR<sub>2</sub> = 10. Latihan mengubah: Apa risiko pencocokan silang untuk galaksi radio FR II yang hanya memiliki dua hotspot jauh dari pusat galaksi?</p>
<h4>Batas Cakupan</h4><p>Membahas statistik posisi lintas resolusi berkas, bukan komputasi cross-match jutaan baris katalog (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menyiapkan konstruksi SED gabungan setelah pasangan terverifikasi pada Subbab D.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 3.</p>
</details>
<details>
<summary><h3>D. Konstruksi SED Radio-Inframerah dan Korelasi FIR-Radio</h3></summary>
<p><strong>Brief:</strong> Pada galaksi pembentuk bintang normal, fluks FIR dan radio 1,4 GHz berbanding lurus hingga lima orde besar.</p>
<h4>Tujuan</h4><p>Menjelaskan SED multi-panjang gelombang dengan apertur konsisten dan makna korelasi FIR-Radio (q<sub>IR</sub>).</p>
<h4>Poin bahasan</h4><p>Sebelum menyatukan fluks JWST, Spitzer, Herschel, dan VLA dalam grafik SED (ν S<sub>ν</sub> vs λ), samakan ukuran apertur terintegrasi agar inti NIR tidak dibandingkan dengan seluruh galaksi radio. Pada galaksi pembentuk bintang, bintang masif muda memanaskan debu (FIR ~40–120 μm), lalu meledak sebagai supernova dan mempercepat elektron relativistik (sinkrotron 1,4 GHz). Proses ini menghasilkan korelasi FIR-Radio dengan q<sub>IR</sub> ≈ 2,3–2,6.</p>
<h4>Definisi &amp; notasi</h4><p>q<sub>IR</sub> = log<sub>10</sub>[(F<sub>FIR</sub> / 3,75 × 10<sup>12</sup> Hz) / S<sub>1,4 GHz</sub>] (S<sub>1,4 GHz</sub> &gt; 0, F<sub>FIR</sub> dalam W·m<sup>−2</sup>, S<sub>1,4 GHz</sub> dalam W·m<sup>−2</sup>·Hz<sup>−1</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Konversi S<sub>1,4 GHz</sub> dari Jy ke SI (1 Jy = 10<sup>−26</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>). 2) Hitung q<sub>IR</sub>; jika q<sub>IR</sub> &lt;&lt; 1,8 (ekses radio), galaksi mungkin memiliki jet AGN aktif selain pembentukan bintang.</p>
<h4>Contoh &amp; latihan</h4><p>Galaksi spiral memiliki F<sub>FIR</sub> = 2,0 × 10<sup>−13</sup> W·m<sup>−2</sup> dan S<sub>1,4 GHz</sub> = 0,025 Jy (2,5 × 10<sup>−28</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>). Pembilang ternormalisasi = 2,0 × 10<sup>−13</sup> / (3,75 × 10<sup>12</sup>) = 5,33 × 10<sup>−26</sup> W·m<sup>−2</sup>·Hz<sup>−1</sup>. Maka q<sub>IR</sub> = log<sub>10</sub>(5,33 × 10<sup>−26</sup> / 2,5 × 10<sup>−28</sup>) = log<sub>10</sub>(213,3) = 2,33, nilai khas galaksi pembentuk bintang normal tanpa dominasi jet AGN. Latihan meniru: Hitung q<sub>IR</sub> jika F<sub>FIR</sub> = 1,5 × 10<sup>−13</sup> W·m<sup>−2</sup> dan S<sub>1,4 GHz</sub> = 0,50 Jy; apakah objek ini menunjukkan ekses radio AGN? Latihan mengubah: Mengapa penyamaan apertur (aperture-matched photometry) mutlak diperlukan sebelum memodelkan SED gabungan?</p>
<h4>Batas Cakupan</h4><p>Membahas penyusunan SED radio-IR dan diagnostik korelasi FIR-Radio, bukan fitting SED berbasis MCMC.</p>
<h4>Keterkaitan</h4><p>Menekankan verifikasi titik data SED dari artefak instrumen pada Subbab E.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 5; George H. Rieke (2021), Detection of Light (ed. 3), Bab 1.</p>
</details>
<details>
<summary><h3>E. Menghindari Jebakan Artefak: Sidelobes, RFI, dan Detector Persistence</h3></summary>
<p><strong>Brief:</strong> Titik terang radio atau inframerah dapat berupa sidelobe, sinyal satelit, atau bayangan sisa detektor, bukan objek nyata.</p>
<h4>Tujuan</h4><p>Mengenali dan memverifikasi artefak radio dan inframerah agar tidak salah mengklaim penemuan objek palsu.</p>
<h4>Poin bahasan</h4><p>Pada peta radio interferometri, sumber terang yang belum ter-CLEAN sempurna meninggalkan cincin atau garis sidelobes. RFI dari satelit atau radar dapat membentuk garis sempit atau lonjakan sesaat. Pada kamera inframerah HgCdTe/InSb, muatan terperangkap akibat bintang amat terang muncul lagi sebagai bintik hantu (detector persistence) pada pajanan berikutnya di posisi piksel sama.</p>
<h4>Definisi &amp; notasi</h4><p>RFI: Radio Frequency Interference; Persistence: efek memori muatan laten di piksel detektor IR; Sidelobe palsu: puncak residu berkas kotor.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bandingkan posisi piksel mentah antarposisi dither: sumber langit bergeser, sedangkan persistence tetap pada koordinat detektor (x, y). 2) Cocokkan posisi artefak radio dengan pola simetri dirty beam di sekitar sumber terang.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam dua pajanan berurutan JWST NIRCam (skala piksel 0,031"/piksel) dengan pergeseran dither 15", sumber langit nyata seharusnya bergeser sejauh ΔN = 15 / 0,031 = 484 piksel di detektor. Namun, bintik redup yang muncul setelah bintang terang tetap berada di koordinat piksel (512, 840) pada kedua pajanan sambil meluruh dari 120 ADU menjadi 42 ADU (sisa 42/120 = 35%), membuktikan 100% artefak persistence. Latihan meniru: Hitung pergeseran piksel yang diharapkan untuk sumber langit nyata jika dither 9,3" pada skala 0,031"/piksel. Latihan mengubah: Mengapa artefak sidelobe di sekitar sumber 10 Jy lebih mudah muncul jika kalibrasi fase belum konvergen?</p>
<h4>Batas Cakupan</h4><p>Membahas pengenalan artefak observasional radio dan IR, bukan alur kerja penambangan data otomatis.</p>
<h4>Keterkaitan</h4><p>Menutup aspek praktis pengolahan data sebelum masa depan radio-IR dan peta lintas bahasan Bab 18.</p>
<p><strong>Sumber:</strong> George H. Rieke (2021), Detection of Light (ed. 3), Bab 3 &amp; 4; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 10.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Era Teleskop Generasi Berikutnya dan Peta Lintas Bahasan</h2></summary>
<p><strong>Catatan:</strong> Larik radio seluas kilometer persegi dan sinergi teleskop ruang angkasa membuka tabir fajar kosmik saat bintang dan galaksi pertama menyalakan alam semesta.</p>
<details>
<summary><h3>A. Square Kilometre Array (SKA) dan Next-Generation VLA (ngVLA)</h3></summary>
<p><strong>Brief:</strong> Ribuan antena dan ratusan ribu dipol di dua belahan bumi akan melipatgandakan kepekaan radio hingga puluhan kali.</p>
<h4>Tujuan</h4><p>Menjelaskan arsitektur dan terobosan sains SKA-Low, SKA-Mid, dan ngVLA.</p>
<h4>Poin bahasan</h4><p>SKA mencakup SKA-Low di Australia Barat (131.072 antena dipol logam pada 50–350 MHz) dan SKA-Mid di Afrika Selatan (197 piringan 15 m pada 0,35–15,4 GHz). ngVLA di Amerika Utara merencanakan ~263 antena 18 m pada 1,2–116 GHz, menjembatani celah frekuensi SKA-Mid dan ALMA. Luas pengumpul A<sub>eff</sub> yang jauh lebih besar memungkinkan deteksi pulsar pusat Galaksi, medan magnet kosmik lemah, dan zona layak huni cakram planet.</p>
<h4>Definisi &amp; notasi</h4><p>SKA-Low: 50–350 MHz (dipol aperture array); SKA-Mid: 0,35–15,4 GHz (piringan); ngVLA: 1,2–116 GHz (garis dasar hingga ~8.860 km).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Rasio peningkatan sensitivitas radiometer saat luas pengumpul naik dari A<sub>1</sub> ke A<sub>2</sub> (T<sub>sys</sub> sama): ΔS<sub>2</sub> / ΔS<sub>1</sub> = A<sub>1</sub> / A<sub>2</sub> (A<sub>2</sub> &gt; 0). 2) Perkirakan resolusi sudut maksimum ngVLA pada 100 GHz (λ = 3 mm) dengan garis dasar 1.000 km.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 100 GHz (λ = 0,003 m), inti ngVLA dengan garis dasar B = 1.000 km (10<sup>6</sup> m) mencapai resolusi θ ≈ 206.265 × 0,003 / 10<sup>6</sup> = 0,00062 detik busur (0,62 milidetik busur). Pada jarak 140 pc (daerah pembentuk bintang Taurus), ini setara 0,087 AU (~13 juta km), cukup untuk memotret pembentukan planet berbatu di zona 1 AU! Latihan meniru: Hitung resolusi sudut (detik busur) SKA-Mid pada frekuensi 1,4 GHz (λ = 0,214 m) dengan garis dasar maksimum B = 150 km. Latihan mengubah: Mengapa SKA-Low memakai ratusan ribu antena dipol statis alih-alih piringan parabola yang dapat digerakkan secara mekanis?</p>
<h4>Batas Cakupan</h4><p>Membahas desain observasi dan target sains SKA serta ngVLA, bukan rekayasa perangkat keras korelator superkomputer.</p>
<h4>Keterkaitan</h4><p>SKA-Low juga meneliti kosmologi 21 cm, dibahas pada Subbab B.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3 &amp; 7; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 17.</p>
</details>
<details>
<summary><h3>B. Kosmologi 21 cm: Zaman Kegelapan dan Epoch of Reionization (EoR)</h3></summary>
<p><strong>Brief:</strong> Garis hidrogen 21 cm yang bergeser merah ke frekuensi FM merekam sejarah tiga dimensi alam semesta sebelum galaksi modern terbentuk.</p>
<h4>Tujuan</h4><p>Menghitung frekuensi teramati garis H I 21 cm dari Era Reionisasi (z ~ 6–20) dan menjelaskan tantangan pemisahan sinyal latar depan.</p>
<h4>Poin bahasan</h4><p>Sebelum dan selama Epoch of Reionization (EoR, z ≈ 6–15), hidrogen netral antargalaksi dilubangi gelembung terionisasi oleh cahaya bintang pertama. Garis 21 cm (ν<sub>0</sub> = 1.420,4 MHz) bergeser menjadi ν<sub>obs</sub> = 1.420,4 / (1 + z) MHz (rentang ~70–200 MHz, beririsan dengan siaran FM). Sinyal EoR (~10–30 mK) terkubur di bawah sinkrotron Bima Sakti yang 10<sup>4</sup>–10<sup>5</sup> kali lebih terang, tetapi dapat dipisahkan: spektrumnya mulus, sedangkan struktur 21 cm berfluktuasi tajam terhadap frekuensi.</p>
<h4>Definisi &amp; notasi</h4><p>EoR: Epoch of Reionization (z ≈ 6–15); ν<sub>obs</sub> = 1.420,406 / (1 + z) MHz (z ≥ 0); ΔT<sub>21</sub>: kontras suhu kecerahan 21 cm terhadap CMB (mK).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Konversi redshift z ke frekuensi teramati: ν<sub>obs</sub>(MHz) = 1.420,406 / (1 + z). 2) Redshift dari frekuensi teramati: z = (1.420,406 / ν<sub>obs</sub>) − 1 (ν<sub>obs</sub> &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada puncak EoR, z = 8,5, garis 21 cm tiba di Bumi pada ν<sub>obs</sub> = 1.420,406 / (1 + 8,5) = 1.420,406 / 9,5 = 149,52 MHz (λ = 2,005 m). Jika SKA-Low mengamati pita 100–200 MHz dengan kanal 100 kHz, sinyal dari z = 13,2 (100 MHz) hingga z = 6,1 (200 MHz) memetakan tomografi 3D proses terangnya alam semesta. Latihan meniru: Hitung frekuensi teramati (MHz) garis 21 cm dari Zaman Kegelapan pada redshift z = 19,0. Latihan mengubah: Mengapa emisi sinkrotron Galaksi yang 10.000 kali lebih terang daripada sinyal EoR tetap bisa dipisahkan dalam ruang spektrum?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip tomografi kosmologis 21 cm, bukan pemodelan kosmologi ΛCDM penuh.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pengamatan galaksi awal dengan JWST inframerah dan ALMA submilimeter pada Subbab C.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 17; James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 7.</p>
</details>
<details>
<summary><h3>C. Sinergi Multi-Instrumen: JWST + ALMA pada Galaksi z &gt; 6</h3></summary>
<p><strong>Brief:</strong> JWST melihat bintang muda dan gas terionisasi dalam inframerah; ALMA mengukur debu dingin dan gas molekul galaksi yang sama.</p>
<h4>Tujuan</h4><p>Menjelaskan pelengkapan pengamatan galaksi redshift tinggi oleh JWST (NIR-MIR) dan ALMA (submilimeter).</p>
<h4>Poin bahasan</h4><p>Pada galaksi z &gt; 6 (kurang dari satu miliar tahun setelah Big Bang), JWST mendeteksi bintang melalui pita istirahat UV-optik yang bergeser ke 1–5 μm serta garis gas terionisasi Hα dan [O III] 500,7 nm. ALMA mendeteksi garis inframerah jauh [C II] 157,7 μm dan [O III] 88,36 μm yang bergeser ke submilimeter (1,1–1,6 mm), serta kontinum debu dingin, untuk mengungkap massa gas dan rotasi galaksi awal.</p>
<h4>Definisi &amp; notasi</h4><p>λ<sub>obs</sub> = λ<sub>rest</sub> · (1 + z); [C II] 157,74 μm (ν<sub>rest</sub> = 1.900,54 GHz); [O III] 88,36 μm (ν<sub>rest</sub> = 3.393,01 GHz).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Frekuensi teramati garis submilimeter ALMA pada redshift z: ν<sub>obs</sub> = ν<sub>rest</sub> / (1 + z). 2) Panjang gelombang teramati garis optik JWST: λ<sub>obs</sub> = λ<sub>rest</sub> · (1 + z).</p>
<h4>Contoh &amp; latihan</h4><p>JWST menemukan galaksi z = 8,50 melalui [O III] 0,5007 μm, bergeser ke λ<sub>obs</sub> = 0,5007 × 9,50 = 4,757 μm (NIRSpec). Untuk mengonfirmasi oksigen dan mengukur dinamika gas, ALMA mengamati [O III] 88,36 μm (ν<sub>rest</sub> = 3.393,01 GHz) pada ν<sub>obs</sub> = 3.393,01 / 9,50 = 357,16 GHz (ALMA Pita 7, atmosfer transparan!). Keduanya mengukur pembentukan bintang tanpa debu sekaligus massa debu pada fajar kosmik. Latihan meniru: Hitung frekuensi teramati (GHz) garis [C II] (ν<sub>rest</sub> = 1.900,54 GHz) pada galaksi z = 6,50 dan cek apakah masuk jendela ALMA (35–950 GHz). Latihan mengubah: Mengapa deteksi debu di galaksi z &gt; 7 oleh ALMA mengejutkan model pembentukan debu supernova klasik?</p>
<h4>Batas Cakupan</h4><p>Membahas sinergi JWST dan ALMA untuk objek z &gt; 6, bukan katalog survei luas (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menunjukkan eksperimen radio-IR juga dapat dijangkau melalui sains warga pada Subbab D.</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 17; Thomas L. Wilson et al. (2013), Tools of Radio Astronomy (ed. 6), Bab 14.</p>
</details>
<details>
<summary><h3>D. Sains Warga dan Eksperimen Astronomi Radio Skala Kecil</h3></summary>
<p><strong>Brief:</strong> Antena tanduk papan lapis berlapis foil dan SDR terjangkau memungkinkan pelajar merekam lengan Bima Sakti pada 1420 MHz.</p>
<h4>Tujuan</h4><p>Merancang pengamatan mandiri sederhana untuk badai radio Matahari/Jupiter (Radio JOVE) dan garis H I 21 cm.</p>
<h4>Poin bahasan</h4><p>Astronomi radio dapat dilakukan siang hari atau saat mendung dengan perangkat terjangkau, berbeda dari optik yang rentan polusi cahaya. NASA Radio JOVE memakai dipol sederhana pada 20,1 MHz untuk mendeteksi ledakan radio Jupiter akibat interaksi Io-magnetosfer dan suar Matahari. Antena tanduk piramidal ~1–1,5 m, LNA 1420 MHz, dan penerima Software-Defined Radio (SDR) juga memungkinkan pemula mengukur spektrum Doppler H I 21 cm Bima Sakti dari rumah.</p>
<h4>Definisi &amp; notasi</h4><p>SDR: Software-Defined Radio (penerima digital berbasis USB); LNA: Low-Noise Amplifier dengan filter pita lolos 1420 MHz; Dipol 20,1 MHz.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Panjang dipol setengah gelombang (L ≈ 0,475 λ) pada 20,1 MHz: λ = 299,792 / 20,1 = 14,915 m, L ≈ 7,08 m. 2) Bukaan tanduk 1420 MHz (λ = 0,211 m) untuk berkas ~15°: D<sub>tanduk</sub> ≈ 1,2 λ / θ(rad).</p>
<h4>Contoh &amp; latihan</h4><p>Pelajar membangun tanduk piramidal untuk H I 21 cm (λ = 0,211 m), dengan resolusi berkas θ = 18° (0,314 rad). Lebar bukaannya D<sub>tanduk</sub> ≈ 1,2 × 0,211 / 0,314 = 0,81 m (sekitar 81 cm, praktis dibawa keluar). Pada bujur Galaksi l = 40°, SDR menampilkan puncak H I bergeser −0,25 MHz dari 1.420,41 MHz, menandakan kecepatan gas +52,8 km/s di lengan spiral dalam. Latihan meniru: Hitung panjang antena dipol setengah gelombang (0,475 λ) untuk mendengarkan pancaran meteor atau Jupiter di 24,0 MHz. Latihan mengubah: Mengapa pemasangan filter bandpass sempit di 1420 MHz sebelum atau sesudah LNA pertama sangat penting di wilayah perkotaan?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip antena dan pengukuran sains warga radio, bukan panduan menyolder sirkuit elektronika.</p>
<h4>Keterkaitan</h4><p>Menghubungkan perjalanan radio dan inframerah dengan rumpun Astronomi Observasional pada Subbab E.</p>
<p><strong>Sumber:</strong> James J. Condon &amp; Scott M. Ransom (2016), Essential Radio Astronomy, Bab 3 &amp; 7; Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 8.</p>
</details>
<details>
<summary><h3>E. Peta Lintas Bahasan: Hubungan dengan Buku 13, Buku 15, dan Elektromagnetisme</h3></summary>
<p><strong>Brief:</strong> Radio dan inframerah menjembatani spektroskopi bintang optik dengan sains data survei langit skala besar.</p>
<h4>Tujuan</h4><p>Memetakan cakupan Buku 14 terhadap Elektromagnetisme, spektroskopi optik (Buku 13), kamera optik (Buku 11), dan katalog survei (Buku 15).</p>
<h4>Poin bahasan</h4><p>Buku 14 membahas jendela radio dan inframerah untuk mengungkap alam semesta dingin, berdebu, dan non-termal, tanpa mengulang gelombang Maxwell (Elektromagnetisme) atau sensor CCD/CMOS optik (Buku 11). Untuk garis serapan fotosfer bintang panas, rujuk Buku 13 (Spektroskopi Observasional); untuk analisis statistik jutaan entri 2MASS, WISE, NVSS, dan survei lain, rujuk Buku 15.</p>
<h4>Definisi &amp; notasi</h4><p>Lintas-spektrum: pengamatan sinkron atau berurutan dari radio hingga optik-UV; batas disiplin memisahkan teknik observasi, teori fisika dasar, dan informatika astronomi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Alur observasi multi-panjang gelombang: tentukan mekanisme fisis (dingin/debu → IR/submm; gas netral/magnet/relativistik → radio), periksa jendela atmosfer/L2, pilih resolusi (piringan tunggal atau interferometri), lalu padukan SED.</p>
<h4>Contoh &amp; latihan</h4><p>Meneliti galaksi pembentuk bintang berdebu pada z = 2,0: (1) unduh katalog posisi WISE/NVSS (jembatan ke Buku 15); (2) amati garis Hα (0,6563 μm) di JWST NIRCam pada λ<sub>obs</sub> = 0,6563 × (1 + 2,0) = 1,969 μm (Bab 14), dan amati garis CO(3-2) (ν<sub>rest</sub> = 345,80 GHz) di ALMA Pita 3 pada ν<sub>obs</sub> = 345,80 / 3,0 = 115,27 GHz (Bab 7 &amp; 10); (3) rujuk Buku 13 bila memodelkan garis serapan fotosfer bintang. Latihan meniru: Hitung λ<sub>obs</sub> garis Paα (1,875 μm) dan ν<sub>obs</sub> garis CO(2-1) (230,54 GHz) untuk galaksi pada z = 1,0. Latihan mengubah: Mengapa pemahaman jendela atmosfer dan mekanisme emisi di Buku 14 menjadi prasyarat kritis sebelum analisis katalog di Buku 15?</p>
<h4>Batas Cakupan</h4><p>Menyintesis peta lintas bahasan Buku 14 dalam Astronomi Observasional dan Astrofotografi.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 14 dan mengantar ke Buku 15 (Survei Langit dan Pengolahan Data Katalog Skala Besar).</p>
<p><strong>Sumber:</strong> Bernard F. Burke et al. (2019), An Introduction to Radio Astronomy (ed. 4), Bab 1 &amp; 17; Ian S. Glass (1999), Handbook of Infrared Astronomy, Bab 1.</p>
</details>
</details>

<h1>Karakterisasi Atmosfir: Spektroskopi Saat Transit</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Spektrum transmisi: bintang yang dilewati planet; fitur serapan (H2O, Na, CO2, CH4); spektroskopi emisi dan kecepatan tinggi; biosignature dan false positive; peran JWST; batasan awan dan haze; spektroskopi reflected light direct imaging. TIDAK membahas instrumentasi spektrograf (milik Buku 13 (Astrofisika, Kosmologi, dan Relativitas)), tidak membahas astrobiologi detail (di luar 12 bidang: bidang 06 BIOLOGI).</p>

<details>
<summary><h2>Bab 1: Peta dan Kedudukan Spektroskopi Atmosfer Eksoplanet</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran spektroskopi saat transit dalam ekosistem karakterisasi atmosfer eksoplanet, membedakan informasi yang diperoleh dari transmisi, emisi termal, dan cahaya pantul, serta menetapkan batas terhadap instrumentasi spektrograf dan astrobiologi rinci.</p>
<details>
<summary><h3>A. Spektrum Transmisi sebagai Jendela Komposisi Atmosfer</h3></summary>
<p><strong>Brief:</strong> Memahami prinsip fisik bagaimana atmosfer planet memodulasi radius efektif bintang yang tertutup saat transit primer.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mekanisme penyerapan selektif panjang gelombang oleh limb planet saat transit primer dan membedakan informasi transmisi dari radius bolometrik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Saat transit primer, cahaya fotosfer bintang melewati cincin atmosfer tipis di sekitar terminator planet (limb) sebelum mencapai pengamat</li>
<li>Spesies atom atau molekul yang menyerap foton pada panjang gelombang tertentu membuat atmosfer lebih opak sehingga radius efektif planet tampak lebih besar</li>
<li>Perbandingan kedalaman transit terhadap panjang gelombang membentuk spektrum transmisi yang memuat sidik jari kimia serta tinggi skala atmosfer</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Radius efektif planet R_p(λ) [m], radius bintang R_* [m], kedalaman transit δ(λ) [tanpa dimensi], selisih kedalaman Δδ [ppm], serta luas penampang proyeksi A_p(λ) = π R_p(λ)².</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kedalaman transit monokromatik: δ(λ) = (R_p(λ) / R_*)².</li>
<li>Perkirakan selisih sinyal atmosfer: Δδ ≈ 2 R_p · Δz / R_*², dengan Δz = N_H · H adalah tambahan tinggi atmosfer opak.</li>
<li>Bandingkan nilai Δδ terhadap batas derau fotometrik per saluran panjang gelombang untuk menilai kelayakan deteksi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Planet gas panas dengan R_p = 1,2 R_J (8,58 × 10^7 m) mengorbit bintang R_* = 1,0 R_Sun (6,96 × 10^8 m). Jika satu tinggi skala H = 500 km menambah Δz = 4H = 2,0 × 10^6 m, maka Δδ ≈ 2 × 8,58×10^7 × 2,0×10^6 / (6,96×10^8)² ≈ 7,08 × 10^-4 ≈ 708 ppm. Latihan 1: Hitung Δδ untuk Bumi-analoga (R_p = 6.371 km, R_* = R_Sun, H = 8,5 km, Δz = 3H). Latihan 2: Mengapa planet kecil di sekitar bintang katai M menghasilkan Δδ jauh lebih besar daripada di sekitar bintang tipe G?</p>
<h4>Batas Cakupan</h4>
<p>Hanya memetakan konsep dasar spektroskopi transmisi; penurunan panjang lintasan miring dibahas pada Bab 2, sedangkan ekstraksi kurva cahaya dibahas pada Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan konseptual bagi geometri transit pada Bab 2 dan terhubung langsung dengan definisi tinggi skala pada Bab 3.</p>
<p><strong>Sumber:</strong> Seager &amp; Sasselov (2000), Theoretical Transmission Spectra during Extrasolar Giant Planet Transits, ApJ 537:916–921.</p>
</details>
<details>
<summary><h3>B. Perbandingan Tiga Mode: Transmisi, Emisi, dan Cahaya Pantul</h3></summary>
<p><strong>Brief:</strong> Membedakan geometri pengamatan, wilayah atmosfer yang disampling, dan keunggulan komparatif ketiga mode spektroskopi utama.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih mode spektroskopi yang tepat (transmisi, emisi sekunder, atau pantulan langsung) berdasarkan orbit, temperatur, dan tujuan fisis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transmisi menyampling wilayah terminator pada tekanan rendah (sekitar 0,1–100 mbar) dengan lintasan optik miring yang panjang</li>
<li>Emisi termal saat gerhana sekunder menyampling sisi siang planet pada tekanan lebih dalam (0,01–1 bar) dan peka terhadap profil temperatur vertikal</li>
<li>Spektroskopi cahaya pantul melalui pencitraan langsung memisahkan foton bintang secara spasial sehingga dapat menjangkau planet non-transit pada jarak orbit lebar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Geometri sudut fase α [rad], fluks planet terhadap bintang F_p/F_*, kedalaman gerhana sekunder δ_sec(λ), kontras pantulan C(λ) = A_g(λ) Φ(α) (R_p / a)².</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tentukan apakah planet mengalami transit primer dan gerhana sekunder (sin i ≈ 1, jarak orbit relatif dekat).</li>
<li>Evaluasi rasio sinyal dominan: untuk atmosfer bersuhu tinggi di inframerah tengah gunakan emisi sekunder; untuk penelusuran jejak molekul di terminator gunakan transmisi.</li>
<li>Untuk planet berjarak sudut lebar dari bintang terang (a ≫ R_*), gunakan pendekatan cahaya pantul direct imaging.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Jupiter panas dengan T_eq = 1.500 K pada λ = 4,5 μm, kontras emisi termal mencapai ~1.500–2.500 ppm, jauh di atas kontras cahaya pantul optik (~50–100 ppm). Latihan 1: Hitung kontras pantulan planet gas dingin mirip Jupiter pada kuadratur (α = 90°, Φ ≈ 1/π, A_g = 0,50, R_p = 7,15 × 10^7 m, a = 5,20 AU). Latihan 2: Mengapa awan lebih mudah menutupi fitur pada spektrum transmisi dibandingkan emisi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan tingkat sistem; fisika detail emisi dibahas di Bab 9 dan cahaya pantul di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 1A dan menjadi peta navigasi menuju Bab 9 (emisi) serta Bab 17 (direct imaging).</p>
<p><strong>Sumber:</strong> Madhusudhan (2019), Exoplanetary Atmospheres: Key Insights, Challenges, and Prospects, ARA&amp;A 57:617–663.</p>
</details>
<details>
<summary><h3>C. Tonggak Historis: Dari Prediksi Teoretis hingga Deteksi Na HD 209458b</h3></summary>
<p><strong>Brief:</strong> Menelusuri evolusi awal spektroskopi transit dari prediksi Seager &amp; Sasselov (2000) dan Brown (2001) menuju deteksi pertama Charbonneau dkk. (2002).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan urutan pembuktian sejarah spektroskopi atmosfer eksoplanet pertama dan alasan teknis dipilihnya doublet Natrium.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prediksi teoretis tahun 2000 menunjukkan atom alkali Na I dan K I mendominasi serapan optik Jupiter panas karena temperatur tinggi mencegah kondensasi</li>
<li>Observasi HST/STIS terhadap empat transit HD 209458b menemukan tambahan kedalaman transit 2,32 × 10^-4 pada pita 589,3 nm dengan signifikansi sekitar 4σ</li>
<li>Amplitudo terukur ternyata sekitar sepertiga lebih kecil daripada prediksi model jernih, memicu kesadaran dini mengenai peran awan dan fotoionisasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang gelombang doublet Na I D2/D1: λ = 588,995 nm dan 589,592 nm; ekses kedalaman transit Δδ_Na = (232 ± 57) ppm.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan fluks pita sempit (Δλ ≈ 1,2 nm berpusat di 589,3 nm) terhadap pita kontinum pembanding biru dan merah di sekitarnya.</li>
<li>Verifikasi bahwa sinyal hanya muncul pada fase transit primer dan tidak berkorelasi dengan aktivitas kromosfer bintang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada HD 209458b, radius R_p ≈ 1,35 R_J dan R_* ≈ 1,15 R_Sun, sehingga kedalaman transit kontinum sekitar 1,45% (14.500 ppm) dan ekses Na hanya ~232 ppm (~1,6% dari kedalaman transit). Latihan 1: Konversikan ekses 232 ppm menjadi ketebalan cincin atmosfer Δz dalam kilometer. Latihan 2: Faktor fisik apa yang menyebabkan amplitudo Na terukur lebih rendah daripada prediksi model bebas awan?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada sejarah deteksi awal hingga era HST/STIS; detail fisika garis alkali disajikan pada Bab 5 dan hasil JWST di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Membangun konteks historis sebelum pembahasan panjang lintasan miring di Bab 2 dan fitur alkali di Bab 5.</p>
<p><strong>Sumber:</strong> Charbonneau et al. (2002), Detection of an Extrasolar Planet Atmosphere, ApJ 568:377–384; Snellen et al. (2008), A&amp;A 487:357–362.</p>
</details>
<details>
<summary><h3>D. Parameter Klasifikasi Target: TSM dan ESM untuk Penjadwalan Pengamatan</h3></summary>
<p><strong>Brief:</strong> Mengenal metrik kuantitatif Transmission Spectroscopy Metric (TSM) dan Emission Spectroscopy Metric (ESM) untuk memilih target pengamatan terbaik.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dan menginterpretasikan TSM serta ESM guna memprioritaskan eksoplanet dalam survei spektroskopi ruang angkasa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TSM menggabungkan faktor skala tinggi atmosfer, kedalaman transit, serta kecerahan bintang induk pada pita J (1,25 μm) untuk memprediksi SNR JWST</li>
<li>ESM mengukur rasio sinyal terhadap derau yang diharapkan dalam gerhana sekunder JWST/MIRI LRS pada 7,5 μm berdasarkan fluks benda hitam</li>
<li>Faktor pengali skala dikalibrasi secara empiris berdasarkan kelas ukuran planet (terestrial, sub-Neptunus, Neptunus, dan raksasa gas)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>TSM = s_faktor × (R_p³ T_eq) / (M_p R_*²) × 10^(-m_J / 5); ESM = 4,29 × 10^6 × (B_7,5(T_day) / B_7,5(T_*)) × (R_p / R_*)² × 10^(-m_K / 5).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tentukan kelas radius planet untuk memilih faktor skala s_faktor (misalnya 0,190 untuk R_p &lt; 1,5 R_Earth; 1,26 untuk 1,5–2,75 R_Earth; 1,15 untuk &gt; 4 R_Earth).</li>
<li>Substitusi radius (satuan Bumi), massa (satuan Bumi), temperatur ekuilibrium (K), radius bintang (satuan Matahari), dan magnitudo tampak pita J.</li>
<li>Urutkan kandidat berdasarkan TSM tertinggi untuk prioritas transit atau ESM tertinggi untuk gerhana sekunder.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Target sub-Neptunus dengan R_p = 2,6 R_Earth, M_p = 8,6 M_Earth, T_eq = 280 K, R_* = 0,44 R_Sun, m_J = 9,8 (s_faktor = 1,26) memberi TSM = 1,26 × (17,58 × 280) / (8,6 × 0,1936) × 10^-1,96 ≈ 40,8. Contoh ESM: Untuk planet terestrial panas dengan R_p/R_* = 0,04, B_7,5(T_day)/B_7,5(T_*) = 0,05, dan bintang terang m_K = 9,0, maka ESM = 4,29×10^6 × 0,05 × (0,04)² × 10^(-1,8) ≈ 5,44. Latihan 1: Hitung perubahan TSM jika planet serupa mengorbit bintang dengan m_J = 11,8 (dua magnitudo lebih redup). Latihan 2: Mengapa faktor magnitudo pada TSM dan ESM sama-sama berpangkat −m/5 dan bukan −m/10?</p>
<h4>Batas Cakupan</h4>
<p>Metrik ini merupakan aproksimasi urutan pertama untuk penapisan target, bukan pengganti simulasi radiative transfer penuh atau alat PandExo.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sifat fisis orbit dari Buku 18–19 ke pemilihan target studi kasus JWST pada Bab 15.</p>
<p><strong>Sumber:</strong> Kempton et al. (2018), A Framework for Prioritizing Small Transiting Exoplanets for JWST, PASP 130:114401.</p>
</details>
<details>
<summary><h3>E. Batas Cakupan Disiplin: Spektrografi Instrumen dan Astrobiologi</h3></summary>
<p><strong>Brief:</strong> Menetapkan demarkasi tegas antara fisika atmosfer eksoplanet pada buku ini dengan rekayasa instrumen spektrograf dan kajian biologi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan persoalan astrofisika radiatif-atmosfer dari perancangan optik spektrograf (Buku 13) maupun mekanisme metabolisme biologi (Bidang 06).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku ini menggunakan keluaran spektrum terkalibrasi (fluks terhadap panjang gelombang) dan mengkaji proses fisis transfer radiatif, kimia, serta dinamika atmosfer</li>
<li>Rancangan kisi difraksi, echelle, detektor CCD/HgCdTe, dan sistem optik adaptif dipelajari tersendiri pada Buku 13</li>
<li>Pembahasan biosignature dibatasi pada sifat spektroskopi gas, keseimbangan termodinamika, dan mekanisme false positive abiotik tanpa masuk ke biokimia seluler</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Resolusi spektral R = λ / Δλ sebagai parameter input; laju foton N_photon [s^-1] sebagai batas pengamatan; rasio pencampuran volume VMR [ppm atau mol/mol].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Identifikasi apakah suatu pertanyaan menyangkut desain perangkat keras (alihkan ke Buku 13), proses atmosfer (bahas di sini), atau jalur metabolik makhluk hidup (alihkan ke Bidang 06).</li>
<li>Gunakan parameter instrumen efektif (R, rentang λ, derau per bin) hanya sebagai kendala pengamatan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menghitung apakah resolusi R = 100 memisahkan pita CO2 4,3 μm dari pita H2O termasuk cakupan buku ini, sedangkan merancang sudut blaze kisi echelle adalah cakupan Buku 13. Latihan 1: Klasifikasikan tiga topik berikut ke dalam domain yang tepat: (a) hamburan Mie oleh silikat MgSiO3, (b) stabilitas lapisan antirefleksi lensa ZnSe, (c) sintesis ATP oleh sianobakteri. Latihan 2: Mengapa analisis false positive tetap membutuhkan geokimia abiotik?</p>
<h4>Batas Cakupan</h4>
<p>Mencegah duplikasi materi terhadap Buku 13 (rumpun Astronomi Observasional) dan rumpun Biologi pada Bidang 06.</p>
<h4>Keterkaitan</h4>
<p>Menutup peta pengantar Bab 1 sebelum masuk ke formulasi matematis lintasan optik pada Bab 2.</p>
<p><strong>Sumber:</strong> Burrows (2014), Spectra as Windows into Exoplanet Atmospheres, PNAS 111:12601–12609.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Geometri Transit dan Transfer Radiatif Lintasan Miring</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara kuantitatif lintasan cahaya bintang yang menembus limb atmosfer planet pada sudut datang miring (slant path), menghubungkan kedalaman optik tangensial dengan radius efektif dan pembesaran sinyal terhadap lintasan vertikal.</p>
<details>
<summary><h3>A. Panjang Lintasan Miring (Slant Path) pada Atmosfer Isothermal</h3></summary>
<p><strong>Brief:</strong> Menurunkan aproksimasi panjang lintasan efektif L_s ≈ √(2π R_p H) yang ditempuh berkas foton bintang di sekitar terminator planet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan hubungan antara jarak dampak b, ketebalan atmosfer H, dan kedalaman optik tangensial τ_s.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam geometri transit, foton menembus atmosfer sejajar sumbu pengamatan pada parameter dampak b = R_p + z</li>
<li>Untuk profil kerapatan eksponensial ρ(r) = ρ_0 exp(-(r - R_p)/H) dan H ≪ R_p, integral lintasan sepanjang garis pandang menghasilkan faktor penguatan √(2π R_p / H)</li>
<li>Penguatan geometri inilah yang membuat atmosfer tipis tetap tampak sangat opak saat diamati secara transit dibandingkan pengamatan nadir</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter dampak b [m], koordinat sepanjang garis pandang x [m], tinggi skala H [m], radius referensi R_p [m], rapat kolom miring N_s [m^-2].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Nyatakan jari-jari radial sebagai r(x) = √(b² + x²) ≈ b + x² / (2b).</li>
<li>Integralkan n(x) = n(b) exp(-x² / (2bH)) dari x = −∞ hingga +∞ menggunakan integral Gaussian ∫ exp(-α x²) dx = √(π/α).</li>
<li>Peroleh rapat kolom miring N_s(b) = n(b) √(2π b H) dan rasio penguatan terhadap kolom vertikal N_s / N_v = √(2π b / H).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Jupiter panas (R_p = 7,0 × 10^7 m, H = 5,0 × 10^5 m), faktor penguatan lintasan miring adalah √(2π × 7,0×10^7 / 5,0×10^5) = √(879,6) ≈ 29,7 kali kolom vertikal. Latihan 1: Hitung faktor penguatan untuk Bumi (R_p = 6.371 km, H = 8,5 km). Latihan 2: Apa yang terjadi pada asumsi r ≈ b + x²/(2b) untuk planet kerdil ber-gravitasi rendah dengan atmosfer mengembang (H/R_p ~ 0,1)?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan atmosfer simetris bola, isothermal lokal, dan mengabaikan pembiasan (refraksi) cahaya bintang.</p>
<h4>Keterkaitan</h4>
<p>Menurunkan dasar fisis untuk persamaan kedalaman optik tangensial di Subbab 2B.</p>
<p><strong>Sumber:</strong> Fortney (2005), The Effect of Condensates on the Detectability of Transit Spectroscopy, MNRAS 364:649–653.</p>
</details>
<details>
<summary><h3>B. Kedalaman Optik Tangensial dan Transmisi Limb</h3></summary>
<p><strong>Brief:</strong> Menghitung fraksi foton bintang yang diteruskan pada setiap parameter dampak b melalui hukum Beer-Lambert di lintasan miring.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kedalaman optik τ_s(b, λ) dan mengintegrasikannya terhadap cincin konsentris untuk memperoleh radius efektif R_p(λ).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Intensitas yang melewati cincin pada jarak b berkurang secara eksponensial menurut exp(−τ_s(b, λ))</li>
<li>Kedalaman optik efektif pada b dijumlahkan atas semua spesies absorpsi dan hamburan: τ_s(b, λ) = ∑ n_i(b) σ_i(λ) √(2π b H)</li>
<li>Kontribusi total atmosfer terhadap area tertutup dinyatakan sebagai integral luas cincin 2πb [1 − exp(−τ_s)] db</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman optik tangensial τ_s(b, λ) [tanpa dimensi], penampang lintang total σ(λ) [m^2], kerapatan jumlah n_0 [m^-3], transmitansi T(b, λ) = e^(-τ_s).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung σ(λ) untuk setiap molekul/atom pada temperatur dan tekanan lapisan limb.</li>
<li>Evaluasi τ_s(b, λ) = τ_eq · exp(-(b - R_0)/H) dengan τ_eq = n_0 σ(λ) √(2π R_0 H).</li>
<li>Substitusi ke persamaan radius efektif R_p(λ)² = R_0² + 2 ∫_{R_0}^∞ [1 − exp(−τ_s(b, λ))] b db.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Nilai τ_s ≈ 0,56 adalah ambang ekuivalen di mana ekspresi analitik radius efektif Lecavelier des Etangs bernilai z(λ) = H ln(τ_s(R_0, λ) / 0,56). Jika rasio σ di pusat pita terhadap kontinum adalah 100 dan H = 400 km, tambahan tinggi efektif Δz = 400 × ln(100) ≈ 1.842 km. Latihan 1: Buktikan numerik bahwa ∫_0^∞ [1 − exp(-e^-u)] du = γ_E ≈ 0,5772 (konstanta Euler-Mascheroni) sehingga e^-γ_E ≈ 0,561. Latihan 2: Mengapa tekanan yang tersampling oleh pita serapan kuat jauh lebih rendah daripada di sayap garis?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada absorbsi murni dan hamburan tunggal tanpa emisi termal internal atmosfer planet.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan hasil Subbab 2A dan menjadi rumus kerja bagi slope hamburan Rayleigh pada Bab 8.</p>
<p><strong>Sumber:</strong> Lecavelier des Etangs et al. (2008), Rayleigh Scattering in the Transit Spectrum of HD 189733b, A&amp;A 481:L83–L86.</p>
</details>
<details>
<summary><h3>C. Persamaan Analitik Radius Efektif terhadap Panjang Gelombang</h3></summary>
<p><strong>Brief:</strong> Menggunakan pendekatan analitik z(λ) untuk membaca secara langsung bagaimana tinggi skala H dan opasitas κ(λ) membentuk kontur spektrum.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memakai solusi analitik de Wit &amp; Seager / Lecavelier des Etangs untuk membalikkan gradien spektrum menjadi temperatur atau berat molekul rata-rata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Radius efektif berubah secara logaritmik terhadap penampang lintang serapan σ(λ) dengan kemiringan sebanding terhadap tinggi skala H</li>
<li>Sifat logaritmik ini menyebabkan variasi kelimpahan kimia sebesar satu orde besaran hanya menggeser tinggi atmosfer sekitar 2,3 H</li>
<li>Hubungan z(λ) memisahkan ketergantungan bentuk (H) dari offset vertikal (R_0, P_0, μ)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tinggi atmosfer di atas radius referensi z(λ) = R_p(λ) − R_0 [m], tekanan referensi P_0 [Pa], konstanta Euler-Mascheroni γ_E ≈ 0,5772, konstanta Boltzmann k_B = 1,3806 × 10^-23 J/K.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tulis σ(λ) ∝ λ^α untuk hukum pangkat hamburan atau gunakan tabel σ(λ) molekular.</li>
<li>Gunakan relasi z(λ) = H ln(ξ_i P_0 σ_i(λ) √(2π R_0 H) / (k_B T · e^-γ_E)).</li>
<li>Turunkan terhadap ln λ untuk memperoleh dz / d(ln λ) = α H.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada atmosfer H2/He (μ = 2,3 u), hamburan Rayleigh memiliki α = −4 sehingga kemiringan dz/d(ln λ) = −4H. Jika pada rentang 0,35–0,70 μm radius turun sebesar 1.400 km, maka −4H = −1.400 / ln(2) ≈ −2.020 km, memberi H ≈ 505 km. Latihan 1: Dari H = 505 km dan g = 21,5 m/s², tentukan temperatur efektif limb T. Latihan 2: Mengapa pengukuran H sendiri tidak dapat memisahkan degenerasi T/μ secara tunggal?</p>
<h4>Batas Cakupan</h4>
<p>Tidak berlaku jika terjadi perubahan komposisi vertikal tajam, gradien temperatur curam, atau permukaan opak padat memotong integral di z_cloud.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani integral numerik Subbab 2B ke Bab 3 (degenerasi T/μ) dan Bab 8 (kemiringan haze).</p>
<p><strong>Sumber:</strong> de Wit &amp; Seager (2013), Constraining Exoplanet Mass from Transmission Spectroscopy, Science 342:1473–1477.</p>
</details>
<details>
<summary><h3>D. Efek Pembiasan (Refraction) Atmosfer dan Batas Tekanan Terdalam</h3></summary>
<p><strong>Brief:</strong> Menilai kapan pembelokan berkas cahaya bintang oleh gradien indeks bias atmosfer membatasi kedalaman lapisan terendah yang dapat diamati saat transit.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung sudut belok refraksi δθ dan tekanan kritis P_ref untuk menentukan apakah permukaan planet terestrial dapat disentuh oleh transmisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cahaya bintang yang menembus lapisan gas padat mengalami refraksi ke arah dalam menuju pusat planet akibat peningkatan indeks bias terhadap kerapatan</li>
<li>Untuk pengamat yang sangat jauh, terdapat lapisan batas tekanan di mana berkas cahaya dari tepi jauh bintang dibelokkan melampaui sudut pengamatan</li>
<li>Pada planet dingin bertemperatur rendah di sekitar bintang tipe G/K, refraksi menghalangi transit menyampling troposfer bawah dan permukaan padat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Refraktivitas gas ν = n − 1, sudut defleksi α_r ≈ ν √(2π R_p / H) [rad], rasio sudut bintang R_* / a [rad], tekanan batas refraksi P_ref [bar].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ambil refraktivitas standar pada STP (misalnya N2: ν_0 ≈ 2,98 × 10^-4; H2: ν_0 ≈ 1,38 × 10^-4; CO2: ν_0 ≈ 4,49 × 10^-4).</li>
<li>Bandingkan sudut defleksi kritis α_crit = (R_* + R_p) / a terhadap α_r(P) = (P / P_STP)(T_STP / T) ν_0 √(2π R_p / H).</li>
<li>Selesaikan P_ref ketika α_r(P_ref) = α_crit.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Bumi-analoga (R_* = R_Sun, a = 1 AU, R_p = 6.371 km, H = 8,5 km, T = 250 K), sudut kritis α_crit = R_Sun / 1 AU ≈ 4,65 × 10^-3 rad. Pada atmosfer N2, √(2π R_p / H) ≈ 68,6, sehingga P_ref ≈ (4,65×10^-3 / (2,98×10^-4 × 68,6)) × (250/273) ≈ 0,21 bar (lapisan bawah 1 bar tertutup refraksi!). Latihan 1: Hitung P_ref untuk planet serupa yang mengorbit katai M (R_* = 0,2 R_Sun, a = 0,05 AU). Latihan 2: Bagaimana efek sayap refraksi muncul sesaat sebelum kontak pertama (ingress) dan sesudah kontak keempat (egress)?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada atmosfer transparan tanpa awan tebal; bila awan berada di atas P_ref maka batas observasi ditentukan oleh awan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi batas fisik penting bagi studi biosignature Bumi-analoga pada Bab 16.</p>
<p><strong>Sumber:</strong> Bétrémieux &amp; Kaltenegger (2014), Impact of Atmospheric Refraction: How Deeply Can We Probe Exoplanet Atmospheres during Primary Eclipse?, ApJ 791:7.</p>
</details>
<details>
<summary><h3>E. Asimetri Limb Pagi dan Sore (Morning vs Evening Terminator)</h3></summary>
<p><strong>Brief:</strong> Mengenali konsekuensi transfer radiatif 3D ketika perbedaan temperatur dan awan antara terminator fajar dan senja memengaruhi profil kurva cahaya transit.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan perbedaan kimia/awan di terminator pagi dan sore serta dampaknya terhadap residu ingress dan egress.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada planet terkunci pasang surut (tidal locking), angin superrotasi ekuatorial membawa gas panas dari sisi siang ke terminator sore dan gas dingin dari sisi malam ke terminator pagi</li>
<li>Terminator sore cenderung lebih panas, memiliki tinggi skala H lebih besar, dan relatif lebih bebas awan dibandingkan terminator pagi yang lebih dingin dan berkabut</li>
<li>Asimetri ini menyebabkan bentuk ingress sedikit berbeda dari egress dan memunculkan bias pada retrieval 1D</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Radius terminator pagi R_p,m(λ) dan sore R_p,e(λ), parameter asimetri ΔR = R_p,e − R_p,m [m], deviasi waktu pusat transit Δt_c [s].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Modelkan kurva transit terpisah untuk setengah lingkaran depan (ingress) dan belakang (egress) dengan radius berbeda.</li>
<li>Periksa residu simetris berlawanan tanda saat kontak 1–2 dibandingkan kontak 3–4 (tanda khas perbedaan tinggi limb).</li>
<li>Evaluasi potensi bias temperatur retrieval 1D jika rata-rata linear diterapkan pada spektrum dua limb yang kontras.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Perbedaan temperatur ΔT = 400 K pada Jupiter panas ultrapanas (WASP-76b, g = 6,5 m/s², μ = 2,3 u) memicu selisih tinggi skala ΔH ≈ 220 km; untuk 3 tinggi skala, ΔR ≈ 660 km atau selisih luas cincin yang terukur oleh JWST NIRSpec sebagai residu ingress-egress beberapa puluh ppm. Latihan 1: Mengapa asimetri limb berkurang pada planet berotasi cepat non-terkunci pasang surut? Latihan 2: Bedakan tanda residu asimetri limb dengan tanda lintasan bintik bintang (starspot crossing).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada geometri transit; dinamika angin superrotasi dan sirkulasi 3D penuh dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan geometri transit Bab 2 ke efek 3D di Bab 10 dan bias retrieval di Bab 14.</p>
<p><strong>Sumber:</strong> Line &amp; Parmentier (2016), The Influence of Nonuniform Cloud Cover on Transit Transmission Spectra, ApJ 820:78.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Tinggi Skala Atmosfer, Gravitasi, dan Profil Tekanan-Temperatur</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji parameter termodinamika fundamental yang mengendalikan ketebalan atmosfer—tinggi skala H, massa molekul rata-rata μ, gravitasi permukaan g, temperatur ekuilibrium T_eq, serta keseimbangan radiatif-konvektif.</p>
<details>
<summary><h3>A. Keseimbangan Hidrostatik dan Tinggi Skala H</h3></summary>
<p><strong>Brief:</strong> Menurunkan tinggi skala tekanan atmosfer dari keseimbangan hidrostatik dan hukum gas ideal beserta batas validitasnya.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung tinggi skala H untuk atmosfer primer (H2/He) maupun sekunder (N2, CO2, H2O) secara presisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keseimbangan hidrostatik menyatakan gradien tekanan ke atas mengimbangi berat kolom gas per satuan luas</li>
<li>Penggabungan hukum gas ideal menghasilkan penurunan tekanan eksponensial dengan panjang karakteristik H = k_B T / (μ m_u g)</li>
<li>Perubahan massa molekul rata-rata μ dari 2,3 u (H2/He) ke 28 u (N2) atau 44 u (CO2) menyusutkan tinggi skala lebih dari satu orde besaran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tekanan P [Pa], densitas ρ [kg/m³], gravitasi g = G M_p / R_p² [m/s²], massa atom satuan m_u = 1,6605 × 10^-27 kg, massa molekul rata-rata μ [u].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung gravitasi permukaan g dari massa dan radius planet terukur.</li>
<li>Hitung μ = ∑ X_i μ_i berdasarkan fraksi mol komponen dominan (misalnya 0,85×2 + 0,15×4 ≈ 2,3 u untuk H2/He solar).</li>
<li>Substitusi ke H = k_B T / (μ m_u g) dengan seluruh besaran dalam SI.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Super-Earth GJ 1214b memiliki g = 8,48 m/s² dan T_eq ≈ 580 K. Untuk atmosfer H2/He (μ = 2,3 u), H = (1,3806×10^-23 × 580) / (2,3 × 1,6605×10^-27 × 8,48) ≈ 247 km. Untuk atmosfer uap air murni (μ = 18 u), H menyusut menjadi ≈ 31,6 km (rasio 7,8 kali lebih tipis!). Latihan 1: Hitung tinggi skala atmosfer Venus (T = 737 K, μ = 43,4 u, g = 8,87 m/s²) dan bandingkan dengan Bumi. Latihan 2: Mengapa pengukuran massa M_p dari RV diperlukan sebelum menafsirkan μ?</p>
<h4>Batas Cakupan</h4>
<p>Asumsi isothermal lokal dan gravitasi konstan g(z) ≈ g_0 berlaku untuk ketebalan atmosfer Δz ≪ R_p.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan geometri Bab 2 dan menjadi dasar analisis degenerasi H di Subbab 3B.</p>
<p><strong>Sumber:</strong> Seager (2010), Exoplanet Atmospheres: Physical Processes, Princeton University Press, Bab 2–3.</p>
</details>
<details>
<summary><h3>B. Temperatur Ekuilibrium (T_eq) dan Albedo Bond</h3></summary>
<p><strong>Brief:</strong> Menghitung estimasi temperatur planet dari kesetimbangan radiatif antara fluks bintang yang diserap dan radiasi termal yang dipancarkan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung T_eq di bawah asumsi redistribusi panas penuh maupun sisi siang semata, serta mengevaluasi pengaruh albedo Bond A_B.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daya yang diserap planet adalah π R_p² (1 − A_B) F_inc, dengan F_inc = L_* / (4π a²)</li>
<li>Jika panas terdistribusi merata ke seluruh permukaan (f_rad = 4π R_p²), diperoleh faktor redistribusi f = 1/4</li>
<li>Pada planet tanpa atmosfer yang memancarkan kembali dari sisi siang saja, temperatur sisi siang meningkat sebesar 2^(1/4) hingga (8/3)^(1/4)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Temperatur efektif bintang T_* [K], radius bintang R_* [m], sumbu semimayor a [m], albedo Bond A_B [0–1], faktor redistribusi panas f [1/4 hingga 2/3].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tentukan fluks insolasi S = (R_*/a)² σ_SB T_*^4.</li>
<li>Terapkan kesetimbangan energi: T_eq = T_* √(R_* / (2a)) · (1 − A_B)^(1/4) untuk redistribusi global penuh.</li>
<li>Untuk planet terkunci tanpa redistribusi, ganti faktor √(1/2) sesuai faktor redistribusi Lambertian T_day = T_* √(R_*/a) · (2/3)^(1/4) (1 − A_B)^(1/4).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bumi (T_* = 5.778 K, R_*/a = 4,65 × 10^-3, A_B = 0,30) menghasilkan T_eq = 5.778 × √(2,325×10^-3) × (0,70)^(1/4) ≈ 254,8 K (sekitar 33 K lebih dingin dari suhu permukaan 288 K akibat efek rumah kaca). Latihan 1: Hitung T_day maksimum (tanpa redistribusi, A_B = 0,1) bagi TRAPPIST-1b (T_* = 2.566 K, R_*/a = 0,0483). Latihan 2: Mengapa perbedaan antara T_day terukur dan T_eq menjadi bukti keberadaan atau ketiadaan atmosfer tebal?</p>
<h4>Batas Cakupan</h4>
<p>T_eq mengabaikan pemanasan internal planet (panas sisa pembentukan atau pemanasan pasang surut) dan efek rumah kaca.</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung untuk menafsirkan pengukuran emisi JWST TRAPPIST-1b/c pada Bab 9 dan Bab 15.</p>
<p><strong>Sumber:</strong> Greene et al. (2023), Thermal emission from the Earth-sized exoplanet TRAPPIST-1 b using JWST, Nature 618:39–42.</p>
</details>
<details>
<summary><h3>C. Struktur Profil Tekanan-Temperatur (P–T): Troposfer, Stratosfer, Termosfer</h3></summary>
<p><strong>Brief:</strong> Memahami bentuk fisik profil P–T vertikal dan peran opasitas inframerah serta penyerap optik/UV dalam membentuk inversi termal.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan profil P–T menurun (non-inverted), isotermal, dan inversi termal (stratosfer) serta pengaruhnya pada garis spektral.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada lapisan dalam bertekanan tinggi, transpor konvektif menjaga gradien adiabatik di mana temperatur menurun terhadap ketinggian</li>
<li>Pada tekanan menengah (~1–100 mbar), keseimbangan radiatif menghasilkan zona hampir isotermal atau inversi termal bila ada penyerap UV/optik kuat seperti TiO, VO, FeH, atau O3</li>
<li>Temperatur inversi menghasilkan fitur emisi molekular pada gerhana sekunder alih-alih fitur serapan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gradien suhu adiabatik (d ln T / d ln P)_ad = R / (μ c_p) = ∇_ad, kapasitas kalor molar c_p [J/(mol·K)], kedalaman optik tampak terhadap inframerah γ = κ_vis / κ_IR.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan kriteria Schwarzschild: konveksi terjadi bila |dT/dz| aktual &gt; |dT/dz|_ad.</li>
<li>Terapkan model analitik Guillot (2010) dua-pita: parameter γ &gt; 1 memicu inversi termal di atmosfer atas; γ &lt; 1 menghasilkan temperatur turun monoton.</li>
<li>Cek apakah suhu lokal pada puncak tekanan fitur (1–10 mbar) meningkat atau menurun terhadap ketinggian.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada gas diatomik ideal H2 (derajat kebebasan f = 5), c_p/R = 7/2 sehingga ∇_ad ≈ 0,286. Jika tekanan di troposfer turun dari 10 bar ke 1 bar (Δ ln P = −2,30), suhu adiabatik turun dengan faktor exp(−0,286 × 2,30) ≈ 0,52 kali suhu awal. Latihan 1: Bandingkan ∇_ad untuk gas monoatomik He (c_p/R = 5/2) terhadap CO2 triatomik. Latihan 2: Mengapa TiO dan VO memicu inversi termal pada Jupiter ultrapanas?</p>
<h4>Batas Cakupan</h4>
<p>Parameterisasi analitik 1D mengasumsikan rata-rata horizontal dan mengabaikan pemanasan dinamis gelombang atau arus ekuatorial.</p>
<h4>Keterkaitan</h4>
<p>Mendasari interpretasi fitur emisi atau serapan pada Bab 9 (emisi termal) dan parameterisasi retrieval Bab 14.</p>
<p><strong>Sumber:</strong> Guillot (2010), On the Radiative Equilibrium of Irradiated Planetary Atmospheres, A&amp;A 520:A27.</p>
</details>
<details>
<summary><h3>D. Degenerasi Massa-Radius-Atmosfer dan Peran Berat Molekul μ</h3></summary>
<p><strong>Brief:</strong> Menganalisis bagaimana ketidakpastian massa planet dan degenerasi T–μ–R_0 membatasi inferensi kelimpahan kimia pada spektrum transmisi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan degenerasi utama antara tekanan referensi P_0, kelimpahan gas, μ, dan keberadaan awan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Panjang tinggi skala H hanya membatasi rasio T / (μ g); tanpa kendala massa planet M_p dari RV atau TTV, atmosfer tipis bersuhu panas sulit dibedakan dari atmosfer tebal bersuhu dingin</li>
<li>Pada planet sub-Neptunus, spektrum datar dapat disebabkan oleh awan tinggi pada atmosfer H2/He (μ = 2,3 u) maupun atmosfer sekunder kaya H2O/CO2 (μ ≥ 18 u)</li>
<li>Pengukuran lintas panjang gelombang luas (optik hingga inframerah tengah) membantu memecah degenerasi melalui bentuk sayap pita serapan dan rasio tinggi fitur</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio amplitudo spektral A_spec ∝ H / R_*² = k_B T / (μ m_u g R_*²); ketidakpastian relatif σ_g / g = √[(σ_M / M)² + (2 σ_R / R)²].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Propagasikan galat massa dan radius ke ketidakpastian gravitasi permukaan g.</li>
<li>Periksa apakah ketidakpastian g mendominasi ketidakpastian H sebelum mengklaim metalisitas atmosfer.</li>
<li>Gunakan korelasi fitur serapan ganda (misalnya rasio H2O 1,4 μm terhadap CO2 4,3 μm) untuk membatasi μ.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika massa planet hanya diketahui dengan galat 30% dan radius 3%, maka galat gravitasi g ≈ √(0,30² + 0,06²) ≈ 30,6%, membatasi ketelitian penentuan μ setidaknya pada tingkat ±30% bahkan untuk spektrum sempurna. Latihan 1: Berapa batas galat massa maksimum agar galat g berada di bawah 10%? Latihan 2: Mengapa pengukuran H2O saja tidak selalu mampu memisahkan atmosfer 10× solar dari 100× solar?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada degenerasi tingkat analitik; pemecahan berbasis distribusi posterior dibahas lengkap di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sinergi RV+Transit (Buku 19) dengan karakterisasi awan GJ 1214b pada Bab 8.</p>
<p><strong>Sumber:</strong> Benneke &amp; Seager (2012), Atmospheric Retrieval for Super-Earths: Uniquely Constraining the Atmospheric Composition with Transmission Spectroscopy, ApJ 753:100.</p>
</details>
<details>
<summary><h3>E. Kehilangan Atmosfer (Atmospheric Escape) dan Batas Eksosfer</h3></summary>
<p><strong>Brief:</strong> Menjelaskan dampak radiasi XUV bintang terhadap evaporasi termal dan pengaruhnya terhadap populasi atmosfer yang masih tersisa saat transit.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung energi lepas Jeans dan mengenali indikator garis He I 1083 nm serta Ly-α sebagai pelacak kehilangan atmosfer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Radiasi ekstrem ultraviolet (EUV) dan sinar-X (XUV) memanaskan termosfer hingga ribuan kelvin sehingga partikel ringan (H, He) mencapai kecepatan lepas</li>
<li>Parameter Jeans λ_J membandingkan energi potensial gravitasi terhadap energi termal rata-rata di eksosfer</li>
<li>Aliran keluar gas membentuk ekor kometaris yang menyebabkan transit dalam dan asimetris pada garis Lyman-α (121,6 nm) maupun triplet metastabil He I (1083 nm)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter Jeans λ_J = G M_p m / (k_B T_exo R_exo); laju kehilangan energi-terbatas Ṁ ≈ ε π F_XUV R_p³ / (G M_p) [kg/s].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi λ_J di radius eksosfer di mana lintasan bebas rata-rata setara tinggi skala.</li>
<li>Jika λ_J &lt; 2–3, atmosfer berada dalam rezim escape hidrodinamik (blow-off).</li>
<li>Perkirakan waktu hidup atmosfer t_esc = M_atm / Ṁ dan bandingkan dengan usia sistem bintang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Jupiter panas tipe HD 209458b (M_p = 0,69 M_J, R_p = 1,35 R_J, F_XUV ≈ 5 W/m², ε = 0,15), laju kehilangan massa energi-terbatas Ṁ ≈ 0,15 × π × 5 × (9,65×10^7)³ / (6,674×10^-11 × 1,31×10^27) ≈ 2,4 × 10^7 kg/s (~7,6 × 10^14 kg/tahun atau ~7,6 × 10^17 g/tahun). Latihan 1: Hitung waktu yang dibutuhkan untuk menghilangkan selubung H2 bermassa 1% M_Earth pada laju 10^7 kg/s. Latihan 2: Mengapa garis He I 1083 nm lebih mudah diamati dari Bumi daripada garis Lyman-α?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas evolusi sejarah XUV bintang selama miliar tahun (cakupan Astrofisika Bintang) maupun pemisahan lembah radius (Buku 20).</p>
<h4>Keterkaitan</h4>
<p>Menutup analisis struktur atmosfer Bab 3 sebelum memasuki mekanika kuantum transisi optik pada Bab 4.</p>
<p><strong>Sumber:</strong> Vidal-Madjar et al. (2003), An extended upper atmosphere around the extrasolar planet HD209458b, Nature 422:143–146; Oklopčić &amp; Hirata (2018), ApJ 855:L11.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Transisi Optik, Penampang Lintang Serapan, dan Basis Data Garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan fisika atom-molekul dengan spektrum transmisi dan emisi melalui struktur rovibrasional, profil pelebaran garis (Doppler, Lorentz, Voigt), dan penggunaan basis data opasitas modern.</p>
<details>
<summary><h3>A. Spektrum Rotasi, Vibrasi, dan Elektronik Molekul</h3></summary>
<p><strong>Brief:</strong> Menjelaskan rentang panjang gelombang khas bagi ketiga jenis transisi molekular dalam atmosfer eksoplanet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan transisi elektronik (UV–optik), rovibrasional (NIR–MIR), dan rotasional murni (FIR–submm) beserta syarat momen dipol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transisi elektronik membutuhkan energi beberapa elektronvolt dan muncul di UV–optik (misalnya TiO, O3 Hartley/Chappuis)</li>
<li>Transisi vibrasi-rotasi berada pada orde 0,1–1 eV sehingga mendominasi inframerah dekat hingga tengah (0,7–15 μm) untuk H2O, CO2, CH4, CO</li>
<li>Molekul simetris tanpa momen dipol permanen seperti H2 dan N2 tidak memiliki pita vibrasi-rotasi aktif dipol listrik yang kuat, kecuali melalui tabrakan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Energi transisi E = hν = hc / λ; bilangan gelombang ν̃ = 1/λ [cm^-1]; momen dipol μ_d [C·m]; konstanta rotasi B_e = h / (8π² c I).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan relasi konversi energi-panjang gelombang: λ [μm] = 1,2398 / E [eV].</li>
<li>Periksa apakah molekul memiliki momen dipol permanen (aktif rotasi murni) atau perubahan momen dipol saat vibrasi (aktif IR).</li>
<li>Identifikasi cabang P (ΔJ = −1), Q (ΔJ = 0), dan R (ΔJ = +1) pada struktur pita rovibrasional.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pita vibrasi fundamental asimetris ν3 molekul CO2 terletak pada ν̃ = 2.349 cm^-1, setara dengan panjang gelombang λ = 10^4 / 2.349 ≈ 4,26 μm (fitur ikonik JWST pada WASP-39b). Latihan 1: Konversikan pita rotasi-vibrasi CO pada 2.143 cm^-1 ke dalam mikrometer dan energi elektronvolt. Latihan 2: Mengapa H2 tetap menghasilkan opasitas kontinum di atmosfer raksasa gas meski tidak memiliki momen dipol permanen?</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan mekanika kuantum penyelesaian persamaan Schrödinger penuh untuk osilator anharmonik (cakupan Fisika Atom-Molekul).</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan fisis bagi analisis spesies Na/K (Bab 5), H2O/CO2/CO (Bab 6), dan CH4/NH3 (Bab 7).</p>
<p><strong>Sumber:</strong> Tennyson &amp; Yurchenko (2018), ExoMol: Molecular Line Lists for Exoplanet and Other Atmospheres, Atoms 6:26.</p>
</details>
<details>
<summary><h3>B. Pelebaran Garis: Doppler, Tekanan (Lorentz), dan Profil Voigt</h3></summary>
<p><strong>Brief:</strong> Menghitung lebar garis spektral akibat gerak termal dan tumbukan antarmolekul pada rentang tekanan atmosfer eksoplanet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung HWHM termal dan tumbukan serta memilih profil Voigt saat kedua efek sebanding.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada tekanan rendah (atmosfer atas), gerak termal molekul mendominasi profil Gaussian dengan lebar Doppler sebanding terhadap √(T/m)</li>
<li>Pada tekanan lebih tinggi, tumbukan antarmolekul memendekkan waktu hidup keadaan tereksitasi sehingga menghasilkan sayap Lorentzian lebar yang turun sebagai 1/(Δν)²</li>
<li>Konvolusi profil Doppler dan Lorentz membentuk profil Voigt yang digunakan pada semua kode radiative transfer atmosfer</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lebar Doppler HWHM α_D = (ν_0 / c) √(2 ln 2 · k_B T / m); lebar tekanan α_L = γ_L (P / P_0) (T_0 / T)^n_T.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung α_D dari temperatur lapisan T dan massa molekul m.</li>
<li>Ambil koefisien pelebaran tekanan γ_L (udara atau H2/He) dan eksponen suhu n_T dari basis data garis.</li>
<li>Evaluasi parameter redaman Voigt a = √(ln 2) · (α_L / α_D) untuk menentukan apakah inti atau sayap garis yang dominan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Garis H2O pada ν̃_0 = 7.000 cm^-1 (λ ≈ 1,43 μm, m = 18 u) pada T = 1.000 K memiliki α_D = (7.000 / 3×10^8) × √(1,386 × 1,3806×10^-23 × 1.000 / (18 × 1,6605×10^-27)) ≈ 0,0187 cm^-1. Jika γ_L = 0,05 cm^-1/atm pada P = 1 atm, maka α_L &gt; α_D sehingga sayap Lorentzian mendominasi absorpsi jauh dari pusat garis. Latihan 1: Pada tekanan berapa α_L menjadi sama dengan α_D untuk kasus di atas? Latihan 2: Mengapa koefisien pelebaran H2/He harus dibedakan dari pelebaran N2/O2 (udara Bumi)?</p>
<h4>Batas Cakupan</h4>
<p>Mengabaikan pelebaran Zeeman magnetik dan pelebaran Stark yang hanya relevan di atmosfer ultrapanas terionisasi atau fotosfer bintang.</p>
<h4>Keterkaitan</h4>
<p>Mendasari profil sayap Na/K sub-Lorentzian di Bab 5 serta pemisahan garis tunggal pada HRCCS di Bab 11.</p>
<p><strong>Sumber:</strong> Grimm et al. (2021), HELIOS-K 2.0 Opacity Calculator and Open-source Opacity Database for Exoplanetary Atmospheres, ApJS 253:30.</p>
</details>
<details>
<summary><h3>C. Collision-Induced Absorption (CIA): H2–H2 dan H2–He</h3></summary>
<p><strong>Brief:</strong> Memahami bagaimana tumbukan sesaat antara pasangan molekul non-polar menciptakan dipol induksi dan serapan kontinum di inframerah.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan ketergantungan kuadrat tekanan (∝ P²) dari serapan CIA dan mengenali lokasi pita H2–H2 dominan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pasangan molekul simetris H2–H2 dan H2–He membentuk momen dipol sementara selama tumbukan</li>
<li>Karena melibatkan dua partikel, koefisien serapan CIA sebanding terhadap hasil kali kerapatan jumlah (n_A · n_B ∝ P²)</li>
<li>Pita CIA menghasilkan serapan kontinum halus di sekitar 2,1–2,5 μm dan 10–17 μm yang sering menjadi lantai opasitas pada atmosfer raksasa gas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien absorpsi CIA α_CIA(λ, T) = ∑ κ_{A-B}(λ, T) · n_A · n_B [m^-1], dengan satuan penampang lintang biner κ_{A-B} [m^5].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ambil tabel biner κ_{H2-H2}(λ, T) dan κ_{H2-He}(λ, T) (misalnya dari basis data HITRAN CIA).</li>
<li>Kalikan dengan n_H2² dan n_H2·n_He pada setiap lapisan tekanan-temperatur.</li>
<li>Jumlahkan bersama opasitas molekular untuk membentuk lantai kontinum spektrum.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada atmosfer H2/He (85% H2, 15% He) pada P = 1 bar dan T = 1.000 K, n_tot = P/(k_B T) ≈ 7,24 × 10^24 m^-3. Peningkatan tekanan sebesar 10 kali (menjadi 10 bar) meningkatkan absorpsi CIA hingga 100 kali lipat akibat faktor n_A·n_B. Latihan 1: Mengapa kontribusi CIA H2–H2 sangat kuat memengaruhi spektrum emisi sekunder di sekitar 2,2 μm pada planet masif dingin? Latihan 2: Mengapa CIA bukan merupakan fitur tajam seperti pita CO2?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada CIA H2–H2 dan H2–He; CIA N2–N2 dan CO2–CO2 hanya disinggung sebagai pembanding atmosfer terestrial.</p>
<h4>Keterkaitan</h4>
<p>Menjadi lantai opasitas referensi ketika membaca amplitudo H2O dan CH4 pada Bab 6 dan Bab 7.</p>
<p><strong>Sumber:</strong> Abel et al. (2011), Collision-Induced Absorption by H2 Pairs: From Hundreds to Thousands of Kelvin, J. Phys. Chem. A 115:6805–6812.</p>
</details>
<details>
<summary><h3>D. Basis Data Opasitas Modern: ExoMol, HITRAN, dan HITEMP</h3></summary>
<p><strong>Brief:</strong> Membandingkan cakupan temperatur, kelengkapan garis lemah, dan kesesuaian penggunaan basis data ExoMol, HITRAN, dan HITEMP.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih basis data garis molekular yang sah berdasarkan temperatur target dan resolusi instrumen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>HITRAN dirancang untuk atmosfer Bumi (~296 K) dan sangat akurat di suhu dingin tetapi tidak lengkap pada pita panas (hot bands) di atas ~500 K</li>
<li>HITEMP memperluas HITRAN dengan jutaan garis berenergi tinggi untuk molekul utama seperti H2O, CO2, CO, CH4 hingga ~2.000–4.000 K</li>
<li>ExoMol menyediakan daftar garis ab initio berskala miliaran transisi khusus untuk atmosfer panas eksoplanet dan katai cokelat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah transisi N_lines, energi keadaan bawah E″ [cm^-1], intensitas garis S(T) [cm^-1/(molecule·cm^-2)], fungsi partisi Q(T).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa rentang temperatur validitas basis data terhadap T_eq planet target.</li>
<li>Untuk JWST beresolusi rendah-menengah (R ≈ 100–3.000), gunakan pendekatan correlated-k atau opacity sampling dengan kisi resolusi memadai.</li>
<li>Untuk HRCCS (R ≥ 25.000), pastikan posisi panjang gelombang pusat garis telah terkalibrasi secara eksperimental (MARVEL/empiris).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada T = 1.500 K, daftar garis CH4 yang hanya menggunakan HITRAN meremehkan serapan pita panas di 1,6–3,5 μm secara drastis dibandingkan ExoMol (Yurchenko &amp; Tennyson) yang memuat ~10 miliar transisi. Latihan 1: Kapan HITRAN masih lebih disukai daripada ExoMol untuk planet beriklim sedang (T ≈ 280 K)? Latihan 2: Apa risiko memakai daftar garis murni ab initio tanpa koreksi empiris pada korelasi silang R = 100.000?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik komputasi kuantum kimia ab initio di balik pembuatan daftar garis tersebut.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan teknis standar sebelum memakai opasitas pada Bab 5–7 dan retrieval di Bab 14.</p>
<p><strong>Sumber:</strong> Gordon et al. (2022), The HITRAN2020 molecular spectroscopic database, JQSRT 277:107949; Tennyson et al. (2020), JQSRT 255:107228.</p>
</details>
<details>
<summary><h3>E. Pendekatan Opasitas dalam Model: Line-by-Line, Opacity Sampling, dan Correlated-k</h3></summary>
<p><strong>Brief:</strong> Membandingkan akurasi, beban komputasi, dan artefak numerik dari tiga metode penghitungan transfer radiatif.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih metode penghitungan opasitas yang seimbang antara kecepatan dan ketelitian untuk analisis spektrum.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Line-by-line (LBL) menghitung setiap garis individu pada kisi sangat rapat (Δν̃ ~ 0,001–0,01 cm^-1); paling akurat tetapi sangat mahal secara komputasi</li>
<li>Opacity sampling (OS) mengambil sampel acak atau berjarak tetap dari opasitas LBL pada resolusi sedang (R ~ 10.000–20.000) yang cocok bagi forward model retrieval</li>
<li>Correlated-k mengurutkan distribusi opasitas kumulatif g(k) dalam setiap bin panjang gelombang sehingga menghemat waktu ribuan kali untuk survei beresolusi rendah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Resolusi kisi R_grid, fungsi distribusi kumulatif g(k) ∈ [0,1], bobot kuadratur Gaussian w_j, jumlah titik kuadratur N_g (biasanya 8–20).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi kebutuhan resolusi instrumen R_obs: untuk HRCCS wajib LBL atau OS resolusi tinggi (R_grid ≥ 10 × R_obs).</li>
<li>Untuk JWST NIRSpec/PRISM (R ~ 100), gunakan correlated-k dengan pencampuran acak (random overlap) atau tabel precomputed.</li>
<li>Verifikasi konvergensi dengan membandingkan hasil akhir terhadap uji patok LBL.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menghitung satu spektrum 0,6–5 μm dengan metode LBL pada R = 10^6 memerlukan jutaan titik frekuensi, sementara correlated-k dengan 200 bin dan 16 titik g hanya memerlukan 3.200 evaluasi transfer radiatif (~1.000× lebih cepat). Latihan 1: Mengapa asumsi korelasi vertikal sempurna pada correlated-k dapat gagal bila gradien temperatur sangat curam? Latihan 2: Seberapa besar kesalahan sistematis jika memakai kisi OS beresolusi terlalu rendah (R_grid = 1.000) untuk instrumen R = 3.000?</p>
<h4>Batas Cakupan</h4>
<p>Hanya menjelaskan prinsip pemilihan metode transfer radiatif; tidak membahas arsitektur paralelisasi GPU.</p>
<h4>Keterkaitan</h4>
<p>Mendasari implementasi forward model pada Atmospheric Retrieval di Bab 14.</p>
<p><strong>Sumber:</strong> Garland &amp; Irwin (2019), An Evaluation of the Correlated-k Approximation in Exoplanet Retrieval, MNRAS 484:321–335.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Fitur Serapan Atom Alkali: Natrium (Na I) dan Kalium (K I)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji fisika spektroskopi atom alkali (terutama doublet resonansi Na I D dan K I) yang mendominasi jendela optik atmosfer planet panas, mulai dari sayap tekanan sub-Lorentzian hingga efek pengurangan amplitudo oleh awan dan pelarian eksosfer.</p>
<details>
<summary><h3>A. Struktur Halus Doublet Resonansi Na I (589 nm) dan K I (767/770 nm)</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi panjang gelombang presisi dan rasio kekuatan osilator transisi kopling spin-orbit atom alkali.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali doublet Na I D2/D1 dan K I pada spektrum transmisi optik serta menghitung rasio kekuatan garis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kopling spin-orbit memecah tingkat tereksitasi 3p (Na) dan 4p (K) menjadi dua sublevel P_3/2 dan P_1/2</li>
<li>Pada Na I, transisi D2 (588,995 nm) memiliki bobot statistik dua kali lebih kuat daripada D1 (589,592 nm)</li>
<li>Pada K I, pemisahan lebih lebar yaitu 766,490 nm (D2) dan 769,896 nm (D1) sehingga lebih mudah dipisahkan oleh spektrograf beresolusi menengah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang gelombang vakum/udara λ_D2, λ_D1 [nm]; kekuatan osilator f_D2 ≈ 0,641 dan f_D1 ≈ 0,320 (Na I); pemisahan doublet Δλ_Na = 0,597 nm, Δλ_K = 3,406 nm.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ubah panjang gelombang antara standar udara dan vakum bila membandingkan data tanah dengan satelit.</li>
<li>Periksa apakah resolusi instrumen R mampu memisahkan kedua garis: R_min ≈ λ / Δλ (~987 untuk Na I, ~225 untuk K I).</li>
<li>Cek apakah profil teramati menampilkan rasio inti mendekati 1:1 (tanda garis jenuh optik tebal).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk resolusi R = 100 pada JWST/NIRSpec PRISM, Δλ = 589 nm / 100 = 5,89 nm, jauh lebih lebar daripada Δλ_Na = 0,597 nm sehingga doublet Na tampak sebagai satu fitur tergabung. Pada ESPRESSO (R = 140.000), Δλ = 0,0042 nm sehingga keduanya terpisah sempurna hingga ~140 piksel resolusi. Latihan 1: Hitung resolusi minimum spektrograf untuk memisahkan doublet K I di 768 nm. Latihan 2: Mengapa pada inti garis jenuh perbandingan kedalaman D2/D1 mendekati 1 alih-alih 2?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada garis resonansi utama Na I dan K I; spesies alkali jarang seperti Li I (670,8 nm) dan Rb I tidak dikaji mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep transisi atom Bab 4 ke fitur optik pertama yang terdeteksi secara historis (Bab 1C).</p>
<p><strong>Sumber:</strong> Sing et al. (2008), Hubble Space Telescope STIS Optical Transit Transmission Spectra of HD 209458b, ApJ 686:658–666.</p>
</details>
<details>
<summary><h3>B. Pelebaran Sayap Tekanan Non-Lorentzian oleh Tumbukan H2/He</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mengapa sayap jauh garis Na I dan K I pada atmosfer raksasa gas menyimpang dari profil Lorentzian sederhana.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan sayap inti dekat (Lorentzian) dari sayap jauh quasi-static (potensial interaksi Na-H2/He) dan pengaruhnya terhadap kontinum optik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada jarak detuning ratusan nanometer dari pusat garis, tumbukan tidak dapat dianggap sesaat (impact approximation runtuh)</li>
<li>Perhitungan kuantum kurva potensial interaksi Na–H2 dan K–H2 memprediksi asimetri sayap biru dan merah serta pemotongan eksponensial di sayap jauh</li>
<li>Penggunaan profil Lorentzian murni terlalu melebih-lebihkan absorpsi kontinum optik dan dapat menyembunyikan kemiringan hamburan Rayleigh</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Detuning Δσ = |ν̃ − ν̃_0| [cm^-1], radius kritis Weisskopf, faktor deviasi quasi-static dibandingkan Lorentzian.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Identifikasi zona validitas impact approximation (Δλ &lt; beberapa nm) terhadap zona quasi-static (Δλ &gt; 10–100 nm).</li>
<li>Gunakan tabel sayap potensial Allard dkk. untuk Na–H2/He dan K–H2/He dalam pemodelan 0,4–1,0 μm.</li>
<li>Periksa apakah sayap merah K I memanjang hingga ~0,9–1,0 μm dan berinteraksi dengan pita H2O.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada atmosfer jernih WASP-96b (T_eq ≈ 1.285 K, P_limb ~ 1–100 mbar), sayap Na I melebar sangat jauh (FWHM mencapai puluhan nanometer) dan secara jelas mengalahkan hamburan Rayleigh, yang menjadi bukti atmosfer nyaris bebas awan. Latihan 1: Bagaimana cara membedakan pelebaran sayap Na yang lebar akibat tekanan tinggi dari kelimpahan Na yang besar? Latihan 2: Mengapa sayap K I pada 0,8–0,9 μm dapat mengganggu penentuan baseline pita air di 0,94 μm?</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan integral potensial ab initio Born-Oppenheimer pasangan Na–H2.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teori pelebaran Voigt di Bab 4B dan menjadi diagnostik penting untuk awan pada Bab 8.</p>
<p><strong>Sumber:</strong> Nikolov et al. (2018), An absolute sodium abundance for a cloud-free 'hot Saturn' exoplanet, Nature 557:526–529; Allard et al. (2019), A&amp;A 628:A120.</p>
</details>
<details>
<summary><h3>C. Kondisi Kondensasi, Fotoionisasi, dan Batas Temperatur Alkali</h3></summary>
<p><strong>Brief:</strong> Menentukan kapan Na dan K berada dalam fase gas bebas versus terkondensasi ke dalam Na2S/KCl atau terionisasi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memprediksi keberadaan fitur Na I dan K I pada spektrum transmisi berdasarkan kurva kondensasi dan fluks UV bintang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Di bawah T ≈ 900–1.100 K, natrium terkondensasi menjadi Na2S(s) dan kalium menjadi KCl(s) sehingga fitur gas optiknya menghilang dari terminator</li>
<li>Pada planet ultrapanas (T &gt; 2.200 K), Na I dan K I mulai terionisasi secara termal (Saha) dan oleh radiasi UV bintang menjadi Na II/K II yang tidak memiliki garis resonansi optik</li>
<li>Keberadaan Na I yang kuat menjadi jendela termal tidak langsung untuk membatasi suhu atmosfer atas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Temperatur kondensasi T_cond(P) [K], potensial ionisasi I_Na = 5,139 eV dan I_K = 4,341 eV, persamaan keseimbangan Saha.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan profil P–T limb terhadap kurva stabilitas kondensasi Na2S dan KCl.</li>
<li>Periksa tingkat ionisasi termal dengan persamaan Saha n_ion / n_0 ∝ T^(3/2) exp(-I / (k_B T)).</li>
<li>Pastikan absennya Na bukan disebabkan oleh penutup awan silikat pada ketinggian lebih tinggi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Energi ionisasi kalium (4,34 eV) lebih rendah daripada natrium (5,14 eV), sehingga pada atmosfer ultrapanas T = 2.500 K dan P = 1 mbar, fraksi ionisasi K jauh melampaui Na. Latihan 1: Urutkan spesies Na, K, dan Fe berdasarkan kecenderungan terkondensasi lebih awal saat atmosfer mendingin. Latihan 2: Bagaimana cara membedakan deplesi Na akibat kondensasi Na2S dibandingkan penyembunyian oleh kabut foto-kimia?</p>
<h4>Batas Cakupan</h4>
<p>Reaksi kimia kondensasi heterogen pada permukaan butir debu dibahas secara rinci pada Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Mengkaitkan keseimbangan termal Bab 3 dengan deteksi kabut/awan Bab 8.</p>
<p><strong>Sumber:</strong> Visscher et al. (2010), Atmospheric Chemistry in Giant Planets, Brown Dwarfs, and Low-Mass Dwarf Stars. II, ApJ 716:1060.</p>
</details>
<details>
<summary><h3>D. Inti Garis Na I Resolusi Tinggi sebagai Pelacak Termosfer</h3></summary>
<p><strong>Brief:</strong> Memanfaatkan pengamatan darat beresolusi tinggi (R ≥ 45.000) untuk menyampling ketinggian ekstrem di atas level milibar.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kedalaman inti garis sempit Na I dan menghubungkannya dengan profil suhu termosfer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada resolusi tinggi, inti sempit D2 dan D1 tetap sangat opak hingga tekanan mikrobar (10^-6 bar), jauh di atas zona yang dijangkau spektrum beresolusi rendah</li>
<li>Perbedaan tinggi serapan antara sayap dan inti garis memungkinkan pemetaan gradien temperatur vertikal di atmosfer atas</li>
<li>Pergeseran Doppler dan pelebaran garis inti mengungkap kecepatan angin malam-ke-siang atau atmosfer atas yang sedang memuai</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman relatif F_in/F_out(λ), pergeseran kecepatan Δv = c Δλ / λ_0 [km/s], pita integrasi sempit (misalnya 0,15 Å dan 0,75 Å).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Koreksi garis tellurik H2O dan O2 sekitar 589 nm menggunakan model atmosfer Bumi atau pembagian kurva out-of-transit.</li>
<li>Ukur kedalaman transit inti Na pada beberapa lebar pita (misalnya 0,15 Å, 0,30 Å, 0,75 Å).</li>
<li>Koreksi efek Rossiter-McLaughlin bintang agar tidak mengontaminasi sinyal inti planet.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengamatan HARPS terhadap HD 189733b mengukur ekses serapan inti Na D2 sebesar ~0,64% dalam pita sempit 0,15 Å, menunjukkan termosfer jauh lebih panas (~3.000 K) dibanding suhu ekuilibrium (1.200 K). Latihan 1: Berapa pergeseran panjang gelombang Δλ untuk angin berkecepatan 4 km/s pada garis Na D2 (588,995 nm)? Latihan 2: Mengapa bintik bintang dapat menciptakan sinyal Na palsu jika garis D bintang bervariasi?</p>
<h4>Batas Cakupan</h4>
<p>Detail korelasi silang molekul dan deteksi angin kecepatan tinggi dibahas secara penuh pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari spektroskopi resolusi rendah menuju metode resolusi tinggi Bab 11.</p>
<p><strong>Sumber:</strong> Wyttenbach et al. (2015), Spectrally resolved detection of sodium in the atmosphere of HD 189733b with the HARPS spectrograph, A&amp;A 577:A62.</p>
</details>
<details>
<summary><h3>E. Kesalahan Tafsir Umum: Aktivitas Kromosfer Bintang vs Atmosfer Planet</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi bahaya salah mengira variasi garis Na I dan K I pada bintang aktif sebagai atmosfer planet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi keaslian sinyal alkali menggunakan kontrol garis bintang seperti Ca II H&amp;K atau H-α.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Garis Na I D juga terbentuk kuat di fotosfer dan kromosfer bintang induk; fluktuasi magnetik atau flare dapat mengubah kedalaman inti garis selama transit</li>
<li>Efek Rossiter-McLaughlin (CLV+RM) mendistorsi profil garis bintang ketika planet menutupi bagian cakram bintang yang berotasi atau memiliki limb darkening berbeda</li>
<li>Kontaminasi ini sering muncul sebagai pola berbentuk 'W' atau 'M' pada spektrum transmisi resolusi tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pergeseran kecepatan proyeksi bintang v sin i [km/s], indeks aktivitas kromosfer log R'_HK, rasio fluks inti terhadap sayap.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Plot spektrum transmisi dalam kerangka bintang maupun kerangka planet (sinyal planet harus membentuk jejak diagonal mengikuti kecepatan orbital K_p sin φ).</li>
<li>Periksa garis kontrol non-planet (seperti Fe I terisolasi atau Ca II) untuk mendeteksi anomali kromosfer.</li>
<li>Simulasikan model center-to-limb variation (CLV) bersama RM sebelum mengklaim deteksi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada planet tipe Jupiter panas di sekitar bintang aktif (v sin i = 10 km/s), planet yang lewat dapat menimbulkan distorsi spektral semu hingga ratusan ppm pada garis Na D tanpa adanya Na planet sama sekali. Latihan 1: Bagaimana jejak waktu-kecepatan sinyal sejati planet berbeda dari distorsi garis bintang stasioner? Latihan 2: Mengapa transit yang melewati bintik bintang gelap cenderung memperbesar sinyal Na terukur?</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan umum tentang efek kontaminasi bintik/fakula pita lebar (TLSE) diselesaikan pada Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Mengantisipasi kajian kontaminasi bintang pada Bab 13 dan korelasi silang Bab 11.</p>
<p><strong>Sumber:</strong> Casasayas-Barris et al. (2020), Is there Na I in the atmosphere of HD 209458b?, A&amp;A 635:A205.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Molekul Pembawa Oksigen dan Karbon: H2O, CO2, dan CO</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pita vibrasi-rotasi utama tiga molekul paling diagnostik bagi metalisitas dan rasio C/O atmosfer eksoplanet: uap air (H2O), karbon dioksida (CO2), dan karbon monoksida (CO).</p>
<details>
<summary><h3>A. Pita Serapan Uap Air (H2O) pada Inframerah Dekat dan Tengah</h3></summary>
<p><strong>Brief:</strong> Memetakan pita overtone dan fundamental H2O serta memahami mengapa ia menjadi molekul pertama yang paling sering terdeteksi pada Jupiter panas.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali lokasi pita H2O utama (0,94; 1,15; 1,4; 1,9; 2,7; 6,3 μm) dan menghitung rasio tinggi relatif antar pita.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pita H2O pada 1,4 μm (overtone/kombinasi) berada tepat di tengah jendela kepekaan HST/WFC3 (1,1–1,7 μm), menjadikannya penanda historis utama</li>
<li>Jendela yang lebih kuat terletak pada 1,9 μm, 2,7 μm (pita fundamental ν1/ν3), serta 6,3 μm (bending mode ν2) yang kini teramati tajam oleh JWST</li>
<li>Perbandingan kedalaman pita 1,4 μm terhadap 2,7 μm membantu menguji apakah suatu pelemahan sinyal disebabkan oleh awan atau kelimpahan rendah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang gelombang pusat pita H2O: 1,40 μm, 1,87 μm, 2,67 μm, 6,27 μm; fraksi pencampuran volume log(X_H2O).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ukur tinggi pita 1,4 μm relatif terhadap baseline 1,25 μm (indeks kedalaman H2O).</li>
<li>Periksa apakah pita 2,7 μm tumpang tindih dengan pita CO2 di 2,7–2,8 μm sebelum mengaitkan seluruh sinyal ke H2O.</li>
<li>Gunakan model kontinum pada rentang lebar (1–6 μm) untuk membatasi tekanan puncak awan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada survei HST/WFC3, kedalaman pita H2O 1,4 μm pada WASP-17b mencapai sekitar 1,5–2 tinggi skala di atas kontinum 1,25 μm, sedangkan pada HD 209458b hanya ~0,8 tinggi skala akibat awan sebagian. Latihan 1: Urutkan kekuatan relatif penampang lintang serapan H2O pada 0,94 μm, 1,4 μm, dan 2,7 μm. Latihan 2: Mengapa pengukuran pita 1,4 μm semata sulit membedakan kelimpahan H2O 1× solar dari 100× solar?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada identifikasi pita spektral dan diagnostik dasar H2O; detail studi kasus WASP-39b disajikan di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Membangun struktur inti spektroskopi inframerah sebelum membahas CO2 (6B) dan rasio C/O (6D).</p>
<p><strong>Sumber:</strong> Deming et al. (2013), Infrared Transmission Spectroscopy of the Exoplanets HD 209458b and XO-1b Using HST/WFC3, ApJ 774:95.</p>
</details>
<details>
<summary><h3>B. Pita Karbon Dioksida (CO2) 4,3 μm sebagai Indikator Metalisitas</h3></summary>
<p><strong>Brief:</strong> Menjelaskan sensitivitas ekstrem pita ν3 CO2 di 4,3 μm terhadap peningkatan unsur berat (metalisitas [M/H]) atmosfer.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan secara kimia mengapa kelimpahan CO2 berskala kuadratis terhadap metalisitas (X_CO2 ∝ Z²).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reaksi keseimbangan gas-air CO + H2O ⇌ CO2 + H2 mengontrol fraksi mol CO2 di atmosfer ber-H2</li>
<li>Karena CO dan H2O masing-masing membawa satu atom berat (C/O), peningkatan metalisitas Z sebesar 10× menaikkan kelimpahan CO2 sekitar 100×</li>
<li>Pita ν3 CO2 di 4,2–4,5 μm merupakan salah satu pita molekul terkuat di seluruh inframerah sehingga terdeteksi pertama kali oleh JWST/NIRSpec pada WASP-39b (26σ)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstanta kesetimbangan K_eq(T) = (X_CO2 X_H2) / (X_CO X_H2O); pita fundamental ν3 pada 4,26 μm dan pita kombinasi 2,7 μm serta 2,0 μm; pita bending ν2 pada 15 μm.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tulis hukum aksi massa CO + H2O ⇌ CO2 + H2 dalam atmosfer dominan H2 (X_H2 ≈ konstan).</li>
<li>Substitusi X_CO ∝ Z dan X_H2O ∝ Z untuk memperoleh ketergantungan X_CO2 ∝ K_eq(T) · Z².</li>
<li>Bandingkan rasio amplitudo pita CO2 4,3 μm terhadap H2O 2,7 μm untuk menurunkan metalisitas efektif atmosfer.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika metalisitas atmosfer naik dari 1× solar ke 10× solar pada T = 1.100 K (di mana CO dan H2O naik ~10×), kelimpahan CO2 meningkat sekitar 100× dan menghasilkan lonjakan kedalaman transit drastis pada 4,3 μm (~400–600 ppm di atas baseline pada Saturnus panas WASP-39b). Latihan 1: Bagaimana perilaku pita CO2 4,3 μm ketika metalisitas naik melampaui ~300× solar sehingga H2 tidak lagi dominan? Latihan 2: Mengapa pita 15 μm CO2 sangat berguna pada gerhana sekunder TRAPPIST-1b dan c?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kesetimbangan kimia pita CO2; perdebatan keberadaan atmosfer CO2 pada planet berbatu dibahas pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan 6A dan menjadi penanda metalisitas paling tajam pada studi JWST Bab 15.</p>
<p><strong>Sumber:</strong> JWST Transiting Exoplanet Community Early Release Science Team (2023), Identification of carbon dioxide in an exoplanet atmosphere, Nature 614:649–652.</p>
</details>
<details>
<summary><h3>C. Karbon Monoksida (CO) pada 2,3 μm dan 4,7 μm</h3></summary>
<p><strong>Brief:</strong> Mengenali struktur pita rovibrasional CO yang unik serta peran CO sebagai penyimpan karbon dominan pada atmosfer panas.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan fitur pita overtone CO (2,35 μm) dan fundamental (4,67 μm) serta memanfaatkannya dalam memisahkan CO dari CO2.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Karena energi ikat triple bond yang sangat kuat, CO tetap stabil secara termokimia hingga di atas 3.000 K</li>
<li>Pada suhu tinggi dan tekanan rendah (T ≳ 1.100 K pada 1 bar), CO mengalahkan CH4 sebagai reservoir utama karbon</li>
<li>Pita CO 4,7 μm memiliki struktur cabang P dan R khas yang mudah dikenali oleh JWST maupun spektrograf resolusi tinggi darat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat pita fundamental CO v=1–0 pada 4,67 μm (2.143 cm^-1); overtone pertama v=2–0 pada 2,35 μm (4.260 cm^-1); rasio pencampuran X_CO.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Identifikasi perpotongan kestabilan CO = CH4 pada ruang P–T (garis transisi termokimia).</li>
<li>Pisahkan sinyal CO (4,5–5,0 μm) dari sayap merah CO2 (4,2–4,5 μm) dan pita H2O.</li>
<li>Di resolusi tinggi, gunakan daftar garis rapat CO di 2,35 μm untuk cross-correlation.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada batas kesetimbangan termokimia CO + 3H2 ⇌ CH4 + H2O di T = 1.000 K dan P = 1 bar, keduanya setara secara orde besaran; menaikkan T menjadi 1.500 K menggeser karbon secara mutlak ke CO. Latihan 1: Mengapa pada pengamatan Spitzer/IRAC 4,5 μm (pita fotometri lebar 4,0–5,0 μm) sinyal CO dan CO2 tidak dapat dipisahkan? Latihan 2: Seberapa besar kontribusi CO pada spektrum 2,35 μm dibanding 4,67 μm?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada identifikasi pita; kegunaan CO untuk mengukur kecepatan angin Doppler pada HRCCS dibahas di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kimia karbon CO–CH4 ke Bab 7 dan rasio C/O di Subbab 6D.</p>
<p><strong>Sumber:</strong> Snellen et al. (2010), The orbital motion, absolute mass and high-altitude winds of exoplanet HD 209458b, Nature 465:1049–1051.</p>
</details>
<details>
<summary><h3>D. Rasio C/O sebagai Pelacak Lokasi Pembentukan Planet</h3></summary>
<p><strong>Brief:</strong> Menjelaskan hubungan antara rasio karbon terhadap oksigen (C/O) atmosfer dengan garis salju (snowlines) di cakram protoplanet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rasio C/O dari kelimpahan terukur H2O, CO2, CO, dan CH4 serta menafsirkan implikasi migrasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada cakram protoplanet, kondensasi bertahap H2O, CO2, dan CO membentuk variasi spasial rasio C/O dalam fase gas dan padat</li>
<li>Planet yang mengakresi gas di luar garis salju H2O tetapi di dalam garis salju CO cenderung memiliki C/O gas super-solar (&gt; 0,55)</li>
<li>Pengukuran bersamaan atas pembawa oksigen (H2O) dan karbon (CO, CO2, CH4) memungkinkan estimasi C/O atmosfer secara pengamatan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>C/O = (X_CO + X_CO2 + X_CH4) / (X_H2O + X_CO + 2 X_CO2); nilai solar referensi C/O_☉ ≈ 0,55.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ekstrak median dan rentang kredibel 68% dari masing-masing fraksi mol gas (X_i) hasil retrieval.</li>
<li>Hitung distribusi posterior C/O menggunakan seluruh sampel rantai MCMC/nested sampling (bukan sekadar nilai median terpisah).</li>
<li>Bandingkan C/O atmosfer terhadap nilai C/O bintang induknya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika suatu planet memiliki X_H2O = 2×10^-4, X_CO = 5×10^-4, X_CO2 = 1×10^-5, dan X_CH4 = 1×10^-6, maka C/O = (5,11×10^-4) / (7,2×10^-4) ≈ 0,71 (super-solar). Latihan 1: Bagaimana nilai C/O berubah jika X_H2O menurun menjadi 5×10^-5 sementara X_CO tetap? Latihan 2: Mengapa erosi inti padat atau polusi planetesimal es dapat membalikkan interpretasi C/O tinggi?</p>
<h4>Batas Cakupan</h4>
<p>Kaitan ketat dengan teori pembentukan cakram dibahas secara penuh pada Buku 17 dan 22; di sini hanya fokus pada pengukurannya dari spektrum.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan ketiga molekul Bab 6 ke dalam satu metrik astrofisika pembentukan planet.</p>
<p><strong>Sumber:</strong> Öberg et al. (2011), The Effects of Snowlines on C/O in Planetary Atmospheres, ApJ 743:L16.</p>
</details>
<details>
<summary><h3>E. Kesetimbangan Termokimia vs Tumpang Tindih Pita di Inframerah</h3></summary>
<p><strong>Brief:</strong> Menelaah risiko salah identifikasi ketika pita H2O, CO2, dan CO tumpang tindih pada spektrograf beresolusi rendah.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi degenerasi spektral di wilayah 2,7 μm dan 4,5 μm serta menentukan lebar jendela pengamatan optimal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada 2,6–2,9 μm, pita kuat H2O dan pita kombinasi CO2 bertumpuk hampir sempurna di resolusi R ≤ 100</li>
<li>Pada 4,2–5,0 μm, transisi tajam CO2 4,3 μm menyambung ke sayap CO 4,7 μm dan fitur SO2 4,05 μm</li>
<li>Pengamatan kontinu dengan cakupan lebar (misalnya 1–5 μm NIRSpec/G395H) jauh lebih kuat memecah degenerasi dibanding pengukuran satu pita</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lebar resolusi spektral Δλ = λ / R; indeks korelasi antar parameter posterior ρ(X_CO2, X_H2O).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa matriks kovarians posterior antara X_H2O, X_CO2, dan X_CO.</li>
<li>Lakukan uji Bayes factor (Δ ln Z) antara model penuh dan model tanpa satu spesies untuk mengukur signifikansi deteksi setiap molekul.</li>
<li>Verifikasi bahwa fitur terdeteksi tidak berasal dari artefak pengurangan latar instrumen.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebelum JWST, kelebihan kedalaman transit pada pita Spitzer 4,5 μm (dibanding 3,6 μm) dapat dijelaskan baik oleh CO, CO2, maupun keduanya secara bersamaan. Dengan NIRSpec G395H (R ≈ 2.700), puncak CO2 di 4,3 μm dan puncak SO2 di 4,05 μm terpisah jelas. Latihan 1: Berapa beda panjang gelombang minimum antara puncak SO2 4,05 μm dan CO2 4,26 μm, serta berapa resolusi R minimum untuk memisahkannya? Latihan 2: Mengapa uji leave-one-out Bayes factor wajib dilakukan sebelum mengumumkan deteksi molekul?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik statistik nested sampling secara algoritmik (dibahas pada Bab 14).</p>
<h4>Keterkaitan</h4>
<p>Menutup analisis molekul C/O utama sebelum memasuki metana dan fotokimia non-ekuilibrium pada Bab 7.</p>
<p><strong>Sumber:</strong> Madhusudhan (2012), C/O Ratio as a Dimension for Characterizing Exoplanetary Atmospheres, ApJ 758:36.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Metana (CH4), Amonia (NH3), dan Fotokimia Non-Ekuilibrium</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas spektroskopi molekul tereduksi (CH4, NH3) serta proses non-ekuilibrium utama—pencampuran vertikal (quenching) dan fotodisosiasi UV—yang membentuk produk fotokimia seperti SO2 dan HCN.</p>
<details>
<summary><h3>A. Pita Serapan Metana (CH4) pada 1,66; 2,3; 3,3; dan 7,7 μm</h3></summary>
<p><strong>Brief:</strong> Memetakan lokasi dan kekuatan relatif pita rovibrasional metana serta menjelaskan anomali deplesi CH4 historis pada Jupiter panas.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali fitur CH4 utama pada rentang inframerah dekat-tengah dan membedakannya dari fitur H2O dan CO.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Metana memiliki mode regangan C–H fundamental ν3 yang sangat kuat di 3,31 μm dan mode tekuk ν4 di 7,65 μm</li>
<li>Pada atmosfer bersuhu T ≲ 800 K di bawah keseimbangan termokimia, CH4 mendominasi karbon dan menghasilkan serapan dramatis pada 3,3 μm</li>
<li>Sebelum era JWST, beberapa planet dingin seperti GJ 436b dan WASP-107b menunjukkan ketiadaan CH4 yang mengejutkan, memicu hipotesis pemanasan internal dan quenching</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat pita CH4: 1,66 μm (2ν3), 2,20–2,35 μm, 3,31 μm (ν3), 7,65 μm (ν4); fraksi pencampuran volume log(X_CH4).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan puncak transmisi di 3,3 μm terhadap jendela transparan di 3,8–4,0 μm.</li>
<li>Periksa apakah sinyal 2,3 μm tercampur oleh overtone CO di 2,35 μm.</li>
<li>Cocokkan kelimpahan CH4 terhadap prediksi termokimia pada suhu ekuilibrium dan tekanan 1–10 mbar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada sub-Neptunus K2-18b (T_eq ≈ 255 K), JWST NIRISS dan NIRSpec mendeteksi pita CH4 tajam di 1,7 μm, 2,3 μm, dan 3,3 μm dengan fraksi mol sekitar ~1% (log X_CH4 ≈ −2). Latihan 1: Hitung pergeseran energi dari pita fundamental ν3 (3,31 μm) ke overtone pertama 2ν3 (1,66 μm). Latihan 2: Mengapa deteksi CH4 pada planet bersuhu ~1.000 K sangat peka terhadap rasio C/O dan metalisitas?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas spektroskopi CH4 pada atmosfer Tata Surya secara komparatif (cakupan Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sistem karbon CO/CO2 (Bab 6) ke fotokimia dan studi kasus K2-18b pada Bab 15.</p>
<p><strong>Sumber:</strong> Madhusudhan et al. (2023), Carbon-bearing Molecules in a Possible Hycean Atmosphere, ApJL 956:L13 (arXiv:2309.05566).</p>
</details>
<details>
<summary><h3>B. Amonia (NH3) sebagai Pelacak Interior dan Metalisitas Nitrogen</h3></summary>
<p><strong>Brief:</strong> Mengenal pita serapan NH3 di 1,5; 2,0; 3,0; dan 10,5 μm serta implikasi non-deteksi NH3 pada sub-Neptunus.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan kehadiran atau absennya NH3 untuk membedakan skenario atmosfer dingin dalam, laut air, maupun lautan magma.</p>
<h4>Poin bahasan</h4>
<ul>
<li>NH3 memiliki pita kuat di 10,5 μm (ν2) dan fitur lebih lemah di 1,51 μm, 1,98 μm, serta 3,0 μm</li>
<li>Karena kelimpahan nitrogen total jauh lebih rendah daripada oksigen dan karbon, fitur NH3 sering kali tersembunyi di bawah pita H2O atau CH4</li>
<li>Pada sub-Neptunus dingin, non-deteksi NH3 dapat berarti pelarutan ke dalam samudra air cair (hipotesis Hycean) atau pelarutan ke dalam lautan magma dalam</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat pita NH3: 1,51 μm, 1,98 μm, 2,99 μm, 10,47 μm; konstanta kelarutan Henry K_H(T) [mol/(L·atm)].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Cari jendela 10,3–10,7 μm pada pengamatan JWST MIRI LRS di mana interferensi H2O/CH4 minimal.</li>
<li>Bandingkan batas atas kelimpahan NH3 hasil retrieval terhadap prediksi termokimia atmosfer H2/He tanpa batas permukaan.</li>
<li>Uji dua hipotesis alternatif: pelarutan di laut cair dangkal vs pelarutan/reaksi pada batas selubung-magma.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada K2-18b, batas atas log(X_NH3) &lt; −4,5–−5 jauh di bawah ekspektasi model mini-Neptunus dingin tanpa pelarutan (~10^-4), memicu perdebatan aktif antara model Hycean dan mini-Neptunus ber-magma. Latihan 1: Mengapa NH3 sangat rentan mengalami fotolisis UV di lapisan atas atmosfer (&lt; 1 mbar)? Latihan 2: Mengapa panjang gelombang 10,5 μm lebih baik untuk mendeteksi NH3 dibanding 1,51 μm?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada interpretasi spektroskopi atmosfer; kimia geologi dalam mantel silikat dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan perdebatan K2-18b antara Madhusudhan (2023), Wogan (2024), dan Shorttle (2024) di Bab 15.</p>
<p><strong>Sumber:</strong> Wogan et al. (2024), JWST Observations of K2-18b Can Be Explained by a Gas-rich Mini-Neptune with No Habitable Surface, ApJL 963:L7.</p>
</details>
<details>
<summary><h3>C. Pencampuran Vertikal (Vertical Mixing) dan Tingkat Quench</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mekanisme di mana transpor eddy K_zz mengunci rasio pencampuran kimia dari lapisan panas dalam ke atmosfer atas.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung skala waktu pencampuran τ_mix dan membandingkannya dengan skala waktu kimia τ_chem untuk menemukan level quench.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika laju pencampuran vertikal lebih cepat daripada laju reaksi konversi kimia, komposisi gas membeku pada nilai keseimbangan lapisan yang lebih dalam (quench level)</li>
<li>Mekanisme quenching sering menaikkan kelimpahan CO dan menurunkan CH4 di atmosfer atas planet dingin, atau sebaliknya menaikkan NH3</li>
<li>Pengamatan rasio CO/CH4 secara langsung mengukur kekuatan difusi eddy K_zz di atmosfer eksoplanet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien difusi eddy K_zz [m²/s atau cm²/s], skala waktu pencampuran τ_mix ≈ H² / K_zz [s], skala waktu kimia τ_chem [s].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung profil τ_mix(P) = H(P)² / K_zz untuk asumsi K_zz (misalnya 10^4 hingga 10^7 m²/s).</li>
<li>Evaluasi τ_chem(P, T) untuk reaksi konversi CO ⇌ CH4.</li>
<li>Tentukan tekanan quench P_q pada titik potong τ_mix(P_q) = τ_chem(P_q); di atas P_q, fraksi mol dipertahankan konstan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk H = 300 km = 3 × 10^5 m dan K_zz = 10^5 m²/s (10^9 cm²/s), τ_mix = (3×10^5)² / 10^5 = 9 × 10^5 s (~10,4 hari). Jika pada 10 bar reaksi CO→CH4 membutuhkan τ_chem = 10^7 s, maka komposisi ter-quench di bawah tekanan 10 bar. Latihan 1: Bagaimana nilai τ_mix berubah jika K_zz meningkat sebesar 100 kali? Latihan 2: Mengapa planet dengan pemanasan internal tinggi (seperti WASP-107b) cenderung menunjukkan deplesi CH4 yang ekstrem?</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan pendekatan skala waktu 1D; transpor horizontal 3D (zonal quenching) dikaji pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Mendasari alasan mengapa model kesetimbangan termokimia murni gagal pada banyak planet JWST.</p>
<p><strong>Sumber:</strong> Zahnle &amp; Marley (2014), Methane, Carbon Monoxide, and Ammonia in Brown Dwarfs and Self-Luminous Giant Planets, ApJ 797:41.</p>
</details>
<details>
<summary><h3>D. Fotokimia UV dan Deteksi Belerang Dioksida (SO2) di WASP-39b</h3></summary>
<p><strong>Brief:</strong> Menguraikan mekanisme fotolisis yang menghasilkan spesies non-ekuilibrium seperti SO2 dan mengaitkannya dengan hasil ikonik JWST.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan jalur reaksi H2S → SO2 oleh foton UV bintang dan mengidentifikasi fitur SO2 pada 4,05; 7,7; dan 8,5 μm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Foton UV bintang memecah H2O menjadi radikal OH dan H di atmosfer atas; radikal OH kemudian mengoksidasi H2S menjadi sulfur monoksida dan SO2</li>
<li>Dalam keseimbangan termokimia murni, kelimpahan SO2 pada T ≈ 1.100 K sangat kecil (&lt; 10^-9) dan tidak terdeteksi</li>
<li>Deteksi fitur SO2 pada 4,05 μm (NIRSpec G395H) serta 7,7 dan 8,5 μm (MIRI LRS) di WASP-39b menjadi bukti langsung pertama fotokimia aktif di eksoplanet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pita SO2: 4,05 μm (ν1+ν3), 7,7 μm (ν3 asimetris), 8,5 μm (ν1 simetris); fluks UV bintang F_UV(λ); fraksi mol SO2 ~ 1–10 ppm.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan spektrum observasi di 4,05 μm dan 7,5–9,0 μm terhadap model termokimia tanpa fotokimia.</li>
<li>Integrasikan jaringan reaksi fotokimia (misalnya kode VULCAN) dengan input fluks UV bintang induk.</li>
<li>Gunakan kelimpahan SO2 terukur untuk memperketat estimasi metalisitas atmosfer (SO2 sangat peka terhadap Z ≈ 7–10× solar).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada T = 1.100 K dan P = 0,1 mbar, jaringan fotokimia H2O + hν → H + OH yang diikuti oksidasi bertahap H2S + OH → … → SO2 menaikkan fraksi mol SO2 dari &lt; 10^-9 (keseimbangan termokimia murni) menjadi ~1–10 ppm, cukup untuk menghasilkan lonjakan serapan khas ~100–250 ppm pada pita 4,05 μm (sedangkan analisis lengkap data MIRI/LRS 7,7 dan 8,5 μm pada WASP-39b dibahas khusus di Bab 15B). Latihan 1: Mengapa fitur SO2 4,05 μm lebih lemah di atmosfer bersuhu sangat panas (&gt; 1.800 K) dibanding ~1.100 K? Latihan 2: Mengapa kelimpahan SO2 meningkat tajam seiring naiknya metalisitas atmosfer?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada spektroskopi fotokimia SO2; fotokimia kabut hidrokarbon kompleks dibahas pada Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan 7C dan terhubung langsung ke studi kasus menyeluruh WASP-39b pada Bab 15.</p>
<p><strong>Sumber:</strong> Tsai et al. (2023), Photochemically produced SO2 in the atmosphere of WASP-39b, Nature 617:483–487.</p>
</details>
<details>
<summary><h3>E. Hidrogen Sianida (HCN) dan Spesies Nitril sebagai Pelacak Rasio C/O Tinggi</h3></summary>
<p><strong>Brief:</strong> Mengetahui peran spektral HCN dan C2H2 sebagai tanda kimia khas atmosfer kaya karbon (C/O &gt; 1).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali fitur pita HCN (3,0; 14 μm) dan membedakan asal fotokimia dari keseimbangan C/O tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada atmosfer dominan H2 dengan C/O &gt; 0,8–1,0, kekurangan oksigen menyisakan atom karbon bebas yang bereaksi dengan nitrogen membentuk HCN</li>
<li>HCN juga dapat dihasilkan oleh fotolisis CH4 dan NH3 di atmosfer atas meskipun C/O dekat solar</li>
<li>Pita kuat HCN di 14 μm dan 3,0 μm (tumpang tindih dengan C2H2/H2O) memerlukan resolusi tinggi atau cakupan inframerah tengah untuk konfirmasi tegas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pusat pita HCN: 3,02 μm (regangan C–H), 14,0 μm (tekuk ν2); C2H2 pada 3,04 μm dan 13,7 μm.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa apakah model dengan C/O &gt; 0,9 lebih cocok dibanding model C/O = 0,55 di sekitar 3,0 μm dan 14 μm.</li>
<li>Lakukan pemisahan garis tunggal pada HRCCS (R ≥ 25.000) untuk membedakan HCN dari H2O.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada atmosfer panas dengan T = 1.500 K dan P = 1 mbar, menaikkan C/O dari 0,55 menjadi 1,0 dapat meningkatkan kelimpahan HCN beberapa orde besaran dari ~10^-8 menjadi ~10^-4. Latihan 1: Bagaimana cara membedakan HCN yang berasal dari fotokimia permukaan atas vs rasio C/O bulk tinggi? Latihan 2: Molekul karbon apa selain HCN yang ikut melonjak saat C/O melampaui 1?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kimia prebiotik berbasis HCN di permukaan planet (domain Bidang 06/07).</p>
<h4>Keterkaitan</h4>
<p>Menutup kelompok molekul gas Bab 5–7 sebelum memasuki partikel padat/cair (awan dan haze) pada Bab 8.</p>
<p><strong>Sumber:</strong> Moses et al. (2013), Chemical Diversity in the Atmospheres of Hot Jupiters, ApJ 763:25.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Hamburan Rayleigh, Awan Kondensasi, dan Kabut Fotokimia (Haze)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji aerosol padat dan cair yang menjadi penghalang utama spektroskopi transit, membedakan hamburan Rayleigh, hamburan Mie, dek awan abu-abu, serta pelajaran penting dari GJ 1214b dan survei Sing dkk. (2016).</p>
<details>
<summary><h3>A. Hamburan Rayleigh dan Kemiringan Spektrum Optik</h3></summary>
<p><strong>Brief:</strong> Menurunkan kemiringan biru pada spektrum transmisi ketika ukuran partikel jauh lebih kecil daripada panjang gelombang cahaya (parameter ukuran x ≪ 1).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kemiringan dR_p/d(ln λ) untuk hamburan Rayleigh murni dan mendeteksi keberadaan aerosol halus di optik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hamburan Rayleigh memiliki penampang lintang σ_R ∝ λ^-4, sehingga atmosfer tampak jauh lebih besar di panjang gelombang biru/UV dibanding merah</li>
<li>Dalam persamaan radius efektif analitik, kemiringan Rayleigh murni menghasilkan dR_p / d(ln λ) = −4 H</li>
<li>Pada HD 189733b, kemiringan biru tajam dari 0,3–1,0 μm diinterpretasikan sebagai kabut partikel silikat halus atau efek kontaminasi bintik bintang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter ukuran Mie x = 2π a_p / λ; jari-jari butir a_p [m]; indeks kemiringan efektif α dengan dz/d(ln λ) = α H (α = −4 untuk Rayleigh).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Plot R_p(λ) terhadap ln λ pada rentang optik 0,3–0,9 μm bebas pita alkali kuat.</li>
<li>Lakukan regresi linear untuk mendapatkan kemiringan S = dR_p / d(ln λ).</li>
<li>Bandingkan nilai |S| terhadap 4 H_gas: jika |S| ≈ 4 H konsisten dengan Rayleigh; jika |S| ≫ 4 H curigai kontaminasi bintik bintang (Bab 13).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk HD 189733b (g = 21,4 m/s², T_eq ≈ 1.200 K, μ = 2,3 u), tinggi skala H = 201 km sehingga kemiringan Rayleigh teoretis adalah −4H ≈ −804 km per e-fold panjang gelombang. Penurunan radius dari λ = 0,4 μm ke λ = 0,8 μm adalah ΔR ≈ −804 × ln(2) ≈ −557 km. Latihan 1: Berapa nilai parameter ukuran x untuk butir debu berukuran a_p = 10 nm pada λ = 500 nm? Latihan 2: Mengapa kemiringan yang terlalu curam (misalnya α = −10) sulit dijelaskan oleh hamburan Rayleigh murni?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada rezim partikel kecil x ≪ 1; hamburan oleh partikel seukuran panjang gelombang dibahas di Subbab 8B.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung persamaan z(λ) dari Bab 2C ke masalah aerosol.</p>
<p><strong>Sumber:</strong> Lecavelier des Etangs et al. (2008), Rayleigh Scattering in the Transit Spectrum of HD 189733b, A&amp;A 481:L83–L86.</p>
</details>
<details>
<summary><h3>B. Hamburan Mie, Ukuran Partikel, dan Opasitas Dek Awan Abu-Abu</h3></summary>
<p><strong>Brief:</strong> Memahami transisi dari hamburan Rayleigh ke hamburan Mie ketika ukuran butir aerosol sebanding atau lebih besar dari panjang gelombang.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung efisiensi hamburan Q_ext dan menjelaskan mengapa awan berbutir besar menghasilkan spektrum transmisi datar (gray deck).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Saat ukuran butir a_p mendekati atau melebihi λ/(2π), opasitas menjadi relatif independen terhadap panjang gelombang (gray opacity)</li>
<li>Dek awan padat memotong lintasan miring pada tekanan P_cloud sehingga fitur molekul di bawah ketinggian awan hilang total</li>
<li>Di inframerah tengah (λ &gt; 5–10 μm), butir silikat sub-mikron kembali memasuki rezim Rayleigh dan menampilkan puncak serapan resonansi Si–O sekitar 8,5–10 μm</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Efisiensi ekstingsi Q_ext(x, n_r + i k_i), indeks bias kompleks m = n_r + i k_i, tekanan puncak awan P_cloud [bar].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung parameter ukuran x = 2π a_p / λ pada rentang optik hingga inframerah tengah.</li>
<li>Jika x ≫ 1, modelkan awan sebagai lantai buram pada tekanan P_cloud (T = 0 untuk P &gt; P_cloud).</li>
<li>Jika x ~ 1, terapkan teori Mie untuk mendapatkan puncak resonansi dan penurunan ekstingsi bertahap menuju inframerah jauh.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Butir awan silikat enstatit (MgSiO3) berukuran a_p = 1 μm memiliki x = 2π(1)/0,5 ≈ 12,6 pada λ = 0,5 μm (abu-abu), x ≈ 1,3 pada 5 μm (transisi Mie), dan x ≈ 0,52 pada 12 μm (kembali menurun tajam dan menembus awan!). Latihan 1: Pada panjang gelombang berapa butir kabut berukuran a_p = 0,1 μm beralih dari rezim Mie ke rezim Rayleigh (x ≈ 0,5)? Latihan 2: Mengapa pita serapan Si–O di 9–10 μm berguna untuk mengidentifikasi komposisi kimia awan?</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan fungsi Bessel bola kompleks pada ekspansi deret Mie.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan secara fisis mengapa spektrum GJ 1214b datar pada Bab 8D.</p>
<p><strong>Sumber:</strong> Wakeford &amp; Sing (2015), Transmission spectral properties of clouds for hot Jupiter exoplanets, A&amp;A 573:A122.</p>
</details>
<details>
<summary><h3>C. Kimia Kondensasi Awan dan Pembentukan Kabut Fotokimia</h3></summary>
<p><strong>Brief:</strong> Membedakan dua mekanisme utama pembentuk aerosol eksoplanet: kondensasi termokimia di atmosfer dalam dan fotokimia UV di atmosfer atas.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan spesies kondensat dominan berdasarkan temperatur ekuilibrium planet (dari es H2O hingga silikat dan besi).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada planet dingin (T &lt; 300 K) terbentuk awan es H2O dan NH3; pada planet sedang (400–900 K) terbentuk KCl, ZnS, dan Na2S</li>
<li>Pada Jupiter panas (T &gt; 1.200 K), kondensat refraktori seperti MgSiO3 (enstatit), Mg2SiO4 (forsterit), Fe, dan Al2O3 mendominasi dek awan</li>
<li>Kabut fotokimia (tholins/soots) terbentuk akibat fotolisis CH4, CO, atau H2S oleh UV bintang di tekanan rendah (&lt; 1 mbar) dan turun secara gravitasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Temperatur kondensasi T_cond(P) [K], kecepatan pengendapan terminal v_term [m/s], waktu jatuh τ_fall ≈ H / v_term.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan profil P–T planet dengan kurva tekanan uap jenuh setiap kondensat.</li>
<li>Periksa apakah eddy mixing K_zz cukup kuat untuk menjaga partikel melayang (τ_mix &lt; τ_fall).</li>
<li>Untuk planet T_eq &lt; 900 K dengan fluks UV bintang tinggi, evaluasi potensi produksi kabut hidrokarbon.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Jupiter panas dengan T_eq = 1.600 K, profil P–T memotong kurva kondensasi MgSiO3 sekitar 10–100 mbar sehingga awan silikat dapat menyelimuti terminator. Di bawah 800 K, awan MgSiO3 tenggelam sangat dalam (&gt; 100 bar) digantikan oleh Na2S/KCl di ketinggian menengah. Latihan 1: Urutkan kondensat berikut dari temperatur kondensasi tertinggi ke terendah: H2O, KCl, Mg2SiO4, Al2O3. Latihan 2: Mengapa planet dengan gravitasi permukaan rendah lebih mudah mempertahankan kabut di atmosfer atas?</p>
<h4>Batas Cakupan</h4>
<p>Detail mikrofisika nukleasi heterogen dan koagulasi butir berada di luar ruang lingkup pengantar spektroskopi ini.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman kondensasi Na2S/KCl pada Bab 5C.</p>
<p><strong>Sumber:</strong> Gao et al. (2020), Aerosol composition of hot giant exoplanets dominated by silicates and hydrocarbon hazes, Nature Astronomy 4:951–956.</p>
</details>
<details>
<summary><h3>D. Studi Kasus Spektrum Datar: GJ 1214b dan Kontinum Jernih-Berawan</h3></summary>
<p><strong>Brief:</strong> Menelaah dua hasil monumental HST/Spitzer: spektrum datar GJ 1214b (Kreidberg dkk. 2014) dan survei 10 Jupiter panas (Sing dkk. 2016).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bukti empiris bahwa pelemahan pita H2O umumnya berasal dari penyembunyian awan/haze, bukan deplesi air primordial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengamatan 15 transit GJ 1214b dengan HST/WFC3 menghasilkan spektrum datar sempurna yang menyingkirkan model bebas awan (H2O, CH4, CO2, N2) di atas 5σ</li>
<li>Survei Sing dkk. (2016) terhadap 10 Jupiter panas pada 0,3–5 μm menunjukkan kontinum mulus dari atmosfer jernih (WASP-39b, WASP-17b) hingga sangat berkabut (HD 189733b, HAT-P-12b)</li>
<li>Korelasi kuat antara indeks perbedaan radius optik-IR (ΔZ_UB−LM) dan amplitudo H2O (5,9σ) membuktikan bahwa awan/haze mengaburkan pita air</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks spektral ΔZ_UB−LM = [R_p(0,3–0,5 μm) − R_p(3,6–4,5 μm)] / H; signifikansi statistik σ.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ukur amplitudo fitur H2O 1,4 μm dalam satuan tinggi skala H.</li>
<li>Hitung ΔZ_UB−LM untuk memisahkan efek hamburan aerosol optik dari kelimpahan air rendah.</li>
<li>Bandingkan observasi terhadap kisi model jernih vs berawan dengan P_cloud bervariasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada GJ 1214b (T_eq ≈ 580 K), presisi kedalaman transit HST mencapai ~30–40 ppm per saluran spektral, namun variasi yang teramati tetap datar; pengamatan lanjutan JWST MIRI LRS (5–12 μm) baru akhirnya mengonfirmasi kabut fotokimia tinggi dan metalisitas sangat tinggi. Latihan 1: Mengapa spektrum datar pada HST WFC3 (1,1–1,7 μm) tetap menyisakan dua solusi (awan tinggi vs μ besar)? Latihan 2: Mengapa planet dengan H2O lemah tetap memperlihatkan penurunan radius dari optik ke IR?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada diagnosis aerosol lewat transmisi; komplementaritas emisi sekunder dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Membangun alasan kuat mengapa panjang gelombang lebih panjang (JWST MIRI) mutlak diperlukan untuk menembus kabut.</p>
<p><strong>Sumber:</strong> Kreidberg et al. (2014), Clouds in the atmosphere of the super-Earth exoplanet GJ 1214b, Nature 505:69–72; Sing et al. (2016), Nature 529:59–62 (doi:10.1038/nature16068).</p>
</details>
<details>
<summary><h3>E. Strategi Menembus Awan dan Kabut dalam Pengamatan</h3></summary>
<p><strong>Brief:</strong> Menyusun strategi pengamatan multipanjang gelombang dan multimode untuk tetap membatasi komposisi planet yang tertutup awan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih strategi observasi terbaik (IR tengah, emisi sekunder, atau HRCCS) ketika spektrum transmisi optik/NIR datar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada geometri gerhana sekunder (nadir), lintasan optik vertikal jauh lebih pendek daripada lintasan miring transit (~1/30 kalinya), sehingga lebih mudah menembus awan tipis</li>
<li>Pada panjang gelombang inframerah tengah (5–12 μm), opasitas hamburan partikel kecil menurun tajam sementara pita molekular fundamental (SO2, CO2, H2O, CH4) tetap sangat kuat</li>
<li>Spektroskopi resolusi tinggi (HRCCS) menyampling inti garis molekular di atas dek awan pada tekanan milibar atau mikrobar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kedalaman optik vertikal terhadap miring τ_v / τ_s = √(H / (2π R_p)); kontras inti-ke-dek awan.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa apakah dek awan bersifat tipis/bercelah (patchy clouds) dengan menganalisis bentuk sayap pita 4,3 μm.</li>
<li>Alihkan strategi ke gerhana sekunder MIRI atau korelasi silang darat jika amplitudo transmisi &lt; 2σ.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada planet berkabut dengan τ_s = 3 di transit pada λ = 1,4 μm, kedalaman optik vertikal di geometri emisi hanyalah τ_v ≈ 3 / 30 = 0,10 (transparan!), sehingga radiasi termal dari lapisan dalam tetap dapat lolos. Latihan 1: Berapa faktor pengurangan kedalaman optik awan saat berpindah dari transit ke emisi pada Bumi (R_p = 6.371 km, H = 8,5 km)? Latihan 2: Mengapa kombinasi transit + emisi sangat ampuh untuk menguji komposisi GJ 1214b?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik instrumen korongraf/starshade (dibahas di Bab 17).</p>
<h4>Keterkaitan</h4>
<p>Menjadi motivasi langsung bagi pembahasan emisi sekunder pada Bab 9.</p>
<p><strong>Sumber:</strong> Fortney et al. (2013), A Framework for Characterizing the Atmospheres of Low-Mass Low-Density Transiting Planets, ApJ 775:80.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Spektroskopi Emisi Termal dan Gerhana Sekunder</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana pemisahan cahaya sisi siang planet tepat sebelum dan sesudah gerhana sekunder mengukur temperatur kecerahan, mendeteksi inversi termal, serta membatasi ketebalan atmosfer planet berbatu.</p>
<details>
<summary><h3>A. Geometri Gerhana Sekunder dan Rasio Fluks Planet-Bintang</h3></summary>
<p><strong>Brief:</strong> Menghitung kedalaman gerhana sekunder δ_sec(λ) sebagai fungsi temperatur kecerahan sisi siang planet dan spektrum bintang.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan dan memakai rumus kedalaman gerhana sekunder benda hitam untuk memprediksi sinyal inframerah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Saat gerhana sekunder (fase φ = 0,5), planet menghilang di belakang bintang sehingga penurunan fluks sistem secara langsung mengukur radiasi termal sisi siang planet</li>
<li>Pada pendekatan benda hitam, kedalaman gerhana sekunder sebanding dengan rasio fluks Planck planet terhadap bintang dikali (R_p/R_*)²</li>
<li>Di batas Rayleigh-Jeans (inframerah panjang), δ_sec(λ) mendekati (R_p/R_*)² (T_day / T_*), tidak bergantung pada panjang gelombang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman gerhana sekunder δ_sec(λ) = F_p(λ) / (F_*(λ) + F_p(λ)) ≈ (B_λ(T_day) / B_λ(T_*)) (R_p / R_*)²; temperatur kecerahan T_b(λ) [K].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung fluks bintang F_*(λ) dari model atmosfer bintang (misalnya PHOENIX/Kurucz), bukan hanya benda hitam bila terdapat pita CO bintang.</li>
<li>Substitusi B_λ(T) = (2hc²/λ^5) / (exp(hc/(λ k_B T)) − 1).</li>
<li>Inversikan δ_sec(λ) terukur pada tiap saluran untuk memperoleh spektrum temperatur kecerahan T_b(λ).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk TRAPPIST-1b (R_p/R_* = 0,085, T_* = 2.566 K) pada λ = 15 μm (JWST MIRI F1500W), asumsi batuan telanjang tanpa redistribusi memberi T_day ≈ 503 K. Rasio benda hitam murni B_15(503)/B_15(2566) ≈ 0,079 (dengan hc/(λ k_B) ≈ 959 K), memberi δ_sec ≈ 0,079 × (0,085)² ≈ 571 ppm; tetapi karena fluks bintang katai M pada 15 μm dari model atmosfer bintang (PHOENIX) lebih redup dibanding benda hitam 2.566 K, rasio B_15(503)/F_*,15 naik menjadi ≈ 0,12 sehingga menghasilkan δ_sec ≈ 867 ppm (selaras dengan pengukuran Greene et al. 2023 sebesar 861 ± 99 ppm). Latihan 1: Hitung δ_sec jika planet memiliki atmosfer tebal yang mendistribusikan panas sehingga T_day = 390 K. Latihan 2: Mengapa gerhana sekunder jauh lebih lemah pada λ = 1 μm dibanding λ = 15 μm untuk planet bersuhu 500 K?</p>
<h4>Batas Cakupan</h4>
<p>Mengabaikan kontribusi cahaya pantul optik yang umumnya jauh lebih kecil dari emisi termal di λ &gt; 3 μm.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perbandingan mode di Bab 1B dan terhubung langsung ke kasus TRAPPIST-1b/c pada Bab 15.</p>
<p><strong>Sumber:</strong> Greene et al. (2023), Thermal emission from the Earth-sized exoplanet TRAPPIST-1 b using JWST, Nature 618:39–42.</p>
</details>
<details>
<summary><h3>B. Fungsi Kontribusi dan Sensitivitas Tekanan terhadap Profil P–T</h3></summary>
<p><strong>Brief:</strong> Memahami bagaimana panjang gelombang berbeda menyampling kedalaman tekanan berbeda pada spektrum emisi termal.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan mengapa fitur molekul tampak sebagai cekungan (serapan) atau puncak (emisi) berdasarkan tanda dT/dP.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Radiasi yang keluar dari atmosfer berasal dari lapisan sekitar kedalaman optik vertikal τ_v ≈ 2/3 (puncak fungsi kontribusi)</li>
<li>Di pusat pita molekul yang sangat opak, radiasi muncul dari lapisan atas bertekanan rendah; di jendela kontinum, radiasi lolos dari lapisan dalam bertekanan tinggi</li>
<li>Oleh sebab itu, jika suhu menurun terhadap ketinggian, pusat pita tampak lebih dingin (serapan); jika terjadi inversi termal, pusat pita tampak lebih panas (emisi)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi kontribusi CF(P, λ) = B_λ(T(P)) · d(e^−τ_v)/d(ln P); kedalaman optik vertikal τ_v(λ, P).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung τ_v(λ, P) dari atas atmosfer ke bawah.</li>
<li>Tentukan puncak kurva CF(P, λ) untuk memetakan tekanan efektif P_eff(λ).</li>
<li>Bandingkan T_b(λ_pita) terhadap T_b(λ_kontinum): selisih positif menunjukkan inversi termal.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Jupiter panas dengan T(1 bar) = 1.600 K dan T(1 mbar) = 1.100 K (non-inverted), jendela 3,8 μm melihat ~1 bar (T_b ≈ 1.600 K) sedangkan pita CO2 4,3 μm melihat ~1 mbar (T_b ≈ 1.100 K), menciptakan cekungan serapan dalam. Latihan 1: Bagaimana bentuk fitur CO2 4,3 μm berubah jika lapisan stratosfer di 1 mbar memanas hingga 2.200 K? Latihan 2: Mengapa spektrum emisi murni atmosfer isotermal menyerupai kurva benda hitam datar tanpa fitur molekular?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pengamatan sisi siang disk-integrated; variasi longitudinal dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan struktur profil P–T dari Bab 3C secara langsung ke diagnostik spektrum emisi.</p>
<p><strong>Sumber:</strong> Line et al. (2016), No Thermal Inversion and a Solar Water Abundance for the Hot Jupiter HD 209458b, AJ 152:203.</p>
</details>
<details>
<summary><h3>C. Spektroskopi Emisi sebagai Uji Atmosfer Planet Berbatu</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mengapa pengamatan fotometri/spektroskopi emisi inframerah tengah menjadi cara tercepat menguji keberadaan atmosfer pada planet terestrial katai M.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan temperatur kecerahan 15 μm untuk memisahkan permukaan batuan telanjang dari atmosfer kaya CO2.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Atmosfer tebal mendistribusikan panas dari sisi siang ke sisi malam sehingga menurunkan T_day terukur di bawah temperatur permukaan tanpa atmosfer</li>
<li>Selain itu, pita tekuk CO2 di 15 μm menyerap radiasi hangat permukaan dan memancarkan kembali dari lapisan atas yang lebih dingin, makin menurunkan fluks 15 μm</li>
<li>Pengamatan MIRI F1500W terhadap TRAPPIST-1b dan TRAPPIST-1c berhasil menyingkirkan atmosfer tebal kaya CO2 dalam waktu hanya beberapa gerhana sekunder</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fluks emisi F_15μm, albedo permukaan basaltik vs granit (A_g ≈ 0,05–0,2), tekanan CO2 ambang P_CO2 [bar].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan nilai δ_sec terukur pada 15 μm terhadap prediksi permukaan batuan gelap tanpa redistribusi.</li>
<li>Periksa apakah model atmosfer tebal CO2 (1–10 bar) dapat ditolak pada signifikansi ≥ 3σ.</li>
<li>Evaluasi degenerasi antara atmosfer tipis (&lt; 0,1 bar) rendah CO2 vs permukaan batuan bereflektansi lebih tinggi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada TRAPPIST-1c, Zieba dkk. (2023) mengukur δ_sec(15 μm) = 421 ± 94 ppm (T_b ≈ 380 K), lebih rendah dari permukaan batuan gelap murni tetapi cukup tinggi untuk menyingkirkan atmosfer Venus-analoga kaya CO2 di atas ~10 bar (model atmosfer 10 bar CO2 memberi hanya ~250 ppm). Latihan 1: Mengapa ketidakhadiran atmosfer tebal CO2 pada TRAPPIST-1c tidak otomatis berarti planet itu sepenuhnya tanpa atmosfer? Latihan 2: Bandingkan jumlah waktu teleskop yang dibutuhkan untuk mengukur emisi 15 μm dibanding transmisi 4,3 μm pada planet berbatu.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mendalam mengenai kondisi layak huni dan potensi biosignature TRAPPIST-1 dibahas pada Bab 15–16.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan keseimbangan energi Bab 3B ke penemuan JWST TRAPPIST-1 pada Bab 15.</p>
<p><strong>Sumber:</strong> Zieba et al. (2023), No thick carbon dioxide atmosphere on the rocky exoplanet TRAPPIST-1 c, Nature 620:746–749 (arXiv:2306.10150).</p>
</details>
<details>
<summary><h3>D. Albedo Geometris dan Kontaminasi Cahaya Pantul pada Gerhana Sekunder Optik</h3></summary>
<p><strong>Brief:</strong> Memisahkan radiasi termal dari cahaya bintang yang dipantulkan pada panjang gelombang optik hingga inframerah dekat (0,4–1,5 μm).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung batas atas albedo geometris A_g dari pengamatan gerhana sekunder optik (Kepler/TESS/CHEOPS).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada λ &lt; 1 μm untuk planet dengan T_eq &lt; 1.500 K, emisi termal sangat kecil sehingga kedalaman gerhana sekunder didominasi oleh cahaya pantul</li>
<li>Pengukuran gerhana sekunder Jupiter panas umumnya mengungkap albedo geometris sangat rendah (A_g &lt; 0,1) akibat serapan atom alkali dan tiadanya awan reflektif di sisi siang</li>
<li>Pada planet dingin berawan atau ber-silikat reflektif (misalnya Kepler-7b), A_g dapat mencapai 0,3–0,5</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Albedo geometris A_g, kontribusi pantul δ_ref = A_g (R_p / a)²; kontribusi total δ_sec = δ_therm + δ_ref.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung prediksi δ_therm pada bandpass instrumen menggunakan T_day yang terukur di IR.</li>
<li>Kurangkan δ_therm dari δ_sec terukur untuk mengisolasi δ_ref.</li>
<li>Selesaikan A_g = δ_ref · (a / R_p)².</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Jupiter panas dengan R_p = 1,3 R_J (9,3×10^7 m) pada a = 0,04 AU (5,98×10^9 m), rasio (R_p/a)² = 2,42 × 10^-4. Jika A_g = 0,10, maka δ_ref ≈ 24 ppm. Latihan 1: Berapa nilai A_g jika gerhana sekunder Kepler pada 0,6 μm mencatat δ_sec = 73 ppm dan kontribusi termal diabaikan? Latihan 2: Mengapa planet seperti WASP-12b memiliki A_g ekstrem rendah (&lt; 0,06)?</p>
<h4>Batas Cakupan</h4>
<p>Ketergantungan sudut fase fungsi Φ(α) dikaji lebih lanjut pada Bab 10 dan Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari emisi termal ke spektroskopi cahaya pantul pada Bab 17.</p>
<p><strong>Sumber:</strong> Heng &amp; Demory (2013), Understanding Trends Associated with Clouds in Irradiated Exoplanets, ApJ 777:100.</p>
</details>
<details>
<summary><h3>E. Koreksi Waktu Gerhana dan Efek Eksentrisitas Orbit</h3></summary>
<p><strong>Brief:</strong> Mengenali pergeseran waktu pusat gerhana sekunder Δt_sec akibat orbit eksentrik dan waktu tempuh cahaya (Rømer delay).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung prediksi waktu gerhana sekunder agar tidak meleset dalam penjadwalan pengamatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada orbit lingkaran sempurna, gerhana sekunder terjadi tepat setengah periode (φ = 0,5) setelah transit primer</li>
<li>Jika orbit memiliki eksentrisitas e &gt; 0, waktu gerhana sekunder bergeser proporsional terhadap e cos ω</li>
<li>Di luar itu, terdapat jeda tempuh cahaya melintasi diameter orbit Δt_light = 2a / c (sekitar 30–60 detik untuk Jupiter panas)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pergeseran fase Δφ ≈ (2/π) e cos ω; jeda waktu tempuh cahaya Δt_light = (2a / c) (1 − e²)/(1 − e sin ω).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ambil nilai e dan ω dari solusi RV (Buku 19) atau gerhana sekunder sebelumnya.</li>
<li>Hitung waktu tengah gerhana prediksi t_sec = t_0 + P (0,5 + (2/π) e cos ω) + 2a/c.</li>
<li>Periksa apakah selisih t_sec terukur membatasi e cos ω lebih tajam daripada RV.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Jupiter panas dengan P = 3,5 hari, a = 0,045 AU (6,73×10^9 m), e cos ω = 0,01, pergeseran fase adalah Δφ ≈ 0,00637 (setara ≈ 32 menit!), sedangkan jeda Rømer 2a/c ≈ 44,9 detik. Latihan 1: Berapa nilai batas atas |e cos ω| jika gerhana sekunder terdeteksi tepat pada φ = 0,5000 ± 0,0002? Latihan 2: Mengapa pada planet eksentrik pemanasan sisi siang berubah sepanjang orbit sehingga profil P–T menjadi bergantung waktu?</p>
<h4>Batas Cakupan</h4>
<p>Tidak menurunkan persamaan Kepler umum (cakupan Mekanika Klasik dan Buku 19).</p>
<h4>Keterkaitan</h4>
<p>Menutup analisis gerhana sekunder Bab 9 sebelum memasuki pemetaan seluruh orbit pada Bab 10.</p>
<p><strong>Sumber:</strong> Charbonneau et al. (2005), Detection of Thermal Emission from an Extrasolar Planet, ApJ 626:523–529.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Kurva Fase Spektroskopi dan Sirkulasi Atmosfer 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana pengamatan kontinu sepanjang satu periode orbit penuh memetakan distribusi temperatur, angin superrotasi ekuatorial, dan tutupan awan sisi malam secara tiga dimensi.</p>
<details>
<summary><h3>A. Kurva Fase Termal: Amplitudo Siang-Malam dan Pergeseran Titik Panas</h3></summary>
<p><strong>Brief:</strong> Mengukur efisiensi redistribusi panas atmosfer dari selisih fluks siang-malam dan pergeseran fase puncak emisi sebelum gerhana sekunder.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung amplitudo fase dan menafsirkan pergeseran ke arah timur (eastward hotspot offset) sebagai bukti angin zonal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Saat planet mengorbit dari transit (sisi malam menghadap pengamat) ke gerhana sekunder (sisi siang), fluks termal berubah secara halus membentuk kurva fase</li>
<li>Pada planet terkunci pasang surut dengan atmosfer tebal, jet superrotasi ekuatorial mendorong titik terpanas ke arah timur titik substelar sehingga puncak fluks muncul sebelum fase 0,5</li>
<li>Planet dengan efisiensi radiasi sangat cepat (τ_rad ≪ τ_adv) memiliki kontras siang-malam ekstrem dan pergeseran titik panas mendekati nol</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Amplitudo fase A_phase = F_max − F_min [ppm]; pergeseran fase hotspot Δφ_hot = 0,5 − φ_max [derajat bujur = 360° × Δφ_hot].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Modelkan kurva fase sebagai deret harmonik Fourier f(φ) = F_0 + C_1 cos(2πφ) + D_1 sin(2πφ) + ...</li>
<li>Tentukan lokasi puncak φ_max dan konversikan ke pergeseran bujur timur titik panas.</li>
<li>Bandingkan kontras temperatur siang-malam T_day − T_night terhadap prediksi General Circulation Model (GCM).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kurva fase Spitzer 8 μm pada HD 189733b mencatat puncak emisi muncul ~2,3 jam sebelum gerhana sekunder (P = 2,219 hari), setara pergeseran bujur titik panas ~16° ke arah timur dengan kontras suhu sekitar ~250 K. Latihan 1: Konversikan pergeseran fase Δφ = 0,05 ke dalam satuan derajat bujur planet. Latihan 2: Mengapa pergeseran titik panas ke arah barat (westward offset) dapat terjadi pada planet dengan awan sisi pagi reflektif atau gaya Lorentz magnetik?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ekstraksi parameter fisis dari kurva fase; dinamika fluida dasar persamaan Navier-Stokes dibahas pada Bidang 02/03.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan pengamatan titik tunggal gerhana sekunder Bab 9 menjadi peta bujur 360°.</p>
<p><strong>Sumber:</strong> Knutson et al. (2007), A map of the day–night contrast of the extrasolar planet HD 189733b, Nature 447:183–186.</p>
</details>
<details>
<summary><h3>B. Skala Waktu Radiatif (τ_rad) vs Skala Waktu Adveksi (τ_adv)</h3></summary>
<p><strong>Brief:</strong> Menggunakan perbandingan dua skala waktu atmosfer untuk memprediksi efisiensi redistribusi panas di seluruh kelas Jupiter panas.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengestimasi τ_rad dan τ_adv serta menjelaskan mengapa kontras siang-malam meningkat tajam pada Jupiter ultrapanas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>τ_rad mengukur seberapa cepat paket gas kehilangan panas melalui radiasi termal; nilainya sangat sensitif terhadap suhu (∝ T^−3)</li>
<li>τ_adv = R_p / u_wind mengukur waktu yang dibutuhkan angin zonal untuk membawa gas dari sisi siang ke sisi malam</li>
<li>Bila τ_rad ≪ τ_adv, gas mendingin sebelum mencapai sisi malam sehingga redistribusi panas sangat lemah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>τ_rad ≈ (P c_p) / (4 g σ_SB T³) [s]; τ_adv ≈ R_p / u_wind [s]; bilangan tak berdimensi ε_rad = τ_rad / τ_adv.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung τ_rad pada tekanan fotosfer emisi (misalnya P = 0,1 bar) menggunakan suhu sisi siang.</li>
<li>Perkirakan kecepatan jet zonal u_wind (~1–3 km/s untuk Jupiter panas) untuk mendapatkan τ_adv.</li>
<li>Bandingkan rasio τ_rad / τ_adv: nilai ≫ 1 menghasilkan atmosfer seragam secara bujur; nilai ≪ 1 menghasilkan sisi malam sangat dingin.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada T = 1.000 K (P = 0,1 bar, g = 10 m/s², c_p = 1,4×10^4 J/kg·K), τ_rad ≈ (10^4 × 1,4×10^4) / (4 × 10 × 5,67×10^-8 × 10^9) ≈ 6,2 × 10^4 s (~17 jam). Jika T naik menjadi 2.500 K, τ_rad turun 15,6 kali menjadi ~4.000 s (~1,1 jam), jauh lebih pendek dari τ_adv (~7×10^4 s untuk R_p = 7×10^7 m, u = 1 km/s). Latihan 1: Hitung rasio τ_rad(3.000 K) / τ_rad(1.000 K). Latihan 2: Mengapa disosiasi dan rekombinasi H2 ⇌ 2H membantu memanaskan sisi malam Jupiter ultrapanas?</p>
<h4>Batas Cakupan</h4>
<p>Merupakan aproksimasi skala orde-pertama tanpa memperhitungkan transfer radiatif non-abu-abu 3D.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan secara fisis tren empiris amplitudo kurva fase yang diukur Spitzer dan JWST.</p>
<p><strong>Sumber:</strong> Showman &amp; Guillot (2002), Atmospheric circulation and tides of '51 Pegasus b-like' planets, A&amp;A 385:166–180.</p>
</details>
<details>
<summary><h3>C. Spektroskopi Fase-Terurai (Phase-Resolved Emission) dan Peta Kimia</h3></summary>
<p><strong>Brief:</strong> Melakukan retrieval spektrum pada beberapa titik fase orbit untuk melihat perubahan komposisi kimia dan awan antara sisi siang dan malam.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan tanda disosiasi termal H2O dan perubahan kimia CO–CH4 sepanjang bujur planet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dengan JWST NIRSpec/MIRI, kurva fase kini dapat diukur secara spektroskopis pada ratusan saluran panjang gelombang sekaligus</li>
<li>Sisi malam yang lebih dingin dapat memicu pembentukan ulang awan silikat dan pergeseran kesetimbangan dari CO ke CH4 atau pengurangan disosiasi H2O</li>
<li>Perbandingan spektrum pada fase 0,25 (pagi), 0,5 (siang), dan 0,75 (sore) memetakan gradien vertikal dan horizontal secara serentak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Spektrum emisi terurai fase F_p(λ, φ) / F_*(λ), indeks amplitudo spektral sebagai fungsi fase φ.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bagi deret waktu orbit penuh menjadi beberapa segmen fase atau terapkan pemodelan harmonik per saluran panjang gelombang.</li>
<li>Lakukan retrieval terpisah pada sisi siang, terminator, dan sisi malam.</li>
<li>Periksa konsistensi metalisitas dan C/O global di semua fase (harus sama bila pencampuran horizontal efisien).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kurva fase spektroskopi WASP-43b dengan JWST MIRI LRS (5–12 μm) mengungkap awan tebal di sisi malam (~860 K) sementara sisi siang relatif jernih (~1.520 K) dan adanya deplesi/quenching metana yang kuat. Latihan 1: Mengapa kurva fase pada panjang gelombang pita CO2 4,3 μm memiliki amplitudo lebih kecil daripada jendela 3,8 μm? Latihan 2: Apa yang terjadi pada kurva fase jika awan reflektif terkonsentrasi hanya di sisi barat titik substelar?</p>
<h4>Batas Cakupan</h4>
<p>Pemodelan GCM penuh (seperti SPARC/MITgcm) tidak diturunkan dari persamaan awal pada buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan keahlian spektrum transmisi (Bab 2) dan emisi (Bab 9) dalam konteks 3D penuh.</p>
<p><strong>Sumber:</strong> Bell et al. (2024), Nightside clouds and disequilibrium chemistry on the hot Jupiter WASP-43b, Nature Astronomy 8:879–889.</p>
</details>
<details>
<summary><h3>D. Disosiasi Molekul dan Transportasi Panas Laten pada Jupiter Ultrapanas</h3></summary>
<p><strong>Brief:</strong> Memahami bagaimana disosiasi H2 dan H2O di sisi siang mengubah struktur termal dan kurva fase planet bertemperatur &gt; 2.200 K.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung efek termodinamika disosiasi H2 ⇌ 2H terhadap penurunan gradien suhu siang-malam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada suhu sisi siang melebihi ~2.500 K, energi ikat H2 terpecah menjadi atom hidrogen bebas (reaksi endotermik besar)</li>
<li>Ketika angin membawa atom H ke sisi malam yang lebih dingin, mereka berekombinasi kembali menjadi H2 dan melepaskan panas laten yang besar</li>
<li>Proses ini memangkas amplitudo kontras suhu siang-malam dibanding model gas non-disosiatif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Energi disosiasi H2: ΔH_diss ≈ 436 kJ/mol (~4,52 eV); konstanta disosiasi K_d(T, P).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi fraksi disosiasi H2 sebagai fungsi T dan P di sisi siang.</li>
<li>Bandingkan energi laten per kilogram terhadap panas sensibel c_p ΔT.</li>
<li>Identifikasi melemahnya fitur H2O di 1,4 μm pada spektrum emisi sisi siang sebagai bukti disosiasi termal H2O.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Disosiasi H2 pada 3.000 K menyerap energi sebesar 436 kJ/mol (~218 MJ/kg), jauh melebihi kapasitas kalor sensibel H2 (c_p ΔT ≈ 14 MJ/kg untuk ΔT = 1.000 K). Oleh sebab itu, sedikit saja fraksi H2 yang terdisosiasi mampu menyangga perubahan suhu sisi siang-malam secara drastis. Latihan 1: Berapa fraksi massa H2 yang perlu berekombinasi di sisi malam untuk mengimbangi penurunan suhu 500 K? Latihan 2: Mengapa pada planet ultrapanas kelimpahan H2O sisi siang tampak jauh lebih rendah dari sisi malam?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas interaksi magnetohidrodinamika (drag Lorentz) secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan anomali spektrum planet ultrapanas (WASP-121b, KELT-9b) sebelum memasuki HRCCS di Bab 11.</p>
<p><strong>Sumber:</strong> Bell &amp; Cowan (2018), Increased Heat Transport in Ultra-hot Jupiter Atmospheres through H2 Dissociation and Recombination, ApJL 857:L20.</p>
</details>
<details>
<summary><h3>E. Bias Model 1D pada Pengamatan Disk-Integrated</h3></summary>
<p><strong>Brief:</strong> Mengevaluasi risiko sistematis ketika spektrum gabungan dari daerah panas dan dingin dianalisis dengan satu profil P–T 1D.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali bias estimasi kelimpahan C/O atau metalisitas akibat ketidakhomogenan horizontal sisi siang/terminator.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada geometri transit, setengah lingkaran terminator yang berbeda suhu dapat membuat model 1D membiaskan temperatur ke nilai rata-rata yang tidak merepresentasikan satu pun wilayah fisik</li>
<li>Pada emisi, radiasi sebanding dengan T^4 (atau eksponensial di Wien) sehingga wilayah terpanas mendominasi fluks disk-integrated</li>
<li>Retrieval 2D/3D terparameterisasi atau pengujian terhadap spektrum sintetis GCM wajib dilakukan untuk memvalidasi keandalan hasil 1D</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selisih bias Δ[M/H], Δ(C/O), deviasi temperatur retrieval ΔT_bias = T_1D − T_mass_weighted.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bangun spektrum transmisi/emisi sintetis dari simulasi GCM 3D dengan dua rezim suhu berbeda.</li>
<li>Jalankan retrieval 1D standar pada spektrum sintetis tersebut.</li>
<li>Catat besaran bias yang muncul pada parameter kelimpahan utama.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada planet ultrapanas dengan kontras suhu sisi siang-terminator sebesar 1.000 K, retrieval 1D terhadap spektrum transmisi sering kali menghasilkan rasio H2O/CO palsu akibat disosiasi H2O yang hanya terjadi di bagian limb terpanas. Latihan 1: Mengapa efek bias T^4 pada sisi siang lebih mendominasi di pita panjang gelombang pendek (Wien) dibanding panjang (Rayleigh-Jeans)? Latihan 2: Parameter tambahan apa yang dapat ditambahkan ke model 1D untuk meniru efek 2D dengan biaya komputasi rendah?</p>
<h4>Batas Cakupan</h4>
<p>Solusi statistik Bayesian lengkap dibahas secara khusus pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menjadi peringatan metodologis yang wajib dipahami sebelum mempraktikkan retrieval pada Bab 14.</p>
<p><strong>Sumber:</strong> Caldas et al. (2019), Effects of a fully 3D atmospheric structure on exoplanet transmission spectra, A&amp;A 623:A161.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Spektroskopi Resolusi Tinggi (HRCCS) dan Korelasi Silang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik spektroskopi resolusi tinggi darat (R ≥ 25.000) yang mengandalkan pergeseran Doppler orbital planet untuk memisahkan sinyal atmosfer dari garis bintang dan atmosfer Bumi (tellurik).</p>
<details>
<summary><h3>A. Prinsip Pergeseran Doppler Orbital dan Pemisahan Tellurik</h3></summary>
<p><strong>Brief:</strong> Memahami mengapa perubahan cepat kecepatan radial planet selama transit/gerhana memungkinkan deteksi langsung molekul di balik atmosfer Bumi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung perubahan kecepatan orbital Δv_p selama transit dan membandingkannya terhadap lebar elemen resolusi spektrograf.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selama beberapa jam pengamatan transit, kecepatan radial bintang dan garis serapan tellurik Bumi hampir diam (perubahan &lt; 0,1 km/s)</li>
<li>Sebaliknya, Jupiter panas berkecepatan orbital K_p ~ 100–200 km/s mengalami pergeseran kecepatan radial puluhan km/s (Δv ≈ 20–60 km/s) selama transit</li>
<li>Pergeseran ini menyeret ribuan garis molekular planet melintasi puluhan piksel detektor sehingga dapat dipisahkan secara matematis dari derau stasioner</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan orbital K_p = (2π a / P) sin i [km/s]; kecepatan radial planet v_p(φ) = v_sys + K_p sin(2πφ) [km/s]; lebar piksel Δv_res = c / R [km/s].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung K_p dari periode P dan sumbu semimayor a (atau dari K_* · M_*/M_p).</li>
<li>Tentukan rentang kecepatan Δv_p selama durasi transit t_14: Δv_p ≈ 2 K_p sin(π t_14 / P).</li>
<li>Pastikan Δv_p jauh melampaui lebar resolusi Δv_res = c / R.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada HD 209458b (P = 3,525 hari, a = 0,0475 AU, t_14 = 3,07 jam), kecepatan orbital K_p ≈ 146 km/s. Pergeseran kecepatan planet selama transit adalah Δv_p ≈ 2 × 146 × sin(π × 3,07 / 84,6) ≈ 33,2 km/s. Pada VLT/CRIRES+ (R = 100.000, Δv_res = 3 km/s), sinyal bergeser melintasi ~11 elemen resolusi penuh! Latihan 1: Berapa pergeseran Δv_p untuk Bumi-analoga selama transit 13 jam (K_p = 29,8 km/s, P = 365,25 hari)? Latihan 2: Mengapa metode korelasi silang darat jauh lebih sulit diterapkan pada planet berperiode panjang?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik optik desain echelle atau kalibrasi laser frequency comb (cakupan Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan matematis untuk teknik pengurangan tellurik (11B) dan fungsi korelasi silang (11C).</p>
<p><strong>Sumber:</strong> Birkby (2018), Spectroscopic Direct Detection of Exoplanets, Handbook of Exoplanets (arXiv:1806.04617).</p>
</details>
<details>
<summary><h3>B. Penghapusan Garis Tellurik: SysRem dan PCA</h3></summary>
<p><strong>Brief:</strong> Menjelaskan algoritma dekomposisi matriks untuk menghapus sinyal stasioner bintang dan atmosfer Bumi tanpa menghapus garis planet yang bergerak.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih jumlah komponen PCA/SysRem yang optimal agar sinyal planet tidak ikut tergerus (self-subtraction).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Data spektral deret waktu disusun sebagai matriks 2D (waktu × panjang gelombang)</li>
<li>Variasi airmass, fluktuasi uap air Bumi, dan garis fotosfer bintang bersifat koheren dalam waktu pada panjang gelombang tetap, sehingga terkonsentrasi pada mode singular pertama</li>
<li>Algoritma seperti PCA (Principal Component Analysis) atau SysRem menghilangkan mode dominan tersebut, menyisakan sinyal planet yang bergerak secara diagonal serta derau acak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks residu R(t, λ), jumlah komponen terbuang N_comp (biasanya 3–10), varians dijelaskan per mode.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Normalisasi setiap spektrum terhadap kontinumnya dan masker panjang gelombang dengan absorpsi tellurik ekstrem (&gt; 80%).</li>
<li>Terapkan PCA atau iterasi SysRem secara berurutan pada matriks log-fluks.</li>
<li>Lakukan uji injeksi-pemulihan (injection-recovery) model planet untuk mengukur tingkat degradasi sinyal pada setiap pilihan N_comp.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada dataset CRIRES dengan 60 eksposur dan 1.024 piksel panjang gelombang, pembuangan 4–6 komponen SysRem umumnya meredam garis tellurik H2O/CO2 hingga di bawah batas derau foton. Membuang terlalu banyak komponen (misalnya N_comp = 20) akan mulai memakan sinyal planet yang bergeser lambat. Latihan 1: Mengapa pemrosesan PCA harus ikut diterapkan pada template model saat menghitung likelihood HRCCS? Latihan 2: Apa perbedaan praktis antara PCA standar dan SysRem (pembobotan galat per piksel)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aplikasi penghapusan tellurik dalam HRCCS; bukan pengantar umum aljabar linear.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan 11A dan langsung menghasilkan matriks residu untuk korelasi silang pada Subbab 11C.</p>
<p><strong>Sumber:</strong> Tamuz et al. (2005), Correcting systematic effects in a large set of photometric light curves, MNRAS 356:1466–1470; Brogi &amp; Line (2019), AJ 157:114.</p>
</details>
<details>
<summary><h3>C. Fungsi Korelasi Silang (CCF) dan Peta K_p–V_sys</h3></summary>
<p><strong>Brief:</strong> Menggabungkan sinyal dari ratusan hingga ribuan garis molekular individu untuk menghasilkan satu puncak deteksi ber-SNR tinggi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung fungsi korelasi silang, menggesernya ke kerangka diam planet, dan membaca peta signifikansi K_p–V_sys.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu garis molekul planet terlalu redup di tengah derau foton, tetapi mengkorelasikan spektrum residu terhadap template yang memuat N_line garis memperkuat SNR kira-kira sebanding dengan √N_line</li>
<li>CCF dihitung untuk tiap eksposur pada rentang pergeseran kecepatan radial, lalu dijumlahkan sepanjang jejak orbital percobaan pada kisi parameter (K_p, V_sys)</li>
<li>Deteksi valid muncul sebagai puncak terang tunggal tepat pada kombinasi K_p dan V_sys planet yang diketahui secara independen</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CCF(t, v) = ∑ [d_i(t) − d̄] [m_i(v) − m̄] / √(∑ d_i² ∑ m_i²); penguatan sinyal SNR ≈ √N_line × SNR_single_line.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Buat kisi kecepatan sistemik v_sys (misalnya −50 hingga +50 km/s) dan semi-amplitudo K_p (misalnya 0 hingga 300 km/s).</li>
<li>Geser CCF setiap eksposur sebesar v_shift(t) = v_sys + K_p sin(2πφ(t)) − v_bary(t) lalu jumlahkan.</li>
<li>Konversikan peta jumlah CCF menjadi peta SNR (atau gunakan kerangka likelihood log L Brogi &amp; Line) untuk menilai signifikansi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika satu garis CO individu memiliki SNR = 0,25 tetapi terdapat N_line = 400 garis kuat yang terresolusi pada pita 2,3 μm, penggabungan melalui korelasi silang menaikkan SNR kolektif menjadi 0,25 × √400 = 5,0σ. Latihan 1: Berapa banyak garis sebanding yang diperlukan untuk menaikkan SNR dari 0,15 menjadi 6,0σ? Latihan 2: Mengapa munculnya puncak kuat di V_sys yang jauh berbeda dari kecepatan sistemik bintang harus dicurigai sebagai artefak?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kerangka CCF dasar; penggabungan penuh Bayesian bersama data resolusi rendah dibahas di Bab 11E.</p>
<h4>Keterkaitan</h4>
<p>Mendasari deteksi historis CO Snellen dkk. (2010) dan pemetaan angin atmosfer di Subbab 11D.</p>
<p><strong>Sumber:</strong> Snellen et al. (2010), The orbital motion, absolute mass and high-altitude winds of exoplanet HD 209458b, Nature 465:1049–1051.</p>
</details>
<details>
<summary><h3>D. Pengukuran Angin Berkecepatan Tinggi dan Rotasi Planet</h3></summary>
<p><strong>Brief:</strong> Membaca pergeseran biru (blueshift) dan pelebaran profil puncak korelasi silang untuk mengukur dinamika atmosfer secara langsung.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan tanda angin global siang-ke-malam dari rotasi sumbu planet serta variasi kecepatan antar terminator.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pergeseran biru bersih (misalnya Δv ≈ −2 km/s) pada sinyal transit menunjukkan gas berkecepatan tinggi mengalir dari sisi siang panas menuju sisi malam di sepanjang terminator</li>
<li>Rotasi planet di sekitar sumbunya memperlebar profil CCF karena satu limb bergerak mendekati pengamat sementara limb lainnya menjauh</li>
<li>Pada resolusi tinggi, pemisahan antara sinyal transit awal (ingress) dan akhir (egress) memungkinkan pengukuran perbedaan kecepatan angin pagi dan sore</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pergeseran Doppler angin Δv_wind = v_obs − v_sys [km/s]; kecepatan rotasi ekuatorial v_rot = 2π R_p / P_rot [km/s].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ukur pusat puncak CCF dalam kerangka diam planet (dengan v_sys dan koreksi barycentric yang sangat akurat).</li>
<li>Bandingkan lebar FWHM puncak CCF terhadap fungsi autokorelasi template model tanpa rotasi.</li>
<li>Periksa apakah spesies berbeda (misalnya Fe I vs CO) memiliki pergeseran angin berbeda akibat perbedaan ketinggian.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada HD 209458b (R_p = 1,35 R_J, P = 3,525 hari), kecepatan rotasi sinkron (terkunci pasang surut) di ekuator adalah v_rot = 2π × 9,65×10^7 / 3,045×10^5 ≈ 1,99 km/s. Pengukuran CRIRES menemukan pergeseran biru ~2 km/s yang ditafsirkan sebagai angin siang-ke-malam di lapisan atas. Latihan 1: Hitung v_rot untuk planet berotasi cepat β Pictoris b (R_p = 1,46 R_J, P_rot = 8,1 jam). Latihan 2: Mengapa pengukuran blueshift memerlukan akurasi waktu transit dan daftar garis lab hingga tingkat &lt; 0,5 km/s?</p>
<h4>Batas Cakupan</h4>
<p>Pemisahan tegas antara efek angin dan rotasi memerlukan pemodelan 3D yang konsisten dengan Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan spektroskopi resolusi tinggi dengan sirkulasi atmosfer 3D pada Bab 10.</p>
<p><strong>Sumber:</strong> Brogi et al. (2016), Rotation and Winds of Exoplanet HD 189733 b Measured with High-Dispersion Transmission Spectroscopy, ApJ 817:106.</p>
</details>
<details>
<summary><h3>E. Sinergi Hybrid: Menggabungkan HRCCS Darat dan Spektroskopi Ruang Angkasa</h3></summary>
<p><strong>Brief:</strong> Memahami kekuatan kerangka likelihood Brogi &amp; Line (2019) untuk menyatukan data JWST/HST beresolusi rendah dengan data HRCCS darat.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan informasi komplementer apa yang masing-masing disumbangkan oleh data resolusi rendah dan resolusi tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Data resolusi rendah (HST/JWST) sangat unggul dalam mengukur kedalaman transit absolut dan mengunci lantai kontinum/awan tetapi sulit memisahkan spesies bertumpuk</li>
<li>HRCCS darat sangat unggul dalam mengidentifikasi molekul spesifik, isotopolog (misalnya 13CO), dan struktur termal inti garis, namun kehilangan informasi kontinum absolut akibat PCA</li>
<li>Penjumlahan log-likelihood keduanya (ln L_total = ln L_LRS + ln L_HRS) memperketat batas kelimpahan kimia dan rasio C/O jauh melampaui masing-masing metode sendiri</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ln L_total(θ) = ln L_LRS(θ) + ln L_HRS(θ); metrik kelimpahan isotopolog 12C/13C.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pastikan kedua dataset menggunakan forward model atmosfer yang konsisten (daftar garis dan profil P–T identik).</li>
<li>Terapkan pemrosesan PCA yang sama pada forward model saat mengevaluasi ln L_HRS.</li>
<li>Jalankan nested sampling gabungan dan bandingkan lebar posterior terhadap retrieval LRS maupun HRS secara terpisah.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gabungan data HST/Spitzer dengan VLT/CRIRES dan Gemini-S/IGRINS mampu membatasi kelimpahan H2O, CO, dan rasio C/O dengan presisi &lt; 0,1–0,2 dex sekaligus memecah degenerasi awan tinggi vs metalisitas. Latihan 1: Mengapa data HRCCS saja rentan terhadap bias kelimpahan absolut jika tekanan awan tidak diketahui? Latihan 2: Informasi astrofisika unik apa yang dapat diukur dari rasio isotop 12CO/13CO?</p>
<h4>Batas Cakupan</h4>
<p>Algoritma statistik retrieval dibahas menyeluruh pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menutup kelompok fisika/metode observasi sebelum memasuki reduksi data instrumen Bab 12.</p>
<p><strong>Sumber:</strong> Brogi &amp; Line (2019), Retrieving Temperatures and Abundances of Exoplanet Atmospheres with High-Resolution Cross-Correlation Spectroscopy, AJ 157:114.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Ekstraksi Kurva Cahaya Spektroskopi dan Koreksi Sistematis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alur kerja praktis untuk mengubah data citra deret waktu (TSO) dari satelit atau darat menjadi spektrum transmisi final yang bebas bias instrumen dan galat berkorelasi.</p>
<details>
<summary><h3>A. Reduksi Citra TSO ke Spektrum 1D dan Pembagian Saluran Panjang Gelombang</h3></summary>
<p><strong>Brief:</strong> Memahami tahapan utama dari bingkai mentah detektor hingga ekstraksi kurva cahaya spektroskopi (light curves) pada tiap bin λ.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan langkah reduksi standar (kalibrasi dark/flat/bias, pengurangan latar, ekstraksi optimal) dan mengidentifikasi sumber derau.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pipeline seperti jwst, Eureka!, Tiberius, atau SPARTA mengekstrak spektrum 1D dari tiap integrasi waktu menggunakan apertur tetap atau ekstraksi optimal Horne</li>
<li>Untuk memantau perubahan sistematis global secara akurat, dibuat terlebih dahulu 'white light curve' dengan menjumlahkan seluruh fluks panjang gelombang</li>
<li>Spektrum 1D kemudian dibagi menjadi saluran sempit (binning) yang mengoptimalkan keseimbangan antara resolusi spektral dan SNR per titik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fluks mentah F(t, λ), rasio sinyal-terhadap-derau foton SNR = √N_e, jumlah elektron N_e, faktor derau baca σ_read.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Lakukan koreksi bias, saturasi, lompatan sinar kosmik, dan pengurangan latar belakang langit/instrumen.</li>
<li>Terapkan ekstraksi optimal dengan pembobotan profil spasial untuk meminimalkan varians.</li>
<li>Periksa perbandingan derau residu terhadap batas derau foton teoretis (harus mendekati ~1,0–1,3×).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika sebuah saluran spektral JWST mengumpulkan N_e = 10^6 elektron per integrasi, batas derau foton fundamental adalah σ_photon / F = 1 / √10^6 = 1.000 ppm per integrasi. Dengan 100 integrasi di dalam dan di luar transit, presisi kedalaman transit ideal mencapai ~100–140 ppm. Latihan 1: Berapa jumlah foton yang diperlukan dalam satu saluran untuk mencapai presisi 20 ppm pada spektrum Planet Bumi? Latihan 2: Mengapa analisis silang menggunakan minimal 2–3 pipeline independen penting dilakukan sebelum publikasi?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas elektronik penguat detektor HgCdTe secara fisik (cakupan Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Menjadi tahap awal wajib sebelum pemodelan limb darkening (12B) dan koreksi sistematis (12C).</p>
<p><strong>Sumber:</strong> Bell et al. (2022), Eureka!: An End-to-End Pipeline for JWST Time-Series Observations, JOSS 7:4503.</p>
</details>
<details>
<summary><h3>B. Hukum Limb Darkening Bintang yang Bergantung Panjang Gelombang</h3></summary>
<p><strong>Brief:</strong> Menjelaskan bagaimana profil kecerahan cakram bintang berubah terhadap λ dan mengapa perlakuan limb darkening yang salah membiaskan spektrum transmisi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih hukum limb darkening (linear, kuadratik, 4-parameter) dan menilai kapan koefisiennya harus di-fit bebas vs dikunci.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fotosfer bintang tampak lebih redup di tepi daripada di pusat karena garis pandang di tepi menyampling lapisan atas yang lebih dingin</li>
<li>Efek limb darkening jauh lebih kuat pada panjang gelombang biru/optik dibandingkan inframerah tengah</li>
<li>Koefisien limb darkening yang tidak akurat mendistorsi bentuk dasar kurva transit (U-shape) sehingga menggeser nilai (R_p/R_*)² terukur</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hukum kuadratik I(μ)/I(1) = 1 − u_1(1 − μ) − u_2(1 − μ)², dengan μ = cos θ = √(1 − r²/R_*²).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung prediksi teoretis u_1(λ), u_2(λ) dari model atmosfer bintang 3D/1D (misalnya STAGGER atau PHOENIX) yang dikonvolusi dengan bandpass saluran.</li>
<li>Uji sensitivitas dengan membebaskan koefisien (atau menggunakan prior Gaussian ketat) selama fitting kurva cahaya.</li>
<li>Bandingkan parameter geometri (a/R_*, b, i) agar konsisten di seluruh saluran panjang gelombang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bintang tipe G (T_* = 5.800 K), di optik (0,5 μm) u_1 ≈ 0,48 dan u_2 ≈ 0,24 (kurva sangat melengkung), sementara di inframerah tengah (5 μm) u_1 ≈ 0,08 dan u_2 ≈ 0,12 (kurva hampir kotak datar!). Latihan 1: Mengapa kurva transit inframerah jauh lebih mudah diukur kedalamannya secara akurat dibanding optik? Latihan 2: Mengapa mengunci b dan a/R_* dari white light curve memperkecil galat kedalaman transit pada tiap saluran spektral?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konstruksi model atmosfer bintang 3D hidrodinamika (cakupan Astrofisika Bintang).</p>
<h4>Keterkaitan</h4>
<p>Meneruskan ekstraksi 12A dan mendukung akurasi bentuk kurva transit di seluruh analisis.</p>
<p><strong>Sumber:</strong> Kipping (2013), Efficient, uninformative sampling of limb darkening coefficients for two-parameter laws, MNRAS 435:2152–2160.</p>
</details>
<details>
<summary><h3>C. Koreksi Derau Sistematis Instrumen: Ramp, Thermal Settling, dan Jitter</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi tren instrumental khas pada observatorium ruang angkasa (HST, Spitzer, JWST) dan teknik pemodelannya.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan model parametrik maupun Gaussian Processes (GP) untuk memisahkan sinyal transit dari tren detektor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Detektor inframerah mengalami efek penangkapan muatan (charge trapping/ramp) di awal pengamatan yang menghasilkan tren eksponensial terhadap waktu</li>
<li>Pergeseran posisi kecil bintang pada detektor (pointing jitter) memicu variasi fluks akibat ketidakseragaman kepekaan piksel (intrapixel sensitivity)</li>
<li>Penggunaan Gaussian Processes (GP) memungkinkan pemodelan derau berkorelasi secara non-parametrik dengan mengikutsertakan ketidakpastiannya ke dalam galat spektrum</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model eksponensial r(t) = 1 − a exp(−t/τ); kernel GP k(Δt) = σ² exp(−Δt / ℓ) (Matérn-3/2 atau squared exponential).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa grafik residu out-of-transit untuk mengidentifikasi tren waktu, pergeseran x/y, atau periodisitas orbit teleskop (misalnya 96 menit pada HST).</li>
<li>Pilih model sistematis paling sederhana berdasarkan kriteria informasi BIC/AIC atau evidence Bayesian.</li>
<li>Pastikan panjang skala korelasi GP tidak menyerap durasi transit itu sendiri.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada JWST MIRI/LRS, ramp eksponensial kuat biasanya terjadi dalam 20–40 menit pertama pengamatan sehingga para peneliti sering kali memotong integrasi awal tersebut sebelum memodelkan gerhana atau transit. Latihan 1: Risiko apa yang muncul jika model sistematis terlalu fleksibel (overfitting) saat dipasang ke kurva transit? Latihan 2: Mengapa metode 'divide-white' efektif menghilangkan tren umum yang sama di seluruh panjang gelombang?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada tren deret waktu fotometrik-spektroskopi; detail fisik cacat piksel silikon detektor dibahas pada Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Mendasari pembuatan spektrum transmisi final yang bebas artefak sebelum masuk ke retrieval Bab 14.</p>
<p><strong>Sumber:</strong> Gibson et al. (2012), A Gaussian process framework for modelling instrumental systematics, MNRAS 419:2683–2694.</p>
</details>
<details>
<summary><h3>D. Penaksiran Galat Berkorelasi (Red Noise) dan Uji Allan Variance</h3></summary>
<p><strong>Brief:</strong> Mengukur apakah galat residu kurva cahaya bersifat acak (white noise) atau memiliki korelasi waktu (red noise) yang memperbesar ketidakpastian.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuat plot binning Allan variance untuk menguji faktor inflasi galat β.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk derau putih murni, deviasi standar residu yang di-bin sebanyak N titik turun sebagai 1/√N</li>
<li>Derau berkorelasi (red noise) akibat atmosfer Bumi atau tren termal teleskop menyebabkan penurunan melambat sehingga galat kedalaman transit sebenarnya lebih besar dari estimasi naif</li>
<li>Faktor koreksi β didefinisikan sebagai rasio deviasi standar residu ter-bin terhadap ekspektasi derau putih pada skala waktu durasi ingress/egress</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>σ_N = √(σ_w² / N + σ_r²); faktor inflasi galat β = σ_N,aktual / σ_N,teori.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung deviasi standar residu model terbaik untuk berbagai ukuran bin waktu N (1, 2, 4, 8, ..., M).</li>
<li>Plot log σ_N terhadap log N bersama garis referensi derau putih σ_1 / √N.</li>
<li>Kalikan galat parameter kedalaman transit dengan faktor β maksimum bila β &gt; 1.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika σ_1 = 400 ppm dan pada ukuran bin N = 16 titik (setara durasi ingress ~15 menit) diharapkan σ_16,teori = 400/√16 = 100 ppm, namun pengukuran aktual menunjukkan 135 ppm, maka β = 1,35 (galat kedalaman transit harus dinaikkan 35%!). Latihan 1: Pada kondisi apa σ_N mendatar (β terus membesar seiring N)? Latihan 2: Mengapa meremehkan red noise sering memicu klaim deteksi molekul palsu (overconfident)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diagnostik derau kurva cahaya; metode Monte Carlo Bayesian penuh disajikan di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi 12C sebagai syarat kendali mutu sebelum spektrum dinyatakan siap untuk retrieval.</p>
<p><strong>Sumber:</strong> Pont et al. (2006), The effect of red noise on planetary transit detection, MNRAS 373:231–242.</p>
</details>
<details>
<summary><h3>E. Offset Kedalaman Transit Antar-Instrumen dan Penggabungan Dataset</h3></summary>
<p><strong>Brief:</strong> Menangani perbedaan tingkat dasar (vertical offset) ketika menggabungkan spektrum dari beberapa instrumen berbeda seperti HST/STIS, WFC3, NIRISS, dan NIRSpec.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan parameter offset bebas secara aman dan memverifikasi tumpang tindih panjang gelombang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Variasi kecil parameter orbit yang digunakan, kalibrasi fluks, atau aktivitas bintang antar-epoch pengamatan dapat menggeser kedalaman transit keseluruhan satu instrumen relatif terhadap instrumen lain sebesar puluhan hingga ratusan ppm</li>
<li>Penggabungan tanpa menguji offset dapat menciptakan 'lompatan' semu yang disalahartikan sebagai fitur molekular atau kemiringan aerosol</li>
<li>Praktik terbaik mencakup tumpang tindih panjang gelombang (overlap region) dan pengenalan parameter prior offset selama retrieval</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman terkoreksi δ_i,corr(λ) = δ_i(λ) + Δδ_offset,i; prior Gaussian/uniform terbatas untuk Δδ_offset,i.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Identifikasi zona panjang gelombang tumpang tindih (misalnya 1,1–1,7 μm antara NIRISS dan HST/WFC3).</li>
<li>Bandingkan nilai median dan distribusi residu antara kedua instrumen.</li>
<li>Tambahkan parameter bebas Δδ_offset dalam model retrieval jika tidak ada jaminan mutlak ketiadaan aktivitas bintang antar-epoch.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada gabungan data HST/WFC3 dan JWST/NIRSpec G395H, perbedaan epoch 5 tahun pada bintang sedikit aktif dapat menggeser baseline sebesar ±50–150 ppm akibat berubahnya fraksi bintik bintang. Latihan 1: Bahaya apa yang timbul jika offset bebas diperbolehkan pada dua instrumen tanpa wilayah tumpang tindih sama sekali? Latihan 2: Bagaimana cara membedakan offset instrumental dari lonjakan fisik akibat pita serapan molekul?</p>
<h4>Batas Cakupan</h4>
<p>Efek fisik bintik bintang sebagai penyebab offset dibahas mendalam pada Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pengolahan data Bab 12 dengan efek kontaminasi bintang Bab 13.</p>
<p><strong>Sumber:</strong> Alderson et al. (2023), Early Release Science of the exoplanet WASP-39b with JWST NIRSpec G395H, Nature 614:664–669.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Kontaminasi Bintang (Transit Light Source Effect)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana ketidakseragaman fotosfer bintang induk—bintik dingin (starspots) dan fakula panas (faculae)—menciptakan sinyal spektral semu yang dapat meniru uap air atau kemiringan Rayleigh atmosfer planet.</p>
<details>
<summary><h3>A. Mekanisme Fisika Transit Light Source Effect (TLSE)</h3></summary>
<p><strong>Brief:</strong> Menurunkan faktor kontaminasi spektral ε_λ ketika bintang yang tidak terokultasi memiliki spektrum berbeda dari pita transit.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan persamaan ε_λ dan memprediksi kapan bintik dingin menimbulkan fitur serapan air palsu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transit primer membandingkan fluks cahaya di dalam transit (yang terhalang di pita lintasan planet) terhadap rata-rata fluks seluruh cakram bintang di luar transit</li>
<li>Jika planet melintasi wilayah fotosfer yang lebih terang dari rata-rata cakram (karena bintik dingin berada di luar lintasan), kedalaman transit tampak lebih besar pada panjang gelombang di mana bintik lebih gelap</li>
<li>Pada bintang katai M dingin (T_* &lt; 3.500 K), bintik bintang mengandung molekul H2O yang dapat menyuntikkan fitur air palsu ke spektrum transmisi planet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktor kontaminasi ε_λ = 1 / [1 − f_spot(1 − F_spot/F_phot) − f_fac(1 − F_fac/F_phot)]; kedalaman teramati D_obs(λ) = ε_λ · D_true(λ).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tetapkan fraksi tutupan area bintik f_spot, fakula f_fac, serta selisih temperatur ΔT_spot dan ΔT_fac.</li>
<li>Ambil spektrum fotosfer, bintik, dan fakula dari kisi model bintang (misalnya PHOENIX).</li>
<li>Hitung ε_λ pada seluruh rentang panjang gelombang dan kalikan dengan kedalaman transit geometris planet.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bintang katai M dengan f_spot = 0,10 dan rasio fluks F_spot/F_phot = 0,5 di optik (0,6 μm), faktor kontaminasi adalah ε = 1 / (1 − 0,10 × 0,5) = 1 / 0,95 ≈ 1,053 (+5,3% pembesaran kedalaman transit semu!). Pada 4,5 μm di mana F_spot/F_phot = 0,8, ε hanya ~1,020. Latihan 1: Bagaimana tanda kemiringan spektral berubah jika fakula panas (F_fac &gt; F_phot) mendominasi di luar lintasan transit? Latihan 2: Mengapa TLSE jauh lebih parah pada bintang katai M dibanding bintang tipe G?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada bintik/fakula tak terokultasi; lintasan langsung di atas bintik (spot crossing) dibahas pada Subbab 13B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat penting untuk menafsirkan klaim atmosfer pada planet zona layak huni katai M (Bab 15–16).</p>
<p><strong>Sumber:</strong> Rackham et al. (2018), The Transit Light Source Effect: False Spectral Features and Incorrect Densities for M-dwarf Transiting Planets, ApJ 853:122.</p>
</details>
<details>
<summary><h3>B. Peristiwa Lintasan Bintik Bintang (Starspot Crossings)</h3></summary>
<p><strong>Brief:</strong> Mengenali lonjakan fluks singkat (bump) di tengah kurva cahaya saat planet melewati bintik gelap atau fakula terang.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan anomali kurva cahaya spot crossing dan memanfaatkannya untuk mengukur suhu bintik bintang secara langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ketika planet menutupi bintik bintang yang lebih dingin dan redup dari fotosfer sekitarnya, fluks yang hilang berkurang sehingga muncul tonjolan positif pada kurva transit</li>
<li>Sebaliknya, melewati fakula panas menghasilkan cekungan negatif tambahan</li>
<li>Panjang gelombang memodulasi amplitudo tonjolan: sangat besar di panjang gelombang biru dan mengecil di inframerah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Amplitudo tonjolan ΔF_spot ≈ (R_spot / R_*)² (1 − F_spot / F_phot); durasi lintasan Δt_spot.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Identifikasi residu positif singkat yang konsisten di berbagai saluran panjang gelombang (berkurang ke arah merah).</li>
<li>Masker titik waktu spot crossing atau modelkan bersama (misalnya kode fleck/ellc/catwoman).</li>
<li>Ekstrak suhu bintik T_spot dari ketergantungan panjang gelombang amplitudo tonjolan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bintang aktif seperti HD 189733 atau TRAPPIST-1, melintasi bintik yang 30% lebih redup seluas ukuran planet dapat menciptakan tonjolan ~30% dari kedalaman transit (ratusan hingga ribuan ppm). Latihan 1: Bagaimana cara membedakan bump akibat spot crossing dari derau sinar kosmik sesaat? Latihan 2: Mengapa mengabaikan spot crossing saat fitting kedalaman transit dapat membuat radius planet tampak terlalu kecil?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teori dinamo magnetik pembentukan bintik bintang.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan 13A dan memengaruhi ekstraksi kurva cahaya pada Bab 12.</p>
<p><strong>Sumber:</strong> Pont et al. (2013), The prevalence of dust on the exoplanet HD 189733b from Hubble and Spitzer observations, MNRAS 432:2917–2944.</p>
</details>
<details>
<summary><h3>C. Kemiringan Optik Ekstrem: Membedakan TLSE dari Hamburan Rayleigh</h3></summary>
<p><strong>Brief:</strong> Menyusun uji diagnostik untuk memastikan kemiringan biru pada 0,3–1,0 μm berasal dari kabut planet, bukan bintik bintang.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan amplitudo kemiringan terukur terhadap 4H dan menguji korelasi dengan variasi kecerahan fotometri bintang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Baik bintik dingin tak terokultasi maupun hamburan Rayleigh menghasilkan kenaikan kedalaman transit ke arah biru/UV</li>
<li>Ciri khas kontaminasi bintik adalah kemiringan jauh melampaui −4H (sering −10H hingga −20H) disertai lompatan molekular bintang (TiO, FeH, H2O)</li>
<li>Sebaliknya, fakula panas tak terokultasi dapat membalikkan kemiringan menjadi turun ke arah biru (blue-down slope)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks kemiringan efektif α_eff = (1/H) · dR_p/d(ln λ); ambang kecurigaan TLSE bila |α_eff| &gt; 4–6.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung α_eff pada rentang optik 0,35–0,85 μm.</li>
<li>Periksa apakah model bintang multi-suhu (1 fotosfer + 1 bintik + 1 fakula) mampu mereproduksi spektrum tanpa atmosfer planet sama sekali.</li>
<li>Lakukan pemantauan fotometri jangka panjang di luar transit untuk menaksir amplitudo rotasi bintang akibat bintik.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada TRAPPIST-1b dan TRAPPIST-1g, beberapa pengamatan awal memperlihatkan kemiringan biru curam yang jauh melebihi batas tinggi skala planet berbatu; analisis TLSE menunjukkan kontaminasi bintang dapat menjelaskan fitur tersebut secara penuh. Latihan 1: Mengapa bintik dingin di luar lintasan menghasilkan kemiringan naik ke arah biru sementara fakula menghasilkan kemiringan turun? Latihan 2: Mengapa pengukuran spektrum di luar transit (out-of-transit baseline) sangat berguna untuk membatasi f_spot?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada diagnostik tingkat spektrum; pemodelan retrieval bersama dibahas pada Subbab 13D.</p>
<h4>Keterkaitan</h4>
<p>Mengkritisi interpretasi awal hamburan Rayleigh pada Bab 8A.</p>
<p><strong>Sumber:</strong> Lim et al. (2023), Atmospheric Reconnaissance of TRAPPIST-1 b with JWST/NIRISS: Evidence for Strong Stellar Contamination in the Transmission Spectra, ApJL 955:L22.</p>
</details>
<details>
<summary><h3>D. Pemodelan Bersama Atmosfer Planet dan Heterogenitas Bintang</h3></summary>
<p><strong>Brief:</strong> Menjalankan retrieval gabungan yang menyertakan parameter bintik/fakula bintang secara langsung ke dalam ruang posterior Bayesian.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merumuskan likelihood gabungan dan membaca degenerasi antara kelimpahan H2O planet dengan fraksi bintik bintang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengabaian TLSE saat menjalankan retrieval menghasilkan interval kredibel yang terlalu sempit dan klaim deteksi H2O palsu</li>
<li>Memasukkan parameter (f_spot, T_spot, f_fac, T_fac) memungkinkan distribusi posterior menyebarkan ketidakpastian aktivitas bintang secara jujur</li>
<li>Perbandingan Bayes factor antara model TLSE-murni (tanpa atmosfer) vs model TLSE+atmosfer menjadi standar wajib untuk planet kecil katai M</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Vektor parameter diperluas θ = [θ_planet, f_spot, T_spot, f_fac, T_fac]; Bayes factor B = Z(TLSE+Atm) / Z(TLSE-only).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bangun model fluks kontaminasi ε_λ(f_spot, T_spot, f_fac, T_fac) pada tiap evaluasi forward model.</li>
<li>Pastikan prior spektrum fotosfer konsisten dengan temperatur efektif T_* yang terukur secara spektroskopik.</li>
<li>Evaluasi Δ ln Z: hanya klaim atmosfer jika Δ ln Z &gt; 3–5 (bukti kuat terhadap model bintang murni).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada LHS 1140b, analisis JWST NIRISS yang memodelkan TLSE bersama atmosfer N2/CO2 berhasil memisahkan kontaminasi bintik bintang di optik (&lt; 1,2 μm) dari sinyal potensial di atas ~2 μm. Latihan 1: Apa keuntungan mengambil spektrum baseline bintang out-of-transit resolusi tinggi sebelum menjalankan retrieval gabungan? Latihan 2: Mengapa dua kunjungan transit pada waktu berbeda dapat menunjukkan perbedaan amplitudo TLSE?</p>
<h4>Batas Cakupan</h4>
<p>Implementasi teknis nested sampling Bayesian dikaji penuh pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan metodologis menuju retrieval Bayesian pada Bab 14 dan studi kasus TRAPPIST-1 pada Bab 15.</p>
<p><strong>Sumber:</strong> Pinhas et al. (2018), Retrieval of planetary and stellar properties in transmission spectroscopy with Aura, MNRAS 480:5314–5331.</p>
</details>
<details>
<summary><h3>E. Variabilitas Aktivitas Bintang Antar-Epoch Pengamatan</h3></summary>
<p><strong>Brief:</strong> Menilai konsekuensi rotasi bintang dan siklus magnetik ketika beberapa transit dari bulan atau tahun berbeda digabungkan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan kriteria apakah beberapa kunjungan transit aman dirata-ratakan atau harus dianalisis terpisah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Karena bintang berotasi dan bintik berkembang dalam skala hari hingga bulan, setiap kunjungan transit melihat konfigurasi bintik/fakula berbeda</li>
<li>Merata-ratakan kurva cahaya dari kunjungan yang sangat berbeda tingkat aktivitasnya dapat mengaburkan sinyal nyata atau meninggalkan residu sistematis</li>
<li>Penggabungan terbaik dilakukan dengan memodelkan offset dan parameter TLSE terpisah per epoch sebelum menggabungkan kendala planet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Periode rotasi bintang P_rot [hari], amplitudo fotometri ΔF_rot [%], parameter kunjungan k ∈ {1, ..., K}.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pantau indeks rotasi dan fluks baseline absolut pada setiap epoch transit.</li>
<li>Bandingkan spektrum transmisi antar-kunjungan secara pasangan menggunakan uji χ² tereduksi.</li>
<li>Jika signifikan berbeda (&gt; 2–3σ), tahan penggabungan langsung dan terapkan retrieval multi-epoch.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: TRAPPIST-1 memiliki periode rotasi ~3,3 hari dan mengalami flare berulang. Dua kunjungan transit terpisah sebulan dapat berbeda kedalaman baseline sebesar beberapa puluh ppm serta memiliki bentuk kemiringan optik berbeda. Latihan 1: Kapan penggabungan multi-visit justru mutlak diperlukan meskipun terdapat risiko variabilitas? Latihan 2: Bagaimana cara mendeteksi dan memangkas flare bintang singkat selama integrasi TSO?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fisika flare koronal bintang secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menutup isu kontaminasi bintang Bab 13 sebelum membahas inferensi Bayesian penuh pada Bab 14.</p>
<p><strong>Sumber:</strong> Iyer &amp; Line (2020), The Influence of Stellar Contamination on the Interpretation of Near-infrared Transmission Spectra of Sub-Neptunes around M-dwarfs, ApJ 889:78.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Atmospheric Retrieval dan Inferensi Bayesian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kerangka statistik inversi yang mengubah spektrum observasi beserta ketidakpastiannya menjadi distribusi probabilitas posterior temperatur, komposisi kimia, dan sifat awan.</p>
<details>
<summary><h3>A. Teorema Bayes, Prior, Likelihood, dan Evidence</h3></summary>
<p><strong>Brief:</strong> Merumuskan persoalan inversi atmosfer secara probabilistik menggunakan teorema Bayes dan fungsi likelihood Gaussian.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan posterior P(θ|D,M), memilih prior tidak bias, dan menjelaskan makna evidence Z untuk seleksi model.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Forward model memetakan parameter fisis θ (suhu, kelimpahan gas, tekanan awan) menjadi prediksi spektrum M(θ)</li>
<li>Teorema Bayes menggabungkan pengetahuan awal (prior P(θ)) dengan kecocokan data (likelihood L(D|θ)) untuk menghasilkan distribusi posterior</li>
<li>Integral normalisasi atau evidence Z memungkinkan perbandingan objektif antar-model dengan jumlah parameter berbeda (pisau cukur Occam otomatis)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>P(θ|D,M) = P(D|θ,M) P(θ|M) / Z; ln L = −½ ∑ [(d_i − m_i(θ))² / σ_i² + ln(2π σ_i²)]; Bayes factor B_12 = Z_1 / Z_2.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tentukan parameter bebas θ dan batas prior fisik yang wajar (misalnya 10^-12 ≤ X_i ≤ 1 dengan syarat ∑ X_i ≤ 1).</li>
<li>Definisikan fungsi log-likelihood termasuk matriks kovarians jika ada galat berkorelasi antar saluran.</li>
<li>Hitung ln Z untuk setiap hipotesis model (dengan dan tanpa spesies tertentu) guna mengukur signifikansi deteksi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika model dengan CO2 menghasilkan ln Z_1 = −110,2 dan model tanpa CO2 menghasilkan ln Z_0 = −121,7, maka Δ ln Z = 11,5. Pada skala Jeffreys/Trotta, nilai Δ ln Z &gt; 5 dikategorikan sebagai bukti sangat kuat (~5σ deteksi CO2). Latihan 1: Mengapa penggunaan prior seragam linear vs prior log-uniform sangat memengaruhi batas atas molekul tak terdeteksi? Latihan 2: Mengapa nilai χ² minimum saja tidak cukup untuk memilih model terbaik?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada aplikasi astrofisika atmosfer; teori umum probabilitas Bayesian dibahas pada Bidang 01.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan semua komponen fisika Bab 2–13 ke dalam mesin inferensi tunggal.</p>
<p><strong>Sumber:</strong> Madhusudhan (2018), Atmospheric Retrieval of Exoplanets, Handbook of Exoplanets (arXiv:1808.04848).</p>
</details>
<details>
<summary><h3>B. Algoritma Sampling: MCMC vs Nested Sampling</h3></summary>
<p><strong>Brief:</strong> Membandingkan efisiensi, konvergensi, dan kemampuan menghitung evidence antara Markov Chain Monte Carlo (emcee) dan Nested Sampling (MultiNest/UltraNest).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih sampler yang tepat untuk dimensi parameter tinggi dan distribusi posterior multimodal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>MCMC menelusuri daerah berprobabilitas tinggi untuk memetakan posterior lokal, tetapi tidak secara langsung menghitung evidence Z dengan mudah</li>
<li>Nested sampling menyusutkan volume prior secara berurutan ke cangkang likelihood lebih tinggi sehingga menghasilkan baik posterior maupun evidence Z sekaligus</li>
<li>Pada retrieval atmosfer modern (10–25 parameter bebas dengan potensi degenerasi multimodal), nested sampling menjadi standar emas komunitas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah live points N_live (biasanya 400–2.000), kriteria konvergensi dlogZ (≤ 0,5), acceptance fraction, autocorrelation time τ_auto.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan MultiNest atau UltraNest jika tujuan utama mencakup penghitungan Bayes factor deteksi molekul.</li>
<li>Gunakan MCMC (emcee) hanya jika fokus pada eksplorasi parameter model tunggal yang cepat dan unimodal.</li>
<li>Selalu verifikasi konvergensi dengan memeriksa apakah menggandakan N_live menghasilkan posterior dan ln Z yang stabil.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Retrieval standar 15 parameter bebas pada spektrum JWST NIRSpec G395H (200 bin panjang gelombang) dengan N_live = 1.000 umumnya membutuhkan 10^5–10^6 evaluasi forward model; oleh sebab itu tiap evaluasi harus selesai dalam milidetik. Latihan 1: Kapan posterior multimodal paling sering muncul dalam spektroskopi transmisi? Latihan 2: Mengapa nilai dlogZ yang terlalu longgar membuat estimasi signifikansi deteksi tidak akurat?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian matematis ergodisitas rantai Markov.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan 14A ke detail desain parameterisasi retrieval pada Subbab 14C.</p>
<p><strong>Sumber:</strong> Buchner (2023), Nested Sampling Methods, Statistics Surveys 17:169–215.</p>
</details>
<details>
<summary><h3>C. Parameterisasi Retrieval: Profil P–T, Free Chemistry vs Equilibrium</h3></summary>
<p><strong>Brief:</strong> Menentukan pilihan arsitektur forward model yang paling seimbang antara fleksibilitas dan risiko overfitting.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan retrieval kimia bebas (free retrieval) dari kimia kesetimbangan (C/O, [M/H]) beserta implikasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Free retrieval memperlakukan kelimpahan tiap molekul (H2O, CO2, CH4, CO, SO2) sebagai parameter konstan independen, sehingga mampu menangkap proses non-ekuilibrium tanpa asumsi awal</li>
<li>Chemically consistent retrieval hanya memvariasikan metalisitas [M/H] dan rasio C/O lalu menghitung seluruh kelimpahan gas dari keseimbangan termokimia, menghemat banyak parameter tetapi bisa membiaskan sinyal fotokimia</li>
<li>Profil P–T dapat diparameterisasi sebagai isotermal (untuk transmisi terbatas), Guillot 2-pita, atau profil node spline fleksibel</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metalisitas [M/H] = log10(Z/Z_☉), rasio C/O, parameter profil P–T (κ_IR, γ, T_int, T_irr), parameter awan/haze (P_cloud, a_haze, γ_haze).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Jalankan kedua skema (free chemistry dan equilibrium chemistry) pada setiap dataset baru.</li>
<li>Bandingkan kelimpahan hasil free retrieval terhadap prediksi equilibrium untuk mendeteksi ketidakseimbangan (misalnya lonjakan SO2 atau deplesi CH4).</li>
<li>Periksa apakah profil P–T bebas benar-benar didukung oleh peningkatan Δ ln Z.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada WASP-39b, retrieval kesetimbangan termokimia gagal menjelaskan puncak SO2 4,05 μm, sedangkan free retrieval dan model fotokimia konsisten langsung mengidentifikasi SO2 ~10^-5–10^-6. Latihan 1: Kapan asumsi profil P–T isotermal sudah cukup untuk spektrum transmisi? Latihan 2: Mengapa menambahkan terlalu banyak parameter node P–T pada spektrum ber-SNR rendah memperburuk batas kelimpahan molekul?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada arsitektur retrieval 1D standar; bias horizontal telah dibahas pada Bab 10E.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pemodelan opasitas Bab 4E dan kimia non-ekuilibrium Bab 7.</p>
<p><strong>Sumber:</strong> Barstow et al. (2020), A comparison of exoplanet spectroscopic retrieval tools, MNRAS 493:4884–4909.</p>
</details>
<details>
<summary><h3>D. Pembacaan Corner Plot, Korelasi Parameter, dan Interval Kredibel</h3></summary>
<p><strong>Brief:</strong> Menginterpretasikan grafik distribusi posterior 1D dan 2D (corner plot) secara kritis untuk mendeteksi degenerasi tersembunyi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan deteksi tegas (puncak Gaussian), batas atas (upper limit), dan degenerasi klasik (pisang/diagonal) pada corner plot.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Distribusi 1D simetris dengan ekor turun ke nol di kedua sisi menandakan parameter terukur tegas</li>
<li>Distribusi 1D yang rata di batas kiri prior lalu turun tajam di kanan menunjukkan batas atas (non-deteksi); laporkan sebagai persentil ke-95 atau ke-99</li>
<li>Kontur 2D miring memanjang menunjukkan korelasi kuat—misalnya hubungan klasik antara peningkatan log(X_H2O) dan kenaikan tekanan puncak awan log(P_cloud)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persentil posterior [16%, 50%, 84%] (±1σ), batas atas 99% (UL_99), koefisien korelasi Pearson r_ij.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa kontur 2D setiap pasangan parameter utama (T vs R_0, X_H2O vs P_cloud, X_CO2 vs X_H2O).</li>
<li>Jangan melaporkan median sebagai 'deteksi' bila ekor posterior menyentuh batas bawah prior.</li>
<li>Periksa grafik residu terstandarisasi (d_i − m_i) / σ_i untuk memastikan tidak ada struktur sistematik yang terlewat.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada corner plot transmisi khas, peningkatan log(X_H2O) sebesar +1 dex sering berkorelasi langsung dengan penurunan log(P_cloud) (awan lebih tinggi) sebesar ~0,5 dex sehingga mempertahankan tinggi pita relatif konstan. Latihan 1: Bagaimana bentuk kontur 2D antara radius referensi R_0 dan temperatur T pada spektrum transmisi? Latihan 2: Mengapa perbedaan hasil antar dua kode retrieval independen (misalnya POSEIDON vs petitRADTRANS) penting dievaluasi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi output retrieval; bukan panduan sintaks pemrograman Python matplotlib.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alat baca wajib untuk mengevaluasi klaim ilmiah pada studi kasus Bab 15.</p>
<p><strong>Sumber:</strong> MacDonald &amp; Madhusudhan (2017), HD 209458b in New Light: Evidence of Nitrogen Chemistry, Patchy Clouds and Sub-solar Water, MNRAS 469:1979–1996.</p>
</details>
<details>
<summary><h3>E. Uji Validasi Lintas Kode dan Uji Sintetis (Injection-Recovery)</h3></summary>
<p><strong>Brief:</strong> Menerapkan standar verifikasi ketat agar hasil retrieval kebal terhadap bug perangkat lunak atau perbedaan tabel opasitas.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang uji sintetis tertutup dan membandingkan konsistensi antar kode retrieval publik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sebuah model retrieval wajib diuji dengan menghasilkan spektrum sintetis dari parameter yang diketahui, menambahkan derau realistis, lalu memulihkan parameter tersebut (closure test)</li>
<li>Perbedaan kecil pada interpolasi opasitas, perlakuan gravitasi bervariasi ketinggian g(z), atau koefisien pelebaran H2/He dapat menggeser kelimpahan 0,2–0,5 dex</li>
<li>Standar publikasi JWST umumnya membandingkan setidaknya 2–3 kode retrieval berbeda pada spektrum yang sama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Offset parameter Δθ_rec = θ_retrieved − θ_true; z-score bias = |Δθ_rec| / σ_retrieved.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Jalankan uji tutup (closure test) pada minimal tiga skenario: jernih, berawan, dan tinggi metalisitas.</li>
<li>Bandingkan output dari minimal dua paket berbeda (misalnya petitRADTRANS, POSEIDON, TauREx, CHIMERA).</li>
<li>Periksa apakah selisih hasil antar-kode lebih kecil daripada ketidakpastian statistik 1σ.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Proyek perbandingan Barstow dkk. (2020) menunjukkan perbedaan asumsi dasar batas bawah opasitas CIA atau daftar garis CH4 dapat menggeser temperatur retrieval sebesar ~100 K pada data HST. Latihan 1: Mengapa mencocokkan nilai χ²_red ≈ 1,0 tidak menjamin absennya bias pada parameter kelimpahan? Latihan 2: Komponen fisik apa yang paling sering berbeda implementasinya antar kode retrieval 1D?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas perbandingan performa kecepatan eksekusi antar-bahasa pemrograman.</p>
<h4>Keterkaitan</h4>
<p>Menutup kerangka metodologi Bab 14 sebelum masuk ke aplikasi nyata JWST pada Bab 15.</p>
<p><strong>Sumber:</strong> Welbanks &amp; Madhusudhan (2021), Aurora: A Generalized Retrieval Framework for Exoplanetary Transmission Spectra, ApJ 913:114.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Era JWST: Studi Kasus WASP-39b, K2-18b, dan TRAPPIST-1</h2></summary>
<p><strong>Catatan:</strong> Bab ini mensintesis terobosan observasional James Webb Space Telescope (JWST) melalui tiga tolok ukur utama yang mengubah pemahaman kita tentang atmosfer Saturnus panas, sub-Neptunus dingin, dan planet berbatu. Bab ini memiliki enam subbab untuk membedah setiap sistem beserta perdebatannya secara mendalam.</p>
<details>
<summary><h3>A. Kemampuan Spektroskopi JWST untuk TSO (NIRISS, NIRSpec, MIRI)</h3></summary>
<p><strong>Brief:</strong> Memetakan cakupan panjang gelombang, resolusi spektral, dan keunggulan komplementer instrumen time-series JWST.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih kombinasi instrumen JWST yang paling tepat untuk mendeteksi molekul tertentu dari 0,6 hingga 12 μm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>NIRISS/SOSS mencakup 0,6–2,8 μm (R ≈ 700), optimal untuk mendeteksi H2O, K I, kemiringan haze, dan kontaminasi bintik bintang</li>
<li>NIRSpec/G395H mencakup 2,87–5,14 μm (R ≈ 2.700), jendela utama untuk CH4, CO2 (4,3 μm), SO2 (4,05 μm), dan CO (4,7 μm), sedangkan PRISM mencakup 0,6–5,3 μm (R ≈ 100) untuk target bintang redup</li>
<li>MIRI/LRS mencakup 5–12 μm (R ≈ 100), krusial bagi fotokimia SO2 (7,7 &amp; 8,5 μm), CH4 (7,7 μm), NH3 (10,5 μm), dan gerhana sekunder planet dingin (F1500W)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rentang λ [μm], resolusi R = λ/Δλ, batas kecerahan saturasi J_mag.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Cocokkan magnitudo bintang target terhadap batas saturasi masing-masing mode instrumen.</li>
<li>Pilih NIRSpec/PRISM jika bintang redup (misalnya J &gt; 10,5) agar seluruh rentang 0,6–5,3 μm didapat dalam satu transit.</li>
<li>Gabungkan NIRISS + G395H + MIRI LRS untuk karakterisasi kimia menyeluruh pada bintang terang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk bintang katai M redup seperti K2-18 (J ≈ 9,8) dan TRAPPIST-1 (J ≈ 11,4), kombinasi NIRISS/SOSS + NIRSpec/G395H memberikan liputan kontinu 0,9–5,2 μm tanpa saturasi detektor. Latihan 1: Instrumen JWST mana yang paling optimal untuk mendeteksi pita fundamental CO2 4,3 μm sekaligus memisahkannya dari CO 4,7 μm? Latihan 2: Mengapa panjang gelombang MIRI 15 μm sangat ideal untuk mengukur emisi termal planet 300–500 K?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur cermin berilium, pelindung matahari 5-lapis, atau sistem optik internal JWST (cakupan Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan teknis instrumen bagi seluruh studi kasus pada Subbab 15B–15F.</p>
<p><strong>Sumber:</strong> Birkmann et al. (2022), The Near-Infrared Spectrograph (NIRSpec) on the James Webb Space Telescope IV: Capabilities and Predicted Performance for Exoplanet Characterization, A&amp;A 661:A83.</p>
</details>
<details>
<summary><h3>B. Studi Kasus I: WASP-39b dan Inventaris Kimia Lengkap (CO2, SO2, H2O, Na, K)</h3></summary>
<p><strong>Brief:</strong> Menelaah spektrum transmisi terlengkap pertama dari program Early Release Science (ERS) pada Saturnus panas WASP-39b.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merangkum hasil gabungan empat instrumen JWST pada WASP-39b beserta maknanya bagi metalisitas dan fotokimia.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengamatan WASP-39b (T_eq ≈ 1.120 K, M_p ≈ 0,28 M_J, R_p ≈ 1,27 R_J) menggabungkan NIRISS/SOSS, NIRSpec/PRISM, NIRSpec/G395H, NIRCam/F322W2, dan MIRI/LRS</li>
<li>Untuk pertama kalinya terdeteksi CO2 (4,3 μm; 26σ) dan SO2 hasil fotokimia (4,05; 7,7; 8,5 μm), berdampingan dengan H2O, CO, Na, K, dan indikasi awan bercelah</li>
<li>Kisi model fotokimia membatasi metalisitas atmosfer sekitar ~7–10× solar dengan rasio C/O sub-solar hingga mendekati solar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metalisitas Z ≈ 7,1–8,0 × Z_☉ (MIRI/LRS Powell et al. 2024), rasio C/O ≈ 0,3–0,6, fraksi mol SO2 ~1–10 ppm.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Posisikan fitur Na (0,59 μm), K (0,77 μm), H2O (1,15; 1,4; 1,9; 2,7 μm), SO2 (4,05; 7,7; 8,5 μm), CO2 (4,3 μm), dan CO (4,7 μm) pada satu sumbu panjang gelombang 0,5–12 μm.</li>
<li>Verifikasi bahwa non-deteksi CH4 di 3,3 μm konsisten dengan suhu tinggi dan pencampuran vertikal.</li>
<li>Integrasikan temuan lintas-instrumen untuk membatasi tekanan dek awan (~1–10 mbar).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada spektrum transmisi MIRI/LRS WASP-39b (5–12 μm), Powell dkk. (2024) mengidentifikasi dua pita lebar SO2 di 7,7 μm (mode ν3 asimetris) dan 8,5 μm (mode ν1 simetris) bersama serapan H2O 5–7 μm. Latihan 1: Mengapa deteksi bersamaan CO2, H2O, dan SO2 memperkuat estimasi metalisitas lebih tajam daripada satu spesies saja? Latihan 2: Mengapa penurunan tajam kedalaman transit di atas 10 μm pada MIRI/LRS harus diperlakukan hati-hati sebagai potensi artefak detektor?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada aspek spektroskopi transmisi WASP-39b; mekanisme migrasi cakram dibahas di Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan materi Bab 5 (Na/K), Bab 6 (H2O/CO2/CO), Bab 7D (SO2), dan Bab 8 (awan).</p>
<p><strong>Sumber:</strong> Powell et al. (2024), Nature 626:979–983 (doi:10.1038/s41586-024-07040-9); Rustamkulov et al. (2023), Nature 614:659–663.</p>
</details>
<details>
<summary><h3>C. Studi Kasus II: K2-18b — Deteksi CH4 dan CO2 pada Sub-Neptunus Dingin</h3></summary>
<p><strong>Brief:</strong> Mengkaji pengamatan JWST NIRISS+NIRSpec pada K2-18b (0,9–5,2 μm), planet zona layak huni pertama yang terdeteksi molekul pembawa karbonnya.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merinci fitur yang terdeteksi (CH4, CO2), non-deteksi (H2O, NH3, CO), dan argumen awal hipotesis dunia Hycean.</p>
<h4>Poin bahasan</h4>
<ul>
<li>K2-18b (R_p = 2,61 R_Earth, M_p = 8,63 M_Earth, T_eq ≈ 255 K) sebelumnya hanya diketahui memiliki satu fitur 1,4 μm dari HST/WFC3 yang sempat dikira uap air (H2O)</li>
<li>JWST membuktikan bahwa fitur 1,4–1,7 μm tersebut sebagian besar berasal dari metana (CH4), disertai deteksi kuat CO2 (4,3 μm) dan kelimpahan masing-masing orde ~1% dalam atmosfer dominan H2</li>
<li>Ketiadaan NH3, H2O, dan CO mendorong hipotesis awal dunia 'Hycean' (samudra air cair di bawah selubung H2 tipis)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rentang 0,9–5,2 μm; log(X_CH4) ≈ −2,0; log(X_CO2) ≈ −2,0; batas atas log(X_NH3) &lt; −4,5; indikasi lemah DMS (~1σ, belum konklusif).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan interpretasi lama HST (H2O) terhadap bukti baru JWST (CH4 di 1,7; 2,3; 3,3 μm + CO2 di 4,3 μm).</li>
<li>Evaluasi signifikansi statistik masing-masing spesies dan bedakan deteksi tegas (&gt; 3–5σ) dari klaim tentatif (~1σ seperti DMS).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada pengamatan K2-18b Program GO 2722, fitur CH4 dan CO2 di 0,9–5,2 μm menonjol jelas di atas batas derau, sedangkan indikasi awal dimetil sulfida (DMS) hanya berada pada tingkat ~1σ yang tidak memenuhi ambang konfirmasi statistik. Latihan 1: Mengapa fitur 1,4 μm HST/WFC3 sempat disalahartikan sebagai H2O sebelum adanya cakupan 3–5 μm JWST? Latihan 2: Mengapa klaim biomarker ~1σ tidak boleh diperlakukan sebagai penemuan kehidupan?</p>
<h4>Batas Cakupan</h4>
<p>Diskusi kritis model alternatif non-Hycean disajikan secara berimbang di Subbab 15D.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pengetahuan CH4 dan NH3 dari Bab 7 pada target sub-Neptunus paling terkenal era JWST.</p>
<p><strong>Sumber:</strong> Madhusudhan et al. (2023), Carbon-bearing Molecules in a Possible Hycean Atmosphere, ApJL 956:L13 (arXiv:2309.05566).</p>
</details>
<details>
<summary><h3>D. Perdebatan K2-18b: Dunia Hycean vs Mini-Neptunus Kaya Gas</h3></summary>
<p><strong>Brief:</strong> Menelaah secara objektif sanggahan fotokimia, termodinamika, dan analisis ulang data independen terhadap interpretasi Hycean K2-18b.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan argumen ketiga hipotesis utama K2-18b: Hycean berpenghuni, Hycean tanpa kehidupan, dan mini-Neptunus 100× solar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Wogan dkk. (2024) menunjukkan dunia Hycean tanpa kehidupan sulit mempertahankan ~1% CH4 karena fotolisis UV (prediksi &lt; 1 ppm CH4)</li>
<li>Sebaliknya, model mini-Neptunus kaya gas dengan metalisitas ~100× solar secara alami menghasilkan ~4% CH4 dan ~0,1% CO2 melalui proses termokimia dalam dan pencampuran ke atas</li>
<li>Hipotesis alternatif lautan magma (Shorttle dkk. 2024) menjelaskan non-deteksi NH3 lewat pelarutan nitrogen, sementara analisis ulang independen (Schmidt dkk. 2025) menguji sensitivitas terhadap pilihan reduksi data</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Prediksi X_CH4(Hycean mati) &lt; 10^-6 vs X_CH4(mini-Neptune 100× solar) ≈ 0,04; rasio CO2/CH4.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Susun tabel komparatif ketiga hipotesis berdasarkan kecocokan terhadap CH4, CO2, NH3, H2O, CO, dan stabilitas iklim.</li>
<li>Periksa apakah prinsip kesederhanaan (Occam's razor) lebih mendukung model termokimia tanpa biosfer.</li>
<li>Identifikasi observasi pembeda ke depan (misalnya pengukuran presisi CO dan batas ketat DMS).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ketidaksesuaian empat orde besaran antara prediksi fotokimia CH4 pada Hycean mati (&lt; 1 ppm) dan data pengamatan (~1%) memaksa model Hycean memanggil sumber metana biologis, sementara model mini-Neptunus 100× solar tidak memerlukan biosfer. Latihan 1: Spesies molekul apa yang paling tajam membedakan model Hycean dari mini-Neptunus kaya gas pada pengamatan lanjutan JWST? Latihan 2: Mengapa analisis ulang oleh tim independen wajib dalam klaim astrobiologi besar?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas mekanisme asal-usul kehidupan (domain Bidang 06).</p>
<h4>Keterkaitan</h4>
<p>Menjadi studi kasus nyata dari risiko interpretasi berlebih yang akan dikaji secara sistematis pada Bab 16.</p>
<p><strong>Sumber:</strong> Wogan et al. (2024), ApJL 963:L7; Schmidt et al. (2025), AJ 170:298 (doi:10.3847/1538-3881/ae019a).</p>
</details>
<details>
<summary><h3>E. Studi Kasus III: Sistem TRAPPIST-1 dan Ujian Atmosfer Planet Berbatu</h3></summary>
<p><strong>Brief:</strong> Mengevaluasi temuan JWST terhadap planet-planet seukuran Bumi di sistem TRAPPIST-1, mulai dari emisi 15 μm hingga tantangan TLSE.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merangkum status terbaru keberadaan atmosfer pada TRAPPIST-1b dan c serta hambatan observasi untuk planet zona layak huni (d, e, f).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengamatan MIRI F1500W terhadap TRAPPIST-1b (Greene dkk. 2023) konsisten dengan batuan gelap panas tanpa atmosfer tebal CO2</li>
<li>Pengamatan MIRI F1500W terhadap TRAPPIST-1c (Zieba dkk. 2023) juga menyingkirkan atmosfer tebal Venus-analoga kaya CO2 (&gt; 10 bar)</li>
<li>Pengamatan transmisi NIRISS/NIRSpec pada TRAPPIST-1b/c didominasi oleh kontaminasi bintik bintang (TLSE) yang menutup atau meniru sinyal atmosfer kecil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>T_day(TRAPPIST-1b) ≈ 503 ± 26 K (δ_sec = 861 ± 99 ppm); T_day(TRAPPIST-1c) ≈ 380 ± 31 K (δ_sec = 421 ± 94 ppm).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan T_day terukur terhadap kurva model tanpa atmosfer, atmosfer 1 bar CO2, dan atmosfer 10 bar CO2.</li>
<li>Evaluasi potensi bertahan atmosfer pada planet luar yang lebih dingin (TRAPPIST-1e, f, g) di mana fluks XUV kumulatif lebih rendah.</li>
<li>Rancang strategi mitigasi TLSE dengan pemantauan garis kontrol bintang atau kurva fase.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada TRAPPIST-1b, kedalaman gerhana sekunder 15 μm sebesar 861 ± 99 ppm cocok dengan batuan gelap tanpa redistribusi panas (~503 K), jauh di atas prediksi atmosfer 1 bar CO2 (~400 K, ~400 ppm). Latihan 1: Mengapa temuan ini tetap menyisakan peluang adanya atmosfer tipis rendah-CO2 (&lt; 0,1 bar)? Latihan 2: Mengapa TRAPPIST-1e dianggap target utama pencarian atmosfer planet berbatu zona layak huni?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas dinamika stabilitas orbit resonansi rantai 7 planet TRAPPIST-1 (cakupan Buku 20).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan teori emisi Bab 9C dan TLSE Bab 13 pada sistem planet berbatu paling dipelajari.</p>
<p><strong>Sumber:</strong> Greene et al. (2023), Nature 618:39–42; Zieba et al. (2023), Nature 620:746–749.</p>
</details>
<details>
<summary><h3>F. Pelajaran Lintas Target: Dari Jupiter Panas hingga Sub-Neptunus</h3></summary>
<p><strong>Brief:</strong> Menarik pola makro dari era awal JWST mengenai keragaman awan, metalisitas, dan non-ekuilibrium kimia terhadap massa planet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan tren empiris hubungan massa-metalisitas dan implikasinya terhadap teori akresi atmosfer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komparasi lintas target JWST (WASP-39b, WASP-96b, WASP-107b, GJ 1214b, K2-18b) menegaskan bahwa metalisitas atmosfer cenderung meningkat tajam saat massa planet menurun</li>
<li>Hampir semua atmosfer dingin hingga sedang memperlihatkan tanda kimia non-ekuilibrium (quenching CO/CH4 atau fotokimia SO2)</li>
<li>Aerosol (awan silikat, KCl/ZnS, atau kabut hidrokarbon) adalah kenormalan, bukan pengecualian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Relasi empiris Z_atm / Z_☉ ∝ (M_p / M_J)^−α (tren Tata Surya α ≈ 1,0–1,1).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Plot nilai estimasi metalisitas hasil JWST terhadap massa planet pada skala log-log.</li>
<li>Bandingkan tren tersebut terhadap garis pengayaan karbon Jupiter, Saturnus, Uranus, dan Neptunus.</li>
<li>Evaluasi penyimpangan akibat proses migrasi atau erosi inti.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari Jupiter (~3× solar) dan Saturnus (~10× solar) di Tata Surya, JWST menempatkan Saturnus panas WASP-39b di sekitar ~7–10× solar dan sub-Neptunus dingin K2-18b/GJ 1214b di rezim 50–1.000× solar. Latihan 1: Mengapa planet bermassa lebih kecil cenderung mengakresi rasio es padat/gas lebih tinggi? Latihan 2: Mengapa peningkatan metalisitas dapat memperkecil tinggi skala H sehingga justru menyulitkan deteksi spektrum?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada sintesis observasional JWST siklus awal; teori pembentukan cakram detail dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menutup sintesis era JWST Bab 15 sebelum memasuki pencarian biosignature pada Bab 16.</p>
<p><strong>Sumber:</strong> Welbanks et al. (2019), Mass–Metallicity Trends in Transiting Exoplanets from Atmospheric Abundances, ApJL 887:L20.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Biosignature Atmosfer dan Skenario False Positive</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan kerangka kerja ilmiah ketat untuk mengevaluasi gas tanda kehidupan (biosignature) dari sudut pandang termodinamika, spektroskopi, dan mekanisme false positive abiotik tanpa masuk ke biokimia seluler.</p>
<details>
<summary><h3>A. Kriteria Biosignature Gas dan Ketidakseimbangan Termodinamika</h3></summary>
<p><strong>Brief:</strong> Memahami konsep pasangan gas ketidakseimbangan redoks sebagai penanda aktivitas metabolik berskala planet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa keberadaan serentak O2/O3 + CH4 jauh lebih meyakinkan daripada satu gas tunggal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gas biosignature ideal harus diproduksi dalam jumlah besar oleh biosfer, memiliki waktu hidup memadai untuk terakumulasi, memiliki fitur spektral kuat, dan jarang dihasilkan oleh proses abiotik</li>
<li>Pada Bumi modern, koeksistensi O2 (21%) dan CH4 (~1,9 ppm) mewakili ketidakseimbangan termodinamika ekstrem karena keduanya cepat bereaksi membentuk CO2 + H2O</li>
<li>Tanpa fluks pengisian ulang biologis konstan, metana di atmosfer oksigenik Bumi akan lenyap dalam waktu sekitar ~10 tahun</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Energi bebas Gibbs tersedia ΔG [kJ/mol]; waktu hidup atmosfer τ_life = M_gas / F_sink [tahun].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Identifikasi pasangan gas redoks yang saling menghancurkan (O2 + CH4, atau N2O + O2).</li>
<li>Periksa apakah model fotokimia abiotik mampu mempertahankan keduanya pada kelimpahan teramati.</li>
<li>Evaluasi konteks bintang induk (fluks UV dekat vs jauh) yang mengatur laju fotolisis.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada atmosfer Bumi modern, fluks biologis metana sekitar ~550 Tg/tahun menyeimbangkan laju oksidasi oleh radikal OH; tanpa biosfer, waktu hidup CH4 hanya ~9–12 tahun. Latihan 1: Mengapa deteksi CO2 + H2O saja tidak termasuk biosignature? Latihan 2: Mengapa O2 + N2O dianggap sangat selektif sebagai indikator biosfer?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fisiologi fotosintesis oksigenik atau genetika mikroba (domain Bidang 06 Biologi).</p>
<h4>Keterkaitan</h4>
<p>Mendasari kajian fitur spektral O2/O3/CH4 (16B) dan false positive abiotik (16C).</p>
<p><strong>Sumber:</strong> Schwieterman et al. (2018), Exoplanet Biosignatures: A Review of Remotely Detectable Signs of Life, Astrobiology 18:663–708 (doi:10.1089/ast.2017.1729).</p>
</details>
<details>
<summary><h3>B. Fitur Spektral Kunci: O2-A Band, O3, CH4, dan N2O</h3></summary>
<p><strong>Brief:</strong> Memetakan posisi panjang gelombang dan kemudahan deteksi gas biosignature utama pada transmisi vs cahaya pantul.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih pita biosignature yang paling mudah diamati berdasarkan resolusi dan instrumen (JWST, ELT, HWO).</p>
<h4>Poin bahasan</h4>
<ul>
<li>O2 memiliki pita serapan sempit terkenal O2-A pada 0,76 μm (dan pita B di 0,69 μm) yang sangat menonjol di spektrum cahaya pantul tetapi sangat tipis untuk JWST</li>
<li>Ozon (O3) bertindak sebagai proksi peka terhadap O2 berlimpah rendah dan memiliki pita kuat di UV (Hartley 0,25 μm), optik (Chappuis 0,55–0,65 μm), serta inframerah tengah (9,6 μm)</li>
<li>N2O memiliki pita di 7,8 μm dan 17 μm yang sering tumpang tindih sebagian dengan CH4 dan CO2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang gelombang: O2-A 0,76 μm, O3 9,6 μm &amp; 0,25 μm, CH4 1,66/3,3/7,7 μm, N2O 7,8/17 μm; kedalaman transit Bumi-analoga ~10–30 ppm.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa apakah amplitudo sinyal biosignature pada transmisi melampaui batas derau instrumen (pada Bumi-Matahari hanya ~10–20 ppm!).</li>
<li>Gunakan O3 9,6 μm atau pita UV sebagai pelacak sensitif bagi atmosfer mirip Bumi era Proterozoikum (O2 rendah).</li>
<li>Evaluasi kebutuhan waktu integrasi teleskop untuk mencapai deteksi ≥ 5σ.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada spektrum transmisi Bumi-analoga mengelilingi Matahari, tambahan kedalaman transit akibat lapisan ozon atau air hanya ~10–20 ppm—jauh di bawah batas presisi praktis HST/JWST untuk bintang tipe G, sehingga memerlukan bintang katai M atau pencitraan langsung HWO. Latihan 1: Mengapa O3 dapat tetap terdeteksi kuat pada 0,25 μm meskipun konsentrasi O2 hanya 0,1% atmosfer? Latihan 2: Mengapa pita O2-A 0,76 μm sangat menantang bagi spektroskopi darat resolusi rendah?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pengamatan spektral jarak jauh; kimia stratosfer bumi mendetail berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan 16A ke evaluasi jebakan abiotik pada Subbab 16C.</p>
<p><strong>Sumber:</strong> Meadows et al. (2018), Exoplanet Biosignatures: Understanding Oxygen as a Biosignature in the Context of Its Environment, Astrobiology 18:630–662.</p>
</details>
<details>
<summary><h3>C. Mekanisme False Positive Abiotik untuk Oksigen (O2)</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi skenario fisika-kimia non-biologis yang mampu menumpuk O2 dalam jumlah besar pada planet di sekitar bintang katai M.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali indikator spektral (CO, O2–O2, ketiadaan N2) untuk menyingkirkan false positive O2 abiotik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada fase pra-deret utama bintang katai M yang sangat terang, pemanasan berlebih memicu penguapan samudra, fotolisis H2O, dan pelarian hidrogen ke luar angkasa—meninggalkan hingga ratusan bar O2 abiotik</li>
<li>Fotolisis CO2 oleh radiasi FUV kuat tanpa katalis rekombinasi efektif juga dapat menghasilkan penumpukan bersamaan O2 dan CO</li>
<li>Atmosfer sangat miskin gas tak-terkondensasi (N2) dapat menghasilkan penumpukan O2 di troposfer atas karena perangkap dingin uap air lemah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pita dimensi ganda tabrakan O2–O2 (CIA) pada 1,06 μm dan 1,27 μm; rasio CO/O2 sebagai penanda fotolisis CO2.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Cari pita CO di 2,35 μm atau 4,67 μm: keberadaan CO melimpah bersamaan dengan O2 mengindikasikan fotolisis CO2 abiotik.</li>
<li>Periksa pita CIA O2–O2 di 1,06 μm dan 1,27 μm: jika sangat kuat, mengindikasikan atmosfer O2 padat (&gt; 10 bar) sisa pelarian hidrogen.</li>
<li>Uji keberadaan N2 tidak langsung lewat pita CIA N2–N2 di 4,15 μm.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Atmosfer sisa pelarian hidrogen dengan tekanan O2 &gt; 10 bar menghasilkan pita CIA O2–O2 yang sangat menonjol di 1,06 μm dan 1,27 μm (karena absorpsi ∝ P²), jauh lebih kuat daripada atmosfer O2 0,21 bar mirip Bumi. Latihan 1: Mengapa ketiadaan CO bersama adanya O2 justru mendukung asal biologis? Latihan 2: Mengapa planet di sekitar katai M lebih rentan mengalami false positive O2 dibandingkan planet di sekitar bintang tipe G?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada identifikasi false positive melalui tanda spektral; evolusi luminositas pra-deret utama dibahas pada Astrofisika Bintang.</p>
<h4>Keterkaitan</h4>
<p>Memberi kerangka pembuktian kehati-hatian terhadap deteksi masa depan.</p>
<p><strong>Sumber:</strong> Luger &amp; Barnes (2015), Extreme Water Loss and Abiotic O2 Buildup on Planets Throughout the Habitable Zones of M Dwarfs, Astrobiology 15:119–143.</p>
</details>
<details>
<summary><h3>D. False Negative dan False Positive Gas Non-Oksigen (CH4, DMS)</h3></summary>
<p><strong>Brief:</strong> Mengkaji kemungkinan salah tafsir gas organik maupun situasi ketika kehidupan nyata tidak meninggalkan tanda spektral terdeteksi (false negative).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi sumber abiotik metana (serpentinisasi, dampak komet) dan batas konteks deteksi gas eksotis seperti DMS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Metana dapat diproduksi secara abiotik melalui reaksi hidrotermal serpentinisasi, vulkanisme tereduksi, maupun outgassing mantel</li>
<li>Gas yang di Bumi hampir eksklusif biologis seperti dimetil sulfida (DMS) tetap memerlukan kehati-hatian tinggi karena baru-baru ini juga ditemukan secara abiotik pada komet</li>
<li>False negative terjadi ketika biosfer bawah permukaan atau laju produksi rendah tertutup oleh awan tinggi atau laju penghancuran fotokimia ekstrem</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio CH4/CO, signifikansi deteksi gas jejak (wajib ≥ 5σ + konfirmasi independen), daftar cek konteks planet.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pastikan sumber geologis abiotik (vulkanisme, serpentinisasi) telah dimodelkan dan gagal menjelaskan fluks gas terukur.</li>
<li>Periksa apakah molekul eksotis (DMS/PH3) tidak mengalami tumpang tindih dengan fitur CH4 atau sistemik detektor.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada perdebatan K2-18b (Subbab 15D), deteksi ~1% CH4 dapat dihasilkan baik oleh biosfer Hycean maupun proses termokimia murni mini-Neptunus; demikian pula indikasi DMS ~1σ belum lolos uji keberadaan dan juga memiliki potensi jalur non-biologis. Latihan 1: Mengapa klaim biosignature dari fosfin (PH3) di Venus menjadi pelajaran penting mengenai verifikasi reduksi data independen? Latihan 2: Faktor apa yang menyebabkan Bumi era Arkean tetap memiliki biosignature yang berbeda dari Bumi modern?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas asal-usul kimia organik pada meteorit atau komet.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pelajaran K2-18b (Bab 15D) ke standar protokol verifikasi (Subbab 16E).</p>
<p><strong>Sumber:</strong> Meadows et al. (2022), Community Report from the Biosignatures Standards of Evidence Workshop (arXiv:2210.14293).</p>
</details>
<details>
<summary><h3>E. Standar Pembuktian Biosignature (CoLD Scale)</h3></summary>
<p><strong>Brief:</strong> Mengenal skala bertingkat Confidence of Life Detection (CoLD) sebagai protokol komunikasi dan verifikasi ilmiah deteksi tanda kehidupan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menempatkan suatu klaim spektroskopi pada tingkat CoLD 1 hingga 7 secara objektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Level 1–2 mencakup deteksi sinyal nyata bebas artefak instrumen/bintang dan identifikasi molekul yang benar</li>
<li>Level 3–4 menguji apakah lingkungan planet cocok bagi kehidupan dan menyingkirkan seluruh mekanisme produksi abiotik yang diketahui</li>
<li>Level 5–7 menuntut bukti independen multiparameter (misalnya pita kedua, teleskop lain, dan konfirmasi komunitas)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala ordinal CoLD (Level 1 sampai Level 7); standar pelaporan ketidakpastian dan keterbatasan.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Petakan setiap klaim penemuan eksoplanet baru terhadap kriteria CoLD secara berurutan.</li>
<li>Pastikan klaim tidak melompati Level 2 (verifikasi data independen) dan Level 4 (penyingkiran abiotik).</li>
<li>Komunikasikan secara transparan hipotesis alternatif yang masih bertahan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Deteksi CH4 dan CO2 pada K2-18b berada kuat pada Level 1–2 untuk identifikasi molekul karbon, sementara klaim biotik/Hycean belum melampaui Level 3–4 karena alternatif mini-Neptunus masih bertahan kuat. Latihan 1: Mengapa sebuah deteksi gas dengan SNR = 6σ tidak otomatis mencapai CoLD Level 4? Latihan 2: Bukti observasi apa yang dibutuhkan untuk mendorong suatu kandidat dari Level 4 ke Level 5?</p>
<h4>Batas Cakupan</h4>
<p>Hanya sebagai kerangka evaluasi astrofisika; bukan kebijakan manajemen misi antariksa.</p>
<h4>Keterkaitan</h4>
<p>Menutup analisis biosignature Bab 16 sebelum beralih ke metode generasi berikutnya (cahaya pantul) di Bab 17.</p>
<p><strong>Sumber:</strong> Green et al. (2021), Call for a framework for reporting evidence for life beyond Earth, Nature 598:575–579.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Spektroskopi Cahaya Pantul dan Pencitraan Langsung (HWO)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas masa depan karakterisasi Bumi-analoga di sekitar bintang tipe G/K melalui pemisahan foton spasial (direct imaging), kontras 10^-10, serta fitur permukaan seperti red edge dan kilau samudra.</p>
<details>
<summary><h3>A. Geometri Sudut Fase dan Fungsi Kontras Cahaya Pantul</h3></summary>
<p><strong>Brief:</strong> Menurunkan rasio fluks bintang yang dipantulkan oleh planet terhadap sudut fase α sepanjang orbit.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kontras pantulan C(λ, α) dan jarak sudut separasi proyeksi untuk target Bumi-analoga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tidak seperti transit yang hanya menyampling sebagian kecil planet (&lt; 1%), pencitraan langsung dapat mengkarakterisasi seluruh planet dekat Matahari yang tidak transit</li>
<li>Untuk planet seukuran Bumi di 1 AU mengelilingi bintang mirip Matahari, kontras cahaya pantul optik ekstrem rendah, sekitar ~10^-10</li>
<li>Jarak sudut separasi θ = a / d (dalam detik busur jika a dalam AU dan d dalam parsec) harus melampaui sudut kerja dalam (IWA) korongraf</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kontras C(λ, α) = A_g(λ) Φ(α) (R_p / a)²; fungsi fase Lambertian Φ(α) = [sin α + (π − α) cos α] / π; jarak sudut θ [arcsec atau mas].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung jarak sudut maksimum saat kuadratur (α = 90°): θ_max = a [AU] / d [pc].</li>
<li>Evaluasi fungsi fase Lambertian pada kuadratur (Φ(90°) = 1/π ≈ 0,318).</li>
<li>Substitusi A_g(λ) dan (R_p/a)² untuk memperoleh kontras spektral target.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Bumi-analoga pada jarak d = 10 pc (a = 1 AU, R_p = 6.371 km, A_g = 0,30), jarak sudut maksimum θ = 0,10 arcsec = 100 mas, dan kontras kuadratur C = 0,30 × (1/π) × (6.371 / 1,496×10^8)² ≈ 1,73 × 10^-10. Latihan 1: Berapa jarak sudut θ untuk planet zona layak huni di sekitar bintang katai M berjarak 5 pc dengan a = 0,05 AU? Latihan 2: Mengapa planet pada kuadratur paling mudah diamati dibanding fase penuh (α = 0°)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fisika kontras pantulan planet; rekayasa optik cermin aktif dibahas pada Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perbandingan tiga mode di Bab 1B dan membuka konteks misi HWO (Subbab 17D).</p>
<p><strong>Sumber:</strong> Traub &amp; Oppenheimer (2010), Direct Imaging of Exoplanets, Exoplanets (University of Arizona Press), hlm. 111–156.</p>
</details>
<details>
<summary><h3>B. Perbedaan Informasi: Pantulan vs Transmisi pada Planet Terestrial</h3></summary>
<p><strong>Brief:</strong> Membandingkan keunggulan spektroskopi cahaya pantul dalam menembus troposfer bawah, permukaan, dan menghindari batas refraksi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa cahaya pantul ideal untuk mendeteksi uap air permukaan, O2-A, dan tanda permukaan padat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada transmisi, refraksi dan awan troposfer menghalangi pengamatan permukaan Bumi-analoga; sedangkan cahaya pantul menyampling langsung kolom vertikal hingga permukaan</li>
<li>Cahaya pantul tidak terganggu secara berat oleh efek kontaminasi bintik bintang (TLSE) karena planet dipisahkan secara spasial</li>
<li>Fitur reflektansi permukaan seperti penyerapan klorofil/vegetasi (red edge ~0,7 μm) dan kilau spekular laut (ocean glint) hanya dapat diamati lewat cahaya pantul</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Spektrum albedo geometris A_g(λ), rasio polarisasi P_pol(λ), kedalaman fitur permukaan ΔA_g.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan kedalaman pita H2O (0,94 μm) dan O2-A (0,76 μm) pada spektrum pantul Bumi rata-rata.</li>
<li>Periksa apakah awan tinggi menutupi permukaan (mempertinggi A_g di semua λ tetapi melemahkan fitur gas bawah).</li>
<li>Evaluasi variasi kecerahan rotasional sepanjang hari untuk memetakan benua dan samudra.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada spektrum pantul terintegrasi Bumi ('Pale Blue Dot'), pita O2-A di 0,76 μm menyerap ~40–50% kontinum lokal, jauh lebih kontras secara relatif daripada sinyal transmisi ~10 ppm di depan seluruh cakram Matahari. Latihan 1: Bagaimana efek awan berbeda antara spektrum transmisi dan spektrum cahaya pantul? Latihan 2: Mengapa kilau laut (ocean glint) paling kuat diamati pada fase sabit (crescent phase, α &gt; 120°)?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik pemetaan inversi rotasional 2D penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjawab keterbatasan batas refraksi Bab 2D dan TLSE Bab 13.</p>
<p><strong>Sumber:</strong> Robinson et al. (2011), Earth as an Extrasolar Planet: Earth Model Validation Using EPOXI Earth Observations, Astrobiology 11:393–408.</p>
</details>
<details>
<summary><h3>C. Fitur Permukaan dan Polarisasi: Red Edge serta Ocean Glint</h3></summary>
<p><strong>Brief:</strong> Mengenal indikator permukaan non-atmosferik yang memperkuat penilaian kelayakhunian pada pengamatan pencitraan langsung.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mekanisme fisik lompatan reflektansi vegetasi (red edge) dan efek polarisasi hamburan Rayleigh serta glint.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada Bumi, vegetasi fotosintetik menyerap kuat cahaya tampak (&lt; 0,7 μm) tetapi sangat reflektif di inframerah dekat (&gt; 0,75 μm), membentuk lonjakan spektral red edge</li>
<li>Pantulan spekular cahaya bintang oleh permukaan cairan datar (samudra) menghasilkan kilau kuat dan polarisasi linear khas pada sudut fase besar</li>
<li>Spektropolarimetri membantu memisahkan cahaya planet terpolarisasi dari cahaya bintang residu yang nyaris tidak terpolarisasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang gelombang transisi red edge λ_re ≈ 0,70–0,75 μm; derajat polarisasi linear p = √(Q² + U²) / I.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung rasio reflektansi A_g(0,80 μm) / A_g(0,67 μm) sebagai indeks permukaan.</li>
<li>Periksa apakah sinyal kilau laut muncul pada fase sabit dan sesuai prediksi sudut Brewster (~53° untuk air).</li>
<li>Evaluasi potensi false positive mineral (seperti beberapa batuan oksida besi atau sulfur) yang dapat meniru kemiringan merah.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Bumi, kontras vegetasi murni di sekitar 0,72 μm melonjak dari albedo ~0,05 ke ~0,45; setelah dirata-ratakan atas cakram yang tertutup ~50% awan dan ~70% samudra, sinyal red edge global tersisa sekitar beberapa persen (2–5%). Latihan 1: Bagaimana sudut fase memengaruhi rasio polarisasi hamburan Rayleigh murni? Latihan 2: Mengapa planet tanpa awan lebih mudah memperlihatkan red edge daripada planet berawan penuh?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada diagnostik optik reflektansi permukaan; tidak membahas evolusi tumbuhan darat.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi biosignature gas Bab 16 dengan bukti permukaan potensial.</p>
<p><strong>Sumber:</strong> Seager et al. (2005), Vegetation's Red Edge: A Possible Spectroscopic Biosignature of Extraterrestrial Plants, Astrobiology 5:372–390.</p>
</details>
<details>
<summary><h3>D. Misi Masa Depan: Habitable Worlds Observatory (HWO) dan Korongraf</h3></summary>
<p><strong>Brief:</strong> Memahami arsitektur sasaran misi flagship NASA Habitable Worlds Observatory (HWO) untuk mengkarakterisasi ~25 Bumi-analoga.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merinci spesifikasi sains kunci HWO (kontras 10^-10, IWA &lt; 100 mas, cakupan UV–NIR) dan tantangan teknis utamanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>HWO direkomendasikan oleh Astro2020 Decadal Survey sebagai teleskop antariksa optik-UV-NIR berdiameter ~6 meter dengan kontrol muka gelombang aktif dan korongraf presisi tinggi</li>
<li>Target utama adalah mencapai kontras 10^-10 pada jarak sudut &lt; 100 mas dengan spektroskopi resolusi rendah-menengah (R ~ 70–140 di optik-NIR)</li>
<li>Berbagai konsep korongraf (seperti Vector Vortex, Apodized Pupil Lyot, Shaped Pupil) dikaji untuk menekan cahaya difraksi bintang sambil menjaga throughput foton planet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Diameter apertur D ≈ 6 m; batas difraksi λ/D [mas]; Inner Working Angle (IWA) ~ 2–4 λ/D; kontras desain C_req ≤ 10^-10.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung batas difraksi θ_diff = 1,22 λ / D pada λ = 0,5 μm dan λ = 1,0 μm untuk D = 6 m.</li>
<li>Periksa apakah IWA = 3 λ/D masih mampu membuka zona layak huni bintang tipe G pada jarak d = 10–15 pc.</li>
<li>Evaluasi gangguan debu eksosodiak (exozodiacal dust) yang menambah derau latar sekitar planet.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk teleskop D = 6 m pada λ = 0,5 μm, λ/D = 0,5×10^-6 / 6 = 8,33 × 10^-8 rad ≈ 17,2 mas; maka IWA ≈ 3,5 λ/D ≈ 60 mas, cukup rapat untuk memisahkan Bumi-analoga (100 mas) pada bintang berjarak 10 pc! Latihan 1: Berapa besar IWA (dalam mas) pada λ = 1,0 μm untuk D = 6 m? Latihan 2: Mengapa debu eksosodiak yang 10× lebih padat daripada Tata Surya dapat menggandakan waktu integrasi HWO secara drastis?</p>
<h4>Batas Cakupan</h4>
<p>Konsep detail rekayasa cermin segmen dan aktuator deformable mirror dibahas dalam ranah instrumentasi (Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori kontras 17A–17C dengan peta jalan observasi 2030-an–2040-an.</p>
<p><strong>Sumber:</strong> Feinberg et al. (2024), The Habitable Worlds Observatory engineering view: status, plans, and opportunities, Proc. SPIE 13092.</p>
</details>
<details>
<summary><h3>E. Sinergi Darat-Antariksa: Extremely Large Telescope (ELT) dan ANDES</h3></summary>
<p><strong>Brief:</strong> Menjelaskan peran teleskop darat kelas 30–40 meter (ELT, TMT, GMT) dengan gabungan high-contrast imaging dan HRCCS (HDS+HCI).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan target optimal bagi ELT (katai M dekat) dibanding HWO (bintang tipe G/K).</p>
<h4>Poin bahasan</h4>
<ul>
<li>ELT (diameter 39 meter) memiliki daya pengumpul foton raksasa dan resolusi sudut tajam, sangat cocok untuk instrumen spektrograf resolusi tinggi ANDES (R ≈ 100.000)</li>
<li>Penggabungan pemisahan spasial (HCI) dan pemisahan kecepatan Doppler (HDS) mampu menekan cahaya bintang hingga faktor gabungan 10^-8 hingga 10^-9 pada jarak sudut sangat kecil</li>
<li>Untuk planet zona layak huni di sekitar bintang katai M dekat (seperti Proxima Centauri b), ELT diharapkan dapat menguji keberadaan O2-A 0,76 μm dan H2O dalam waktu pengamatan realistis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Diameter D = 39 m (ELT); resolusi R = 100.000; waktu integrasi t_int ∝ D^−4 (pada rezim terbatas difraksi latar).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan batas difraksi ELT pada λ = 0,76 μm (λ/D ≈ 4 mas) terhadap jarak sudut Proxima b (~37 mas).</li>
<li>Evaluasi bagaimana kecepatan radial orbital planet memisahkan pita O2 planet dari pita tellurik O2 Bumi.</li>
<li>Rancang sinergi antara penemuan/massa planet (EPRV) dengan karakterisasi atmosfer ELT.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Proxima Centauri b mengorbit pada a = 0,0485 AU di jarak d = 1,30 pc, memberi jarak sudut θ = 0,0485 / 1,30 ≈ 37,3 mas (~9 λ/D bagi ELT 39 m pada 0,76 μm!). Hal ini membuat Proxima b sangat mudah diselesaikan secara spasial oleh ELT meski tidak transit. Latihan 1: Mengapa HWO lebih unggul dari ELT untuk karakterisasi pita H2O planet berjarak jauh di luar atmosfer Bumi? Latihan 2: Faktor apa yang membatasi observasi bintang tipe G pada HDS+HCI dari permukaan Bumi?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konstruksi cermin primer bersegmen ELT secara mekanis.</p>
<h4>Keterkaitan</h4>
<p>Menutup kelompok pencitraan langsung Bab 17 sebelum sintesis akhir seluruh buku di Bab 18.</p>
<p><strong>Sumber:</strong> Snellen et al. (2015), Combining high-dispersion spectroscopy with high contrast imaging: Probing rocky planets around our nearest neighbors, A&amp;A 576:A59.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Metode dan Batas Cakupan Karakterisasi Atmosfer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur kerja penuh spektroskopi atmosfer dari pemilihan target hingga pelaporan ilmiah, memetakan batas fisik-teknis saat ini, dan menghubungkan Buku 21 dengan buku tetangga dalam rumpun Eksoplanet.</p>
<details>
<summary><h3>A. Alur Kerja Terpadu Karakterisasi Atmosfer Eksoplanet</h3></summary>
<p><strong>Brief:</strong> Menyatukan seluruh mata rantai ilmiah dari pengukuran massa RV hingga inferensi Bayesian dan standar pembuktian.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun rencana riset karakterisasi atmosfer yang lengkap dan terverifikasi untuk satu kandidat planet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap 1: Penapisan target menggunakan TSM/ESM serta verifikasi massa presisi (RV/TTV) agar degenerasi H–g teratasi</li>
<li>Tahap 2: Pemilihan mode/instrumen (JWST NIRISS/NIRSpec/MIRI untuk transmisi/emisi, atau HRCCS darat) dan simulasi SNR pra-pengamatan</li>
<li>Tahap 3: Reduksi TSO multi-pipeline independen, pemodelan limb darkening, koreksi sistematis/GP, dan uji red noise β</li>
<li>Tahap 4: Atmospheric retrieval (free + equilibrium + TLSE) lintas kode dan verifikasi Bayes factor / CoLD</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metrik kesiapan: presisi σ_M/M ≤ 10%, faktor inflasi β ≈ 1,0, ambang signifikansi Δ ln Z ≥ 5.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa setiap gerbang alur kerja secara berurutan sebelum melangkah ke tahap berikutnya.</li>
<li>Dokumentasikan setiap asumsi model (basis data garis, prior, cutoff awan) agar dapat direproduksi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk kandidat sub-Neptunus baru dari TESS dengan TSM = 75, langkah pertama adalah mengamankan pengukuran massa RV dengan galat &lt; 10% (Buku 19) sebelum mengajukan proposal waktu JWST NIRSpec/G395H. Latihan 1: Urutkan prioritas mitigasi risiko untuk target bintang katai M sangat aktif. Latihan 2: Mengapa analisis satu pipeline tunggal tidak memadai untuk klaim molekul baru?</p>
<h4>Batas Cakupan</h4>
<p>Hanya merangkum alur metodologi; tidak menggantikan rincian teknis Bab 1–17.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan seluruh isi Buku 21 menjadi satu prosedur kerja terpadu.</p>
<p><strong>Sumber:</strong> Madhusudhan (2019), Exoplanetary Atmospheres: Key Insights, Challenges, and Prospects, ARA&amp;A 57:617–663.</p>
</details>
<details>
<summary><h3>B. Matriks Pemilihan Metode terhadap Kelas Planet</h3></summary>
<p><strong>Brief:</strong> Menyajikan panduan keputusan komparatif untuk memilih metode spektroskopi terbaik bagi Jupiter panas, sub-Neptunus, dan planet berbatu.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencocokkan kelas planet dan tipe bintang dengan teknik observasi berdaya ungkit tertinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jupiter panas/ultrapanas cocok untuk transmisi JWST, emisi sekunder, kurva fase 3D, dan HRCCS darat karena tinggi skala besar dan sinyal ratusan-ribuan ppm</li>
<li>Sub-Neptunus dingin menuntut cakupan inframerah luas (1–12 μm) untuk menembus kabut fotokimia dan membedakan dunia Hycean dari mini-Neptunus</li>
<li>Planet berbatu zona layak huni katai M paling cepat diuji lewat emisi sekunder 15 μm, sedangkan Bumi-analoga bintang tipe G menuntut cahaya pantul HWO</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kelas radius R_p [R_Earth], skala sinyal tipikal [ppm], instrumen optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Klasifikasikan target berdasarkan R_p, T_eq, dan tipe spektral bintang induk.</li>
<li>Pilih mode observasi utama dan mode pelengkap untuk memecah degenerasi awan/TLSE.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk planet seukuran Bumi (T_eq = 260 K) mengorbit bintang tipe G berjarak 10 pc, transmisi JWST tidak mampu mendeteksi H2O (~15 ppm per transit membutuhkan ratusan transit), sehingga strategi optimal adalah menunggu cahaya pantul HWO (kontras ~1,7×10^-10). Latihan 1: Pilih instrumen dan mode terbaik untuk Jupiter ultrapanas (T_eq = 2.600 K, V = 9,0). Latihan 2: Mengapa sub-Neptunus berawan paling diuntungkan oleh kombinasi transmisi + emisi sekunder?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada keputusan strategis tingkat buku tanpa mengulas alokasi waktu komite observatorium.</p>
<h4>Keterkaitan</h4>
<p>Merangkum sinergi metode Bab 1, Bab 9, Bab 11, Bab 15, dan Bab 17.</p>
<p><strong>Sumber:</strong> Kempton et al. (2018), PASP 130:114401.</p>
</details>
<details>
<summary><h3>C. Lima Batas Fisik dan Teknis Terbesar Saat Ini</h3></summary>
<p><strong>Brief:</strong> Menginventarisasi masalah terbuka utama yang menjadi fokus riset frontier spektroskopi eksoplanet dekade mendatang.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan kendala fundamental dari sisi bintang, awan, laboratorium opasitas, model 3D, dan presisi detektor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kontaminasi bintang (TLSE) pada bintang katai M tetap menjadi penghambat terbesar bagi deteksi atmosfer planet berbatu melalui transmisi</li>
<li>Mikrofisika awan dan kabut fotokimia masih sangat terparameterisasi sehingga menyumbang ketidakpastian terbesar dalam estimasi metalisitas</li>
<li>Ketidaklengkapan daftar garis molekular dan koefisien pelebaran tekanan H2/He pada suhu ekstrem membatasi akurasi retrieval presisi tinggi</li>
<li>Bias model 1D terhadap struktur 3D dan keterbatasan derau sistematis instrumen pada level &lt; 20 ppm menuntut inovasi komputasi serta kalibrasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lantai derau sistematis instrumen σ_sys [ppm], ketidakpastian daftar garis Δν̃ [cm^-1], galat TLSE.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi batas mana yang paling mendominasi ketidakpastian pada target spesifik Anda.</li>
<li>Prioritaskan dukungan riset laboratorium/pemodelan bintang saat lantai derau instrumen telah tercapai.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada pengukuran transmisi TRAPPIST-1 dengan JWST, galat foton sudah sangat kecil (~30–50 ppm), tetapi ketidakpastian pemodelan spektrum bintik bintang (TLSE) mendominasi anggaran galat total hingga beberapa kali lipat lebih besar. Latihan 1: Bagaimana data laboratorium opasitas H2O/CH4 bertekanan tinggi meningkatkan akurasi retrieval JWST? Latihan 2: Mengapa simulasi 3D GCM masih terlalu mahal untuk dijalankan langsung di dalam loop nested sampling?</p>
<h4>Batas Cakupan</h4>
<p>Tidak memprediksi jadwal peluncuran misi yang belum disetujui penuh.</p>
<h4>Keterkaitan</h4>
<p>Memetakan agenda riset lanjutan pasca-JWST setelah menyelesaikan buku ini.</p>
<p><strong>Sumber:</strong> Fortney et al. (2019), The Need for Laboratory Work to Aid in the Understanding of Exoplanet Atmospheres, BAAS 51:146.</p>
</details>
<details>
<summary><h3>D. Keterkaitan dengan Buku Tetangga dalam Rumpun Eksoplanet</h3></summary>
<p><strong>Brief:</strong> Memetakan posisi Buku 21 di antara Buku 17–20 (prasyarat deteksi &amp; dinamika) dan Buku 22–24 (pembentukan, kelayakhunian, &amp; Tata Surya).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menavigasi lintas buku tanpa mengalami pengulangan materi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku 17–19 menyediakan landasan metode transit (R_p, b, i) dan kecepatan radial (M_p, e) yang dibutuhkan untuk menentukan gravitasi permukaan g dan tinggi skala H</li>
<li>Buku 20 membahas demografi populasi planet (lembah radius, gurun Neptunus panas) yang dijelaskan secara fisik oleh kehilangan atmosfer dan kimia Buku 21</li>
<li>Buku 22–24 melanjutkan hasil komposisi kimia Buku 21 (rasio C/O, metalisitas) menuju teori pembentukan cakram, kajian kelayakhunian mendalam, dan perbandingan terhadap Tata Surya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keterkaitan parameter input (M_p, R_p, P, a, e) → output (Z, C/O, P_cloud, T_day).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan parameter orbit dari Buku 18–19 sebagai prior terpercaya dalam pemodelan Buku 21.</li>
<li>Serahkan hasil estimasi C/O dan metalisitas ke kajian evolusi pembentukan pada Buku 22.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ketelitian pengukuran rasio C/O dari spektrum transmisi Buku 21 akan kehilangan nilai interpretatif jika tidak dibandingkan dengan teori garis salju protoplanet pada Buku 17/22 maupun komposisi bintang induk (Buku 01–08). Latihan 1: Parameter apa dari Buku 19 (RV) yang paling kritis dalam mencegah bias massa molekul rata-rata μ pada Buku 21? Latihan 2: Mengapa studi atmosfer Venus dan Titan (Buku 24) berfungsi sebagai kalibrasi kunci bagi model awan/haze eksoplanet?</p>
<h4>Batas Cakupan</h4>
<p>Mencegah duplikasi materi di seluruh rumpun Eksoplanet dan Sistem Planet.</p>
<h4>Keterkaitan</h4>
<p>Menjaga kohesi seri buku dalam cabang Astrofisika, Kosmologi, dan Relativitas.</p>
<p><strong>Sumber:</strong> Perryman (2018), The Exoplanet Handbook (2e), Cambridge University Press.</p>
</details>
<details>
<summary><h3>E. Checklist Verifikasi Klaim Deteksi Atmosfer Sebelum Publikasi</h3></summary>
<p><strong>Brief:</strong> Menyediakan daftar periksa operasional untuk menilai ketangguhan setiap klaim deteksi molekul atau biosignature pada literatur ilmiah.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengaudit sebuah makalah spektroskopi eksoplanet menggunakan tujuh kriteria verifikasi teknis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa apakah reduksi data telah direplikasi minimal oleh dua pipeline independen dengan perlakuan latar dan limb darkening transparan</li>
<li>Verifikasi uji Allan variance untuk memastikan red noise β telah dimasukkan ke dalam galat spektrum</li>
<li>Pastikan kontaminasi bintang (TLSE) dan efek offset antar-instrumen telah diuji secara eksplisit dalam model</li>
<li>Konfirmasi signifikansi statistik berbasis Bayes factor (Δ ln Z ≥ 3–5), bukan hanya visualisasi puncak kurva atau nilai p tunggal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar periksa 7 butir: Multi-pipeline, Red noise β, TLSE, Offset, Free+Eq retrieval, Cross-code, CoLD.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Baca bagian Methods dan Supplementary Information sebelum mempercayai kesimpulan abstrak.</li>
<li>Beri tanda lulus/catatan pada ketujuh kriteria verifikasi.</li>
<li>Tahan klaim bila dua atau lebih kriteria utama tidak diuji atau gagal.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Klaim awal deteksi H2O pada K2-18b tahun 2019 (berdasarkan satu jendela HST 1,1–1,7 μm) gagal pada uji degenerasi pita dengan CH4, yang baru terungkap setelah JWST membuka jendela 1–5 μm. Latihan 1: Audit satu makalah arXiv terbaru tentang transmisi JWST menggunakan daftar periksa tujuh butir di atas. Latihan 2: Kriteria mana yang paling sering menjadi kelemahan dalam klaim awal deteksi atmosfer planet kecil?</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan proses telaah sejawat editorial jurnal akademik.</p>
<h4>Keterkaitan</h4>
<p>Menutup keseluruhan Buku 21 dengan keterampilan berpikir kritis berbasis bukti.</p>
<p><strong>Sumber:</strong> Meadows et al. (2022), Community Report from the Biosignatures Standards of Evidence Workshop (arXiv:2210.14293).</p>
</details>
</details>


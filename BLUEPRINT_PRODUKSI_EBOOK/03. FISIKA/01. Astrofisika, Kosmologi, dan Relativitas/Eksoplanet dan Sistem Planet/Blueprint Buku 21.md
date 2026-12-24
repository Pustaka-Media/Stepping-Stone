<h1>Karakterisasi Atmosfir: Spektroskopi Saat Transit</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas karakterisasi atmosfer eksoplanet melalui spektroskopi saat transit primer (transmisi), okultasi sekunder (emisi termal), kurva fase spektroskopik, spektroskopi resolusi tinggi dengan korelasi silang, pengamatan atmosfer atas (helium 1083 nm dan Lyman-alfa), awan dan kabut (haze), efek kontaminasi bintang (Transit Light Source Effect), reduksi data spektrofotometri, peran JWST, inferensi Bayesian (atmospheric retrieval), degenerasi parameter, biosignature spektroskopik serta false positive, dan pengantar spektroskopi cahaya pantul untuk direct imaging. Buku ini TIDAK membahas perancangan optik maupun perangkat keras spektrograf (milik Buku 13 pada rumpun Astronomi Observasional dan Astrofotografi), geometri deteksi kurva cahaya transit murni (Buku 18), penurunan massa dengan metode kecepatan radial (Buku 19), astrometri/mikrolensing (Buku 20), fisika iklim zona layak huni secara menyeluruh (Buku 22), serta evolusi dan migrasi planet (Buku 23). Seluruh uraian isi menggunakan ejaan baku KBBI "atmosfer" sedangkan judul katalog dipertahankan apa adanya.</p>


<details>
<summary><h2>Bab 1: Peta dan Kedudukan Spektroskopi Atmosfer Eksoplanet</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tiga geometri pengamatan atmosfer planet transit, tonggak sejarah spektroskopi transmisi, kedudukannya terhadap metode lain, konvensi satuan SI, batas cakupan terhadap buku tetangga, serta metrik seleksi target TSM dan ESM.</p>
<details>
<summary><h3>A. Tiga Geometri Pengamatan Atmosfer Planet Transit</h3></summary>
<p><strong>Brief:</strong> Memetakan konfigurasi transit primer, okultasi sekunder, dan kurva fase sebagai tiga jendela komplementer.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan informasi fisik yang dihasilkan oleh transit primer, gerhana sekunder, dan variasi fase orbit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transit primer memindai cincin terminator siang-malam melalui cahaya bintang yang tertransmisi</li>
<li>Gerhana sekunder (okultasi) memisahkan fluks emisi termal sisi siang planet saat planet berada di belakang bintang</li>
<li>Kurva fase merekam perubahan fluks gabungan sepanjang orbit penuh untuk memetakan distribusi suhu longitudinal</li>
<li>Pemilihan konfigurasi pengamatan berdasarkan rasio radius planet-bintang dan suhu kesetimbangan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fluks sistem terukur dinyatakan sebagai F_tot(t, λ) = F_*(λ) + F_p(t, λ) dengan F_* fluks bintang dan F_p fluks planet dalam satuan W m^-2 μm^-1; fase orbit φ = 0 didefinisikan saat transit primer dan φ = 0,5 saat okultasi sekunder.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Spektrum transmisi dihitung dari selisih ternormalisasi: D(λ) = [F_luar(λ) − F_transit(λ)] / F_luar(λ) ≈ [R_p(λ) / R_*]^2.</li>
<li>Kontras emisi pada okultasi sekunder diukur lewat: E(λ) = [F_luar(λ) − F_okultasi(λ)] / F_okultasi(λ) = F_p,siang(λ) / F_*(λ).</li>
<li>Sinyal fase diperoleh dengan mencocokkan F_tot(φ, λ) sebagai deret harmonik kosinus-sinus terhadap φ.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Jupiter panas dengan R_p = 1,2 R_J, R_* = 1,0 R_Sun, maka kedalaman transit sekitar (0,123)^2 ≈ 1,52 × 10^-2, sedangkan kontras emisi inframerah pada 4,5 μm berada pada orde 10^-3. Latihan: Tentukan jenis geometri pengamatan yang paling cocok bila peneliti ingin mengukur suhu sisi malam dan memetakan pergeseran titik panas dari sebuah planet periodik 3 hari.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi uraian pada pengenalan geometri; penurunan rumus transfer radiasi dan kurva fase dibahas berturut-turut di Bab 3, Bab 10, dan Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi seluruh bab buku ini serta terhubung ke geometri deteksi transit pada Buku 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kedalaman transit optik sebagai ukuran langsung suhu atmosfer, padahal transmisi terutama peka terhadap komposisi terminator dan tinggi skala.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617 (arXiv:1904.03190); Seager, S., & Sasselov, D. D. (2000), ApJ, 537, 916-921.</p>
</details>
<details>
<summary><h3>B. Tonggak Sejarah: Dari Natrium HD 209458 b hingga Era JWST</h3></summary>
<p><strong>Brief:</strong> Menelusuri evolusi pengamatan atmosfer eksoplanet dari deteksi pertama HST hingga spektrum inframerah luas JWST.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengurutkan tonggak empiris utama spektroskopi atmosfer eksoplanet beserta instrumen dan terobosannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prediksi teoretis spektrum transmisi raksasa gas oleh Seager & Sasselov (2000)</li>
<li>Deteksi atmosfer eksoplanet pertama pada garis doblet Na I 589,3 nm di HD 209458 b oleh Charbonneau et al. (2002)</li>
<li>Deteksi foton termal langsung melalui okultasi sekunder inframerah (Deming et al. 2005)</li>
<li>Era teleskop luar angkasa JWST: deteksi CO2 dan SO2 fotokimia pada WASP-39 b (2023)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Presisi spektrofotometri dinyatakan dalam bagian per juta (ppm), dengan 1 ppm = 10^-6. Resolusi spektral R = λ / Δλ.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Susun garis waktu kronologis: 2000 (teori transmisi) → 2002 (Na HST/STIS) → 2005 (emisi Spitzer) → 2010 (CO resolusi tinggi VLT/CRIRES) → 2014 (awan GJ 1214 b) → 2023 (CO2 & SO2 JWST).</li>
<li>Bandingkan presisi amplitudo deteksi Na HD 209458 b: selisih kedalaman (2,32 ± 0,57) × 10^-4 (232 ± 57 ppm) terhadap presisi modern JWST puluhan ppm per kanal.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengamatan HST/STIS terhadap HD 209458 b antara 581–638 nm mencapai akurasi fotometrik mendekati 100 mikromagnitudo (~92 ppm). Latihan: Bandingkan peningkatan jumlah molekul terdeteksi ketika rentang panjang gelombang bergeser dari HST/WFC3 (1,1–1,7 μm) ke JWST NIRSpec PRISM (0,6–5,3 μm).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas sejarah penemuan planet pertama 51 Pegasi b secara rinci karena sudah ditangani Buku 17.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan konteks menuju pembahasan detail atom Na di Bab 4, resolusi tinggi di Bab 12, dan JWST di Bab 9.</p>
<p><strong>Sumber:</strong> Charbonneau, D. et al. (2002), ApJ, 568, 377; Deming, D. et al. (2005), Nature, 434, 740-743; JWST ERS Team (2023), Nature, 614, 649-652.</p>
</details>
<details>
<summary><h3>C. Kedudukan Spektroskopi Transmisi dibanding Metode Karakterisasi Lain</h3></summary>
<p><strong>Brief:</strong> Membandingkan keunggulan dan keterbatasan transmisi terhadap emisi termal, resolusi tinggi, dan pencitraan langsung.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih kombinasi metode spektroskopi yang tepat sesuai ukuran, jarak orbit, dan kecerahan bintang induk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transmisi unggul pada planet bergravitasi rendah dengan rasio radius besar terhadap bintang dingin</li>
<li>Emisi termal peka terhadap suhu lapisan dalam dan keberadaan inversi suhu tanpa gangguan kuat awan terminator</li>
<li>Resolusi tinggi berbasis darat menembus hambatan awan pada inti garis molekuler melalui pergeseran Doppler</li>
<li>Pencitraan langsung menarget planet muda berjarak jauh di luar jangkauan geometri transit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio sinyal terhadap derau (SNR) ditentukan oleh rasio amplitudo sinyal atmosfer ΔD terhadap ketidakpastian fotometrik σ_D: SNR = ΔD / σ_D.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi probabilitas transit geometris P_tr ≈ R_* / a untuk menyeleksi populasi planet yang layak bagi transmisi.</li>
<li>Bandingkan wilayah atmosfer yang disampling: transmisi (terminator, tekanan ~10^-4 sampai 10^-2 bar) vs emisi (sisi siang, ~10^-2 sampai 1 bar).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Planet GJ 1214 b memiliki P_tr tinggi namun spektrum transmisinya datar akibat awan pada tekanan mikrobar, sehingga kombinasi emisi mid-IR JWST menjadi krusial. Latihan: Tentukan dua metode yang paling saling melengkapi untuk mengkarakterisasi Jupiter ultra-panas bertemperatur 2.500 K.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur teknis koronagrafi deteksi awal (Buku 20) maupun prinsip kecepatan radial pengukur massa (Buku 19).</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan Bab 10 (emisi), Bab 12 (resolusi tinggi), dan Bab 17 (cahaya pantul).</p>
<p><strong>Sumber:</strong> Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508 (doi:10.1007/978-3-319-55333-7_16); Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>D. Terminologi Inti, Satuan SI, dan Konvensi Penulisan</h3></summary>
<p><strong>Brief:</strong> Menyeragamkan simbol astrofisika, konversi satuan panjang gelombang, tekanan, dan kelimpahan kimia sepanjang buku.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonversi satuan praktis astronomi ke satuan SI dan menafsirkan notasi tekanan-rasio pencampuran secara konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konversi panjang gelombang: Ångström (Å), nanometer (nm), mikrometer (μm), dan bilangan gelombang (cm^-1)</li>
<li>Konversi tekanan atmosfer: bar, milibar (mbar), mikrobar (μbar), dan pascal (Pa) dengan 1 bar = 10^5 Pa</li>
<li>Rasio pencampuran volume (VMR, X_i) dan logaritma basis 10 (log10 X_i)</li>
<li>Standarisasi ejaan baku bahasa Indonesia 'atmosfer' untuk isi teks teknis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tetapan Boltzmann k_B = 1,380649 × 10^-23 J K^-1; satuan massa atom u = 1,660539 × 10^-27 kg; jari-jari Jupiter R_J = 7,1492 × 10^7 m; jari-jari Matahari R_Sun = 6,957 × 10^8 m.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Konversi panjang gelombang ke bilangan gelombang: ν̃ [cm^-1] = 10^4 / λ [μm].</li>
<li>Konversi tekanan: P [Pa] = 10^5 × P [bar], sehingga 1 mbar = 100 Pa dan 10 μbar = 1 Pa.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pita serapan CO2 pada λ = 4,3 μm setara dengan ν̃ = 10^4 / 4,3 ≈ 2.325,6 cm^-1. Sebuah model menemukan log10(X_H2O) = −3,2, berarti VMR uap air sekitar 6,31 × 10^-4 atau 631 ppm. Latihan: Konversi 589,3 nm ke μm dan cm^-1, serta 0,5 mbar ke Pa.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memuat konvensi satuan yang dipakai di karakterisasi atmosfer; analisis galat instrumental diulas pada Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Digunakan di seluruh persamaan kuantitatif dari Bab 2 hingga Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur satuan CGS (cm, erg, dyn cm^-2) dengan satuan SI (m, J, Pa) saat menghitung tinggi skala sehingga hasil meleset beberapa orde besaran.</p>
<p><strong>Sumber:</strong> SI Brochure (BIPM, edisi ke-9) untuk tetapan eksak; Tennyson, J., & Yurchenko, S. N. (2022), Front. Astron. Space Sci., 8, 795040.</p>
</details>
<details>
<summary><h3>E. Peta Batas Cakupan terhadap Buku Tetangga</h3></summary>
<p><strong>Brief:</strong> Menegaskan garis pemisah materi antara Buku 21 dengan rumpun Astronomi Observasional serta buku eksoplanet lainnya.</p>
<h4>Tujuan</h4>
<p>Pembaca mengetahui rujukan tepat ketika membutuhkan pendalaman instrumentasi, deteksi transit, kecepatan radial, atau iklim zona layak huni.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perancangan kisi difraksi, detektor CCD/HgCdTe, dan kalibrasi optik spektrograf berada di Buku 13</li>
<li>Algoritma pencarian transit (BLS) dan konfirmasi kandidat planet berada di Buku 18 dan 24</li>
<li>Pengukuran massa planet dan bias sudut inklinasi berada di Buku 19</li>
<li>Evaluasi habitabilitas jangka panjang, umpan balik iklim es-albedo, dan batas zona layak huni berada di Buku 22</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas cakupan fungsional buku ini didefinisikan pada keluaran produk data: masukan berupa spektrum/deret waktu terkalibrasi, keluaran berupa profil kimia, suhu, aerosol, dan batas deteksi.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan diagram ketergantungan: Buku 18 (R_p/R_*) + Buku 19 (M_p → g) + Buku 13 (spektrograf) → Buku 21 (spektrum & retrieval) → Buku 22 (habitabilitas).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika seorang analis menemui sinyal air pada planet katai-M, Buku 21 memandu uji efek sumber cahaya transit (TLSE) di Bab 7 dan retrieval Bayesian di Bab 14, sedangkan diskusi apakah air tersebut memungkinkan biosfer stabil diteruskan ke Buku 22. Latihan: Kelompokkan tiga topik berikut ke buku yang tepat: desain echelle grating, perhitungan SNR garis CO2, dan evolusi migrasi orbital Jupiter panas.</p>
<h4>Batas Cakupan</h4>
<p>Menyatakan secara tegas batas lintas buku agar tidak terjadi pengulangan pembahasan teori deteksi maupun pembentukan planet.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan navigasi pembaca di seluruh cabang Astrofisika, Kosmologi, dan Relativitas.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Kempton, E. M.-R. et al. (2018), PASP, 130, 114401.</p>
</details>
<details>
<summary><h3>F. Metrik Prioritas Target: TSM dan ESM</h3></summary>
<p><strong>Brief:</strong> Mengkuantifikasi kelayakan pengamatan atmosfer target TESS memakai metrik standar Kempton et al. (2018).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dan menginterpretasikan Transmission Spectroscopy Metric (TSM) serta Emission Spectroscopy Metric (ESM) untuk memilih target pengamatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Motivasi penapisan ratusan kandidat planet agar waktu teleskop mahal terfokus pada target ber-SNR tinggi</li>
<li>Parameter fisis pembentuk TSM: faktor skala, radius planet, suhu kesetimbangan, massa planet, radius bintang, dan magnitudo pita J</li>
<li>Parameter pembentuk ESM: kedalaman gerhana sekunder benda hitam pada 7,5 μm dan magnitudo pita K bintang</li>
<li>Ambang prioritas untuk empat kelompok ukuran planet (terestrial, sub-Neptunus kecil/besar, sub-Jovian)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>TSM = s × [(R_p^3 × T_eq) / (M_p × R_*^2)] × 10^(−0,2 m_J), dengan s faktor skala tanpa dimensi berdasarkan kelas radius (0,190 untuk R_p < 1,5 R_⊕; 1,26 untuk 1,5–2,75 R_⊕; 1,28 untuk 2,75–4,0 R_⊕; 1,15 untuk 4,0–10 R_⊕). ESM = 4,29 × 10^6 × [B_7,5(T_day) / B_7,5(T_eff)] × (R_p / R_*)^2 × 10^(−0,2 m_K).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pastikan R_p dan M_p dalam satuan Bumi (R_⊕, M_⊕), R_* dalam R_Sun, dan T_eq dalam Kelvin.</li>
<li>Gunakan ambang seleksi standar Kempton et al. (2018): TSM > 10 (terestrial), TSM > 90 (sub-Neptunus & sub-Jovian), atau ESM > 7,5 (emisi terestrial).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk planet sub-Neptunus (s = 1,26) dengan R_p = 2,5 R_⊕, M_p = 7,0 M_⊕, T_eq = 600 K, R_* = 0,6 R_Sun, dan m_J = 9,0: TSM = 1,26 × [(15,625 × 600) / (7,0 × 0,36)] × 10^(−1,8) ≈ 1,26 × 3.720,2 × 0,01585 ≈ 74,3 (di bawah ambang 90 namun masih menarik untuk target lanjutan). Latihan: Hitung TSM jika radius bintang turun dari 0,6 ke 0,4 R_Sun dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Metrik TSM mengasumsikan atmosfer bebas awan dan massa diketahui; ketidakpastian estimasi massa dari relasi M–R menambah galat seleksi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan hasil penemuan TESS (Buku 18) dengan perencanaan strategi pengamatan JWST di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan nilai radius planet dalam satuan Jupiter ke rumus TSM tanpa konversi ke satuan Bumi sehingga menghasilkan angka yang keliru ribuan kali lipat.</p>
<p><strong>Sumber:</strong> Kempton, E. M.-R. et al. (2018), PASP, 130, 114401 (doi:10.1088/1538-3873/aadf6f).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Fisika Dasar Spektrum Transmisi dan Tinggi Skala</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan mekanisme fisik mengapa radius tampak planet berubah terhadap panjang gelombang, mulai dari geometri cincin terminator hingga hubungan amplitudo sinyal dengan tinggi skala tekanan dan berat molekul rata-rata.</p>
<details>
<summary><h3>A. Geometri Cincin Terminator dan Radius Tampak Bergantung Panjang Gelombang</h3></summary>
<p><strong>Brief:</strong> Menurunkan kontribusi cincin atmosfer tipis terhadap perubahan luas penampang penghalang cahaya bintang.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan selisih luas bayangan planet terhadap panjang gelombang sebagai fungsi tebal lapisan atmosfer efektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembedaan inti buram planet (R_0) dan cincin atmosfer semitransparan dengan ketebalan Δz(λ)</li>
<li>Pendekatan cincin tipis ketika Δz(λ) ≪ R_p</li>
<li>Alasan bintang kecil (katai-M) memperkuat perubahan relatif kedalaman transit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>R_p(λ) = R_0 + Δz(λ) adalah radius efektif planet pada panjang gelombang λ; luas cakram bintang A_* = π R_*^2 dan luas cincin atmosfer ΔA(λ) = π [R_p(λ)^2 − R_0^2].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung selisih kedalaman transit: ΔD(λ) = [R_p(λ)^2 − R_0^2] / R_*^2 = [2 R_0 Δz(λ) + Δz(λ)^2] / R_*^2.</li>
<li>Terapkan hampiran cincin tipis Δz(λ) ≪ R_0 sehingga ΔD(λ) ≈ 2 R_0 Δz(λ) / R_*^2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika planet beradius R_0 = 1,0 R_J (7,149 × 10^7 m) mengelilingi bintang R_* = 1,0 R_Sun (6,957 × 10^8 m) dan ketebalan atmosfer efektif naik sebesar Δz = 1.500 km, maka ΔD ≈ 2 × (7,149 × 10^7) × (1,5 × 10^6) / (6,957 × 10^8)^2 ≈ 4,43 × 10^-4 (443 ppm). Latihan: Hitung ΔD untuk Δz yang sama bila bintang induknya adalah katai-M beradius 0,25 R_Sun.</p>
<h4>Batas Cakupan</h4>
<p>Mengabaikan pembiasan cahaya (refraksi) atmosfer atas dan ketidaksamaan tinggi antara belahan terminator pagi-sore.</p>
<h4>Keterkaitan</h4>
<p>Mendahului penurunan tinggi skala tekanan pada subbab B dan transfer radiasi geometris pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan faktor 2 pada ΔD ≈ 2 R_0 Δz / R_*^2 akibat kekeliruan menurunkan turunan d(R_p^2)/dR_p = 2 R_p.</p>
<p><strong>Sumber:</strong> Seager, S., & Sasselov, D. D. (2000), ApJ, 537, 916-921; Brown, T. M. (2001), ApJ, 553, 1006.</p>
</details>
<details>
<summary><h3>B. Penurunan Tinggi Skala Tekanan Hidrostatis</h3></summary>
<p><strong>Brief:</strong> Menurunkan parameter skala vertikal atmosfer H dari persamaan kesetimbangan hidrostatis dan hukum gas ideal.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan profil tekanan eksponensial isotermal serta menghitung tinggi skala H untuk berbagai komposisi gas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kesetimbangan gaya gravitasi dan gradien tekanan vertikal</li>
<li>Persamaan keadaan gas ideal dinyatakan dalam berat molekul rata-rata μ</li>
<li>Ketergantungan H terhadap suhu terminator T, gravitasi permukaan g, dan μ</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan hidrostatis dP/dz = −ρ g, hukum gas ideal P = ρ k_B T / (μ m_u), gravitasi g = G M_p / R_p^2, dan tinggi skala H = k_B T / (μ m_u g) dalam meter.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Substitusi ρ = P μ m_u / (k_B T) ke dalam dP/dz = −ρ g sehingga diperoleh dP/P = −dz / H.</li>
<li>Integrasi dengan asumsi T, μ, g konstan menghasilkan profil barometrik P(z) = P_0 exp(−z / H).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jupiter panas bersuhu T = 1.200 K, g = 9,8 m s^-2, dan atmosfer H2/He (μ = 2,3) memiliki H = (1,3806 × 10^-23 × 1.200) / (2,3 × 1,6605 × 10^-27 × 9,8) ≈ 4,43 × 10^5 m (443 km). Latihan: Bandingkan nilai H tersebut dengan atmosfer nitrogen murni (μ = 28) pada suhu dan gravitasi identik.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada atmosfer isotermal non-ionisasi dengan variasi gravitasi terhadap ketinggian yang kecil (z ≪ R_p).</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung untuk menurunkan amplitudo fitur serapan di subbab C dan interpretasi kemiringan Rayleigh di Bab 6.</p>
<p><strong>Sumber:</strong> Lecavelier des Etangs, A. et al. (2008), A&A, 481, L83 (arXiv:0802.3228); Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>C. Amplitudo Sinyal Transmisi dalam Satuan Tinggi Skala</h3></summary>
<p><strong>Brief:</strong> Menghubungkan ukuran fitur spektral dengan kelipatan tinggi skala N_H yang lazim bernilai 1–5.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memperkirakan sinyal maksimum suatu pita serapan molekul dari parameter massa, radius, suhu, dan berat molekul.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rentang khas jumlah tinggi skala efektif N_H untuk fitur molekul kuat pada planet jernih vs berawan</li>
<li>Pengaruh gravitasi rendah (planet 'puffy') dalam memperbesar amplitudo transmisi</li>
<li>Kaitan langsung sinyal ΔD terhadap estimasi SNR pengamatan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ΔD_H ≈ 2 N_H R_p H / R_*^2 = 2 N_H R_p k_B T / (μ m_u g R_*^2), dengan N_H jumlah tinggi skala yang terbentang antara dasar kontinum dan puncak pita serapan.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tentukan satu tinggi skala dalam kedalaman transit: ΔD_1H = 2 R_p H / R_*^2.</li>
<li>Perkirakan amplitudo pita H2O atau CO2 kuat pada atmosfer jernih dengan rentang praktis N_H ≈ 3–5.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bagi WASP-39 b (R_p ≈ 1,27 R_J, g ≈ 4,3 m s^-2, T_eq ≈ 1.120 K, μ ≈ 2,3, R_* ≈ 0,90 R_Sun), tinggi skala H ≈ 9,41 × 10^5 m (941 km), menghasilkan ΔD_1H ≈ 2 × (9,08 × 10^7) × (9,41 × 10^5) / (6,26 × 10^8)^2 ≈ 4,36 × 10^-4 (436 ppm). Fitur 4 tinggi skala mencapai ~1.740 ppm. Latihan: Jika planet memiliki M_p dua kali lebih besar pada radius sama, hitung perubahan ΔD_1H.</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan cepat untuk estimasi orde besaran; tidak menggantikan solusi transfer radiasi numerik berbasis daftar garis molekul.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat perhitungan metrik TSM pada Bab 1F dan mendasari metode penentuan massa MassSpec pada Bab 15C.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan amplitudo fitur serapan tetap sama meskipun terdapat lapisan awan tinggi yang memangkas nilai efektif N_H menjadi di bawah 1.</p>
<p><strong>Sumber:</strong> de Wit, J., & Seager, S. (2013), Science, 342, 1473-1477; Sing, D. K. et al. (2016), Nature, 529, 59-62.</p>
</details>
<details>
<summary><h3>D. Panjang Lintasan Miring (Slant Optical Depth) dan Faktor Fortney</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mengapa geometri pengamatan transit jauh lebih peka terhadap gas jejak daripada pengamatan vertikal.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung faktor penguatan lintasan miring √(2π R_p / H) dan menjelaskan implikasinya terhadap deteksi jejak molekul.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi lintasan cahaya tangensial (chord) menembus atmosfer pada parameter dampak b = R_p</li>
<li>Derivasi hampiran integral Gauss sepanjang sumbu pengamatan s</li>
<li>Perbandingan sensitivitas gas jejak pada transmisi versus geometri nadir (emisi)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman optik tangensial τ_s(b, λ) = ∫_{-∞}^{∞} n(r) σ(λ) ds dengan r = √(b^2 + s^2) dan kerapatan jumlah n(r) = n_0 exp[−(r − R_0)/H].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan ekspansi Taylor r − b ≈ s^2 / (2b) untuk s ≪ b.</li>
<li>Integrasi Gauss menghasilkan faktor penguatan lintasan miring: τ_s(b, λ) ≈ τ_nadir(b, λ) × √(2π b / H).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Jupiter panas dengan R_p = 7,15 × 10^7 m dan H = 4,43 × 10^5 m memiliki faktor penguatan √(2π R_p / H) ≈ √(1.014) ≈ 31,8. Artinya, gas dengan τ_nadir = 0,02 sudah mencapai τ_s ≈ 0,64 pada lintasan transit. Latihan: Hitung faktor penguatan untuk planet mirip Bumi (R_p = 6.371 km, H = 8,5 km).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku bila R_p ≫ H dan refraksi atmosfer dapat diabaikan; pada planet sangat kecil atau atmosfer panas mengembang, suku orde tinggi perlu disertakan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan geometri fisik Bab 2 dengan persamaan transfer radiasi penuh pada Bab 3.</p>
<p><strong>Sumber:</strong> Fortney, J. J. (2005), MNRAS, 364, 649-653; Lecavelier des Etangs, A. et al. (2008), A&A, 481, L83.</p>
</details>
<details>
<summary><h3>E. Efek Berat Molekul Rata-rata pada Atmosfer Primer vs Sekunder</h3></summary>
<p><strong>Brief:</strong> Membedakan ciri spektrum planet kaya hidrogen/helium dari planet atmosfer sekunder kaya H2O, CO2, atau N2.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi seberapa besar perubahan sinyal transmisi ketika komposisi atmosfer beralih dari primer ke sekunder.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komposisi primer H2/He (μ ≈ 2,3 u) pada raksasa gas dan banyak sub-Neptunus</li>
<li>Komposisi sekunder (uap air μ = 18 u, nitrogen μ = 28 u, karbon dioksida μ = 44 u) pada planet berbatu</li>
<li>Konsekuensi praktis rasio μ terhadap kebutuhan waktu pengamatan teleskop (proporsional terhadap μ^2 pada SNR tetap)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Berat molekul rata-rata μ = Σ X_i μ_i, dengan X_i fraksi mol spesies ke-i dan μ_i massa molekul relatif dalam satuan massa atom u.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung rasio tinggi skala dua komposisi: H_1 / H_2 = μ_2 / μ_1.</li>
<li>Untuk SNR berbasis derau foton yang meningkat seperti √t_exp, waktu integrasi yang dibutuhkan untuk mendeteksi satu tinggi skala meningkat sebanding dengan μ^2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada planet sub-Neptunus bersuhu 500 K, atmosfer kaya H2/He (μ = 2,3) memiliki tinggi skala 12,2 kali lebih besar daripada atmosfer kaya N2 (μ = 28). Jika planet H2 membutuhkan 1 transit untuk SNR 5, atmosfer N2 murni akan memerlukan hampir 148 kali lebih banyak waktu (jika semua hal lain sama). Latihan: Hitung μ untuk campuran 50% H2, 40% H2O, dan 10% CO2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas evolusi kimia kehilangan atmosfer primer menjadi sekunder yang menjadi domain Bab 13 dan Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat bagi pembedaan ambiguitas metalitas vs awan di Bab 15B dan studi sub-Neptunus K2-18 b di Bab 9D.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan spektrum datar sub-Neptunus pasti disebabkan oleh atmosfer ber-μ tinggi tanpa mempertimbangkan skenario alternatif awan tinggi pada atmosfer H2/He.</p>
<p><strong>Sumber:</strong> Miller-Ricci, E., Seager, S., & Sasselov, D. (2009), ApJ, 690, 1056-1067.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Transfer Radiasi di Terminator Planet</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model matematis perambatan cahaya bintang menembus terminator planet, sumber data penampang lintang molekul, teknik komputasi opasitas, pelebaran garis spektral, dan penentuan radius referensi tekanan.</p>
<details>
<summary><h3>A. Persamaan Transfer Radiasi untuk Geometri Transmisi</h3></summary>
<p><strong>Brief:</strong> Menghitung transmitansi cahaya bintang murni secara penyerapan tanpa emisi termal internal planet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan luas efektif planet R_p(λ)^2 sebagai integral transmitansi cincin atmosfer konsentris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengabaian suku sumber emisi termal planet karena T_p ≪ T_* pada sebagian besar kasus transit primer</li>
<li>Formulasi Hukum Beer-Lambert sepanjang lintasan paralel parameter dampak b</li>
<li>Integrasi silinder atas seluruh cakram bayangan planet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transmitansi T(b, λ) = exp[−τ_s(b, λ)], dengan luas penghalang efektif A_eff(λ) = π R_0^2 + 2π ∫_{R_0}^{∞} [1 − exp(−τ_s(b, λ))] b db.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bagi atmosfer menjadi kulit-kulit bola konsentris dengan parameter dampak diskret b_j.</li>
<li>Hitung kedalaman optik tangensial τ_s(b_j, λ) dari penjumlahan lintasan Δs_jk × κ(r_k, λ) di setiap lapisan k.</li>
<li>Dapatkan radius efektif spektral R_p(λ) = √[A_eff(λ) / π].</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bila τ_s = 0,56 maka transmitansi e^(−0,56) ≈ 0,57, sehingga 43% fluks bintang pada anulus tersebut diserap. Level τ_s,eq = 0,56 sering dipakai sebagai hampiran radius efektif klasik. Latihan: Hitung persentase serapan untuk τ_s = 0,1, 0,56, dan 3,0.</p>
<h4>Batas Cakupan</h4>
<p>Asumsi simetri bola 1D tanpa hamburan jamak (multiple scattering) yang diarahkan balik ke garis pandang.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mesin hitung inti (forward model) bagi analisis fitur Bab 4–5 dan mesin retrieval Bab 14.</p>
<p><strong>Sumber:</strong> Brown, T. M. (2001), ApJ, 553, 1006; Lecavelier des Etangs, A. et al. (2008), A&A, 481, L83.</p>
</details>
<details>
<summary><h3>B. Penampang Lintang Serapan dan Daftar Garis Molekul ExoMol</h3></summary>
<p><strong>Brief:</strong> Mengenal anatomi data spektroskopi laboratorium dan komputasi kuantum yang dibutuhkan untuk menghitung opasitas.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami peran basis data ExoMol dan HITRAN dalam menentukan kekuatan, posisi, dan ketidakpastian garis spektral.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan pita transisi elektronik (UV–optik), getaran-rotasi (inframerah dekat–menengah), dan rotasi murni (inframerah jauh)</li>
<li>Struktur basis data daftar garis: frekuensi transisi, energi tingkat bawah, faktor degenarasi, dan koefisien Einstein A</li>
<li>Kebutuhan jutaan hingga miliaran transisi pada suhu tinggi (>1.000 K) dibanding data suhu ruang HITRAN</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penampang lintang serapan σ(ν, P, T) dalam cm^2 molekul^-1 atau m^2 molekul^-1; fungsi partisi Q(T) dan konstanta energi tingkat bawah E".</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung intensitas garis pada suhu T dari suhu referensi T_0: S(T) = S(T_0) [Q(T_0)/Q(T)] × exp[−hcE"/k_B (1/T − 1/T_0)] × [1 − exp(−hcν_0/k_B T)] / [1 − exp(−hcν_0/k_B T_0)].</li>
<li>Kalikan intensitas garis S(T) dengan profil garis ternormalisasi Φ(ν − ν_0, P, T).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Daftar garis H2O dan CH4 pada suhu 1.500 K mencakup ratusan juta 'hot bands' yang tidak muncul di HITRAN suhu kamar 296 K, sehingga ketidaklengkapan basis data menyebabkan kegagalan deteksi pada spektroskopi resolusi tinggi. Latihan: Mengapa ketidaktelitian posisi garis sebesar 0,05 cm^-1 merusak fungsi korelasi silang R = 100.000 lebih parah dibanding spektrum R = 100?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fisika mekanika kuantum perhitungan ab initio permukaan energi potensial molekul.</p>
<h4>Keterkaitan</h4>
<p>Menjadi sumber data berbahaya sekaligus penting yang ditinjau kembali pada Bab 12 (HRS) dan Bab 18D (kesenjangan laboratorium).</p>
<h4>Kesalahan umum</h4>
<p>Memakai daftar garis suhu kamar (296 K) untuk memodelkan Jupiter panas bersuhu 1.800 K sehingga pita hot-band hilang seluruhnya.</p>
<p><strong>Sumber:</strong> Tennyson, J., & Yurchenko, S. N. (2022), Front. Astron. Space Sci., 8, 795040 (doi:10.3389/fspas.2021.795040).</p>
</details>
<details>
<summary><h3>C. Pendekatan Garis-demi-Garis (LBL) versus Correlated-k</h3></summary>
<p><strong>Brief:</strong> Membandingkan akurasi dan efisiensi komputasi dua metode utama evaluasi opasitas spektral.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih antara line-by-line (LBL) dan correlated-k sesuai resolusi spektral dan kebutuhan retrieval.</p>
<h4>Poin bahasan</h4>
<ul>
<li>LBL menghitung opasitas pada kisi frekuensi sangat rapat (R ~ 10^6) untuk menangkap tiap garis individual</li>
<li>Correlated-k mengelompokkan distribusi kumulatif opasitas dalam jendela lebar guna mempercepat evaluasi ribuan kali</li>
<li>Asumsi korelasi peringkat opasitas antar-lapisan tekanan/suhu yang menjadi keterbatasan correlated-k</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi distribusi opasitas kumulatif g(k) ∈ [0, 1] dengan transmitansi rata-rata pita ⟨T⟩ = ∫_0^1 exp[−k(g) u] dg, di mana u adalah massa kolom absorber.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Untuk resolusi tinggi (R ≥ 25.000), wajib gunakan LBL agar pergeseran Doppler dan lebar garis tidak terdistorsi.</li>
<li>Untuk retrieval cepat resolusi rendah (R ≤ 3.000, misalnya HST/JWST PRISM), gunakan tabel correlated-k yang telah dihitung terlebih dahulu pada kisi (P, T).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di dalam kode petitRADTRANS, mode correlated-k dengan 1.000 titik spektral menyelesaikan satu spektrum transmisi dalam hitungan milidetik, sementara mode LBL dengan 10^6 titik membutuhkan beberapa detik per evaluasi. Latihan: Tentukan metode opasitas yang tepat untuk memproses data CARMENES R = 80.000 vs JWST NIRSpec PRISM R = 100.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas metode sampling opasitas acak/GPU secara spesifik arsitektur perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung ke pembahasan ekosistem perangkat lunak retrieval di Bab 14D.</p>
<p><strong>Sumber:</strong> Mollière, P. et al. (2019), A&A, 627, A67; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>D. Pelebaran Garis: Doppler, Tekanan, dan Profil Voigt</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mekanisme fisik yang memperlebar garis serapan diskret menjadi sayap kontinum.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan rezim dominasi pelebaran Doppler pada tekanan rendah dan pelebaran Lorentz pada tekanan tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pelebaran termal Doppler menghasilkan inti garis berbentuk Gaussian</li>
<li>Pelebaran tumbukan (tekanan) dengan gas latar H2/He menghasilkan sayap garis Lorentzian yang luas</li>
<li>Konvolusi kedua mekanisme membentuk profil Voigt standar</li>
<li>Fenomena deviasi sub-Lorentzian pada sayap jauh garis alkali dan molekul</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lebar Doppler Δν_D = (ν_0 / c) √(2 k_B T / m); lebar Lorentz γ_L ∝ P × (T_0 / T)^n dengan n bergantung pada jenis tumbukan.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi rasio a = γ_L / Δν_D untuk menilai dominasi profil: bila a ≪ 1 (tekanan rendah, termosfer), inti Gaussian mendominasi.</li>
<li>Pada tekanan 1 mbar–1 bar (troposfer/stratosfer), sayap Lorentzian mendominasi dan menyumbang serapan di luar pusat pita.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk molekul H2O (m = 18 u) pada λ = 1,4 μm (ν_0 ≈ 7.143 cm^-1) dan T = 1.000 K, lebar Doppler Δν_D ≈ 0,023 cm^-1. Pada tekanan 1 bar, lebar Lorentz bisa mendekati 0,1 cm^-1 sehingga sayap Lorentzian jauh lebih lebar dari inti termal. Latihan: Mengapa sayap garis Na I 589 nm bisa meluas hingga puluhan nanometer pada atmosfer Jupiter panas yang jernih?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fisika profil garis standar; efek non-LTE pada atmosfer sangat tipis dibahas di Bab 4D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kunci interpretasi sayap tekanan Na/K di Bab 4A–B dan garis resolusi tinggi di Bab 12.</p>
<p><strong>Sumber:</strong> Fortney, J. J. et al. (2003), ApJ, 589, 615 (arXiv:astro-ph/0208263); Tennyson, J., & Yurchenko, S. N. (2022), Front. Astron. Space Sci., 8, 795040.</p>
</details>
<details>
<summary><h3>E. Ketinggian Referensi R_0(P_0) dan Kedalaman Optik Ekuivalen</h3></summary>
<p><strong>Brief:</strong> Menyelesaikan normalisasi pasangan (R_0, P_0) dalam pemetaan radius optik planet ke koordinat tekanan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa R_0 dan P_0 tidak dapat ditentukan secara independen tanpa asumsi referensi yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tidak adanya permukaan padat pada raksasa gas mengharuskan penetapan level tekanan referensi (misalnya P_0 = 10 bar atau 1 mbar)</li>
<li>Sensitivitas kedalaman optik ekuivalen τ_eq ≈ 0,56 dalam hubungan analitik Lecavelier des Etangs</li>
<li>Implikasi pergeseran P_0 terhadap nilai radius efektif dan gravitasi permukaan g</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>τ_s(z_eq) = τ_eq ≈ 0,56; perubahan tekanan referensi dari P_0 ke P'_0 menggeser ketinggian sebesar Δz = H ln(P_0 / P'_0).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tetapkan nilai tetap R_0 lalu bebaskan P_0 dalam retrieval (atau sebaliknya, tetap P_0 dan bebaskan R_0).</li>
<li>Pastikan kelimpahan spesies yang diambil tidak tergeser akibat korelasi (degenerasi) dengan pasangan (R_0, P_0).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menggeser tekanan referensi P_0 dari 1 bar ke 10 bar pada atmosfer ber-H = 440 km menambah kedalaman kolom sebesar ln(10) ≈ 2,30 tinggi skala, yaitu sekitar 1.013 km perbedaan radius. Latihan: Jika dua penelitian melaporkan radius transit WASP-39 b yang berbeda 0,02 R_J, faktor konvensi apa yang harus diperiksa terlebih dahulu?</p>
<h4>Batas Cakupan</h4>
<p>Pendalaman statistik tentang degenerasi (R_0, P_0, P_cloud) diselesaikan secara penuh di Bab 15A.</p>
<h4>Keterkaitan</h4>
<p>Mengakhiri fondasi transfer radiasi Bab 3 dan membuka jalan menuju fitur atomik di Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan R_0 dan P_0 sekaligus menjadi parameter bebas pada retrieval tanpa kendala prior, sehingga rantai MCMC gagal konvergen karena degenerasi sempurna.</p>
<p><strong>Sumber:</strong> Lecavelier des Etangs, A. et al. (2008), A&A, 481, L83; Benneke, B., & Seager, S. (2012), ApJ, 753, 100-121.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Fitur Serapan Atom dan Alkali pada Spektrum Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tanda spektroskopi atom netral dan ion di rentang optik serta ultraviolet dekat, khususnya doblet natrium Na I 589 nm, kalium K I 767/770 nm, efek ionisasi non-LTE, dan penekanan garis oleh kondensat.</p>
<details>
<summary><h3>A. Doblet Resonansi Natrium (Na I, 589 nm) dan Kasus HD 209458 b</h3></summary>
<p><strong>Brief:</strong> Membedah pengamatan historis doblet Na I D1/D2 pada 589,0 dan 589,6 nm sebagai deteksi atmosfer eksoplanet perdana.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan struktur halus doblet Na I dan menafsirkan selisih kedalaman transit di dalam versus di luar pita.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transisi elektronik 3s → 3p natrium netral menghasilkan D2 (588,995 nm) dan D1 (589,592 nm)</li>
<li>Strategi fotometri pita sempit-menengah HST/STIS oleh Charbonneau et al. (2002)</li>
<li>Diskrepansi antara prediksi model bebas awan (470 ppm) dan pengamatan aktual (232 ± 57 ppm)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selisih kedalaman pita ΔD_Na = D(588,7–589,9 nm) − ½ [D(pita biru) + D(pita merah)].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan lebar pita pengamatan: pita sempit (1,2 nm) peka terhadap inti garis termosfer, sedangkan pita lebar (10 nm) peka terhadap sayap tekanan.</li>
<li>Kurangkan kontribusi penggelapan tepi bintang menggunakan referensi pita kontinum berdekatan agar tidak timbul bias positif palsu.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Model jernih awal memprediksi ΔD_Na = 4,7 × 10^-4 pada HD 209458 b, sedangkan pengukuran HST/STIS mendapati (2,32 ± 0,57) × 10^-4 (sekitar setengahnya). Pengukuran lebih lanjut oleh Fortney et al. (2003) menunjukkan selisih itu mencerminkan keberadaan awan silikat/besi atau penipisan natrium. Latihan: Mengapa pengukuran Na pita sempit dari darat sangat peka terhadap derau garis natrium telurik dan lampu kota?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas metode deteksi transit dasar HST yang menjadi topik Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Merupakan penerapan langsung persamaan transfer radiasi Bab 3 untuk transisi atomik.</p>
<p><strong>Sumber:</strong> Charbonneau, D. et al. (2002), ApJ, 568, 377; Fortney, J. J. et al. (2003), ApJ, 589, 615 (arXiv:astro-ph/0208263).</p>
</details>
<details>
<summary><h3>B. Garis Resonansi Kalium (K I, 767/770 nm) dan Sayap Tekanan</h3></summary>
<p><strong>Brief:</strong> Menganalisis tanda serapan kalium netral sebagai pelengkap diagnostik alkali pada rentang optik-merah.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan amplitudo dan profil sayap garis K I terhadap Na I dalam mendiagnosis kejernihan atmosfer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Doblet kalium 4s → 4p pada 766,5 nm (D2) dan 769,9 nm (D1)</li>
<li>Potensi kontaminasi kuat pita oksigen telurik A-band (760–766 nm) pada observasi berbasis darat</li>
<li>Rasio Na/K sebagai indikator kondensasi alkali dan suhu lapisan 1–10 mbar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lebar ekuivalen pita EW = ∫ [1 − T(λ)] dλ dan batas deteksi rasio kelimpahan [Na/K] relatif terhadap kelimpahan Matahari.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa keberadaan sayap tekanan luas di sekitar 767 nm; kemunculan sayap lebar mengindikasikan atmosfer relatif bebas awan hingga tekanan ~10 mbar.</li>
<li>Untuk data darat, hindari atau modelkan pita O2 A-band sebelum mengintegrasikan fluks pita kalium.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada WASP-31 b, deteksi kalium kuat bersamaan dengan kabut Rayleigh menunjukkan komposisi aerosol selektif dan rasio Na/K sub-surya. Latihan: Mengapa satelit HST/JWST tidak terkena gangguan pita O2 A-band saat mengamati kalium?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perangkat koreksi atmosfer bumi (telluric software) secara teknis perangkat lunak; prosedur reduksi dibahas di Bab 8 dan 12.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan Na I pada subbab A dan membuka kontinum atmosfer jernih-berawan Bab 6C.</p>
<p><strong>Sumber:</strong> Sing, D. K. et al. (2016), Nature, 529, 59-62 (doi:10.1038/nature16068).</p>
</details>
<details>
<summary><h3>C. Gas Ion dan Transisi Logam pada Jupiter Ultra-Panas</h3></summary>
<p><strong>Brief:</strong> Memetakan keragaman garis atom berat (Fe I, Fe II, Ti I, Mg I, Ca II) pada planet bersuhu sisi siang >2.000 K.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa molekul seperti H2O terdisosiasi termal sementara logam netral/ion mendominasi spektrum optik Jupiter ultra-panas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Disosiasi termal hidrogen dan uap air pada T > 2.200 K memunculkan kontinum opasitas H-minus</li>
<li>Kaya transisi Fe I, Fe II, dan Ca II pada spektrum transmisi optik resolusi tinggi (misalnya WASP-121 b)</li>
<li>Perbedaan kelimpahan logam refraktori antara sisi siang panas dan terminator fajar lebih dingin akibat kondensasi dingin (cold trap)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fraksi ionisasi Saha n_{i+1} n_e / n_i = (2 Q_{i+1}/Q_i) (2π m_e k_B T / h^2)^{3/2} exp(−χ_i / k_B T), dengan χ_i energi ionisasi.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi suhu kondensasi (T_cond) besi (~1.500–1.800 K pada 1 mbar) terhadap profil P–T terminator untuk memprediksi keberadaan uap Fe.</li>
<li>Gunakan templat Fe I dan Fe II terpisah dalam korelasi silang untuk melacak gradasi suhu vertikal.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Jupiter ultra-panas bersuhu >2.400 K, besi berada dalam fase uap atomik di sisi siang dan terminator senja, tetapi dapat mengembun di sisi malam sehingga menciptakan asimetri fajar-senja. Latihan: Gunakan persamaan Saha secara kualitatif untuk menjelaskan mengapa Fe II lebih mudah terdeteksi pada tekanan lebih rendah (10^-5 bar) dibanding 1 bar pada suhu konstan.</p>
<h4>Batas Cakupan</h4>
<p>Pendalaman sirkulasi 3D dan perbedaan terminator fajar-senja dilanjutkan pada Bab 11C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan spektroskopi atom optik dengan teknik korelasi silang resolusi tinggi di Bab 12.</p>
<p><strong>Sumber:</strong> Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>D. Efek Ionisasi UV dan Non-LTE pada Tekanan Sub-Milibar</h3></summary>
<p><strong>Brief:</strong> Menjelaskan kapan asumsi kesetimbangan termodinamika lokal (LTE) runtuh pada inti garis atomik atmosfer atas.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali tekanan batas tempat foton UV bintang mengionisasi alkali dan mendominasi populasi tingkat energi atom.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ketidakcukupan laju tumbukan dibandingkan laju radiasi spontan dan fotoionisasi pada P < 0,5 mbar</li>
<li>Pemisahan dampak ionisasi alkali terhadap kedalaman garis Na I dari dampak penghalangan awan</li>
<li>Implikasi pemanasan termosfer terhadap pelebaran inti garis Na D</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju ionisasi foto Γ_ion = ∫ (F_UV(λ) / hν) σ_ion(λ) dλ; syarat LTE terpenuhi bila laju tumbukan C_ij ≫ koefisien radiasi Einstein A_ij.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan kedalaman pita Na sebelum dan sesudah penyertaan lapisan ionisasi UV pada P ≲ 0,5 mbar.</li>
<li>Periksa apakah model non-LTE diperlukan jika pengamatan beresolusi tinggi memindai inti garis sempit (Δλ < 0,1 nm).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada analisis HD 209458 b oleh Fortney et al. (2003), menaikkan batas ionisasi Na tanpa awan hanya menurunkan kedalaman Na menjadi 2,87 × 10^-4 (masih lebih dalam dari pengamatan 2,32 × 10^-4), membuktikan ionisasi hanyalah efek sekunder. Latihan: Mengapa densitas elektron yang rendah pada 1 μbar memperbesar penyimpangan populasi dari distribusi Boltzmann?</p>
<h4>Batas Cakupan</h4>
<p>Rincian mekanisme fotoevaporasi dan kehilangan massa hidrogen/helium dibahas terpisah pada Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Mengoreksi asumsi LTE yang dipakai pada Bab 3D untuk lapisan atmosfer teratas.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seluruh pelemahan garis Na D pada 589 nm disebabkan oleh fotoionisasi UV tanpa menguji skenario awan silikat di ketinggian mbar.</p>
<p><strong>Sumber:</strong> Fortney, J. J. et al. (2003), ApJ, 589, 615 (arXiv:astro-ph/0208263).</p>
</details>
<details>
<summary><h3>E. Penekanan Kedalaman Garis Na oleh Kondensat dan Awan</h3></summary>
<p><strong>Brief:</strong> Menganalisis interaksi antara profil P–T terminator, kurva kondensasi, dan amplitudo garis alkali.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan garis Na yang lemah akibat awan tinggi versus akibat deplesi kimia unsur natrium.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi raksasa gas Kelas V (Sudarsky) di mana awan silikat dan besi terbentuk pada tekanan mbar</li>
<li>Sayap garis Na menyusut drastis lebih cepat dibanding inti garis saat dek awan dinaikkan</li>
<li>Mengukur tinggi awan dengan membandingkan amplitudo inti sempit Na terhadap sayap lebar dan pita H2O</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perbandingan kedalaman ΔD_inti / ΔD_sayap; dek awan buram pada tekanan P_cloud memotong radius tampak minimum R_p(λ) ≥ R(P_cloud).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Plot profil P–T terminator bersama kurva kondensasi MgSiO3, Fe, dan Na2S.</li>
<li>Jika inti Na tetap tampak tajam tetapi sayap menghilang, identifikasi keberadaan dek awan pada P ≈ 1–10 mbar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada HD 209458 b, Fortney et al. (2003) mendapati suhu 1.280 K pada 1 mbar dan 950 K pada 10 μbar sehingga kondensat silikat dapat menekan kedalaman pita Na tanpa menghilangkan inti atomik sepenuhnya. Latihan: Buat skenario profil P–T yang menghasilkan sayap Na lebar sekaligus pita H2O yang dalam.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interaksi kondensat dengan garis alkali; kajian lengkap hamburan Rayleigh dan kontinum aerosol disajikan di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan fitur atomik Bab 4 langsung ke teori awan dan kabut di Bab 6.</p>
<p><strong>Sumber:</strong> Fortney, J. J. et al. (2003), ApJ, 589, 615; Sing, D. K. et al. (2016), Nature, 529, 59-62.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Fitur Serapan Molekul Inframerah Dekat dan Menengah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan molekul penanda utama dalam spektrum transmisi inframerah (0,8–12 μm), meliputi uap air, karbon dioksida, metana, karbon monoksida, belerang dioksida fotokimia, dan spesies jejak minor.</p>
<details>
<summary><h3>A. Pita Uap Air (H2O) sebagai Penanda Opasitas Utama</h3></summary>
<p><strong>Brief:</strong> Menjelaskan peran dominan pita vibrasi-rotasi H2O dalam membentuk spektrum transmisi inframerah dekat.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali lokasi panjang gelombang pita utama H2O (0,94; 1,15; 1,4; 1,9; dan 2,7 μm) serta menafsirkan rasio amplitudo terhadap tinggi skala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur pita harmonik dan kombinasi getaran O–H pada 1,1–1,7 μm (jendela HST/WFC3)</li>
<li>Pita dasar kuat di 2,7 μm dan 6,3 μm yang dijangkau JWST NIRSpec serta MIRI</li>
<li>Penggunaan indeks kekuatan H2O untuk menguji keberadaan awan vs kelimpahan oksigen rendah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio fitur air A_H2O = (D_1,4μm − D_1,25μm) / ΔD_1H, membandingkan tinggi puncak pita air terhadap kontinum jernih.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Identifikasi apakah puncak pada 1,4 μm diikuti oleh pita penguat di 1,9 μm dan 2,7 μm untuk memastikan sinyal memang H2O, bukan kesalahan kalibrasi.</li>
<li>Bandingkan nilai A_H2O observasi terhadap prediksi model bebas awan berkomposisi surya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Survei 10 Jupiter panas oleh Sing et al. (2016) membuktikan amplitudo pita H2O 1,4 μm berkorelasi kuat dengan indeks ΔZ_{UB-LM}, menolak deplesi air primordial sebagai penyebab tunggal sinyal lemah pada signifikansi 5,9σ. Latihan: Mengapa jendela 1,1–1,7 μm saja sering gagal membedakan H2O konsentrasi rendah dari atmosfer berawan?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas metode pencarian tanda air sebagai syarat habitabilitas permukaan (milik Buku 22).</p>
<h4>Keterkaitan</h4>
<p>Menjadi titik tolak untuk mempelajari spesies karbon di subbab B–C dan evaluasi awan di Bab 6C.</p>
<p><strong>Sumber:</strong> Sing, D. K. et al. (2016), Nature, 529, 59-62 (doi:10.1038/nature16068); Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>B. Karbon Dioksida (CO2) pada 4,3 μm dan Tonggak WASP-39 b</h3></summary>
<p><strong>Brief:</strong> Menganalisis pita serapan CO2 pada 4,3 μm sebagai indikator tajam metalitas atmosfer eksoplanet.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan kepekaan super-linear kelimpahan CO2 terhadap metalitas [M/H] dan memaparkan hasil deteksi perdana JWST pada WASP-39 b.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mode regangan asimetris ν_3 molekul linear CO2 pada λ = 4,3 μm</li>
<li>Ketergantungan kimia kesetimbangan CO2 terhadap metalitas mendekati skala kuadratik (X_CO2 ∝ [M/H]^2)</li>
<li>Deteksi perdana CO2 pada WASP-39 b dengan JWST NIRSpec PRISM pada signifikansi tinggi (26σ)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metalitas atmosfer log10(Z / Z_Sun) dan rasio kelimpahan karbon-terhadap-oksigen C/O = n_C / n_O.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ukur kedalaman pita 4,3 μm di atas kontinum 3,5–4,0 μm dan 4,6–5,0 μm.</li>
<li>Pasangkan kendala pita CO2 4,3 μm dengan H2O 2,7 μm dan CO 4,7 μm untuk mempersempit [M/H] serta C/O.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengamatan JWST Early Release Science terhadap WASP-39 b (T_eq ≈ 1.120 K) mengungkap fitur CO2 raksasa pada 4,3 μm yang sesuai dengan metalitas ~10× Matahari. Latihan: Jika metalitas suatu atmosfer H2/He meningkat 3 kali lipat pada suhu dan tekanan tetap, perkirakan faktor peningkatan X_CO2 secara hampiran.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fisika pita spektral; rincian konfigurasi instrumen JWST disajikan di Bab 9A–C.</p>
<h4>Keterkaitan</h4>
<p>Meneruskan pembahasan H2O (subbab A) ke kimia karbon dan fotokimia sulfur pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan kedalaman pita CO2 4,3 μm secara terpisah dari CO 4,7 μm padahal sayap kedua pita saling bersinggungan di atas 4,5 μm.</p>
<p><strong>Sumber:</strong> JWST Transiting Exoplanet Community ERS Team (2023), Nature, 614, 649-652; Rustamkulov, Z. et al. (2023), Nature, 614, 659-663.</p>
</details>
<details>
<summary><h3>C. Metana (CH4) dan Karbon Monoksida (CO) sebagai Kunci Kimia Karbon</h3></summary>
<p><strong>Brief:</strong> Memetakan transisi dominasi karbon antara CH4 pada suhu rendah dan CO pada suhu tinggi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan batas suhu-tekanan kesetimbangan reaksi CO ↔ CH4 dan mengidentifikasi pita diagnostik keduanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pita kuat CH4 pada 1,66; 2,3; 3,3; dan 7,7 μm serta pita CO pada 2,35 dan 4,7 μm</li>
<li>Reaksi kesetimbangan termokimia CH4 + H2O ⇌ CO + 3 H2</li>
<li>Efek quenching vertikal ketika waktu pencampuran lebih cepat daripada waktu reaksi kimia</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstanta kesetimbangan K_eq(T) = (X_CO X_H2^3) / (X_CH4 X_H2O); level quench P_q ditentukan saat τ_mix = τ_chem.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Identifikasi apakah rasio CH4/CO yang teramati lebih rendah daripada prediksi kesetimbangan (indikasi pencampuran vertikal kuat atau suhu dalam lebih panas).</li>
<li>Gunakan pita 3,3 μm untuk memisahkan CH4 dari H2O yang sama-sama menyerap kuat di dekat 1,4 dan 2,3 μm.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada T = 1.000 K dan P = 1 bar, kesetimbangan termokimia menempatkan karbon lebih dominan dalam CO pada tekanan rendah (1 mbar) dan dalam CH4 pada tekanan tinggi (10 bar). Pencampuran vertikal dapat mengangkut CH4 dari bawah atau CO dari atas hingga tampak di spektrum transmisi. Latihan: Mengapa deteksi CO sekaligus CH4 di K2-18 b atau sub-Neptunus dingin menjadi uji penting teori quenching?</p>
<h4>Batas Cakupan</h4>
<p>Pendalaman pemodelan kimia disequilibrium 1D/3D secara komputasional di luar ruang lingkup buku ini.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung ke studi K2-18 b di Bab 9D dan pasangan biosignature CH4 di Bab 16A.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Alderson, L. et al. (2023), Nature, 614, 664-669.</p>
</details>
<details>
<summary><h3>D. Spesies Fotokimia Belerang Dioksida (SO2) pada 4,05 dan 7,7–8,5 μm</h3></summary>
<p><strong>Brief:</strong> Membahas penemuan SO2 sebagai bukti empiris langsung terjadinya fotokimia aktif di atmosfer eksoplanet panas.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa kesetimbangan termokimia tidak mampu menghasilkan SO2 dalam jumlah teramati dan bagaimana jalur fotolisis membentuknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelimpahan SO2 termokimia (<1 ppb) vs hasil produksi fotokimia dari H2O dan H2S (1–10 ppm)</li>
<li>Jalur reaksi oksidasi belerang oleh radikal OH hasil fotolisis H2O oleh fluks UV bintang</li>
<li>Deteksi fitur SO2 pada 4,05 μm (NIRSpec) serta fitur lebar 7,7 dan 8,5 μm (MIRI/LRS) di WASP-39 b</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio pencampuran SO2 dalam ppm (10^-6) atau ppb (10^-9); kedalaman fluks UV bintang F_UV(100–200 nm).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan VMR SO2 hasil retrieval terhadap keluaran kisi model termokimia bebas fotokimia.</li>
<li>Gunakan kelimpahan SO2 fotokimia bersama CO2 untuk memperketat estimasi metalitas atmosfer (pada WASP-39 b terukur ~7,1–8,0× surya dari data MIRI).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada WASP-39 b (~1.100 K), model kesetimbangan termokimia hanya memprediksi SO2 < 1 ppb, tetapi JWST mendeteksi fitur serapan jelas pada 4,05 μm serta 7,7 dan 8,5 μm yang sesuai dengan 1–10 ppm SO2 hasil fotokimia. Latihan: Sebutkan dua parameter bintang induk yang sangat memengaruhi laju pembentukan SO2 pada planet bersuhu sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas kimia sulfur planet berbatu gunung berapi secara geologis.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan keberhasilan sinergi JWST NIRSpec dan MIRI yang dibahas menyeluruh di Bab 9C.</p>
<p><strong>Sumber:</strong> Tsai, S.-M. et al. (2023), Nature, 617, 483-487; arXiv:2407.07965 (2024), Sulphur dioxide in the mid-infrared transmission spectrum of WASP-39b.</p>
</details>
<details>
<summary><h3>E. Jejak Molekul Minor (HCN, NH3, H2S) dan Tumpang Tindih Pita</h3></summary>
<p><strong>Brief:</strong> Menilai batas deteksi spesies minor yang sering tersembunyi di bawah pita H2O, CH4, dan CO2.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi apakah bukti suatu molekul minor bersifat unik atau hasil tumpang tindih opasitas pita.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lokasi pita utama NH3 (10,5 μm), HCN (3,0 dan 14 μm), dan H2S (3,8 μm)</li>
<li>Risiko degenerasi pita H2S/CO2/SO2 di rentang 3,8–4,2 μm pada resolusi rendah</li>
<li>Keunggulan resolusi tinggi (R ≥ 25.000) dan cakupan inframerah menengah (MIRI) untuk memisahkan garis minor</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Statistik perbedaan bukti Bayesian Δ ln Z = ln Z(model dengan spesies i) − ln Z(model tanpa spesies i).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Jalankan retrieval uji 'leave-one-out': buang satu molekul minor dan amati perubahan χ^2 dan Δ ln Z.</li>
<li>Periksa matriks korelasi posterior antara VMR molekul minor dengan spesies mayor (H2O, CH4, CO2).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: HCN memiliki pita di sekitar 3,0 μm yang bertumpang tindih kuat dengan sayap H2O 2,7 μm, sehingga klaim deteksi HCN pada R = 100 menuntut kehati-hatian tinggi kecuali pita unik 14 μm atau garis resolusi tinggi turut terukur. Latihan: Tentukan instrumen dan rentang panjang gelombang optimal untuk mengonfirmasi NH3 secara bebas tumpang tindih.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas klaim biosignature molekul organik kompleks seperti DMS secara biologis (dibahas secara kehati-hatian spektral di Bab 16D).</p>
<h4>Keterkaitan</h4>
<p>Membuka kebutuhan pengujian statistik retrieval Bayesian di Bab 14E.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim deteksi spesies jejak minor hanya berdasarkan peningkatan Δχ^2 kecil tanpa melakukan uji perbandingan bukti Bayesian leave-one-out.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Tennyson, J., & Yurchenko, S. N. (2022), Front. Astron. Space Sci., 8, 795040.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Hamburan Rayleigh, Awan, dan Kabut (Haze)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peran partikel aerosol sebagai faktor dominan peredam fitur molekuler dalam spektrum transmisi, mencakup kemiringan hamburan Rayleigh, dek awan abu-abu, kontinum atmosfer, dan kurva kondensasi.</p>
<details>
<summary><h3>A. Kemiringan Hamburan Rayleigh dan Estimasi Suhu Terminator</h3></summary>
<p><strong>Brief:</strong> Menurunkan gradien spektral optik akibat hamburan partikel kecil dibandingkan panjang gelombang cahaya.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung kemiringan dR_p / d(ln λ) dan menaksir suhu terminator atmosfer untuk indeks hamburan tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penampang lintang hamburan Rayleigh σ(λ) = σ_0 (λ / λ_0)^α dengan α = −4</li>
<li>Hubungan linear antara radius tampak planet R_p(λ) dan logaritma panjang gelombang ln λ</li>
<li>Pemanfaatan kemiringan 'super-Rayleigh' (|α| > 4) sebagai penanda gradien aerosol atau kontaminasi bintik bintang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kemiringan spektral dR_p / d(ln λ) = α H = α k_B T / (μ m_u g), sehingga T = (μ m_u g / (α k_B)) × [dR_p / d(ln λ)].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ubah sumbu panjang gelombang ke ln λ dan cocokkan regresi linear terhadap R_p(λ) di pita optik-UV (0,3–1,0 μm).</li>
<li>Konversi kemiringan menjadi suhu T dengan mengasumsikan α = −4 dan nilai μ, g yang diketahui.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Lecavelier des Etangs et al. (2008) menerapkan hubungan ini pada data HST/ACS HD 189733 b (0,55–1,05 μm) dan mendapati kemiringan sesuai hamburan Rayleigh pada suhu ~1.340 ± 150 K oleh partikel enstatit sub-mikron. Latihan: Jika sebuah atmosfer H2/He menghasilkan kemiringan yang menyiratkan suhu 2.800 K padahal T_eq planet hanya 1.000 K, dua penyebab alternatif apa yang perlu diperiksa?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fisika hamburan; alternatif bintik dingin bintang (TLSE) diulas menyeluruh pada Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan tinggi skala Bab 2B dengan diagnostik kabut pada subbab B dan C.</p>
<p><strong>Sumber:</strong> Lecavelier des Etangs, A. et al. (2008), A&A, 481, L83 (arXiv:0802.3228).</p>
</details>
<details>
<summary><h3>B. Awan Abu-abu (Grey Cloud Deck) vs Kabut Partikel Sub-Mikron</h3></summary>
<p><strong>Brief:</strong> Membedakan sifat optik dua kelas utama aerosol dalam pemodelan parametrik transmisi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali perbedaan tanda spektral antara dek awan buram tak bergantung panjang gelombang dan kabut penghambur kuat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dek awan abu-abu memotong seluruh fitur serapan gas di bawah tekanan P_cloud tanpa kemiringan optik</li>
<li>Kabut fotokimia (haze) partikel sub-mikron (<0,1 μm) menghasilkan kemiringan kuat di UV–optik dan melemahkan sayap inframerah</li>
<li>Parameterisasi standar dua-sektor untuk awan tak merata (patchy clouds) dengan fraksi penutupan f_cloud</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Opasitas kabut κ_haze(λ) = a κ_0 (λ / λ_0)^γ, dengan faktor peningkatan a dan indeks daya γ (γ = −4 untuk Rayleigh murni); dek awan κ_cloud = ∞ untuk P ≥ P_cloud.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa bentuk kontinum dari 0,3 μm sampai 5 μm: datar dari optik ke IR menandakan partikel besar (awan abu-abu), sedangkan miring naik ke arah biru menandakan partikel kecil (kabut).</li>
<li>Uji model awan tak merata f_cloud ∈ [0, 1] bila puncak pita molekuler tampak lebih lebar namun dangkal dibanding model awan penuh.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet bertemperatur 700 K dengan indeks γ = −3,8 dan a = 100 memperlihatkan kemiringan tajam hingga 1 μm namun menyisakan fitur H2O kecil pada 1,4 μm dan pita CO2 jelas pada 4,3 μm. Latihan: Mengapa awan silikat pada 10 mbar mampu menutupi hampir seluruh pita H2O 1,4 μm tetapi masih memperbolehkan sebagian pita CO2 4,3 μm menembus di atasnya?</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan parametrik optik; fisika mikrofisika nukleasi dan koagulasi tetes awan diulas secara ringkas pada subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen penting bagi matriks parameterisasi aerosol di model retrieval Bab 14A.</p>
<p><strong>Sumber:</strong> Sing, D. K. et al. (2016), Nature, 529, 59-62; MacDonald, R. J., & Madhusudhan, N. (2017), MNRAS, 469, 1979.</p>
</details>
<details>
<summary><h3>C. Kontinum Atmosfer Jernih hingga Berawan (Sing et al. 2016)</h3></summary>
<p><strong>Brief:</strong> Menelaah studi komparatif populasi 10 Jupiter panas HST/Spitzer yang membuktikan keberadaan spektrum kontinum aerosol.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dan menafsirkan indeks ΔZ_{UB-LM} dalam mengklasifikasikan kejernihan atmosfer raksasa gas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sampel 10 Jupiter panas (termasuk WASP-39 b, HD 209458 b, HD 189733 b, HAT-P-12 b, WASP-12 b) pada rentang 0,3–5 μm</li>
<li>Definisi metrik perbedaan ketinggian optik-biru (U/B) terhadap inframerah-tengah (L/M) dalam satuan tinggi skala</li>
<li>Korelasi terbalik antara ΔZ_{UB-LM} dan kekuatan pita uap air 1,4 μm</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ΔZ_{UB-LM} / H_eq = [R_p(0,3–0,5 μm) − R_p(3,6–4,5 μm)] / H_eq.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung selisih radius efektif antara pita biru optik dan pita Spitzer 3,6/4,5 μm dalam satuan tinggi skala kesetimbangan H_eq.</li>
<li>Nilai ΔZ_{UB-LM}/H_eq tinggi (>2) menunjukkan kabut/awan kuat yang menenggelamkan fitur H2O, sedangkan nilai dekat 0 atau negatif menandakan atmosfer relatif jernih.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: WASP-39 b berada di ujung jernih spektrum dengan fitur Na, K, dan H2O yang sangat menonjol, sementara HAT-P-12 b dan WASP-12 b menunjukkan kemiringan hamburan kuat dengan pita H2O sangat lemah. Latihan: Mengapa cakupan panjang gelombang lebar 0,3–5 μm sangat penting untuk menarik kesimpulan populasi ini dibanding hanya mengamati pita 1,1–1,7 μm?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada populasi Jupiter panas; perilaku berbeda pada sub-Neptunus dijelaskan pada subbab D.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat temuan pita H2O di Bab 5A dan menjelaskan bias pemilihan target di Bab 1F.</p>
<p><strong>Sumber:</strong> Sing, D. K. et al. (2016), Nature, 529, 59-62 (doi:10.1038/nature16068).</p>
</details>
<details>
<summary><h3>D. Kasus Datar GJ 1214 b dan Bukti Awan Ketinggian Tinggi</h3></summary>
<p><strong>Brief:</strong> Membedah pengamatan presisi tinggi HST/WFC3 terhadap super-Bumi/sub-Neptunus GJ 1214 b.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bagaimana spektrum datar menyingkirkan model bebas awan berbagai komposisi gas hingga signifikansi >5σ.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tantangan pengamatan atmosfer planet sub-Neptunus (R_p ≈ 2,68 R_⊕, T_eq ≈ 550 K) di sekitar bintang katai-M</li>
<li>Pengamatan 15 transit HST/WFC3 menghasilkan spektrum datar tak berfitur pada presisi ~30 ppm per kanal</li>
<li>Penyingkiran atmosfer bebas awan kaya H2O, CH4, CO, N2, maupun CO2 pada tingkat kepercayaan >5σ</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Statistik kecocokan model χ^2_red = [1 / (N − k)] Σ [(D_obs,i − D_mod,i) / σ_i]^2.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Uji hipotesis nol (spektrum datar: D(λ) = konstan) dibandingkan model bebas awan berbagai μ.</li>
<li>Jika χ^2_model jauh melampaui batas kritis >5σ sementara garis datar lolos χ^2_red ≈ 1, maka atmosfer wajib mengandung aerosol buram pada tekanan sangat rendah (<0,1 mbar).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kreidberg et al. (2014) menyingkirkan atmosfer murni uap air maupun karbon dioksida bebas awan pada GJ 1214 b dengan kepercayaan lebih dari 5σ, membuktikan bahwa awan/kabut (seperti KCl atau ZnS) dapat mendominasi hingga ketinggian sub-milibar. Latihan: Jika suatu spektrum datar masih memiliki ketidakpastian 150 ppm per kanal dan sinyal H2O model CO2 murni hanya 40 ppm, apakah awan sudah terbukti?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada bukti spektroskopik transmisi; pengamatan emisi termal MIRI GJ 1214 b sebagai tindak lanjut berada di konteks Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menjadi contoh nyata paling jelas untuk degenerasi awan vs berat molekul rata-rata di Bab 15B.</p>
<p><strong>Sumber:</strong> Kreidberg, L. et al. (2014), Nature, 505, 69-72 (doi:10.1038/nature12888).</p>
</details>
<details>
<summary><h3>E. Kondensat Silikat, Besi, dan Senyawa Belerang pada Kurva P–T</h3></summary>
<p><strong>Brief:</strong> Menghubungkan jenis kimia aerosol dengan suhu kesetimbangan planet melalui perpotongan kurva P–T dan kondensasi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memprediksi spesies awan utama berdasarkan kelas suhu planet (sangat panas, hangat, dingin).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Awan refraktori pada planet panas (>1.300 K): korundum (Al2O3), besi (Fe), enstatit (MgSiO3), forsterit (Mg2SiO4)</li>
<li>Awan garam dan sulfida pada planet sedang (600–1.100 K): MnS, Na2S, ZnS, KCl</li>
<li>Peran pencampuran vertikal K_zz dan superrotasi khatulistiwa dalam mengangkat partikel melampaui level kondensasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva tekanan uap jenuh P_sat(T) dan koefisien difusi pusaran vertikal K_zz (cm^2 s^-1 atau m^2 s^-1).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Plot profil P–T terminator bersamaan dengan kurva kondensasi kesetimbangan.</li>
<li>Periksa perpotongan kurva: spesies yang memotong profil P–T pada tekanan 10^-4 hingga 1 bar berpotensi membentuk dek awan teramati.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada WASP-39 b (~1.120 K), profil P–T terminator dapat memotong daerah kondensasi MgSiO3/MnS di sisi dingin sambil menyisakan gas terbuka di sisi hangat, sehingga model awan tak merata (patchy) sesuai dengan data. Latihan: Mengapa planet HAT-P-12 b yang lebih dingin (~960 K) dapat tampak berkabut bahkan di ketinggian yang tidak memotong kurva kondensasi silikat?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perhitungan mikrofisika koagulasi lengkap (distribusi ukuran partikel Mie secara rinci).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kondisi fisik atmosfer Bab 6 dengan transportasi awan 3D di Bab 11D.</p>
<p><strong>Sumber:</strong> Sing, D. K. et al. (2016), Nature, 529, 59-62; Fortney, J. J. et al. (2003), ApJ, 589, 615.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Efek Kontaminasi Bintang (Transit Light Source Effect)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ancaman sistematis paling serius bagi planet di sekitar bintang aktif (terutama katai-M): heterogenitas fotosfer bintang yang memalsukan fitur molekul dan menggeser kemiringan spektrum transmisi.</p>
<details>
<summary><h3>A. Ketidakhomogenan Fotosfer: Bintik Gelap dan Fakula Terang</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mengapa asumsi bintang berfotosfer seragam gagal saat planet melintas di depan pita bintang yang bebas bintik.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan efek geometris bintik yang terokultasi planet (spot crossing) dari kontaminasi tidak terokultasi (unocculted spots/faculae).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan suhu efektif antara fotosfer tenang (T_phot), bintik dingin (T_spot < T_phot), dan fakula panas (T_fac > T_phot)</li>
<li>Bintik gelap tak terokultasi membuat spektrum bintang rata-rata lebih dingin dari garis lintas transit → kedalaman transit tampak lebih besar</li>
<li>Fakula terang tak terokultasi menyebabkan efek sebaliknya → menurunkan kedalaman transit secara semu terutama di UV–optik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fraksi tutupan bintik f_spot ∈ [0, 1] dan fraksi fakula f_fac ∈ [0, 1] pada belahan bintang yang tampak.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Identifikasi anomaly bump naik pada kurva cahaya (tanda planet melintasi bintik dingin) dan pisahkan dari efek garis dasar spektral.</li>
<li>Ingat bahwa meskipun kurva cahaya mulus tanpa bump, bintik di luar jalur transit tetap memengaruhi kedalaman transit bergantung panjang gelombang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bintang katai-M aktif (T_phot ≈ 3.100 K) dengan bintik bersuhu 2.600 K, fotosfer bintik memiliki molekul H2O yang jauh lebih pekat dibanding fotosfer tenang. Jika planet melintasi daerah bebas bintik, H2O dari bintik luar menipu analis menjadi fitur air planet. Latihan: Jelaskan mengapa efek fakula terang paling mencolok di panjang gelombang biru dibanding inframerah.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas fisika dinamo magnetik bintang maupun siklus bintik jangka panjang.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan penyebab non-planet di balik kemiringan super-Rayleigh Bab 6A dan risiko false positive Bab 16C.</p>
<p><strong>Sumber:</strong> Rackham, B. V., Apai, D., & Giampapa, M. S. (2018), ApJ, 853, 122 (arXiv:1711.05691).</p>
</details>
<details>
<summary><h3>B. Formulasi Faktor Kontaminasi Spektral</h3></summary>
<p><strong>Brief:</strong> Menurunkan persamaan kuantitatif Transit Light Source Effect (TLSE) yang mengalikan spektrum transmisi sejati planet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung faktor kontaminasi ε(λ) dari spektrum referensi fotosfer, bintik, dan fakula serta fraksi luasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi antara spektrum transmisi teramati D_obs(λ) dan spektrum sejati planet D_true(λ)</li>
<li>Penurunan faktor pengali ε(λ) untuk sistem dengan komponen bintik dan fakula</li>
<li>Sensitivitas ε(λ) terhadap kontras suhu bintang dan panjang gelombang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>D_obs(λ) = ε(λ) × D_true(λ), dengan ε(λ) = 1 / [1 − f_spot (1 − F_spot(λ)/F_phot(λ)) − f_fac (1 − F_fac(λ)/F_phot(λ))].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ambil kisi spektrum fotosfer teoretis (misalnya PHOENIX) pada suhu T_phot, T_spot, dan T_fac.</li>
<li>Hitung ε(λ) pada setiap panjang gelombang λ dan terapkan sebagai pengali terhadap model transmisi atmosfer planet.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bila F_spot/F_phot = 0,25 pada suatu pita optik dan f_spot = 0,15 (tanpa fakula), maka ε = 1 / [1 − 0,15(0,75)] = 1 / 0,8875 ≈ 1,127. Artinya kedalaman transit teramati menggelembung 12,7% melampaui ukuran sejati planet. Latihan: Hitung ε jika terdapat pula fakula f_fac = 0,10 dengan rasio fluks F_fac/F_phot = 1,40.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan di atas berlaku untuk jalur transit di fotosfer tenang; bila planet melintasi bintik, parameter f_spot lokal harus dikoreksi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi persamaan modul standar pada retrieval gabungan bintang-planet di Bab 14.</p>
<p><strong>Sumber:</strong> Rackham, B. V., Apai, D., & Giampapa, M. S. (2018), ApJ, 853, 122.</p>
</details>
<details>
<summary><h3>C. Risiko Fitur Air Palsu dan Bias Densitas pada Planet Katai-M</h3></summary>
<p><strong>Brief:</strong> Mengevaluasi dampak kuantitatif TLSE terhadap sistem berbatu seperti TRAPPIST-1.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bagaimana kontaminasi bintang tidak hanya meniru sinyal uap air tetapi juga membias estimasi densitas massal planet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ukuran fitur H2O palsu akibat bintik katai-M dapat menandingi atau melampaui sinyal atmosfer sekunder planet terestrial</li>
<li>Penggelembungan radius optik sejati menyebabkan densitas ρ_p tampak lebih rendah dari nilai sebenarnya</li>
<li>Estimasi bias densitas pada planet TRAPPIST-1 sebesar −3% (+3%/−8%) akibat heterogenitas bintang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bias densitas relatif Δρ/ρ ≈ −3 ΔR_p / R_p untuk massa planet tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung selisih radius akibat ε(λ) pada pita optik yang dipakai untuk mengukur R_p/R_*.</li>
<li>Propagasikan galat radius ke perhitungan densitas curah ρ_p = 3 M_p / (4π R_p^3) sebelum menyimpulkan kandungan volatil interior.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika kontaminasi bintang menggelembungkan radius tampak planet terestrial sebesar 2%, maka densitas terhitung turun sekitar 6% (Δρ/ρ ≈ −6%), sehingga planet berbatu murni bisa keliru diklaim kaya air/volatil. Latihan: Mengapa planet terestrial di sekitar katai-M jauh lebih rentan terhadap bias fitur H2O palsu dibanding Jupiter panas di sekitar bintang tipe-G?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas struktur interior inti-mantel planet (di luar cakupan spektroskopi atmosfer).</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan validasi biosignature palsu di Bab 16C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pita serapan 1,4 μm pada planet katai-M pasti milik planet tanpa terlebih dulu mencocokkan model TLSE terhadap aktivitas bintik bintang.</p>
<p><strong>Sumber:</strong> Rackham, B. V., Apai, D., & Giampapa, M. S. (2018), ApJ, 853, 122 (arXiv:1711.05691).</p>
</details>
<details>
<summary><h3>D. Kontaminasi Bintang Mirip Matahari (TLSE II)</h3></summary>
<p><strong>Brief:</strong> Memperluas kerangka TLSE ke bintang induk bertipe F, G, dan K.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami bahwa bintang mirip Matahari tetap berpotensi menimbulkan kontaminasi spektral pada presisi JWST.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Riset TLSE II (Rackham et al. 2019) memodelkan variasi bintik dan fakula pada bintang F–K</li>
<li>Meskipun fraksi bintik bintang FGK lebih kecil dibanding katai-M, amplitudonya masih sebanding dengan presisi puluhan ppm JWST</li>
<li>Kontaminasi menonjol pada panjang gelombang biru-optik (0,3–0,8 μm) sebagai kemiringan naik atau turun</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kontras fluks bintik FGK C_s(λ) = 1 − F_spot(λ)/F_phot(λ) dan deviasi kedalaman ΔD_TLSE = D_true (ε(λ) − 1).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan variabilitas fotometrik jangka panjang bintang (misalnya dari TESS/Kepler) untuk membatasi nilai atas f_spot.</li>
<li>Bandingkan ΔD_TLSE terhadap σ_D target JWST: bila ΔD_TLSE ≥ 1σ_D, koreksi TLSE wajib dimasukkan ke analisis.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bintang tipe-K aktif dengan f_spot = 0,03 dan Jupiter panas D_true = 1,5%, kontaminasi optik 1% terhadap D_true sudah menciptakan deviasi 150 ppm—jauh di atas derau foton instrumen modern. Latihan: Mengapa bintang tipe-G yang tampak sangat tenang di pita optik tetap perlu diperiksa variabilitas garis Ca II H & K?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada dampak terhadap spektrum transmisi; dampak aktivitas bintang pada kecepatan radial sudah dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi studi kasus katai-M (subbab C) untuk populasi target JWST Bab 9.</p>
<p><strong>Sumber:</strong> Rackham, B. V., Apai, D., & Giampapa, M. S. (2019), AJ, 157, 96.</p>
</details>
<details>
<summary><h3>E. Strategi Pemisahan Sinyal Bintang dan Planet pada Retrieval</h3></summary>
<p><strong>Brief:</strong> Menyusun alur kerja terpadu untuk memutus degenerasi antara heterogenitas bintang dan fitur atmosfer planet.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan pemodelan gabungan bintang-planet dan memanfaatkan pengamatan luar-transit sebagai kendala tambahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemanfaatan spektrum luar-transit beresolusi sedang/tinggi untuk mengestimasi suhu serta tutupan bintik bintang saat itu</li>
<li>Pemisahan ciri spektral bintang (kemiringan optik dan pita TiO/H2O) dari fitur molekul planet yang berputar Doppler</li>
<li>Parameterisasi simultan (f_spot, T_spot, f_fac, T_fac) di dalam kerangka retrieval Bayesian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi likelihood gabungan L_tot = L_transmisi(θ_planet, θ_bintang) × L_luar(θ_bintang).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Masukkan θ_bintang = {f_spot, T_spot, f_fac, T_fac} sebagai parameter nuisance dengan prior realistis dari fotometri dan spektroskopi bintang.</li>
<li>Bandingkan bukti Bayesian Δ ln Z antara model 'hanya bintang (TLSE saja)' melawan model 'bintang + atmosfer planet'.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika data spektrum transmisi planet berbatu cocok dengan model 'bintang aktif saja' (tanpa atmosfer planet) pada Δ ln Z < 3 dibanding model 'bintang + atmosfer H2O', maka keberadaan atmosfer planet belum dapat diklaim secara sah. Latihan: Data observasi pendukung apakah yang dapat memperketat prior T_spot dan f_spot sebelum pengamatan transit dilakukan?</p>
<h4>Batas Cakupan</h4>
<p>Aspek teknis algoritma sampling nested Bayesian diulas mendalam di Bab 14B.</p>
<h4>Keterkaitan</h4>
<p>Menutup evaluasi sumber gangguan fisis eksternal dan mengantar pembaca menuju reduksi data aktual di Bab 8.</p>
<p><strong>Sumber:</strong> Rackham, B. V., Apai, D., & Giampapa, M. S. (2018), ApJ, 853, 122; Rackham, B. V., Apai, D., & Giampapa, M. S. (2019), AJ, 157, 96.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Reduksi Data dan Ekstraksi Spektrum Transmisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan tahapan pemrosesan dari citra spektrofotometri deret waktu (time-series observations) hingga menjadi spektrum transmisi terkalibrasi beserta validasi silang antar-pipeline independen.</p>
<details>
<summary><h3>A. Dari Citra Spektrofotometri Time-Series ke Kurva Cahaya Putih</h3></summary>
<p><strong>Brief:</strong> Menguraikan langkah awal kalibrasi detektor, penghapusan kosmik, dan ekstraksi spektrum 1D berurutan waktu.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun alur reduksi dasar untuk menghasilkan kurva cahaya terintegrasi panjang gelombang (white-light curve).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koreksi bias, dark current, flat-field, dan non-linearitas detektor CCD/HgCdTe</li>
<li>Penapisan piksel rusak (bad pixels) dan sinar kosmik melalui interpolasi median/spasial</li>
<li>Ekstraksi spektrum optimal (Horne) vs apertur kotak serta koreksi latar belakang langit</li>
<li>Integrasi seluruh kanal panjang gelombang menjadi satu white-light curve ber-SNR tertinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fluks kanal waktu f(λ_i, t_k) dalam elektron s^-1; jumlah foton total N_tot = ∑_i f(λ_i, t_k) Δt.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Lakukan kalibrasi citra 2D → deteksi jejak spektral → ekstraksi 1D per bingkai waktu.</li>
<li>Jumlahkan seluruh kanal bebas masalah tepi untuk membentuk kurva cahaya putih guna mengunci parameter geometri transit (T_0, a/R_*, b).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengamatan JWST MIRI/LRS WASP-39 b selama 7,94 jam (termasuk transit 2,8 jam) menghasilkan deret ratusan integrasi yang diekstrak menjadi spektrum 5–12 μm dan satu kurva putih. Latihan: Mengapa penentuan parameter orbit a/R_* dan T_0 lebih akurat memakai kurva cahaya putih daripada tiap kanal sempit terpisah?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas desain elektronik detektor maupun kalibrasi optik internal spektrograf (ranah Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari observasi mentah menuju pemodelan sistematika di subbab B.</p>
<p><strong>Sumber:</strong> arXiv:2407.07965 (2024), Sulphur dioxide in the mid-infrared transmission spectrum of WASP-39b; Rustamkulov, Z. et al. (2023), Nature, 614, 659-663.</p>
</details>
<details>
<summary><h3>B. Pemodelan Sistematika Instrumen dan Derau Foton</h3></summary>
<p><strong>Brief:</strong> Memisahkan sinyal fisis transit planet dari variasi instrumental seperti pergeseran posisi PSF dan ramp eksponensial.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi model sistematika yang tepat serta mengukur seberapa dekat residu data terhadap batas derau foton.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sumber sistematika umum: ramp penangkapan muatan (charge trapping), pergeseran sub-piksel, dan efek pernapasan termal</li>
<li>Pendekatan parametrik (polinomial, eksponensial) vs non-parametrik (Gaussian Process)</li>
<li>Uji rasio sebaran residu terhadap derau foton teoretis dan uji autokorelasi deret waktu (red noise)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model kurva cahaya F(t) = F_0 × M_transit(t; θ_orb, R_p/R_*) × S(t; θ_sys), dengan S(t) fungsi sistematika dan β = σ_obs / σ_foton.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan waktu sebelum dan sesudah transit (baseline) untuk memisahkan tren S(t) dari kedalaman transit.</li>
<li>Periksa rasio β terhadap prediksi derau foton serta plot RMS vs ukuran bin waktu (Allan variance) guna mendeteksi derau merah.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika sebaran residu luar-transit pada suatu kanal JWST mencapai 1,12× derau foton yang diprediksi, sistematika instrumental sudah tertangani dengan baik. Sebaliknya, nilai 2,5× menunjukkan adanya tren yang belum terjelaskan. Latihan: Mengapa membuang 30 menit pertama integrasi pada pengamatan inframerah sering kali memperkecil bias kurva cahaya?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik pencitraan diferensial untuk direct imaging (ranah Buku 20).</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat bagi ekstraksi kedalaman transit per kanal bebas bias di subbab D.</p>
<p><strong>Sumber:</strong> Rustamkulov, Z. et al. (2023), Nature, 614, 659-663; Alderson, L. et al. (2023), Nature, 614, 664-669.</p>
</details>
<details>
<summary><h3>C. Parameter Penggelapan Tepi (Limb Darkening) per Kanal</h3></summary>
<p><strong>Brief:</strong> Menganalisis pengaruh distribusi kecerahan cakram bintang terhadap bentuk melengkung dasar kurva transit.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih hukum penggelapan tepi (kuadratik atau empat-parameter) dan memahami kapan koefisiennya harus dibebaskan dalam pencocokan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alasan bintang tampak lebih redup di tepi (ekstremitas optik lebih dangkal/dingin) dibanding pusat cakram</li>
<li>Hukum penggelapan tepi kuadratik vs non-linear 4-parameter berbasis model atmosfer bintang 3D</li>
<li>Korelasi kuat antara parameter limb darkening, rasio R_p/R_*, dan parameter dampak b di panjang gelombang optik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Profil intensitas I(μ)/I(1) = 1 − u_1(1 − μ) − u_2(1 − μ)^2 dengan μ = cos θ = √(1 − r^2/R_*^2).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ambil nilai prior (u_1, u_2) dari model atmosfer bintang (misalnya PHOENIX atau Stagger 3D) yang sesuai dengan T_eff, log g, dan [Fe/H] bintang.</li>
<li>Pada presisi tinggi JWST di atas 1 μm, uji apakah membebaskan (u_1, u_2) atau memakai parameterisasi ulang Kipping memperbaiki χ^2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di pita optik 0,5 μm, penggelapan tepi bintang tipe-G sangat tajam sehingga kesalahan u_1 sebesar 0,1 dapat membiaskan R_p/R_* beberapa ratusan ppm. Pada 8 μm (MIRI), profil cakram jauh lebih datar sehingga korelasinya jauh mengecil. Latihan: Mengapa kurva transit inframerah tampak berbentuk lebih mirip 'kotak' daripada kurva optik?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penanganan limb darkening dalam ekstraksi spektrum; penurunan fisika atmosfer bintang ada di rumpun Astrofisika Bintang.</p>
<h4>Keterkaitan</h4>
<p>Mengunci ketepatan bentuk kurva transit sebelum menghitung nilai kedalaman akhir pada subbab D.</p>
<p><strong>Sumber:</strong> Ahrer, E.-M. et al. (2023), Nature, 614, 653-658; Feinstein, A. D. et al. (2023), Nature, 614, 670-675.</p>
</details>
<details>
<summary><h3>D. Ekstraksi Spektrum Transmisi dan Propagasi Galat</h3></summary>
<p><strong>Brief:</strong> Menghasilkan pasangan data (λ_j, Δλ_j, D_j, σ_Dj) akhir dengan penggabungan kanal yang memperhitungkan kovarians.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan pembobotan kanal (binning) dan propagasi ketidakpastian penuh ke tahap retrieval.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencocokan kurva cahaya spektrofotometri setiap kanal λ_j dengan parameter orbit tetap dari white-light curve</li>
<li>Uji trade-off antara resolusi spektral tinggi (bin sempit, SNR rendah) dan bin lebar (risiko menghaluskan fitur tajam)</li>
<li>Risiko korelasi antar-kanal (covariant noise) akibat penghapusan mode sistematika bersama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Vektor kedalaman D = (R_p/R_*)^2(λ_j) dan matriks kovarians Σ_D dengan elemen diagonal σ_Dj^2 serta elemen luar-diagonal Cov(D_j, D_k).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bekukan T_0, a/R_*, dan i pada nilai terbaik white-light curve (atau masukkan sebagai prior Gaussian).</li>
<li>Sertakan ketidakpastian hasil model sistematika pada MCMC/Nested Sampling sehingga galat σ_Dj tidak diremehkan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika dua kanal bertetangga sama-sama memakai satu koreksi pernapasan termal bersama, mengabaikan elemen luar-diagonal Σ_D akan membuat signifikansi fitur serapan tampak terlalu tinggi. Latihan: Hitung SNR per kanal apabila penggabungan 4 piksel identik menurunkan σ_D dari 120 ppm menjadi 60 ppm, sementara amplitudo fitur turun dari 300 ppm ke 260 ppm.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuatan citra 2D spektroskopi bintang.</p>
<h4>Keterkaitan</h4>
<p>Menghasilkan produk data akhir yang menjadi masukan utama pemodelan retrieval di Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan spektrum dari dua instrumen berbeda (misalnya NIRSpec dan MIRI) dengan menerapkan offset bebas sewenang-wenang tanpa mencatat ketidakpastian offset tersebut.</p>
<p><strong>Sumber:</strong> Alderson, L. et al. (2023), Nature, 614, 664-669; arXiv:2407.07965 (2024).</p>
</details>
<details>
<summary><h3>E. Validasi Silang Multi-Pipeline Reduksi Independen</h3></summary>
<p><strong>Brief:</strong> Menetapkan standar keandalan hasil spektroskopi melalui perbandingan minimal dua hingga tiga pipeline reduksi independen.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendiagnosis apakah suatu fitur spektral bersifat nyata secara astrofisika atau merupakan artefak perangkat lunak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh pipeline komunitas terbuka JWST: Eureka!, Tiberius, FIREFLy, dan TransitSpectroscopy</li>
<li>Sumber perbedaan antar-pipeline: metode ekstraksi spektrum, penapisan outlier, dan parameterisasi sistematika</li>
<li>Kriteria konsistensi: kesesuaian nilai D(λ) antar-pipeline di dalam rentang 1–2σ pada seluruh pita fitur utama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Statistik deviasi normal antar-pipeline z_j = [D_A(λ_j) − D_B(λ_j)] / √(σ_A,j^2 + σ_B,j^2).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan spektrum reduksi dari minimal dua pipeline independen pada kisi panjang gelombang seragam.</li>
<li>Tandai kanal dengan |z_j| > 2 sebagai zona sensitif terhadap asumsi reduksi dan laporkan secara transparan dalam publikasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada studi WASP-39 b MIRI/LRS, tiga pipeline independen (termasuk Eureka!) sepakat mendeteksi pita SO2 pada 7,7 dan 8,5 μm dalam batas 1σ, tetapi menandai penurunan tiba-tiba di atas 10 μm sebagai fitur yang masih belum pasti secara astrofisika. Latihan: Mengapa fitur CO2 4,3 μm WASP-39 b dianggap luar biasa kokoh di komunitas?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas instalasi maupun sintaks baris perintah masing-masing perangkat lunak reduksi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi alur kerja reduksi Bab 8 dan mempersiapkan pembaca untuk audit data JWST di Bab 9 dan Bab 18B.</p>
<p><strong>Sumber:</strong> arXiv:2407.07965 (2024); JWST Transiting Exoplanet Community ERS Team (2023), Nature, 614, 649-652.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Spektroskopi Transmisi dengan JWST</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas lompatan kapabilitas teleskop luar angkasa JWST untuk karakterisasi atmosfer eksoplanet, mencakup mode instrumen, desain pengamatan, hasil tonggak WASP-39 b dan K2-18 b, serta batas presisi dan saturasi detektor.</p>
<details>
<summary><h3>A. Cakupan Panjang Gelombang dan Mode Instrumen JWST</h3></summary>
<p><strong>Brief:</strong> Memetakan empat instrumen utama JWST beserta rentang spektral dan resolusinya untuk pengamatan deret waktu.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih kombinasi instrumen JWST paling optimal untuk mendeteksi molekul sasaran dari 0,6 hingga 12 μm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>NIRISS/SOSS: 0,6–2,8 μm (R ~ 700), unggul untuk H2O, K, dan kemiringan kabut optik-NIR</li>
<li>NIRSpec/PRISM: 0,6–5,3 μm (R ~ 100), mencakup H2O, CO2, CO, CH4, dan SO2 dalam satu transit tunggal (rawan saturasi bintang terang)</li>
<li>NIRSpec/G395H: 2,87–5,14 μm (R ~ 2.700), resolusi tinggi untuk bintang terang dan pemisahan tajam CO2, CO, SO2, CH4</li>
<li>NIRCam (2,4–5,0 μm) dan MIRI/LRS (5–12 μm) untuk mid-IR bebas saturasi dan spesies seperti SO2, NH3, dan awan silikat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas cakupan spektral instrumen ditentukan oleh (λ_min, λ_max, R = λ/Δλ, J_sat/K_sat).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa magnitudo pita J/K bintang terhadap batas saturasi masing-masing mode sebelum memilih PRISM vs G395H.</li>
<li>Pasangkan instrumen NIR (0,6–5 μm) dengan MIRI/LRS (5–12 μm) untuk memecah degenerasi awan dan kelimpahan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk bintang tipe-G terang (J = 7), NIRSpec/PRISM langsung saturasi di atas ~1 μm sehingga NIRSpec/G395H dan NIRCam/F322W2 dipilih sebagai gantinya. Bagi WASP-39 b (J ≈ 10,7), keempat instrumen dapat digunakan secara komplementer. Latihan: Instrumen JWST mana yang paling cocok untuk memantau pita SO2 8,5 μm sekaligus H2O 6,3 μm?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas arsitektur optik cermin primer berilium 6,5 m maupun kontrol termal L2 secara rekayasa.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan pemilihan instrumen lanjutan setelah metrik TSM/ESM pada Bab 1F.</p>
<p><strong>Sumber:</strong> Greene, T. P. et al. (2016), ApJ, 817, 17; Feinstein, A. D. et al. (2023), Nature, 614, 670-675.</p>
</details>
<details>
<summary><h3>B. Desain Strategi Pengamatan Transmisi Ruang Angkasa</h3></summary>
<p><strong>Brief:</strong> Merencanakan durasi baseline, jumlah grup per integrasi, dan estimasi jumlah transit agar mencapai SNR sasaran.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun spesifikasi rencana pengamatan waktu-nyata (observation budget) untuk satu target transit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan baseline pra-transit dan pasca-transit minimal setara 1–1,5× durasi transit T_14</li>
<li>Pemilihan jumlah grup (groups per integration) untuk memaksimalkan efisiensi tanpa menyentuh batas saturasi piksel</li>
<li>Estimasi peningkatan SNR secara √N_transit dan kendala jadwal orbit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Durasi pengamatan total T_obs = T_pre + T_14 + T_post + T_settle; SNR_N = SNR_1 × √N_transit.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung waktu integrasi maksimal sebelum saturasi sumur elektron (full-well capacity) tercapai.</li>
<li>Gunakan simulator resmi (seperti PandExo) untuk memproyeksikan σ_D(λ) terhadap amplitudo fitur model target.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk sebuah planet dengan T_14 = 2,8 jam, alokasi pengamatan JWST yang baik mencakup minimal 1,5 jam pra-transit, 2,8 jam transit, 1,5 jam pasca-transit, plus margin waktu penguncian instrumen (~2 jam), menghasilkan total ~7,8 jam. Latihan: Berapa kali transit yang dibutuhkan untuk meningkatkan SNR dari 2,5σ menjadi 5,0σ bila derau bersifat murni foton?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur pengajuan proposal waktu teleskop (GO/DDT) secara administratif.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori desain sinyal dengan hasil reduksi praktis Bab 8.</p>
<p><strong>Sumber:</strong> Greene, T. P. et al. (2016), ApJ, 817, 17; arXiv:2407.07965 (2024).</p>
</details>
<details>
<summary><h3>C. Hasil Studi Awal WASP-39 b: Dari 0,6 hingga 12 μm</h3></summary>
<p><strong>Brief:</strong> Menelaah satu-satunya benchmark spektrum transmisi eksoplanet terlengkap dari program JWST Early Release Science.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merangkum daftar spesies terdeteksi di WASP-39 b beserta implikasi kimia dan metalitasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Deteksi CO2 pada 4,3 μm, H2O pada banyak pita, Na dan K optik, CO pada 4,7 μm, serta SO2 fotokimia pada 4,05; 7,7; dan 8,5 μm</li>
<li>Estimasi metalitas super-surya (~7–10× Matahari) dan rasio C/O sub-surya</li>
<li>Konsistensi luar biasa antar empat mode instrumen (NIRISS, NIRCam, NIRSpec PRISM & G395H, MIRI/LRS)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metalitas terinferensi [M/H] ≈ +0,85 hingga +1,0 dex (≈7–10× Z_Sun) pada suhu kesetimbangan ~1.100 K.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Cocokkan spektrum gabungan 0,6–12 μm terhadap kisi model kesetimbangan termokimia serta model fotokimia.</li>
<li>Periksa residu di sekitar 4,05 μm dan 7,7–8,5 μm sebelum dan sesudah menyertakan jaringan reaksi fotokimia sulfur.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengamatan gabungan JWST membuktikan bahwa SO2 pada WASP-39 b tidak dapat diproduksi oleh kimia kesetimbangan, melainkan akibat fotolisis H2O dan H2S oleh cahaya UV bintang induk. Latihan: Mengapa fitur H2O, CO2, dan SO2 pada WASP-39 b bersama-sama memberi kendala metalitas yang jauh lebih sempit dibanding satu pita H2O saja?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada temuan spektroskopik WASP-39 b; diskusi asal migrasi planet diteruskan ke Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Merangkum seluruh konsep molekul Bab 5 ke dalam satu studi kasus observasi terpadu.</p>
<p><strong>Sumber:</strong> JWST ERS Team (2023), Nature, 614, 649-652; Rustamkulov, Z. et al. (2023), Nature, 614, 659-663; Tsai, S.-M. et al. (2023), Nature, 617, 483-487; arXiv:2407.07965 (2024).</p>
</details>
<details>
<summary><h3>D. Studi Sub-Neptunus Sedang: K2-18 b (CH4 dan CO2)</h3></summary>
<p><strong>Brief:</strong> Menganalisis implikasi spektroskopi transmisi JWST pada sub-Neptunus berzona layak huni K2-18 b.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan temuan kokoh (CH4 dan CO2) dari interpretasi hipotetis yang masih diperdebatkan (lautan Hycean atau DMS).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Deteksi tegas metana (CH4) dan karbon dioksida (CO2) pada spektrum transmisi NIRISS/NIRSpec K2-18 b (Madhusudhan et al. 2023)</li>
<li>Tidak terdeteksinya NH3 sebagai petunjuk potensial pelarutan atau kimia suhu dalam</li>
<li>Pentingnya kehati-hatian metodologis saat menguji klaim spesies jejak lemah (DMS) pada batas derau</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>K2-18 b: planet sub-Neptunus dengan atmosfer kaya H2 (μ kecil) sehingga tinggi skala cukup besar untuk spektroskopi transmisi JWST.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa konsistensi rasio CH4/CO2/CO/NH3 terhadap berbagai model struktur interior (dunia Hycean, mini-Neptunus atmosfer dalam panas).</li>
<li>Lakukan uji perbandingan bukti Bayesian Δ ln Z sebelum memasukkan spesies jejak pada spektrum ber-SNR rendah.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Madhusudhan et al. (2023) melaporkan keberadaan CH4 dan CO2 pada K2-18 b dengan tidak adanya NH3 yang menonjol, namun berbagai studi lanjutan menekankan perlunya data tambahan sebelum memastikan ada tidaknya spesies jejak organik. Latihan: Mengapa ketiadaan NH3 saja belum cukup menjadi bukti mutlak adanya lautan air cair global di bawah atmosfer H2?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas bukti spektroskopi; diskusi kelayakan biologis dan debat DMS diulas lebih tajam pada Bab 16D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori atmosfer H2/He sub-Neptunus Bab 2E dengan uji klaim biosignature Bab 16.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. et al. (2023), ApJL, 956, L13 (sebagaimana dirujuk dalam literatur K2-18 b 2023–2025).</p>
</details>
<details>
<summary><h3>E. Batas Presisi, Saturasi Detektor, dan Perbandingan HST/Spitzer</h3></summary>
<p><strong>Brief:</strong> Menilai lantai derau sistematis (noise floor) yang membatasi penggabungan puluhan transit JWST.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan kinerja fotometrik HST/Spitzer terhadap JWST dan menghitung batas deteksi realistis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan cakupan spektral dan stabilitas termal: HST (0,3–1,7 μm, terputus gerhana Bumi), Spitzer (fotometri 3,6/4,5 μm), JWST (0,6–12+ μm kontinu di L2)</li>
<li>Konsep lantai derau sistematis (noise floor) sekitar 10–30 ppm pada pengamatan JWST</li>
<li>Batasan praktis pengamatan planet berbatu kecil di sekitar katai-M akibat derau bintang dan lantai derau instrumen</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketidakpastian efektif gabungan σ_eff = √(σ_foton^2 / N + σ_floor^2).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung jumlah transit maksimum efektif ketika σ_foton / √N mendekati σ_floor.</li>
<li>Ingat bahwa menambah transit melebihi titik jenuh tersebut tidak lagi menurunkan galat secara signifikan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Apabila σ_foton = 60 ppm per transit dan σ_floor = 20 ppm, maka 1 transit memberi σ_eff = 63,2 ppm, 4 transit memberi 36,1 ppm, 9 transit memberi 28,3 ppm, tetapi 100 transit pun tetap tertahan di ~20,9 ppm. Latihan: Mengapa target planet berbatu dengan sinyal CO2 25 ppm akan sangat menantang bahkan untuk teleskop sekelas JWST?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proyeksi anggaran maupun jadwal peluncuran misi masa depan.</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan transmisi ruang angkasa dan mengantar pembaca menuju spektroskopi emisi termal Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memproyeksikan SNR 100 transit dengan rumus √N murni tanpa memasukkan lantai derau sistematis instrumen maupun variabilitas bintang.</p>
<p><strong>Sumber:</strong> Greene, T. P. et al. (2016), ApJ, 817, 17; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Spektroskopi Emisi Termal dan Gerhana Sekunder</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengalihkan fokus dari terminator ke sisi siang planet menggunakan okultasi sekunder, mencakup kontras fluks F_p/F_*, suhu kecerahan, inversi termal (stratosfer), penyerap optik TiO/VO dan H-minus, serta sinergi emisi-transmisi.</p>
<details>
<summary><h3>A. Geometri Okultasi dan Kontras Fluks Planet-Bintang</h3></summary>
<p><strong>Brief:</strong> Menurunkan hubungan antara kedalaman gerhana sekunder dengan suhu radiatif sisi siang planet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kedalaman okultasi sekunder pada panjang gelombang inframerah menggunakan pendekatan benda hitam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengukuran selisih fluks tepat sebelum/sesudah planet menghilang di belakang cakram bintang (φ = 0,5)</li>
<li>Skala kontras fluks F_p/F_* yang meningkat tajam dari optik (~10^-6) ke inframerah-tengah (~10^-3)</li>
<li>Waktu okultasi t_sec sebagai pengukur langsung eksentrisitas orbit e cos ω</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kontras emisi F_p(λ)/F_*(λ) = (R_p/R_*)^2 × [B_λ(T_p) / B_λ(T_*)], dengan fungsi Planck B_λ(T) = (2hc^2/λ^5) / [exp(hc / λ k_B T) − 1].</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pada limit Rayleigh-Jeans (λ besar, hc ≪ λ k_B T), sederhanakan menjadi F_p/F_* ≈ (R_p/R_*)^2 × (T_p/T_*).</li>
<li>Untuk inframerah dekat (<5 μm), wajib gunakan fungsi Planck lengkap agar tidak menghasilkan bias besar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Jupiter panas (R_p/R_* = 0,12, T_p = 1.500 K, T_* = 5.800 K) memiliki kontras limit Rayleigh-Jeans ≈ 0,0144 × (1.500/5.800) ≈ 3.720 ppm. Namun di 2,0 μm, eksponensial Wien menekan rasio Planck jauh di bawah angka tersebut. Latihan: Mengapa planet berbatu hangat (500 K) lebih mudah diamati melalui okultasi sekunder di MIRI 15 μm daripada di NIRSpec 2 μm?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas metode deteksi kecepatan radial untuk menghitung eksentrisitas e (milik Buku 19).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi geometri transit primer Bab 1A dan menjadi dasar pengukuran suhu kecerahan subbab B.</p>
<p><strong>Sumber:</strong> Deming, D. et al. (2005), Nature, 434, 740-743; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>B. Pengukuran Suhu Kecerahan dan Struktur Vertikal P–T</h3></summary>
<p><strong>Brief:</strong> Mengonversi spektrum emisi termal menjadi pemetaan suhu sebagai fungsi tekanan atmosfer (fungsi kontribusi).</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bagaimana panjang gelombang berbeda menyampling kedalaman tekanan berbeda di atmosfer sisi siang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep suhu kecerahan T_b(λ) yang mewakili suhu efektif lapisan pada kedalaman optik nadir τ ≈ 2/3</li>
<li>Pada jendela transparan (opasitas rendah), radiasi lolos dari lapisan dalam panas; pada pita serapan kuat, radiasi berasal dari lapisan atas lebih dingin</li>
<li>Bentuk fungsi kontribusi vertikal (contribution function) untuk tiap saluran panjang gelombang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan suhu kecerahan: B_λ(T_b) = [F_p(λ)/F_*(λ)] × (R_*/R_p)^2 × B_λ(T_*).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Balikkan fungsi Planck terhadap F_p(λ) yang diukur untuk memperoleh kurva T_b(λ).</li>
<li>Bandingkan T_b(λ) di pusat pita H2O/CO2 terhadap jendela kontinum guna menilai gradien suhu vertikal dT/d(ln P).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bila T_b pada jendela kontinum 1,6 μm adalah 1.700 K tetapi di pusat pita H2O 1,4 μm turun menjadi 1.350 K, hal itu menunjukkan suhu menurun terhadap ketinggian (gradien negatif, tanpa inversi termal). Latihan: Bagaimana spektrum T_b(λ) tampak jika seluruh atmosfer sisi siang bersifat isotermal?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi vertikal 1D sisi siang; variasi longitudinal diulas di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat untuk memahami tanda inversi termal pada subbab C.</p>
<p><strong>Sumber:</strong> Madhusudhan, N., & Seager, S. (2009), ApJ, 707, 24-39; Line, M. R. et al. (2013), ApJ, 775, 137 (arXiv:1304.5561).</p>
</details>
<details>
<summary><h3>C. Inversi Termal (Stratosfer) pada Atmosfer Teriradiasi Kuat</h3></summary>
<p><strong>Brief:</strong> Menganalisis pembalikan profil suhu (dT/dz > 0) yang mengubah pita serapan menjadi pita emisi terang.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan tanda spektral emisi dari pita serapan pada gerhana sekunder.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme pembentukan stratosfer: penyerap optik/UV kuat memanaskan lapisan atas pada tekanan mbar</li>
<li>Ketika T meningkat terhadap ketinggian, pita molekul kuat (H2O, CO, CO2) memancarkan fluks lebih tinggi dari kontinum</li>
<li>Kasus klasik perdebatan inversi termal HD 209458 b hingga penemuan inversi tegas pada Jupiter ultra-panas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gradien suhu vertikal dT/d(ln P) < 0 menandakan adanya inversi termal (suhu naik ke arah tekanan lebih kecil).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa apakah T_b di pusat pita CO 4,7 μm atau H2O 2,7 μm lebih tinggi daripada kontinum di sekitarnya.</li>
<li>Pastikan pita emisi tidak disalahartikan sebagai penurunan kontinum akibat ketidaktelitian pemodelan spektrum bintang F_*.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Jupiter ultra-panas bersuhu >2.200 K, spektrum emisi sisi siang memperlihatkan fitur CO pada 4,7 μm dan H2O yang memuncak di atas kontinum, menandakan lapisan stratosfer yang ratusan kelvin lebih panas dari lapisan di bawahnya. Latihan: Gambarkan secara kualitatif beda bentuk spektrum emisi F_p/F_* untuk planet berinversi vs tanpa inversi.</p>
<h4>Batas Cakupan</h4>
<p>Pendalaman dinamika radiatif murni perhitungan GCM 3D berada di luar ruang lingkup subbab ini.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan erat dengan kajian penyerap optik TiO/VO dan H-minus pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan suatu planet tidak memiliki uap air hanya karena pita 1,4 μm tampak datar, padahal suhu sisi siang bisa hampir isotermal.</p>
<p><strong>Sumber:</strong> Madhusudhan, N., & Seager, S. (2009), ApJ, 707, 24-39; Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508.</p>
</details>
<details>
<summary><h3>D. Penyerap Optik Tinggi (TiO/VO) dan H-minus pada Jupiter Ultra-Panas</h3></summary>
<p><strong>Brief:</strong> Menjelaskan agen fisik pemicu inversi termal dan penekan fitur air pada sisi siang ekstrem.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan peran oksida logam (TiO/VO) serta opasitas ion hidrogen negatif (H^−) dalam membentuk spektrum emisi ultra-panas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pita serapan elektronik kuat TiO dan VO di rentang optik yang menangkap sebagian besar energi iradiasi bintang</li>
<li>Disosiasi termal H2O menjadi OH + H dan H2 menjadi 2 H yang memicu terbentuknya ion H^−</li>
<li>Opasitas terikat-bebas (bound-free) dan bebas-bebas (free-free) H^− meratakan kontinum inframerah dekat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ambang termal disosiasi signifikan H2O dan H2 pada tekanan mbar umumnya dimulai di atas T ≈ 2.200–2.500 K.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi rasio kelimpahan TiO/VO dan keberadaan perangkap dingin sisi malam (cold trap) yang dapat mengendapkan TiO keluar dari atmosfer atas.</li>
<li>Sertakan opasitas H^− dan disosiasi kimia saat memodelkan spektrum sisi siang planet ber-T_eq > 2.000 K.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada planet ultra-panas sisi siang 2.700 K, model yang mengabaikan opasitas H^− memprediksi pita H2O yang jauh terlalu dalam dibanding pengamatan sebenarnya; penyertaan disosiasi H2O + opasitas H^− mendamaikan data. Latihan: Mengapa TiO dapat berada di atmosfer atas planet 2.400 K tetapi hilang pada planet 1.500 K?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas evolusi kimiawi pembentukan bintang tipe awal yang menyinari planet.</p>
<h4>Keterkaitan</h4>
<p>Terhubung ke bahasan logam atomik ultra-panas di Bab 4C dan korelasi silang di Bab 12.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Line, M. R. et al. (2013), ApJ, 775, 137.</p>
</details>
<details>
<summary><h3>E. Sinergi Spektrum Emisi dengan Transmisi</h3></summary>
<p><strong>Brief:</strong> Menggabungkan dua jendela pengamatan berbeda untuk mengunci komposisi kimia dan memecah degenerasi awan.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan keuntungan ilmiah menggabungkan data transmisi terminator dan emisi sisi siang pada satu planet target.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Awan tinggi di terminator meredam transmisi namun sisi siang panas sering kali bebas awan sehingga emisi tetap berfitur</li>
<li>Kombinasi keduanya mengukur gradien kimia dan suhu antara zona siang dan zona terminator</li>
<li>Mempersempit rasio C/O dan metalitas jauh melampaui kemampuan satu metode tunggal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Likelihood gabungan L_gab = L_transmisi(θ) × L_emisi(θ) dengan parameter bersama seperti [M/H] dan C/O.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pastikan model gabungan mengizinkan profil P–T terpisah bagi terminator dan sisi siang sambil tetap berbagi parameter komposisi bulk bila diasumsikan tercampur baik.</li>
<li>Uji keselarasan kelimpahan H2O/CO2 antara hasil transmisi dan emisi; selisih tajam menjadi tanda dinamika 3D atau disosiasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada GJ 1214 b yang spektrum transmisinya datar akibat awan tinggi, pengamatan emisi inframerah menengah dapat mengukur panas sisi siang langsung dan membantu memisahkan komposisi metalitas tinggi dari awan reflektif. Latihan: Sebutkan dua parameter yang jauh lebih ketat terkendala bila suatu Jupiter panas memiliki data JWST transmisi dan emisi sekaligus.</p>
<h4>Batas Cakupan</h4>
<p>Pengembangan retrieval 3D penuh dilanjutkan di Bab 11E.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10 dan menjembatani pembaca menuju pemetaan longitudinal kurva fase di Bab 11.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Kreidberg, L. et al. (2014), Nature, 505, 69-72.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kurva Fase Spektroskopik dan Sirkulasi 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi struktur tiga dimensi atmosfer planet terkunci pasang surut melalui kurva fase sepanjang orbit, superrotasi khatulistiwa, asimetri terminator fajar-senja, dan bias pemodelan 1D.</p>
<details>
<summary><h3>A. Variasi Fluks Terhadap Fase Orbit dan Peta Longitudinal</h3></summary>
<p><strong>Brief:</strong> Memetakan bagaimana kontras suhu sisi siang-malam termanifestasi sebagai kurva sinusoid halus sepanjang satu periode orbit.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengekstrak amplitudo variasi siang-malam dan pergeseran fase puncak kecerahan dari kurva fase inframerah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Planet berperiode pendek terkunci secara pasang surut (tidally locked): satu belahan selalu menghadap bintang</li>
<li>Pemetaan longitudinal (eclipse mapping) dari variasi fluks F_p(φ) pada 0 ≤ φ < 1</li>
<li>Perhitungan efisiensi redistribusi panas ε_red antara sisi siang dan sisi malam</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model harmonik orde pertama F_p(φ)/F_* = F_0 + C_1 cos(2π φ) + S_1 sin(2π φ), dengan amplitudo A = √(C_1^2 + S_1^2) dan offset fase δφ = arctan2(S_1, C_1) / (2π).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Cocokkan kurva fase bersih dari sistematika detektor untuk memperoleh F_siang (φ = 0,5) dan F_malam (φ = 0).</li>
<li>Hitung rasio redistribusi T_malam / T_siang: nilai mendekati 1 menandakan redistribusi sangat efisien, sedangkan nilai rendah menandakan radiasi lebih cepat dari adveksi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika puncak kurva fase terjadi pada φ = 0,43 (lebih awal daripada okultasi sekunder φ = 0,50), maka titik panas planet tergeser sebesar 0,07 × 360° ≈ 25,2° ke arah timur dari titik sub-bintang. Latihan: Jelaskan mengapa amplitudo kurva fase Jupiter ultra-panas umumnya jauh lebih besar daripada Jupiter hangat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas evolusi penguncian pasang surut (tidal locking) secara mekanika langit (ranah Buku 23).</p>
<h4>Keterkaitan</h4>
<p>Memperluas konsep emisi sisi siang Bab 10 menjadi dimensi longitudinal.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Greene, T. P. et al. (2016), ApJ, 817, 17.</p>
</details>
<details>
<summary><h3>B. Pergeseran Titik Panas dan Superrotasi Khatulistiwa</h3></summary>
<p><strong>Brief:</strong> Menjelaskan dinamika angin global yang menggeser puncak termal ke arah timur pada planet terkunci pasang surut.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami mekanisme gelombang ekuatorial Rossby-Kelvin yang memicu jet angin superrotasi ke timur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemanasan tidak merata antara sisi siang dan malam memicu gelombang planetary-scale stasioner</li>
<li>Transportasi momentum sudut ke khatulistiwa membentuk jet angin superrotasi timur berkecepatan beberapa km s^-1</li>
<li>Kompetisi antara skala waktu radiatif τ_rad dan skala waktu advektif τ_adv = R_p / v_wind</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio skala waktu κ_dyn = τ_rad / τ_adv; bila τ_rad ≪ τ_adv, energi langsung dipancarkan sebelum angin sempat menggesernya.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan offset fase pada dua panjang gelombang berbeda: panjang gelombang yang menyampling tekanan lebih tinggi (τ_rad pendek) cenderung memiliki offset lebih kecil.</li>
<li>Cocokkan kecepatan angin model GCM terhadap pengukuran pergeseran Doppler langsung (Bab 12D).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada planet ber-R_p = 8 × 10^7 m dengan angin khatulistiwa v_wind = 4 km s^-1, skala waktu advektif τ_adv ≈ 2 × 10^4 s (~5,6 jam). Di tekanan 1 bar tempat τ_rad jauh lebih panjang, angin membawa panas jauh ke sisi malam. Latihan: Apa yang terjadi pada offset titik panas jika suhu atmosfer dinaikkan drastis hingga τ_rad turun seperti T^-3?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi observasional; solusi persamaan primitif hidrodinamika 3D GCM di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penyebab fisis langsung asimetri terminator fajar-senja yang diuraikan pada subbab C.</p>
<p><strong>Sumber:</strong> Sing, D. K. et al. (2016), Nature, 529, 59-62; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>C. Perbedaan Terminator Fajar dan Senja pada Spektrum Transmisi</h3></summary>
<p><strong>Brief:</strong> Menganalisis dampak asimetri suhu dan kimia antara tepi pagi (dingin) dan tepi sore (panas) terhadap bentuk kurva transit.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali perbedaan tanda ingress vs egress yang memisahkan spektrum terminator fajar dan senja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Angin superrotasi timur mengangkut udara panas ke terminator senja (egress) dan udara dingin ke terminator fajar (ingress)</li>
<li>Konsekuensi fisis: terminator senja memiliki tinggi skala H lebih besar (lebih mengembang) dan cenderung lebih jernih dari kondensat</li>
<li>Sinyal perbedaan radius ingress-egress terukur sebagai sedikit pergeseran waktu tengah transit atau bentuk kurva asimetris</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Radius efektif rata-rata terminator R_p(λ) ≈ ½ [R_fajar(λ) + R_senja(λ)] dalam hampiran pertama.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pisahkan pemodelan ingress (memindai tepi depan/fajar) dan egress (tepi belakang/senja) bila SNR memungkinkan.</li>
<li>Periksa apakah selisih suhu terminator memicu perbedaan pita H2O atau keberadaan awan hanya di satu belahan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika terminator senja bersuhu 1.400 K dan fajar 900 K pada atmosfer H2/He, tinggi skala senja sekitar 1,56 kali lebih tinggi daripada fajar sehingga menghasilkan jari-jari tampak yang tidak simetris selama transit. Latihan: Mengapa perbedaan fajar-senja lebih mudah dideteksi dengan spektrum JWST NIRSpec/G395H berpresisi tinggi dibanding data optik lama?</p>
<h4>Batas Cakupan</h4>
<p>Rincian kode transfer radiasi 3D penuh berada di luar kebutuhan buku pengantar ini.</p>
<h4>Keterkaitan</h4>
<p>Mengoreksi asumsi simetri bola 1D dari Bab 2A dan Bab 3A.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508.</p>
</details>
<details>
<summary><h3>D. Transportasi Vertikal dan Pendistribusian Awan dari Sisi Malam</h3></summary>
<p><strong>Brief:</strong> Menghubungkan sirkulasi atmosfer 3D dengan kehadiran awan dan kabut di terminator.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bagaimana awan yang terbentuk di sisi malam yang dingin terbawa angin ke wilayah pengamatan transmisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sirkulasi global mengangkut gas kondensabel dari sisi siang panas ke sisi malam dingin hingga mengembun menjadi awan</li>
<li>Angin timur membawa awan tersebut melintasi terminator fajar menuju sisi siang tempat ia perlahan menguap</li>
<li>Pencampuran vertikal menahan partikel aerosol agar tidak langsung mengendap ke lapisan dalam akibat gravitasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan pengendapan Stokes/terminal partikel v_settle vs kecepatan gerak naik atmosfer w ≈ K_zz / H.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan kurva P–T sisi malam terhadap sisi siang untuk memprediksi keberadaan 'awan dingin' pada terminator fajar.</li>
<li>Gunakan parameter fraksi tutupan awan f_cloud dalam model transmisi sebagai cerminan ketidakseragaman 3D tersebut.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sing et al. (2016) menyoroti bahwa superrotasi khatulistiwa ke arah timur memungkinkan awan yang mengembun di sisi malam diangkut ke terminator sehingga memperkuat sinyal aerosol bahkan pada planet yang sisi siangnya cukup panas. Latihan: Mengapa terminator fajar cenderung lebih berawan dibandingkan terminator senja pada Jupiter panas?</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan kualitatif-konseptual; pemodelan mikrofisika awan 3D memerlukan simulasi superkomputer.</p>
<h4>Keterkaitan</h4>
<p>Memperkaya pemahaman kondensat Bab 6E dengan konteks dinamika global.</p>
<p><strong>Sumber:</strong> Sing, D. K. et al. (2016), Nature, 529, 59-62 (doi:10.1038/nature16068).</p>
</details>
<details>
<summary><h3>E. Efek Bias Pemodelan 1D pada Atmosfer Planet 3D</h3></summary>
<p><strong>Brief:</strong> Mengevaluasi kesalahan sistematis yang timbul ketika model retrieval 1D isotermal diterapkan pada spektrum planet dengan gradien suhu ekstrem.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali gejala bias suhu rendah dan bias kelimpahan palsu akibat mengabaikan variasi 3D.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Retrieval 1D dapat mengkompensasi perbedaan suhu terminator fajar-senja dengan menaikkan metalitas atau menurunkan suhu rata-rata</li>
<li>Potensi munculnya estimasi rasio C/O palsu dari campuran kimia heterogen sisi siang-terminator</li>
<li>Mitigasi praktis menggunakan parameterisasi dua-sektor (pagi/sore atau jernih/berawan) pada retrieval</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selisih parameter bias Δθ = θ_retrieval_1D − θ_rata-rata_3D.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Lakukan uji injeksi-pemulihan (injection-recovery): bangkitkan spektrum sintetis dari model 3D lalu jalankan retrieval 1D untuk mengukur besaran bias.</li>
<li>Bandingkan bukti Bayesian Δ ln Z antara model terminator seragam 1D dan model 2-sektor asimetris.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada planet ultra-panas dengan satu belahan ber-H2O utuh dan belahan lain terdisosiasi menjadi OH/H, pencocokan 1D tunggal sering memberikan estimasi kelimpahan H2O maupun suhu yang melenceng beberapa ratus kelvin. Latihan: Tanda residual spektral apakah yang patut dicurigai sebagai indikasi kegagalan hampiran 1D isotermal?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas kode simulasi hidrodinamika 3D lengkap.</p>
<h4>Keterkaitan</h4>
<p>Menjadi peringatan metodologis krusial sebelum masuk ke retrieval Bayesian di Bab 14.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; MacDonald, R. J., & Madhusudhan, N. (2017), MNRAS, 469, 1979.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Spektroskopi Resolusi Tinggi dan Korelasi Silang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik deteksi langsung garis molekul individu dari observatorium berbasis darat (R ≈ 25.000–100.000) dengan memanfaatkan pergeseran Doppler planet untuk memisahkan sinyal atmosfer dari garis telurik Bumi.</p>
<details>
<summary><h3>A. Prinsip Pergeseran Doppler Planet dan Pemisahan Garis Telurik</h3></summary>
<p><strong>Brief:</strong> Menjelaskan bagaimana gerak orbital cepat planet memisahkan ribuan garis serapan planet dari garis diam bintang dan atmosfer Bumi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pergeseran kecepatan radial planet selama transit dan membedakannya dari laju gerak telurik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kecepatan orbital Jupiter panas mencapai v_p ~ 150 km s^-1, berubah cepat sebesar puluhan km s^-1 selama transit</li>
<li>Garis telurik Bumi bersifat hampir stasioner (v_tel ≈ 0) dan garis bintang bergerak sangat lambat (~0,1 km s^-1)</li>
<li>Keunggulan resolusi tinggi (R ~ 50.000–100.000): ribuan garis molekul terpisah dan dapat dijumlahkan secara koheren</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan radial planet v_p(φ) = K_p sin(2π φ) + v_sys − v_bary(t), dengan K_p = (2π a / P) sin i.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung perubahan kecepatan Δv_p selama transit dari fase −φ_1 sampai +φ_1.</li>
<li>Bandingkan Δv_p terhadap lebar satu piksel resolusi spektrograf Δv_res = c / R; syarat sukses adalah Δv_p ≫ Δv_res.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jupiter panas dengan periode P = 3,5 hari dan K_p = 140 km s^-1 berubah kecepatan sekitar 44 km s^-1 selama transit berdurasi total 0,05 fase (±0,025 fase). Pada spektrograf R = 100.000 (Δv_res = 3 km s^-1), garis planet melintasi ~15 elemen resolusi sementara garis telurik tetap diam. Latihan: Mengapa teknik ini sangat sulit diterapkan pada planet berperiode panjang (P = 365 hari, K_p ≈ 30 km s^-1)?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas konstruksi optik spektrograf echelle darat (ranah Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Menjadi perluasan resolusi tinggi terhadap spektrum transmisi resolusi rendah Bab 2–5.</p>
<p><strong>Sumber:</strong> Snellen, I. A. G. et al. (2010), Nature, 465, 1049; Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508.</p>
</details>
<details>
<summary><h3>B. Reduksi Deret Waktu Spektral: Penghapusan Telurik dan Alignment Sub-Piksel</h3></summary>
<p><strong>Brief:</strong> Menguraikan langkah pascapemrosesan matriks spektrum waktu (wavelength × time) sebelum korelasi silang.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan urutan pembersihan piksel buruk, penyelarasan sub-piksel, dan penghapusan garis telurik berbasis matriks.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koreksi kolom dan piksel buruk (outlier >5σ) menggunakan interpolasi terhadap piksel tetangga yang sehat</li>
<li>Penyelarasan sub-piksel antar-bingkai menggunakan korelasi silang terhadap spektrum referensi malam pengamatan</li>
<li>Penghapusan komponen telurik stasioner dan bintang menggunakan SVD/PCA atau algoritma SYSREM</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks deret waktu spektral S(t_i, λ_j); pergeseran sub-piksel Δx diperoleh dari puncak fungsi Gaussian pada korelasi silang antar-bingkai.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Koreksi piksel buruk secara iteratif (misalnya 3–5 iterasi) agar tidak memunculkan puncak palsu pada CCF.</li>
<li>Terapkan alignment sub-piksel dengan interpolasi linear/kubik ke kerangka telurik bingkai pertama sebelum menjalankan penghapusan PCA/SYSREM.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada pemrosesan spektrum waktu inframerah resolusi tinggi, sekitar ~0,2% piksel biasanya teridentifikasi sebagai outlier 5σ akibat sinar kosmik atau cacat detektor; menyaringnya secara tepat mencegah distorsi pada langkah penghapusan telurik berikutnya. Latihan: Apa bahayanya bila jumlah komponen PCA yang dihapus terlalu banyak?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip pengolahan data deret waktu; detail bahasa pemrograman skrip reduksi tidak diuraikan.</p>
<h4>Keterkaitan</h4>
<p>Menghasilkan matriks residu bersih yang siap masuk ke algoritma korelasi silang di subbab C.</p>
<p><strong>Sumber:</strong> Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508; van Sluijs, L. et al. (2023), MNRAS, 522, 2145-2170 (doi:10.1093/mnras/stad1103).</p>
</details>
<details>
<summary><h3>C. Fungsi Korelasi Silang (CCF) dan Peta Kecepatan Kp–vsys</h3></summary>
<p><strong>Brief:</strong> Menjelaskan penggabungan koheren ribuan garis spektral lemah menjadi satu puncak deteksi tajam.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung fungsi korelasi silang dan membaca peta signifikansi SNR pada bidang (K_p, v_sys).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembangkitan templat model spektrum resolusi tinggi (LBL) untuk satu spesies tertentu (CO, H2O, CH4, Fe)</li>
<li>Pergeseran templat sepanjang grid kecepatan v_shift dan perhitungan koefisien korelasi Pearson per bingkai</li>
<li>Penjumlahan CCF sepanjang lintasan orbit kandidat (K_p, v_sys) membentuk peta sinyal 2D</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>CCF(t, v) = Σ_j [r(t, λ_j) − r̄] [m(λ_j(1+v/c)) − m̄] / √(Σ [r − r̄]^2 Σ [m − m̄]^2); SNR = [CCF_puncak − μ_luar] / σ_luar.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Uji berbagai kombinasi (K_p, v_sys) untuk membentuk peta 2D dan pastikan puncak terkuat jatuh tepat di nilai kecepatan orbit yang diketahui.</li>
<li>Lakukan uji injeksi sinyal sintetis untuk memastikan penghapusan telurik tidak merusak bentuk CCF asli.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Penggabungan N_garis = 1000 garis molekul identik meningkatkan SNR sebesar faktor √1000 ≈ 31,6 dibanding mencari satu garis tunggal, sehingga sinyal sangat lemah (<10^-4) pun dapat terdeteksi dari darat. Latihan: Jika puncak peta (K_p, v_sys) muncul pada K_p = 0 km s^-1 dan v_sys = 0 km s^-1, komponen apakah yang sebenarnya sedang terdeteksi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada CCF klasik; konversi CCF ke fungsi likelihood Bayesian dibahas pada subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi metode inti di balik deteksi CO Snellen et al. (2010) pada subbab D.</p>
<p><strong>Sumber:</strong> Snellen, I. A. G. et al. (2010), Nature, 465, 1049; Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508.</p>
</details>
<details>
<summary><h3>D. Deteksi CO pada HD 209458 b dan Pengukuran Angin Ketinggian Tinggi</h3></summary>
<p><strong>Brief:</strong> Menelaah studi klasik pertama deteksi langsung molekul inframerah berbasis darat sekaligus pengukuran angin planet.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menafsirkan pergeseran biru (blueshift) sinyal CCF sebagai ukuran langsung kecepatan angin siang-ke-malam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengamatan VLT/CRIRES pada pita CO 2,3 μm selama transit HD 209458 b (Snellen et al. 2010)</li>
<li>Pengukuran langsung gerak orbit K_p yang membuka cara penentuan massa absolut planet</li>
<li>Temuan pergeseran biru ~2 km s^-1 pada puncak CCF sebagai bukti angin ketinggian tinggi dari sisi siang ke malam</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pergeseran kecepatan puncak Δv_wind = v_CCF_puncak − v_sys; nilai negatif menunjukkan aliran gas menuju pengamat (siang → malam saat transit).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan nilai K_p dari CCF terhadap prediksi dari periode P, massa bintang M_*, dan hukum Kepler.</li>
<li>Evaluasi apakah pergeseran negatif v_CCF melebihi ketidakpastian v_sys bintang induk sebelum mengklaim angin.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sinyal CO pada HD 209458 b memperlihatkan pergeseran biru sekitar −2 km s^-1 saat transit, sesuai dengan prediksi aliran angin siang-ke-malam yang kuat di tekanan milibar. Latihan: Mengapa gas yang mengalir dari sisi siang menuju sisi malam menghasilkan pergeseran biru tepat ketika planet berada di antara bintang dan pengamat?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas metode pengukuran rotasi bintang maupun efek Rossiter-McLaughlin (ranah Buku 19).</p>
<h4>Keterkaitan</h4>
<p>Memberikan verifikasi empiris langsung bagi model angin 3D yang dibahas pada Bab 11B.</p>
<p><strong>Sumber:</strong> Snellen, I. A. G. et al. (2010), Nature, 465, 1049 (doi:10.1038/nature09111).</p>
</details>
<details>
<summary><h3>E. Penggabungan Data Resolusi Rendah (LRS) dan Resolusi Tinggi (HRS)</h3></summary>
<p><strong>Brief:</strong> Memadukan kekuatan kontinum luas ruang angkasa (HST/JWST) dengan ketajaman inti garis darat (VLT/ESPRESSO/CRIRES+).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa penggabungan LRS + HRS memecah degenerasi awan dan kelimpahan yang gagal diselesaikan salah satu metode saja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>LRS sensitif terhadap kontinum, awan/haze, dan tinggi skala rata-rata namun mengalami tumpang tindih pita</li>
<li>HRS tidak sensitif terhadap kontinum (hilang saat penghapusan telurik) tetapi sangat tajam mengidentifikasi garis molekul spesifik dan kecepatan angin</li>
<li>Kerangka likelihood gabungan (CCF-to-logL) dalam satu retrieval terpadu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Log-likelihood total ln L_total = ln L_LRS + ln L_HRS.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pastikan model forward LRS dan HRS menggunakan parameter atmosfer bersama (kelimpahan spesies, profil P–T) tetapi memperhitungkan resolusi dan efek pemrosesan data masing-masing.</li>
<li>Gunakan data HRS untuk mengunci spesies ambigu (seperti CO vs CO2 atau jejak minor) lalu biarkan LRS mengunci tingkat awan dan metalitas.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kasus Jupiter panas yang sebagian tertutup awan tipis, LRS hanya melihat fitur H2O teredam, sementara HRS menembus di atas dek awan melalui inti garis tajam pada tekanan mikrobar, mengonfirmasi kelimpahan gas secara tegas. Latihan: Informasi fisik apa yang hilang dari data HRS saat langkah normalisasi kontinum dan penghapusan PCA dijalankan?</p>
<h4>Batas Cakupan</h4>
<p>Implementasi teknis perangkat lunak gabungan spesifik berada di luar lingkup bab ini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan spektroskopi darat Bab 12 dengan retrieval Bayesian komprehensif Bab 14.</p>
<p><strong>Sumber:</strong> Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Atmosfer Atas, Escape Hidrodinamik, dan Garis Helium</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindai lapisan teratas atmosfer planet (termosfer dan eksosfer) tempat radiasi ekstrem UV bintang memicu kehilangan massa hidrodinamik, menggunakan diagnostik Lyman-alfa dan triplet metastabil He I 1083 nm.</p>
<details>
<summary><h3>A. Pemanasan Fotoevaporasi dan Struktur Termosfer/Eksosfer</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mekanisme penyerapan foton EUV/X-ray yang memanaskan gas atmosfer atas hingga mencapai kecepatan lepas.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan kehilangan massa Jeans (termal partikel tunggal) dari escape hidrodinamik (aliran fluida kolektif).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyerapan foton berenergi tinggi (XUV, λ < 91,2 nm) oleh atom H dan He pada tekanan nanobar–mikrobar</li>
<li>Suhu termosfer melonjak hingga 5.000–10.000 K sehingga atmosfer mengembang melampaui radius Roche</li>
<li>Estimasi laju kehilangan massa berbasis batas energi (energy-limited escape)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju kehilangan massa energy-limited: Ṁ = (η π R_p^3 F_XUV) / (G M_p K_tide), dengan η efisiensi pemanasan (~0,1–0,3) dan K_tide faktor koreksi pasang surut.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung parameter Jeans λ_J = G M_p m / (k_B T R_p): bila λ_J ≲ 2–3, aliran hidrodinamik (blow-off) terjadi.</li>
<li>Bandingkan energi total radiasi XUV yang diterima selama hidup bintang terhadap energi ikat gravitasi selubung gas.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Planet Jupiter panas yang menerima F_XUV = 5 × 10^4 erg s^-1 cm^-2 (50 W m^-2) dengan η = 0,15 dan R_p = 1,2 R_J mengalami kehilangan massa orde 10^10–10^11 g s^-1 (10^7–10^8 kg s^-1). Latihan: Mengapa sub-Neptunus lebih rentan kehilangan seluruh selubung H2/He dibanding Jupiter panas pada jarak orbit sama?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fisika dasar atmosfer atas; dampak evolusioner jangka panjang pada populasi radius planet dibahas di Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pengantar langsung bagi diagnostik Lyman-alfa (subbab B) dan He I 1083 nm (subbab C).</p>
<p><strong>Sumber:</strong> Spake, J. J. et al. (2018), Nature, 557, 68-70; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>B. Diagnostik Garis Lyman-alfa dan Absorpsi Medium Antarbintang</h3></summary>
<p><strong>Brief:</strong> Membahas kekuatan serta kendala utama pengamatan transit ultraviolet pada garis hidrogen Lyman-α (121,57 nm).</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa inti garis Ly-α hilang diserap gas hidrogen antarbintang sehingga pengamatan harus bertumpu pada sayap garis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kedalaman transit Ly-α dapat mencapai 10–50%—jauh melampaui transit optik 1–2%—karena awan hidrogen raksasa</li>
<li>Absorpsi kuat oleh hidrogen netral medium antarbintang (ISM) menutupi rentang ±50–100 km s^-1 di sekitar inti garis</li>
<li>Penambahan emisi geokorona Bumi yang membatasi presisi pada bagian inti spektrum HST/STIS</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penampang serapan resonansi Ly-α pada 121,567 nm; kecepatan pergeseran Doppler sayap biru/merah yang lolos dari serapan ISM.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hanya analisis fluks pada sayap biru (−200 sampai −50 km s^-1) dan sayap merah (+50 sampai +200 km s^-1) yang bebas serapan ISM.</li>
<li>Bandingkan durasi transit Ly-α terhadap transit optik untuk mengukur ukuran ekor hidrogen asimetris.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengamatan Ly-α pada planet sub-Neptunus panas menunjukkan peredupan asimetris besar pada sayap biru yang berlangsung berjam-jam setelah akhir transit optik, menandakan ekor gas yang didorong angin bintang. Latihan: Mengapa teleskop luar angkasa mutlak diperlukan untuk pengamatan garis Ly-α?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas fisika medium antarbintang secara luas (ranah rumpun Galaksi dan Medium Antarbintang).</p>
<h4>Keterkaitan</h4>
<p>Mengungkap keterbatasan UV yang dijawab oleh penanda inframerah helium pada subbab C.</p>
<p><strong>Sumber:</strong> Spake, J. J. et al. (2018), Nature, 557, 68-70; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>C. Triplet Metastabil Helium (He I 1083 nm) sebagai Pelacak Erosi Atmosfer</h3></summary>
<p><strong>Brief:</strong> Menganalisis terobosan pengamatan erosi atmosfer di inframerah dekat yang bebas absorpsi medium antarbintang.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan pembentukan tingkat metastabil helium 2^3S dan keunggulan observasi triplet 1083 nm dari ruang angkasa maupun darat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga komponen garis triplet: 1082,909 nm, 1083,025 nm, dan 1083,034 nm</li>
<li>Bebas absorpsi ISM dan dapat diamati secara beresolusi tinggi oleh spektrograf darat (misalnya CARMENES, NIRSPEC) maupun HST/JWST</li>
<li>Ketergantungan populasi tingkat metastabil pada rasio radiasi EUV pengion terhadap radiasi mid-UV (λ < 260 nm) pemecah keadaan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kedalaman serapan ekstra ΔD_He = D(1083 nm) − D_kontinum; waktu hidup keadaan metastabil He I 2^3S sangat panjang (sekitar 2,2 jam).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Periksa rasio fluks bintang F_EUV / F_midUV: bintang tipe-K biasanya menghasilkan rasio paling ideal untuk mempopulasi He I 2^3S.</li>
<li>Pisahkan garis helium planet dari garis helium atas atmosfer Bumi (airglow) menggunakan pergeseran Doppler orbital.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Spake et al. (2018) pertama kali mendeteksi atmosfer menguap melalui triplet He I 1083 nm pada WASP-107 b memakai HST/WFC3, membuka era pelacakan erosi atmosfer dari darat dengan presisi tinggi. Latihan: Mengapa bintang katai-K aktif menjadi inang terbaik untuk mendeteksi He I 1083 nm dibanding bintang tipe-A panas?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fisika spektroskopi garis; simulasi magnetohidrodinamika ekor plasma dibahas ringkas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teknik resolusi tinggi Bab 12 dengan fenomena kehilangan massa subbab A.</p>
<p><strong>Sumber:</strong> Spake, J. J. et al. (2018), Nature, 557, 68-70 (doi:10.1038/s41586-018-0067-5).</p>
</details>
<details>
<summary><h3>D. Penentuan Laju Kehilangan Massa dan Ekor Kometaris</h3></summary>
<p><strong>Brief:</strong> Memetakan hubungan antara kedalaman serta asimetri kurva cahaya He I/Ly-α terhadap laju erosi aktual planet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan model angin isotropik (Parker wind) dan asimetri ingress-egress untuk menaksir Ṁ.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hampiran aliran angin isotropik isotermal (model Parker wind) sebagai model cepat estimasi Ṁ</li>
<li>Tanda khas ekor kometaris: serapan ekstra berlangsung lebih lama pasca-egress dibanding pra-ingress</li>
<li>Degenerasi antara suhu termosfer T_term dan laju kehilangan massa Ṁ</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Radius sonik r_s = G M_p / (2 c_s^2), dengan kecepatan suara c_s = √(k_B T_term / (μ m_u)).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Cocokkan kedalaman dan lebar profil garis He I 1083 nm pada kisi parameter (Ṁ, T_term).</li>
<li>Periksa pergeseran kecepatan puncak garis helium (blueshift beberapa km s^-1) sebagai bukti interaksi dengan angin bintang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bila sebuah planet sub-Neptunus menunjukkan peredupan ekstra 1,5% pada He I 1083 nm yang bertahan 45 menit setelah akhir transit optik, ekor kometaris planet tersebut terbentang ratusan ribu kilometer di belakang lintasan orbitnya. Latihan: Mengapa nilai T_term harus dibatasi secara terpisah agar estimasi Ṁ tidak melenceng satu orde besaran?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas evolusi kimia inti batuan sisa penguapan (super-Earth bare core).</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan interaksi angin bintang pada subbab E dan batas asumsi 1D pada Bab 15.</p>
<p><strong>Sumber:</strong> Spake, J. J. et al. (2018), Nature, 557, 68-70; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>E. Interaksi Angin Bintang dengan Atmosfer Atas Planet</h3></summary>
<p><strong>Brief:</strong> Mengulas bagaimana tekanan dinamis angin bintang dan medan magnet membentuk morfologi ekor atmosfer atas.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami pengaruh kecepatan, kerapatan, dan medan magnet angin bintang terhadap bentuk spektrum transit atmosfer atas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembentukan kejutan busur (bow shock) di depan planet ketika angin bintang bertumbukan dengan aliran fotoevaporasi</li>
<li>Kemungkinan deteksi medan magnet planet melalui peredaman atau pembelokan aliran ion teramati</li>
<li>Keterbatasan menyimpulkan kekuatan medan magnet secara unik tanpa memodelkan angin bintang secara bersamaan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tekanan dinamis angin bintang P_ram = ρ_w v_w^2 dibandingkan tekanan magnetik P_mag = B^2 / (2 μ_0).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan profil garis asimetris resolusi tinggi pada He I 1083 nm dan Ly-α untuk melacak arah dorongan angin bintang.</li>
<li>Perhatikan apakah fluks pra-ingress turut menunjukkan serapan (tanda bow shock melampaui depan planet).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pergeseran biru sebesar −10 km s^-1 pada inti garis helium tidak hanya mencerminkan laju fotoevaporasi murni, melainkan tekanan dinamis angin bintang yang menyapu aliran gas menjauhi bintang menuju pengamat saat transit. Latihan: Sebutkan dua parameter bintang yang sulit diukur namun sangat menentukan P_ram.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas teori astrofisika plasma angin bintang maupun fisika aurora magnetosfer secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan lapisan atmosfer teratas sebelum masuk ke mesin inferensi statistik Bab 14.</p>
<p><strong>Sumber:</strong> Spake, J. J. et al. (2018), Nature, 557, 68-70; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Atmospheric Retrieval dan Inferensi Bayesian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode statistik invers yang menerjemahkan spektrum teramati menjadi distribusi probabilitas posterior untuk suhu, kelimpahan molekul, sifat aerosol, dan kontaminasi bintang.</p>
<details>
<summary><h3>A. Perumusan Masalah Invers dari Spektrum ke Parameter Atmosfer</h3></summary>
<p><strong>Brief:</strong> Membedakan pendekatan grid model maju (forward grid) dari retrieval bebas (free retrieval) berbasis teorema Bayes.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan fungsi likelihood Gaussian dan merumuskan himpunan parameter θ beserta ruang priornya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Bayes menghubungkan distribusi posterior P(θ | d), fungsi likelihood P(d | θ), prior P(θ), dan bukti Z</li>
<li>Retrieval bebas membiarkan kelimpahan molekul X_i bebas tanpa mengunci kesetimbangan termokimia</li>
<li>Perbedaan retrieval berbasis kisi (grid) yang cepat namun kaku dibanding retrieval bebas yang fleksibel namun berdimensi tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>P(θ | d) = [P(d | θ) P(θ)] / Z, dengan ln P(d | θ) = −½ Σ_i [(d_i − m_i(θ)) / σ_i]^2 − ½ Σ_i ln(2π σ_i^2).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tentukan daftar parameter minimum θ: {T, R_0/P_0, log10 X_H2O, log10 X_CO2, log10 X_CH4, log10 P_cloud, ...}.</li>
<li>Jalankan forward model m(θ) (Bab 3) dan evaluasi ln P(d | θ) pada setiap langkah sampler.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada retrieval transmisi JWST NIRSpec PRISM 100 titik data, model standar sering memiliki 10–15 parameter bebas; bila matriks kovarians Σ_D tidak diagonal, gunakan −½ (d − m)^T Σ_D^-1 (d − m). Latihan: Sebutkan satu situasi ilmiah ketika retrieval bebas lebih unggul daripada pencocokan grid kesetimbangan kimia.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aplikasi astrofisika atmosfer; bukti formal teorema statistik Bayes dasar diasumsikan diketahui.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan seluruh forward model Bab 2–7 ke dalam satu mesin inferensi terpadu.</p>
<p><strong>Sumber:</strong> Madhusudhan, N., & Seager, S. (2009), ApJ, 707, 24-39; Benneke, B., & Seager, S. (2012), ApJ, 753, 100-121.</p>
</details>
<details>
<summary><h3>B. Sampling Bersarang (Nested Sampling) dan Perhitungan Bukti Bayesian</h3></summary>
<p><strong>Brief:</strong> Membandingkan algoritma MCMC terhadap Nested Sampling dalam menjelajahi ruang parameter multimodal dan menghitung bukti model Z.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mekanisme Nested Sampling dalam mengevaluasi integral bukti multidimensi secara efisien.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keunggulan Nested Sampling (Skilling 2006; MultiNest; dynesty) untuk menghitung Bayesian evidence Z secara otomatis</li>
<li>Kemampuan menangani distribusi posterior multimodal (misalnya beberapa solusi awan vs berat molekul)</li>
<li>Peran jumlah live points (N_live) dalam akurasi estimasi ln Z dan ketidakpastiannya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bukti Bayesian Z = ∫ L(θ) π(θ) dθ, dengan ln Z digunakan langsung untuk membandingkan dua model bersaing melalui faktor Bayes B_12 = Z_1 / Z_2.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Inisialisasi titik aktif (live points) dari distribusi prior π(θ), lalu secara iteratif ganti titik ber-likelihood terendah dengan titik baru yang memenuhi L > L_min.</li>
<li>Pastikan jumlah live points memadai (biasanya 400–1.000 untuk retrieval 10–15 dimensi) dan periksa konvergensi galat ln Z.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di dalam kode modern seperti POSEIDON, petitRADTRANS, dan PLATON, Nested Sampling menjadi standar baku karena langsung memberikan peta sudut (corner plot) posterior sekaligus angka ln Z untuk uji deteksi molekul. Latihan: Mengapa MCMC klasik (seperti Metropolis-Hastings) sulit menghitung integral bukti Z secara akurat pada ruang 15 dimensi?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas detail optimisasi paralel MPI maupun perangkat keras klaster komputasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mesin hitung di balik kriteria deteksi statistik subbab E.</p>
<p><strong>Sumber:</strong> Benneke, B., & Seager, S. (2012), ApJ, 753, 100-121; Mollière, P. et al. (2019), A&A, 627, A67.</p>
</details>
<details>
<summary><h3>C. Pemilihan Prior dan Risiko Bias pada Rasio C/O</h3></summary>
<p><strong>Brief:</strong> Menelaah bagaimana pemilihan prior yang tampak 'tidak informatif' tetap dapat membias hasil inferensi rasio unsur.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali bias matematis prior pada parameter turunan seperti rasio C/O dan menerapkan uji sensitivitas prior.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prior log-seragam pada kelimpahan gas (log10 X_i ∈ [−12, −1]) vs prior CLR (centered log-ratio) agar jumlah Σ X_i ≤ 1</li>
<li>Temuan Line et al. (2013): pada data fotometrik terbatas, prior tak informatif dapat membias rasio C/O ke arah nilai surya (~0,55) atau mendekati 1</li>
<li>Pentingnya memvisualisasikan distribusi 'prior predictive' sebelum menafsirkan puncak posterior</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio C/O = (X_CO + X_CH4 + X_CO2) / (X_H2O + X_CO + 2 X_CO2).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan distribusi posterior terhadap distribusi prior secara langsung pada satu grafik.</li>
<li>Bila bentuk posterior hampir identik dengan prior, artinya data tidak memiliki kandungan informasi memadai untuk mengunci parameter tersebut.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Line et al. (2013) membuktikan bahwa ketika data hanya terdiri dari beberapa titik fotometri ber-SNR sedang, kombinasi log-uniform prior untuk H2O, CH4, dan CO secara matematis menumpuk probabilitas C/O di sekitar nilai surya dan 1, bukan karena planet benar-benar memiliki C/O itu. Latihan: Bagaimana cara menguji apakah kendala log10(X_CO2) = −4,5 ± 0,4 benar-benar didorong oleh data JWST?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi astrofisika prior; teori informasi Fisher dibahas secara kualitatif.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan desain retrieval Bab 14 dengan risiko bias penentuan metalitas Bab 15B.</p>
<p><strong>Sumber:</strong> Line, M. R. et al. (2013), ApJ, 775, 137 (arXiv:1304.5561); Benneke, B., & Seager, S. (2012), ApJ, 753, 100-121.</p>
</details>
<details>
<summary><h3>D. Ekosistem Kode Retrieval Modern</h3></summary>
<p><strong>Brief:</strong> Memetakan perbandingan fungsional empat kerangka kerja retrieval terkemuka di komunitas astrofisika eksoplanet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih kode retrieval yang tepat sesuai jenis data (transmisi/emisi, LRS/HRS, aerosol, TLSE).</p>
<h4>Poin bahasan</h4>
<ul>
<li>NEMESIS (Irwin et al. 2008): warisan tata surya dengan algoritma optimal estimation dan correlated-k</li>
<li>CHIMERA (Line et al. 2013): pionir retrieval sistematis emisi dan transmisi berbasis MCMC/Nested Sampling</li>
<li>POSEIDON (MacDonald & Madhusudhan 2017): unggul untuk transmisi 2D/patchy clouds dan modul kontaminasi bintang</li>
<li>petitRADTRANS (Mollière et al. 2019): modular, mendukung mode correlated-k cepat maupun LBL untuk HRS</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perbandingan dimensi utama: mode opasitas (k-table/LBL), dimensi geometri (1D/2D), modul awan/haze, dan dukungan TLSE.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan minimal dua kode retrieval independen untuk memverifikasi klaim deteksi penting seperti SO2 pada WASP-39 b.</li>
<li>Periksa konsistensi sumber daftar garis (ExoMol vs HITRAN) saat membandingkan hasil antar kode.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada studi WASP-39 b MIRI/LRS, tim penulis menjalankan enam kode retrieval bebas independen sekaligus dan melaporkan rentang batas 1σ terendah hingga tertinggi bagi kelimpahan SO2 agar kesimpulan kebal terhadap perbedaan implementasi perangkat lunak. Latihan: Kode mana yang paling sesuai bila peneliti ingin menguji model terminator asimetris dengan awan tak merata?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas instruksi instalasi Python atau dokumentasi API masing-masing paket.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan praktis untuk memastikan validitas silang pada Bab 18B.</p>
<p><strong>Sumber:</strong> Mollière, P. et al. (2019), A&A, 627, A67; MacDonald, R. J., & Madhusudhan, N. (2017), MNRAS, 469, 1979; Line, M. R. et al. (2013), ApJ, 775, 137.</p>
</details>
<details>
<summary><h3>E. Uji Kelayakan Statistik: Δ ln Z, Interval Kredibel, dan Signifikansi Deteksi</h3></summary>
<p><strong>Brief:</strong> Menetapkan aturan baku komunitas untuk menyatakan apakah suatu molekul benar-benar 'terdeteksi', 'tentatif', atau 'non-deteksi'.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonversi perbedaan bukti Bayesian Δ ln Z menjadi tingkat signifikansi sigma (σ) dan membaca skala Jeffreys.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perhitungan faktor Bayes B = exp(Δ ln Z) antara model penuh dan model tanpa spesies sasaran</li>
<li>Interpretasi skala Jeffreys: Δ ln Z < 1 (tak signifikan), 1–2,5 (lemah), 2,5–5 (sedang), >5 (kuat, >3,6σ)</li>
<li>Pelaporan interval kredibel 68% (1σ) untuk deteksi vs batas atas 95%/99% untuk non-deteksi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konversi hampiran Trotta (2008) untuk satu derajat kebebasan: signifikansi ekivalen n_σ ≈ √(2 ln B) saat ln B ≳ 2.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Jalankan model penuh M_1 (memuat spesies X) dan model referensi M_0 (tanpa spesies X) dengan prior dan data identik.</li>
<li>Hitung Δ ln Z = ln Z_1 − ln Z_0; jangan mengklaim deteksi tegas apabila Δ ln Z < 5 (~3,6σ).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bila model dengan CO2 menghasilkan ln Z_1 = 215,4 dan model tanpa CO2 menghasilkan ln Z_0 = 200,2, maka Δ ln Z = 15,2 → B ≈ 4,0 × 10^6 (signifikansi ~5,5σ, bukti sangat kuat). Sebaliknya, Δ ln Z = 1,4 hanya bukti lemah (~1,7σ). Latihan: Mengapa melaporkan nilai rata-rata ± 1σ untuk molekul dengan ekor posterior rata hingga 10^-12 bersifat menyesatkan?</p>
<h4>Batas Cakupan</h4>
<p>Pendalaman statistik frequentist alternatif tidak diulas; standar utama retrieval modern adalah Bayesian.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan deteksi molekul minor Bab 5E dan evaluasi klaim biosignature Bab 16E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap peningkatan χ^2 sebesar 4 poin pada model berparameter tambahan sebagai 'deteksi 2σ kuat' tanpa penalti kompleksitas Bayesian Occam's razor.</p>
<p><strong>Sumber:</strong> Benneke, B., & Seager, S. (2012), ApJ, 753, 100-121; Line, M. R. et al. (2013), ApJ, 775, 137.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Degenerasi Parameter dan Batas Penentuan Massa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas jebakan korelasi antar-parameter yang menyebabkan beberapa model atmosfer berbeda tampak cocok identik terhadap data, sekaligus metode penentuan massa dari transmisi (MassSpec).</p>
<details>
<summary><h3>A. Degenerasi Kelimpahan Gas, Ketinggian Awan, dan Tekanan Referensi</h3></summary>
<p><strong>Brief:</strong> Menganalisis segitiga degenerasi klasik yang mengaburkan nilai absolut VMR molekul dari satu pita tunggal.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bagaimana kenaikan kelimpahan gas, penurunan tekanan awan, dan pergeseran P_0 saling mengompensasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menaikkan kelimpahan gas mendorong puncak pita lebih tinggi, namun menaikkan awan memotong dasar pita sehingga kontras bisa tetap serupa</li>
<li>Korelasi kuat antara P_cloud, P_0, dan log10 X_H2O pada jendela sempit HST/WFC3 (1,1–1,7 μm)</li>
<li>Peran fitur sayap tekanan dan pita multi-molekul dalam memutus korelasi tersebut</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Korelasi linear pasangan parameter pada posterior ρ_{ij} = Cov(θ_i, θ_j) / (σ_i σ_j).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Inspeksi plot sudut (corner plot) posterior: kontur memanjang diagonal menandakan degenerasi kuat.</li>
<li>Periksa apakah perluasan rentang panjang gelombang (misalnya 0,6–5,3 μm JWST) meruntuhkan kontur diagonal menjadi lingkaran rapat.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada data HST/WFC3 saja, peningkatan log10(X_H2O) sebanyak 2 dex sering kali dapat dikompensasi dengan menurunkan P_0 sebesar ~1 dex tanpa merusak kecocokan χ^2 secara berarti. Latihan: Gambarkan secara konseptual bentuk kontur posterior antara log10(X_H2O) dan log10(P_cloud) pada pengamatan pita sempit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada degenerasi internal planet; degenerasi bintang-planet (TLSE) ditangani terpisah di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alasan kuat bagi strategi pengamatan multi-pita di subbab E.</p>
<p><strong>Sumber:</strong> Benneke, B., & Seager, S. (2012), ApJ, 753, 100-121; Mollière, P. et al. (2019), A&A, 627, A67.</p>
</details>
<details>
<summary><h3>B. Ambiguitas Berat Molekul Rata-rata vs Metalitas Atmosfer</h3></summary>
<p><strong>Brief:</strong> Menjelaskan hubungan non-linear antara peningkatan metalitas atmosfer dan perubahan tinggi skala spektrum.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami titik balik tempat penambahan logam justru mengecilkan amplitudo pita serapan karena peningkatan μ.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada metalitas rendah (1–10× surya), kenaikan [M/H] memperbesar fitur molekul karena μ masih didominasi H2/He (≈2,3)</li>
<li>Pada metalitas sangat tinggi (>100× surya), berat molekul rata-rata μ melompat tajam mendekati 10–18 sehingga H menciut dan fitur melemah</li>
<li>Akibatnya, satu amplitudo pita yang sama kadang dapat dijelaskan oleh dua nilai metalitas berbeda (solusi bimodal)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Puncak kekuatan fitur biasanya terjadi sekitar 30–100× Z_Sun pada suhu sedang, lalu turun saat μ mendekati μ_H2O = 18 atau μ_CO2 = 44.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan bentuk sayap pita CO2 4,3 μm dan H2O 2,7 μm untuk memisahkan solusi metalitas rendah vs tinggi.</li>
<li>Periksa adanya puncak ganda pada posterior log10(Z/Z_Sun).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah sub-Neptunus dengan pita H2O setinggi 150 ppm mungkin cocok dengan atmosfer 1× surya berawan tipis, atau atmosfer 300× surya bebas awan yang tinggi skalanya telah menyusut. Latihan: Mengapa rasio kedalaman relatif pita H2O/CO2 dapat memecahkan ambiguitas ini meski tinggi skala menyusut?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proses akresi logam selama pembentukan planet di piringan protoplanet (ranah Buku 23).</p>
<h4>Keterkaitan</h4>
<p>Meneruskan fisika berat molekul rata-rata Bab 2E ke konteks inferensi statistik.</p>
<p><strong>Sumber:</strong> Benneke, B., & Seager, S. (2012), ApJ, 753, 100-121; Miller-Ricci, E., Seager, S., & Sasselov, D. (2009), ApJ, 690, 1056-1067.</p>
</details>
<details>
<summary><h3>C. Estimasi Massa Planet dari Spektrum Transmisi (MassSpec)</h3></summary>
<p><strong>Brief:</strong> Membedah teknik penentuan massa planet secara langsung dari profil tinggi skala spektrum transmisi tanpa data RV.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan persamaan hubungan massa planet M_p terhadap tinggi skala H, suhu, radius, dan berat molekul rata-rata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ide dasar de Wit & Seager (2013): tinggi skala H mengandung gravitasi permukaan g = G M_p / R_p^2</li>
<li>Jika T dan μ dapat dikunci dari bentuk relatif fitur spektrum dan kemiringan Rayleigh, maka massa M_p dapat diturunkan langsung</li>
<li>Sinergi dan validasi silang hasil MassSpec terhadap metode kecepatan radial (Buku 19)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>M_p = (k_B T R_p^2) / (G μ m_u H).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ukur H dari kemiringan hamburan Rayleigh atau amplitudo relatif fitur pita jernih.</li>
<li>Hitung propagasi galat massa: (σ_M/M)^2 ≈ (σ_T/T)^2 + (σ_μ/μ)^2 + (σ_H/H)^2 + 4 (σ_R/R)^2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika spektroskopi transmisi mengunci H = 450 ± 45 km (10%), T = 1.200 ± 120 K (10%), dan μ = 2,3 ± 0,1 (4,3%) pada planet R_p = 7,15 × 10^7 m, maka M_p ≈ 7,38 × 10^26 kg (≈0,39 M_J) dengan ketidakpastian sekitar 15% (sebelum galat awan). Latihan: Mengapa keberadaan awan yang meredam H membuat metode MassSpec menghasilkan batas bawah massa yang keliru (terlalu besar)?</p>
<h4>Batas Cakupan</h4>
<p>Bukan pengganti metode RV presisi tinggi (Buku 19), melainkan pelengkap ketika bintang terlalu redup/aktif untuk RV.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Buku 21 secara langsung ke penentuan densitas curah planet bersama Buku 18 dan 19.</p>
<p><strong>Sumber:</strong> de Wit, J., & Seager, S. (2013), Science, 342, 1473-1477.</p>
</details>
<details>
<summary><h3>D. Pengaruh Data Non-Deteksi dan Batas Atas Kelimpahan</h3></summary>
<p><strong>Brief:</strong> Menjelaskan nilai ilmiah yang tinggi dari non-deteksi spesies molekul dalam menyingkirkan hipotesis pembentukan dan kimia.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu melaporkan batas atas 95% (2σ) atau 99% (3σ) secara jujur tanpa melebih-lebihkan sinyal derau.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan mendasar antara 'tidak terbukti ada' (non-deteksi akibat SNR terbatas) dan 'terbukti sangat langka' (batas atas ketat)</li>
<li>Contoh berharga: batas atas ketat log10(X_OH) < −3,5 (95% CI) atau ketiadaan CH4/NH3</li>
<li>Pengaruh ukuran batas atas terhadap uji model fotokimia dan rasio C/O</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas atas 95% X_95 didefinisikan oleh integral kumulatif posterior ∫_{-∞}^{log X_95} P(log X | d) d(log X) = 0,95.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung persentil ke-95 distribusi posterior apabila Δ ln Z < 2,5 (spesies tidak terdeteksi).</li>
<li>Sertakan nilai X_95 bersama rentang priornya sehingga pembaca tahu apakah batas atas didorong oleh data.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bila sebuah studi transmisi melaporkan tidak adanya deteksi NH3 di K2-18 b dengan batas atas X_NH3 < 10^-5 (95% CI), informasi tersebut tetap bernilai tinggi karena langsung menguji apakah gas NH3 terlarut di lautan bawah permukaan atau hancur secara fotokimia. Latihan: Mengapa ketiadaan puncak deteksi pada pita 1,4 μm ber-SNR rendah tidak dapat dilaporkan sebagai batas atas ketat X_H2O < 10^-8?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas metode statistik pemetaan populasi eksoplanet secara keseluruhan.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat standar pelaporan ilmiah di Bab 18B.</p>
<p><strong>Sumber:</strong> Line, M. R. et al. (2013), ApJ, 775, 137; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>E. Desain Pengamatan Multi-Pita untuk Memecah Degenerasi</h3></summary>
<p><strong>Brief:</strong> Menyusun prinsip sinergi panjang gelombang optik, inframerah dekat, dan inframerah menengah.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih kombinasi pita panjang gelombang yang meminimalkan korelasi antar-parameter posterior.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pita optik (0,3–0,9 μm) mengunci kemiringan Rayleigh, alkali, dan kontaminasi bintik bintang</li>
<li>Pita inframerah dekat (1–5 μm) mengunci spesies karbon-oksigen mayor (H2O, CO2, CH4, CO)</li>
<li>Pita inframerah menengah (5–12+ μm) mengunci suhu, SO2, NH3, dan sifat komposisi awan silikat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kandungan informasi spektral diukur lewat determinan matriks kovarians posterior (lebih kecil = kendala lebih ketat).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi cakupan panjang gelombang target terhadap daftar degenerasi yang ingin dipecahkan (awan, TLSE, [M/H], C/O).</li>
<li>Prioritaskan perluasan rentang λ daripada hanya menumpuk SNR ekstra di satu jendela sempit yang sudah mengalami degenerasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menambah satu transit MIRI/LRS (5–12 μm) pada data NIRSpec (0,6–5 μm) WASP-39 b memutus degenerasi SO2 dan menyingkirkan kemungkinan awan abu-abu tak terbatas dengan menguji fitur silikat dan pita H2O lebar. Latihan: Rancang kombinasi dua mode instrumen untuk memecah degenerasi bintik bintang vs kabut Rayleigh pada planet katai-M.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimisasi jadwal alokasi waktu observatorium secara administratif.</p>
<h4>Keterkaitan</h4>
<p>Menutup analisis degenerasi dan menjadi jembatan menuju pengujian biosignature ketat di Bab 16.</p>
<p><strong>Sumber:</strong> Sing, D. K. et al. (2016), Nature, 529, 59-62; Greene, T. P. et al. (2016), ApJ, 817, 17.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Biosignature Spektroskopik dan False Positive</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencarian sinyal disekuilibrium kimia dari sudut pandang spektroskopi murni—bukan astrobiologi seluler—beserta jalur false positive abiotik, kontaminasi telurik/bintang, dan protokol konfirmasi lintas instrumen.</p>
<details>
<summary><h3>A. Pasangan Disekuilibrium Spektroskopik (O2/O3 dan CH4)</h3></summary>
<p><strong>Brief:</strong> Menjelaskan konsep kimia fisik mengapa keberadaan serentak gas pengoksidasi dan pereduksi dalam spektrum menuntut fluks produksi berkelanjutan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengidentifikasi lokasi pita utama O2, O3, dan CH4 serta memahami mengapa deteksi simultan menjadi kandidat biosignature kuat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Di atmosfer terestrial, CH4 bereaksi cepat dengan radikal OH/O2 sehingga tidak bertahan lama tanpa suplai terus-menerus</li>
<li>Pita diagnostik: O2 A-band (0,76 μm), pita O3 Hartley/Chappuis (0,25 & 0,6 μm) dan mid-IR (9,6 μm), serta CH4 (1,66; 2,3; 3,3; 7,7 μm)</li>
<li>Sensitivitas tinggi pita O3 9,6 μm bahkan ketika konsentrasi O2 rendah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala waktu hidup fotokimia τ_CH4 ~ 10–12 tahun di atmosfer kaya O2 Bumi; rasio ketidakseimbangan termodinamika.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Gunakan model retrieval untuk memastikan pasangan gas terdeteksi simultan pada tekanan yang sama (di atas lapisan awan).</li>
<li>Periksa apakah fluks sumber yang dibutuhkan untuk menjaga disekuilibrium dapat dijelaskan oleh mekanisme geologis abiotik.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada pengamatan spektrum transmisi Bumi sebagai eksoplanet, pita O3 9,6 μm dan CO2 15 μm muncul jauh lebih kuat secara relatif dibanding O2 0,76 μm karena ketebalan kolom ozon yang efektif pada lintasan miring. Latihan: Mengapa mendeteksi CH4 sendirian di atmosfer planet kaya H2 bukanlah bukti disekuilibrium biologis?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas evolusi biologi maupun mekanisme fotosintesis (di luar 12 bidang fisika; milik bidang 06 Biologi dan konteks Buku 22).</p>
<h4>Keterkaitan</h4>
<p>Menjadi tolok ukur kimiawi yang diuji terhadap jalur sinyal palsu di subbab B dan C.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Hu, R., Seager, S., & Bains, W. (2012), ApJ, 761, 166-195.</p>
</details>
<details>
<summary><h3>B. Jalur False Positive Abiotik Fotokimia dan Fotolisis</h3></summary>
<p><strong>Brief:</strong> Menganalisis bagaimana radiasi UV ekstrem bintang dapat menghasilkan O2/O3 dan CO dalam jumlah besar tanpa adanya kehidupan.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan dua mekanisme abiotik utama penghasil oksigen palsu pada planet katai-M.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fotolisis uap air (H2O + hν → H + OH) diikuti kaburnya hidrogen ringan ke luar angkasa sehingga menyisakan O2 berlimpah</li>
<li>Fotolisis CO2 (CO2 + hν → CO + O) dengan rekombinasi kembali yang lambat menghasilkan penumpukan abiotik O2, O3, dan CO</li>
<li>Cara membedakan O2 abiotik lewat pencarian indikator pendamping seperti CO (2,35 & 4,7 μm) atau pita dimer O2–O2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kelimpahan X_CO / X_O2 dan X_CO / X_CO2 sebagai penanda pembeda fotolisis CO2 abiotik vs fotosintesis.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Sertakan model fotokimia spesifik sesuai spektrum UV bintang induk (terutama rasio FUV/NUV katai-M).</li>
<li>Periksa keberadaan pita CO 4,7 μm yang kuat bersamaan dengan O2/O3 untuk menguji hipotesis false positive abiotik.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada planet terestrial di sekitar katai-M ber-FUV tinggi tetapi NUV rendah, fotolisis CO2 menghasilkan O3 dan CO sekaligus pada level yang dapat terdeteksi; ketiadaan CO kuat menjadi syarat penting sebelum menaikkan status O3. Latihan: Mengapa penemuan O2 yang disertai sinyal O2–O2 collision-induced absorption kuat justru menjadi tanda bahaya atmosfer teroksidasi abiotik?</p>
<h4>Batas Cakupan</h4>
<p>Pendalaman iklim jangka panjang dan sejarah kehilangan samudra dibahas di Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan fotokimia Bab 5D ke verifikasi kritis biosignature.</p>
<p><strong>Sumber:</strong> Hu, R., Seager, S., & Bains, W. (2012), ApJ, 761, 166-195; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>C. Kontaminasi Garis Telurik dan Bintang sebagai Sinyal Palsu</h3></summary>
<p><strong>Brief:</strong> Mengintegrasikan risiko TLSE (Bab 7) dan residu atmosfer Bumi (Bab 12) dalam konteks klaim deteksi biosignature.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun daftar periksa eliminasi sumber palsu non-planet sebelum menafsirkan fitur spektral tipis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bintik dingin katai-M mengandung uap air pekat yang menyerupai pita H2O planet via TLSE</li>
<li>Atmosfer Bumi mengandung O2, H2O, CO2, dan CH4 yang secara konstan mencemari spektrum pengamatan berbasis darat</li>
<li>Kesalahan pengurangan latar langit atau offset instrumental yang meniru pita sempit pada batas derau</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kekuatan fitur palsu bintang ΔD_TLSE / ΔD_planet; pergeseran Doppler sisa |v_p − v_tel|.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Untuk klaim darat, buktikan sinyal berpuncak tegas di (K_p, v_sys) planet dan hilang di kecepatan telurik (K_p = 0, v = 0).</li>
<li>Untuk klaim ruang angkasa, buktikan model TLSE bintang murni gagal menjelaskan spektrum dengan Δ ln Z > 5.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sinyal O2 0,76 μm dari observatorium darat hanya dapat dipercaya jika puncak korelasi silang bergeser mengikuti kecepatan orbital planet sebesar puluhan km s^-1 menjauhi garis O2 Bumi stasioner. Latihan: Mengapa kombinasi pengamatan luar angkasa JWST dan darat ELT saling menutupi kelemahan kontaminasi masing-masing?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur koreksi atmosfer bumi secara spesifik bahasa pemrograman.</p>
<h4>Keterkaitan</h4>
<p>Merangkum pengamanan teknis dari Bab 7 dan Bab 12 untuk pengamatan berisiko klaim tinggi.</p>
<p><strong>Sumber:</strong> Rackham, B. V., Apai, D., & Giampapa, M. S. (2018), ApJ, 853, 122; Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508.</p>
</details>
<details>
<summary><h3>D. Debat Molekul Jejak dan Kehati-hatian Interpretasi K2-18 b</h3></summary>
<p><strong>Brief:</strong> Menjadikan studi kontemporer K2-18 b sebagai pelajaran nyata kehati-hatian metodologis terhadap klaim molekul jejak lemah.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi mengapa klaim keberadaan dimetil sulfida (DMS) atau gas organik langka pada batas SNR menuntut verifikasi independen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan signifikan antara deteksi kokoh (CH4 dan CO2 pada K2-18 b) dengan inferensi tentatif spesies jejak di sekitar 3,4 μm</li>
<li>Tumpang tindih kuat fitur C–H metana terhadap pita molekul organik belerang seperti DMS</li>
<li>Pentingnya replikasi analisis independen oleh tim berbeda dan penambahan data panjang gelombang lain (misalnya MIRI)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ambang kehati-hatian klaim luar biasa: reproduksibilitas lintas pipeline, sensitivitas prior, dan uji Δ ln Z > 5 terhadap alternatif abiotik (CH4/H2O/kabut).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Uji apakah penambahan satu spesies jejak benar-benar tidak dapat digantikan oleh variasi profil suhu, aerosol, atau ketidaktelitian daftar garis CH4.</li>
<li>Laporkan ketidakpastian penuh termasuk variasi antar-pipeline reduksi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sejumlah studi independen setelah Madhusudhan et al. (2023) menekankan bahwa bukti awal molekul organik jejak di K2-18 b sangat sensitif terhadap pilihan reduksi, daftar garis, serta model interior, sehingga konfirmasi tambahan berpresisi tinggi sangat mutlak sebelum menarik kesimpulan biologis. Latihan: Sebutkan dua uji spektral yang dapat memisahkan fitur C–H DMS dari CH4 murni.</p>
<h4>Batas Cakupan</h4>
<p>Tetap netral secara ilmiah berdasarkan bukti spektroskopi terverifikasi tanpa membuat klaim definitif biologis.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan studi kasus Bab 9D dengan protokol standar klaim pada subbab E.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. et al. (2023), ApJL, 956, L13; Pica-Ciamarra, L. et al. (2025), arXiv:2505.10539.</p>
</details>
<details>
<summary><h3>E. Protokol Konfirmasi Lintas Instrumen untuk Klaim Deteksi Spektral</h3></summary>
<p><strong>Brief:</strong> Merumuskan daftar gerbang bukti berjenjang sebelum suatu fitur atmosfer dinyatakan sah secara komunitas.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan kerangka validasi bertingkat mulai dari reduksi independen hingga uji hipotesis nol abiotik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tingkat 1: Konsistensi fitur melintasi minimal 2 pipeline reduksi independen dalam batas 1–2σ</li>
<li>Tingkat 2: Deteksi pada minimal dua pita panjang gelombang berbeda milik molekul yang sama atau konfirmasi lintas instrumen (misalnya NIRSpec + MIRI atau LRS + HRS)</li>
<li>Tingkat 3: Lolos uji perbandingan Bayesian Δ ln Z > 5 melawan model nol, model TLSE, dan model abiotik</li>
<li>Tingkat 4: Transparansi publikasi penuh (data tereduksi, daftar garis, prior, dan kode)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skor kesiapan klaim berbasis konvergensi bukti: reproduksi data × konfirmasi pita ganda × penyingkiran alternatif.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi setiap klaim baru memakai empat gerbang di atas sebelum menaikkan status dari 'tentatif' ke 'terkonfirmasi'.</li>
<li>Dokumentasikan dengan jelas jika salah satu gerbang (misalnya data laboratorium daftar garis) masih belum memadai.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Deteksi CO2 dan SO2 pada WASP-39 b berhasil melewati seluruh empat gerbang karena direduksi multi-pipeline, tampak pada lebih dari satu mode instrumen JWST (NIRSpec PRISM, G395H, MIRI/LRS), memiliki Δ ln Z jauh di atas 5, serta seluruh datanya dirilis terbuka. Latihan: Nilai status bukti suatu sinyal jika baru lolos Tingkat 1 namun belum memiliki data pita kedua maupun model TLSE.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan proses telaah sejawat jurnal ilmiah.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan standar etika pelaporan sebelum masuk ke perspektif masa depan Bab 17–18.</p>
<p><strong>Sumber:</strong> JWST ERS Team (2023), Nature, 614, 649-652; arXiv:2407.07965 (2024).</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Spektroskopi Cahaya Pantul dan Direct Imaging</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas wawasan karakterisasi atmosfer melampaui geometri transit menuju cahaya bintang yang dipantulkan planet melalui teknik pencitraan langsung (direct imaging) dan kontras ekstrem.</p>
<details>
<summary><h3>A. Perbedaan Fisik Sinyal Transmisi, Emisi Termal, dan Cahaya Pantul</h3></summary>
<p><strong>Brief:</strong> Membandingkan mekanisme radiasi ketiga moda karakterisasi atmosfer eksoplanet utama.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan keunggulan cahaya pantul dalam mengamati planet non-transit berjarak jauh dari bintang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transmisi terbatas pada planet transit (P_tr kecil untuk orbit 1 AU ~0,5%)</li>
<li>Emisi termal dominan di inframerah menengah-jauh dan cocok bagi planet muda atau panas</li>
<li>Cahaya pantul (reflected light) mendominasi rentang UV–optik–NIR (0,2–1,5 μm) untuk planet dingin mirip Bumi dan Jupiter</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kontras cahaya pantul F_p / F_* = A_g(λ) × Φ(α) × (R_p / a)^2, dengan A_g albedo geometris, Φ(α) fungsi fase, dan α sudut fase.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan nilai F_p/F_* cahaya pantul (bergantung (R_p/a)^2) terhadap emisi termal benda hitam (bergantung (R_p/R_*)^2).</li>
<li>Evaluasi ketergantungan kuat terhadap jarak orbit a: planet lebih dekat memantulkan jauh lebih banyak cahaya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bumi (R_p = 6.371 km, a = 1 AU = 1,496 × 10^8 km, A_g ≈ 0,30) pada fase kuadratur (Φ ≈ 0,3) memiliki kontras cahaya pantul terhadap Matahari sebesar 0,30 × 0,3 × (6.371 / 1,496 × 10^8)^2 ≈ 1,6 × 10^-10. Latihan: Hitung kontras cahaya pantul Jupiter (R_p = 71.492 km, a = 5,2 AU, A_g ≈ 0,50, Φ = 0,5).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas konstruksi optik deteksi awal direct imaging (ranah Buku 20).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan batas populasi transit Bab 1C ke strategi masa depan non-transit.</p>
<p><strong>Sumber:</strong> Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508; Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>B. Albedo Geometris, Fungsi Fase, dan Pita Penyerapan Optik</h3></summary>
<p><strong>Brief:</strong> Menelaah bagaimana awan, permukaan, dan gas atmosfer mengukir spektrum cahaya pantul.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan penurunan albedo geometris A_g(λ) sebagai tanda pita penyerapan molekul atau sifat awan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Albedo geometris A_g(λ) tinggi pada atmosfer berawan tebal reflektif, rendah pada atmosfer bebas awan dengan penyerap alkali/CH4</li>
<li>Pita serapan khas cahaya pantul: O2 A-band (0,76 μm), H2O (0,94; 1,13 μm), CH4 kuat pada raksasa gas dingin</li>
<li>Efek kemiringan biru Rayleigh pada atmosfer jernih mirip Bumi (Pale Blue Dot)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi fase Lambertian Φ_L(α) = [sin α + (π − α) cos α] / π, bernilai 1 pada fase penuh (α = 0) dan 1/π ≈ 0,318 pada kuadratur (α = π/2).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pisahkan kontribusi spektrum bintang dengan membagi fluks planet terukur oleh spektrum bintang induk yang direkam langsung.</li>
<li>Modelkan penurunan albedo pada pita 0,76 μm dan 0,94 μm untuk mengambil kelimpahan gas sekaligus tekanan permukaan efektif.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada spektrum pantul raksasa gas dingin seperti Jupiter, serapan metana yang sangat dalam pada 0,73; 0,89; dan 1,0 μm menekan albedo jauh di bawah nilai awan amonia putih (~0,5) di pita kontinum. Latihan: Mengapa sudut fase α = 0 (fase penuh) tidak pernah dapat diamati pada direct imaging karena jarak sudut terproyeksi planet-bintang sama dengan nol?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip spektroskopi cahaya pantul; perhitungan polarimetri lanjutan di luar lingkup buku ini.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan pita Rayleigh Bab 6A dalam geometri pantulan.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617.</p>
</details>
<details>
<summary><h3>C. Kontras Fluks 10^-10 dan Persyaratan Koronagraf/Starshade</h3></summary>
<p><strong>Brief:</strong> Menilai tantangan teknis ekstrem untuk memisahkan cahaya planet terestrial dari silau bintang induknya.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami kebutuhan penekanan cahaya bintang (starlight suppression) orde 10^10 dan sudut kerja dalam (IWA).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan skala kontras: Jupiter muda panas di IR (~10^-5) vs analog Bumi di optik (~10^-10)</li>
<li>Konsep pemisahan sudut θ = a / d (dalam arcsecond bila a dalam AU dan d dalam parsec)</li>
<li>Fungsi koronagraf internal (dengan cermin terdeformasi kontrol wavefront) dan starshade eksternal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas difraksi teleskop ~ λ / D; sudut kerja dalam (Inner Working Angle, IWA) umumnya 2–4 λ/D.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung pemisahan sudut maksimum θ_max = a / d untuk target pada jarak d parsec.</li>
<li>Pastikan θ_max ≥ IWA teleskop pada panjang gelombang terpanjang yang diinginkan (misalnya 0,76–1,0 μm untuk O2/H2O).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Analog Bumi (a = 1 AU) pada jarak d = 10 pc memiliki pemisahan sudut θ = 0,10 detik busur (100 mas). Agar θ ≥ 3 λ/D pada λ = 1,0 μm, diameter cermin D harus melebihi ~6 meter di luar angkasa yang bebas turbulensi atmosfer Bumi. Latihan: Hitung pemisahan sudut analog Bumi pada bintang berjarak 5 pc.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas detail desain mekanik starshade maupun algoritma wavefront control (ranah optika instrumen).</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat fisis bagi penggabungan HRS+HCI pada subbab D.</p>
<p><strong>Sumber:</strong> Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508.</p>
</details>
<details>
<summary><h3>D. Kopel High-Contrast Imaging dengan Spektroskopi Resolusi Tinggi</h3></summary>
<p><strong>Brief:</strong> Membahas teknik hibrida (HCI + HRS) yang menyaring sisa silau bintang (speckle noise) menggunakan pergeseran Doppler dan struktur garis molekul.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bagaimana kombinasi koronagraf dan spektrograf resolusi tinggi meningkatkan batas kontras sebesar beberapa orde besaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencitraan kontras tinggi (HCI) membuang sebagian besar cahaya bintang secara spasial (~10^-4 sampai 10^-5)</li>
<li>Spektroskopi resolusi tinggi (HRS) membuang sisa speckle bintang secara spektral lewat korelasi silang templat planet</li>
<li>Eksperimen perintis di darat (seperti SPHERE + ESPRESSO untuk Proxima b) sebagai jalan menuju teleskop 30–40 meter</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktor penekanan kontras gabungan C_total ≈ C_HCI × C_HRS.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Suntikkan cahaya posisi planet terduga ke serat optik menuju spektrograf beresolusi tinggi (R ≥ 50.000).</li>
<li>Terapkan algoritma korelasi silang CCF (Bab 12C) untuk memisahkan garis O2/H2O/CO planet dari sisa spektrum bintang dan telurik.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bintang terdekat seperti Proxima Centauri, pemisahan sudut planet layak huni yang hanya ~15–37 mas menuntut resolusi ekstrem teleskop kelas ELT (>3 λ/D) yang dikawinkan dengan spektrograf optik resolusi tinggi untuk mendeteksi pita O2. Latihan: Mengapa speckle bintang yang bersifat lambat berubah terhadap panjang gelombang mudah dihilangkan oleh pemrosesan HRS?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip sinergi; implementasi serat optik instrumen spesifik milik Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Memadukan metode direct imaging (Buku 20) dengan korelasi silang Bab 12.</p>
<p><strong>Sumber:</strong> Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508 (doi:10.1007/978-3-319-55333-7_16).</p>
</details>
<details>
<summary><h3>E. Prospek Misi Masa Depan untuk Karakterisasi Planet Terestrial</h3></summary>
<p><strong>Brief:</strong> Memetakan generasi baru observatorium darat dan antariksa yang dirancang untuk melampaui keterbatasan planet transit.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan target utama dan kekuatan spektral observatorium generasi berikutnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teleskop kelas raksasa darat (ELT) untuk spektroskopi resolusi tinggi HCI+HRS pada bintang katai-M terdekat</li>
<li>Misi luar angkasa koronagraf (Roman Space Telescope) sebagai pembuktian teknologi penekanan kontras tinggi</li>
<li>Konsep observatorium masa depan kelas 6 meter ke atas di optik-UV-NIR untuk survei puluhan analog Bumi non-transit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sinergi cakupan target: transit (JWST/Ariel) untuk statistik besar vs direct imaging (ELT/misi masa depan) untuk planet dingin dekat.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kelompokkan jenis planet berdasarkan observatorium yang paling layak mengkarakterisasinya (panas/transit vs dingin/non-transit).</li>
<li>Hubungkan kebutuhan data laboratorium (Bab 18D) dengan persyaratan misi generasi mendatang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sementara JWST mendominasi karakterisasi raksasa gas, sub-Neptunus, dan planet berbatu panas di sekitar katai-M, teleskop masa depan berfokus langsung pada analog Bumi di sekitar bintang mirip Matahari yang sangat jarang mengalami transit. Latihan: Mengapa misi survei transit skala besar tetap penting meski direct imaging kelak tersedia?</p>
<h4>Batas Cakupan</h4>
<p>Menghindari spekulasi tanggal peluncuran pasti maupun anggaran politik misi antariksa.</p>
<h4>Keterkaitan</h4>
<p>Mengantar pembaca ke sintesis akhir alur kerja karakterisasi di Bab 18.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Birkby, J. L. (2018), Handbook of Exoplanets, 1485-1508.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Alur Kerja Karakterisasi dan Riset Terbuka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh proses karakterisasi atmosfer eksoplanet dari pemilihan target hingga pelaporan ilmiah terbuka, mengaitkan kimia atmosfer dengan pembentukan planet, serta memetakan kesenjangan data laboratorium dan riset masa depan.</p>
<details>
<summary><h3>A. Alur Kerja Ujung-ke-Ujung: Pemilihan Target hingga Retrieval Final</h3></summary>
<p><strong>Brief:</strong> Menyajikan panduan terintegrasi sembilan langkah untuk menjalankan satu proyek karakterisasi atmosfer eksoplanet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun rencana riset lengkap mulai dari evaluasi TSM/ESM hingga validasi akhir hasil retrieval Bayesian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap 1–3: Seleksi target (TSM/ESM), validasi massa/radius/orbit, dan pemilihan mode instrumen/panjang gelombang</li>
<li>Tahap 4–6: Perolehan data time-series, reduksi multi-pipeline independen, dan pemeriksaan residu terhadap derau foton</li>
<li>Tahap 7–9: Pemodelan TLSE/bintang, retrieval Bayesian multi-kode beserta uji leave-one-out, dan pelaporan transparan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rantai ketergantungan produk: Target → Data Mentah → White-Light → Spektrum D(λ) → Model Bintang/TLSE → Posterior θ & ln Z.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Verifikasi bahwa setiap tahap memiliki uji lulus eksplisit (misalnya konsistensi multi-pipeline 1–2σ sebelum retrieval).</li>
<li>Simpan nilai galat kovarians dan ketidakpastian parameter bintang di seluruh transisi tahap.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebelum mengirim naskah karakterisasi sub-Neptunus berbasis JWST, analis memeriksa: (1) reduksi dari ≥2 pipeline konsisten, (2) model TLSE sudah diuji, (3) retrieval dijalankan dengan ≥2 kode, dan (4) klaim spesies didasari Δ ln Z > 5 beserta pelaporan batas atas 95% untuk spesies yang tidak terdeteksi. Latihan: Tentukan tahap mana yang gagal apabila sebuah makalah melompat langsung dari satu pipeline reduksi tunggal ke klaim biosignature.</p>
<h4>Batas Cakupan</h4>
<p>Menyintesiskan isi Bab 1–17 tanpa memperkenalkan rumus baru yang belum dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup operasional untuk seluruh buku ini dan jembatan ke studi kasus lengkap Buku 24.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; arXiv:2407.07965 (2024).</p>
</details>
<details>
<summary><h3>B. Audit Mutu Data, Reproduksibilitas, dan Standar Pelaporan Terbuka</h3></summary>
<p><strong>Brief:</strong> Menetapkan daftar periksa transparansi agar hasil karakterisasi atmosfer dapat diaudit dan diuji ulang komunitas global.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengevaluasi kelengkapan data pendamping pada sebuah publikasi spektroskopi eksoplanet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ketersediaan tabel spektrum mesin-terbaca (λ, Δλ, D, σ_D, koefisien limb darkening, dan matriks kovarians bila relevan)</li>
<li>Pelaporan penuh konfigurasi prior, daftar garis molekul (versi ExoMol/HITRAN), serta kode reduksi/retrieval</li>
<li>Praktik ilmiah sehat: menerbitkan non-deteksi datar yang bersih sama pentingnya dengan deteksi molekul menonjol</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar atribut reproduksibilitas minimum: {data_mentah, versi_pipeline, model_bintang, line_list, tabel_prior, ln_Z}.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Lampirkan seluruh berkas posterior (corner plot dan sampel rantai) di repositori terbuka seperti Zenodo atau lampiran jurnal.</li>
<li>Dokumentasikan setiap pemotongan kanal tepi atau pengabaian bingkai awal secara eksplisit.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Keberhasilan komunitas JWST Early Release Science WASP-39 b salah satunya ditopang oleh publikasi terbuka spektrum dari empat tim reduksi berbeda sehingga peneliti lain langsung bisa menjalankan ulang model fotokimia mereka. Latihan: Mengapa ketiadaan informasi versi daftar garis (line list) dapat membuat dua tim retrieval mendapatkan kelimpahan CH4 yang berbeda?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada standar reproduksibilitas data spektroskopi eksoplanet.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan keandalan data lintas studi di Bab 8E dan Bab 14D.</p>
<p><strong>Sumber:</strong> JWST ERS Team (2023), Nature, 614, 649-652; Tennyson, J., & Yurchenko, S. N. (2022), Front. Astron. Space Sci., 8, 795040.</p>
</details>
<details>
<summary><h3>C. Sintesis Metalitas dan Rasio C/O terhadap Sejarah Pembentukan Planet</h3></summary>
<p><strong>Brief:</strong> Menunjukkan bagaimana keluaran akhir spektroskopi (Z dan C/O) digunakan sebagai kendala empiris model pembentukan planet.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan secara konseptual hubungan antara lokasi akresi di piringan protoplanet (snow lines) terhadap rasio C/O atmosfer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tren metalitas atmosfer terhadap massa planet (mencerminkan pengayaan planetesimal es/batuan dibanding gas)</li>
<li>Garis salju (snow lines) H2O, CO2, dan CO membagi piringan protoplanet menjadi zona dengan rasio C/O gas/padatan berbeda</li>
<li>Hambatan praktis: kimia 3D, pengaburan awan, dan disosiasi yang mengaburkan kaitan langsung C/O terukur ke lokasi lahir planet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio C/O atmosfer = n_C / n_O dan pengayaan metalitas [M/H] dibandingkan bintang induknya sendiri (bukan semata Matahari).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Bandingkan nilai [M/H] dan C/O planet terhadap nilai bintang induknya (Δ[M/H], Δ(C/O)) agar perbedaan lokal piringan terisolasi.</li>
<li>Gunakan data gabungan banyak spesies (H2O, CO, CO2, CH4, SO2) sebelum menarik kesimpulan asal migrasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada WASP-39 b, metalitas tinggi (~7–10× surya) dan rasio C/O sub-surya konsisten dengan akresi planetesimal padat kaya oksigen/es di piringan protoplanet sebelum mencapai orbit saat ini. Latihan: Mengapa membandingkan C/O planet terhadap nilai C/O bintang induk jauh lebih tepat daripada membandingkannya langsung dengan C/O Matahari?</p>
<h4>Batas Cakupan</h4>
<p>Rincian teori migrasi dan akresi inti-disk secara mekanika dibahas penuh pada Buku 23.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan keluaran akhir Buku 21 dengan tujuan besar cabang Eksoplanet pada Buku 23.</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; arXiv:2407.07965 (2024).</p>
</details>
<details>
<summary><h3>D. Kesenjangan Data Laboratorium dan Kebutuhan Daftar Garis Suhu Tinggi</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi kekurangan eksperimen laboratorium dan perhitungan kuantum yang membatasi akurasi retrieval modern.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami mengapa presisi puluhan ppm JWST kini sering kali lebih dibatasi oleh ketidakpastian opasitas daripada derau foton.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kesenjangan daftar garis molekul akurat untuk spesies suhu tinggi (TiO, VO, FeH, SO2, dan radikal) pada resolusi tinggi</li>
<li>Ketidakpastian pelebaran tekanan (broadening coefficients) oleh gas latar H2/He (bukan N2/udara Bumi)</li>
<li>Kebutuhan indeks bias optik eksperimental untuk aerosol eksoplanet (silikat, garam, dan tholin fotokimia)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Akurasi posisi garis Δν_line dibandingkan lebar piksel spektrograf Δν_res = ν / R.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tandai spesies dengan ketidakpastian daftar garis tinggi saat menginterpretasikan hasil non-deteksi pada HRS.</li>
<li>Lakukan uji sensitivitas dengan mengganti basis data opasitas (misalnya dua versi ExoMol berbeda) pada retrieval LRS/HRS.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pencarian resolusi tinggi terhadap TiO di Jupiter panas sempat terhambat selama bertahun-tahun karena ketidakakuratan posisi garis dalam basis data laboratorium lama menyebabkan puncak korelasi silang melebar atau bergeser. Latihan: Mengapa koefisien pelebaran tekanan udara (N2/O2) dari HITRAN tidak selalu akurat ketika diterapkan pada atmosfer raksasa gas kaya H2/He?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas metode pengukuran spektroskopi laboratorium laser atau perhitungan struktur elektronik kuantum.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan kembali sumber risiko dasar daftar garis yang pertama kali dikenalkan di Bab 3B.</p>
<p><strong>Sumber:</strong> Tennyson, J., & Yurchenko, S. N. (2022), Front. Astron. Space Sci., 8, 795040 (doi:10.3389/fspas.2021.795040).</p>
</details>
<details>
<summary><h3>E. Pertanyaan Terbuka Karakterisasi Atmosfer Dekade Mendatang</h3></summary>
<p><strong>Brief:</strong> Merangkum lima agenda riset besar yang belum terpecahkan dalam spektroskopi atmosfer eksoplanet.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merumuskan pertanyaan penelitian lanjutan berdasarkan batasan metode saat ini.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Apakah planet berbatu di sekitar bintang katai-M (misalnya TRAPPIST-1 b–h) mampu mempertahankan atmosfer sekunder padat melawan erosi XUV?</li>
<li>Sejauh mana perbedaan terminator fajar-senja 3D dan kontaminasi bintik bintang mengaburkan statistik populasi ratusan eksoplanet?</li>
<li>Apa komposisi kimia pasti aerosol pada sub-Neptunus berkabut tinggi seperti GJ 1214 b?</li>
<li>Bagaimana mengidentifikasi secara tak terbantahkan batas antara gas fotokimia abiotik dan biosignature pada dunia sedang?</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kerangka integrasi masa depan: populasi besar transit + validasi silang emisi + pemetaan 3D + persiapan direct imaging.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pilih salah satu pertanyaan terbuka di atas lalu petakan instrumen (JWST, ELT, misi baru) dan kendala laboratorium yang diperlukan untuk menjawabnya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Penyelidikan atmosfer planet terestrial TRAPPIST-1 d dengan 10 transit JWST NIRSpec diperkirakan mampu mengidentifikasi komponen utama bebas awan kaya CO2 atau N2 serta memberi indikasi awal O3 bila melimpah, tetapi membutuhkan pemisahan ketat efek kontaminasi bintik bintang induknya. Latihan: Susun satu hipotesis teruji mengenai hubungan antara massa, suhu, dan ketinggian awan pada populasi 50 sub-Neptunus.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memuat spekulasi di luar lingkup fisika atmosfer dan spektroskopi astronomi.</p>
<h4>Keterkaitan</h4>
<p>Menutup seluruh rangkaian 18 Bab Blueprint Buku 21 secara utuh dan mengarah ke Buku 22 (Zona Layak Huni).</p>
<p><strong>Sumber:</strong> Madhusudhan, N. (2019), ARAA, 57, 617; Rackham, B. V., Apai, D., & Giampapa, M. S. (2018), ApJ, 853, 122.</p>
</details>
</details>

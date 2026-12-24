<h1>Blueprint Buku 47 — Studi Kasus Lubang Hitam: Dari Orbit ke Foto</h1>
<p><strong>Bidang:</strong> 03. FISIKA &nbsp;|&nbsp; <strong>Cabang:</strong> Astrofisika, Kosmologi, dan Relativitas &nbsp;|&nbsp; <strong>Rumpun:</strong> Lubang Hitam dan Bintang Neutron</p>
<p><strong>Sasaran Pembaca &amp; Level:</strong> Mahasiswa tingkat akhir S1 fisika/astronomi, pascasarjana S2 astrofisika, dan peneliti awal yang ingin menguasai metodologi pengolahan data, kalibrasi, rekonstruksi citra, dan pengujian relativitas umum berbasis data observasi nyata pada Sgr A* dan M87*.</p>
<p><strong>Batas Cakupan:</strong> Blueprint ini adalah studi kasus integratif yang berfokus pada alur data dan metode pengukuran lubang hitam — mulai dari astrometri inframerah dekat (Keck/NIRC2, VLT/NACO), interferometri optik-inframerah (VLTI/GRAVITY), spektroskopi medan integral (OSIRIS/SINFONI), dinamika bintang vs gas M87*, hingga interferometri radio global (Event Horizon Telescope VLBI 1,3 mm, kalibrasi, pencitraan RML/CLEAN/THEMIS, GRMHD <em>ray-tracing</em>, dan polarimetri). Derivasi teori dasar metrik Schwarzschild/Kerr (Buku 44), pengantar naratif Sgr A* (Buku 45), fisika supernova/bintang neutron/pulsar (Buku 41–43), dan analisis gelombang gravitasi LVK (Buku 46) dirujuk sebagai prasyarat, bukan diulang.</p>
<p><strong>Struktur:</strong> 18 Bab, 91 Subbab (17 bab × 5 subbab dan Bab 18 × 6 subbab), dilengkapi <em>Brief</em> tujuh label wajib dan satu label opsional (<em>Kesalahan umum</em>) pada setiap subbab, serta 64 rujukan kunci terverifikasi.</p>
<p><strong>Tujuan Buku:</strong> Membekali pembaca kemampuan kuantitatif untuk menelusuri, mengevaluasi, dan mereproduksi rantai inferensi dari data mentah observatorium modern hingga estimasi massa, jarak, parameter uji relativitas umum (Υ, f<sub>SP</sub>, δ), serta struktur medan magnet di sekitar horizon peristiwa.</p>

<h2>Daftar Bab Buku 47</h2>

<details>
<summary><h2>Bab 1: Arsitektur Studi Kasus Terintegrasi dan Batas Cakupan Objek Kompak</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan arsitektur metodologis studi kasus dari astrometri orbit bintang S2 di sekitar Sgr A* hingga rekonstruksi citra VLBI M87* dan Sgr A*, sekaligus menegaskan batas cakupan terhadap Buku 41–46 dalam rumpun Lubang Hitam dan Bintang Neutron.</p>
  <details>
  <summary><h3>A. Peta Jalan Observasional: Dari Foton Mentah ke Parameter Lubang Hitam</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh rantai pengukuran dari detektor inframerah dan radio lintas benua hingga estimasi massa, jarak, dan uji relativitas umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur pengolahan data multi-skala dari skala orbit bintang (10^3–10^5 r_g) hingga skala horizon peristiwa (~1–10 r_g) pada Sgr A* dan M87*.</p>
  <h4>Poin bahasan</h4><p>Empat lapis observabel (posisi astrometri, kecepatan radial spektroskopi, visibilitas interferometrik VLBI, dan polarisasi Stokes); peran kalibrasi instrumen sebagai penghubung antara sinyal mentah dan fisika gravitasi kuat; perbandingan rezim ukuran sudut Sgr A* (~50 μas) dan M87* (~42 μas) yang sebanding meski rasio massa keduanya ~1.500 kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Radius gravitasi r_g = GM/c^2; sudut gravitasi θ_g = GM/(c^2 D) dengan M massa lubang hitam (kg atau M_☉) dan D jarak pengamat (m atau pc); skala waktu gravitasi t_g = GM/c^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_g [μas] = 9,8706 × 10^-6 · (M / M_☉) / (D / Mpc) ≈ 4,935 (M / 4×10^6 M_☉) / (D / 8 kpc). Prosedur audit alur: (1) identifikasi observabel primer, (2) daftar sumber galat statistik vs sistematis, (3) petakan transformasi ke ruang parameter (M, D, a*, i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Sgr A* (M = 4,297×10^6 M_☉, D = 8.277 pc = 8,277×10^-3 Mpc), θ_g = 9,8706×10^-6 × (4,297×10^6) / (8,277×10^-3) = 5,124 μas, sehingga diameter bayangan Schwarzschild d_sh = 6√3 θ_g = 10,392 × 5,124 ≈ 53,2 μas. Latihan: Hitung θ_g dan d_sh Schwarzschild untuk M87* dengan M = 6,5×10^9 M_☉ dan D = 16,8 Mpc.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan medan Einstein ataupun solusi metrik Kerr (ditangani Buku 44 dan cabang Relativitas Umum). Fokus hanya pada jembatan antara data observasional dan estimasi parameter.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka payung bagi seluruh bab 2–18 dan prasyarat penempatan skala bagi Bab 2 (astrometri Sgr A*) serta Bab 9 (VLBI M87*).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan radius horizon peristiwa r_+ = r_g (untuk Kerr ekstrem) atau r_s = 2r_g (untuk Schwarzschild) secara langsung dengan diameter cincin teramati; padahal pembelokan cahaya membuat bayangan tampak berdiameter ~10,4 r_g.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L1; Event Horizon Telescope Collaboration (2022), ApJL 930, L12; GRAVITY Collaboration (2022), A&amp;A 657, L12 (arXiv:2112.07478).</p>
  </details>
  <details>
  <summary><h3>B. Batas Cakupan terhadap Buku 41–46 dalam Rumpun Objek Kompak</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi unik Buku 47 sebagai studi kasus metodologi data dan integrasi lintas-instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara operasional topik yang dianalisis di Buku 47 dari materi teori dan narasi pengantar pada Buku 41–46.</p>
  <h4>Poin bahasan</h4><p>Pembagian fungsi: Buku 41 (supernova &amp; pembentukan bintang neutron), Buku 42 (EOS/TOV bintang neutron), Buku 43 (pulsar &amp; PTA), Buku 44 (metrik Schwarzschild/Kerr teoretis &amp; radiasi Hawking), Buku 45 (pengantar khusus Sgr A* &amp; sejarah EHT), Buku 46 (merger biner kompak &amp; LVK), sedangkan Buku 47 berfokus pada metodologi pengukuran, reduksi data, anggaran galat, rekonstruksi citra, dan uji statistik terpadu.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks batas cakupan (in-scope vs out-of-scope); tumpang tindih terkontrol melalui rujukan silang eksplisit; observabel bersama vs pipeline analisis spesifik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek non-redundansi: setiap subbab wajib memuat minimal satu dari unsur berikut: (a) tahapan kalibrasi/reduksi data spesifik, (b) rumus anggaran galat atau likelihood, (c) studi komparasi numerik dua set data nyata, atau (d) protokol reproduksi kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan geodetika Kerr dibahas di Buku 44; di Buku 47 kita langsung menggunakan prediksi f_RS = 1 untuk memodelkan residual 200 km/s pada spektrum OSIRIS S2 terhadap galat kalibrasi garis OH. Latihan: Klasifikasikan tiga topik (TOV, D-term polarimetri EHT, kilonova GW170817) ke buku yang paling tepat beserta alasan cakupan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas ulang sejarah penemuan pulsar 1967, derivasi metrik Schwarzschild dari vakum Einstein, maupun fisika nukleosintesis r-process merger bintang neutron.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung ke belakang dengan Buku 44–46 sebagai prasyarat konseptual dan ke depan dengan Bab 17 (sintesis lintas-observabel cabang objek kompak).</p>
  <h4>Kesalahan umum</h4><p>Menulis ulang bab pengantar lubang hitam di Buku 47 sehingga mengulang isi Buku 44 dan Buku 45 secara naratif tanpa kedalaman metodologi data.</p>
  <p><strong>Sumber:</strong> Panduan Kurikulum Stepping-Stone Rumpun Lubang Hitam dan Bintang Neutron (Buku 41–47); Event Horizon Telescope Collaboration (2022), ApJL 930, L12; Do et al. (2019), Science 365, 664.</p>
  </details>
  <details>
  <summary><h3>C. Konvensi Satuan SI, Astronomis, dan Geometrik dalam Analisis Data</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan konversi satuan agar tidak terjadi galat faktor c, G, atau rad/μas saat membandingkan data astrometri, spektroskopi, dan VLBI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan konversi konsisten antara satuan SI (m, kg, s), satuan astronomis (pc, M_☉, AU, mas, μas), dan satuan geometrik (G = c = 1).</p>
  <h4>Poin bahasan</h4><p>Konstanta presisi tinggi (G M_☉ = 1,3271244×10^20 m^3 s^-2, c = 2,99792458×10^8 m s^-1, 1 pc = 3,08567758×10^16 m, 1 rad = 2,062648×10^11 μas); aturan pemakaian μas untuk VLBI/GRAVITY dan mas untuk NACO/NIRC2; pelaporan angka bermakna sesuai ketidakpastian.</p>
  <h4>Definisi &amp; notasi</h4><p>r_g,☉ = G M_☉ / c^2 = 1.476,625 m; t_g,☉ = G M_☉ / c^3 = 4,92549×10^-6 s; AU = 1,4959787×10^11 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_g [km] = 1,4766 (M / M_☉); t_g [s] = 4,9255×10^-6 (M / M_☉); v/c = (v [km s^-1]) / 299.792,458. Prosedur verifikasi dimensi: konversi seluruh argumen sudut ke radian sebelum memakai fungsi trigonometri atau transformasi Fourier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perisentrum S2 pada jarak sudut 14 mas di D = 8.277 pc bersesuaian dengan r_p = 0,014 × 8.277 = 115,9 AU ≈ 1,73×10^13 m, atau r_p / r_g = (1,73×10^13) / (4,297×10^6 × 1.476,625) ≈ 2.730 r_g (≈ 1.365 r_s). Latihan: Hitung skala linear 1 μas pada jarak M87 (16,8 Mpc) dalam satuan AU dan r_g untuk M = 6,5×10^9 M_☉.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas definisi skala waktu relativistik sistem tata surya tingkat tinggi (TDB vs TCB) di luar koreksi heliosentris/barisentris standar pada reduksi RV.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan satuan wajib di seluruh rumus Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan massa matahari M_☉ dalam rumus r_s = 2GM/c^2 tanpa mengalikan konstanta G M_☉, atau membulatkan 1 mas = 100 μas alih-alih 1.000 μas.</p>
  <p><strong>Sumber:</strong> IAU 2015 Resolution B3 (Nominal Solar and Planetary Conversion Constants); Mohr, Newell, &amp; Taylor (2016), Rev. Mod. Phys. 88, 035009.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi Galat Statistik, Sistematis, dan Bias Pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Membangun disiplin pelaporan ketidakpastian yang memisahkan derau acak foton dari bias kerangka acuan, PSF, dan asumsi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan dan menggabungkan komponen galat statistik (σ_stat) dan sistematis (σ_sys) dalam pengukuran massa, jarak, dan diameter cincin.</p>
  <h4>Poin bahasan</h4><p>Galat kuadratur versus galat berkorelasi; contoh dominasi galat sistematis pada M87* (σ_stat = 0,2×10^9 M_☉ vs σ_sys = 0,7×10^9 M_☉); risiko bias konfirmasi dalam analisis kolaborasi besar; peran *blinded analysis* dan *independent team verification*.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kovarians C_ij = ⟨(x_i − μ_i)(x_j − μ_j)⟩; galat total σ_tot = √(σ_stat^2 + σ_sys^2) bila tidak berkorelasi; interval kredibel Bayesian 68% (HPD/equal-tailed).</p>
  <h4>Rumus &amp; prosedur</h4><p>χ^2 = (d − m(θ))^T C^-1 (d − m(θ)). Prosedur anggaran galat: (1) identifikasi sumber derau stokastik per epoch, (2) jalankan uji sensitivitas (jackknife/variasi prior), (3) laporkan σ_stat dan σ_sys secara terpisah sebelum penggabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada EHT M87* 2019, M = (6,5 ± 0,2_stat ± 0,7_sys)×10^9 M_☉ menghasilkan σ_tot = √(0,2^2 + 0,7^2) = 0,728 ≈ 0,7×10^9 M_☉ (galat fraksional 11,2%), dengan galat sistematis menyumbang 92,5% dari varians total. Latihan: Jika σ_stat pada RV S2 diturunkan dari 17 menjadi 5 km/s sementara σ_sys = 11 km/s tetap, berapa persen penurunan σ_tot?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori probabilitas ukuran-teoretis atau statistik asimtotik non-parametrik umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar evaluasi anggaran galat di Bab 2E, Bab 6D, Bab 10D, dan Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan σ_tot sebesar 1/√N untuk seluruh data termasuk galat sistematis kerangka acuan yang tidak independen antar-epoch.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L6 (arXiv:1906.11243); Do et al. (2019), Science 365, 664 (arXiv:1907.10731).</p>
  </details>
  <details>
  <summary><h3>E. Kerangka Inferensi Bayesian Terpadu untuk Studi Kasus Lubang Hitam</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan bahasa statistik bersama (prior, likelihood, posterior, evidence) yang dipakai ulang pada orbit bintang maupun pemodelan visibilitas EHT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan persoalan estimasi parameter orbit dan parameter cincin bayangan sebagai masalah inferensi Bayesian berdimensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Teorema Bayes untuk parameter vektor θ; pemilihan prior tidak informatif vs prior fisis (misalnya prior M/D dari S2 untuk Sgr A*); *marginal likelihood* (evidence Z) untuk seleksi model; algoritma sampling MCMC dan *nested sampling*.</p>
  <h4>Definisi &amp; notasi</h4><p>p(θ|d, H) = L(d|θ, H) π(θ|H) / Z, dengan L likelihood, π prior, H hipotesis/model, dan Z = ∫ L(d|θ, H) π(θ|H) dθ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor Bayes B_12 = Z_1 / Z_2; kriteria Jeffreys (|ln B| &gt; 5 bukti kuat). Untuk data Gaussian berkorelasi: ln L = −0,5 (d − m)^T C^-1 (d − m) − 0,5 ln det(2πC). Prosedur: periksa konvergensi rantai dengan statistik Gelman–Rubin R̂ &lt; 1,01.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika hipotesis GR (Υ=1) menghasilkan ln Z_1 = −120,4 dan model Newtonian (Υ=0) menghasilkan ln Z_2 = −135,2, maka ln B_12 = +14,8 (B_12 ≈ 2,68×10^6), mendukung GR secara sangat menentukan. Latihan: Tuliskan fungsi log-prior uniform dalam logaritma untuk M_BH pada rentang 10^6–10^10 M_☉.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan implementasi kode internal sampler C++/Python tingkat rendah (dirujuk ke pustaka standar seperti emcee atau dynesty di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menyediakan landasan formal untuk Bab 5E (MCMC orbit S2), Bab 11B (pemodelan Bayesian THEMIS), dan Bab 16A (joint likelihood).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan *p-value* seringan mungkin sebagai probabilitas hipotesis nol benar, atau mengabaikan pengaruh batas prior sempit pada parameter yang mengalami degenerasi.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L17; Do et al. (2019), Science 365, 664; Trotta (2008), Contemp. Phys. 49, 71.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Astrometri Inframerah Dekat dan Koreksi Atmosfer di Pusat Galaksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana posisi bintang S-cluster diukur menembus ekstingsi debu antar-bintang dan turbulensi atmosfer menggunakan teleskop kelas 8–10 m beroptik adaptif (Keck/NIRC2 dan VLT/NACO).</p>
  <details>
  <summary><h3>A. Ekstingsi Debu Pita-K dan Strategi Jendela Inframerah Dekat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan mengapa pusat galaksi tak terlihat pada panjang gelombang optik dan harus diamati pada pita H/K (1,6–2,2 μm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung atenuasi fluks akibat debu antar-bintang menuju Sgr A* dan menentukan jendela panjang gelombang optimum untuk astrometri bintang S.</p>
  <h4>Poin bahasan</h4><p>Ekstingsi visual A_V ≈ 25–30 mag terhadap ekstingsi pita-K A_K ≈ 2,5–2,8 mag; hukum ekstingsi λ^-α di pusat galaksi; trade-off antara pengurangan ekstingsi pada λ lebih panjang dan pelebaran batas difraksi θ_diff = 1,22 λ/D_tel.</p>
  <h4>Definisi &amp; notasi</h4><p>Magnitudo ekstingsi A_λ = −2,5 log_10(F_obs / F_int); koefisien ekstingsi diferensial; batas difraksi teleskop bulat λ/D_tel.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_obs / F_int = 10^(−0,4 A_λ). Untuk Keck (D_tel = 10 m) pada K_s (λ = 2,12 μm): θ_diff = 1,22 × (2,12×10^-6 / 10) × 206.265.000 ≈ 53,4 mas. Prosedur: pilih filter pita K' atau K_s untuk memaksimalkan SNR deteksi posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan A_V = 27 mag, transmisi optik 10^(−0,4×27) ≈ 1,6×10^-11 (praktis terblokir), sedangkan dengan A_K = 2,5 mag, transmisi pita-K adalah 10^(−0,4×2,5) = 0,10 (10% foton lolos). Latihan: Bandingkan batas difraksi VLT (D_tel = 8,2 m) dan Keck (10 m) pada panjang gelombang 2,2 μm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan mikrofisis ukuran butir debu atau polarimetri ekstingsi di bidang galaksi luas.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat fisis mengapa instrumen pada Bab 2B, Bab 3, dan Bab 4 seluruhnya beroperasi pada inframerah dekat.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hukum ekstingsi standar R_V = 3,1 di seluruh galaksi; di arah pusat galaksi kurva ekstingsi inframerah cenderung lebih curam.</p>
  <p><strong>Sumber:</strong> Schödel et al. (2010), A&amp;A 511, A18; Do et al. (2019), Science 365, 664.</p>
  </details>
  <details>
  <summary><h3>B. Optik Adaptif (AO) Keck NIRC2 dan VLT NACO</h3></summary>
  <p><strong>Catatan:</strong> Membedah bagaimana sistem cermin terdeformasi dan *laser guide star* memulihkan resolusi mendekati batas difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja loop koreksi optik adaptif pada Keck II/NIRC2 dan VLT/NACO serta mengevaluasi dampaknya terhadap ketajaman PSF.</p>
  <h4>Poin bahasan</h4><p>Sensor muka gelombang Shack–Hartmann; *natural guide star* (NGS) vs *laser guide star* (LGS) sodium di ketinggian ~90 km; anisoplanatisme sudut sebagai sumber pelebaran PSF bintang tepi; *Strehl ratio* tipikal 25–40% di pita-K.</p>
  <h4>Definisi &amp; notasi</h4><p>Strehl ratio S = I_peak,obs / I_peak,diff; radius isoplanatik θ_0; parameter Fried r_0(λ) ∝ λ^(6/5).</p>
  <h4>Rumus &amp; prosedur</h4><p>S ≈ exp(−σ_φ^2) (aproksimasi Maréchal), dengan σ_φ simpangan baku fase sisa (rad). Prosedur kualitas data: seleksi frame eksposur pendek (shift-and-add atau speckle/AO) dengan ambang S dan FWHM tertentu sebelum penumpukan citra.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika fase sisa pasca-AO adalah σ_φ = 1,0 rad, maka S ≈ e^−1 ≈ 0,368 (36,8%), cukup untuk memisahkan S2 dari bintang sekitar pada epoch non-crowding. Jika seeing memburuk hingga σ_φ = 1,5 rad, S turun ke e^−2,25 ≈ 0,105. Latihan: Hitung σ_φ maksimum yang diizinkan agar Strehl ratio ≥ 0,50.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain mekanis aktuator piezoelektrik cermin deformable atau arsitektur perangkat keras laser sodium.</p>
  <h4>Keterkaitan</h4><p>Menyediakan citra resolusi tinggi yang menjadi masukan untuk ekstraksi posisi di Bab 2C dan perbandingan presisi terhadap GRAVITY di Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Strehl ratio konstan di seluruh medan pandang 10″×10″; efek anisoplanatisme membuat PSF berubah terhadap jarak dari bintang panduan.</p>
  <p><strong>Sumber:</strong> Ghez et al. (2008), ApJ 689, 1044; Gillessen et al. (2009), ApJ 692, 1075; GRAVITY Collaboration (2020), A&amp;A 636, L5.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Kerangka Acuan Astrometri dan Koreksi *Drift*</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tantangan terbesar astrometri jangka panjang: bagaimana mengikat posisi relatif piksel ke kerangka langit absolut tanpa bintang latar diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang transformasi koordinat antar-epoch menggunakan bintang referensi serta mengkuantifikasi ketidakpastian *drift* kerangka acuan dengan metode *jackknife*.</p>
  <h4>Poin bahasan</h4><p>Penggunaan bintang raksasa ber-maser SiO (seperti IRS 16C, IRS 16NW) sebagai jangkar radio–inframerah; transformasi polinomial orde 2/3 untuk distorsi optik &amp; skala pelat; potensi pergeseran linear (x_0, y_0, v_x0, v_y0) pusat massa terhadap kerangka acuan; analisis *jackknife* pada himpunan bintang acuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi afin/polinomial (x', y') = f(x, y); galat posisi–kecepatan nol kerangka acuan (σ_x0, σ_vx0); *residual astrometric jitter*.</p>
  <h4>Rumus &amp; prosedur</h4><p>x_rel(t) = x_BH(t) − [x_0 + v_x0 (t − t_0)] dalam model 14–17 parameter. Prosedur *jackknife*: hilangkan satu bintang acuan ke-k, bangun ulang kerangka, ukur perubahan parameter orbit θ_(−k), lalu hitung σ_sys^2 = ((N−1)/N) Σ (θ_(−k) − θ̄)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset Do et al. (2019), analisis *jackknife* atas bintang kerangka acuan menambah komponen galat sistematis sekitar ±0,07 pada parameter pergeseran merah Υ (dari ±0,16 menjadi ±0,17 saat digabung kuadratur: √(0,16^2 + 0,07^2) ≈ 0,175). Latihan: Jelaskan mengapa galat posisi 0,5 mas pada Sgr A* selama 20 tahun menimbulkan bias kecepatan ~0,025 mas/tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas astrometri ruang angkasa global Gaia atau jaringan pulsar timing.</p>
  <h4>Keterkaitan</h4><p>Parameter (x_0, y_0, v_x0, v_y0) dari subbab ini masuk langsung sebagai parameter bebas dalam pemodelan orbit Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan koordinat piksel detektor sebagai kerangka inersia tetap tanpa mengizinkan parameter *drift* 2D pada pusat massa.</p>
  <p><strong>Sumber:</strong> Yelda et al. (2010), ApJ 725, 331; Do et al. (2019), Science 365, 664 (arXiv:1907.10731).</p>
  </details>
  <details>
  <summary><h3>D. Ekstraksi Posisi PSF, Distorsi Optik, dan *Crowding/Blending*</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterbatasan fundamental teleskop tunggal saat S2 melintas sangat dekat dengan Sgr A* atau bintang redup lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dan memitigasi bias posisi bintang akibat *blending* dengan fluks *flare* Sgr A* atau bintang latar yang tidak terpisah oleh batas difraksi.</p>
  <h4>Poin bahasan</h4><p>Pemodelan PSF empiris (*StarFinder* / AIROPA); bias sentroid saat separasi Δr &lt; 1,5 FWHM; kejadian historis *blending* S2 dengan bintang S0-102/S17/Sgr A* *flare* (2002 dan 2018); kriteria penandaan/eksklusi epoch *confused* dari fit orbit utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi Rayleigh Δθ_R = 1,22 λ/D_tel; residual fluks ΔF; bias sentroid δx akibat sumber pengganggu dengan rasio fluks q = F_2/F_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua sumber tak terpisah pada jarak d_sep ≪ FWHM, sentroid terukur bergeser sebesar δx ≈ q d_sep / (1 + q). Prosedur mitigasi: (1) uji keberadaan sumber sekunder pada residual PSF, (2) bandingkan posisi terhadap prediksi orbit mulus, (3) kecualikan atau naikkan galat pada epoch *blending*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika S2 (K ≈ 14,1) berjarak 20 mas dari flare Sgr A* (K ≈ 15,5; Δm = 1,4 mag sehingga q = 10^(−0,4×1,4) = 0,275), maka tanpa pemisahan dua komponen, sentroid S2 tergeser sebesar δx ≈ 0,275 × 20 / 1,275 ≈ 4,3 mas — jauh melampaui galat normal ~0,2–0,4 mas! Latihan: Hitung pergeseran sentroid jika sumber sekunder lebih redup 3 mag pada separasi 30 mas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi citra interferometrik multi-bukaan (dibahas di Bab 3).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung peralihan dari AO teleskop tunggal ke interferometri VLTI/GRAVITY (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh titik posisi dekat perisentrum 2018 dari citra AO tanpa memeriksa apakah komponen flare Sgr A* atau bintang S29/S38 berada dalam berkas yang sama.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2020), A&amp;A 636, L5; GRAVITY Collaboration (2022), A&amp;A 657, L12; Plewa et al. (2015), MNRAS 453, 3234.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Langsung Separasi S2–Sgr A* Saat Fase *Flare*</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana keadaan terang inframerah Sgr A* justru menjadi jangkar astrometri emas pada NACO dan GRAVITY.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan deteksi *flare* Sgr A* untuk mengikat separasi relatif ΔRA, ΔDec secara langsung tanpa bergantung pada rantai transformasi bintang acuan jauh.</p>
  <h4>Poin bahasan</h4><p>Variabilitas *flare* inframerah dekat Sgr A*; 75 pengukuran NACO (2003,3–2019,7) dengan rms tipikal ~1,7 mas; keunggulan pengukuran langsung separasi S2–Sgr A* dalam mengunci titik asal koordinat; keterbatasan saat Sgr A* berada dalam fase tenang (*quiescent*).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor separasi diferensial r⃗_rel(t) = r⃗_S2(t) − r⃗_SgrA*(t); ketidakpastian akar rata-rata kuadrat (rms) astrometri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δx_rel = x_S2 − x_SgrA*, Δy_rel = y_S2 − y_SgrA*; galat relatif σ_rel ≈ √(σ_S2^2 + σ_SgrA*^2 + σ_dist^2). Prosedur: identifikasi epoch dengan SNR flare &gt; 5σ, lakukan fit PSF dua komponen simultan, dan tambahkan sebagai subset data terpisah dalam likelihood.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset GRAVITY Collaboration (2020), 75 titik NACO flare (σ ≈ 1,7 mas) memang lebih besar galatnya dibanding posisi S2 relatif kerangka (~0,4 mas), namun secara kolektif mengikat pusat tarikan gravitasi dengan presisi ~1,7 / √75 ≈ 0,20 mas terhadap sumbu optik. Latihan: Mengapa pengukuran langsung flare tidak terpengaruh oleh bias kecepatan nol (v_x0, v_y0) dari bintang raksasa ber-maser?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme fisis pemercepatan elektron atau model titik panas (*hot spot*) penyebab flare inframerah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data NACO-AO dengan 54 titik interferometri *single-beam* GRAVITY pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan posisi absolut kerangka AO dan posisi diferensial *flare* dengan asumsi titik asal koordinat identik tanpa mengestimasi parameter offset (x_0, y_0).</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2020), A&amp;A 636, L5; GRAVITY Collaboration (2018), A&amp;A 615, L15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Interferometri Optik-Inframerah VLTI/GRAVITY</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lompatan presisi astrometri dari ~0,4–1,7 mas menjadi ~50–65 μas melalui penggabungan koheren empat Unit Telescope (UT) VLT berjarak maksimum ~130 m.</p>
  <details>
  <summary><h3>A. Geometri *Baseline* 4×UT dan Resolusi Interferometri Inframerah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana empat teleskop 8,2 m membentuk 6 *baseline* interferometrik dengan resolusi efektif setara teleskop 130 m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resolusi sudut interferometrik dan lebar *fringe* untuk konfigurasi 4×UT VLTI pada pita-K (2,2 μm).</p>
  <h4>Poin bahasan</h4><p>Panjang *baseline* proyeksi B antara UT1–UT4 (rentang ~47–130 m); frekuensi spasial u = B/λ; perbedaan resolusi antara aperture tunggal (D = 8,2 m → ~55 mas) dan interferometri (B = 130 m → ~3,5 mas, dengan presisi lokasi fasa ~50 μas).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor baseline proyeksi B⃗_ij; jarak fringe λ/B; presisi astrometri fase σ_θ ≈ (λ / 2πB) · (1/SNR).</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_res [mas] = (λ/B) × 206.265.000 ≈ 206,265 × (2,2 μm / B [m]). Prosedur evaluasi SNR: untuk target majemuk S2 + Sgr A* dengan selisih posisi Δθ, fase visibilitas berosilasi sebanding dengan 2π (B⃗ · Δθ⃗) / λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada B = 130 m dan λ = 2,2 μm, jarak fringe λ/B = 3,49 mas. Dengan SNR interferometrik = 12 per baseline dan 6 baseline, presisi astrometri teoritis per epoch mencapai σ_θ ≈ 3.490 / (2π × 12 × √6) ≈ 18,9 μas (dibatasi galat sistematis optik menjadi ~50–65 μas). Latihan: Hitung jarak fringe untuk baseline terpendek VLTI (~47 m) pada λ = 2,2 μm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem *delay line* optik atau teknik kontrol stabilisasi metrologi laser di terowongan VLTI secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan batas difraksi Bab 2A dan menjadi dasar geometri ekstraksi visibilitas di Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resolusi pemisahan sudut fringe (~3,5 mas) dengan presisi penentuan posisi relatif fase (~50 μas).</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2017), A&amp;A 602, A94; GRAVITY Collaboration (2020), A&amp;A 636, L5.</p>
  </details>
  <details>
  <summary><h3>B. Astrometri *Single-Beam* versus *Dual-Beam*</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mode operasi GRAVITY saat S2 dan Sgr A* berada dalam satu serat optik (*single-beam*) maupun ketika terpisah jauh (*dual-beam*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode observasi *single-beam* atau *dual-beam* berdasarkan separasi sudut S2–Sgr A* dan memahami konsekuensi anggaran galatnya.</p>
  <h4>Poin bahasan</h4><p>Ukuran medan serat mode tunggal VLTI/GRAVITY (~60 mas FWHM pada UT); keunggulan *single-beam* di dekat perisentrum 2018–2021 (hampir bebas galat diferensial atmosfer &amp; optik); mode *dual-beam* untuk bintang di luar berkas serat (&gt;60 mas) menggunakan sistem metrologi laser internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan serat FWHM ≈ 1,22 λ/D_UT ≈ 60–70 mas; *differential delay line* (DDL); *metrology zero-point*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk *single-beam*, model visibilitas kompleks dua sumber titik: V(u, v) = [1 + f exp(−2πi(u Δα + v Δδ))] / (1 + f), dengan f = F_SgrA*/F_S2 rasio fluks. Prosedur pemilihan: gunakan *single-beam* bila |Δθ⃗| ≲ 50 mas, alihkan ke *dual-beam* bila |Δθ⃗| &gt; 60 mas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 2018, separasi S2–Sgr A* turun hingga ~14 mas (&lt; 60 mas), sehingga keduanya masuk sekaligus ke dalam satu serat optik GRAVITY dan menghasilkan 54 titik dengan rms ≈ 65 μas (bahkan mencapai ~30–50 μas pada malam terbaik). Latihan: Mengapa rasio fluks f harus dipasangkan sebagai parameter bebas pada fit visibilitas *single-beam*?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas observasi eksoplanet interferometrik GRAVITY di luar pusat galaksi.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data paling presisi bagi deteksi pergeseran merah (Bab 6) dan presesi Schwarzschild (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan profil transmisi Gaussian serat optik saat kedua sumber berada dekat tepi berkas ~40–50 mas, yang mendistorsi rasio fluks efektif f.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2022), A&amp;A 657, L12 (Appendix A.1, arXiv:2112.07478).</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Fase, Visibilitas, dan Fit Multi-Sumber</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah matematis mengubah interferogram biner bintang menjadi koordinat (Δα, Δδ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prosedur pemodelan amplitude visibilitas |V| dan fase penutup (*closure phase*) pada data serat tunggal yang memuat lebih dari dua sumber.</p>
  <h4>Poin bahasan</h4><p>Masalah *phase ambiguity* sebesar 2π dalam interferometri; penggunaan *multi-wavelength channels* (dispersi spektral K-band) untuk memecahkan ambiguitas *fringe*; kemunculan bintang ketiga/keempat (misalnya S29, S38, S55) di dalam berkas sentral 2021–2022; fit multi-point-source simultan.</p>
  <h4>Definisi &amp; notasi</h4><p>Visibilitas kuadrat |V|^2; *closure phase* Φ_123 = φ_12 + φ_23 − φ_13; rasio fluks relatif f_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>V(u, v) = Σ_k f_k exp(−2πi(u Δα_k + v Δδ_k)) / Σ_k f_k. Prosedur fit: (1) uji model 2-sumber (S2 + Sgr A*), (2) evaluasi χ^2_red terhadap kanal spektral, (3) tambahkan komponen sumber ke-3 bila terdapat residual periodik di ruang $(u, v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat bintang S29 berada ~30 mas dari Sgr A* pada 2021, model 2-sumber gagal mereproduksi osilasi *closure phase* pada kanal panjang gelombang 2,0–2,4 μm. Menambahkan sumber titik ketiga menurunkan χ^2_red secara drastis sekaligus mencegah bias posisi Sgr A*. Latihan: Hitung jumlah *closure phase* independen untuk larik 4 teleskop VLTI (rumus: (N−1)(N−2)/2).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rekonstruksi citra penuh untuk data *sparse* dengan regularisasi dibahas secara mendalam di Bab 11 (konteks EHT).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual langsung menuju konsep *closure phase* pada interferometri radio VLBI di Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Melakukan fit 2-sumber pada data 2021–2022 ketika bintang S-cluster lain melintas masuk ke berkas serat GRAVITY.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2022), A&amp;A 657, L12 (arXiv:2112.07478).</p>
  </details>
  <details>
  <summary><h3>D. Aberasi Medan Pandang Serat dan Kalibrasi Sistematis</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi keterbatasan optik internal GRAVITY yang harus dikoreksi untuk mempertahankan akurasi puluhan mikrodetik busur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi efek aberasi fase dan transmisi optik lintas medan pandang serat serta mengukur dampaknya terhadap posisi terukur.</p>
  <h4>Poin bahasan</h4><p>Variasi profil kopling serat (*fiber coupling profile*) terhadap posisi sudut off-axis; ketergantungan fase instrumental pada panjang gelombang (dispersi optik); kalibrasi menggunakan bintang biner referensi dengan orbit diketahui; kontribusi error lantai (*noise floor*) sistematis.</p>
  <h4>Definisi &amp; notasi</h4><p>Aberasi fase diferensial Δφ_inst(α, δ, λ); efisiensi kopling η(r) ≈ exp(−(r/w_f)^2); *noise floor* sistematis.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_obs = V_true · exp(i Δφ_inst). Prosedur kalibrasi: petakan aberasi medan pandang dengan menyapu posisi serat melintasi sumber referensi terang, bangun model polinomial koreksi fase terhadap (Δα, Δδ), lalu terapkan pada data Sgr A*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika aberasi tak terkoreksi menghasilkan pergeseran fase 0,05 rad pada baseline 100 m (λ = 2,2 μm), maka bias posisi sistematis adalah δθ = (0,05 / 2π) × 4,54 mas ≈ 36 μas — sebanding dengan seluruh anggaran galat GRAVITY! Latihan: Mengapa koreksi aberasi menjadi jauh lebih penting saat S2 bergerak menjauh dari perisentrum (&gt;30 mas)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan *ray-tracing* optik ZEMAX untuk setiap lensa di dalam kriostat GRAVITY.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan anggaran galat Bab 3B sebelum dibandingkan dengan AO pada Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat astrometri murni terbatas oleh jumlah foton (SNR) tanpa menambahkan *systematic floor* dari aberasi medan pandang.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2021), A&amp;A 647, A59; GRAVITY Collaboration (2022), A&amp;A 657, L12.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Anggaran Galat NACO/NIRC2 vs GRAVITY</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi secara langsung mengapa kombinasi dua generasi instrumen menghasilkan presisi tertinggi pada parameter GR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kontribusi informasi geometris antara data AO jangka panjang (1992–2019) dan data interferometri presisi tinggi (2016–2022).</p>
  <h4>Poin bahasan</h4><p>Perbandingan ukuran galat per titik: NACO (~0,4–1,7 mas), NIRC2 (~0,15–0,4 mas pada epoch baik), GRAVITY (~50–65 μas); peningkatan presisi parameter pergeseran merah f_RS lebih dari 3× lipat dibanding teleskop tunggal; peran komplementer: AO menyediakan *baseline* waktu &gt;25 tahun (1,5+ orbit), GRAVITY mengunci geometri di dekat perisentrum.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor peningkatan presisi R_prec = σ_single / σ_combined; *leverage arm* temporal T_obs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kombinasi berbobot W = C^-1, matriks informasi Fisher total I_tot = I_AO + I_GRAVITY. Prosedur evaluasi: bandingkan luas kontur 1σ pada bidang (M_BH, R_0) dan (f_RS, f_SP) sebelum dan sesudah penyertaan dataset GRAVITY.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rasio galat satu titik NACO flare (1.700 μas) terhadap GRAVITY (65 μas) adalah 1.700 / 65 ≈ 26,2×, setara dengan bobot informasi Fisher (varians terbalik) ~684× lebih besar per epoch! Latihan: Mengapa data GRAVITY 2016–2019 saja tanpa data AO 1995–2016 belum cukup untuk memutus seluruh degenerasi parameter orbit S2?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas sistem interferometri lain di luar VLTI (seperti Keck Interferometer).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan astrometri dan membuka kebutuhan data kecepatan radial 3D pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membuang seluruh data AO lama karena galatnya jauh lebih besar daripada GRAVITY, padahal data AO lama sangat penting untuk menentukan periode orbit dan sumbu semi-mayor.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2020), A&amp;A 636, L5; GRAVITY Collaboration (2022), A&amp;A 657, L12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Spektroskopi Medan Integral dan Ekstraksi Kecepatan Radial S2</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas pengukuran dimensi ketiga kinematika S2 — kecepatan radial (RV) — menggunakan spektrograf medan integral (IFS) Keck/OSIRIS dan VLT/SINFONI.</p>
  <details>
  <summary><h3>A. Spektroskopi Medan Integral: Keck OSIRIS dan VLT SINFONI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kerja *data cube* 3D (x, y, λ) dalam memisahkan spektrum S2 dari bintang tetangga dan emisi gas latar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami struktur *data cube* IFS dan menghitung resolusi kecepatan instrumental dari daya pisah spektral R = λ/Δλ.</p>
  <h4>Poin bahasan</h4><p>Konsep lenslet/image-slicer pada OSIRIS dan SINFONI; daya pisah spektral OSIRIS R ≈ 4.000 pada pita-K; ekstraksi spektrum melalui apertur melingkar dan anulus latar langit; pentingnya tidak menggabungkan malam berbeda ketika solusi panjang gelombang bergeser.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya pisah spektral R = λ/Δλ; elemen resolusi kecepatan Δv_res = c/R; apertur ekstraksi r_ap dan anulus latar [r_in, r_out].</p>
  <h4>Rumus &amp; prosedur</h4><p>Δv_res = c / R. Untuk OSIRIS (R = 4.000): Δv_res = 299.792,458 / 4.000 = 74,95 km s^-1. Prosedur ekstraksi: (1) bangun data cube terkalibrasi, (2) pilih piksel spaxel apertur S2, (3) kurangi estimasi latar dari anulus lokal setelah masking bintang tetangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Walaupun lebar resolusi OSIRIS Δv_res ≈ 75 km/s, dengan SNR kontinum tinggi (&gt;30–50), pusat garis dapat ditentukan jauh lebih presisi dari 1/4–1/5 elemen resolusi (~15–17 km/s). Latihan: Jika R = 1.500 (mode resolusi rendah), berapakah Δv_res dan berapa galat RV tipikal bila SNR sama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spektroskopi celah panjang (long-slit) optik atau instrumen sinar-X.</p>
  <h4>Keterkaitan</h4><p>Menyediakan komponen kecepatan garis pandang V_z untuk pemodelan orbit 3D Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menginterpolasi dan menumpuk spektrum dari dua malam berbeda yang memiliki *wavelength solution* berubah, sehingga memperlebar profil garis dan mendistorsi RV.</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664 (Supplementary Material, arXiv:1907.10731).</p>
  </details>
  <details>
  <summary><h3>B. Garis Brackett-γ (2,1661 μm) dan Kontaminasi *Blend* He I</h3></summary>
  <p><strong>Catatan:</strong> Membahas anatomi spektral bintang tipe-B awal S2 yang mendasari pengukuran pergeseran Doppler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi transisi atom utama pada spektrum pita-K S2 serta memitigasi asimetri garis akibat *blending* garis He I lemah.</p>
  <h4>Poin bahasan</h4><p>Sifat fisis S2 (bintang deret utama tipe B0–2.5V, T_eff ≈ 25.000–30.000 K); garis absorpsi hidrogen Brackett-γ (n = 7→4) pada λ_0 = 2,1661 μm; keberadaan garis helium lemah He I pada 2,1617 μm; mengapa fit Gaussian tunggal gagal menangkap asimetri pada SNR tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran Doppler non-relativistik z_D = (λ_obs − λ_0)/λ_0; jarak panjang gelombang *blend* Δλ_blend = 2,1661 − 2,1617 = 0,0044 μm.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_bias ≈ c · (Δλ_blend / λ_0) · w_He, dengan w_He bobot relatif kontribusi He I. Prosedur: periksa simetri sayap biru garis Br-γ dan sertakan model atmosfer bintang lengkap yang memuat garis He I pada fit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jarak antara garis He I (2,1617 μm) dan Br-γ (2,1661 μm) setara dengan Δv = 299.792,46 × (0,0044 / 2,1661) ≈ 609 km/s. Pada daya pisah R=4.000 (FWHM ≈ 75 km/s), garis He I muncul sebagai bahu biru lemah yang menggeser sentroid fit Gaussian tunggal sebesar beberapa km/s. Latihan: Mengapa bintang S0-2 lebih ideal untuk RV dibanding bintang raksasa dingin di pusat galaksi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan atmosfer NLTE detail atau penentuan kelimpahan unsur kimia S2.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi keunggulan metode pemodelan atmosfer *StarKit* di Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan profil absorpsi Br-γ S2 sebagai Gaussian murni terisolasi pada SNR tinggi, sehingga memunculkan offset sistematis akibat sayap Lorentzian dan *blend* He I.</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664 (arXiv:1907.10731); Martins et al. (2008), ApJ 672, L119.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan Atmosfer Penuh (*StarKit*) vs Fit Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi peningkatan akurasi dan presisi RV ketika seluruh informasi spektral dimodelkan bersama-sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kinerja kuantitatif metode *forward modeling* berbasis grid atmosfer sintetis (*StarKit*) dengan fit Gaussian garis tunggal.</p>
  <h4>Poin bahasan</h4><p>Mekanisme `StarKit`: fit simultan T_eff, log g, [M/H], v sin i, dan RV terhadap grid spektrum bintang; perbandingan galat rata-rata Do et al. (2019): 17 km/s (`StarKit`) vs 30 km/s (Gaussian) — peningkatan faktor ~1,7×; kalibrasi terhadap bintang standar SIMBAD (selisih rata-rata 1,3 ± 1,2 km/s vs 8,3 ± 1,2 km/s).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan rotasi terproyeksi v sin i; offset bias rata-rata ΔRV_SIMBAD; SNR kontinum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor peningkatan presisi f_imp = σ_Gauss / σ_StarKit. Prosedur validasi: (1) uji pipeline pada bintang standar RV diketahui, (2) bandingkan hasil StarKit vs Gaussian per epoch untuk memastikan tidak ada bias skala besar, (3) terapkan ambang SNR kontinum ≥ 20.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada data Do et al. (2019), rata-rata galat RV turun dari 30 km/s menjadi 17 km/s (faktor 30/17 = 1,76×), sedangkan offset rata-rata terhadap SIMBAD membaik dari 8,3 ± 1,2 km/s menjadi 1,3 ± 1,2 km/s (turun &gt;6×). Latihan: Jika suatu dataset memiliki 40 epoch dengan σ = 17 km/s vs 30 km/s, berapa kali lebih besar bobot statistik Σ(1/σ^2) dari metode StarKit?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelatihan model pembelajaran mesin untuk ekstraksi RV.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan RV yang diumpankan ke deteksi pergeseran merah 200 km/s pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fit Gaussian untuk bintang yang mengalami rotasi cepat tanpa mengoreksi pelebaran profil dan *telluric residuals*.</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664 (arXiv:1907.10731); Kerzendorf &amp; Do (2015), StarKit.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Emisi OH Langit, Serapan Tellurik, dan Gas Latar</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi artefak spektral atmosfer Bumi dan gas terionisasi pusat galaksi yang dapat memalsukan pergeseran RV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi sinyal Br-γ S2 dari garis emisi OH langit malam, serapan uap air atmosfer, dan emisi Br-γ gas antar-bintang di sekitar Sgr A*.</p>
  <h4>Poin bahasan</h4><p>Variabilitas kekuatan garis OH dari menit ke menit; penskalaan spektrum langit referensi sebelum pengurangan; masking dua kanal spektral di sekitar residu kuat Br-γ latar; simulasi Monte Carlo untuk mengkuantifikasi bias akibat sisa pengurangan gas (menambah ~14 km/s dalam kuadratur pada kasus tertentu).</p>
  <h4>Definisi &amp; notasi</h4><p>Residu langit ΔS_OH; kontaminasi gas latar lokal; galat kuadratur tambahan σ_MC.</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_RV,tot = √(σ_fit^2 + σ_MC^2). Prosedur Monte Carlo: suntikkan profil residu langit/gas tipikal pada posisi kecepatan S2 yang berbeda-beda di spektrum sintetis, ekstrak ulang RV, dan ukur simpangan baku offset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika galat statistik fit S2 adalah σ_fit = 15 km/s dan simulasi residu gas/OH menunjukkan ketidakpastian tambahan σ_MC = 14 km/s, maka galat total realistis adalah √(15^2 + 14^2) = √421 ≈ 20,5 km/s (bukan 15 km/s). Latihan: Kapan risiko bias garis Br-γ latar menjadi maksimum bagi S2?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan radiatif atmosfer Bumi menggunakan kode cuaca global.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal galat sistematis spektroskopi dalam anggaran galat gabungan Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menekan angka galat RV hanya berdasarkan kovarians formal fit tanpa menambahkan kontribusi Monte Carlo dari residu Br-γ latar.</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664 (Supplementary Material, arXiv:1907.10731).</p>
  </details>
  <details>
  <summary><h3>E. Transformasi Kecepatan Heliosentris dan *Local Standard of Rest* (LSR)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh epoch dari berbagai observatorium (Keck, Gemini, Subaru, VLT) berada pada kerangka kecepatan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi kecepatan radial topocentris mentah menjadi kerangka heliosentris/barisentris dan LSR secara konsisten lintas teleskop.</p>
  <h4>Poin bahasan</h4><p>Proyeksi kecepatan rotasi Bumi (~0,46 km/s di ekuator) dan gerak orbit Bumi (~29,8 km/s) menuju koordinat Sgr A*; konvensi standar LSR (20 km/s menuju α = 18h, δ = +30°, epoch 1900, yakni (U, V, W) ≈ (10, 15, 7) km/s); offset instrumental v_z0 antara dataset Keck/Gemini/Subaru dan VLT/SINFONI.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi barisentris v_bary; koreksi LSR v_LSR; offset nol kecepatan spektrograf v_z0.</p>
  <h4>Rumus &amp; prosedur</h4><p>RV_helio = RV_topo + v_rot + v_orb; RV_LSR = RV_helio + v_☉ · n̂_SgrA*. Prosedur cross-check: gunakan nilai (v_z0) sebagai parameter bebas dalam model orbit gabungan saat mencampurkan data VLT dan Keck.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena amplitudo gerak orbit Bumi adalah ±29,8 km/s sepanjang tahun, mengabaikan koreksi heliosentris akan menghasilkan osilasi palsu hingga ~60 km/s peak-to-peak — hampir 30% dari besar efek pergeseran merah relativistik (~200 km/s) pada perisentrum S2! Latihan: Mengapa koreksi LSR konstan tidak memengaruhi deteksi Υ pada perisentrum selama v_z0 dibiarkan bebas?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas definisi relativistik penuh koreksi waktu kedatangan pulsar (TEMPO2).</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan persiapan data RV sebelum seluruh observabel masuk ke pemodelan orbit Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan data RV berkerangka LSR dari satu literatur dengan data heliosentris dari literatur lain tanpa penyelarasan offset ~10–12 km/s.</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664; Gillessen et al. (2017), ApJ 837, 30.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemodelan Orbit Keplerian vs Post-Newtonian S2 (S0-2)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan model lintasan 3D S2 dari aproksimasi Keplerian hingga persamaan gerak 1PN yang memungkinkan pengukuran simultan M_• dan R_0.</p>
  <details>
  <summary><h3>A. Enam Elemen Orbit Keplerian S2</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter geometri dasar orbit elips ekstrem S2 (P ≈ 16,05 tahun, e ≈ 0,884).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti fisik enam elemen orbit Keplerian dan menghitung kecepatan perisentrum serta aposentrum S2.</p>
  <h4>Poin bahasan</h4><p>Periode P ≈ 16,05 tahun; sumbu semi-mayor sudut a ≈ 0,125″ (~1.035 AU pada R_0 = 8,28 kpc); eksentrisitas tinggi e ≈ 0,884; sudut inklinasi i ≈ 134°, bujur node naik Ω, argumen perisentrum ω, waktu perisentrum T_0 ≈ 2018,38 (19 Mei 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen orbit (P, a, e, i, Ω, ω, T_0); anomali eksentrik E dari persamaan Kepler M_anom = E − e sin E; anomali benar ν.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum III Kepler: M_• = 4π^2 a^3 / (G P^2), dengan a = a_arcsec · R_0. Kecepatan vis-viva: v^2 = GM_• (2/r − 1/a). Prosedur: hitung r_p = a(1−e) dan r_a = a(1+e) lalu tentukan v_p dan v_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan M_• = 4,297×10^6 M_☉, a = 1.035 AU = 1,548×10^14 m, e = 0,884, maka r_p = 120 AU (1,796×10^13 m) dan kecepatan perisentrum v_p = √[GM_•(1+e)/(a(1−e))] ≈ 7.650 km/s (β = v_p/c ≈ 0,0255 atau 2,55% kecepatan cahaya!). Latihan: Hitung kecepatan aposentrum v_a S2 dan rasio v_p / v_a.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika relaksasi *resonant relaxation* gugus bintang S dalam skala jutaan tahun.</p>
  <h4>Keterkaitan</h4><p>Menjadi tebakan awal (initial guess) dan batas fisis bagi model 1PN di Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Memakai hukum III Kepler dengan a dalam detik busur tanpa memperhitungkan degenerasi kubik M_• ∝ R_0^3.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2020), A&amp;A 636, L5; Do et al. (2019), Science 365, 664.</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi Thiele–Innes ke Bidang Langit dan Garis Pandang</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi posisi dan kecepatan dalam bidang orbit 3D menjadi observabel (ΔRA, ΔDec, RV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menerapkan konstanta Thiele–Innes untuk memproyeksikan orbit 3D S2 ke bidang langit pengamat.</p>
  <h4>Poin bahasan</h4><p>Konversi koordinat bidang orbit (X, Y) = (a(cos E − e), a√(1−e^2) sin E) ke kerangka langit (ΔDec, ΔRA, Z); definisi arah +Z menjauhi pengamat sehingga V_Z &gt; 0 berarti gerak menjauh (redshift); simetri degenerasi i vs 180° − i bila hanya memakai astrometri.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta proyeksi (A, B, F, G) Thiele–Innes; koordinat proyeksi langit Δα, Δδ; kecepatan garis pandang V_Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δδ = A X̂ + F Ŷ, Δα = B X̂ + G Ŷ, dengan X̂ = cos E − e, Ŷ = √(1−e^2) sin E. Prosedur: pecahkan persamaan Kepler secara numerik (Newton–Raphson) pada setiap epoch observasi t_k untuk menghasilkan prediksi model.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika S2 diamati tepat pada saat melintas node naik/turun (ω + ν = 0° atau 180°), maka laju perubahan ΔRA dan ΔDec sepenuhnya ditentukan oleh cos Ω dan sin Ω, sementara RV mencapai nilai mendekati ekstrem jika e kecil atau bergeser dekat perisentrum jika e besar. Latihan: Jelaskan bagaimana tanda RV pada Maret–September 2018 memutus ambiguitas tanda sudut inklinasi orbit S2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gangguan perspektif *light-travel-time* orde tinggi selain efek Roemer di Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan geometri orbit Bab 5A ke fungsi prediksi likelihood di Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Salah konvensi tanda +Z (mendekati vs menjauhi pengamat), sehingga arah sumbu Ω atau kecepatan radial terbalik 180°.</p>
  <p><strong>Sumber:</strong> Gillessen et al. (2009), ApJ 692, 1075; Murray &amp; Dermott (1999), Solar System Dynamics.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Gerak 1PN, Efek Roemer, dan Keterlambatan Shapiro</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan koreksi relativitas umum orde pertama agar model akurat pada level mikrodetik busur dan km/s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memformulasi percepatan *first post-Newtonian* (1PN) serta koreksi waktu perambatan cahaya Roemer dan Shapiro pada lintasan S2.</p>
  <h4>Poin bahasan</h4><p>Percepatan 1PN (suku β^2 dan GM/rc^2) yang menghasilkan presesi perisentrum Schwarzschild; efek Roemer Δt_R = Z/c (perbedaan waktu tempuh cahaya antara sisi depan dan belakang orbit); keterlambatan Shapiro Δt_S = (2GM/c^3) ln[(r+Z)/...]; dominasi Roemer (berhari-hari) dibanding Shapiro (detik–menit) di perisentrum S2.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter PPN (β_PPN, γ_PPN); waktu emisi t_em vs waktu penerimaan t_obs = t_em + Δt_R + Δt_S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt_R = Z / c. Di dalam orbit S2, r_p ≈ 120 AU ≈ 16,6 jam cahaya, dan sumbu utama ~2.070 AU ≈ 12 hari cahaya. Integrasi numerik persamaan gerak: gunakan metode Runge–Kutta orde 4/5 (RK45) atau *Dormand–Prince* dengan toleransi relatif &lt; 10^-12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika S2 berada pada Z = 500 AU di belakang Sgr A*, cahaya membutuhkan waktu tambahan Δt_R = 500 × 499,0 s = 249.500 s ≈ 2,89 hari untuk mencapai Bumi. Mengabaikan efek ini menggeser prediksi posisi S2 saat melaju 7.650 km/s di dekat perisentrum! Latihan: Estimasikan orde besar keterlambatan Shapiro untuk t_g ≈ 21,2 s pada Sgr A*.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan efek seret bingkai Lense–Thirring (1,5PN/2PN spin Kerr) sebagai sinyal utama karena amplitudonya masih jauh di bawah batas deteksi S2 saat ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi matematis bagi Bab 6 (pergeseran merah 1PN) dan Bab 7 (presesi Schwarzschild 1PN).</p>
  <h4>Kesalahan umum</h4><p>Memakai formula Keplerian analitik sambil sekadar menambahkan geseran Δω manual tanpa mengintegrasikan persamaan gerak 1PN secara konsisten terhadap posisi dan waktu emisi.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2018), A&amp;A 615, L15; Do et al. (2019), Science 365, 664; Will (2014), Living Rev. Relativ. 17, 4.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi Model 14–17 Parameter Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Merinci daftar lengkap parameter bebas yang dioptimalkan serentak agar bias kerangka acuan tidak merembes ke parameter fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun vektor parameter lengkap θ untuk fit orbit S2 dan memahami alasan setiap parameter gangguan (*nuisance parameter*) harus ikut diestimasi.</p>
  <h4>Poin bahasan</h4><p>6 parameter keadaan awal orbit S2 (x, y, z, v_x, v_y, v_z pada t_0); 2 parameter gravitasi/skala (GM_• atau M_•, R_0); 4 parameter kerangka acuan 2D (x_0, y_0, v_x0, v_y0); 1 parameter offset RV (v_z0); 1–2 parameter uji GR (Υ/f_RS dan f_SP); serta parameter opsional offset instrumen lintas-teleskop dan *extended mass* f_ext.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter fisis utama (*parameters of interest*) vs parameter gangguan (*nuisance parameters*); marginalisasi posterior.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ = (M_•, R_0, x_0, y_0, v_x0, v_y0, v_z0, a, e, i, Ω, ω, T_0, Υ, f_SP). Prosedur: laporkan posterior termarginalisasi p(θ_i | d) = ∫ p(θ | d) dθ_(−i) dengan interval kredibel 68%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Do et al. (2019), model dasar GR (Υ tetap = 1) menggunakan 14–16 parameter, sedangkan model uji bebas menambahkan Υ (menjadi 17 parameter) sehingga korelasi antara Υ, R_0, dan v_z0 terakomodasi penuh dalam posterior akhir. Latihan: Mengapa membekukan (x_0, y_0, v_x0, v_y0) pada nilai nol dapat mengecilkan galat Υ secara artifisial?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan multi-bintang simultan 40+ bintang S-cluster dalam satu likelihood penuh (dibahas ringkas di Bab 7D).</p>
  <h4>Keterkaitan</h4><p>Menyediakan vektor parameter yang digunakan oleh *joint likelihood* pada Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan estimasi R_0 sebagai konstanta tetap saat melakukan fit RV; mengunci R_0 menghilangkan korelasi fisis utama dengan GM_•.</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664 (Table 1, arXiv:1907.10731); GRAVITY Collaboration (2020), A&amp;A 636, L5.</p>
  </details>
  <details>
  <summary><h3>E. Degenerasi $M_\bullet$–$R_0$ dan Eksplorasi Posterior MCMC</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kombinasi astrometri dan spektroskopi memutus degenerasi klasik antara massa dan jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bentuk elips korelasi posterior antara M_• dan R_0 serta memverifikasi konvergensi sampler MCMC pada ruang berdimensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Astrometri murni hanya mengunci rasio M_• / R_0^3; spektroskopi RV memberikan skala kecepatan fisik v ∝ a_ang R_0 / P; kombinasi keduanya mengunci M_• dan R_0 secara terpisah; hasil GRAVITY (2022): M_• ≈ 4,297×10^6 M_☉ dan R_0 ≈ 8.277 pc; diagnostik rantai *autocorrelation time* dan *corner plot*.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien korelasi Pearson ρ(M_•, R_0); jumlah sampel efektif N_eff; waktu autokorelasi τ_auto.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari hukum Kepler, GM_• = (4π^2 / P^2) (a_ang R_0)^3 ⇒ M_• ∝ R_0^3. Dari amplitudo RV K, R_0 ∝ K P / a_ang ⇒ M_• ∝ R_0^1.5–2 pada fit kombinasi. Prosedur MCMC: jalankan ≥ 4 rantai independen dengan *burn-in* 20–30%, pastikan R̂ &lt; 1,01.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rasio massa-ke-jarak M_•/R_0 pada Sgr A* menjadi parameter yang jauh lebih tajam daripada M_• atau R_0 masing-masing karena korelasi positif kuat ρ &gt; 0,9 antara keduanya — sangat ideal untuk menjadi *prior* diameter cincin EHT (θ_g ∝ M_•/R_0)! Latihan: Hitung perubahan M_• (%) apabila R_0 bergeser +1% pada periode dan sudut a_ang tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan jarak pusat galaksi berbasis populasi bintang RR Lyrae atau Cepheid.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan *prior* M_•/R_0 yang nanti dipakai langsung untuk menguji citra EHT Sgr A* di Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan galat M_• dan R_0 sebagai independen ketika menghitung ketidakpastian rasio M_• / R_0 (justru galat rasio jauh lebih kecil akibat korelasi positif).</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2022), A&amp;A 657, L12; Do et al. (2019), Science 365, 664.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengukuran Pergeseran Merah Relativistik pada Perisentrum 2018</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif salah satu pengujian gravitasi kuat paling bersih: deteksi sinyal +200 km/s pada spektrum S2 saat melintas perisentrum Mei 2018.</p>
  <details>
  <summary><h3>A. Dekomposisi Doppler Transversal dan Pergeseran Merah Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dua kontribusi orde O(v^2/c^2) yang secara kebetulan sama besar di titik perisentrum orbit terikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara terpisah besar kontribusi Doppler transversal (relativitas khusus) dan pergeseran merah gravitasi (relativitas umum) pada perisentrum S2.</p>
  <h4>Poin bahasan</h4><p>Ekspansi kecepatan radial teramati hingga orde 1PN; suku v^2/(2c) (Doppler transversal) dan suku GM/(c r) (pergeseran merah gravitasi); pada perisentrum e = 0,884 keduanya memberikan sinyal positif (redshift) dengan total ≈ +200 km/s terhadap orbit Newtonian murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran merah gravitasi Δv_grav = GM / (c r); Doppler transversal Δv_TD = v^2 / (2c); parameter skala gabungan Υ (Do et al.) atau f_RS (GRAVITY).</p>
  <h4>Rumus &amp; prosedur</h4><p>RV = v_z0 + V_Z + Υ [V^2 / (2c) + GM / (c r)]. Prosedur: evaluasi kedua suku pada r_p dan v_p untuk menentukan fraksi kontribusi masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada perisentrum S2 (v_p ≈ 7.650 km/s, r_p ≈ 1,796×10^13 m, M = 4,297×10^6 M_☉): Δv_TD = (7.650)^2 / (2 × 299.792,5) = 97,6 km/s; Δv_grav = (4,297×10^6 × 1,3271×10^20) / (2,9979×10^8 × 1,796×10^13) = 105,9 km/s; total ≈ +203,5 km/s! Latihan: Mengapa Δv_grav sedikit lebih besar dari Δv_TD pada perisentrum orbit elips (bandingkan r_p terhadap sumbu semi-mayor a)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas eksperimen laboratorium Pound–Rebka atau satelit Gravity Probe A.</p>
  <h4>Keterkaitan</h4><p>Menjadi prediksi teoretis yang diuji secara observasional di Bab 6B–6D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh residual +200 km/s semata-mata berasal dari pergeseran merah gravitasi tanpa mengurangkan kontribusi Doppler transversal relativitas khusus (~48%).</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664 (arXiv:1907.10731); GRAVITY Collaboration (2018), A&amp;A 615, L15.</p>
  </details>
  <details>
  <summary><h3>B. Titik Balik Kecepatan Radial 2018 (Maret–September)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi penjadwalan pengamatan kritis pada tiga peristiwa kunci dalam rentang 6 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan pentingnya menangkap puncak positif, perlintasan perisentrum, dan lembah negatif RV S2 pada tahun 2018.</p>
  <h4>Poin bahasan</h4><p>Maret 2018: kecepatan radial maksimum (+4.000 km/s); Mei 2018 (19 Mei): perisentrum T_0 dengan lonjakan sinyal GR ~+200 km/s; September 2018: kecepatan radial minimum (−2.000 km/s); rentang total ~6.000 km/s dalam 6 bulan; peran pengamatan titik balik ketiga (September) oleh Keck/Gemini/Subaru dalam memutus degenerasi T_0.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik balik RV (dRV/dt = 0); rentang dinamis ΔRV_tot = RV_max − RV_min ≈ 6.000 km/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal residual GR berbentuk puncak sempit berlebar ~±1–2 bulan berpusat di T_0. Prosedur kampanye: jadwalkan kadens spektroskopi tinggi (mingguan–bulanan) pada t ∈ [T_0 − 3 bln, T_0 + 4 bln] untuk mengunci kurva latar Newtonian di kedua sisi puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data titik balik September 2018 terlewat, pergeseran kecil pada T_0 (ΔT_0 ≈ 1 hari) dapat menyerap sebagian residual di Mei 2018 karena kemiringan dRV/dt di dekat perisentrum sangat curam (~100 km/s per hari). Latihan: Estimasikan laju percepatan garis pandang maksimum S2 di antara puncak Maret dan lembah September 2018.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemantauan fotometri flare inframerah Sgr A* selama perisentrum 2018.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan strategi pengambilan data Bab 4 dengan hasil statistik Bab 6C dan 6D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengamati tepat di tanggal perisentrum tanpa mengambil sampel memadai di kedua titik balik RV untuk menambatkan orbit Keplerian referensi.</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664 (Fig. 1–2, arXiv:1907.10731).</p>
  </details>
  <details>
  <summary><h3>C. Hasil Independen Keck (Do et al. 2019): $\Upsilon = 0,88 \pm 0,17$</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hasil tim UCLA/Keck yang bersifat independen dan menguji sumber galat sistematis tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi konsistensi hasil Keck 2019 terhadap GR dan menelusuri hubungan parameter Υ dengan parameter standar α.</p>
  <h4>Poin bahasan</h4><p>Penggabungan data Keck/OSIRIS, Gemini North/GNIRS, Subaru/IRCS, plus RV historis Keck/VLT; estimasi bebas parameter pergeseran merah Υ = 0,88 ± 0,16 (stat) ± 0,07 (sys) = 0,88 ± 0,17; parameter pergeseran merah gravitasi murni α = 2(Υ − 1) = −0,24 ± 0,32; konsisten dengan GR (Υ = 1) pada level 1σ dan menyingkirkan Newtonian (Υ = 0) &gt; 5σ.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter skala relativistik Υ (0 = Newtonian, 1 = GR); parameter α = 2(Υ − 1) (jika hanya suku gravitasi diuji).</p>
  <h4>Rumus &amp; prosedur</h4><p>Signifikansi eksklusi Newtonian: Z_excl = Υ / σ_Υ = 0,88 / 0,17 = 5,18σ. Deviasi dari GR: (1 − 0,88) / 0,17 = 0,71σ. Prosedur: laporkan Z_excl bersama galat statistik dan sistematis terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika σ_sys akibat kerangka acuan (±0,07) naik menjadi ±0,15 tanpa kontrol *jackknife*, galat total menjadi √(0,16^2 + 0,15^2) = 0,219, sehingga signifikansi eksklusi turun ke 0,88/0,219 = 4,0σ (gagal melewati ambang penemuan 5σ!). Latihan: Hitung nilai α dan galatnya bila suatu pengukuran baru memperoleh Υ = 1,02 ± 0,05.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji rezim potensial Φ/c^2 ≈ 4×10^−4 pada perisentrum S2, bukan rezim medan sangat kuat di dekat horizon r ~ r_g.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan hasil GRAVITY Collaboration di Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan Υ = 0,88 sebagai 'bukti bahwa GR salah 12%'; nilai 0,88 berjarak hanya 0,71σ dari prediksi eksak GR (Υ = 1,00).</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664 (doi:10.1126/science.aav8137, arXiv:1907.10731).</p>
  </details>
  <details>
  <summary><h3>D. Hasil VLTI/GRAVITY (2018–2019): $f_{\text{RS}} = 1,04 \pm 0,05$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran luar biasa astrometri presisi tinggi dalam memperkecil galat parameter pergeseran merah lebih dari 3× lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana astrometri interferometrik GRAVITY menekan galat f_RS meski efek pergeseran merah sendiri hanya muncul di ruang panjang gelombang.</p>
  <h4>Poin bahasan</h4><p>GRAVITY 2018 pertama kali mendeteksi f_RS = 0,90 ± 0,09(stat) ± 0,15(sys); pembaruan GRAVITY 2019 memperketat ketahanan statistik menjadi f_RS = 1,04 ± 0,05; mekanisme: astrometri 50–65 μas mengunci geometri orbit, M_•, dan R_0 sehingga menghilangkan degenerasi dengan residual RV.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter f_RS (identik fisis dengan Υ dalam konvensi GRAVITY); pengurangan galat fraksional σ_GRAVITY / σ_Keck.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor peningkatan ketajaman uji: 0,17 / 0,05 = 3,4×. Signifikansi terhadap f_RS = 0 mencapai &gt; 20σ pada ketidakpastian formal 0,05. Prosedur: lakukan uji konsistensi silang |Υ_Keck − f_RS,GRAV| / √(σ_Keck^2 + σ_GRAV^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji silang antara Keck (0,88 ± 0,17) dan GRAVITY (1,04 ± 0,05) menghasilkan selisih |1,04 − 0,88| = 0,16 dengan galat gabungan √(0,17^2 + 0,05^2) = 0,177 ⇒ deviasi hanya 0,90σ (sangat konsisten!). Latihan: Hitung rata-rata berbobot invers varians dari Υ_Keck dan f_RS,GRAV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian prinsip ekuivalensi lokal melalui variasi suhu permukaan bintang.</p>
  <h4>Keterkaitan</h4><p>Menyajikan contoh nyata kekuatan sinergi dua tim pesaing/independen sebelum masuk ke presesi Schwarzschild (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketajaman f_RS berasal dari spektrograf GRAVITY semata; peningkatan presisi sebagian besar berasal dari perbaikan kendala astrometri (i, Ω, ω, T_0, M, R_0).</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2018), A&amp;A 615, L15; GRAVITY Collaboration (2019), A&amp;A 625, L10; GRAVITY Collaboration (2020), A&amp;A 636, L5.</p>
  </details>
  <details>
  <summary><h3>E. Uji Sistematis Alternatif dan Eksklusi Hipotesis Non-GR</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah sinyal +200 km/s dapat dipalsukan oleh bintang pendamping, gas angin bintang, atau kesalahan kalibrasi instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi dan mengesampingkan hipotesis tandingan astrofisika terhadap deteksi pergeseran merah relativistik S2.</p>
  <h4>Poin bahasan</h4><p>Uji sensitivitas terhadap keberadaan bintang pendamping masif tak terlihat (biner S2); uji pengaruh geseran tekanan/angin bintang tipe-B; uji sensitivitas terhadap *outlier* satu epoch di dekat Mei 2018 (*leave-one-out*); perbandingan residu terhadap model Newtonian murni (Υ = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji *leave-one-out* (LOO); batas atas massa pendamping m_c; residual terstandarisasi r_i = (d_i − m_i)/σ_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji keberadaan satu titik berpengaruh, hitung ΔΥ_k = Υ_full − Υ_(−k). Jika sinyal GR asli, maka tidak ada satu epoch tunggal pun yang apabila dihapus membuat Υ jatuh ke 0. Prosedur: periksa Δχ^2 antara model Υ = 1 dan Υ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika efek +200 km/s ditiru oleh pendamping biner S2, maka variasi RV periodik tetap akan muncul di luar perisentrum dan melanggar stabilitas orbit pasang surut (radius Roche/Hill) saat S2 berada 120 AU dari Sgr A*. Tidak adanya modulasi periodik beramplitudo ~100–200 km/s menyingkirkan hipotesis biner tersebut. Latihan: Mengapa kombinasi data RV independen dari 4 teleskop berbeda (Keck, VLT, Gemini, Subaru) efektif menyingkirkan galat kalibrasi panjang gelombang tunggal?</p>
  <h4>Batas Cakupan</h4><p>Pembatasan teori gravitasi modifikasi spesifik (seperti Palatini hibrida atau massa graviton Yukawa) dibahas di Bab 7E.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus pergeseran merah 2018 dan membuka analisis presesi orbit multi-tahun pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menerima signifikansi statistik formal χ^2 tanpa menjalankan uji *leave-one-out* untuk mendeteksi satu epoch *flare/blending* yang dominan.</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664; GRAVITY Collaboration (2020), A&amp;A 636, L5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Deteksi Presesi Schwarzschild dan Batas Massa Terperluas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis pengukuran pergeseran perisentrum prograde sebesar ~12′ per orbit oleh VLTI/GRAVITY (2020–2022) dan bagaimana hasil tersebut membatasi massa gelap maupun materi terperluas di dalam orbit S2.</p>
  <details>
  <summary><h3>A. Mekanisme 'Patahan' Lintasan (*Kink*) di Sekitar Perisentrum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa presesi Schwarzschild S2 lebih mudah dideteksi sebagai perubahan arah antara lengan masuk dan keluar daripada rotasi elips penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara geometris presesi *in-plane* per orbit penuh dari deteksi 'kink' sudut pada lintasan masuk–keluar ±1 tahun sekitar perisentrum.</p>
  <h4>Poin bahasan</h4><p>Eksentrisitas ekstrem e = 0,884 memusatkan kelengkungan lintasan 1PN hampir seluruhnya di dekat perisentrum T_0; perbandingan arah gerak masuk (118 pengukuran NACO-AO pra-2018) dan arah keluar (54 pengukuran GRAVITY 2018–2019); mengapa presesi retrograd oleh massa terperluas berlawanan tanda dengan presesi prograd GR.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran sudut perisentrum Δω; tanda presesi prograd (GR, +Δω) vs retrograd (massa terperluas sferis, −Δω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δω_GR = 6π G M_• / [a (1 − e^2) c^2] = 3π r_s / [a (1 − e^2)]. Prosedur observasi: jangkar posisi masuk dengan AO jangka panjang dan ukur arah keluar dengan ketelitian ~50–65 μas pada 2018–2019.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan M_• = 4,297×10^6 M_☉ (r_s = 1,269×10^10 m), a = 1,548×10^14 m, e = 0,884 (1−e^2 = 0,2185), diperoleh Δω_GR = 3π × 1,269×10^10 / (1,548×10^14 × 0,2185) = 3,537×10^−3 rad = 0,2026° = 12,16 menit busur per orbit! Latihan: Pada jarak aposentrum 1.950 AU (~235 mas), berapa jauh (dalam mas) posisi S2 bergeser akibat rotasi 12,16′ tersebut?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas presesi periastron pulsar biner PSR B1913+16 (dibahas pada Buku 43).</p>
  <h4>Keterkaitan</h4><p>Menggunakan dataset gabungan NACO/GRAVITY dari Bab 2E dan Bab 3E serta model 1PN Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Membayangkan presesi S2 harus menunggu puluhan orbit untuk terukur; dengan e = 0,884 dan presisi ~50 μas, efek satu perlintasan perisentrum saja sudah menghasilkan sinyal astrometri &gt;0,8 mas.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2020), A&amp;A 636, L5.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Parameter $f_{\text{SP}}$ dari S2 dan Multi-Bintang</h3></summary>
  <p><strong>Catatan:</strong> Mengulas hasil kuantitatif deteksi pertama presesi Schwarzschild (2020) dan peningkatan akurasinya dengan penambahan bintang S29, S38, dan S55 (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketajaman estimasi parameter presesi f_SP antara fit bintang tunggal S2 dan fit gabungan empat bintang.</p>
  <h4>Poin bahasan</h4><p>GRAVITY Collaboration (2020): deteksi pertama f_SP = 1,10 ± 0,19 dari orbit S2 (menyingkirkan f_SP = 0 sebesar ~5,8σ); GRAVITY Collaboration (2022): pembaruan dengan data astrometri lanjutan 2021–2022 dan bintang S29, S38, serta S55 yang memperketat batas f_SP dan mengonfirmasi konsistensi kuat terhadap GR (f_SP = 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter skala presesi f_SP (f_SP = 0 berarti elips Keplerian tertutup; f_SP = 1 berarti presesi GR eksak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δω_obs = f_SP · Δω_GR. Signifikansi deteksi: Z = f_SP / σ_f. Pada hasil 2020: Z = 1,10 / 0,19 ≈ 5,79σ. Prosedur: periksa konsistensi nilai f_SP antara fit S2 saja dan fit multi-bintang untuk mendeteksi potensi bias lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jarak aposentrum ~235 mas, Δω_GR = 0,2026° setara dengan pergeseran lintasan ≈ 235 × 3,54×10^−3 ≈ 0,83 mas. Dibandingkan galat posisi GRAVITY ~0,05–0,065 mas per titik di banyak epoch, sinyal 0,83 mas mudah terdeteksi pada tingkat &gt;5σ. Latihan: Mengapa penambahan bintang S29 yang melintas sangat dekat pada 2021 membantu menekan degenerasi antara f_SP dan massa terperluas?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan populasi ratusan bintang S-cluster di luar jarak 1 detik busur.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi batas atas massa terperluas di Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa presesi S2 sudah cukup tajam untuk mengukur parameter spin Kerr Sgr A* (efek Lense–Thirring membutuhkan presisi ~10–100× lebih tinggi atau bintang lebih dekat).</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2020), A&amp;A 636, L5; GRAVITY Collaboration (2022), A&amp;A 657, L12 (arXiv:2112.07478).</p>
  </details>
  <details>
  <summary><h3>C. Batas Atas Massa Terperluas di Dalam Orbit S2</h3></summary>
  <p><strong>Catatan:</strong> Mengubah ketidakadaan presesi retrograd menjadi batas astrofisika ketat atas kepadatan lubang hitam massa bintang dan materi gelap di sekitar Sgr A*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan batas atas fraksi massa terperluas (f_ext = M_ext / M_•) di antara perisentrum dan aposentrum S2 dari deviasi presesi Schwarzschild.</p>
  <h4>Poin bahasan</h4><p>Distribusi massa sferis terperluas (gugus sisa bintang/bintang neutron/lubang hitam massa bintang atau *dark matter spike*) menghasilkan presesi retrograd; hasil GRAVITY (2020/2022): massa terperluas di dalam orbit S2 tidak dapat melebihi ≈ 0,1% dari M_• (~3.000–4.000 M_☉); implikasi terhadap model *cusp* Bahcall–Wolf.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi massa terperluas f_ext = M_ext(r &lt; r_a) / M_•; profil densitas daya ρ(r) ∝ r^−γ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f_ext kecil, presesi retrograd kira-kira Δω_ext ≈ −π f_ext √(1 − e^2) (untuk profil seragam). Batas total teramati: Δω_obs = f_SP Δω_GR + Δω_ext. Prosedur: petakan kontur 99% di bidang (f_SP, M_ext) dengan mengunci f_SP = 1 untuk mendapat batas atas M_ext.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan M_• = 4,3×10^6 M_☉, batas atas 0,1% berarti total massa bintang, sisa bintang, dan materi gelap di dalam bola berjari-jari ~2.000 AU (aposentrum S2) harus &lt; 4.300 M_☉. Jika suatu model memprediksi 40.000 M_☉ di dalam orbit S2 (1%), maka presesi retrogradnya akan menghapus sinyal prograd GR! Latihan: Hitung densitas massa rata-rata maksimum (dalam M_☉/pc^3) di dalam bola berjari-jari r_a = 1.950 AU ≈ 0,00945 pc.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas massa materi gelap pada skala kpc kurva rotasi Bima Sakti.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan analisis batas kompak pada Buku 42 dan diskusi objek kompak eksotis di Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan batas 0,1% sebagai bukti tidak adanya sama sekali bintang neutron atau lubang hitam kecil di pusat galaksi; model Bahcall–Wolf realistis memang memprediksi hanya puluhan–ratusan M_☉ di dalam orbit S2.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2020), A&amp;A 636, L5; GRAVITY Collaboration (2022), A&amp;A 657, L12 (arXiv:2112.07478).</p>
  </details>
  <details>
  <summary><h3>D. Batas Objek Ketiga Kompak (IMBH) di Sekitar Sgr A*</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi skenario lubang hitam bermassa menengah (IMBH) yang mengorbit bersama Sgr A* menggunakan stabilitas orbit S2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana ketiadaan gangguan astrometri pada S2 membatasi massa maksimum objek ketiga kompak di dalam detik busur pusat.</p>
  <h4>Poin bahasan</h4><p>Batas atas massa objek ketiga kompak &lt; ~1.000 M_☉ di dalam detik busur pusat (GRAVITY 2020); mekanisme gangguan: gerak refleks Sgr A* terhadap pusat massa biner Sgr A*–IMBH serta resonansi Kozai–Lidov pada bintang S; sinergi dengan batas gerak diri (*proper motion*) radio Sgr A* (VLBA).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pemisahan biner a_bin; rasio massa q_bin = m_IMBH / M_•; amplitudo goyangan refleks r_reflex = a_bin q_bin / (1 + q_bin).</p>
  <h4>Rumus &amp; prosedur</h4><p>r_reflex [mas] ≈ a_bin [mas] · (m_IMBH / M_•) untuk m_IMBH ≪ M_•. Prosedur: simulasi perturbasi N-benda untuk kisi (m_IMBH, a_bin) lalu bandingkan dengan batas residual astrometri GRAVITY (~50–65 μas) dan batas VLBA (&lt; 1 km/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah IMBH bermassa m_IMBH = 1.000 M_☉ mengorbit Sgr A* pada jarak a_bin = 100 mas (q = 2,3×10^−4), maka goyangan refleks Sgr A* adalah ~0,023 mas (23 μas), mendekati batas sensitivitas GRAVITY multi-epoch. IMBH bermassa 10.000 M_☉ pada jarak yang sama akan menghasilkan goyangan 230 μas dan langsung terdeteksi! Latihan: Mengapa kombinasi batas GRAVITY dan VLBA lebih kuat daripada satu metode saja?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembentukan IMBH di gugus bintang muda atau deteksi gelombang gravitasi IMBH.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas massa terperluas Bab 7C dan beririsan dengan metode *proper motion* radio pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan periode orbit IMBH saat membandingkan batas refleks: IMBH yang terlalu dekat (periode jam–hari) dapat ter-rata-ratakan oleh epoch observasi tahunan jika tidak diuji dengan kadens tinggi.</p>
  <p><strong>Sumber:</strong> GRAVITY Collaboration (2020), A&amp;A 636, L5; Reid &amp; Brunthaler (2020), ApJ 892, 39.</p>
  </details>
  <details>
  <summary><h3>E. Uji Potensi Yukawa dan Batas Atas Massa Graviton</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan presesi Schwarzschild S2 menjadi batas fenomologis pada teori gravitasi termodifikasi jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan deviasi parameter presesi f_SP ke parameter potensi Yukawa (δ, λ_Y) serta menurunkan batas atas orde besar massa graviton m_g.</p>
  <h4>Poin bahasan</h4><p>Modifikasi potensial gravitasi Newtonian V(r) = −(GM/r) [1 + δ e^(−r/λ_Y)]; kontribusi presesi tambahan yang bergantung pada panjang gelombang Compton graviton λ_g = h/(m_g c); perbandingan batas graviton dari orbit S2 (~10^−21–10^−22 eV) terhadap batas LIGO/Virgo dan Tata Surya.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang gelombang Compton λ_g = h/(m_g c); kekuatan interaksi kelima δ; massa graviton m_g (eV/c^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk r ≪ λ_g, suku koreksi Yukawa pada presesi per orbit menghasilkan pembatasan λ_g ≳ √(a r_p / Δf_SP) secara kualitatif. Konversi: m_g [eV/c^2] ≈ 1,24×10^−6 / λ_g [m]. Prosedur: gunakan estimasi f_SP beserta batas kesalahannya untuk memetakan daerah yang diizinkan di bidang (δ, λ_Y).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika batas bawah panjang gelombang Compton dari presesi S-stars mencapai λ_g ≈ 3×10^15 m (~20.000 AU), maka batas atas massa graviton adalah m_g = 1,24×10^−6 / (3×10^15) ≈ 4,1×10^−22 eV/c^2. Latihan: Mengapa bintang S dengan sumbu semi-mayor lebih besar tetap berguna untuk membatasi interaksi jarak jauh tipe Yukawa?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan Lagrangian teori gravitasi masif dRGT atau model Palatini hibrida secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menyajikan contoh aplikasi langsung f_SP ke fisika fundamental sebelum beralih ke kasus kedua (M87*) di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan batas m_g dari presesi orbit statis dengan batas dispersi gelombang gravitasi LVK tanpa menyebutkan asumsi model teori yang berbeda.</p>
  <p><strong>Sumber:</strong> Borka et al. (2021), Universe 7, 407; Jovanović et al. (2024), Symmetry 16, 397; GRAVITY Collaboration (2020), A&amp;A 636, L5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengukuran Massa Dinamika Bintang vs Gas pada M87*</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas studi kasus paling terkenal tentang bias sistematis astrofisika sebelum EHT 2019: selisih faktor ~2 antara massa M87* dari dinamika bintang (Gebhardt et al. 2011) dan dinamika gas (Walsh et al. 2013).</p>
  <details>
  <summary><h3>A. Penentuan Jarak M87 dengan *Surface Brightness Fluctuations*</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan penyebut jarak D yang menentukan konversi ukuran sudut cincin EHT menjadi massa fisik dalam M_☉.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana jarak M87 (16,8^{+0,8}_{−0,7} Mpc) diukur dan mengapa galat jarak mendominasi galat massa absolut EHT.</p>
  <h4>Poin bahasan</h4><p>Posisi M87 di pusat Gugus Virgo; penggunaan metode *Surface Brightness Fluctuations* (SBF), *Tip of the Red Giant Branch* (TRGB), dan *Planetary Nebula Luminosity Function* (PNLF); adopsi konsensus EHT 2019: D = 16,8^{+0,8}_{−0,7} Mpc (~4,5% ketidakpastian); dampak proporsionalitas M ∝ D.</p>
  <h4>Definisi &amp; notasi</h4><p>Fluktuasi kecerahan permukaan (SBF); modulus jarak μ = 5 log_10(D/10 pc); radius pengaruh gravitasi R_infl = GM_•/σ_*^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk M87* dengan σ_* ≈ 325 km/s dan M_• ≈ 6,5×10^9 M_☉, R_infl ≈ 265 pc ≈ 3,3″ pada D = 16,8 Mpc. Prosedur: gabungkan estimasi jarak independen dengan ketidakpastian sistematis kalibrasi titik nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika jarak M87 ternyata bergeser +5% (dari 16,8 menjadi 17,64 Mpc), maka seluruh massa yang diinferensi dari rasio sudut θ_g ∝ M/D (EHT maupun dinamika) akan ikut naik sebesar +5% (dari 6,5×10^9 menjadi 6,83×10^9 M_☉). Latihan: Hitung modulus jarak μ untuk D = 16,8 Mpc dan selisih Δμ akibat galat +0,8 Mpc.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi tangga jarak kosmik secara penuh (ditangani oleh Buku 40).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat konversi massa–sudut untuk Bab 8B, Bab 8C, dan Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan massa M87* dari dua makalah berbeda tanpa menyamakan asumsi jarak D terlebih dahulu (misalnya 16,4 Mpc vs 17,9 Mpc).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L6 (arXiv:1906.11243); Cantiello et al. (2018), ApJ 854, L31.</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan Orbit Bintang Schwarzschild 3-Integral (Gebhardt et al. 2011)</h3></summary>
  <p><strong>Catatan:</strong> Membedah metode dinamika bintang berbasis spektroskopi integral medan yang menghasilkan massa M_• = (6,6 ± 0,4)×10^9 M_☉.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja metode superposisi orbit Schwarzschild dalam memodelkan profil kecepatan garis pandang (LOSVD) bintang di pusat M87.</p>
  <h4>Poin bahasan</h4><p>Pengamatan NIFS/Gemini (optik adaptif) + spektrograf medan lebar; pemodelan *line-of-sight velocity distribution* (LOSVD) dengan ekspansi Gauss–Hermite (v, σ, h_3, h_4); peran parameter rasio massa-terhadap-cahaya bintang (M/L)_* dan halo materi gelap (NFW); hasil M_• = (6,6 ± 0,4)×10^9 M_☉ (pada D = 17,9 Mpc; diskalakan ke 16,8 Mpc ≈ 6,2×10^9 M_☉).</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi kecepatan garis pandang (LOSVD); koefisien Gauss–Hermite h_3 (skewness) dan h_4 (kurtosis); rasio massa-terhadap-cahaya Υ_* = M/L.</p>
  <h4>Rumus &amp; prosedur</h4><p>χ^2 = Σ_j [(q_j,obs − q_j,mod)/σ_j]^2 dengan q_j meliputi momen LOSVD dan profil kecerahan permukaan. Prosedur: bangun pustaka ribuan orbit dalam potensial Φ(r) = Φ_BH + Φ_* + Φ_DM, lalu cari bobot non-negatif orbit menggunakan pemrograman kuadratik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kita menyamakan jarak D dari 17,9 Mpc ke 16,8 Mpc, estimasi Gebhardt et al. (2011) turun secara linear sebesar 16,8 / 17,9 = 0,9385, menjadi (6,6 × 0,9385) = 6,19×10^9 M_☉ (≈ 6,2×10^9 M_☉). Latihan: Mengapa pengukuran koefisien h_4 membantu memutus degenerasi antara M_• dan anisotropi orbit bintang?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika galaksi elips non-sferis triaxial penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap metode dinamika gas di Bab 8C dan uji silang EHT di Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan bintang dalam halo gelap tanpa menguji sensitivitas degenerasi antara Υ_* tinggi dan M_• rendah.</p>
  <p><strong>Sumber:</strong> Gebhardt et al. (2011), ApJ 729, 119; Event Horizon Telescope Collaboration (2019), ApJL 875, L6.</p>
  </details>
  <details>
  <summary><h3>C. Dinamika Piringan Gas Terionisasi HST/STIS (Walsh et al. 2013)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengukuran massa dari kurva rotasi garis emisi Hα dan [N II] yang menghasilkan angka hampir separuh dari dinamika bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prosedur fit piringan gas Keplerian tipis pada data HST/STIS dan mengidentifikasi parameter paling sensitifnya (inklinasi i).</p>
  <h4>Poin bahasan</h4><p>Pengamatan spektroskopi celah ganda HST/STIS (garis Hα dan [N II] λ6583); asumsi piringan gas dingin tipis berotasi melingkar sempurna; hasil Walsh et al. (2013): M_• = (3,5^{+0,9}_{−0,7})×10^9 M_☉, inklinasi i = 42°^{+5°}_{−7°}, v_sys = 1.335 km/s; galat konvolusi PSF *Tiny Tim* (0,4″).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan rotasi Keplerian v_c(r) = √(GM_•/r); kecepatan proyeksi v_obs = v_sys + v_c(r) sin i cos φ; dispersi kecepatan intrinsik σ_gas.</p>
  <h4>Rumus &amp; prosedur</h4><p>M_• ∝ (v_obs − v_sys)^2 / sin^2 i. Sensitivitas terhadap inklinasi: |dM/M| = 2 |cot i| |di|. Prosedur: konvolusi model piringan 2D dengan PSF instrumen dan respons celah sebelum dibandingkan dengan spektrum teramati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada inklinasi i = 42° (sin 42° = 0,669), jika inklinasi sebenarnya lebih kecil 10° (i = 32°, sin 32° = 0,530), maka faktor (sin 42° / sin 32°)^2 = 1,59 — massa M_• melonjak +59% dari 3,5×10^9 menjadi 5,6×10^9 M_☉! Latihan: Hitung sensitivitas |dM/M| per 1° kesalahan inklinasi pada i = 42°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan jet MHD besar M87 pada skala kiloparsek.</p>
  <h4>Keterkaitan</h4><p>Menyajikan titik konflik utama yang dievaluasi ulang pada Bab 8D dan diselesaikan oleh EHT di Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh gas berada tepat pada rotasi melingkar dingin tanpa memperhitungkan dukungan tekanan turbulen (yang menyebabkan *underestimate* massa).</p>
  <p><strong>Sumber:</strong> Walsh et al. (2013), ApJ 770, 86 (arXiv:1304.7273).</p>
  </details>
  <details>
  <summary><h3>D. Dispersi Kecepatan Asimetris, Inklinasi, dan Bias Model</h3></summary>
  <p><strong>Catatan:</strong> Membedah akar fisik mengapa metode dinamika gas di M87 menghasilkan massa lebih rendah dibanding metode bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh *asymmetric drift* akibat turbulensi gas dan asimetri profil dispersi kecepatan terhadap estimasi massa M87*.</p>
  <h4>Poin bahasan</h4><p>Profil dispersi kecepatan gas yang asimetris di sekitar jet satu sisi M87 (461 km/s vs 263 km/s pada sisi berlawanan); koreksi *asymmetric drift* pada Walsh et al. (2013) hanya menaikkan massa ~6% (dari 3,5 ke 3,7×10^9 M_☉); risiko ketidak-melingkaran piringan atau gangguan aliran keluar (*outflow*) jet; perbandingan galaksi uji (NGC 3227, NGC 4258 konsisten, sedangkan beberapa galaksi elips masif berbeda faktor 2–5).</p>
  <h4>Definisi &amp; notasi</h4><p>*Asymmetric drift* v_c^2 = v_φ^2 + σ_r^2 [−d ln(ρσ_r^2)/d ln r + ...]; dukungan tekanan termal/turbulen.</p>
  <h4>Rumus &amp; prosedur</h4><p>M_true ≈ M_rot (1 + k (σ_gas / v_φ)^2), dengan k ∼ O(1) bergantung pada gradien densitas. Prosedur audit: periksa rasio σ_gas / v_φ; jika rasio &gt; 0,3, asumsi piringan dingin tipis tidak lagi aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pada jari-jari inti gas σ_gas ≈ 300 km/s dan v_φ ≈ 400 km/s (σ_gas/v_φ = 0,75), maka dukungan turbulensi σ^2/v^2 = 0,56 sangat besar sehingga estimasi massa berbasis rotasi murni rentan mengalami bias sistematis ke bawah. Latihan: Mengapa asimetri dispersi 461 vs 263 km/s mengisyaratkan interaksi fisik dengan jet relativistik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi hidrodinamika 3D interaksi jet–ISM penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pelajaran kunci mengapa pengukuran independen berskala horizon (EHT) sangat dibutuhkan.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu nilai dinamika (gas atau bintang) sebagai 'prior mutlak' tanpa memeriksa syarat validitas fisis piringan gas tipis.</p>
  <p><strong>Sumber:</strong> Walsh et al. (2013), ApJ 770, 86 (arXiv:1304.7273); Event Horizon Telescope Collaboration (2019), ApJL 875, L6.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Strategis dari Diskrepansi Faktor 2 Sebelum EHT</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prinsip verifikasi silang antar-metode sebelum membahas pencitraan horizon peristiwa M87*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang strategi evaluasi risiko sistematis ketika dua metode mapan menghasilkan hasil yang bertentangan &gt;3σ.</p>
  <h4>Poin bahasan</h4><p>Diskrepansi 6,6×10^9 M_☉ (bintang) vs 3,5×10^9 M_☉ (gas) menyiratkan prediksi diameter bayangan EHT yang sangat berbeda: ~42 μas vs ~22 μas; risiko jika EHT memakai prior tunggal yang keliru; pentingnya *blind analysis* di mana tim pencitraan EHT tidak mengunci diameter cincin pada salah satu angka dinamika.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketegangan statistik T = |M_1 − M_2| / √(σ_1^2 + σ_2^2); bias konfirmasi pra-observasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = |6,6 − 3,5| / √(0,4^2 + 0,8^2) = 3,1 / 0,894 = 3,47σ (pada jarak publikasi masing-masing). Prosedur: laporkan perbandingan skala penuh tanpa memaksakan rata-rata berbobot bila T &gt; 3σ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika EHT 2019 hanya memiliki resolusi ~20 μas, maka prediksi Walsh (22 μas) akan nyaris tidak terpisahkan sebagai cincin berlubang gelap, sedangkan prediksi Gebhardt (42 μas) akan jelas teresolusi menjadi cincin ~2× lebar berkas EHT. Latihan: Mengapa merata-ratakan dua pengukuran yang bertentangan 3,5σ menjadi ~5,0×10^9 M_☉ adalah praktik statistik yang keliru?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail algoritma pencitraan EHT (mulai dibahas di Bab 9–11).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan naratif dan ilmiah langsung dari bagian dinamika orbit/gas (Bab 2–8) menuju bagian VLBI EHT (Bab 9–15).</p>
  <h4>Kesalahan umum</h4><p>Menekan perbedaan antar-metode dengan menaikkan galat acak tanpa menyelidiki bias asumsi model fisik yang mendasarinya.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L1; Event Horizon Telescope Collaboration (2019), ApJL 875, L6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Fisika Very Long Baseline Interferometry (VLBI) 1,3 mm</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip kerja teleskop virtual seukuran Bumi: bagaimana sinyal gelombang milimeter dari delapan observatorium berbeda direkam, disinkronisasi, dan digabung di ruang Fourier.</p>
  <details>
  <summary><h3>A. Teorema van Cittert–Zernike dan Bidang Spasial $(u, v)$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan distribusi kecerahan langit lubang hitam I(x, y) secara eksak dengan visibilitas kompleks V(u, v) yang diukur interferometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan transformasi Fourier 2D antara citra langit sumber dan pengukuran visibilitas pada bidang (u, v).</p>
  <h4>Poin bahasan</h4><p>Proyeksi baseline antar-dua teleskop terhadap arah sumber (u, v, w) dalam satuan panjang gelombang λ; rotasi Bumi (*Earth-rotation aperture synthesis*) menyapu lintasan elips di bidang (u, v); interpretasi komponen (u, v) kecil (struktur skala besar/total fluks) vs besar (tepi tajam cincin).</p>
  <h4>Definisi &amp; notasi</h4><p>Visibilitas kompleks V(u, v) = |V| e^(iφ); koordinat sudut langit (x, y) dalam radian; frekuensi spasial (u, v) = (B_x/λ, B_y/λ) dalam satuan λ (sering ditulis Gλ).</p>
  <h4>Rumus &amp; prosedur</h4><p>V(u, v) = ∬ I(x, y) e^(−2πi(ux + vy)) dx dy. Untuk cincin tipis berdiameter d, visibilitas mengikuti fungsi Bessel J_0(π u d), yang nol pertamanya terjadi di u_1 ≈ 0,7655 / d. Prosedur: estimasi cepat diameter cincin dari lokasi null visibilitas pertama di data amplitude.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk cincin M87* berdiameter d = 42 μas = 2,036×10^−10 rad, nol visibilitas pertama muncul di u_1 ≈ 0,7655 / (2,036×10^−10) = 3,76×10^9 λ = 3,76 Gλ (setara panjang baseline B = 3,76×10^9 × 0,0013 m ≈ 4.890 km!). Latihan: Pada baseline berapa (dalam Gλ) nol kedua visibilitas cincin 42 μas muncul (nol kedua J_0 berada di 5,5201)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema van Cittert–Zernike untuk rezim medan dekat (near-field) atau sumber terpolarisasi penuh (Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar matematis bagi Bab 10 (kalibrasi visibilitas) dan Bab 11 (inversi Fourier menjadi citra).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap titik data di bidang (u, v) merepresentasikan satu piksel pada citra akhir I(x, y); satu titik visibilitas sebenarnya adalah satu koefisien Fourier global seluruh citra.</p>
  <p><strong>Sumber:</strong> Thompson, Moran, &amp; Swenson (2017), Interferometry and Synthesis in Radio Astronomy (3rd ed.); Event Horizon Telescope Collaboration (2019), ApJL 875, L2.</p>
  </details>
  <details>
  <summary><h3>B. Batas Difraksi $\lambda/B$ dan Pemilihan Panjang Gelombang 1,3 mm</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan strategis mengapa EHT beroperasi pada 230 GHz (λ = 1,3 mm) alih-alih frekuensi radio standar atau inframerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resolusi sudut nominal VLBI global dan menyeimbangkan antara ketajaman sudut, transparansi plasma akresi, dan hamburan antar-bintang.</p>
  <h4>Poin bahasan</h4><p>Pada panjang gelombang sentimeter (&gt;3 mm), aliran akresi di sekitar M87* dan Sgr A* masih optik tebal (self-absorbed synchrotron) dan Sgr A* tertutup *interstellar scattering* (θ_scat ∝ λ^2); pada λ = 1,3 mm (230 GHz) plasma menjadi optik tipis di dekat horizon; baseline maksimum ~10.700 km menghasilkan resolusi ~25 μas (setara ~20 μas setelah super-resolusi moderat).</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter Bumi D_⊕ ≈ 12.742 km; resolusi sudut nominal θ_res = λ / B_max; kedalaman optik sinkrotron τ_syn.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_res [μas] = (λ [mm] / B_max [km]) × 206,265. Prosedur seleksi frekuensi: evaluasi kurva τ_syn(ν) dan θ_scat(ν) untuk memastikan bayangan lubang hitam tidak kabur oleh plasma maupun elektron antar-bintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk B_max = 10.700 km dan λ = 1,3 mm, θ_res = (1,3 / 10.700) × 206.265 = 25,06 μas. Jika EHT mengamati pada λ = 3,5 mm (86 GHz), resolusinya hanya 67,5 μas — lebih besar daripada diameter cincin M87* (42 μas) maupun Sgr A* (52 μas)! Latihan: Berapakah resolusi sudut teoritis VLBI seukuran Bumi pada 345 GHz (λ = 0,87 mm)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konsep teknis interferometri optik intensitas atau laser ruang angkasa.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan fisika radiasi sinkrotron dari Buku 44–45 dengan batas instrumen nyata EHT.</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang gelombang yang lebih pendek selalu lebih baik di permukaan Bumi tanpa memperhitungkan lonjakan drastis serapan uap air troposfer pada &gt;300 GHz.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L2; Event Horizon Telescope Collaboration (2019), ApJL 875, L1.</p>
  </details>
  <details>
  <summary><h3>C. Troposfer, Opasitas Uap Air, dan Lokasi Stasiun Kering</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tantangan atmosfer Bumi pada 230 GHz dan mengapa stasiun EHT ditempatkan di gurun tinggi, puncak gunung berapi, dan kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pelemahan sinyal oleh opasitas zenit troposfer τ_0 dan fluktuasi fase cepat akibat turbulensi uap air.</p>
  <h4>Poin bahasan</h4><p>Delapan stasiun EHT 2017 di enam situs (ALMA, APEX, LMT, SMT, JCMT, SMA, IRAM 30 m, SPT); kandungan uap air terpresipitasi (PWV &lt; 1–2 mm); waktu koherensi atmosfer t_coh ≈ 5–10 detik pada 230 GHz; peran suhu sistem efektif T_sys* yang terkoreksi atenuasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Opasitas zenit τ_0; massa udara (*airmass*) X ≈ sec z; suhu sistem terkoreksi T_sys* = T_sys · exp(τ_0 X).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal terukur F_obs = F_true · exp(−τ_0 X). Fluks derau baseline (SEFD): SEFD = (2 k_B T_sys*) / (η_A A_geom). Prosedur cuaca: pantau data radiometer uap air (WVR) dan keputusan *go/no-go* harian sebelum jadwal perekaman dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada elevasi rendah z = 60° (X = sec 60° = 2,0), jika opasitas zenit τ_0 = 0,25 (malam lembab), sinyal teredam sebesar exp(−0,5) = 0,606 (hilang ~39%!), sedangkan pada malam kering (τ_0 = 0,06), transmisi mencapai exp(−0,12) = 0,887 (hilang hanya ~11%). Latihan: Hitung peningkatan rasio SNR jika satu stasiun menggandakan sensitivitasnya melalui *phased-array* seperti ALMA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan meteorologi global ERA5 untuk prediksi cuaca astronomi.</p>
  <h4>Keterkaitan</h4><p>Menentukan nilai SEFD yang masuk langsung ke kalibrasi amplitudo *a priori* pada Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu sistem mentah T_sys tanpa mengoreksi atenuasi troposfer exp(τ_0 X), sehingga fluks sumber tampak menurun tajam pada elevasi rendah.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L2; Event Horizon Telescope Collaboration (2019), ApJL 875, L3.</p>
  </details>
  <details>
  <summary><h3>D. Maser Hidrogen dan Perekaman Lebar Pita Ekstrem (*Mark 6*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana EHT mempertahankan koherensi fase antar-benua tanpa kabel serat optik fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju perekaman data VLBI dan syarat stabilitas frekuensi jam atom maser hidrogen pada 230 GHz.</p>
  <h4>Poin bahasan</h4><p>Penggunaan jam atom maser hidrogen dengan stabilitas Allan deviation σ_y(τ) ~ 10^−14–10^−15; efek penyebaran fase δφ = 2π ν τ σ_y; backend digital R2DBE dan perekam *Mark 6* (64 Gbps per stasiun pada 2017; total ~5 petabyte data mentah dikirim via kargo udara karena keterbatasan internet Kutub Selatan).</p>
  <h4>Definisi &amp; notasi</h4><p>Allan deviation σ_y(τ); lebar pita perekaman Δν (2–4 GHz × 2 polarisasi); *Nyquist sampling* 2-bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju data R_bit = 2 × Δν × n_bit × n_pol. Untuk EHT 2017: dua pita samping × 2 GHz × 2 polarisasi × 2-bit × 2 (Nyquist) = 32–64 Gbps. Koherensi fase mengharuskan δφ ≪ 1 rad selama waktu integrasi τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada frekuensi ν = 230 GHz = 2,3×10^11 Hz dan integrasi τ = 10 s, agar drift fase jam atom &lt; 0,1 rad, stabilitas frekuensi wajib memenuhi σ_y &lt; 0,1 / (2π × 2,3×10^11 × 10) ≈ 6,9×10^−15 — hanya bisa dicapai oleh maser hidrogen berpresisi tinggi! Latihan: Hitung total volume data (dalam TB) yang direkam oleh 1 stasiun pada laju 64 Gbps selama 8 jam pengamatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan sirkuit FPGA internal R2DBE atau protokol pengiriman disk fisik.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data tegangan mentah (voltage stream) untuk korelasi *DiFX* di Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Mengira kesalahan waktu GPS biasa (~10 ns) sudah cukup untuk VLBI 230 GHz; 10 ns setara dengan 2.300 siklus gelombang sehingga menghancurkan interferensi fase.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L2.</p>
  </details>
  <details>
  <summary><h3>E. Penjadwalan Pemindaian dan Lubang Cakupan $(u, v)$</h3></summary>
  <p><strong>Catatan:</strong> Membahas mengapa kualitas citra M87* 2017 dibatasi oleh bentuk cakupan (u, v) yang memiliki celah besar di arah utara–selatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh distribusi geografis stasiun terhadap bentuk berkas sintesis (*synthesized beam*) dan sensitivitas struktur cincin.</p>
  <h4>Poin bahasan</h4><p>Pengamatan simultan memerlukan M87* atau Sgr A* berada di atas horizon bersama bagi ≥ 3–4 teleskop; orientasi dominan EHT 2017 pada arah timur–barat dan diagonal panjang; celah besar utara–selatan yang berisiko membiaskan rekonstruksi eliptisitas cincin; perbaikan cakupan 2018 berkat Greenland Telescope (GLT).</p>
  <h4>Definisi &amp; notasi</h4><p>*Synthesized beam* (dirty beam); *visibility coverage* (u, v); sumbu minor/mayor elips resolusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sumbu utama/minor resolusi sebanding dengan (1/u_max,y, 1/u_max,x). Prosedur: plot kerapatan titik (u, v) bersama lintasan rotasi Bumi sebelum merencanakan kalibrator seperti 3C 279 atau J1924−2914.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika u_max timur–barat mencapai ~8 Gλ tetapi u_max utara–selatan hanya ~5 Gλ di sebagian slot waktu, maka berkas sintesis berbentuk elips memanjang utara–selatan sehingga mengaburkan batas atas–bawah cincin lebih kuat daripada tepi kiri–kanan. Latihan: Mengapa penambahan satu stasiun di lintang tinggi (seperti GLT di Greenland) mengubah keakuratan pengukuran eliptisitas cincin M87* pada 2018?</p>
  <h4>Batas Cakupan</h4><p>Dampak spesifik GLT, Kitt Peak, dan NOEMA pada citra 2018/2021 dibahas rinci di Bab 13A.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal sifat *ill-posed* inversi Fourier pada Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jumlah stasiun saja menentukan kualitas citra tanpa memeriksa apakah stasiun baru benar-benar mengisi celah kosong di bidang (u, v).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L2; Event Horizon Telescope Collaboration (2024), A&amp;A 681, A79.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kalibrasi Data EHT: Dari Pita Magnetik ke Visibilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah alur reduksi data mentah VLBI (*post-processing*) yang mengubah petabyte perekaman tegangan listrik menjadi himpunan visibilitas terkalibrasi siap pakai untuk pencitraan.</p>
  <details>
  <summary><h3>A. Korelasi Silang *DiFX* dan *Fringe-Fitting* (`HOPS`/`CASA`)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan proses pencarian sinyal koheren lemah di tengah dominasi derau termal penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja korelator perangkat lunak *DiFX* dan kalibrasi keterlambatan (*delay*), laju (*rate*), serta fase (*phase*) pada *fringe-fitting*.</p>
  <h4>Poin bahasan</h4><p>Pembentukan fungsi korelasi silang antar-pasangan stasiun dengan koreksi model geometris Bumi; keterlambatan residual Δτ (ns) dan laju tunda Δτ̇ (ps/s) akibat atmosfer dan *clock offset*; dua pipeline independen EHT (`EHT-HOPS` dan `rPICARD/CASA`) untuk memastikan hasil tidak bergantung perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Delay residual τ; delay rate τ̇ = dτ/dt; *fringe SNR*; fase visibilitas teramati φ_ij = φ_src,ij + θ_i − θ_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal terintegrasi dalam ruang (τ, τ̇) dicari untuk memaksimalkan amplitude koheren |Σ V_ij(t, ν) exp(−2πi(ν Δτ + ν_0 Δτ̇ t))|. Prosedur: jalankan fringe-fitting awal pada kalibrator terang (3C 279) lalu terapkan solusi instrumental ke target lemah M87*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika terdapat kesalahan *clock offset* residual Δτ = 10 ns pada lebar pita Δν = 2 GHz, fase akan berputar 20 kali penuh (20 × 2π rad) di sepanjang pita sehingga sinyal saling meniadakan (dekoherensi total) bila tidak dikoreksi oleh fringe-fitting! Latihan: Mengapa pencarian fringe berbasis *global baseline* (memanfaatkan ALMA yang sangat sensitif) meningkatkan SNR pada baseline yang lebih lemah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman paralel MPI di dalam arsitektur korelator *DiFX*.</p>
  <h4>Keterkaitan</h4><p>Menyambung data perekaman Mark 6 (Bab 9D) ke kalibrasi amplitudo (Bab 10B).</p>
  <h4>Kesalahan umum</h4><p>Melakukan integrasi waktu terlalu panjang (&gt;10 s) sebelum mengoreksi *delay rate* atmosfer sehingga amplitudo visibilitas teredam (*coherence loss*).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L3 (Data Processing and Calibration).</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Amplitudo *A Priori* dan Pengukuran SEFD</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengubah koefisien korelasi tanpa dimensi menjadi kerapatan fluks fisik dalam satuan Jansky (Jy).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan kalibrasi amplitudo *a priori* menggunakan data SEFD stasiun dan memverifikasi hasilnya melalui silang-cek *network calibration*.</p>
  <h4>Poin bahasan</h4><p>Pengukuran *System Equivalent Flux Density* (SEFD) per stasiun dari T_sys*, efisiensi bukaan η_A, dan kurva *gain* elevasi; kalibrasi jaringan (*network calibration*) menggunakan stasiun ko-lokasi (ALMA–APEX di Chile, JCMT–SMA di Hawaii) yang memiliki baseline intra-situs sangat pendek; galat kalibrasi amplitudo sisa (~10% pra-selfcal).</p>
  <h4>Definisi &amp; notasi</h4><p>Jansky (1 Jy = 10^−26 W m^−2 Hz^−1); efisiensi bukaan η_A; *gain* kompleks stasiun g_i = |g_i| e^(iθ_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_ij [Jy] = ρ_ij · (√(SEFD_i · SEFD_j)) / η_quant, dengan ρ_ij koefisien korelasi dan η_quant ≈ 0,88 efisiensi kuantisasi 2-bit. Prosedur: terapkan SEFD tiap scan, lalu jalankan *network calibration* pada baseline ko-lokasi untuk memaku fluks skala busur detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ALMA (phased-array, SEFD ≈ 100 Jy) berkorelasi dengan LMT (SEFD ≈ 1.500 Jy) menghasilkan ρ_ij = 0,0023 dengan η_quant = 0,88, maka kerapatan fluks terkorelasinya adalah S_ij = 0,0023 × √(100 × 1.500) / 0,88 = 1,01 Jy! Latihan: Mengapa koreksi efisiensi kuantisasi 2-bit (~0,88) wajib disertakan agar seluruh fluks tidak underestimate ~12%?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran efisiensi permukaan dish radio menggunakan holografi antena.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data amplitudo terkalibrasi yang siap diuji konsistensinya melalui besaran *closure* di Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan galat *gain* amplitudo stasiun sebagai konstan sepanjang malam pada teleskop yang sangat dipengaruhi angin/elevasi seperti LMT.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L3.</p>
  </details>
  <details>
  <summary><h3>C. *Closure Phase* dan *Closure Amplitude* yang Kebal Galat Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan besaran invarian interferometrik yang memampukan EHT melihat bayangan lubang hitam tanpa bergantung penuh pada kalibrasi fase dan gain lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aljabar bahwa *closure phase* dan *closure amplitude* kebal terhadap seluruh galat fase maupun amplitudo berbasis stasiun.</p>
  <h4>Poin bahasan</h4><p>Segitiga teleskop (i, j, k) untuk *closure phase* Φ_ijk; segiempat teleskop (i, j, k, l) untuk *closure amplitude* A_ijkl; jumlah besaran independen untuk N stasiun; mengapa perubahan signifikan Φ_ijk dari 0° atau 180° menjadi bukti langsung asimetri struktur sumber.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_ijk = arg(V_ij V_jk V_ki); A_ijkl = |V_ij| |V_kl| / (|V_ik| |V_jl|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena V_obs,ij = g_i g_j* V_true,ij, maka dalam produk V_ij V_jk V_ki seluruh faktor fase e^(i(θ_i−θ_j + θ_j−θ_k + θ_k−θ_i)) = 1 saling meniadakan. Untuk N stasiun: N_CP = (N−1)(N−2)/2 dan N_CA = N(N−3)/2. Prosedur: gunakan closure quantities untuk memvalidasi model citra bebas dari bias self-calibration.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan 8 stasiun EHT 2017 (yang beroperasi serentak di satu scan), jumlah visibilitas adalah 8×7/2 = 28, sedangkan jumlah closure phase independen adalah 7×6/2 = 21 (75% informasi fase!), dan closure amplitude independen 8×5/2 = 20 (71% informasi amplitudo!). Latihan: Jika suatu sumber benar-benar simetris titik (point-symmetric), berapakah nilai Φ_ijk di seluruh segitiga?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan *closure traces* untuk interferometri terpolarisasi penuh (disebutkan ringkas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Mengembangkan konsep Bab 3C (VLTI 4 teleskop) ke larik global EHT 8 stasiun dan menjadi metrik kecocokan utama di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan seluruh segitiga closure yang mungkin dibentuk sebagai data independen dalam perhitungan χ^2 (sehingga menggandakan bobot statistik secara artifisial).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L3; Blackburn et al. (2020), ApJ 898, 22.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Kesalahan *Non-Closing* dan Konsistensi Bandpass</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi artefak kecil yang gagal tereliminasi oleh besaran *closure* akibat efek instrumen yang bergantung pada baseline atau kanal frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab galat *non-closing* (bandpass, kebocoran polarisasi, efek pita sempit) dan menambahkan *systematic noise budget* yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Penyebab galat *non-closing*: bentuk bandpass tak seragam antar-stasiun, kebocoran polarisasi (D-terms) yang belum terkoreksi pada data Stokes I, serta dekoherensi scan panjang; pengujian konsistensi menggunakan sumber kompak terang (seperti 3C 279 dan J1924) yang *closure phase*-nya diketahui halus; estimasi galat lantai fraksional (~1–2% amplitudo).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat *non-closing* ΔΦ_nc; *systematic error floor* f_sys; *polarization leakage* D.</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_eff^2 = σ_stat^2 + (f_sys |V|)^2. Prosedur audit: hitung *reduced χ^2* dari pengulangan pengukuran *closure* pada waktu berdekatan (intra-scan) dan pada kalibrator; tambahkan f_sys minimal hingga χ^2_red ≈ 1,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada EHT 2017, meski SNR termal baseline ALMA–LMT sangat tinggi (&gt;100), sisa galat non-closing dari ketidaksempurnaan bandpass dan polarisasi membatasi akurasi amplitudo efektif sekitar ~1–2% sehingga menuntut penambahan *systematic floor* dalam seluruh fitting citra. Latihan: Mengapa sumber kalibrator yang teresolusi sebagian (misalnya 3C 279) tetap membutuhkan model struktur saat menguji *non-closing error*?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi polarimetri Stokes (Q, U, V) dan penyelesaian D-terms dibahas tuntas di Bab 15B.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat kualitas data sebelum memasuki tahap pencitraan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan bobot data baseline ALMA mendominasi fit citra secara berlebihan karena hanya memakai galat derau termal tanpa galat lantai *non-closing*.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L3.</p>
  </details>
  <details>
  <summary><h3>E. Protokol *Blind Verification* dan Reduksi Data Independen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana EHT menghindari bias pengamat dalam rekonstruksi data paling bersejarah di astrofisika modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami desain kontrol kualitas tim ganda (*blind teams*) dan verifikasi lintas-pipeline pada kampanye EHT.</p>
  <h4>Poin bahasan</h4><p>Pemisahan empat tim pencitraan independen tanpa komunikasi selama 7 minggu pertama; penggunaan tiga perangkat lunak berbeda (`HOPS`, `CASA`, `AIPS`) pada tahap kalibrasi; validasi konsistensi data antar-hari (5, 6, 10, dan 11 April 2017); perbandingan silang *visibility amplitudes* dan *closure phases* antar-pipeline sebelum arsip dirilis.</p>
  <h4>Definisi &amp; notasi</h4><p>*Blinded imaging*; *cross-pipeline verification*; metrik kemiripan citra *Normalized Cross-Correlation* (NXCORR).</p>
  <h4>Rumus &amp; prosedur</h4><p>NXCORR(I_1, I_2) = Σ (I_1 − Ī_1)(I_2 − Ī_2) / [√Σ(I_1 − Ī_1)^2 √Σ(I_2 − Ī_2)^2]. Prosedur: baru buka hasil antar-tim setelah seluruh parameter regularisasi dikunci pada set data uji sintetis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fakta bahwa keempat tim independen EHT (menggunakan kombinasi metode RML dan CLEAN yang berbeda) seluruhnya memunculkan cincin asimetris terang di selatan berdiameter ~42 μas menjadi bukti kuat bahwa struktur cincin berasal dari data langit M87*, bukan artefak preferensi manusia. Latihan: Sebutkan satu kelemahan *blind analysis* bila seluruh tim tetap memakai data input kalibrasi yang sama persis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek manajemen proyek sosiologis atau komunikasi publik kolaborasi besar.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kalibrasi Bab 10 ke rekonstruksi citra multi-algoritma Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyelaraskan tampilan citra antar-metode secara visual sebelum memvalidasi parameter algoritma masing-masing pada data sintetis dengan *ground truth* berbeda.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L4 (Imaging the Central Supermassive Black Hole).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Rekonstruksi Citra M87* 2017 dari Data Jarang (*Sparse*)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas jantung matematika dan komputasi dari 'foto lubang hitam': bagaimana menyelesaikan masalah inversi Fourier tak lengkap (*ill-posed*) menjadi citra cincin ~42 μas yang tervalidasi secara statistik.</p>
  <details>
  <summary><h3>A. Sifat *Ill-Posed* Inversi Fourier Tak Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ada tak hingga banyaknya citra langit berbeda yang secara matematis cocok persis dengan data visibilitas EHT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan ketidaktunggalan solusi dalam rekonstruksi citra interferometrik dan peran regularisasi dalam memilih solusi yang paling fisis.</p>
  <h4>Poin bahasan</h4><p>Rasio cakupan (u, v) EHT yang jarang (jauh dari transformasi Fourier kontinu); ruang nol (*null space*) operator pengukuran Fourier F; bahaya *overfitting* derau dengan frekuensi spasial tinggi palsu; prinsip *parsimony* (kesederhanaan struktur) tanpa menghilangkan bukti fisis.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator pengukuran linear y = F x + n; citra kotor (*dirty image*) I_D = F^† y; *null space* ker(F).</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi umum inversi: x_sol = x_meas + x_null dengan F x_null = 0. Fungsi objektif regularisasi: min_x [χ^2(y, F x) + Σ_k α_k R_k(x)]. Prosedur: wajib menguji apakah fitur penting (seperti depresi gelap tengah) bertahan pada variasi kuat bobot α_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kita menambahkan pola titik berfrekuensi sangat tinggi di luar cakupan u_max ≈ 8 Gλ (skala &lt; 10 μas), visibilitas yang diukur EHT tidak berubah sama sekali; oleh karena itu regularisasi kehalusan (*total variation* atau *beam convolution*) diperlukan untuk mencegah artefak titik palsu. Latihan: Mengapa syarat positivitas kecerahan I(x, y) ≥ 0 mempersempit ruang solusi secara drastis?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori matematis *compressed sensing* atau bukti teorema *Restricted Isometry Property* secara formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi perbandingan tiga keluarga algoritma di Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'foto' M87* adalah hasil perekaman piksel langsung seperti kamera optik CCD, bukan hasil inferensi matematis berregularisasi.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L4.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan `CLEAN`/`DIFMAP`, RML (`eht-imaging`/`SMILI`), dan `THEMIS`</h3></summary>
  <p><strong>Catatan:</strong> Membedah tiga paradigma berbeda yang digunakan EHT untuk membuktikan bahwa morfologi cincin bukan produk satu perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan asumsi implisit, kelebihan, dan keterbatasan keluarga algoritma *inverse modeling* (`CLEAN`), *regularized maximum likelihood* (`RML`), dan *Bayesian forward modeling* (`THEMIS`).</p>
  <h4>Poin bahasan</h4><p>`CLEAN`/`DIFMAP`: dekonvolusi iteratif *point-source components* + konvolusi ulang dengan *restoring beam*; `RML` (`eht-imaging`, `SMILI`): optimasi langsung citra positif dengan suku regularisasi (MEM, TV, l_1) dan pas pada *closure quantities*; `THEMIS`: inferensi Bayesian MCMC langsung pada parameter geometris (cincin + Gaussian) atau raster di ruang visibilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Inverse modeling (`CLEAN`); Forward RML (`eht-imaging`, `SMILI`); *Bayesian geometric modeling* (`THEMIS`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Objektif RML: J(I) = Σ_d α_d χ^2_d(I) − Σ_r β_r S_r(I). Pada `CLEAN`, komponen δ diiterasi dengan *loop gain* γ ≈ 0,05–0,10. Prosedur: jalankan ketiga keluarga independen lalu nilai konsistensi morfologi dan diameter cincin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `CLEAN` cenderung menghasilkan cincin yang tampak sedikit lebih tebal akibat konvolusi *restoring beam* 20 μas, sedangkan RML memungkinkan super-resolusi moderat hingga kontras depresi tengah tampak lebih dalam (&gt;10:1). Keduanya sepakat pada diameter cincin ~42 μas! Latihan: Mengapa metode `THEMIS` langsung memberikan interval kredibel posterior untuk diameter dan lebar cincin sementara `CLEAN` hanya menghasilkan satu citra estimasi titik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma terbaru berbasis *neural fields* / *score-based diffusion* (disinggung di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat kerja bagi proses validasi *Top Set* di Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Memilih hanya satu algoritma yang tampak menghasilkan gambar 'paling halus dan cantik' tanpa menyertakan hasil keluarga pembanding.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L4; Broderick et al. (2020), ApJ 897, 139.</p>
  </details>
  <details>
  <summary><h3>C. Regularisasi Entropi Maksimum, *Total Variation*, dan *Top Set*</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana EHT memilih hyperparameter pencitraan secara objektif tanpa melihat hasil M87*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang survei parameter regularisasi dan menyaring himpunan konfigurasi terbaik (*Top Set*) menggunakan pustaka data sintetis.</p>
  <h4>Poin bahasan</h4><p>Fungsi regularisasi utama: entropi maksimum relatif (MEM), *Total Variation* (TV, mendorong tepi tajam seragam), *Total Squared Variation* (TSV, mendorong kehalusan), serta sparsitas l_1; survei ribuan kombinasi bobot parameter pada 4 bentuk sumber sintetis (cincin, sabit, piringan berisi, dua Gaussian); definisi *Top Set* yang mampu memulihkan keempat bentuk tersebut dengan NXCORR tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Entropi relatif S_MEM = −Σ I_i ln(I_i/M_i); Total Variation S_TV = Σ √[(Δ_x I)^2 + (Δ_y I)^2]; *Top Set*.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_TSV = Σ [(Δ_x I)^2 + (Δ_y I)^2]. Kriteria *Top Set*: konfigurasi (α, β) hanya lolos jika NXCORR terhadap *ground truth* memenuhi ambang pada **semua** objek uji sintetis — bukan hanya pada model cincin! Prosedur: kunci Top Set sebelum menerapkannya ke data M87* nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu kombinasi parameter (misalnya bobot TV sangat tinggi + l_1 sangat rendah) secara paksa mengubah sumber 'dua Gaussian' menjadi cincin palsu dalam uji sintetis, maka kombinasi tersebut langsung ditolak dari Top Set agar tidak menimbulkan bias konfirmasi cincin pada M87*. Latihan: Jelaskan perbedaan visual antara efek penalti TV dan penalti TSV pada profil radial tepi cincin lubang hitam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimalisasi numerik L-BFGS internal di balik pustaka `eht-imaging`.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan ketahanan hasil rekonstruksi sebelum parameter morfologi diekstrak pada Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Memilih parameter regularisasi yang 'diketahui bagus untuk cincin', sehingga secara tak sengaja memaksa data non-cincin terlihat seperti cincin.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L4; Chael et al. (2018), ApJ 857, 23.</p>
  </details>
  <details>
  <summary><h3>D. Ekstraksi Diameter, Lebar Cincin, dan Kontras Depresi Tengah</h3></summary>
  <p><strong>Catatan:</strong> Mengubah citra 2D hasil rekonstruksi menjadi besaran angka presisi dengan batang galat realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur diameter cincin d, lebar fraksional W/d, sudut posisi asimetri η, dan rasio kontras kecerahan pusat f_c dari citra EHT.</p>
  <h4>Poin bahasan</h4><p>Ekstraksi profil radial menggunakan algoritma `REx` (*Ring Extractor*) dan `VIDA`; hasil M87* 2017: diameter d = 42 ± 3 μas, lebar fraksional W/d &lt; 0,5, kontras depresi tengah &gt; 10:1 (terhadap rata-rata puncak cincin), sudut posisi kecerahan selatan PA ≈ 180° (arah berlawanan proyeksi jet barat laut); konsistensi di empat hari berbeda (5, 6, 10, 11 April 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter rata-rata d; lebar cincin FWHM W; rasio fluks pusat f_c = I_min / I_ring; sudut posisi asimetri η (diukur timur dari utara).</p>
  <h4>Rumus &amp; prosedur</h4><p>r_peak(φ) = argmax_r I(r, φ); d = 2 ⟨r_peak(φ)⟩_φ; f_c = I(r &lt; 5 μas) / ⟨I(r_peak)⟩. Prosedur: terapkan ekstraksi ke seluruh citra *Top Set* dan model geometris (crescent/m-ring) untuk mengkuantifikasi sebaran sistematis antar-metode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengingat resolusi sintesis EHT adalah ~20 μas, cincin setipis apa pun akan tampak melebar setidaknya hingga ~20 μas; oleh karena itu EHT hanya dapat menetapkan batas atas lebar fraksional W/d &lt; 0,5 (W ≲ 20 μas), bukan mengukur ketebalan sub-cincin foton (~1–2 μas)! Latihan: Hitung jarak sudut puncak ke puncak bila d = 42 μas dan verifikasi bahwa resolusi 20 μas cukup untuk memisahkan kedua sisi cincin (ratio d/θ_res ≈ 2,1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas interpretasi fisika relativistic beaming atau kalibrasi massa α_c (dibahas di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menyediakan pengukuran d = 42 ± 3 μas yang langsung dipetakan ke M/D pada Bab 12C–D.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan lebar cincin hasil konvolusi (~18–20 μas) sebagai lebar fisik sebenarnya dari sub-cincin foton GR.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L4; Event Horizon Telescope Collaboration (2019), ApJL 875, L6.</p>
  </details>
  <details>
  <summary><h3>E. Uji Kekokohan Harian dan Pengujian Hipotesis Non-Cincin</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa cincin M87* bukan fluktuasi sementara atau artefak satu hari pengamatan yang berangin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konsistensi morfologi antar-hari (5, 6, 10, 11 April 2017) serta menguji apakah model non-cincin dapat menyamai kualitas fit data.</p>
  <h4>Poin bahasan</h4><p>Variasi kecil kecerahan selatan antara awal minggu (5–6 April) dan akhir minggu (10–11 April); persistensi diameter 42 μas dan pusat gelap di keempat hari; perbandingan Bayesian evidence antara model cincin/sabit vs model piringan penuh atau sumber ganda Gaussian (ditolak kuat oleh *closure phase* dan lokasi null visibilitas).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi multi-epoch; *evidence ratio* (Δln Z); uji *null baseline*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji konsistensi diameter antar-hari: χ^2_day = Σ [(d_k − d̄)/σ_k]^2 dengan derajat kebebasan dof = 3. Prosedur: periksa residual visibilitas model terbaik vs data teramati di seluruh rentang baseline 0–9 Gλ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model dua Gaussian kompak tanpa lubang gelap memang mampu meniru null pertama di sekitar 3,5 Gλ sepanjang satu sumbu orientasi, tetapi gagal mereproduksi null visibilitas secara simultan pada orientasi timur–barat maupun diagonal, sehingga tidak dapat menjelaskan data 2017. Latihan: Mengapa keberadaan fluktuasi harian pada sudut posisi puncak cincin konsisten dengan skala waktu gravitasi M87* (t_g ≈ 9 jam)?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan lintas-tahun 2017 vs 2018 vs 2021 dibahas secara lengkap di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup rekonstruksi 2017 dan membuka interpretasi fisis GRMHD di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sedikit perbedaan distribusi kecerahan antara 6 April dan 11 April sebagai galat instrumen semata, padahal t_g M87* (~9 jam) memungkinkan evolusi plasma tipis dalam rentang beberapa hari.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L4; Event Horizon Telescope Collaboration (2019), ApJL 875, L5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Ray-Tracing GRMHD dan Pemetaan Diameter ke Rasio M/D</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani geometri cincin terukur (42 ± 3 μas) dengan parameter fisis lubang hitam Kerr melalui pustaka simulasi magnetohidrodinamika relativistik umum (GRMHD) dan *ray-tracing* foton.</p>
  <details>
  <summary><h3>A. Pustaka Simulasi GRMHD: Rezim *MAD* vs *SANE*</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua arsitektur medan magnet akresi utama yang digunakan untuk menafsirkan citra EHT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik fisik, struktur medan magnet, dan kecenderungan pembentukan jet antara model *MAD* dan *SANE*.</p>
  <h4>Poin bahasan</h4><p>*Magnetically Arrested Disk* (MAD): fluks magnetik tinggi Φ_B/√Ṁ ≈ 50, kuat menembus ergosfer, efisiensi jet Blandford–Znajek tinggi; *Standard and Normal Evolution* (SANE): fluks magnetik lemah Φ_B/√Ṁ ≈ 1–5, turbulensi MRI dominan; parameter pustaka EHT 2019: spin a* ∈ [−0,94, +0,94], rasio suhu elektron–ion R_high ∈ [1, 160].</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks magnetik ternormalisasi φ_BH = Φ_B / √(Ṁ r_g^2 c); parameter suhu elektron–ion R_high (model Mościbrodzka: T_p/T_e = R_high β^2/(1+β^2) + R_low/(1+β^2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk plasma termal adiabatik, β = P_gas / P_mag. Pada rezim MAD, medan magnet kuat menurunkan β sehingga elektron di daerah jet/korona menjadi jauh lebih panas daripada di bidang ekuator. Prosedur: pilih model yang lolos sekaligus batas fluks 230 GHz, ukuran cincin, dan daya jet kinetik (&gt;10^42 erg/s untuk M87*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada EHT M87* 2019, sebagian besar model SANE bersuhu ion–elektron dekat (R_high = 1) gagal menghasilkan daya jet relativistik sebesar ~10^42–10^44 erg/s, sehingga model MAD dan SANE ber-R_high tinggi lebih disukai. Latihan: Jelaskan mengapa model MAD cenderung memiliki pola polarisasi linear yang lebih teratur (spiral) dibanding SANE.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi numerik persamaan Riemann solver di dalam kode GRMHD seperti `HARM` atau `BHAC`.</p>
  <h4>Keterkaitan</h4><p>Menyediakan sumber emisi 3D untuk *ray-tracing* (Bab 12B) dan interpretasi polarimetri (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh model GRMHD menghasilkan citra cincin dengan ukuran identik tanpa menguji variasi R_high, spin a*, dan inklinasi.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L5 (Physical Origin of the Asymmetric Ring).</p>
  </details>
  <details>
  <summary><h3>B. *Ray-Tracing* Relativistik (`ipole`/`RAPTOR`) dan Emisi Sinkrotron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengubah snapshot 3D densitas/medan magnet GRMHD menjadi citra sintetik 230 GHz yang terdistorsi gravitasi kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur *general-relativistic radiative transfer* (GRRT) dari pengamat mundur ke dekat horizon peristiwa.</p>
  <h4>Poin bahasan</h4><p>Integrasi geodetika nol mundur (*backward ray-tracing*) dari bidang kamera pengamat menuju metrik Kerr; integrasi persamaan transfer radiatif kovarian sepanjang lintasan (emisi j_ν dan absorpsi α_ν sinkrotron termal); efek *Doppler beaming* yang menerangkan sisi aliran mendekati pengamat; pemisahan emisi langsung (n=0) dan *photon ring* terlensakan (n=1, n=2).</p>
  <h4>Definisi &amp; notasi</h4><p>Intensitas spesifik invarian I_ν / ν^3; faktor pergeseran merah g = ν_obs / ν_em; urutan orbit foton n.</p>
  <h4>Rumus &amp; prosedur</h4><p>d(I_ν / ν^3)/dλ = (j_ν / ν^2) − (ν α_ν) (I_ν / ν^3). Perubahan kecerahan akibat beaming sangat tajam: I_obs ∝ g^3 I_em. Prosedur: lakukan penskalaan kerapatan gas Ṁ agar fluks terintegrasi citra cocok dengan data ALMA (misalnya ~0,5–0,6 Jy untuk cincin kompak M87*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada aliran plasma yang melaju setengah kecepatan cahaya mendekati pengamat dengan g ≈ 1,35, faktor beaming g^3 ≈ 2,46× lebih terang daripada sisi diam, dan dibandingkan sisi menjauh (g ≈ 0,74, g^3 ≈ 0,41) menciptakan kontras kecerahan ~6:1 di sekeliling cincin! Latihan: Mengapa asimetri utara–selatan pada M87* mengharuskan sumbu spin lubang hitam menunjuk menjauhi pengamat di sisi barat laut?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi distribusi elektron non-termal kappa secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simulasi plasma (Bab 12A) ke faktor kalibrasi cincin–bayangan (Bab 12C).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek absorpsi sinkrotron (τ_ν &gt; 1) di dekat bidang tengah ekuator, yang dapat menggeser puncak emisi keluar dari cincin foton tipis.</p>
  <p><strong>Sumber:</strong> Mościbrodzka &amp; Gammie (2018), MNRAS 475, 43 (ipole); Event Horizon Telescope Collaboration (2019), ApJL 875, L5.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Kalibrasi $\alpha_c$: Dari Cincin Teramati ke Bayangan Kerr</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi hubungan — dan ketidakpastian astrofisik — antara puncak cincin emisi tebal dan batas matematis bayangan lubang hitam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan definisi faktor kalibrasi α_c = d_ring / θ_g dan menghitung dampak sebaran astrofisik α_c terhadap galat sistematis massa.</p>
  <h4>Poin bahasan</h4><p>Diameter teoretis bayangan Schwarzschild: d_sh = 6√3 θ_g ≈ 10,392 θ_g; rentang bayangan Kerr untuk semua spin dan inklinasi: ~9,6–10,4 θ_g (variasi hanya ~±4%!); emisi cincin GRMHD tidak tepat jatuh di bayangan kritis, menghasilkan faktor kalibrasi rata-rata α_c ≈ 11,0 ± 0,7 (atau variasi ±6–10% tergantung model); mengapa α_c menjadi penyumbang utama σ_sys massa EHT.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kalibrasi α_c = d_ring / θ_g; radius bayangan kritis r_crit (impact parameter foton tak stabil).</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_g = d_ring / α_c ⇒ M = (c^2 D / G) · (d_ring / α_c). Propagasi galat fraksional: (σ_M / M)^2 = (σ_d / d)^2 + (σ_α / α_c)^2 + (σ_D / D)^2. Prosedur: kalibrasi α_c pada ratusan snapshot GRMHD yang telah disaring secara konsisten terhadap data observasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika d = 42,0 ± 3,0 μas (galat 7,1%), α_c = 11,0 ± 0,7 (galat 6,4%), dan D = 16,8 ± 0,8 Mpc (galat 4,8%), maka galat massa total fraksional adalah √(7,1^2 + 6,4^2 + 4,8^2) = √114,4 = 10,7%, tepat seorde dengan galat total EHT 2019 (~11,2%)! Latihan: Hitung massa M jika d = 42 μas, D = 16,8 Mpc, dan kita salah memakai α_c Schwarzschild murni = 10,39.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan uji non-Kerr δ = (d_obs / d_Kerr) − 1 untuk Sgr A* dibahas lebih lanjut di Bab 17B.</p>
  <h4>Keterkaitan</h4><p>Menyambung hasil d (Bab 11D) ke penentuan massa final M87* (Bab 12D).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan diameter puncak cincin emisi langsung dengan 2 r_crit = 6√3 θ_g tanpa menyertakan ketidakpastian offset astrofisika α_c.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L6 (arXiv:1906.11243); Psaltis et al. (2020), PRL 125, 141104.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan Massa M87* dan Resolusi Konflik Gebhardt vs Walsh</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil akhir bersejarah EHT 2019 dan membandingkannya secara kuantitatif terhadap dinamika bintang dan dinamika gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi signifikansi kesesuaian antara massa EHT M87* dan dinamika bintang serta eksklusi massa dinamika gas.</p>
  <h4>Poin bahasan</h4><p>Hasil EHT 2019 Paper VI: θ_g = 3,8 ± 0,4 μas, yang bersama D = 16,8^{+0,8}_{−0,7} Mpc menghasilkan M_• = (6,5 ± 0,2_stat ± 0,7_sys)×10^9 M_☉; perbandingan terhadap Gebhardt et al. (2011) (6,2×10^9 M_☉ diskalakan ke 16,8 Mpc → selisih &lt;0,5σ); perbandingan terhadap Walsh et al. (2013) (3,5×10^9 M_☉ → tertolak &gt;3σ!).</p>
  <h4>Definisi &amp; notasi</h4><p>θ_g = GM/(c^2 D); uji ketegangan *posterior overlap* antar-metode.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_g [μas] = 9,8706 × 10^−6 × (6,5×10^9) / 16,8 = 3,819 μas. Uji ketegangan Walsh vs EHT: T = |6,5 − 3,5| / √(0,73^2 + 0,85^2) = 3,0 / 1,12 ≈ 2,68σ–3σ tergantung penanganan ekor tak simetris posterior. Prosedur: laporkan massa terpisah σ_stat dan σ_sys untuk transparansi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perbandingan θ_g dari EHT (3,8 ± 0,4 μas) terhadap prediksi Gebhardt (6,2×10^9 M_☉ di 16,8 Mpc → 3,64 μas) cocok sangat erat, membuktikan bahwa pemodelan orbit bintang Schwarzschild mampu mengekstrapolasi massa dari skala ratusan parsek hingga ke skala horizon peristiwa! Latihan: Mengapa selisih 6,5 vs 3,5 menjadi lebih tajam bila diuji di ruang besaran sudut θ_g (bebas galat jarak D)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan ulang dinamika bintang M87 terbaru pasca-2023 dengan detail penuh.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan ketegangan yang diperkenalkan di Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan EHT 'mengukur massa langsung tanpa bergantung pada jarak' — EHT hanya mengukur rasio sudut M/D secara langsung; konversi ke satuan M_☉ tetap membutuhkan jarak D.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L6 (arXiv:1906.11243); Gebhardt et al. (2011), ApJ 729, 119; Walsh et al. (2013), ApJ 770, 86.</p>
  </details>
  <details>
  <summary><h3>E. Batas Kendala Spin $a_*$ dan Kecocokan Model GRMHD</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi apa yang **sudah** dan **belum** bisa disimpulkan secara tegas tentang kecepatan putaran (spin) M87* dari data intensitas total 2017.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas kekuatan kendala spin a* dari citra Stokes I tunggal dan alasan kuat mengapa sebagian model spin non-nol tersingkir sementara spin nol ekstrem sulit dipisahkan.</p>
  <h4>Poin bahasan</h4><p>Kecenderungan asimetri terang selatan membatasi arah proyeksi spin menjauhi kita (sekitar i ≈ 17° terhadap jet Barat Laut); model a* = 0 masih sulit ditolak dari bentuk cincin saja karena batas ketelitian eliptisitas; model spin ekstrem *retrograde* (a* &lt; 0) dan beberapa model *prograde* tertentu ditekan oleh syarat daya jet Blandford–Znajek; kebutuhan polarimetri (Bab 15) dan baseline panjang masa depan untuk mengunci a*.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter spin tak berdimensi a* = cJ / (GM^2) ∈ [−1, +1]; efisiensi ekstraksi energi jet η_jet = P_jet / (Ṁ c^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk daya jet Blandford–Znajek, P_BZ ∝ φ_BH^2 a*^2 Ṁ c^2 (untuk |a*| kecil). Prosedur: gabungkan batas citra EHT dengan batas bawah daya jet P_jet &gt; 10^42 erg/s guna mempersempit parameter spin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu model GRMHD SANE non-berputar (a* = 0) menghasilkan citra cincin 42 μas yang cocok dengan data VLBI 2017, ia tetap gagal secara astrofisika karena P_BZ = 0 tidak sanggup meluncurkan jet kolimasi sepanjang 1,5 kpc M87! Latihan: Mengapa penentuan spin a* secara murni geometris dari bentuk D-shape bayangan membutuhkan ketelitian eliptisitas jauh di bawah ~1–2%?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pembalikan polarisasi M87* (2017–2021) dan hubungannya dengan medan magnet MAD disajikan di Bab 15E.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus analisis M87* 2017 dan membuka perbandingan multi-epok 2018/2021 di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim bahwa EHT 2017 telah mengukur nilai tunggal pasti untuk spin M87* (misalnya a* = 0,90 ± 0,05); data Stokes I 2017 belum dapat mengunci spin tunggal tanpa asumsi astrofisika jet.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L5; Event Horizon Telescope Collaboration (2019), ApJL 875, L6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kampanye Multi-Epok M87* (2018 &amp; 2021) dan Variabilitas Struktur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis konfirmasi bayangan M87* pada kampanye observasi 2018 dan 2021, peran stasiun baru dalam memperbaiki cakupan (u, v), serta pemetaan eliptisitas cincin dan variabilitas turbulen plasma.</p>
  <details>
  <summary><h3>A. Peningkatan Cakupan $(u, v)$: GLT (2018), Kitt Peak &amp; NOEMA (2021)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penambahan teleskop baru menutup celah utara–selatan dan menambahkan baseline pendek untuk menangkap struktur redup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konfigurasi larik EHT 2017, 2018, dan 2021 serta dampaknya terhadap resolusi arah utara–selatan dan sensitivitas polarimetri.</p>
  <h4>Poin bahasan</h4><p>Penambahan Greenland Telescope (GLT) pada 2018 memperkuat cakupan (u, v) arah utara–selatan; penambahan Kitt Peak (Arizona) dan NOEMA (Prancis) pada 2021 meningkatkan sensitivitas serta menghadirkan baseline pendek krusial (NOEMA–IRAM 30 m dan Kitt Peak–SMT); peningkatan perangkat keras di GLT dan JCMT.</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline pendek (*short spacing* &lt; 0,1 Gλ); cakupan (u, v) utara–selatan; sensitivitas terpadu larik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala sudut terbesar yang masih peka direkam: θ_LAS ≈ λ / B_min. Baseline pendek 100–200 km membuka jendela ke struktur pangkal jet seluas ~1–3 mas yang luput dari baseline antar-benua 2017. Prosedur: plot cakupan (u, v) komparatif 2017 vs 2018 vs 2021.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jarak antara Kitt Peak dan SMT (~230 km) pada λ = 1,3 mm memberi frekuensi spasial u ≈ 0,18 Gλ, memungkinkan deteksi fluks redup pangkal jet pada skala ~1,1 mas tepat di luar cincin 42 μas. Latihan: Mengapa penambahan stasiun di lintang tinggi (GLT) tidak memperpanjang baseline maksimum timur–barat tetapi tetap secara drastis memperbaiki bentuk *synthesized beam*?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rencana stasiun masa depan ngEHT (dibahas di Bab 18D).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis lubang cakupan (u, v) Bab 9E dan Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan teleskop baru otomatis mengecilkan diameter cincin; peningkatan cakupan hanya memperketat batas bentuk dan struktur redup di sekeliling cincin.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2024), A&amp;A 681, A79 (doi:10.1051/0004-6361/202347932).</p>
  </details>
  <details>
  <summary><h3>B. Persistensi Diameter Cincin M87*: $43,3^{+1,5}_{−3,1}\,\mu\text{as}$ (2018)</h3></summary>
  <p><strong>Catatan:</strong> Menguji hipotesis inti relativitas umum: apakah ukuran bayangan M87* tetap konstan terhadap waktu meski plasma akresi berubah secara turbulen?</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ukuran cincin M87* 2017 dan 2018 secara statistik serta menilai implikasinya terhadap keabadian metrik ruang-waktu Kerr.</p>
  <h4>Poin bahasan</h4><p>Hasil EHT 2024 (*A&amp;A* 681, A79): diameter median cincin April 2018 adalah 43,3^{+1,5}_{−3,1} μas, sangat konsisten dengan hasil April 2017 (42 ± 3 μas); depresi gelap tengah tetap bertahan dengan kontras tinggi; membuktikan bahwa ukuran cincin ditentukan oleh gravitasi lubang hitam (skala GM/c^2 D), bukan oleh satu ledakan fluks sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>Persistensi diameter d_2018 − d_2017; interval kredibel tak simetris; konsistensi lintas-epok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji beda dua epok: |43,3 − 42,0| = 1,3 μas, dibandingkan galat gabungan konservatif ~√(3,0^2 + 2,3^2) ≈ 3,78 μas ⇒ selisih hanya 0,34σ (sangat konsisten). Prosedur: analisis kedua epok dengan pipeline RML, CLEAN, dan pemodelan geometris identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika diameter cincin ditentukan oleh piringan akresi turbulen semata, variasi fluks tahunan seharusnya menggeser ukuran cincin sebesar puluhan persen. Stabilitas 42,0 → 43,3 μas (±3%) selama satu tahun (~1.000 t_g bagi M87*) adalah bukti kuat dominasi kelengkungan ruang-waktu. Latihan: Berapa banyak waktu gravitasi t_g yang berlalu antara April 2017 dan April 2018 untuk M87* (M = 6,5×10^9 M_☉)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan variabilitas skala menit pada Sgr A* (dibahas di Bab 14B).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 11D dan menjadi bukti penguat bagi uji non-Kerr di Bab 17B.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan pergeseran kecil 42,0 → 43,3 μas sebagai bukti pertumbuhan massa lubang hitam dalam 1 tahun (laju akresi M87* terlalu kecil ribuan orde besar untuk itu).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2024), A&amp;A 681, A79.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Sudut Posisi Puncak Kecerahan (~30°) dan Turbulensi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagian cincin yang *memang* berubah antar-tahun: lokasi titik paling terang bergeser dari selatan ke barat daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran sudut posisi (PA) asimetri kecerahan dari ~180° (2017) ke ~210° (2018) menggunakan model turbulensi plasma GRMHD.</p>
  <h4>Poin bahasan</h4><p>Pergeseran PA ~30° (dari posisi jam 6 menuju posisi jam 5 pada citra EHT 2018); konsistensi yang lebih baik dengan sumbu proyeksi jet besar barat laut; peran turbulensi magnetorotasional (MRI) dan pusaran gas panas sementara di dekat horizon; analisis historis pra-2017 (Wielgus et al. 2020) yang mengindikasikan 'kilau' (*glitter*) serupa pada 2009–2013.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut posisi puncak kecerahan η_pk (diukur timur dari utara); pergeseran sudut ΔPA = η_2018 − η_2017.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔPA ≈ 210° − 180° = +30°. Model GRMHD MAD/SANE memprediksi variasi stokastik PA akibat pergerakan struktur turbulen dengan skala waktu korelasi ~ beberapa hingga puluhan hari pada M87*. Prosedur: bandingkan distribusi ΔPA observasi terhadap simulasi GRMHD jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dalam simulasi GRMHD M87*, arah jet menetapkan nilai rata-rata η_pk, tetapi fluktuasi turbulen dapat menggeser η_pk sebesar ±20°–40° dari tahun ke tahun tanpa mengubah sumbu putar lubang hitam itu sendiri. Latihan: Mengapa perubahan PA tidak boleh langsung ditafsirkan sebagai presesi sumbu spin lubang hitam M87*?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika *quasi-periodic oscillation* (QPO) sinar-X.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perbedaan visual mencolok antara citra rilis 2019 dan rilis 2024 sebelum menganalisis eliptisitas di Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sumbu spin lubang hitam berputar 30° dalam satu tahun — secara fisis mustahil akibat konservasi momentum sudut raksasa M87*.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2024), A&amp;A 681, A79; Wielgus et al. (2020), ApJ 901, 67.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Eliptisitas Cincin ($\tau = 0,08$) dan Bias Algoritma</h3></summary>
  <p><strong>Catatan:</strong> Membahas seberapa bulat sebenarnya cincin M87* dan mengapa cakupan 2017 gagal mengukur eliptisitas secara andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan eliptisitas fisik akibat spin/turbulensi dari bias eliptisitas buatan yang muncul akibat keterbatasan cakupan (u, v) dan *Top Set* pencitraan.</p>
  <h4>Poin bahasan</h4><p>Pada EHT 2017, *Top Set* `eht-imaging` terlalu memfavoritkan cincin bulat (batas atas τ ≲ 0,3); dengan tambahan GLT pada 2018, lima metode independen menemukan eliptisitas rata-rata konsisten τ = 0,08^{+0,03}_{−0,02} pada PA ξ ≈ 50,1° (konsisten pula dengan Tiede &amp; Broderick 2024: τ ≈ 0,09); analisis asal eliptisitas (astrofisika plasma vs gravitasi vs bias pencitraan).</p>
  <h4>Definisi &amp; notasi</h4><p>Eliptisitas τ = 1 − b/a (dengan a sumbu semi-mayor, b semi-minor); sudut posisi sumbu mayor ξ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bayangan Kerr teoretis pada inklinasi kecil i ≈ 17° (M87*), asimetri gravitasi (D-shape) menghasilkan eliptisitas sangat kecil (≲ 1%). Oleh karena itu, τ ≈ 0,08 sebagian besar didorong oleh distribusi emisi plasma asimetris dan/atau keterbatasan resolusi. Prosedur: uji pemulihan τ pada data sintetis dengan sumbu mayor di berbagai sudut ξ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika diameter sumbu mayor cincin adalah 45,0 μas dan sumbu minor 41,4 μas, maka τ = 1 − 41,4/45,0 = 0,08 (selisih hanya 3,6 μas — jauh lebih kecil daripada resolusi sintesis EHT ~20 μas!). Latihan: Mengapa pengukuran τ = 0,08 tidak bisa langsung dipakai untuk mengukur spin M87* tanpa pemodelan plasma GRMHD?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran *quadrupole moment* ruang-waktu dari bentuk bayangan orde sub-mikrodetik busur.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 11C (*Top Set*) dan Bab 12E (batas spin a*).</p>
  <h4>Kesalahan umum</h4><p>Mengartikan τ = 0,08 sebagai bukti langsung bahwa M87* memiliki spin ekstrem dari distorsi bayangan Kerr semata.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2024), A&amp;A 681, A79; Tiede &amp; Broderick (2024), ApJ 964, 52.</p>
  </details>
  <details>
  <summary><h3>E. Kendala Pangkal Jet Relativistik dari Baseline Pendek 2021</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kampanye 2021 mulai menyambungkan 'cincin hitam' skala horizon dengan jet kolimasi raksasa M87.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penambahan baseline pendek (NOEMA–IRAM 30 m, Kitt Peak–SMT) membatasi arah dan lokasi peluncuran pangkal jet M87*.</p>
  <h4>Poin bahasan</h4><p>Pengamatan 2017 gagal melihat pangkal jet yang redup karena tidak memiliki baseline pendek memadai dan keterbatasan rentang dinamis; baseline pendek 2021 memberikan kendala pertama arah emisi pangkal jet; sinergi dengan observasi VLBI 86 GHz (GMVA + ALMA, Lu et al. 2023) yang memotret hubungan cincin dan jet bertepi terang (*edge-brightened*).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang dinamis citra (*dynamic range* DR = I_max / I_noise); sudut bukaan pangkal jet θ_open.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mendeteksi emisi jet yang 100× lebih redup daripada puncak cincin, dibutuhkan DR ≫ 100 dan cakupan Fourier di u ~ 0,1–1 Gλ. Prosedur: lakukan rekonstruksi citra multi-skala dan bandingkan posisi sumbu jet skala 1 mas terhadap jet kpc HST/VLBA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skala ~250 r_s (~1 mas), sudut bukaan awal jet M87 tampak lebar (~60°) sebelum mengalami kolimasi parabolik menuju sudut sempit beberapa derajat pada skala parsek. Latihan: Mengapa penggabungan data 86 GHz (GMVA) dan 230 GHz (EHT) sangat penting untuk melacak plasma jet yang mendingin saat menjauhi lubang hitam?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi percepatan partikel sinar kosmik di dalam jet M87 pada skala kiloparsek.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan interpretasi polarimetri medan magnet jet di Bab 15E.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim citra EHT 2017 telah memotret keseluruhan jet M87; cincin 2017 hanya menampilkan emisi dekat horizon, sedangkan pangkal jet baru mulai dibatasi pada 2021 dan 86 GHz.</p>
  <p><strong>Sumber:</strong> Lu et al. (2023), Nature 616, 686; Event Horizon Telescope Collaboration (2025), siaran hasil M87* 2021.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Tantangan Pencitraan Dinamis Sgr A* (EHT 2017)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mengapa memotret Sgr A* di halaman belakang Bima Sakti jauh lebih sulit secara teknis daripada memotret M87* yang berjarak 2.000× lebih jauh.</p>
  <details>
  <summary><h3>A. Skala Waktu Gravitasi: $t_g \approx 21\,\text{s}$ vs $9\,\text{jam}$</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi masalah utama EHT Sgr A*: target berubah bentuk drastis *selama* Bumi berputar mengambil data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung skala waktu gravitasi dan periode orbit terdalam (ISCO) untuk Sgr A* vs M87* dan menjelaskan mengapa asumsi sumber statis gagal di Sgr A*.</p>
  <h4>Poin bahasan</h4><p>Massa Sgr A* (~4,3×10^6 M_☉) ~1.500× lebih kecil daripada M87* (~6,5×10^9 M_☉); akibatnya t_g = GM/c^3 ≈ 21,2 s pada Sgr A* vs ~9 jam pada M87*; periode orbit foton ISCO (a*=0) hanya ~30 menit pada Sgr A* vs ~2,5–3 minggu pada M87*; selama satu malam observasi EHT (~10 jam), Sgr A* mengalami ~20 putaran plasma sehingga melanggar syarat sintesis rotasi Bumi statis!</p>
  <h4>Definisi &amp; notasi</h4><p>Skala waktu gravitasi t_g = GM/c^3; periode orbit melingkar ISCO Schwarzschild T_ISCO = 12π√6 t_g ≈ 92,3 t_g.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_ISCO ≈ 92,3 × 4,9255×10^−6 × (M / M_☉) s. Prosedur diagnostik: hitung rasio T_obs / T_ISCO; bila &gt; 1, sumber tidak boleh diasumsikan statis tanpa *variability noise budget* atau pemodelan dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Sgr A* (M = 4,3×10^6 M_☉), t_g = 21,2 s dan T_ISCO ≈ 92,3 × 21,2 = 1.957 s ≈ 32,6 menit. Untuk M87* (M = 6,5×10^9 M_☉), t_g = 32.016 s ≈ 8,89 jam dan T_ISCO ≈ 34,2 hari! Itulah sebabnya M87* tampak nyaris diam sepanjang malam, sementara Sgr A* terus berdenyut. Latihan: Hitung T_ISCO untuk lubang hitam Kerr ekstrem prograd (a* ≈ 1, T_ISCO = 4π t_g).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan video 3D masa depan ngEHT (dibahas di Bab 18E).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1C (satuan t_g) dan memotivasi mitigasi variabilitas di Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan kesulitan memotret Sgr A* semata-mata karena faktor debu bintang — pada 230 GHz debu sudah tembus pandang; penghalang utamanya adalah variabilitas intrinsik cepat dan hamburan elektron terionisasi.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L12; Event Horizon Telescope Collaboration (2022), ApJL 930, L14.</p>
  </details>
  <details>
  <summary><h3>B. Mitigasi Variabilitas Intra-Malam dan *Noise Budget*</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan trik statistik yang memungkinkan EHT 2022 mengekstrak struktur rata-rata Sgr A* yang stabil dari data yang bergejolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang strategi mitigasi variabilitas sumber dalam ruang visibilitas menggunakan kurva derau variabilitas (*variability noise model*) dan pemilihan segmen tenang.</p>
  <h4>Poin bahasan</h4><p>Analisis kurva cahaya Sgr A* selama 6–7 April 2017 (dengan *flare* sinar-X pada 11 April yang memicu eksklusi/penanganan hati-hati); detrending fluks total menggunakan kurva cahaya ALMA; penambahan *systematic variability error budget* (meningkatkan galat pada baseline pendek/menengah tempat fluktuasi dominan) agar algoritma pencitraan tidak dipaksa mengejar artefak cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva cahaya total F(t); *PSD* (Power Spectral Density) variabilitas; *variability noise budget* σ_var(u).</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_total^2(u, t) = σ_stat^2 + σ_sys^2 + σ_var^2(|u|), dengan σ_var(|u|) dimodelkan sebagai fungsi daya halus dari panjang baseline u. Prosedur: normalisasi visibilitas terhadap F(t) ALMA lalu pilih jendela waktu 100 menit paling tenang (*best time windows*) sebagai uji kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika visibilitas suatu baseline di u = 1 Gλ berfluktuasi 15% akibat turbulensi dalam 1 jam sementara galat derau termal hanya 1%, memasukkan data tanpa σ_var memaksa citra memproduksi bercak terang palsu di sekitar cincin. Menambahkan σ_var menstabilkan rekonstruksi struktur cincin rata-rata. Latihan: Mengapa data 11 April 2017 (saat Sgr A* mengalami *flare* sinar-X) lebih sulit dicitrakan dibanding 6 dan 7 April 2017?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan *hot spot* orbital tunggal dari data polarisasi GRAVITY/ALMA.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 14A dengan koreksi hamburan antar-bintang di Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan citra Sgr A* 2022 sebagai snapshot sesaat (seperti foto kecepatan rana tinggi), padahal ia adalah rata-rata waktu dari ribuan citra berbeda sepanjang malam.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L13; Event Horizon Telescope Collaboration (2022), ApJL 930, L14.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Hamburan Antar-Bintang (*Diffractive &amp; Refractive Scattering*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan efek 'kaca berembun' akibat elektron bebas di sepanjang garis pandang menuju pusat Bima Sakti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan komponen kabur difraktif (*blurring*) dari substruktur refraktif (*mottling*) dan menerapkan teknik *deblurring* serta *mitigation* di ruang visibilitas.</p>
  <h4>Poin bahasan</h4><p>Layar plasma terionisasi di sepanjang ~8 kpc arah Sgr A*; ukuran inti hamburan θ_scat ≈ 1,38 mas × (λ/cm)^2 (membesar sangat cepat ke λ panjang); pada λ = 1,3 mm (0,13 cm), pelebaran difraktif ≈ 23×11 μas (masih signifikan dibanding resolusi EHT!); *diffractive kernel* G_d(u, v) yang mengatenuasi baseline panjang dan *refractive noise* σ_ref yang memunculkan bercak palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel hamburan difraktif G_d(u, v); hamburan refraktif (fluktuasi fase skala besar); *deblurring* V_deblur = V_obs / G_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_scat,maj ≈ 1,38 mas × (λ / 1 cm)^2. Pada λ = 0,13 cm: θ_scat,maj ≈ 1,38 × 0,0169 = 0,0233 mas = 23,3 μas! Prosedur: (1) bagi visibilitas dengan kernel difraktif (deblurring) sambil menaikkan galat secara proporsional 1/G_d, dan (2) tambahkan anggaran galat *refractive noise* di baseline panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena rasio σ_obs / G_d membengkak ketika G_d ≪ 1 pada baseline terpanjang (~8 Gλ), teknik *deblurring* tidak bisa memulihkan frekuensi tinggi yang sudah terhapus habis oleh hamburan — ia justru memperbesar derau bila tidak diredam oleh regularisasi. Latihan: Hitung ukuran hamburan difraktif Sgr A* pada panjang gelombang 3,5 mm (λ = 0,35 cm) dan bandingkan dengan diameter cincin 52 μas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan turbulensi magnetohidrodinamika medium antar-bintang (ISM) penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data Sgr A* yang sudah dikoreksi untuk ekstraksi citra cincin di Bab 14D.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan fitur bercak halus di tepi cincin Sgr A* sebagai detail astrofisika murni tanpa memeriksa kontribusi derau hamburan refraktif.</p>
  <p><strong>Sumber:</strong> Johnson et al. (2018), ApJ 865, 104; Event Horizon Telescope Collaboration (2022), ApJL 930, L14.</p>
  </details>
  <details>
  <summary><h3>D. Hasil Pencitraan Sgr A*: Diameter $51,8 \pm 2,3\,\mu\text{as}$</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur akhir Sgr A* 2022: pengelompokan klaster citra (*clustering*) dan hasil rata-rata multi-metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana EHT mengelompokkan ribuan citra yang lolos seleksi ke dalam klaster morfologi (termasuk 3 klaster cincin + 1 klaster non-cincin minor) untuk merumuskan estimasi akhir Sgr A*.</p>
  <h4>Poin bahasan</h4><p>Empat klaster morfologi dari pustaka citra (`eht-imaging`, `SMILI`, `DIFMAP`): sebagian besar (&gt;90%) berbentuk cincin dengan tiga posisi simpul kecerahan dominan (timur laut, selatan, barat laut) dan satu klaster kecil non-cincin; citra ikonik Sgr A* adalah rata-rata representatif klaster; diameter cincin d = 51,8 ± 2,3 μas (interval kredibel 68%); asimetri azimutal moderat dan bagian dalam gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengelompokan morfologi (*image clustering*); diameter cincin d_SgrA*; rasio luminositas Eddington L/L_Edd ≈ 10^−9.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_Edd = 4π G M m_p c / σ_T ≈ 1,26×10^38 (M / M_☉) erg/s. Untuk Sgr A* (4,3×10^6 M_☉): L_Edd ≈ 5,4×10^44 erg/s. Prosedur: laporkan ketidakpastian diameter gabungan mencakup variasi *Top Set* dan perbedaan antar-klaster morfologi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Luminositas bolometrik teramati Sgr A* hanyalah L ≲ 10^36 erg/s, sehingga rasio Eddingtonnya L / L_Edd ≈ 10^36 / 5,4×10^44 ≈ 1,8×10^−9 — rasio terendah yang pernah teramati pada lubang hitam mana pun! Latihan: Bandingkan diameter cincin Sgr A* (51,8 ± 2,3 μas) dengan M87* (42,0 ± 3,0 μas); berapa persen lebih besar cincin Sgr A* di langit Bumi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi polarisasi Sgr A* (dibahas tuntas di Bab 15D).</p>
  <h4>Keterkaitan</h4><p>Menyajikan hasil EHT Sgr A* untuk diuji silang dengan orbit S2 di Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan tiga simpul terang pada citra rata-rata Sgr A* sebagai tiga 'gumpalan statis' yang terkonfirmasi; posisi pasti simpul tersebut sangat sensitif terhadap cakupan (u, v) dan variabilitas.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L12; Event Horizon Telescope Collaboration (2022), ApJL 930, L14.</p>
  </details>
  <details>
  <summary><h3>E. Uji Silang Konsistensi $M/D$ antara EHT dan Orbit Bintang S2</h3></summary>
  <p><strong>Catatan:</strong> Merayakan jembatan skala terbesar dalam sejarah astrofisika: konsistensi gravitasi dari 1.400 r_s (S2) hingga 5 r_s (horizon EHT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kecocokan antara ukuran cincin EHT Sgr A* dan prediksi relativitas umum menggunakan prior presisi tinggi M/D dari Keck dan GRAVITY.</p>
  <h4>Poin bahasan</h4><p>Prediksi θ_g dari orbit S2 (GRAVITY 2022: ~5,12 μas; Do et al. 2019: ~4,95 μas) memberikan diameter bayangan Schwarzschild d_sh = 10,39 θ_g ≈ 51,4–53,2 μas; diameter cincin EHT terukur 51,8 ± 2,3 μas jatuh tepat dalam ~10% dari prediksi Kerr; membuktikan massa ~4,3×10^6 M_☉ terpusat sepenuhnya di dalam jari-jari ~5 r_g (bukan sekadar &lt;1.400 r_s seperti bukti S2 saja).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter deviasi fraksional δ = (d_obs / d_Kerr) − 1; rentang skala uji gravitasi (r_orbit / r_horizon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk prior d_pred ≈ 51,8 μas dan d_obs = 51,8 ± 2,3 μas, galat relatif diameter ~4,4%. Prosedur: lakukan pengujian simultan memakai dua prior independen (Keck vs VLTI/GRAVITY) guna memastikan kesimpulan bebas bias instrumen tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kita menggabungkan batas atas ukuran dari S2 (r_p ≈ 1.400 r_s) dan citra EHT (r ≈ 2,5 r_s), volume ruang tempat massa 4,3×10^6 M_☉ terkurung menyusut sebesar (1.400 / 2,5)^3 ≈ 1,75×10^8 kali lipat — menyingkirkan hampir seluruh model gugus bintang gelap! Latihan: Mengapa ketelitian uji GR di Sgr A* jauh lebih tajam daripada di M87* untuk menguji parameter δ non-Kerr?</p>
  <h4>Batas Cakupan</h4><p>Rincian perbandingan parameter non-Kerr lintas-objek dibahas pada Bab 17B.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan seluruh Bab 2–7 (orbit S2) dengan Bab 14 (EHT Sgr A*) menjadi satu narasi terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa sebelum EHT 2022, orbit S2 sudah cukup untuk membuktikan keberadaan horizon peristiwa secara mutlak; S2 hanya membuktikan massa terpusat di dalam ~120 AU (~1.400 r_s).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L17; GRAVITY Collaboration (2022), A&amp;A 657, L12; Do et al. (2019), Science 365, 664.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Polarimetri Horizon Peristiwa dan Pemetaan Medan Magnet</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas pencitraan lubang hitam dari sekadar intensitas cahaya (Stokes I) menjadi peta vektor medan magnet (Stokes Q, U, V) di tepi horizon peristiwa M87* dan Sgr A*.</p>
  <details>
  <summary><h3>A. Parameter Stokes ($I, Q, U, V$) dalam Interferometri Silang-Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana korelasi polarisasi melingkar (RR, LL, RL, LR) mengodekan struktur vektor medan magnet plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung visibilitas Stokes (I, Q, U, V) dari empat produk korelasi polarisasi melingkar dan menentukan fraksi serta sudut posisi polarisasi linear.</p>
  <h4>Poin bahasan</h4><p>Empat produk korelasi pada basis melingkar (R, L): RR, LL (mendominasi Stokes I dan V) serta RL, LR (mengandung Stokes Q dan U melalui polarisasi linear kompleks P = Q + iU); keunggulan basis melingkar terhadap linear (yang digunakan ALMA dan harus dikonversi oleh `PolConvert`); definisi fraksi polarisasi linear |m| dan sudut EVPA χ.</p>
  <h4>Definisi &amp; notasi</h4><p>Polarisasi linear kompleks P = Q + iU; fraksi polarisasi |m| = |P|/I; sudut EVPA χ = 0,5 arg(P); fraksi polarisasi melingkar v = V/I.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_I = 0,5 (RR + LL); V_V = 0,5 (RR − LL); V_Q = 0,5 (RL + LR); V_U = −0,5i (RL − LR). Prosedur: terapkan `PolConvert` pada data ALMA sebelum korelasi/kalibrasi polarimetrik untuk mengubah basis linear (X, Y) ke melingkar (R, L).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pada suatu piksel cincin diperoleh I = 0,040 Jy/beam, Q = 0,006 Jy/beam, dan U = 0,008 Jy/beam, maka |P| = √(0,006^2 + 0,008^2) = 0,010 Jy/beam, fraksi polarisasi |m| = 0,010 / 0,040 = 25%, dan sudut EVPA χ = 0,5 arctan(0,008/0,006) = 0,5 × 53,13° = 26,6°. Latihan: Mengapa medan magnet seragam dalam plasma sinkrotron menghasilkan EVPA tegak lurus terhadap vektor medan magnet B⃗?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instrumentasi gelombang kuartal-λ (quarter-wave plate) pada umpan horn radio.</p>
  <h4>Keterkaitan</h4><p>Memperluas formalisme visibilitas Bab 9A dan Bab 10A ke domain terpolarisasi penuh.</p>
  <h4>Kesalahan umum</h4><p>Melakukan rata-rata vektor polarisasi (⟨m⟩) pada resolusi rendah tanpa memperhitungkan pembatalan *beam depolarization* (sehingga fraksi polarisasi lokal tampak jauh lebih kecil dari sebenarnya).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2021), ApJL 910, L12 (M87* Paper VII); Event Horizon Telescope Collaboration (2024), ApJL 964, L25 (Sgr A* Paper VII).</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi *D-Terms* (Kebocoran Polarisasi) dan Sudut EVPA</h3></summary>
  <p><strong>Catatan:</strong> Membedah hambatan kalibrasi polarimetri paling sensitif: sinyal kebocoran antar-kanal R dan L yang sering lebih besar dari sinyal asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan matriks kebocoran instrumental (*Jones matrix* / *D-terms*) dan mengunci titik nol absolut sudut posisi vektor listrik (EVPA).</p>
  <h4>Poin bahasan</h4><p>Persamaan matriks Jones dengan suku kebocoran D_R, D_L (biasanya beberapa persen hingga ~10% pada teleskop EHT); efek rotasi sudut paralaktik (*parallactic angle* ψ_p) yang memungkinkan pemisahan D-term konstan (ikut antena) dari polarisasi sumber (diam di langit); kalibrasi titik nol EVPA menggunakan data ALMA tunggal terkalibrasi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kebocoran *D-terms* (D_i,R, D_i,L); sudut paralaktik ψ_p(t); *field rotation angle* χ_rot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sumber polarisasi lemah: RL ≈ [P + (D_i,R + D_j,L*) I] e^(i(ψ_i − ψ_j)). Karena P berotasi terhadap 2ψ_p selama Bumi berputar sementara D-term tetap di kerangka antena, keduanya dapat dipisahkan secara simultan! Prosedur: gunakan tiga metode independen (`polsolve`, `eht-imaging`, `GPCAL`).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kebocoran D-term sebuah stasiun mencapai |D| = 8%, sementara polarisasi terintegrasi inti M87* hanya ~2,7%, maka tanpa kalibrasi D-term yang akurat, hampir 75% sinyal polarisasi mentah RL/LR sebenarnya adalah kebocoran palsu dari Stokes I! Latihan: Mengapa sumber kalibrator yang diamati pada rentang sudut elevasi lebar wajib untuk memutus degenerasi antara P sumber dan D-terms?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan lengkap aljabar RIME (Radio Interferometer Measurement Equation).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan galat *non-closing* Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi D-terms memakai asumsi bahwa sumber target sama sekali tak terpolarisasi (|P| = 0); metode ini gagal total untuk sumber berpolarisasi kuat seperti Sgr A* (~40% lokal).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2021), ApJL 910, L12; Martí-Vidal et al. (2021), A&amp;A 646, A52.</p>
  </details>
  <details>
  <summary><h3>C. Rotasi Faraday, Depolarisasi, dan Struktur Medan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana elektron dingin bermedan magnet di depan lubang hitam memutar sudut EVPA sebelum cahaya mencapai Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut rotasi Faraday pada 230 GHz dan membedakan polarisasi intrinsik plasma dari efek layar Faraday eksternal.</p>
  <h4>Poin bahasan</h4><p>Hukum rotasi Faraday Δχ = RM · λ^2; pada 230 GHz (λ = 1,3 mm = 0,0013 m), efek Faraday jauh lebih kecil dibanding frekuensi radio rendah (misalnya 8 GHz, λ = 3,75 cm) sehingga medan magnet asli di dekat horizon akhirnya terlihat; variabilitas RM harian yang kuat pada data ALMA Band 6 (213–229 GHz); depolarisasi internal oleh pencampuran berbagai lapisan kedalaman optik.</p>
  <h4>Definisi &amp; notasi</h4><p>*Rotation Measure* RM = 0,81 ∫ n_e B_∥ dl [rad m^−2]; depolarisasi berkas (*beam depolarization*) vs internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δχ [rad] = RM [rad m^−2] · λ^2 [m^2]. Pada λ = 1,3 mm, λ^2 = 1,69×10^−6 m^2. Prosedur: ukur perubahan sudut EVPA di empat jendela spektral ALMA (213, 215, 227, 229 GHz) untuk mengestimasi dan mengoreksi RM layar eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika layar plasma di sekitar M87* memiliki RM = 10^5 rad m^−2, maka pada λ = 3,5 mm (86 GHz) sudut polarisasi berputar Δχ = 10^5 × (3,5×10^−3)^2 = 1,225 rad (~70°!), sedangkan pada λ = 1,3 mm (230 GHz) hanya berputar Δχ = 10^5 × 1,69×10^−6 = 0,169 rad (~9,7°). Latihan: Berapakah RM maksimum yang masih mempertahankan Δχ &lt; 30° pada 230 GHz?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi Faraday linear-ke-melingkar (Stokes V) secara analitik penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci interpretasi pola spiral Sgr A* (Bab 15D) dan pembalikan M87* (Bab 15E).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arah EVPA terukur langsung sebagai arah tegak lurus medan magnet B⃗ tanpa memeriksa apakah rotasi Faraday eksternal pada skala RM ~ 10^5–10^6 rad m^−2 sedang terjadi.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2021), ApJL 910, L12; Event Horizon Telescope Collaboration (2021), ApJL 910, L13.</p>
  </details>
  <details>
  <summary><h3>D. Citra Polarisasi Spiral Sgr A* (2024): Puncak ~40%</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pola polarisasi teresolusi pertama Sgr A* (Paper VII–VIII 2024) dengan hasil M87*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan temuan polarisasi linear tinggi pada cincin Sgr A* serta menyimpulkan rezim medan magnet yang disukai di pusat Bima Sakti.</p>
  <h4>Poin bahasan</h4><p>Rilis EHT Maret 2024 (*ApJL* 964, L25–L26): citra polarisasi linear dan melingkar Sgr A* dari data 2017; pola EVPA berbentuk spiral mencolok dengan puncak fraksi polarisasi linear ~40% di bagian barat cincin; kesesuaian luar biasa dengan pola M87*, menunjukkan medan magnet kuat teratur (*MAD*) bersifat universal di antara dua lubang hitam yang berbeda massa 1.500×!</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien *azimuthal Fourier mode* polarisasi β_2 (mengukur kekuatan dan arah putaran pola spiral); puncak fraksi polarisasi |m|_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>β_2 = [1/I_tot] ∫ P(r, φ) e^(−2iφ) r dr dφ. Nilai |β_2| mengukur kerapian pola spiral dan arg(β_2) menentukan apakah pola bersifat radial (0°), spiral, atau azimutal (180°). Prosedur: saring pustaka GRMHD dengan syarat simultan (|m|_net, ⟨|m|⟩, β_2, dan v_net).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tingkat polarisasi puncak lokal ~40% pada Sgr A* (jauh lebih tinggi daripada polarisasi terintegrasi ALMA) membuktikan bahwa rotasi/turbulensi *beam depolarization* sebelumnya menyembunyikan medan magnet yang sangat teratur di skala horizon. Latihan: Mengapa kesamaan pola β_2 antara Sgr A* dan M87* memperkuat hipotesis bahwa model *MAD* juga berlaku meski rasio Eddington keduanya berbeda sangat jauh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan polarimetri *hot spot* orbital berdurasi ~1 jam dari data GRAVITY.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 14D dan Bab 12A menuju sintesis lintas-objek Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa polarisasi tinggi Sgr A* membuktikan adanya jet relativistik kuat yang sama dengan M87* — hingga kini belum ada jet berskala besar yang terkonfirmasi pasti di Sgr A*.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2024), ApJL 964, L25 (Sgr A* Paper VII); Event Horizon Telescope Collaboration (2024), ApJL 964, L26 (Paper VIII).</p>
  </details>
  <details>
  <summary><h3>E. Pembalikan Arah Spiral Polarisasi M87* (2017–2021)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis temuan tak terduga tahun 2025: saat diameter cincin tetap kokoh, arah spiral medan magnet M87* justru berbalik dalam 4 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi implikasi pembalikan arah spiral polarisasi M87* antara 2017, 2018, dan 2021 terhadap model dinamika akresi *MAD* dan layar Faraday.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tiga epok EHT (2017, 2018, 2021): pada 2017 medan magnet tampak melingkar ke satu arah; pada 2018 melemah/menetap; pada 2021 pola spiral justru berbalik ke arah berlawanan! Kombinasi struktur magnet internal dinamis dan layar Faraday eksternal yang berubah-ubah; tantangan baru bagi simulasi GRMHD jangka panjang yang sebelumnya memprediksi arah β_2 relatif stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembalikan tanda arg(β_2); skala waktu evolusi polarimetri τ_pol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan fasa Δarg(β_2) ≈ π (atau perubahan tanda Im(β_2)) di antara 2017 dan 2021. Prosedur: pisahkan efek layar Faraday eksternal (yang bergantung λ^2) dari pembalikan struktur medan magnet intrinsik melalui observasi simultan multi-frekuensi (230 GHz + 345 GHz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pembalikan 2017–2021 disebabkan oleh layar Faraday eksternal, maka pengamatan 345 GHz (λ = 0,87 mm) akan mengalami rotasi hanya (0,87 / 1,3)^2 = 0,45× dari 230 GHz, sehingga mempermudah pengujian hipotesis Faraday vs intrinsik. Latihan: Mengapa persistensi diameter cincin (~42–43 μas) sekaligus pembalikan polarisasi membuktikan pemisahan bersih antara gravitasi metrik dan dinamika plasma?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi dinamo magnetik α–Ω skala galaksi di luar beberapa puluh r_g.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian khusus EHT (Bab 9–15) dan membuka penggabungan data statistik multi-instrumen di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pola medan magnet di sekitar lubang hitam bersifat statis permanen hanya dari satu snapshot polarisasi 2017.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2025), rilis polarimetri multi-epok M87* 2017–2021; Event Horizon Telescope Collaboration (2024), A&amp;A 681, A79.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Penggabungan Data Multi-Instrumen dan Uji Statistik Ketegangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh aliran data — astrometri AO, interferometri VLTI/GRAVITY, spektroskopi OSIRIS/SINFONI, serta visibilitas VLBI EHT — ke dalam satu kerangka inferensi statistik gabungan yang kokoh.</p>
  <details>
  <summary><h3>A. Konstruksi *Joint Likelihood* Lintas-Instrumen</h3></summary>
  <p><strong>Catatan:</strong> Menulis fungsi kemungkinan gabungan tanpa menggandakan informasi atau mencampuradukkan kerangka acuan yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan *joint log-likelihood* untuk data astrometri, kecepatan radial, dan visibilitas/diameter cincin dengan parameter gangguan masing-masing instrumen.</p>
  <h4>Poin bahasan</h4><p>Pemisahan parameter fisis bersama (θ_shared = {M_•, R_0, δ, ...}) dan parameter gangguan spesifik instrumen (θ_nuis = {x_0, y_0, v_x0, v_y0, v_z0, α_c, f_sys}); asumsi independensi bersyarat antar-instrumen; propagasi *posterior* orbit S2 menjadi *prior* θ_g bagi EHT vs *joint fit* penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Log-likelihood gabungan ln L_tot = ln L_AO + ln L_GRAV + ln L_RV + ln L_EHT; parameter gangguan (*nuisance parameters*).</p>
  <h4>Rumus &amp; prosedur</h4><p>p(θ_shared, θ_nuis | D_tot) ∝ [Π_m L_m(D_m | θ_shared, θ_nuis,m)] · π(θ_shared) · Π_m π(θ_nuis,m). Prosedur: selalu verifikasi dulu bahwa tiap dataset individual konsisten satu sama lain (T &lt; 2–3σ) sebelum digabung dalam joint fit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menggabungkan 118 titik NACO, 54 titik GRAVITY, dan ~100 titik RV untuk S2, bobot efektif data GRAVITY tidak boleh diperbesar secara manual di luar invers varians kovariansnya; parameter v_z0 harus dibiarkan terpisah bila offset kalibrasi Keck dan VLT berbeda. Latihan: Mengapa memakai posterior M_•/R_0 dari S2 sebagai prior Gaussian pada analisis EHT setara dengan *joint likelihood* bila kovarians lintas-data bernilai nol?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan *hierarchical Bayesian* untuk populasi ratusan lubang hitam galaksi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan model Bab 5D, Bab 6D, dan Bab 14E menggunakan fondasi Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan publikasi yang memakai sebagian data mentah yang sama (misalnya RV VLT historis yang muncul baik di dataset Do et al. maupun GRAVITY) dua kali dalam satu joint likelihood!</p>
  <p><strong>Sumber:</strong> Do et al. (2019), Science 365, 664; GRAVITY Collaboration (2020), A&amp;A 636, L5; Event Horizon Telescope Collaboration (2022), ApJL 930, L17.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Kovarians *Off-Diagonal* dan Pembobotan Sistematis</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kenyataan bahwa galat astrometri dan galat *non-closing* VLBI saling berkorelasi antar-waktu dan antar-baseline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan elemen *off-diagonal* ke dalam matriks kovarians C serta mengkuantifikasi dampaknya terhadap lebar interval kredibel parameter.</p>
  <h4>Poin bahasan</h4><p>Korelasi temporal akibat turbulensi atmosfer/kerangka acuan pada AO dan *variability noise* pada Sgr A*; korelasi struktural antara segitiga *closure phase* yang berbagi baseline sama; penggunaan *Gaussian Process* (GP) atau inflasi galat terkendali untuk menangkap korelasi tak termodelkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kovarians C = diag(σ^2) + K_corr; panjang korelasi waktu l_t; faktor inflasi varians (*jitter*).</p>
  <h4>Rumus &amp; prosedur</h4><p>ln L = −0,5 r^T C^−1 r − 0,5 ln det(2πC), dengan r = d − m(θ). Untuk *closure phases* non-independen dari matriks desain A (φ_CP = A φ_vis), kovariansnya adalah C_CP = A C_vis A^T. Prosedur: periksa autokorelasi residual r(t) menggunakan plot ACF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua segitiga closure phase yang berbagi satu baseline dengan derau tinggi memiliki korelasi off-diagonal ±50%. Mengabaikan suku off-diagonal ini menghasilkan estimasi ketidakpastian parameter yang terlalu optimis dan χ^2_red yang bias. Latihan: Jika korelasi antar-titik pada 10 epoch berurutan bernilai ρ = 0,8, apakah galat rata-rata turun sebesar 1/√10?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan aljabar cepat Cholesky untuk matriks kovarians berdimensi &gt;10^5.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan anggaran galat Bab 1D, Bab 4D, dan Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan matriks kovarians C selalu diagonal hanya untuk mempercepat perhitungan MCMC.</p>
  <p><strong>Sumber:</strong> Blackburn et al. (2020), ApJ 898, 22; GRAVITY Collaboration (2022), A&amp;A 657, L12.</p>
  </details>
  <details>
  <summary><h3>C. Seleksi Model: Faktor Bayes ($\ln B$), AIC, dan BIC</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kerangka objektif untuk memutuskan apakah penambahan parameter baru (seperti Υ, f_SP, M_ext, atau sumber ketiga) benar-benar didukung data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan model bersarang dan non-bersarang menggunakan *Akaike Information Criterion* (AIC), *Bayesian Information Criterion* (BIC), dan faktor Bayes.</p>
  <h4>Poin bahasan</h4><p>Prinsip pisau Occam (*Occam penalty*) untuk mencegah *overfitting* oleh parameter tambahan; perbedaan penalitas AIC (2k) vs BIC (k ln N); kapan faktor Bayes lebih unggul (ketika prior fisis terdefinisi dengan baik dan parameter mendekati batas degenerasi); evaluasi model Newtonian vs GR vs GR + massa terperluas.</p>
  <h4>Definisi &amp; notasi</h4><p>AIC = 2k − 2 ln L_max; BIC = k ln N − 2 ln L_max; Δln B = ln Z_1 − ln Z_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔBIC = Δk ln N − 2 Δln L_max. Sebagai pedoman praktis, ΔBIC &gt; 10 (atau Δln B &gt; 5) menandakan dukungan sangat kuat bagi model dengan nilai BIC lebih rendah (atau Z lebih tinggi). Prosedur: laporkan ΔAIC, ΔBIC, dan Δχ^2 bersama jumlah data N dan parameter k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset dengan N = 250 titik data (ln 250 = 5,52), menambahkan 1 parameter bebas (misalnya Υ pada orbit S2) harus memperbaiki χ^2 setidaknya sebesar &gt;5,52 untuk sekadar impas di BIC — sedangkan pergeseran merah S2 memperbaiki χ^2 sebesar &gt;25–30 (ΔBIC &gt; 20, mendukung kuat Υ ≠ 0!). Latihan: Hitung ΔAIC dan ΔBIC jika penambahan 2 parameter massa terperluas hanya menurunkan χ^2 sebesar 1,8 pada N = 250.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode *cross-validation* PSIS-LOO secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 1E dan Bab 6C ke evaluasi model non-Kerr di Bab 17B.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan parameter baru semata-mata karena χ^2_tot turun sedikit, tanpa memeriksa apakah penurunan tersebut sebanding dengan penalti kompleksitas model.</p>
  <p><strong>Sumber:</strong> Trotta (2008), Contemp. Phys. 49, 71; Do et al. (2019), Science 365, 664.</p>
  </details>
  <details>
  <summary><h3>D. Uji *Jackknife*, *Leave-One-Out*, dan Simulasi *Blind* End-to-End</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan uji ketahanan (*stress test*) yang wajib dilalui sebuah klaim penemuan astrofisika sebelum dipublikasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian uji ketahanan data (jackknife, leave-one-out, injeksi–pemulihan sintetis) untuk memastikan parameter fisis stabil terhadap subset data.</p>
  <h4>Poin bahasan</h4><p>*Jackknife* bintang acuan (Keck) untuk mengukur stabilitas kerangka; *leave-one-day-out* dan *leave-one-station-out* (EHT) untuk memastikan tidak ada satu stasiun seperti ALMA yang mendistorsi hasil cincin; uji *injection–recovery* dengan model sintetis (ground truth diketahui) melewati pipeline yang persis sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan *jackknife* σ_JK; bias pemulihan b = ⟨θ̂⟩ − θ_true; uji *leave-one-station-out*.</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_JK = √[((N−1)/N) Σ (θ_(−k) − θ̄)^2]. Prosedur: apabila menghapus satu stasiun atau satu epoch mengubah θ̂ lebih dari 1,5–2σ_stat, selidiki kemungkinan *systematic outlier* atau kebocoran kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada EHT M87*, uji *leave-one-station-out* (menghapus LMT atau SPT) tetap memulihkan struktur cincin berlubang gelap ~42 μas, membuktikan bahwa morfologi cincin tidak diciptakan oleh satu teleskop bermasalah. Latihan: Mengapa uji *leave-ALMA-out* menyebabkan lonjakan galat jauh lebih besar dibanding *leave-JCMT-out*?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian *unit test* perangkat lunak CI/CD.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2C, Bab 6E, dan Bab 10E dalam satu protokol audit sistematis.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji pipeline pada satu bentuk sintetis yang mirip hasil akhir (*circular validation*), bukannya menguji berbagai geometri alternatif (piringan, sabit, biner).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L4; Do et al. (2019), Science 365, 664.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi *Corner Plot* dan Pembacaan Degenerasi Lintas-Eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Membekali pembaca keterampilan praktis membaca grafik posterior 2D dalam makalah Keck, GRAVITY, dan EHT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasi bentuk kontur 68%/95%, kemiringan degenerasi, multimodalitas, dan proyeksi prior–posterior pada *corner plot*.</p>
  <h4>Poin bahasan</h4><p>Diagonal = distribusi 1D termarginalisasi; off-diagonal = kontur densitas probabilitas 2D (68% dan 95%); mengidentifikasi korelasi kuat (elips miring, mis. M_•–R_0 atau d–α_c), parameter tak terkendala (kontur menabrak dinding prior), dan multimodalitas (dua puncak terpisah seperti pada beberapa model EHT Sgr A*).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontur 68% dan 95% *Highest Posterior Density* (HPD); *prior wall hitting*; koefisien korelasi ρ_ij.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ_ij = C_ij / √(C_ii C_jj). Prosedur pembacaan: (1) cek apakah puncak 1D jauh dari batas prior, (2) identifikasi pasangan dengan |ρ_ij| &gt; 0,7 untuk melihat sumber degenerasi dominan, (3) bandingkan apakah kontur posterior eksperimen A dan B saling berpotongan dalam 95%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada *corner plot* orbit S2, elips korelasi sangat sempit antara M_• dan R_0 (ρ ≈ +0,95) menunjukkan bahwa kombinasi ortogonal keduanya (sekitar M_•/R_0^1.5) jauh lebih presisi daripada masing-masing parameter berdiri sendiri. Latihan: Apa yang harus dilakukan jika posterior parameter spin a* tampak rata menempel pada kedua batas prior −1 dan +1?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman kustom matplotlib/corner di luar prinsip interpretasi statistik.</p>
  <h4>Keterkaitan</h4><p>Menutup bab metodologi statistik dan menyiapkan sintesis menyeluruh cabang objek kompak di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengutip simpangan baku 1D sebagai batas ketidakpastian independen tanpa memeriksa kemiringan elips korelasi di *corner plot* 2D.</p>
  <p><strong>Sumber:</strong> Foreman-Mackey (2016), JOSS 1, 24 (corner.py); Event Horizon Telescope Collaboration (2022), ApJL 930, L17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Sintesis Cabang Objek Kompak: Lintas-Observabel dan Batas GR</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup keseluruhan rangkaian rumpun Lubang Hitam dan Bintang Neutron (Buku 41–47) dengan menempatkan studi kasus S2 dan EHT di samping pulsar biner serta gelombang gravitasi LVK dalam satu peta pengujian relativitas umum.</p>
  <details>
  <summary><h3>A. Peta Rezim Potensial ($\Phi/c^2$) dan Kelengkungan ($K^{1/2}$)</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan di mana sebenarnya posisi S2, EHT, pulsar biner, dan merger LVK dibandingkan eksperimen Tata Surya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter potensial tak berdimensi ε = GM/(rc^2) dan skala kelengkungan Kretschmann ξ = √K = √48 GM/(r^3 c^2) untuk setiap kelas objek kompak.</p>
  <h4>Poin bahasan</h4><p>Tata Surya/Merkurius (ε ~ 10^−8, ξ ~ 10^−22 cm^−2); pulsar biner (ε ~ 10^−6); orbit S2 perisentrum (ε ~ 4×10^−4, massa jauh lebih besar!); EHT Sgr A* &amp; M87* (ε ~ 0,1–0,5, medan sangat kuat skala horizon, namun kelengkungan K kecil akibat massa raksasa); LVK merger lubang hitam massa bintang (ε ~ 0,5 sekaligus kelengkungan K tertinggi!).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter potensial ε = r_g / r; skalar Kretschmann K = R_αβγδ R^αβγδ = 48 (GM/c^2)^2 / r^6 (Schwarzschild).</p>
  <h4>Rumus &amp; prosedur</h4><p>ξ = K^1/2 = √48 · r_g / r^3. Rasio kelengkungan horizon Sgr A* vs BH 30 M_☉ (LVK) berskala (M_LVK / M_SgrA*)^2 ≈ (30 / 4,3×10^6)^2 ≈ 5×10^−11! Prosedur: plot seluruh observabel pada bidang log ε vs log ξ (diagram Baker–Psaltis–Skordis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada perisentrum S2 (r_p ≈ 2.730 r_g), ε = 1/2.730 ≈ 3,66×10^−4 — sekitar 10.000× lebih kuat dari potensial Matahari di orbit Merkurius! Sementara itu, pada cincin EHT (r ≈ 5 r_g), ε ≈ 0,20, memetakan rezim medan kuat stasioner yang melengkapi rezim dinamis LVK. Latihan: Hitung ε dan bandingkan skala kelengkungan horizon antara M87* (6,5×10^9 M_☉) dan Sgr A* (4,3×10^6 M_☉).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ekspresi penuh tensor Riemann untuk metrik Kerr.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Buku 43 (pulsar), Buku 46 (LVK), dan Buku 47 (S2/EHT) dalam satu diagram peta fisika.</p>
  <h4>Kesalahan umum</h4><p>Menganggap M87* memiliki gaya pasang surut / kelengkungan horizon paling ekstrem; justru karena massanya sangat raksasa, kelengkungan di horizon M87* jauh lebih kecil dibanding lubang hitam massa bintang LVK!</p>
  <p><strong>Sumber:</strong> Psaltis (2019), Gen. Relativ. Gravit. 51, 137; Event Horizon Telescope Collaboration (2022), ApJL 930, L17.</p>
  </details>
  <details>
  <summary><h3>B. Uji Deviasi Non-Kerr ($\delta$-test) pada Sgr A* dan M87*</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi sejauh mana data bayangan EHT menyingkirkan solusi metrik non-Kerr maupun lubang hitam bermuatan/termodifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami definisi dan hasil batas parameter deviasi ukuran bayangan δ dari EHT Sgr A* (Paper VI 2022) serta membandingkannya dengan M87*.</p>
  <h4>Poin bahasan</h4><p>Parameter δ ≡ (d_sh / d_Schwarzschild) − 1; untuk seluruh spin Kerr dan inklinasi, δ_Kerr berada di antara −0,08 dan 0,00 (efek spin mengecilkan bayangan sedikit); hasil EHT Sgr A* 2022: δ = −0,08^{+0,09}_{−0,09} (memakai prior VLTI) dan δ = −0,04^{+0,09}_{−0,10} (memakai prior Keck); konsisten kuat dengan metrik Kerr (δ = 0) dalam ~10%!</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter deviasi bayangan δ; keluarga metrik parametrik *Johannsen–Psaltis* (α_13, ε_3) dan solusi *Reissner–Nordström* (muatan q).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk lubang hitam bermuatan Reissner–Nordström (q = Q/M), diameter bayangan mengecil drastis saat q → 1. Batas δ ≳ −0,18 menolak muatan ekstrem q &gt; 0,8–0,9. Prosedur: terjemahkan batas δ ke parameterisasi metrik modifikasi dengan mengasumsikan kalibrasi astrofisika α_c tetap valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu model gravitasi alternatif (misalnya lubang hitam *wormhole* atau metrik dilaton tertentu) memprediksi ukuran bayangan 25% lebih kecil (δ = −0,25) dari prediksi Kerr pada rasio M/D yang sama, maka model tersebut ditolak ~2σ–3σ oleh data EHT Sgr A*! Latihan: Mengapa ketelitian δ di Sgr A* tidak lagi dibatasi oleh galat jarak D (berkat prior M/D tajam dari S2)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembatasan parameter *coupling* teori Chern–Simons atau Gauss–Bonnet dari gelombang gravitasi.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 14E dan Bab 12C ke pengujian eksotisitas objek kompak di Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan δ = −0,08 ± 0,09 sebagai penolakan terhadap Schwarzschild; interval 68% tersebut memuat nilai 0 (Schwarzschild) maupun rentang Kerr [−0,08, 0].</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L17 (Paper VI); Psaltis et al. (2020), PRL 125, 141104.</p>
  </details>
  <details>
  <summary><h3>C. Silang-Cek Konsistensi Lubang Hitam Massa Bintang vs Supermasif</h3></summary>
  <p><strong>Catatan:</strong> Menguji prinsip *scale invariance* (invariansi skala) gravitasi Einstein melintasi 8–9 orde besar massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pengujian metrik Kerr pada skala ~10–100 M_☉ (LVK *ringdown*) dengan skala ~10^6–10^10 M_☉ (EHT).</p>
  <h4>Poin bahasan</h4><p>Properti *no-hair theorem*: lubang hitam vakum GR sepenuhnya ditentukan oleh (M, a*) tanpa bergantung pada sejarah pembentukan maupun skala massa; konsistensi frekuensi *quasi-normal mode* (QNM) GW150914/GWTC-3 (~10% ketelitian) dengan ukuran bayangan EHT Sgr A* (~10% ketelitian); peran komplementer: keduanya menguji potensi adanya rambut gravitasi (*hair*) pada dua ujung spektrum massa.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema *no-hair*; frekuensi *ringdown* fundamental f_220; ketakbergantungan skala M.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam GR murni, kedua observabel berskala persis terhadap M: f_220 ∝ 1/M dan d_sh ∝ M/D. Prosedur komparasi: konversi kedua hasil menjadi batas tanpa dimensi atas parameter penyimpangan PPN/metrik (misalnya δ_f vs δ_sh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kita menskalakan massa Sgr A* (4,3×10^6 M_☉) turun ke 62 M_☉ (lubang hitam akhir GW150914), rasio jari-jari bayangan terhadap r_g tetap persis ~5,2 r_g! Perbedaan utama hanyalah waktu gravitasi t_g (21 s vs 0,3 ms). Latihan: Mengapa ketelitian gabungan uji GR dari banyak merger LVK membaik seperti 1/√N, sementara EHT saat ini masih terbatas pada 2 sumber teresolusi baik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika gelombang gravitasi nanohertz dari *Pulsar Timing Array* secara rinci (ditangani Buku 43).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 46 (LVK) dengan kesimpulan utama Buku 47.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan presisi δ_sh EHT langsung dengan uji *inspiral* orde-1PN LVK tanpa mencatat bahwa keduanya menguji suku koreksi metrik yang berbeda.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L17; Abbott et al. (2021/2023), GWTC-3 Tests of General Relativity.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan Lubang Hitam dari Bintang Neutron dan Objek Eksotis Kompak</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bukti observasional untuk *ketiadaan permukaan padat* pada Sgr A* dan M87*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan batas luminositas termal inframerah/submilimeter dan keberadaan depresi tengah citra EHT untuk menyingkirkan model objek kompak bermembran/berpermukaan padat.</p>
  <h4>Poin bahasan</h4><p>Argumen ketiadaan permukaan (*event horizon argument*): objek padat bermassa 4,3×10^6 M_☉ yang mengakresi gas pada laju Ṁ terukur wajib meradiasikan energi kinetik tumbukan sebagai radiasi termal inframerah jauh lebih terang daripada batas atas teramati Sgr A* (~10^36 erg/s); perbandingan kontras pusat gelap EHT (&gt;10:1 pada M87*, signifikan pada Sgr A*) terhadap model bintang boson, *gravastar*, dan *naked singularity*.</p>
  <h4>Definisi &amp; notasi</h4><p>Objek kompak eksotis (*Exotic Compact Object*, ECO); parameter kekompakan C = GM/(R c^2); luminositas termal permukaan L_surf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk objek berpermukaan di luar horizon, jika seluruh energi akresi diubah ke panas dalam keseimbangan termal: L_surf = η Ṁ c^2 ≈ 4π R^2 σ_SB T_eff^4. Prosedur uji: cocokkan batas fluks teramati pada puncak pita spektral yang diprediksi T_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Sgr A* memiliki permukaan padat dengan efisiensi radiasi η = 0,1 pada laju akresi Ṁ ≈ 10^−8 M_☉/th, maka luminositasnya akan mencapai L_surf = 0,1 × (6,3×10^17 g/s) × (9×10^20 cm^2/s^2) ≈ 5,7×10^37 erg/s — hampir 2 orde besar melampaui batas emisi termal yang teramati! Latihan: Mengapa kontras gelap pusat citra EHT saja belum cukup secara matematis untuk menyingkirkan semua model *gravastar* bermembran tipis reflektif?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika kuantum paradoks informasi atau *firewall* horizon peristiwa.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan Buku 42 (batas massa maksimum bintang neutron TOV) dan Buku 44.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim bahwa 'lubang hitam telah dibuktikan 100% pasti memiliki horizon matematis eksak' — observasi menyingkirkan alternatif standar dengan kuat, namun batas termodinamika selalu menyisakan ruang kecil untuk model ECO ekstrem dengan λ_abs sangat tinggi.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L17; Broderick et al. (2015), ApJ 805, 179.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Kinerja Metode Pengukuran Cabang Objek Kompak</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel rangkuman perbandingan seluruh metode utama pengukuran massa, jarak, spin, dan uji GR yang dipelajari di Buku 41–47.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode observasi paling optimal berdasarkan skala massa target, jarak, serta parameter fisis yang ingin diukur.</p>
  <h4>Poin bahasan</h4><p>Perbandingan terstruktur enam metode: (1) Astrometri + RV orbit bintang (S2/Keck/GRAVITY), (2) Dinamika bintang galaksi (Schwarzschild), (3) Dinamika piringan gas (HST/STIS/ALMA), (4) Pencitraan VLBI 1,3 mm (EHT), (5) *Pulsar timing* biner, (6) Gelombang gravitasi merger (LVK); metrik banding: rentang massa, parameter terukur langsung, galat tipikal M, dan bias sistematis utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks komparasi metode; resolusi parameter; kelemahan sistematis dominan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan praktis: gunakan orbit bintang/megamaser bila ingin prior M/D terpresisi tinggi; gunakan EHT untuk geometri skala horizon &amp; polarimetri medan magnet; gunakan LVK untuk massa/spin akurat BH biner dan uji *ringdown* dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mengukur massa Sgr A*, kombinasi Keck+GRAVITY mencapai galat &lt;1% — jauh lebih tajam dari EHT (~10%), tetapi hanya EHT yang dapat menjangkau skala ~5 r_g. Latihan: Susun skenario kombinasi metode ideal jika ditemukan kandidat lubang hitam bermassa menengah (~10^4 M_☉) pada jarak 10 kpc.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan metode *reverberation mapping* kuasar jauh secara mendalam (dibahas singkat sebagai pelengkap).</p>
  <h4>Keterkaitan</h4><p>Menjadi sintesis penutup seluruh cabang objek kompak sebelum memasuki protokol praktis reproduksi data di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan satu metode tunggal sebagai paling unggul untuk semua kelas objek kompak tanpa memperhatikan skala ruang dan rentang jaraknya.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L12; GRAVITY Collaboration (2022), A&amp;A 657, L12; Abbott et al. (2023), PRX 13, 041039.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Protokol Reproduksibilitas, Data Terbuka, dan Misi Masa Depan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup membekali pembaca panduan praktis mengakses arsip data publik, mereproduksi analisis utama dalam Python, serta menatap lompatan resolusi dan dinamika video lubang hitam pada dekade mendatang.</p>
  <details>
  <summary><h3>A. Arsip Data Terbuka: EHT Data Products, ESO/GRAVITY, dan Keck</h3></summary>
  <p><strong>Catatan:</strong> Memandu pembaca menemukan berkas data terkalibrasi resmi (UVFITS, CSV, HDF5) beserta dokumentasi versinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengunduh dan memverifikasi integritas dataset publik Sgr A* dan M87* untuk keperluan pembelajaran maupun reproduksi penelitian.</p>
  <h4>Poin bahasan</h4><p>Produk data resmi EHT (`eventhorizontelescope.org/for-astronomers/data`): 2017 M87* Stokes I &amp; polarisasi, 2017 Sgr A* Stokes I &amp; polarisasi (`2024-D02-01`), serta 2018 M87* terkalibrasi (`2024-D01-01`); repositori Zenodo/CyVerse untuk paket reproduksi Paper IV–VI; arsip ESO Science Archive (GRAVITY) dan Keck/UCLA Galactic Center Group (tabel epoch S0-2/S2 Do et al. 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Format berkas `UVFITS` (visibilitas VLBI), `FITS` (citra), `CSV/VOTable` (tabel astrometri &amp; RV); checksum SHA-256.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi unduhan: (1) periksa nomor DOI/ID rilis data (mis. `2024-D01-01`), (2) verifikasi checksum SHA-256, (3) cocokkan jumlah stasiun, frekuensi tengah (227,1/229,1 GHz), dan rentang waktu dengan tabel Paper I/III terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berkas `SR1_M87_2017_095_hi_hops_netcal_StokesI.uvfits` memuat data terkalibrasi jaringan *network-calibrated* M87* tanggal 5 April 2017 (hari ke-095) pita tinggi dari pipeline `HOPS`. Latihan: Identifikasi perbedaan isi antara berkas *a priori calibrated* dan *network-calibrated* pada arsip EHT 2017.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan ulang data tegangan mentah petabyte *Mark 6* (tidak praktis dilakukan di komputer pribadi).</p>
  <h4>Keterkaitan</h4><p>Menyediakan masukan nyata untuk skrip reproduksi Python pada Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur berkas dari pipeline `HOPS` dan `CASA` pada hari yang sama tanpa memeriksa perbedaan konvensi waktu rata-rata (*scan-averaging*).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2024), EHT Data Products (2024-D01-01 &amp; 2024-D02-01); Do et al. (2019), Science 365, 664 (data tambahan).</p>
  </details>
  <details>
  <summary><h3>B. Alur Reproduksi Python: `astropy`, `emcee`, dan `eht-imaging`</h3></summary>
  <p><strong>Catatan:</strong> Merancang skrip kerja minimal yang bersih, terdokumentasi, dan terverifikasi untuk merekonstruksi ulang kedua studi kasus utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pipeline reproduksi lokal berbasis Python untuk (1) fit orbit 1PN/Keplerian S2 dengan `emcee` dan (2) pencitraan RML M87* dengan `eht-imaging`.</p>
  <h4>Poin bahasan</h4><p>Pustaka inti: `numpy`, `scipy`, `astropy` (unit &amp; koordinat), `emcee` (MCMC affine-invariant), `corner`, serta `eht-imaging` (`ehtim`); pengelolaan lingkungan virtual `conda`/Docker agar versi dependensi terkunci; penyimpanan parameter seed acak (`np.random.seed`) untuk hasil deterministik.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkungan reproduktif (`environment.yml`); fungsi `log_prob(theta)`; objek `eh.obsdata.Obsdata` dan `eh.imager.Imager`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan skrip `eht-imaging` minimal: (1) `obs = eh.obsdata.load_uvfits(...)`, (2) `obs.add_scans()`, `obs.avg_coherent(0., scan_avg=True)`, (3) iterasi RML bertahap dimulai dari *prior* Gaussian lebar menuju bobot `tv`/`l1`/`cphase`/`logcamp`. Prosedur: jalankan pencitraan ulang 3 kali dari inisialisasi berbeda untuk memverifikasi konvergensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset M87* tanggal 11 April 2017 (`day 101`), menjalankan *scan-averaging* dan 3 tahap optimasi `eht-imaging` dengan bobot `cphase = 100` dan `logcamp = 100` pada laptop standar dapat memulihkan cincin asimetris terang selatan ~42 μas dalam waktu &lt;2 menit! Latihan: Tambahkan baris kode pemeriksaan χ^2_cphase dan χ^2_logcamp sebelum dan sesudah tahap *self-calibration*.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelatihan pustaka *deep learning* GPU ataupun simulasi GRMHD penuh di superkomputer.</p>
  <h4>Keterkaitan</h4><p>Menjadikan seluruh konsep Bab 5, Bab 10, dan Bab 11 dapat dipraktikkan langsung oleh pembaca.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan *self-calibration* fase/amplitudo berjalan bebas sejak iterasi pertama sebelum struktur cincin kasar terbentuk, sehingga citra terkunci pada artefak *prior*.</p>
  <p><strong>Sumber:</strong> Chael et al. (2018), ApJ 857, 23 (eht-imaging); Foreman-Mackey et al. (2013), PASP 125, 306 (emcee).</p>
  </details>
  <details>
  <summary><h3>C. Standar Pelaporan Ketidakpastian dan Etika Publikasi Astrofisika</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap laporan reproduksi maupun penelitian baru mematuhi konvensi statistik dan transparansi ilmiah jurnal *ApJ/A&amp;A/Science*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel hasil dan grafik diagnostik lengkap (residual, *corner plot*, tabel anggaran galat) yang memenuhi standar *peer-review*.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tegas σ_stat dan σ_sys; pelaporan rentang kredibel asimetris (median + kuantil ke-16 dan ke-84); penulisan eksplisit nilai konstanta (G, c, jarak D, dan versi katalog); larangan memilih-milih subset malam atau parameter regularisasi (*cherry-picking*) pasca melihat hasil; arsip skrip dan `DOI` Zenodo.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantil posterior (16%, 50%, 84%); *open-source archival DOI*; daftar periksa reproduksibilitas (*reproducibility checklist*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format baku pelaporan parameter: θ = θ_50^{+(θ_84 − θ_50)}_{−(θ_50 − θ_16)}. Pembulatan: tampilkan 2 angka signifikan untuk galat (misalnya ±0,17 atau ±0,05) dan sejajarkan digit desimal nilai tengah terhadap digit terakhir galatnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penulisan `M = 6,5234 × 10^9 ± 0,728 × 10^9 M_☉` tidak profesional karena angka desimal di belakang galat tidak bermakna; format baku jurnal adalah `M = (6,5 ± 0,2_stat ± 0,7_sys) × 10^9 M_☉`. Latihan: Audit satu tabel hasil reproduksi pribadi menggunakan daftar periksa 5 poin transparansi (data, kode, prior, galat, residual).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum lisensi hak cipta perangkat lunak komersial.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan standar Bab 1D untuk pelaporan proyek akhir di Bab 18F.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan gambar akhir lubang hitam tanpa menyertakan *restoring beam* (untuk CLEAN), skala batang sudut (dalam μas), ataupun peta warna perseptual seragam (*perceptually uniform colormap* seperti `afmhot`).</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2019), ApJL 875, L4; Do et al. (2019), Science 365, 664.</p>
  </details>
  <details>
  <summary><h3>D. Masa Depan VLBI: ngEHT (345 GHz) dan VLBI Ruang Angkasa (BHEX)</h3></summary>
  <p><strong>Catatan:</strong> Menatap lompatan besar berikutnya: memperbanyak teleskop darat, menaikkan frekuensi ke 345 GHz, dan meluncurkan antena radio ke orbit Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan resolusi sudut dari transisi 230 GHz → 345 GHz dan dari baseline darat (~10.700 km) ke orbit ruang angkasa (&gt;25.000–35.000 km).</p>
  <h4>Poin bahasan</h4><p>*Next-Generation EHT* (ngEHT): penambahan ~10 situs baru untuk pengisian cepat bidang (u, v) dan operasi simultan pita ganda 230/345 GHz (*frequency phase transfer* untuk memperpanjang waktu koherensi atmosfer); *Black Hole Explorer* (BHEX): konsep misi satelit VLBI orbit Bumi menengah/tinggi guna melampaui batas diameter Bumi dan memisahkan sub-cincin foton tajam (n=1).</p>
  <h4>Definisi &amp; notasi</h4><p>*Frequency Phase Transfer* (FPT); baseline ruang–darat B_space; sub-cincin foton n = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_res [μas] = (λ [mm] / B [km]) × 206,265. Pada λ = 0,87 mm (345 GHz) dan B = 10.700 km (ngEHT), θ_res = 16,8 μas; jika digabung orbit satelit B = 30.000 km pada 230 GHz (λ = 1,3 mm), θ_res = 8,9 μas (atau ~6,0 μas pada 345 GHz!). Prosedur: bandingkan kebutuhan SNR untuk mendeteksi puncak sinyal sub-cincin n = 1 di domain Fourier u &gt; 20 Gλ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena sub-cincin foton n = 1 sangat tipis (~1–2 μas), ia terus berosilasi kuat di ruang visibilitas jauh melampaui u = 15 Gλ (setelah emisi piringan tebal n = 0 sudah meluruh habis), sehingga VLBI ruang angkasa seperti BHEX dapat mengukurnya secara langsung untuk mengunci rasio M/D dan spin Kerr! Latihan: Mengapa teknik FPT (mengamati 86/230 GHz bersama 345 GHz) sangat krusial untuk mengatasi turbulensi troposfer cepat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas anggaran peluncuran roket atau desain panel surya satelit.</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan resolusi dan variabilitas yang ditemukan di Bab 11D, Bab 12E, dan Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Mengira ngEHT di permukaan Bumi saja sudah sanggup meresolusi penuh sub-cincin foton n = 1 selebar ~1–2 μas; pemisahan bersih n = 1 memerlukan baseline ruang angkasa.</p>
  <p><strong>Sumber:</strong> Johnson et al. (2023), Galaxies 11, 61 (ngEHT Key Science Goals); Johnson et al. (2024), SPIE 13092 (BHEX).</p>
  </details>
  <details>
  <summary><h3>E. Pencitraan Dinamis ('Video') Sgr A* dan Pemetaan Sub-Cincin Foton</h3></summary>
  <p><strong>Catatan:</strong> Mengulas bagaimana peningkatan kepadatan (u, v) dan algoritma tomografi waktu mengubah 'foto kabur' menjadi film real-time pusaran gas di sekitar horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip algoritma pencitraan dinamis (*dynamical imaging* / `StarWarps`, `Resolve`, dan *regularized video*) dalam merekonstruksi evolusi plasma Sgr A*.</p>
  <h4>Poin bahasan</h4><p>Pembagian pengamatan menjadi *time frames* berdurasi ~5–15 menit yang saling terikat oleh regularisasi kontinuitas temporal (∑ ||I(t+1) − I(t)||^2); kemampuan melacak orbit *hot spot* selama 1–2 putaran ISCO (~30–60 menit) untuk mengukur kecepatan putar dan spin a*; ekstraksi simultan komponen cincin statis (gravitasi) dan emisi dinamis (plasma).</p>
  <h4>Definisi &amp; notasi</h4><p>Regularisasi kontinuitas temporal; *dynamical imaging*; laju kerangka waktu Δt_frame.</p>
  <h4>Rumus &amp; prosedur</h4><p>Objektif video: J({I_t}) = Σ_t χ^2_t(I_t) + α_s Σ_t R_spatial(I_t) + α_t Σ_t ||I_{t+1} − F_t(I_t)||^2, dengan F_t operator aliran kecepatan (*velocity warping*). Prosedur: gunakan ngEHT dengan ≥15 teleskop agar tiap bingkai waktu 10 menit memiliki cukup segitiga closure phase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 15 teleskop beroperasi serentak, jumlah closure phase independen per *frame* menjadi 14×13/2 = 91 — naik lebih dari 4× lipat dibanding larik 8 stasiun (21) pada 2017 — cukup untuk membekukan gerakan satu *hot spot* gas di orbit ISCO Sgr A*! Latihan: Mengapa melacak periode orbit *hot spot* di dekat Sgr A* bersama diameter cincinnya berpotensi memutus degenerasi spin a* dan inklinasi i?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi GPU arsitektur *diffusion model* generatif untuk video astronomi.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan mitigasi variabilitas Bab 14B menjadi rekonstruksi temporal penuh.</p>
  <h4>Kesalahan umum</h4><p>Membuat video Sgr A* dengan merender ulang snapshot terpisah tanpa regularisasi temporal, sehingga lompatan antar-frame dipenuhi artefak cakupan (u, v).</p>
  <p><strong>Sumber:</strong> Bouman et al. (2018), IEEE TCI 4, 512 (StarWarps); Johnson et al. (2023), Galaxies 11, 61.</p>
  </details>
  <details>
  <summary><h3>F. Proyek Akhir Terpadu: Dari Tabel Data Mentah ke Kesimpulan Fisika</h3></summary>
  <p><strong>Catatan:</strong> Merancang satu proyek praktikum ujung-ke-ujung (capstone) yang menguji seluruh kompetensi kuantitatif dari Bab 1 hingga Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan analisis studi kasus mandiri lengkap atas data publik S2 dan M87* serta menulis laporan ilmiah ringkas berstandar jurnal.</p>
  <h4>Poin bahasan</h4><p>Bagian 1 (S2): unduh tabel astrometri/RV publik Do et al. (2019), lakukan fit orbit Keplerian &amp; 1PN, hasilkan *corner plot* (M_•, R_0, Υ) dan plot residual +200 km/s di perisentrum 2018; Bagian 2 (M87*): unduh UVFITS publik EHT 2017 (`day 101`), jalankan `eht-imaging` dengan 2 set regularisasi berbeda, ekstrak diameter cincin d, hitung massa M pada D = 16,8 Mpc dengan propagasi galat α_c; Bagian 3: tuliskan sintesis perbandingan rezim (ε, ξ) dan evaluasi kritis batas sistematis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rubrik penilaian *capstone*: akurasi perhitungan (30%), ketepatan anggaran galat (25%), reproduksibilitas kode (25%), kualitas interpretasi batas cakupan (20%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist keberhasilan numerik: (1) M_• Sgr A* ∈ [4,0; 4,5]×10^6 M_☉ dan R_0 ∈ [7,9; 8,5] kpc; (2) Υ &gt; 0 pada &gt;4–5σ terhadap model Newtonian; (3) d M87* ∈ [39; 45] μas dengan depresi tengah gelap jelas; (4) M M87* ∈ [5,8; 7,2]×10^9 M_☉ pada D = 16,8 Mpc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mahasiswa dapat menambahkan uji *leave-one-station-out* (menghapus LMT dari UVFITS M87*) pada Bagian 2 dan membandingkan perubahan nilai diameter d serta kontras pusat f_c sebagai bagian dari analisis ketahanan laporan akhir. Latihan: Susun satu paragraf *Abstract* ilmiah sepanjang 150–200 kata yang merangkum hasil angka, galat stat/sys, dan batas kesimpulan dari kedua bagian proyek.</p>
  <h4>Batas Cakupan</h4><p>Tidak mewajibkan reproduksi kalibrasi `DiFX`/`HOPS` mentah maupun simulasi GRMHD 3D penuh pada komputer pribadi.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak pembelajaran seluruh Buku 47 dan gerbang menuju studi spesialisasi lanjutan di cabang Relativitas Umum dan Gravitasi (Buku 48 dst.).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka akhir tanpa plot residual, tanpa memverifikasi konvergensi MCMC/RML, atau tanpa menyertakan tautan arsip kode/data yang dapat dijalankan ulang.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2024), EHT Data Products; Do et al. (2019), Science 365, 664; GRAVITY Collaboration (2022), A&amp;A 657, L12.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Kunci (64 Entri Unik)</h2></summary>
<p><strong>Catatan:</strong> Daftar rujukan alfabetis berikut dikumpulkan langsung dari sitasi primer yang digunakan di dalam <em>Brief</em> Bab 1–18.</p>
<ol>
  <li>Abbott et al. (2023), Phys. Rev. X 13, 041039 (GWTC-3).</li>
  <li>Blackburn et al. (2020), ApJ 898, 22.</li>
  <li>Borka et al. (2021), Universe 7, 407.</li>
  <li>Bouman et al. (2018), IEEE TCI 4, 512 (StarWarps).</li>
  <li>Broderick et al. (2015), ApJ 805, 179.</li>
  <li>Broderick et al. (2020), ApJ 897, 139.</li>
  <li>Cantiello et al. (2018), ApJ 854, L31.</li>
  <li>Chael et al. (2018), ApJ 857, 23 (eht-imaging).</li>
  <li>Do et al. (2019), Science 365, 664 (doi:10.1126/science.aav8137, arXiv:1907.10731).</li>
  <li>Event Horizon Telescope Collaboration (2019), ApJL 875, L1.</li>
  <li>Event Horizon Telescope Collaboration (2019), ApJL 875, L2.</li>
  <li>Event Horizon Telescope Collaboration (2019), ApJL 875, L3 (Data Processing and Calibration).</li>
  <li>Event Horizon Telescope Collaboration (2019), ApJL 875, L4 (Imaging the Central Supermassive Black Hole).</li>
  <li>Event Horizon Telescope Collaboration (2019), ApJL 875, L5 (Physical Origin of the Asymmetric Ring).</li>
  <li>Event Horizon Telescope Collaboration (2019), ApJL 875, L6 (arXiv:1906.11243).</li>
  <li>Event Horizon Telescope Collaboration (2021), ApJL 910, L12 (M87* Paper VII).</li>
  <li>Event Horizon Telescope Collaboration (2021), ApJL 910, L13.</li>
  <li>Event Horizon Telescope Collaboration (2022), ApJL 930, L12.</li>
  <li>Event Horizon Telescope Collaboration (2022), ApJL 930, L13.</li>
  <li>Event Horizon Telescope Collaboration (2022), ApJL 930, L14.</li>
  <li>Event Horizon Telescope Collaboration (2022), ApJL 930, L17 (Sgr A* Paper VI).</li>
  <li>Event Horizon Telescope Collaboration (2024), A&amp;A 681, A79 (doi:10.1051/0004-6361/202347932).</li>
  <li>Event Horizon Telescope Collaboration (2024), ApJL 964, L25 (Sgr A* Paper VII).</li>
  <li>Event Horizon Telescope Collaboration (2024), ApJL 964, L26 (Paper VIII).</li>
  <li>Event Horizon Telescope Collaboration (2024), EHT Data Products (2024-D01-01 &amp; 2024-D02-01).</li>
  <li>Event Horizon Telescope Collaboration (2025), rilis polarimetri multi-epok M87* 2017–2021.</li>
  <li>Event Horizon Telescope Collaboration (2025), siaran hasil M87* 2021.</li>
  <li>Foreman-Mackey (2016), JOSS 1, 24 (corner.py).</li>
  <li>Foreman-Mackey et al. (2013), PASP 125, 306 (emcee).</li>
  <li>Gebhardt et al. (2011), ApJ 729, 119.</li>
  <li>Ghez et al. (2008), ApJ 689, 1044.</li>
  <li>Gillessen et al. (2009), ApJ 692, 1075.</li>
  <li>Gillessen et al. (2017), ApJ 837, 30.</li>
  <li>GRAVITY Collaboration (2017), A&amp;A 602, A94.</li>
  <li>GRAVITY Collaboration (2018), A&amp;A 615, L15.</li>
  <li>GRAVITY Collaboration (2019), A&amp;A 625, L10.</li>
  <li>GRAVITY Collaboration (2020), A&amp;A 636, L5.</li>
  <li>GRAVITY Collaboration (2021), A&amp;A 647, A59.</li>
  <li>GRAVITY Collaboration (2022), A&amp;A 657, L12 (arXiv:2112.07478).</li>
  <li>IAU 2015 Resolution B3 (Nominal Solar and Planetary Conversion Constants).</li>
  <li>Johnson et al. (2018), ApJ 865, 104.</li>
  <li>Johnson et al. (2023), Galaxies 11, 61 (ngEHT Key Science Goals).</li>
  <li>Johnson et al. (2024), SPIE 13092 (BHEX).</li>
  <li>Jovanović et al. (2024), Symmetry 16, 397.</li>
  <li>Kerzendorf &amp; Do (2015), StarKit.</li>
  <li>Lu et al. (2023), Nature 616, 686.</li>
  <li>Martins et al. (2008), ApJ 672, L119.</li>
  <li>Martí-Vidal et al. (2021), A&amp;A 646, A52.</li>
  <li>Mohr, Newell, &amp; Taylor (2016), Rev. Mod. Phys. 88, 035009.</li>
  <li>Mościbrodzka &amp; Gammie (2018), MNRAS 475, 43 (ipole).</li>
  <li>Murray &amp; Dermott (1999), Solar System Dynamics.</li>
  <li>Panduan Kurikulum Stepping-Stone Rumpun Lubang Hitam dan Bintang Neutron (Buku 41–47).</li>
  <li>Plewa et al. (2015), MNRAS 453, 3234.</li>
  <li>Psaltis (2019), Gen. Relativ. Gravit. 51, 137.</li>
  <li>Psaltis et al. (2020), PRL 125, 141104.</li>
  <li>Reid &amp; Brunthaler (2020), ApJ 892, 39.</li>
  <li>Schödel et al. (2010), A&amp;A 511, A18.</li>
  <li>Thompson, Moran, &amp; Swenson (2017), Interferometry and Synthesis in Radio Astronomy (3rd ed.).</li>
  <li>Tiede &amp; Broderick (2024), ApJ 964, 52.</li>
  <li>Trotta (2008), Contemp. Phys. 49, 71.</li>
  <li>Walsh et al. (2013), ApJ 770, 86 (arXiv:1304.7273).</li>
  <li>Wielgus et al. (2020), ApJ 901, 67.</li>
  <li>Will (2014), Living Rev. Relativ. 17, 4.</li>
  <li>Yelda et al. (2010), ApJ 725, 331.</li>
</ol>
</details>

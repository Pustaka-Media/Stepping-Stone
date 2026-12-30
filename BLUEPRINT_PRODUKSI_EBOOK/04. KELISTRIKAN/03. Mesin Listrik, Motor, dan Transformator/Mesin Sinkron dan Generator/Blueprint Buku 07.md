<h1>Prinsip Generator Sinkron: Fluks dan EMF</h1>

<p><strong>Bidang:</strong> 04. KELISTRIKAN &mdash; <strong>Cabang:</strong> 03. Mesin Listrik, Motor, dan Transformator &mdash; <strong>Rumpun:</strong> Mesin Sinkron dan Generator &mdash; <strong>Buku:</strong> 07 (No. 100)</p>
<p><strong>Ringkasan Cakupan:</strong> Blueprint ini merancang buku fondasi-menengah generator sinkron (alternator) yang mengupas tuntas konstruksi stator/rotor, rangkaian magnetik dan faktor Carter, konfigurasi belitan tiga fasa, penurunan rumus EMF (4,44 f N Φ k_w), faktor kisar (k_p), faktor distribusi (k_d), harmonisa dan skewing, koneksi Y/Δ, reaksi jangkar, rangkaian ekuivalen, diagram fasor, teori dua reaksi kutub menonjol, pengujian OCC/SCC/Potier (IEEE Std 115-2019), regulasi tegangan, AVR, pendinginan IEC 60034-1, beban tak seimbang, kerja paralel, transien hubung singkat dasar, serta empat studi kasus terpadu.</p>

<p><strong>Batas Antar-Buku Rumpun:</strong> Buku 07 menjadi pembuka rumpun Mesin Sinkron dan Generator (melanjutkan rumpun Mesin Arus Searah Buku 01&ndash;06). Pembahasan mendalam mengenai kendali pembangkitan listrik lanjutan, stabilitas transien jaringan multi-mesin, dan sistem proteksi pembangkit skala utilitas dialokasikan ke buku-buku berikutnya dalam rumpun ini.</p>

<h2>Sumber Acuan Utama</h2>
<ul>
  <li><strong>[S1]</strong> Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (5th ed.). McGraw-Hill. <a href="https://elcom-team.com/Subjects/%D8%A2%D9%84%D8%A7%D8%AA%20%D9%83%D9%87%D8%B1%D8%A8%D8%A7%D8%A6%D9%8A%D8%A9%201/%D8%A7%D9%84%D9%83%D8%AA%D8%A8%20%D9%88%20%D8%A7%D9%84%D8%AD%D9%84%D9%88%D9%84/machine-book-(5th-ed)-compressed.pdf">PDF</a></li>
  <li><strong>[S2]</strong> Fitzgerald, A. E., Kingsley, C. Jr., &amp; Umans, S. D. (2003). <em>Electric Machinery</em> (6th ed., International Edition, ISBN 0-07-112193-5). McGraw-Hill. <a href="https://uodiyala.edu.iq/uploads/PDF%20ELIBRARY%20UODIYALA/EL99/Electric%20Machinery.pdf">PDF</a></li>
  <li><strong>[S3]</strong> IEEE Std 115-2019. <em>IEEE Guide for Test Procedures for Synchronous Machines Including Acceptance and Performance Testing and Parameter Determination for Dynamic Analysis</em>. <a href="https://reference.globalspec.com/standard/14173120/115-2019">Tautan</a></li>
  <li><strong>[S4]</strong> Circuit Globe. <em>EMF Equation of a Synchronous Generator (Derivation, Coil Span Factor &amp; Distribution Factor)</em>. <a href="https://circuitglobe.com/emf-equation-of-synchronous-generator.html">Tautan</a></li>
  <li><strong>[S5]</strong> AVSLD International. <em>IEC 60034-1 Duty Cycles of Operating Electrical Motors</em>. <a href="https://avsld.com.sg/iec-duty-cycles/">Tautan</a></li>
</ul>

<h2>Daftar Bab Buku 07</h2>


<details>
<summary><h2>Bab 1: Konstruksi Dasar dan Prinsip Kerja Generator Sinkron</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan arsitektur stator-rotor alternator, perbedaan kutub menonjol vs silindris, serta keterkaitan kecepatan sinkron dan frekuensi listrik.</p>
  <details>
  <summary><h3>A. Anatomi utama stator jangkar dan rotor medan generator sinkron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa belitan jangkar bertegangan tinggi ditempatkan pada stator yang diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi fungsi inti stator laminasi, slot jangkar 3-fasa, rotor medan DC, dan cincin selip.</p>
  <h4>Poin bahasan</h4><p>Penempatan belitan jangkar 3-fasa di stator mempermudah isolasi tegangan tinggi (6–24 kV) dan pendinginan [S1]; rotor berdaya kecil memasok eksitasi DC melalui slip ring atau exciter brushless [S2]; celah udara sempit seragam memaksimalkan kerapatan fluks [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P = jumlah kutub magnet (genap: 2, 4, 6, ...); n_s = kecepatan sinkron (rpm); f = frekuensi elektrik (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identifikasi visual konstruksi: lihat orientasi slot tembaga tebal di bagian luar (stator) dan kumparan eksitasi di poros putar (rotor).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator PLTU 400 MW bekerja pada tegangan terminal 20 kV dan arus stator 11.547 A per fasa; menempatkan belitan ini di stator memungkinkan penggunaan isolasi padat dan pendinginan hidrogen tanpa memerlukan sikat raksasa. Latihan: sebutkan dua keuntungan menaruh belitan medan pada rotor dibanding pada stator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pondasi beton maupun bantalan jurnal minyak bertekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Membuka rumpun Mesin Sinkron dan Generator sebagai lanjutan langsung setelah rumpun Mesin Arus Searah (Buku 01–06).</p>
  <h4>Kesalahan umum</h4><p>Menganggap generator sinkron memiliki komutator bersegmen seperti generator DC.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan rotor silindris (non-salient pole) vs kutub menonjol (salient pole)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jenis penggerak mula (turbin uap/gas vs turbin air) terhadap geometri rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih tipe rotor tepat berdasarkan kecepatan putar nominal dan jumlah kutub.</p>
  <h4>Poin bahasan</h4><p>Rotor silindris (2 atau 4 kutub, 1.500–3.000 rpm di 50 Hz) memiliki diameter kecil dan panjang aksial besar untuk menahan gaya sentrifugal turbin uap/gas [S1]; rotor kutub menonjol (6 hingga 60+ kutub, kecepatan rendah) berdiameter besar untuk turbin air PLTA [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>L/D = rasio panjang terhadap diameter rotor (tinggi pada turbo-alternator, rendah pada hydro-alternator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kecepatan optimal turbin penggerak mula terlebih dahulu, hitung jumlah kutub P = 120·f/n_s, lalu pilih geometri rotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin gas berputar pada 3.000 rpm untuk sistem 50 Hz membutuhkan P = 120 × 50 / 3.000 = 2 kutub (rotor silindris). Sebaliknya, turbin air Francis berputar pada 150 rpm membutuhkan P = 120 × 50 / 150 = 40 kutub (kutub menonjol). Latihan: tentukan P untuk generator diesel 50 Hz berputar pada 1.500 rpm (4 kutub).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan analisis tegangan sentrifugal cincin penahan (retaining ring) rotor turbo.</p>
  <h4>Keterkaitan</h4><p>Menentukan model reaktansi sinkron seragam vs dua-sumbu (X_d dan X_q) di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengusulkan rotor kutub menonjol 2-kutub untuk turbin uap 3.000 rpm yang berisiko patah mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan kecepatan sinkron, jumlah kutub, dan frekuensi sistem (50 Hz vs 60 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kaitan eksak antara laju putar mekanis poros dan frekuensi gelombang EMF induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung n_s, f, atau P serta sudut listrik terhadap sudut mekanis.</p>
  <h4>Poin bahasan</h4><p>Dalam satu pasang kutub (utara-selatan) tercipta satu siklus gelombang penuh 360° listrik [S4]; hubungan dasar f = P · n_s / 120 [S1]; konversi sudut mekanis θ_m ke sudut listrik θ_e = (P/2) · θ_m [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>f = (P · n_s) / 120 (Hz); θ_e = (P / 2) · θ_m (radian atau derajat); ω_e = (P / 2) · ω_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan kecepatan putar ke rpm atau rad/s sesuai satuan, lalu pastikan frekuensi tetap tepat di 50 Hz (Indonesia/IEC) atau 60 Hz (NEMA) melalui governor penggerak mula.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 6-kutub pada sistem 50 Hz harus diputar tepat pada n_s = 120 × 50 / 6 = 1.000 rpm. Pergeseran mekanis 15° pada poros setara dengan θ_e = (6/2) × 15° = 45° listrik. Latihan: hitung n_s generator 8-kutub pada sistem 60 Hz (900 rpm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deviasi frekuensi sementara akibat pelepasan beban (governor droop).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan faktor distribusi dan sudut slot di Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menggunakan P (jumlah kutub total) alih-alih P/2 (jumlah pasang kutub) saat mengonversi θ_m ke θ_e.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip hukum Faraday dan induksi EMF sinusoidal pada lilitan stator</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana fluks rotor berputar memotong konduktor stator secara periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan EMF induksi sesaat dari distribusi fluks sinusoidal di celah udara.</p>
  <h4>Poin bahasan</h4><p>Hukum induksi Faraday e(t) = −N · dΦ/dt [S1]; ketika kerapatan fluks B(θ_e) berbentuk sinusoidal murni dan diputar pada kecepatan ω_e tetap, tegangan keluaran konduktor mengikuti bentuk gelombang sinus murni [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ(t) = Φ_p · cos(ω_e t) (Wb); e(t) = ω_e · N · Φ_p · sin(ω_e t) (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju perubahan fluks yang dilingkupi satu lilitan saat poros berputar; identifikasi nilai puncak E_max = ω_e · N · Φ_p dan nilai efektif E_rms = E_max / √2.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lilitan tunggal melingkupi fluks puncak Φ_p = 0,04 Wb pada sistem 50 Hz (ω_e = 2π×50 = 314,16 rad/s). Maka E_max = 314,16 × 0,04 = 12,57 V dan E_rms = 12,57 / √2 = 8,89 V. Latihan: berapa E_rms untuk kumparan 10 lilit penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas induksi arus pusar (eddy current) pada inti besi stator.</p>
  <h4>Keterkaitan</h4><p>Membangun jembatan langsung ke penurunan lengkap rumus 4,44 f N Φ di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai fluks total seluruh kutub alih-alih fluks per kutub Φ_p dalam persamaan induksi satu kumparan.</p>
  </details>
  <details>
  <summary><h3>E. Peran sistem eksitasi (slip ring DC vs eksiter AC brushless)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara arus medan searah dipasok ke rotor berputar secara andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan jalur aliran arus eksitasi pada generator bersikat dan tanpa sikat.</p>
  <h4>Poin bahasan</h4><p>Sistem statis memakai sikat karbon dan cincin selip tembaga/baja [S1]; sistem brushless memakai generator AC terbalik (eksiter) dan dioda penyearah berputar satu poros tanpa keausan sikat [S2]; dukungan pilot exciter PMG untuk keandalan saat gangguan jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_exc = V_f · I_f (kW); ceiling voltage = tegangan puncak singkat eksiter saat gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih brushless exciter untuk pembangkit kontinu atau lingkungan berdebu/lembap; pilih static excitation untuk respons AVR super cepat pada unit pembangkit besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator 10 MVA dilengkapi eksiter brushless 55 kW (110 V, 500 A DC). Arus kontrol yang diatur AVR di sisi stator eksiter hanya 8 A sehingga tidak memerlukan kontaktor atau sikat berarus 500 A di poros. Latihan: sebutkan satu kelemahan utama eksiter brushless dalam hal kecepatan pemutusan arus medan saat terjadi gangguan dalam generator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan diagram blok IEEE 421.5 untuk tipe AVR.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan bahasan regulasi tegangan dan kendali eksitasi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira eksiter brushless tidak memerlukan penyearah dioda pada rotor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Rangkaian Magnetik dan Pembentukan Fluks Celah Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah distribusi MMF rotor, hukum Ampere, reluktansi celah udara, dan saturasi inti besi pada generator sinkron.</p>
  <details>
  <summary><h3>A. Hukum Ampere dan penurunan kerapatan fluks magnetik celah udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana arus medan I_f menghasilkan gaya gerak magnet (MMF) di sepanjang jalur magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kerapatan fluks celah udara B_g dari nilai MMF dan panjang celah udara g.</p>
  <h4>Poin bahasan</h4><p>Hukum sirkuit magnetik Hopkinson/Ampere: MMF = N_f · I_f = Φ · ℛ_tot [S1]; sebagian besar MMF (80%–90%) jatuh pada celah udara karena permeabilitas udara jauh lebih rendah dari baja silikon [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>B_g = (μ_0 · F_p) / g (T); μ_0 = 4π × 10^(−7) H/m; F_p = MMF per kutub (A·t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung MMF satu kutub F_p = (N_f · I_f) / P (untuk lilitan total) atau N_p · I_f (per kutub), abaikan jatuh MMF besi pada analisis awal, lalu hitung B_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memiliki celah udara g = 6 mm (0,006 m) dan F_p = 4.200 A·t per kutub. Dengan asumsi seluruh MMF jatuh di celah udara, B_g = (4π × 10^(−7) × 4.200) / 0,006 = 0,88 T. Latihan: berapa B_g jika panjang celah udara diperbesar menjadi 8 mm dengan MMF tetap?</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan koreksi fringing fluks di ujung kutub secara numerik 2D.</p>
  <h4>Keterkaitan</h4><p>Landasan untuk analisis faktor Carter dan kurva saturasi di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Memakai μ_r baja (ribuan) untuk menghitung kerapatan fluks di dalam celah udara.</p>
  </details>
  <details>
  <summary><h3>B. Efek slotting stator dan faktor Carter (k_c) terhadap celah udara efektif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peningkatan reluktansi akibat alur slot tempat konduktor stator diletakkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung celah udara efektif g_eff menggunakan faktor Carter.</p>
  <h4>Poin bahasan</h4><p>Adanya bukaan slot membuat garis fluks menyebar tidak merata di permukaan stator sehingga reluktansi meningkat setara perpanjangan celah udara [S2]; riak fluks slot (tooth harmonics) yang dapat memicu rugi kutub rotor.</p>
  <h4>Definisi &amp; notasi</h4><p>g_eff = k_c · g (dengan k_c > 1, tipikal 1,05–1,25); persamaan empiris Carter γ = (w_s/g)² / (5 + w_s/g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur lebar bukaan slot w_s, pitch slot τ_s, dan celah udara fisik g; hitung γ lalu k_c = τ_s / (τ_s − γ · g).</p>
  <h4>Contoh &amp; latihan</h4><p>Stator memiliki τ_s = 25 mm, w_s = 10 mm, dan g = 5 mm (rasio w_s/g = 2). Maka γ = 4 / (5 + 2) = 0,571 dan k_c = 25 / (25 − 0,571 × 5) = 25 / 22,14 = 1,129. Celah udara efektif naik menjadi g_eff = 1,129 × 5 = 5,65 mm. Latihan: mengapa slot semi-tertutup menghasilkan k_c lebih kecil dibanding slot terbuka?</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis rugi arus pusar di permukaan sepatu kutub (pole face loss).</p>
  <h4>Keterkaitan</h4><p>Memperhalus perhitungan fluks magnetik aktual Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan celah udara fisik g tanpa koreksi k_c sehingga memperkirakan arus medan terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk distribusi fluks kutub menonjol vs rotor silindris di ruang celah udara</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan gelombang fluks persegi-halus rotor kutub menonjol terhadap tangga-sinus rotor silindris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan teknik pembentukan sepatu kutub dan distribusi slot medan guna menekan harmonisa.</p>
  <h4>Poin bahasan</h4><p>Sepatu kutub (pole shoe) pada salient-pole dibentuk melengkung (chamfered/tapered) agar celah udara lebih lebar di tepi sehingga fluks mendekati sinus [S1]; lilitan medan rotor silindris didistribusikan pada sekitar 2/3 keliling untuk membentuk gelombang trapesium mendekati sinus [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>g(θ) = g_min / cos(θ) (profil ideal sepatu kutub untuk menghasilkan fluks sinusoidal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai kerapatan puncak B_max terhadap nilai rata-rata B_avg untuk menghitung faktor bentuk gelombang fluks B_avg / B_max (ideal 2/π ≈ 0,637).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika distribusi fluks celah udara murni sinusoidal dengan B_max = 0,90 T, maka kerapatan fluks rata-rata di bawah satu kutub adalah B_avg = (2/π) × 0,90 = 0,573 T. Latihan: mengapa profil celah udara seragam penuh pada kutub menonjol menghasilkan gelombang trapesium kaya harmonisa ke-3?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan deret Fourier numerik dari geometri kurva sepatu kutub kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pembahasan harmonisa tegangan di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan keluaran generator otomatis sinus murni tanpa membentuk geometri sepatu kutub.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan fluks total per kutub (Φ_p) dari dimensi inti dan kerapatan fluks</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran fisik panjang inti dan diameter dalam stator dengan fluks magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung Φ_p (Weber) dari parameter geometri mesin.</p>
  <h4>Poin bahasan</h4><p>Luas permukaan satu kutub A_p = τ_p · L_eff [S1]; panjang inti efektif L_eff dikurangi saluran ventilasi radial dan faktor tumpukan laminasi (stacking factor k_st ≈ 0,94–0,97) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>τ_p = (π · D_in) / P (m); Φ_p = B_avg · τ_p · L_eff = (2/π) · B_max · τ_p · L_eff (Wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pole pitch τ_p dari diameter dalam stator dan jumlah kutub P, koreksi panjang inti dengan k_st, lalu kalikan dengan B_avg.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 4-kutub memiliki diameter dalam stator D_in = 0,60 m, panjang efektif L_eff = 0,50 m, dan B_max = 0,85 T. Maka τ_p = (π × 0,60) / 4 = 0,471 m, B_avg = 0,6366 × 0,85 = 0,541 T, dan Φ_p = 0,541 × 0,471 × 0,50 = 0,1274 Wb. Latihan: hitung ulang Φ_p jika L_eff diperpanjang 20%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kebocoran fluks antar-kutub rotor (pole leakage factor).</p>
  <h4>Keterkaitan</h4><p>Nilai Φ_p ini langsung dimasukkan ke persamaan EMF 4,44 f N Φ pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai luas seluruh keliling rotor tanpa membaginya dengan jumlah kutub P.</p>
  </details>
  <details>
  <summary><h3>E. Saturasi magnetik inti baja dan pengaruhnya terhadap kurva OCC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan transisi daerah linier menuju lutut saturasi pada karakteristik tanpa beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan garis celah udara (air-gap line) vs kurva saturasi aktual.</p>
  <h4>Poin bahasan</h4><p>Pada arus medan rendah, reluktansi besi dapat diabaikan sehingga Φ ∝ I_f mengikuti air-gap line [S1]; di sekitar tegangan nominal, gigi stator dan badan rotor mulai jenuh sehingga diperlukan kenaikan I_f jauh lebih besar untuk menambah tegangan 10% [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Saturation factor S_f = (MMF_total / MMF_airgap) − 1 pada tegangan nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kurva OCC dari uji tanpa beban IEEE Std 115, tarik garis singgung dari titik nol (air-gap line), dan ukur rasio selisih MMF di titik V = 1,0 pu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada V = 1,0 pu, garis celah udara membutuhkan I_f = 180 A sementara kurva aktual memerlukan I_f = 225 A. Maka faktor saturasi besi adalah (225/180) − 1 = 0,25 (25% tambahan MMF dibutuhkan untuk mengatasi kejenuhan besi). Latihan: berapa I_f kira-kira untuk mencapai 1,2 pu jika kurva semakin melandai?</p>
  <h4>Batas Cakupan</h4><p>Tidak memisahkan kejenuhan gigi stator vs yoke rotor secara elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada analisis pengujian Open-Circuit Characteristic (OCC) di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kemiringan garis celah udara linier untuk memprediksi arus eksitasi saat tegangan lebih 1,15 pu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konfigurasi Belitan Jangkar Stator Tiga Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan penyusunan kumparan stator dalam slot untuk menghasilkan sistem tegangan tiga fasa seimbang berharmonisa rendah.</p>
  <details>
  <summary><h3>A. Parameter dasar alur stator: jumlah slot per kutub per fasa (q)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pembagian ruang slot di sekeliling stator secara simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai q, slot pitch τ_s, dan sudut antar-slot β.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara jumlah slot total S, jumlah fasa m = 3, dan jumlah kutub P [S1]; sudut listrik antar-slot yang berdekatan sudut antar-slot dalam skala listrik adalah β = 180° / (S/P) = 180° / (m·q) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>n = S / P (slot per kutub); q = S / (P · m) (slot per kutub per fasa); β = 180° / n = 180° / (m · q) (derajat listrik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan q merupakan bilangan bulat (integral-slot) untuk kesederhanaan, atau pecahan sederhana (fractional-slot) untuk menekan harmonisa gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Stator 3-fasa 4-kutub memiliki S = 36 slot. Maka jumlah slot per kutub n = 36 / 4 = 9, slot per kutub per fasa q = 9 / 3 = 3, dan sudut listrik antar-slot β = 180° / 9 = 20° listrik. Latihan: hitung q dan β untuk alternator 6-kutub dengan S = 72 slot (q = 4, β = 15°).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemetaan belitan pecahan tidak beraturan.</p>
  <h4>Keterkaitan</h4><p>Nilai q dan β dipakai langsung menghitung faktor distribusi k_d di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung β sebagai 360° / S (sudut mekanis) alih-alih mengalikan dengan P/2 untuk mendapat sudut listrik.</p>
  </details>
  <details>
  <summary><h3>B. Belitan satu lapis (single-layer) vs dua lapis (double-layer)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tata letak sisi kumparan di dalam slot stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan keunggulan belitan dua lapis untuk generator sinkron modern.</p>
  <h4>Poin bahasan</h4><p>Single-layer: satu sisi kumparan per slot (umum untuk motor kecil, sulit memakai langkah pendek) [S1]; double-layer: dua sisi kumparan (atas dan bawah) per slot, memungkinkan langkah pendek (short-pitch) secara bebas dan ukuran ujung kumparan seragam [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kumparan total = S (pada double-layer) vs S/2 (pada single-layer).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan belitan double-layer untuk semua generator berdaya menengah dan besar guna mempermudah penekanan harmonisa ke-5 dan ke-7.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 36 slot memakai belitan double-layer 3-fasa memiliki 36 kumparan identik, yaitu 12 kumparan per fasa. Bila tiap kumparan memiliki 4 lilit, maka total lilit per fasa seri (satu jalur paralel) adalah 12 × 4 = 48 lilit. Latihan: berapa total konduktor per slot pada contoh tersebut (2 × 4 = 8 konduktor)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan isolasi antar-lapisan separator (slot liner) berkelas F/H.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks teknis perhitungan faktor kisar k_p di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah lilit per fasa double-layer sama dengan separuh jumlah lilit yang sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Urutan fasa, pemisahan 120° listrik, dan simetri hubungan tiga fasa</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tiga kumparan fasa menghasilkan tegangan sama besar terpisah 120° listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan letak awal slot fasa A, B, dan C pada stator.</p>
  <h4>Poin bahasan</h4><p>Jarak mulai fasa B terhadap A adalah 120° listrik dan fasa C terhadap A adalah 240° listrik [S1]; pada generator 2-kutub, sudut listrik sama dengan sudut mekanis, sedangkan pada P kutub jarak slot adalah 120° / β slot [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak slot antar-fasa = 120° / β = (2/3) · n = 2 · q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan slot awal fasa A = slot 1, tambahkan 2·q slot untuk mulai fasa B, dan tambahkan 2·q slot lagi untuk mulai fasa C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada stator 36 slot, 4 kutub (q = 3, β = 20°), jarak antar-fasa adalah 120° / 20° = 6 slot. Jadi jika fasa A mulai di slot 1, fasa B mulai di slot 7, dan fasa C mulai di slot 13. Latihan: tentukan slot awal fasa B dan C untuk stator dengan q = 4 (jarak 8 slot).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koneksi belitan dua fasa (Scott-T).</p>
  <h4>Keterkaitan</h4><p>Prasyarat sebelum mempelajari koneksi bintang vs delta di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan awal fasa B berjarak 60° listrik lalu lupa membalik polaritas grup kumparannya.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah jalur paralel (a) dan dampaknya terhadap tegangan serta arus fasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengubah rating tegangan/arus alternator tanpa mengubah ukuran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung lilit efektif seri per fasa N_ph dan arus konduktor saat jalur paralel diubah.</p>
  <h4>Poin bahasan</h4><p>Seluruh grup kutub dapat dihubungkan seri (a = 1) untuk tegangan tinggi arus kecil, atau paralel (a = 2, ..., P) untuk tegangan lebih rendah arus lebih besar [S1]; total daya semu MVA mesin tetap konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>N_ph = (N_total_per_fasa) / a; I_coil = I_ph / a; syarat mutlak: a membagi habis jumlah kutub P.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa setiap cabang paralel memiliki jumlah kumparan dan distribusi sudut fasa identik untuk mencegah arus sirkulasi internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 4-kutub memiliki 48 lilit per fasa total. Saat terhubung seri (a = 1), N_ph = 48 dan menghasilkan 2.200 V pada arus 100 A. Jika diubah ke dua jalur paralel (a = 2), tegangan turun menjadi 1.100 V sementara arus kapasitas naik menjadi 200 A (daya tetap 220 kVA per fasa). Latihan: apakah mungkin membuat a = 3 pada mesin 4-kutub?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus sirkulasi akibat eksentrisitas celah udara rotor.</p>
  <h4>Keterkaitan</h4><p>Langsung memengaruhi nilai N_ph pada rumus EMF Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membagi lilit dengan a pada tegangan namun lupa mengalikan arus fasa maksimum dengan a.</p>
  </details>
  <details>
  <summary><h3>E. Belitan lap vs wave serta konstruksi batang Roebel pada generator besar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan solusi industri untuk menekan rugi arus pusar pada konduktor tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan tujuan transposisi batang Roebel di slot stator turbo-alternator.</p>
  <h4>Poin bahasan</h4><p>Pada generator besar di atas puluhan MVA, konduktor masif mengalami efek kulit (skin effect) dan beda fluks bocor antara sisi atas dan bawah slot [S2]; batang Roebel membagi konduktor menjadi puluhan helai terisolasi yang ditransposisi secara kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>P_eddy ∝ f² · t_strand² (rugi arus pusar turun kuadratik dengan menipiskan helai konduktor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kebutuhan transposisi ketika tinggi konduktor di slot melebihi kedalaman penetrasi arus bolak-balik pada 50/60 Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu konduktor padat setinggi 20 mm dipecah menjadi 10 helai terisolasi setinggi 2 mm dan ditransposisi dengan metode Roebel, rugi arus pusar berkurang drastis secara teoritis hingga faktor ~100× (mengabaikan isolasi antar-helai). Latihan: sebutkan mengapa transposisi juga menyamakan impedansi semua helai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses manufaktur pencetakan tembaga berongga pendingin air.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri slot stator dengan efisiensi tinggi alternator pembangkit.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya inti baja stator yang perlu dilaminasi tanpa mengisolasi helai konduktor besar.</p>
  </details>
  <details>
  <summary><h3>F. Skema belitan lengkap satu kutub (diagram slot dan arah arus sesaat)</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan pemetaan arah arus keluar-masuk pada seluruh slot 1 sampai 36.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar tabel alokasi fasa (+A, −A, +B, −B, +C, −C) untuk stator integral-slot.</p>
  <h4>Poin bahasan</h4><p>Pita fasa (phase belt) standar 60° listrik terdiri dari q slot berurutan dengan polaritas sama [S4]; setiap berpindah 1 pole pitch (n slot), polaritas fasa dibalik agar torsi/EMF saling menjumlahkan secara konstruktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar satu phase belt = q · β = 60° listrik; 6 phase belt = 360° (1 pasang kutub).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan urutan +A (q slot), −C (q slot), +B (q slot), −A (q slot), +C (q slot), −B (q slot) lalu ulangi untuk tiap pasang kutub.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk stator 36 slot, 4 kutub (q = 3), urutan 18 slot pertama (1 pasang kutub) adalah: slot 1–3 (+A), 4–6 (−C), 7–9 (+B), 10–12 (−A), 13–15 (+C), 16–18 (−B). Pola identik berulang di slot 19–36. Latihan: sebutkan lebar sudut listrik yang ditempati pita fasa +B.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penyusunan diagram end-winding tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Membuktikan secara visual kebenaran distribusi fasa sebelum masuk ke penurunan EMF Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membuat urutan +A, +B, +C (120° tanpa tanda minus) sehingga lebar pita fasa menjadi terlalu lebar dan menurunkan k_d.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penurunan Lengkap Persamaan EMF (E = 4,44 f N Φ k_w)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus fundamental tegangan induksi generator sinkron dari hukum Faraday hingga faktor lilitan lengkap.</p>
  <details>
  <summary><h3>A. Langkah penurunan nilai rata-rata EMF per konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju pemotongan fluks total oleh satu batang konduktor dalam satu putaran penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan persamaan E_avg = 2 · f · Φ_p per konduktor secara runtut.</p>
  <h4>Poin bahasan</h4><p>Dalam satu putaran poros, satu konduktor memotong total fluks dari seluruh P kutub sebesar P · Φ_p [S4]; waktu satu putaran adalah t = 60 / n_s (detik) [S4]; substitusi f = P · n_s / 120 menghasilkan nilai rata-rata per konduktor.</p>
  <h4>Definisi &amp; notasi</h4><p>E_avg,cond = (P · Φ_p) / (60 / n_s) = (P · n_s · Φ_p) / 60 = 2 · f · Φ_p (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari e_avg = ΔΦ / Δt, nyatakan ΔΦ = P·Φ_p dan Δt = 60/n_s, lalu ganti P·n_s/60 dengan 2·f.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memiliki f = 50 Hz dan fluks per kutub Φ_p = 0,03 Wb. Maka EMF rata-rata per konduktor adalah E_avg,cond = 2 × 50 × 0,03 = 3,0 V. Latihan: berapa EMF rata-rata per lilit penuh (2 konduktor seri)? (6,0 V).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk fluks celah udara apa pun selama integral nilai mutlaknya setara P·Φ_p per putaran.</p>
  <h4>Keterkaitan</h4><p>Langkah pertama dari penurunan rumus 4,44 di subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan f · Φ_p tanpa faktor 2 saat menghitung satu konduktor (lupa ada kutub utara dan selatan tiap siklus).</p>
  </details>
  <details>
  <summary><h3>B. Konversi nilai rata-rata ke nilai efektif (RMS) dan asal angka 4,44</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan nilai rata-rata satu lilit dengan faktor bentuk gelombang sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan asal konstanta 4,44 dalam persamaan EMF mesin AC.</p>
  <h4>Poin bahasan</h4><p>Satu lilit (turn) terdiri dari 2 konduktor seri sehingga E_avg,turn = 4 · f · Φ_p [S4]; untuk gelombang sinus murni, faktor bentuk (form factor) adalah (π / (2√2)) ≈ 1,1107 [S4]; perkalian 4 × 1,1107 menghasilkan 4,4429 ≈ 4,44 [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>E_rms,turn = 1,1107 × (4 · f · Φ_p) = 4,44 · f · Φ_p (V); E_ph = 4,44 · f · N_ph · Φ_p (V) untuk belitan penuh terpusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan selalu menggunakan N_ph (jumlah lilit seri per fasa = Z_ph / 2) saat memakai koefisien 4,44, atau gunakan Z_ph dengan koefisien 2,22.</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator 50 Hz memiliki N_ph = 120 lilit seri per fasa (belitan penuh terpusat) dan Φ_p = 0,025 Wb. Maka E_ph = 4,44 × 50 × 120 × 0,025 = 666 V. Latihan: hitung nilai E_ph jika dinyatakan memakai jumlah konduktor Z_ph = 240 dan konstanta 2,22.</p>
  <h4>Batas Cakupan</h4><p>Angka 4,44 hanya akurat jika fluks gelombang fundamental berbentuk sinus murni.</p>
  <h4>Keterkaitan</h4><p>Diperluas dengan faktor lilitan k_w = k_p · k_d di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan jumlah konduktor Z_ph ke dalam rumus 4,44 sehingga nilai EMF menjadi dua kali lipat terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Asumsi dasar di balik persamaan ideal E_ph = 4,44 f N Φ</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi syarat fisik yang sering diabaikan dalam perhitungan buku teks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan tiga asumsi ideal rumus dasar sebelum dikoreksi faktor lilitan.</p>
  <h4>Poin bahasan</h4><p>Tiga asumsi utama: (1) distribusi fluks celah udara murni sinusoidal, (2) seluruh kumparan adalah full-pitch (rentang 180° listrik), (3) seluruh sisi kumparan per fasa terkumpul dalam satu slot (concentrated winding) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi nyata melibatkan k_w = k_p · k_d yang selalu kurang dari 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap asumsi satu per satu sebelum menggunakan angka hasil hitungan untuk desain lilitan pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan ideal menghasilkan E_ph = 666 V, namun generator nyata memakai k_p = 0,966 dan k_d = 0,960 (k_w = 0,927). Tegangan aktual fundamental yang dihasilkan turun menjadi 666 × 0,927 = 617,4 V. Latihan: sebutkan dampak jika perancang lupa mengalikan k_w saat menentukan jumlah lilit.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan pengaruh jatuh tegangan resistansi dan reaktansi jangkar saat berbeban.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung Bab 5 (k_p) dan Bab 6 (k_d).</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan 4,44 f N Φ tanpa k_w berlaku langsung untuk stator terdistribusi.</p>
  </details>
  <details>
  <summary><h3>D. Faktor lilitan gabungan (winding factor k_w) dan bentuk lengkap EMF</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan efek langkah pendek dan distribusi slot ke dalam satu persamaan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung EMF fundamental maupun harmonisa orde ke-h dengan k_w,h.</p>
  <h4>Poin bahasan</h4><p>k_w = k_p · k_d (nilai tipikal stator 3-fasa modern 0,90–0,96) [S1]; bentuk umum untuk komponen harmonisa ke-h: E_ph,h = 4,44 · (h·f) · N_ph · Φ_p,h · k_p,h · k_d,h [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_ph = 4,44 · f · N_ph · Φ_p · k_w (V); k_w = k_p · k_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k_p dan k_d secara terpisah terlebih dahulu, kalikan menjadi k_w, lalu masukkan ke persamaan E_ph.</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator 50 Hz, 4-kutub memiliki N_ph = 80 lilit, Φ_p = 0,04 Wb, k_p = 0,940, k_d = 0,956. Maka k_w = 0,899 dan E_ph = 4,44 × 50 × 80 × 0,04 × 0,899 = 638,6 V. Latihan: berapa tegangan saluran (line-to-line) jika stator dihubungkan bintang (Y)? (√3 × 638,6 = 1.106 V).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan faktor kemiringan alur (skew factor k_sk) yang dibahas singkat di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Rumus inti seluruh perancangan generator sinkron di sisa buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan k_p dan k_d atau mengambil rata-ratanya alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas EMF terhadap fluks, frekuensi, dan jumlah lilit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana perubahan kecepatan atau arus eksitasi menggeser tegangan terminal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung persentase perubahan E_ph akibat deviasi putaran maupun arus medan.</p>
  <h4>Poin bahasan</h4><p>EMF berbanding lurus dengan kecepatan (f) dan fluks (Φ_p) [S1]; pada operasi bebas beban, penurunan putaran 5% menurunkan tegangan 5% jika I_f tetap [S2]; pada kondisi jenuh, menaikkan I_f 10% tidak menaikkan E_ph sebesar 10%.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE / E ≈ Δf / f + ΔΦ / Φ (pendekatan linier untuk perubahan kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio proporsional E_2 / E_1 = (n_2 / n_1) × (Φ_2 / Φ_1) saat membandingkan dua titik operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator tanpa beban menghasilkan 400 V pada 1.500 rpm (50 Hz). Jika kecepatan turun ke 1.425 rpm (−5%) dan arus medan tetap, EMF tanpa beban turun menjadi 400 × (1.425 / 1.500) = 380 V. Latihan: berapa kenaikan fluks yang dibutuhkan agar tegangan kembali ke 400 V pada 1.425 rpm (+5,26%)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi V/Hz limiter pada AVR.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus EMF dengan pengaturan tegangan dan operasi frekuensi di Bab 15 dan 16.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan tegangan tetap konstan saat kecepatan turun tanpa menaikkan arus eksitasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Faktor Kisar (Pitch Factor / Coil Span Factor k_p)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengurangi rentang lilitan kumparan (short-pitching) untuk meredam harmonisa tegangan dan menghemat tembaga ujung kumparan.</p>
  <details>
  <summary><h3>A. Pengertian kumparan full-pitch vs short-pitch (chorded winding)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan selisih sudut listrik antara dua sisi satu kumparan terhadap jarak kutub 180° listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung sudut chording (α) dari rentang slot kumparan aktual.</p>
  <h4>Poin bahasan</h4><p>Kumparan full-pitch memiliki rentang tepat 180° listrik (equal to pole pitch) [S4]; kumparan short-pitch diperpendek sebesar sudut α sehingga rentangnya (180° − α) [S4]; penghematan panjang tembaga di bagian kepala kumparan (end-winding).</p>
  <h4>Definisi &amp; notasi</h4><p>α = 180° − (span_slot / n) × 180° (derajat listrik); span_slot = selisih nomor slot sisi maju dan balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pole pitch n = S/P, kurangkan span aktual kumparan, lalu kalikan dengan sudut antar-slot β.</p>
  <h4>Contoh &amp; latihan</h4><p>Stator 36 slot, 4 kutub memiliki n = 9 slot/kutub (β = 20°). Jika sebuah kumparan diletakkan dari slot 1 ke slot 8, span_slot = 7 slot (140° listrik), sehingga sudut chording α = 180° − 140° = 40° listrik. Latihan: hitung α jika kumparan dipasang dari slot 1 ke slot 7 (span 6 slot = 120° → α = 60°).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kumparan long-pitch (rentang lebih dari 180°) yang jarang digunakan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat penurunan rumus k_p di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung span dari slot 1 ke slot 8 sebagai 8 slot alih-alih 8 − 1 = 7 slot.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan vektor faktor kisar k_p = cos(α/2)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan pengurangan EMF per kumparan menggunakan penjumlahan fasor dua sisi kumparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung k_p fundamental untuk sudut chording apa pun.</p>
  <h4>Poin bahasan</h4><p>Dua sisi kumparan full-pitch menghasilkan EMF sefasa sehingga jumlahnya 2E_s [S4]; pada short-pitch sudut α, kedua EMF berbeda fasa sebesar α sehingga resultannya 2·E_s·cos(α/2) [S4]; rasio terhadap full-pitch memberi k_p = cos(α/2) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>k_p = cos(α / 2) (selalu ≤ 1,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sudut chording α dalam derajat listrik, bagi dua, lalu hitung nilai kosinusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kumparan berentang 120° listrik (α = 60°), faktor kisarnya adalah k_p = cos(60°/2) = cos(30°) = 0,866. Untuk rentang 150° (α = 30°), k_p = cos(15°) = 0,966. Latihan: hitung k_p untuk span 8 slot pada n = 9 (α = 20° → cos 10° = 0,985).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk komponen fundamental (orde h = 1).</p>
  <h4>Keterkaitan</h4><p>Digeneralisasi ke harmonisa orde ke-h di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai cos(α) alih-alih cos(α/2) dalam perhitungan k_p.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan sudut chording untuk meniadakan harmonisa ke-5 dan ke-7</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rumus k_p,h = cos(h·α/2) untuk menghapus komponen distorsi gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung sudut chording optimum untuk meminimalkan THD tegangan.</p>
  <h4>Poin bahasan</h4><p>Pada harmonisa ke-h, sudut chording efektif menjadi h·α [S4]; harmonisa ke-h hilang sempurna bila cos(h·α/2) = 0, yaitu α = 180° / h [S2]; untuk menekan harmonisa ke-5 dan ke-7 sekaligus dipilih kisaran span 5/6 (α = 30°).</p>
  <h4>Definisi &amp; notasi</h4><p>k_p,h = cos(h · α / 2); nol sempurna saat α = 180° / h.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k_p,5 dan k_p,7 untuk kandidat span slot di sekitar 5/6 pole pitch (α ≈ 30°–36°), pilih nilai yang mempertahankan k_p,1 di atas 0,93.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan α = 30° (span 5/6 = 150°), maka k_p,1 = cos(15°) = 0,966, k_p,5 = cos(75°) = 0,259, dan k_p,7 = cos(105°) = −0,259 (keduanya turun hampir 75%!). Untuk menghapus sempurna harmonisa ke-5 diperlukan α = 180° / 5 = 36°. Latihan: hitung k_p,3 pada α = 60° (cos 90° = 0, harmonisa ke-3 lenyap total).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas resonansi harmonisa eksternal akibat beban kapasitif jaringan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik reduksi harmonisa dari faktor distribusi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih α = 60° untuk menghapus harmonisa ke-3 saja tanpa menyadari k_p,1 ikut turun menjadi 0,866 dan memboroskan 15% tembaga.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh short-pitch terhadap penghematan tembaga ujung kumparan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kompromi antara penurunan EMF 3%–5% dan pengurangan massa serta rugi tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai keuntungan mekanis dan termal end-winding lebih pendek.</p>
  <h4>Poin bahasan</h4><p>Memperpendek rentang kumparan mengurangi panjang kawat ujung (inactive copper), menekan rugi I²·R stator, serta memperkecil momen gaya elektrodinamik pada end-winding saat hubung singkat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan panjang end-winding ≈ berbanding lurus terhadap pengurangan span kumparan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan penurunan EMF fundamental (1 − k_p,1) terhadap pengurangan panjang tembaga ujung dan peningkatan kemurnian sinus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemilihan span 5/6 (α = 30°) menurunkan EMF fundamental hanya 3,4% (k_p = 0,966), namun menghemat sekitar 10%–14% panjang end-winding dan menekan harmonisa ke-5/ke-7 lebih dari 70%. Latihan: mengapa generator tegangan menengah sangat jarang memakai full-pitch?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung gaya Lorentz pada busbar end-winding secara numerik.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan desain efisiensi stator Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai short-pitch dari penurunan k_p saja tanpa menghitung manfaat penurunan rugi tembaga dan harmonisa.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan short-pitching pada jumlah slot ganjil dan kecil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kendala pembulatan diskrit nomor slot saat merancang stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kompromi span slot terdekat pada mesin ber-q kecil.</p>
  <h4>Poin bahasan</h4><p>Karena kumparan hanya bisa masuk ke nomor slot bilangan bulat, sudut α diskrit dalam kelipatan β [S4]; pada mesin 2-kutub atau q = 2, pilihan span sangat terbatas dibanding mesin q = 4 atau 5.</p>
  <h4>Definisi &amp; notasi</h4><p>α_aktual = k · β (k = 1, 2, ... slot yang diperpendek).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua opsi pengurangan 1 slot dan 2 slot; bandingkan nilai k_p,1 dan k_p,5 masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin kecil memiliki q = 2 (n = 6, β = 30°). Pengurangan 1 slot memberi span 5/6 (α = 30°, k_p,1 = 0,966) — tepat ideal. Pengurangan 2 slot memberi span 4/6 (α = 60°, k_p,1 = 0,866) yang terlalu pendek. Latihan: cari nilai α terdekat ke 36° untuk mesin q = 5 (n = 15, β = 12° → 3 slot = 36° persis!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik fractional-slot pitch non-simetris.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jalan bagi pembahasan faktor distribusi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menentukan sudut chording 36° secara teoritis tanpa membulatkannya ke kelipatan sudut slot β yang tersedia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Faktor Distribusi (Breadth Factor / Distribution Factor k_d)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan alasan penyebaran belitan dalam beberapa slot per kutub per fasa serta penurunan rumus k_d untuk fundamental dan harmonisa.</p>
  <details>
  <summary><h3>A. Konsep belitan terpusat (concentrated) vs terdistribusi (distributed)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penyebaran termal, pemanfaatan ruang slot, dan kualitas gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan tiga alasan praktis mengapa belitan stator selalu didistribusikan.</p>
  <h4>Poin bahasan</h4><p>Belitan terpusat menumpuk seluruh kawat satu fasa di satu slot besar sehingga panas terkumpul dan tegangan berbentuk persegi kaya harmonisa [S4]; belitan terdistribusi membagi panas merata di keliling inti dan menghaluskan EMF menuju sinus [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>m = q = slot per kutub per fasa; β = sudut listrik antar-slot berdekatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan poligon fasor EMF dari q buah kumparan berurutan yang masing-masing bergeser fasa sebesar sudut β.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga kumparan seri bertegangan masing-masing E_s = 10 V memiliki selisih fasa β = 20°. Jumlah aritmatika terpusat adalah 30 V, sedangkan jumlah vektor (resultan) lebih kecil sedikit namun jauh lebih mulus secara harmonisa. Latihan: mengapa celah udara generator lebih baik dimaksimalkan pemakaiannya dengan slot kecil merata?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi panas termal antar-gigi stator.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan anatomi stator Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan belitan terdistribusi sama dengan jumlah aljabar seluruh tegangan kumparan.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan rumus k_d = sin(qβ/2) / (q · sin(β/2))</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio jumlah vektor terhadap jumlah aritmatika fasor EMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai k_d fundamental dengan tepat untuk sembarang q dan β.</p>
  <h4>Poin bahasan</h4><p>Dari geometri busur poligon fasor: jumlah vektor = 2·R·sin(qβ/2), jumlah aritmatika = q·2·R·sin(β/2) [S4]; pembagian kedua suku memberikan rumus standar k_d = sin(qβ/2) / (q·sin(β/2)) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>k_d = sin(q · β / 2) / (q · sin(β / 2)) (dengan qβ selalu 60° pada stator 3-fasa integral-slot standar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sudut (qβ/2) dan (β/2) dimasukkan dalam mode derajat pada kalkulator atau dikonversi ke radian.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk stator 3-fasa dengan q = 3 dan β = 20° (qβ = 60°): pembilang sin(30°) = 0,500; penyebut 3 × sin(10°) = 3 × 0,17365 = 0,5209. Maka k_d = 0,500 / 0,5209 = 0,9598 ≈ 0,960. Latihan: hitung k_d untuk q = 2, β = 30° (sin 30° / (2 sin 15°) = 0,9659).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk belitan berjarak pita fasa penuh q·β.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan untuk menghitung harmonisa di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus sinus dalam radian sementara angka sudut 30 dan 10 belum dikonversi dari derajat.</p>
  </details>
  <details>
  <summary><h3>C. Nilai batas k_d saat q menuju tak hingga (belitan kontinu merata)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas teoritis terendah faktor distribusi untuk lebar pita fasa 60°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai limit k_d ketika jumlah slot diperbanyak terus.</p>
  <h4>Poin bahasan</h4><p>Saat q → ∞ dengan qβ = 60° (π/3 rad) tetap, q·sin(β/2) mendekati (π/6) = 0,5236 [S2]; nilai limit k_d = 0,500 / 0,5236 = 0,9549 [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>lim(q→∞) k_d = sin(π/6) / (π/6) = 3/π ≈ 0,9549.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan angka 0,955 sebagai patokan cepat (rule of thumb) untuk memeriksa kewajaran hasil hitungan k_d pada q ≥ 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan nilai k_d untuk qβ = 60°: q = 1 → 1,000; q = 2 → 0,966; q = 3 → 0,960; q = 4 → 0,958; q = ∞ → 0,955. Artinya penyebaran slot hanya menurunkan EMF fundamental maksimal ~4,5%! Latihan: jelaskan mengapa perbedaan antara q = 4 dan q = 6 sangat kecil pada komponen fundamental.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pita fasa 60° tiga fasa standar (berbeda untuk 1-fasa atau pita 120°).</p>
  <h4>Keterkaitan</h4><p>Bermanfaat sebagai uji kewajaran hasil perhitungan manual maupun skrip desain.</p>
  <h4>Kesalahan umum</h4><p>Memperoleh nilai k_d = 0,82 pada belitan 3-fasa integral-slot standar lalu tidak curiga ada salah hitung.</p>
  </details>
  <details>
  <summary><h3>D. Faktor distribusi untuk harmonisa ruang orde ke-h (k_d,h)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penyebaran slot meredam harmonisa ke-3, ke-5, dan ke-7 lebih tajam dari fundamental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung k_d,h untuk orde ganjil h = 3, 5, 7.</p>
  <h4>Poin bahasan</h4><p>Pada harmonisa orde ke-h, sudut slot efektif menjadi h·β [S4]; rumus berubah menjadi k_d,h = sin(q·h·β/2) / (q·sin(h·β/2)) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>k_d,h = sin(q · h · β / 2) / (q · sin(h · β / 2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut argumen h·β/2 dan q·h·β/2 dalam derajat, periksa tanda positif/negatif yang menunjukkan pembalikan fasa harmonisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk q = 3 dan β = 20°, pada harmonisa ke-5 (h = 5): pembilang sin(3×5×20°/2) = sin(150°) = 0,500; penyebut 3 × sin(5×20°/2) = 3 × sin(50°) = 2,2981. Maka k_d,5 = 0,500 / 2,2981 = 0,2176 (turun drastis dibanding 0,960!). Latihan: hitung k_d,3 untuk q = 3, β = 20° (sin 90° / (3 sin 30°) = 0,667).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup harmonisa gigi slot (slot harmonics) di mana h = 2·m·q ± 1.</p>
  <h4>Keterkaitan</h4><p>Digabungkan dengan k_p,h di Bab 7 untuk analisis THD menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Menganggap harmonisa ke-5 memiliki faktor distribusi yang sama dengan fundamental.</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi tabel k_w,h untuk membandingkan kinerja beberapa desain slot</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh nyata pengambilan keputusan teknis antara variasi q dan span.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan total faktor lilitan k_w,1, k_w,5, dan k_w,7 dari dua kandidat desain stator.</p>
  <h4>Poin bahasan</h4><p>Keunggulan penggabungan short-pitch dan distributed winding menghasilkan perkalian kecil untuk harmonisa (misal 0,26 × 0,22 = 0,057) sementara fundamental tetap di atas 0,92 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>k_w,h = k_p,h × k_d,h; rasio peredaman harmonisa = k_w,h / k_w,1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel kecil h = 1, 3, 5, 7 untuk tiap kandidat rancangan guna melihat desain paling bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat q = 3, β = 20°, span 8/9 (α = 20°): k_w,1 = 0,985×0,960 = 0,946; k_w,5 = 0,643×0,218 = 0,140. Kandidat span 7/9 (α = 40°): k_w,1 = 0,940×0,960 = 0,902; k_w,5 = 0,174×0,218 = 0,038 (hampir 4× lebih bersih!). Latihan: pilih kandidat terbaik bila syarat utama adalah tegangan gelombang murni.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis optimasi slot berbantuan elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju Bab 7 (Harmonisa Tegangan dan Skewing).</p>
  <h4>Kesalahan umum</h4><p>Memilih desain hanya dari nilai k_w,1 terbesar tanpa melihat lonjakan harmonisa ke-5 dan ke-7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Harmonisa Ruang, Kemiringan Slot (Skewing), dan Kemurnian Gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis sumber harmonisa tegangan pada generator sinkron, dampak sambungan bintang terhadap triplen harmonics, serta faktor skew.</p>
  <details>
  <summary><h3>A. Sumber harmonisa waktu dari bentuk fluks non-sinusoidal rotor</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan distorsi spasial kerapatan fluks celah udara ke deret Fourier tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung frekuensi komponen harmonisa ke-h dari gelombang fluks nonsinus.</p>
  <h4>Poin bahasan</h4><p>Karena simetri kutub utara-selatan (half-wave symmetry), generator sinkron hanya menghasilkan harmonisa ganjil (h = 3, 5, 7, 11, 13, ...) [S2]; frekuensi harmonisa ke-h adalah h·f [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>B(θ_e) = Σ B_h · sin(h · θ_e); f_h = h · f (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan koefisien amplitudo B_h terhadap B_1 lalu kalikan dengan rasio faktor lilitan k_w,h/k_w,1 untuk mendapatkan amplitudo tegangan harmonisa E_h.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 50 Hz memiliki komponen fluks ke-5 sebesar 12% terhadap fundamental (B_5/B_1 = 0,12). Dengan k_w,1 = 0,93 dan k_w,5 = 0,06, rasio tegangan harmonisa ke-5 (250 Hz) terhadap fundamental hanya 0,12 × (0,06 / 0,93) = 0,0077 (0,77%!). Latihan: hitung frekuensi harmonisa ke-7 pada sistem 50 Hz dan 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas harmonisa yang disuntikkan balik oleh beban non-linier penyearah.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perhitungan k_p,h dan k_d,h dari Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan tegangan keluaran memiliki kandungan harmonisa genap (ke-2, ke-4) pada rotor simetris.</p>
  </details>
  <details>
  <summary><h3>B. Penghapusan alami harmonisa kelipatan tiga (triplen) pada tegangan saluran Y</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa harmonisa ke-3, ke-9, ke-15 saling meniadakan antar-fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan keberadaan harmonisa ke-3 pada tegangan fasa vs tegangan line-to-line.</p>
  <h4>Poin bahasan</h4><p>Pada sistem 3-fasa seimbang, harmonisa ke-3 di fasa A, B, dan C bergeser 3 × 120° = 360° (sefasa!) [S1]; saat dikurangkan membentuk tegangan line-to-line V_AB = V_A − V_B, komponen ke-3 terhapus sempurna [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_LL,3 = E_ph,3 ∠0° − E_ph,3 ∠0° = 0 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah sistem memakai kawat netral yang ditanahkan: jika tidak ada jalur netral, arus harmonisa ke-3 juga tidak dapat mengalir.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator hubungan bintang (Y) memiliki tegangan fasa fundamental 230 V dan harmonisa ke-3 sebesar 23 V (10%). Tegangan saluran line-to-line fundamental adalah √3 × 230 = 398,4 V, sementara komponen harmonisa ke-3 pada line-to-line adalah tepat 0 V. Latihan: mengapa sambungan delta (Δ) tertutup dapat mengalirkan arus sirkulasi panas akibat harmonisa ke-3?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter netral resonan pada genset paralel tegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada pemilihan koneksi bintang vs delta di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyambung generator kaya harmonisa ke-3 dalam hubungan delta tanpa memeriksa arus sirkulasi internal.</p>
  </details>
  <details>
  <summary><h3>C. Harmonisa gigi slot (slot/tooth harmonics) dan cara pencegahannya</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis riak permeansi celah udara akibat bukaan alur stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung orde harmonisa alur utama berdasarkan jumlah slot per pasang kutub.</p>
  <h4>Poin bahasan</h4><p>Bukaaan slot stator memodulasi permeansi celah udara dengan frekuensi ruang 2·m·q, memunculkan pasangan harmonisa orde h_slot = 2·m·q ± 1 [S2]; harmonisa ini tidak dapat dihapus oleh faktor kisar/distribusi biasa karena nilai |k_w,h| = |k_w,1|!</p>
  <h4>Definisi &amp; notasi</h4><p>h_slot = 2 · m · q ± 1 = (2 · S / P) ± 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung orde h_slot stator terlebih dahulu; jika terlalu besar, gunakan kemiringan alur (skewing) atau belitan pecahan (fractional-slot).</p>
  <h4>Contoh &amp; latihan</h4><p>Stator 3-fasa memiliki q = 3 (S/P = 9 slot/kutub). Pasangan harmonisa slot pertama muncul pada h = 2 × 9 ± 1 = 17 dan 19 (850 Hz dan 950 Hz pada 50 Hz). Latihan: hitung orde harmonisa slot pertama untuk mesin dengan q = 2 (h = 11 dan 13).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bunyi akustik magnetostriksi akibat gaya radial harmonisa slot.</p>
  <h4>Keterkaitan</h4><p>Memotivasi langsung penerapan teknik skewing di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghapus harmonisa slot orde 17 dan 19 hanya dengan memperpendek langkah kumparan.</p>
  </details>
  <details>
  <summary><h3>D. Faktor kemiringan slot (skew factor k_sk) dan perhitungan sudut skew</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan efek memiringkan slot stator atau sepatu kutub rotor sebesar satu pitch slot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung k_sk fundamental dan membuktikan penghapusan harmonisa slot orde pertama.</p>
  <h4>Poin bahasan</h4><p>Memiringkan slot sebesar sudut listrik γ meredam setiap harmonisa ke-h sebesar faktor k_sk,h = sin(h·γ/2) / (h·γ/2) [S2]; bila γ disetel sama dengan 1 slot pitch β, harmonisa slot tertekan drastis namun proses pemasangan kumparan stator menjadi lebih sulit.</p>
  <h4>Definisi &amp; notasi</h4><p>k_sk,h = sin(h · γ / 2) / (h · γ / 2) (argumen dalam radian untuk pembagi penyebut!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan γ ke radian saat menghitung nilai penyebut (h·γ/2); pastikan nilai k_sk,1 tetap tinggi (≥ 0,98).</p>
  <h4>Contoh &amp; latihan</h4><p>Stator dengan β = 20° (0,349 rad) dimiringkan tepat 1 slot pitch (γ = 20°). Untuk fundamental h = 1: k_sk,1 = sin(10°) / (0,1745 rad) = 0,1736 / 0,1745 = 0,995 (hanya turun 0,5%!). Untuk harmonisa slot h = 18: sin(180°) = 0 (terhapus penuh!). Latihan: mengapa produsen alternator besar lebih suka memiringkan sepatu kutub rotor dibanding slot stator?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rugi arus antar-batang akibat kemiringan pada motor sangkar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tiga faktor reduksi EMF (k_p, k_d, k_sk).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan derajat ke penyebut (h·γ/2) sehingga memperoleh k_sk = 0,017 yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan distorsi harmonisa total (THD) dan batas standar jaringan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh amplitudo harmonisa ke satu metrik mutu daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung THD tegangan dari spektrum E_1, E_3, E_5, E_7.</p>
  <h4>Poin bahasan</h4><p>Definisi THD sebagai akar jumlah kuadrat seluruh komponen harmonisa dibagi nilai fundamental [S1]; batas tipikal THD tegangan saluran alternator berkualitas tinggi menurut IEC 60034-1 kurang dari 2%–5% pada beban linier.</p>
  <h4>Definisi &amp; notasi</h4><p>THD (%) = ( √(Σ_(h≥2) E_h²) / E_1 ) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiap E_h untuk tegangan line-to-line (abaikan triplen jika hubungan Y), kuadratkan, jumlahkan, akar, lalu bagi E_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Tegangan line-to-line generator memiliki E_1 = 400 V, E_5 = 6 V, E_7 = 4 V, E_11 = 2 V. Maka THD = (√(36 + 16 + 4) / 400) × 100% = (7,48 / 400) × 100% = 1,87% (sangat bersih!). Latihan: hitung ulang THD jika E_5 naik menjadi 20 V (5,12%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas harmonisa arus pelanggan IEEE 519.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori desain belitan dengan standar mutu daya PLN/IEC.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan komponen harmonisa ke-3 ke dalam perhitungan THD tegangan line-to-line hubungan bintang.</p>
  </details>
  <details>
  <summary><h3>F. Faktor penyimpangan telepon (Telephone Influence Factor / TIF)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan metrik klasik interferensi harmonisa frekuensi tinggi pada saluran komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan fokus THD (energi distorsi total) vs TIF (kepekaan frekuensi tinggi).</p>
  <h4>Poin bahasan</h4><p>Standar IEEE dan IEC menetapkan bobot pembebanan frekuensi tinggi (sekitar 500–2.500 Hz) untuk mengukur gangguan induksi suara pada kabel komunikasi di dekat saluran transmisi [S3]; peran dominan harmonisa slot dalam menaikkan TIF.</p>
  <h4>Definisi &amp; notasi</h4><p>TIF = √(Σ (w_h · V_h)²) / V_rms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel bobot w_h standar IEEE untuk memprioritaskan penekanan harmonisa slot berfrekuensi 850–1.500 Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memiliki THD sangat rendah 1,5%, namun karena didominasi harmonisa slot ke-17 (850 Hz) dan ke-19 (950 Hz) yang berbobot tinggi w_h, nilai TIF-nya bisa jauh melampaui generator ber-THD 2% yang didominasi harmonisa ke-5. Latihan: sebutkan satu cara mekanis mengurangi harmonisa slot orde 17.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tabel lengkap bobot frekuensi C-message weighting.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan kemurnian gelombang sebelum masuk ke koneksi fasa Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai THD rendah otomatis menjamin nilai TIF saluran rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Koneksi Bintang (Y) dan Segitiga (Δ) pada Stator Generator</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan perbandingan tegangan, arus, pembumian titik netral, serta alasan dominasi koneksi bintang pada alternator daya.</p>
  <details>
  <summary><h3>A. Hubungan tegangan dan arus line vs fasa pada koneksi Y dan Δ</h3></summary>
  <p><strong>Catatan:</strong> Memetakan faktor √3 secara akurat untuk daya semu tiga fasa tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonversi V_ph, I_ph menjadi V_LL, I_L serta menghitung daya semu S.</p>
  <h4>Poin bahasan</h4><p>Koneksi Y: V_LL = √3 · V_ph dan I_L = I_ph [S1]; koneksi Δ: V_LL = V_ph dan I_L = √3 · I_ph [S1]; total daya semu S = √3 · V_LL · I_L = 3 · V_ph · I_ph sama untuk kedua koneksi.</p>
  <h4>Definisi &amp; notasi</h4><p>S = √3 · V_LL · I_L (VA); kVA = S / 1.000.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi konfigurasi terminal terlebih dahulu sebelum menerapkan rumus √3 agar tidak salah baca tegangan pelat nama.</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator dengan rating fasa 230 V, 100 A memiliki S = 3 × 230 × 100 = 69 kVA. Jika dihubungkan Y, keluarannya adalah 400 V / 100 A; jika dihubungkan Δ, keluarannya 230 V / 173,2 A (daya tetap 69 kVA). Latihan: hitung tegangan fasa generator Y 11 kV (6.351 V).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koneksi 12-lead dual voltage genset 220/400 V secara wiring rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat dasar pembacaan data uji Bab 13 dan perhitungan daya Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya S sebagai 3 · V_LL · I_L alih-alih √3 · V_LL · I_L.</p>
  </details>
  <details>
  <summary><h3>B. Ketersediaan titik netral untuk pembumian dan proteksi gangguan tanah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan utama koneksi bintang pada pembangkit listrik dan genset gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan fungsi grounding resistor (NGR) pada titik netral generator Y.</p>
  <h4>Poin bahasan</h4><p>Koneksi Y menyediakan titik netral fisik tempat memasang pembumian langsung atau melalui Neutral Grounding Resistor (NGR) [S2]; membatasi arus gangguan tanah satu-fasa dan memungkinkan suplai beban 1-fasa 230 V dari sistem 400 V [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>I_gf,max = V_ph / R_NGR (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan tegangan fasa V_ph dan batas arus gangguan tanah yang diizinkan (umumnya 5–400 A pada pembangkit tegangan menengah), lalu hitung R_NGR = V_ph / I_gf,max.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator Y 11 kV (V_ph = 6.351 V) dibumikan melalui NGR untuk membatasi arus gangguan tanah maksimum 200 A. Nilai resistansi yang diperlukan adalah R_NGR = 6.351 / 200 = 31,75 Ω (dengan daya singkat 6.351 × 200 = 1,27 MW selama beberapa detik). Latihan: mengapa genset tegangan rendah gedung (400 V) biasanya menggunakan solid grounding?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koordinasi relai gangguan tanah 51G/64G secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa generator hampir selalu memakai hubungan bintang.</p>
  <h4>Kesalahan umum</h4><p>Memilih koneksi Δ untuk generator pembangkit lalu kesulitan menyediakan proteksi gangguan tanah selektif.</p>
  </details>
  <details>
  <summary><h3>C. Risiko arus sirkulasi harmonisa ke-3 pada generator hubungan delta</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi panas tambahan akibat harmonisa triplen yang terjebak dalam loop Δ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi rugi I²·R akibat arus sirkulasi internal pada belitan segitiga.</p>
  <h4>Poin bahasan</h4><p>Karena ketiga tegangan harmonisa ke-3 bersifat sefasa, pada loop Δ tertutup keduanya saling menjumlah menjadi 3·E_ph,3 yang mendorong arus sirkulasi I_circ = E_ph,3 / Z_3 [S2]; arus ini memanaskan belitan meskipun generator tanpa beban.</p>
  <h4>Definisi &amp; notasi</h4><p>I_circ = (3 · E_ph,3) / (3 · Z_ph,3) = E_ph,3 / Z_ph,3; P_loss,circ = 3 · I_circ² · R_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur atau estimasi tegangan harmonisa ke-3 fasa, hitung impedansi urutan nol/ketiga pada frekuensi 3f, lalu cek apakah I_circ aman di bawah 5% I_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator terhubung Δ memiliki E_ph,3 = 12 V, R_a = 0,2 Ω, dan reaktansi pada 150 Hz sebesar X_3 = 1,2 Ω (Z_3 = 1,217 Ω). Arus sirkulasi tanpa beban mencapai I_circ = 12 / 1,217 = 9,86 A sehingga rugi panas murni 3 × 9,86² × 0,2 = 58,3 W secara kontinu! Latihan: sebutkan mengapa arus sirkulasi ini bernilai 0 pada hubungan Y tanpa kawat netral.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyearah paralel dua generator identik.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung analisis harmonisa triplen dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan Δ pada generator tanpa memeriksa kandungan harmonisa ke-3 dan impedansi urutan nol.</p>
  </details>
  <details>
  <summary><h3>D. Keuntungan pengurangan isolasi dan lilitan pada koneksi Y tegangan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghematan tembaga dan isolasi untuk alternator pembangkit tegangan menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan jumlah lilit dan tegangan isolasi tiap fasa antara koneksi Y dan Δ.</p>
  <h4>Poin bahasan</h4><p>Untuk menghasilkan tegangan saluran V_LL sama, hubungan Y hanya membutuhkan tegangan fasa V_LL/√3 (57,7% lebih rendah dari Δ) sehingga jumlah lilitan lebih sedikit dan ketebalan isolasi slot lebih tipis [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>N_Y = N_Δ / √3 ≈ 0,577 · N_Δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih lilit dan tegangan puncak antar-fasa saat merancang alternator 6,6 kV, 11 kV, atau 20 kV.</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator 11 kV memerlukan tegangan fasa hanya 6.351 V bila terhubung Y, sedangkan bila terhubung Δ seluruh belitan harus mampu memikul 11.000 V secara langsung (butuh 1,732× lebih banyak lilitan). Latihan: hitung rasio luas penampang kawat I_Y / I_Δ untuk daya sama (√3× lebih tebal pada Y, namun jauh lebih sedikit lilitan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tegangan uji isolasi pabrik IEC 60034-1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alasan ekonomi dominasi koneksi Y di industri pembangkit.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koneksi Δ lebih hemat tembaga untuk alternator tegangan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi praktis pemilihan Y vs Δ vs 12-lead reconnectable</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat memilih skema terminal sesuai kebutuhan aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih konfigurasi terminal untuk genset komersial, PLTA, dan kapal laut.</p>
  <h4>Poin bahasan</h4><p>Hampir seluruh pembangkit utilitas dan genset gedung memakai Y [S1]; genset sewaan/ekspor sering memakai 12-lead agar dapat diubah ke Y-seri (400 V), Y-paralel (200 V), atau Δ-seri (230 V) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas daya total tetap sama kecuali faktor daya atau keterbatasan ruang terminal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan koneksi Y standar jika tidak ada syarat khusus tegangan rendah 3-fasa tanpa netral.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kapal laut memerlukan tegangan distribusi 3-fasa 440 V tanpa netral (sistem IT mengambang) namun memakai alternator 400/440 V standar terhubung Y dengan titik netral dibiarkan tidak terhubung (floating). Latihan: sebutkan dua alasan mengapa 12-lead disukai oleh pabrik pembuat genset portabel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi transformator step-up generator (GSU YNd11).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok bab perancangan belitan sebelum masuk ke reaksi jangkar di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menutup titik netral Y ke bodi kapal pada sistem IT tanpa izin desain isolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Medan Magnet Putar dan Reaksi Jangkar (Armature Reaction)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mekanisme pembentukan MMF putar oleh arus stator 3-fasa serta pengaruh faktor daya beban terhadap fluks total celah udara.</p>
  <details>
  <summary><h3>A. Pembentukan medan magnet putar oleh arus stator tiga fasa seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana tiga kumparan diam menghasilkan gelombang MMF yang berputar sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung amplitudo dan kecepatan gelombang MMF fundamental 3-fasa.</p>
  <h4>Poin bahasan</h4><p>Tiga arus seimbang terpisah 120° waktu yang mengalir di tiga fasa terpisah 120° ruang menghasilkan gelombang MMF putar beramplitudo tetap sebesar 1,5 × puncak satu fasa [S1]; kecepatan putarnya tepat sama dengan kecepatan rotor sinkron n_s [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>F_net(θ, t) = 1,5 · F_m · cos(θ_e − ω_e t); F_m = (4/π) · (N_ph · k_w / P) · √2 · I_ph.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan urutan fasa A-B-C sesuai arah putar rotor agar medan jangkar berputar sinkron bersama rotor (tidak tergelincir).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika puncak MMF fundamental satu fasa stator adalah F_m = 2.000 A·t, maka hasil penjumlahan tiga fasa seimbang adalah gelombang putar konstan sebesar 1,5 × 2.000 = 3.000 A·t yang berputar pada ω_e = 314,16 rad/s (50 Hz). Latihan: apa yang terjadi pada arah putaran MMF bila dua kabel fasa ditukar?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan deret Fourier harmonisa ruang MMF ke-5 (berputar mundur) dan ke-7 (berputar maju).</p>
  <h4>Keterkaitan</h4><p>Landasan fisik terpenting untuk memahami reaksi jangkar di subbab B–D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah amplitudo MMF tiga fasa adalah 3 · F_m alih-alih 1,5 · F_m.</p>
  </details>
  <details>
  <summary><h3>B. Reaksi jangkar pada beban resistif murni (cos φ = 1, cross-magnetizing)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pergeseran sudut spasial 90° listrik antara MMF jangkar dan fluks kutub rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan efek distorsi fluks tanpa mengurangi fluks total secara drastis pada beban resistif.</p>
  <h4>Poin bahasan</h4><p>Saat arus I_a sefasa dengan E_a, posisi puncak MMF jangkar bergeser 90° di belakang kutub rotor [S1]; sifat utamanya adalah memelintir (cross-magnetizing): memperkuat satu ujung kutub dan melemahkan ujung lainnya [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ψ = 0° (sudut antara E_a dan I_a); F_a ⊥ F_f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan vektor F_f arah sumbu kutub dan F_a tegak lurus terhadapnya; cek bahwa resultan F_r = √(F_f² + F_a²) bergeser sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator berbeban resistif murni menghasilkan F_f = 5.000 A·t dan F_a = 1.500 A·t. Resultannya bergeser sudut δ_m = arctan(1.500 / 5.000) = 16,7° sehingga tegangan terminal turun sedikit karena pengaruh pergeseran fasa dan reaktansi bocor. Latihan: sebutkan mengapa sisi tepi kutub stator yang menguat bisa sedikit mengalami saturasi.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan saturasi lokal pada sepatu kutub saat menggambar fasor awal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat membandingkan beban induktif dan kapasitif di subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa beban resistif murni tidak memberikan efek reaksi jangkar sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Reaksi jangkar pada beban induktif (lagging, demagnetizing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa beban motor induksi dan trafo menjatuhkan tegangan terminal generator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara fasor mengapa beban lagging melemahkan fluks celah udara.</p>
  <h4>Poin bahasan</h4><p>Arus tertinggal 90° terhadap E_a menempatkan MMF jangkar langsung berlawanan arah dengan fluks medan rotor (demagnetizing) [S1]; fluks resultan celah udara berkurang tajam sehingga tegangan terminal V_t jatuh drastis bila tanpa aksi AVR [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>F_net = F_f − F_a (untuk beban induktif murni cos φ = 0 lagging).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kebutuhan arus eksitasi I_f tambahan dari AVR untuk mempertahankan tegangan terminal tetap 1,0 pu pada beban lagging penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban induktif murni, F_f = 5.000 A·t dan F_a = 1.500 A·t. Fluks resultan hanya didorong oleh MMF neto 5.000 − 1.500 = 3.500 A·t (turun 30%!), sehingga EMF internal terinduksi jatuh tajam bila I_f tidak segera dinaikkan. Latihan: mengapa daya reaktif +Q (induktif) membutuhkan arus medan eksiter lebih besar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas termal arus medan maksimum (field current limiter).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan langsung alasan mengapa regulasi tegangan beban lagging bernilai positif besar di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jatuhnya tegangan beban induktif hanya disebabkan oleh hambatan tembaga stator R_a.</p>
  </details>
  <details>
  <summary><h3>D. Reaksi jangkar pada beban kapasitif (leading, magnetizing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena kenaikan tegangan terminal (efek Ferranti lokal) pada beban kapasitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan risiko kehilangan kendali eksitasi saat generator menyuplai bank kapasitor besar.</p>
  <h4>Poin bahasan</h4><p>Arus mendahului 90° terhadap E_a membuat MMF jangkar searah membantu fluks rotor (magnetizing) [S1]; fluks resultan membesar sehingga tegangan terminal V_t naik melebihi E_a [S2]; risiko self-excitation tak terkendali saat mengisi kabel panjang tanpa beban.</p>
  <h4>Definisi &amp; notasi</h4><p>F_net = F_f + F_a (untuk beban kapasitif murni cos φ = 0 leading).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi arus eksitasi I_f saat menyuplai beban leading, namun awasi batas stabilitas under-excitation (UEL) agar generator tidak lepas sinkronisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator menyuplai beban kapasitif besar dengan F_f = 5.000 A·t dan F_a = 1.500 A·t. MMF resultan melonjak menjadi 5.000 + 1.500 = 6.500 A·t (+30%), menyebabkan tegangan terminal dapat melebihi batas isolasi 1,15–1,25 pu jika AVR tidak cepat menurunkan I_f. Latihan: mengapa kabel bawah tanah panjang tanpa beban dapat memicu kenaikan tegangan genset?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kurva kemampuan batas under-excitation limiter (UEL).</p>
  <h4>Keterkaitan</h4><p>Dasar analisis regulasi tegangan negatif di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan arus medan saat tegangan naik akibat beban kapasitif.</p>
  </details>
  <details>
  <summary><h3>E. Representasi reaksi jangkar sebagai reaktansi magnetisasi (X_ar)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan efek medan magnetik putar yang kompleks menjadi parameter rangkaian ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggabungkan X_ar dan reaktansi bocor X_l menjadi reaktansi sinkron X_s.</p>
  <h4>Poin bahasan</h4><p>Karena tegangan reaksi jangkar E_ar selalu tertinggal 90° dari arus I_a, efeknya identik secara matematis dengan jatuh tegangan reaktansi induktif j·X_ar·I_a [S1]; penjumlahan X_s = X_ar + X_l menyatukan seluruh efek induktif stator [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>X_s = X_ar + X_l (Ω/fasa); X_ar biasanya menyumbang 80%–90% dari total X_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan X_s sebagai satu elemen tunggal pada model rangkaian ekuivalen fasa-tunggal untuk perhitungan beban keadaan tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah generator memiliki reaktansi bocor slot/end-winding X_l = 0,25 Ω/fasa dan reaktansi reaksi jangkar X_ar = 1,75 Ω/fasa. Total reaktansi sinkronnya adalah X_s = 0,25 + 1,75 = 2,00 Ω/fasa (87,5% berasal dari reaksi jangkar!). Latihan: mengapa reaktansi bocor tetap lebih kecil namun jauh lebih konstan terhadap saturasi dibanding X_ar?</p>
  <h4>Batas Cakupan</h4><p>Hanya tepat pada rotor silindris; rotor kutub menonjol memecahnya menjadi X_d dan X_q di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Transisi langsung menuju Bab 10 (Rangkaian Ekuivalen).</p>
  <h4>Kesalahan umum</h4><p>Menganggap X_ar adalah komponen fisik yang bisa diukur terpisah dengan ohmmeter DC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rangkaian Ekuivalen, Resistansi, dan Reaktansi Bocor Stator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model rangkaian ekuivalen fasa-tunggal generator sinkron serta membedakan parameter resistansi DC/AC dan komponen reaktansi bocor.</p>
  <details>
  <summary><h3>A. Diagram rangkaian ekuivalen fasa-tunggal generator sinkron</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan sumber tegangan internal E_a seri dengan impedansi sinkron Z_s = R_a + jX_s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan persamaan Hukum Tegangan Kirchhoff (KVL) antara E_a dan tegangan terminal V_φ.</p>
  <h4>Poin bahasan</h4><p>Model standar satu fasa terdiri dari E_a (tegangan induksi tanpa beban), R_a (resistansi efektif stator), X_l (reaktansi bocor), dan X_ar (reaksi jangkar) [S1]; hubungan tegangan fasa terhadap arus jangkar I_a [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_a = V_φ + I_a · (R_a + jX_s); Z_s = R_a + jX_s (Ω/fasa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih tegangan terminal fasa V_φ∠0° sebagai referensi sudut, tuliskan arus beban I_a∠±φ (minus untuk lagging, plus untuk leading), lalu hitung fasor E_a secara kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memiliki V_φ = 240 V∠0°, R_a = 0,2 Ω, X_s = 1,5 Ω, dan menyuplai I_a = 50 A pada cos φ = 0,8 lagging (∠−36,87°). Maka I_a·Z_s = (40 − j30)(0,2 + j1,5) = 53 + j54 V. Dengan demikian E_a = 293 + j54 = 297,9 V∠10,4°. Latihan: hitung nilai E_a jika cos φ = 1,0.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kondisi tiga fasa seimbang keadaan tunak (steady-state).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menggambar diagram fasor di Bab 11 dan menghitung VR di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan magnitudo V_φ + I_a·Z_s secara skalar alih-alih penjumlahan vektor kompleks.</p>
  </details>
  <details>
  <summary><h3>B. Resistansi jangkar DC vs resistansi efektif AC (skin dan proximity effect)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa resistansi terukur ohmmeter lebih kecil dari resistansi operasi AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung R_a,AC dengan faktor koreksi efek kulit dan koreksi suhu operasi.</p>
  <h4>Poin bahasan</h4><p>Pengukuran ohmmeter memberikan R_DC pada suhu ruang [S3]; pada frekuensi 50/60 Hz, efek kulit dan efek kedekatan antar-konduktor di slot menaikkan resistansi efektif sebesar 10%–35% (faktor k_AC) [S2]; koreksi suhu tembaga T_ref = 75 °C atau 115 °C (konstanta 234,5 °C).</p>
  <h4>Definisi &amp; notasi</h4><p>R_T2 = R_T1 · ((234,5 + T_2) / (234,5 + T_1)); R_AC = k_AC · R_DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur R_LL dengan ohmmeter 4-kawat (Kelvin), bagi 2 untuk hubungan Y, koreksi ke suhu operasi, lalu kalikan faktor k_AC (standar IEEE 115).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator Y diukur R_LL = 0,30 Ω pada 25 °C (jadi R_ph,DC = 0,15 Ω). Koreksi ke suhu operasi 75 °C memberi 0,15 × (309,5 / 259,5) = 0,179 Ω. Dengan faktor AC k_AC = 1,20, resistansi efektif menjadi R_AC = 0,215 Ω. Latihan: hitung rugi tembaga stator 3-fasa pada arus 100 A (3 × 100² × 0,215 = 6.450 W).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rugi arus pusar inti besi (core loss).</p>
  <h4>Keterkaitan</h4><p>Mengikuti panduan pengujian resmi IEEE Std 115-2019 [S3].</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai R_LL langsung sebagai R_ph tanpa membaginya dengan 2 pada belitan bintang.</p>
  </details>
  <details>
  <summary><h3>C. Komponen reaktansi bocor stator (slot, end-winding, dan diferensial)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan bagian fluks stator yang tidak melintasi celah udara menuju rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan tiga sumber fisik reaktansi bocor X_l dan sifat liniernya.</p>
  <h4>Poin bahasan</h4><p>Fluks bocor alur (slot leakage), fluks bocor ujung kumparan (end-turn leakage), dan fluks bocor harmonisa/diferensial (belt/zigzag leakage) [S2]; karena sebagian besar lintasannya melalui udara, X_l relatif konstan dan tidak mudah jenuh.</p>
  <h4>Definisi &amp; notasi</h4><p>X_l = X_slot + X_end + X_diff (biasanya 0,08–0,20 pu pada alternator industri).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan X_l sebagai nilai batas bawah reaktansi transient saat menganalisis hubung singkat awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator 11 kV, 50 MVA memiliki impedansi basis Z_base = 11² / 50 = 2,42 Ω. Jika reaktansi bocor adalah 0,14 pu, maka nilai absolutnya adalah X_l = 0,14 × 2,42 = 0,339 Ω/fasa. Latihan: hitung nilai X_ar jika total X_s = 1,40 pu (1,26 pu = 3,05 Ω).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan geometri slot untuk menghitung permeansi slot secara analitis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman X_s di Bab 9 dan uji Potier di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap reaktansi bocor X_l bernilai nol karena tidak menembus celah udara.</p>
  </details>
  <details>
  <summary><h3>D. Sistem per-unit (pu) untuk menyederhanakan analisis alternator</h3></summary>
  <p><strong>Catatan:</strong> Menormalisasi tegangan, arus, daya, dan impedansi terhadap basis pelat nama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonversi besaran ohm absolut menjadi nilai per-unit dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Kelebihan sistem per-unit: nilai khas X_s (1,0–2,0 pu), X_l (0,10–0,20 pu), dan R_a (0,005–0,03 pu) langsung mudah dibandingkan antar-mesin berbagai ukuran [S1][S3]; meniadakan kebingungan faktor √3.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_base = (V_LL,base)² / S_3φ,base (Ω); Z_pu = Z_Ω / Z_base; I_base = S_3φ,base / (√3 · V_LL,base).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan S_base = rating MVA mesin dan V_base = rating kV line-to-line mesin, hitung Z_base, lalu bagi semua resistansi/reaktansi dengan Z_base.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 20 MVA, 13,8 kV memiliki Z_base = 13,8² / 20 = 9,522 Ω dan I_base = 20.000 / (√3 × 13,8) = 836,7 A. Jika X_s terukur 14,28 Ω, maka X_s,pu = 14,28 / 9,522 = 1,50 pu. Latihan: hitung R_a dalam ohm jika R_a,pu = 0,012 pu (0,114 Ω).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi basis ketika generator terhubung ke grid dengan S_base berbeda.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara konsisten pada IEEE Std 115-2019 [S3] dan Bab 12–14.</p>
  <h4>Kesalahan umum</h4><p>Memakai tegangan fasa dengan daya 3-fasa sekaligus saat menghitung Z_base.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh nilai X_s terhadap stabilitas, regulasi tegangan, dan arus singkat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan trade-off desain antara ukuran fisik mesin, celah udara, dan nilai X_s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan arti fisis X_s kecil (celah udara lebar) vs X_s besar (celah udara sempit).</p>
  <h4>Poin bahasan</h4><p>Short-Circuit Ratio (SCR ≈ 1 / X_s,sat) menentukan kekakuan tegangan dan stabilitas generator [S3]; X_s besar memangkas arus hubung singkat tetapi memperburuk regulasi tegangan dan menurunkan margin stabilitas statis [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>SCR = 1 / X_s,sat (pu) — tipikal 0,4–0,7 untuk turbo-alternator besar dan 0,8–1,2 untuk PLTA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio SCR terhadap syarat jaringan transmisi: generator terhubung ke saluran panjang lemah membutuhkan SCR lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator A memiliki X_s,sat = 1,6 pu (SCR = 0,625) dan Generator B memiliki X_s,sat = 1,0 pu (SCR = 1,0). Arus hubung singkat kontinu pada eksitasi nominal Generator A lebih kecil (0,625 pu), namun membutuhkan koreksi AVR jauh lebih besar saat beban berubah. Latihan: mana yang lebih stabil jika terhubung ke saluran transmisi panjang tanpa kompensator?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaktansi transient (X'_d) dan subtransient (X''_d) secara dinamis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter rangkaian ekuivalen ke perilaku operasi Bab 11–14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap X_s sekecil mungkin selalu lebih baik tanpa melihat lonjakan arus gangguan hubung singkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Diagram Fasor Generator Sinkron Berbagai Faktor Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memvisualisasikan hubungan vektor tegangan terminal V_φ, arus I_a, jatuh tegangan impedansi, dan EMF internal E_a pada berbagai faktor daya.</p>
  <details>
  <summary><h3>A. Diagram fasor beban resistif murni (cos φ = 1,0)</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan posisi siku-siku antara jatuh tegangan jX_s·I_a dan V_φ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar diagram fasor unity power factor dan menghitung sudut daya δ.</p>
  <h4>Poin bahasan</h4><p>Pada cos φ = 1,0, arus I_a sefasa dengan V_φ sehingga E_a sedikit lebih besar dari V_φ [S1]; komponen jX_s·I_a berdiri tegak lurus terhadap V_φ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_a = √((V_φ + I_a R_a)² + (I_a X_s)²); tan δ = (I_a X_s) / (V_φ + I_a R_a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan V_φ pada sumbu horizontal 0°, tarik I_a·R_a searah, tarik jI_a·X_s ke atas 90°, lalu hubungkan titik asal ke ujung vektor sebagai E_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memiliki V_φ = 400 V, R_a = 0,2 Ω, X_s = 2,0 Ω, I_a = 50 A (cos φ = 1). Maka V_φ + I_aR_a = 410 V dan I_aX_s = 100 V, sehingga E_a = √(410² + 100²) = 422,0 V dan δ = arctan(100/410) = 13,7°. Latihan: hitung E_a jika R_a diabaikan (√(400² + 100²) = 412,3 V).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk mesin rotor silindris simetris.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbandingan fasor beban lagging dan leading di subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap E_a = V_φ saat generator melayani beban resistif penuh.</p>
  </details>
  <details>
  <summary><h3>B. Diagram fasor beban induktif (lagging power factor)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa magnitudo E_a jauh melampaui V_φ pada beban motor dan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung besar E_a dan sudut beban δ secara trigonometri maupun kompleks.</p>
  <h4>Poin bahasan</h4><p>Saat arus tertinggal sudut φ dari V_φ, vektor jX_s·I_a mengarah hampir searah dengan V_φ sehingga |E_a| membesar signifikan [S1]; batas kebutuhan arus medan untuk menjaga V_φ konstan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_a = √((V_φ cos φ + I_a R_a)² + (V_φ sin φ + I_a X_s)²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Proyeksikan seluruh vektor terhadap sumbu arah arus I_a (atau pakai V_φ∠0° dalam bentuk bilangan kompleks).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator dengan V_φ = 400 V, R_a = 0,2 Ω, X_s = 2,0 Ω, I_a = 50 A pada cos φ = 0,8 lagging (sin φ = 0,6). Maka (320 + 10)² + (240 + 100)² = 330² + 340² = 224.500 → E_a = 473,8 V (jauh lebih besar dari 422 V saat resistif!). Latihan: hitung sudut fasa δ antara E_a dan V_φ.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan efek saturasi reaktansi X_s.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan regulasi tegangan positif tinggi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Salah memberikan tanda negatif pada suku V_φ sin φ saat menghitung beban lagging.</p>
  </details>
  <details>
  <summary><h3>C. Diagram fasor beban kapasitif (leading power factor)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kondisi ketika magnitudo E_a lebih kecil daripada tegangan terminal V_φ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan titik transisi ketika E_a = V_φ pada faktor daya leading.</p>
  <h4>Poin bahasan</h4><p>Pada beban leading, arus mendahului V_φ sebesar sudut φ sehingga vektor jX_s·I_a condong berlawanan arah V_φ dan memperkecil |E_a| [S1]; peringatan bahaya stabilitas bila E_a menjadi terlalu kecil [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_a = √((V_φ cos φ + I_a R_a)² + (V_φ sin φ − I_a X_s)²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tanda minus pada suku X_s·I_a relatif terhadap proyeksi reaktif V_φ sin φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan parameter sama (V_φ = 400 V, R_a = 0,2 Ω, X_s = 2,0 Ω, I_a = 50 A) namun pada cos φ = 0,8 leading: (320 + 10)² + (240 − 100)² = 330² + 140² = 128.500 → E_a = 358,5 V (lebih kecil dari V_φ!). Latihan: hitung apakah tegangan terminal akan melonjak naik bila beban kapasitif tersebut dilepas tiba-tiba (ya, turun ke 358,5 V!).</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis resonansi harmonisa kapasitor terhadap X_s.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan efek reaksi jangkar magnetizing Bab 9 secara geometris.</p>
  <h4>Kesalahan umum</h4><p>Menganggap |E_a| tidak pernah boleh lebih kecil dari tegangan terminal V_φ.</p>
  </details>
  <details>
  <summary><h3>D. Konsep sudut daya/beban (δ) sebagai indikator stabilitas statis</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan arti fisis sudut pergeseran antara kutub rotor dan medan resultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan batas stabilitas statis teoritis δ = 90° pada rotor silindris.</p>
  <h4>Poin bahasan</h4><p>Sudut δ antara E_a dan V_φ secara fisik merepresentasikan sudut torsi pegas magnetik antara rotor dan fluks celah udara [S1]; saat daya aktif naik, δ melebar; di atas 90° generator kehilangan sinkronisasi (pull-out) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P = (3 · V_φ · E_a / X_s) · sin δ (W, dengan R_a diabaikan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertahankan sudut beban operasi normal di kisaran 20°–35° agar tersedia margin stabilitas dinamis cukup saat terjadi gangguan jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memiliki V_φ = 6.350 V, E_a = 8.000 V, dan X_s = 5 Ω/fasa. Daya aktif maksimum teoritis pada δ = 90° adalah (3 × 6.350 × 8.000) / 5 = 30,48 MW. Jika beroperasi normal pada 12 MW, maka sin δ = 12 / 30,48 = 0,394 → δ = 23,2° (margin sangat aman). Latihan: hitung daya pada δ = 45°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kriteria luas sama (equal-area criterion) untuk stabilitas transien gangguan.</p>
  <h4>Keterkaitan</h4><p>Dasar analisis aliran daya Bab 14 dan sinkronisasi paralel Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan input torsi turbin tanpa batas saat eksitasi lemah hingga δ melewati 90°.</p>
  </details>
  <details>
  <summary><h3>E. Metode perbandingan dua fasor untuk verifikasi arah aliran daya aktif/reaktif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mode generator (mengirim daya) vs mode motor sinkron (menyerap daya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu langsung menentukan mode operasi mesin dari tanda sudut δ dan perbandingan |E_a| cos δ vs V_φ.</p>
  <h4>Poin bahasan</h4><p>Jika E_a mendahului V_φ (δ > 0): mesin bekerja sebagai generator yang mengirim daya aktif +P [S1]; jika E_a tertinggal (δ < 0): menyerap daya aktif (motor sinkron); jika E_a cos δ lebih besar dari V_φ: mengirim daya reaktif +Q (over-excited) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P > 0 bila δ > 0; Q > 0 (export lagging VAR) bila E_a · cos δ > V_φ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa posisi relatif ujung vektor E_a terhadap garis proyeksi V_φ untuk mengetahui empat kuadran P-Q sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin sinkron terhubung ke grid 1,0 pu. Bila E_a = 1,25∠+25°, maka E_a cos 25° = 1,133 > 1,0 sehingga mesin bertindak sebagai generator over-excited (+P, +Q). Bila E_a = 0,85∠+25°, maka E_a cos 25° = 0,770 < 1,0 sehingga bertindak sebagai generator under-excited (+P, −Q). Latihan: tentukan mode jika E_a = 1,15∠−15° (motor sinkron over-excited).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi daya balik (reverse power relay 32).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jalan menuju Bab 14 (Daya Kompleks dan Kurva Kapabilitas).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya nilai |E_a| > V_φ (tanpa faktor cos δ) yang menentukan apakah generator mengekspor +Q.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Teori Dua Reaksi untuk Rotor Kutub Menonjol (Salient-Pole)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas model generator untuk mesin berkecepatan rendah (PLTA/diesel) di mana celah udara tidak seragam antara sumbu langsung (d) dan sumbu kuadratur (q).</p>
  <details>
  <summary><h3>A. Ketidaksamaan reluktansi sumbu langsung (d-axis) dan sumbu kuadratur (q-axis)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan fisik pemisahan reaktansi sinkron menjadi X_d dan X_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan magnitudo relatif X_d terhadap X_q pada rotor salient-pole vs silindris.</p>
  <h4>Poin bahasan</h4><p>Sepanjang sumbu-d (sejajar inti kutub rotor) celah udara sempit sehingga reluktansi kecil dan reaktansi X_d besar [S1]; sepanjang sumbu-q (ruang antar-kutub) celah udara sangat lebar sehingga X_q jauh lebih kecil (biasanya 0,6–0,7 × X_d) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>X_d > X_q (salient-pole); X_d ≈ X_q (rotor silindris).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan teori dua reaksi Blondel whenever rasio X_q / X_d kurang dari 0,85.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator air PLTA memiliki X_d = 1,05 pu dan X_q = 0,65 pu (rasio 0,62). Sebaliknya, generator turbo uap 2-kutub memiliki X_d = 1,80 pu dan X_q = 1,75 pu (cukup dimodelkan satu nilai X_s). Latihan: sebutkan mengapa posisi sumbu-q selalu 90° listrik mendahului atau mengikuti sumbu-d sesuai konvensi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas parameter transien/subtransien X'_d dan X''_d (dibahas singkat di Bab 19).</p>
  <h4>Keterkaitan</h4><p>Pembaruan model rangkaian ekuivalen Bab 10 untuk PLTA dan genset kecepatan rendah.</p>
  <h4>Kesalahan umum</h4><p>Memakai model rotor silindris tunggal X_s untuk generator air kutub menonjol yang membutuhkan torsi reluktansi akurat.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi arus jangkar menjadi komponen I_d dan I_q</h3></summary>
  <p><strong>Catatan:</strong> Memproyeksikan fasor arus jangkar I_a ke sumbu kutub d dan sumbu antar-kutub q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung magnitudo I_d dan I_q dari sudut internal ψ = δ + φ.</p>
  <h4>Poin bahasan</h4><p>Komponen I_q sefasa dengan sumbu E_a dan menghasilkan daya aktif/cross-magnetizing [S1]; komponen I_d tertinggal 90° dari E_a dan bersifat demagnetizing (jika positif) [S2]; sudut internal ψ = δ + φ (untuk beban lagging).</p>
  <h4>Definisi &amp; notasi</h4><p>I_d = I_a · sin ψ; I_q = I_a · cos ψ; ψ = δ + φ (lagging).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cari sudut beban δ terlebih dahulu (tan δ = (I_a X_q cos φ − I_a R_a sin φ) / (V_φ + I_a R_a cos φ + I_a X_q sin φ)). Langkah 2: hitung ψ = δ + φ. Langkah 3: hitung I_d dan I_q.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator salient-pole menyuplai I_a = 1,0 pu pada cos φ = 0,8 lagging (φ = 36,87°), R_a ≈ 0, X_q = 0,60 pu, V_φ = 1,0 pu. Maka tan δ = (0,60 × 0,8) / (1,0 + 0,60 × 0,6) = 0,48 / 1,36 = 0,353 → δ = 19,4°. Jadi ψ = 19,4° + 36,9° = 56,3°, sehingga I_d = sin 56,3° = 0,832 pu dan I_q = cos 56,3° = 0,555 pu. Latihan: cek bahwa √(I_d² + I_q²) = 1,0 pu.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kondisi tunak simetris.</p>
  <h4>Keterkaitan</h4><p>Langkah wajib sebelum menghitung E_a di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut faktor daya φ langsung sebagai pengganti ψ = δ + φ saat memecah I_d dan I_q.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan EMF internal E_a pada mesin kutub menonjol</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan proyeksi tegangan terminal dan jatuh tegangan sumbu-d serta sumbu-q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung E_a secara akurat untuk generator air dengan X_d dan X_q berbeda.</p>
  <h4>Poin bahasan</h4><p>Persamaan dasar dua reaksi: E_a = V_φ cos δ + I_d X_d + I_q R_a [S1][S2]; pengaruh besarnya I_d X_d terhadap kebutuhan eksitasi pada beban lagging.</p>
  <h4>Definisi &amp; notasi</h4><p>E_a = V_φ · cos δ + I_d · X_d + I_q · R_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung δ dari X_q terlebih dahulu (karena ujung E_a berada pada garis fasor E_q = V_φ + I_a(R_a + jX_q)), baru tambahkan suku I_d·(X_d − X_q) untuk mendapatkan E_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh subbab B (V_φ = 1,0 pu, δ = 19,4°, I_d = 0,832 pu, R_a = 0) dengan X_d = 1,00 pu. Maka E_a = 1,0 × cos(19,4°) + 0,832 × 1,00 = 0,943 + 0,832 = 1,775 pu. Latihan: bandingkan hasil tersebut dengan perhitungan cepat menggunakan X_d saja sebagai X_s.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kejenuhan sumbu-q yang biasanya jauh lebih kecil dari sumbu-d.</p>
  <h4>Keterkaitan</h4><p>Mengikuti standar perhitungan IEEE Std 115-2019 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung sudut beban δ memakai X_d alih-alih X_q.</p>
  </details>
  <details>
  <summary><h3>D. Daya reluktansi dan kurva daya-sudut P(δ) rotor kutub menonjol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tambahan suku harmonisa kedua sin(2δ) akibat perbedaan X_d dan X_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya elektromagnetik total dan torsi reluktansi generator salient-pole.</p>
  <h4>Poin bahasan</h4><p>Persamaan daya terdiri dari dua suku: daya eksitasi (proporsional sin δ) dan daya reluktansi (proporsional sin 2δ) [S1]; daya reluktansi tetap ada bahkan bila eksitasi medan nol (E_a = 0) [S2]; puncak daya maksimum bergeser ke sudut δ kurang dari 90°.</p>
  <h4>Definisi &amp; notasi</h4><p>P = (3·V_φ·E_a / X_d)·sin δ + (3·V_φ² / 2)·((1/X_q) − (1/X_d))·sin(2δ) (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kedua suku secara terpisah lalu jumlahkan untuk melihat pergeseran sudut pull-out menuju 65°–80°.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator salient-pole (pu) memiliki V_φ = 1,0, E_a = 1,4, X_d = 1,0, X_q = 0,6. Pada δ = 45°: suku eksitasi = 1,4 × 0,707 = 0,990 pu; suku reluktansi = 0,5 × (1,667 − 1,0) × sin(90°) = 0,333 pu. Total P = 1,323 pu (naik 33,6% berkat kutub menonjol!). Latihan: berapa daya reluktansi saat δ = 0° atau 90°?</p>
  <h4>Batas Cakupan</h4><p>Berlaku dengan asumsi R_a diabaikan.</p>
  <h4>Keterkaitan</h4><p>Memperluas persamaan daya rotor silindris Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sudut puncak stabilitas salient-pole tepat di 90° padahal sebenarnya terjadi di bawah 90°.</p>
  </details>
  <details>
  <summary><h3>E. Metode slip test IEEE Std 115 untuk mengukur X_d dan X_q</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan prosedur uji laboratorium dengan memutar rotor sedikit berbeda dari kecepatan sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung X_d dan X_q dari rasio tegangan-arus maksimum dan minimum.</p>
  <h4>Poin bahasan</h4><p>Stator dicatu tegangan 3-fasa rendah sementara rotor diputar tanpa eksitasi pada slip sangat kecil (kurang dari 1%) [S3]; saat sumbu-d sejajar MMF stator, arus minimum dan tegangan maksimum (X_d = V_max / I_min); saat sumbu-q sejajar, arus maksimum (X_q = V_min / I_max).</p>
  <h4>Definisi &amp; notasi</h4><p>X_d ≈ V_max / I_min; X_q ≈ V_min / I_max (dalam kondisi tak jenuh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrapolasi hasil pengukuran pada beberapa nilai slip rendah menuju slip mendekati nol agar arus induksi belitan damper tidak mengacaukan angka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada slip test 3-fasa hubungan Y, terukur V_LL,max = 220 V (V_φ = 127 V) saat I_min = 12 A, dan V_LL,min = 200 V (V_φ = 115,5 V) saat I_max = 18 A. Maka X_d = 127 / 12 = 10,58 Ω dan X_q = 115,5 / 18 = 6,42 Ω (rasio X_q/X_d = 0,61). Latihan: mengapa slip tidak boleh terlalu besar saat pengujian?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian dynamic standstill frequency response (SSFR).</p>
  <h4>Keterkaitan</h4><p>Mengikuti panduan eksperimental resmi IEEE Std 115-2019 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mencatat rasio V_max / I_max yang mencampur nilai sumbu-d dan sumbu-q.</p>
  </details>
  <details>
  <summary><h3>F. Dampak belitan peredam (damper/amortisseur winding) pada kutub rotor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran batang tembaga hubung singkat di sepatu kutub salient-pole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan fungsi damper dalam meredam osilasi hunting dan arus urutan negatif.</p>
  <h4>Poin bahasan</h4><p>Ketika kecepatan rotor berayun di sekitar n_s (hunting), fluks celah udara menginduksi arus di batang damper yang menghasilkan torsi peredam ke arah sinkron [S2]; meredam medan putar mundur akibat beban tak seimbang [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_damp ∝ (ω_s − ω_r) (bekerja otomatis seperti torsi motor induksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pemasangan damper bar pada generator diesel yang menerima torsi denyut (pulsating torque) dari pembakaran silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator diesel 4-silinder mengalami fluktuasi torsi periodik pada 2× frekuensi putar. Belitan damper di permukaan sepatu kutub menyerap energi osilasi tersebut sehingga deviasi sudut daya tetap di bawah ±2° listrik. Latihan: sebutkan mengapa motor sinkron juga memanfaatkan damper bar untuk proses start asinkron.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan konstanta waktu subtransien T''_d0.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pembahasan gangguan asimetris dan osilasi di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap belitan damper ikut menghantarkan arus saat generator beroperasi sinkron murni tanpa gangguan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengujian Karakteristik: OCC, SCC, dan Metode Potier (IEEE Std 115)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan prosedur pengujian standar untuk memperoleh reaktansi sinkron jenuh, tidak jenuh, serta pemisahan reaktansi bocor dari reaksi jangkar.</p>
  <details>
  <summary><h3>A. Pengujian karakteristik rangkaian terbuka (Open-Circuit Test / OCC)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tegangan terminal tanpa beban terhadap variasi arus medan pada kecepatan nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan uji OCC dan memetakan kurva saturasi celah udara.</p>
  <h4>Poin bahasan</h4><p>Generator diputar tepat pada n_s nominal dengan terminal terbuka; arus medan I_f dinaikkan bertahap dari 0 hingga ~120%–130% V_n sambil mencatat V_OC [S1][S3]; titik 0 menunjukkan tegangan residu kecil akibat magnetisasi sisa rotor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva OCC: plot V_LL,OC vs I_f pada kecepatan konstan n = n_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengukuran naik saja (hindari naik-turun) agar loop histeresis tidak mengacaukan bentuk kurva.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan konstan 1.500 rpm, terukur V_OC = 400 V pada I_f = 4,0 A (garis celah udara memperkirakan 460 V pada 4,0 A). Setelah arus dinaikkan ke 5,2 A, V_OC hanya mencapai 448 V (112% rating) akibat saturasi inti besi. Latihan: mengapa kecepatan poros wajib dijaga konstan tepat 1.500 rpm selama uji OCC?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pencatatan otomatis dengan perekam data digital.</p>
  <h4>Keterkaitan</h4><p>Langkah pertama dari penentuan impedansi sinkron Z_s di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur titik pengukuran saat I_f dinaikkan dan diturunkan sehingga muncul kurva ganda.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian karakteristik hubung singkat (Short-Circuit Test / SCC)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur arus hubung singkat tiga fasa tunak terhadap arus medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan uji SCC secara aman tanpa membahayakan belitan stator.</p>
  <h4>Poin bahasan</h4><p>Ketiga terminal stator dihubung singkat melalui amperemeter presisi saat I_f = 0, lalu I_f dinaikkan pelan hingga I_SC mencapai 100%–125% I_n [S1][S3]; karena tegangan internal kecil dan fluks celah udara rendah, kurva SCC berbentuk garis lurus sempurna (tak jenuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva SCC: plot I_SC vs I_f pada kecepatan nominal n_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan sekali-kali memutus hubung singkat atau menaikkan I_f terlalu cepat saat uji SCC; jaga arus tidak melebihi batas termal 125% I_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji SCC generator 400 V, 100 A menunjukkan hubungan linier I_SC = 100 A dicapai tepat pada I_f = 2,5 A. Karena faktor daya hubung singkat mendekati 0 lagging (demagnetizing penuh), inti besi berada jauh di bawah titik lutut saturasi. Latihan: berapa perkiraan I_SC jika I_f diturunkan menjadi 1,25 A (50 A)?</p>
  <h4>Batas Cakupan</h4><p>Bukan uji hubung singkat mendadak (sudden short-circuit) untuk mengecek kekuatan mekanis.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung uji OCC dalam menentukan X_s dan SCR.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai arus medan penuh I_f,n pada terminal terhubung singkat yang berisiko memanaskan belitan.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan impedansi sinkron X_s (tak jenuh vs jenuh) dan rasio SCR</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kurva OCC dan SCC untuk memperoleh nilai reaktansi sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung X_s,unsat, X_s,sat, dan SCR dari grafik OCC/SCC.</p>
  <h4>Poin bahasan</h4><p>Pada suatu arus medan I_f tertentu, Z_s = V_φ,OC / I_SC [S1]; nilai X_s,unsat diperoleh dari garis celah udara (air-gap line); nilai X_s,sat diperoleh dari rasio tegangan nominal terhadap I_SC pada arus medan yang menghasilkan V_OC = V_n [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Z_s = V_φ,OC / I_SC (Ω); X_s = √(Z_s² − R_a²); SCR = I_f(V_n pada OCC) / I_f(I_n pada SCC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan X_s,sat untuk estimasi keadaan tunak di sekitar tegangan nominal, dan catat perbedaannya terhadap nilai air-gap line.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data sebelumnya: pada I_f = 4,0 A, V_φ,OC = 400 / √3 = 230,9 V dan I_SC = 100 × (4,0 / 2,5) = 160 A. Maka Z_s,sat = 230,9 / 160 = 1,443 Ω/fasa. Nilai SCR = I_f(V_n) / I_f(I_n) = 4,0 / 2,5 = 1,60 (generator cukup kaku). Latihan: hitung Z_s,unsat jika garis celah udara memberi V_φ = 265,6 V pada I_f = 4,0 A (1,66 Ω).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian urutan negatif dan urutan nol.</p>
  <h4>Keterkaitan</h4><p>Nilai parameter input langsung untuk Bab 11 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai tegangan line-to-line langsung tanpa membaginya dengan √3 saat menghitung Z_s generator bintang.</p>
  </details>
  <details>
  <summary><h3>D. Uji faktor daya nol (ZPF) dan konstruksi segitiga Potier</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan reaktansi bocor stator (reaktansi Potier X_p) dari reaksi jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambarkan konstruksi segitiga Potier guna mengekstrak X_p dan F_a.</p>
  <h4>Poin bahasan</h4><p>Dengan beban induktif murni (cos φ ≈ 0 lagging) dan arus nominal I_n, ukur V_t terhadap I_f untuk membentuk kurva ZPF [S2][S3]; segitiga Potier yang digeser paralel dengan garis celah udara memisahkan jatuh tegangan bocor I_a·X_p (vertikal) dari MMF reaksi jangkar (horizontal) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi vertikal segitiga = I_a · X_p (V); sisi horizontal = I_f,ar (A); X_p ≈ X_l.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan satu titik ZPF pada tegangan tinggi jenuh (≥ 1,0 pu), tarik garis sejajar air-gap line hingga memotong OCC, lalu bentuk segitiga siku-siku.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari konstruksi segitiga Potier pada arus nominal I_a = 100 A, didapat sisi vertikal I_a·X_p = 25 V dan sisi horizontal I_f,ar = 1,8 A. Maka reaktansi Potier (pendekatan bocor stator) adalah X_p = 25 / 100 = 0,25 Ω/fasa. Latihan: mengapa uji ZPF membutuhkan arus induktif hampir murni (cos φ kurang dari 0,2)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan koreksi metode ASA (American Standards Association) modern.</p>
  <h4>Keterkaitan</h4><p>Memberikan nilai akurasi tinggi untuk prediksi arus medan beban penuh dibanding metode EMF sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sisi vertikal segitiga Potier sama dengan seluruh reaktansi sinkron X_s.</p>
  </details>
  <details>
  <summary><h3>E. Sumber ketidakpastian pengukuran dan koreksi suhu pada uji pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil uji lapangan dapat dibandingkan secara adil dengan spesifikasi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan koreksi kecepatan dan suhu agar data OCC/SCC konsisten.</p>
  <h4>Poin bahasan</h4><p>Kesalahan 1% pada pengukuran putaran n_s langsung menimbulkan kesalahan 1% pada V_OC [S3]; deviasi frekuensi harus dijaga dalam ±0,2% selama pembacaan; koreksi suhu R_a wajib mengikuti IEEE Std 115-2019.</p>
  <h4>Definisi &amp; notasi</h4><p>V_corr = V_meas · (n_s / n_meas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi tachometer optik/stroboskop, gunakan alat ukur True-RMS kelas 0,2%, dan rekam suhu belitan stator tepat sebelum dan sesudah tiap sesi uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Selama uji OCC, kecepatan turun sebentar ke 1.485 rpm (−1%) saat pembacaan menunjukkan V_OC = 396 V. Setelah dikoreksi ke kecepatan sinkron 1.500 rpm, tegangan sebenarnya adalah 396 × (1.500 / 1.485) = 400 V persis. Latihan: mengapa kesalahan alat ukur arus medan kecil ikut menggeser seluruh perhitungan SCR?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis ketidakpastian statistik GUM ISO/IEC.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan parameterisasi mesin sebelum masuk ke analisis daya Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan nilai resistansi jangkar saat generator dingin 25 °C langsung dengan nilai rugi efisiensi panas 75 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Regulasi Tegangan, Neraca Daya, dan Efisiensi Generator</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung persentase perubahan tegangan tanpa beban ke beban penuh (VR), aliran daya mekanis-ke-listrik, dan kurva efisiensi generator.</p>
  <details>
  <summary><h3>A. Definisi dan perhitungan regulasi tegangan (Voltage Regulation / VR)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur stabilitas tegangan terminal generator saat beban penuh dilepas mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung VR untuk beban lagging, resistif, dan leading.</p>
  <h4>Poin bahasan</h4><p>VR dinyatakan dalam persentase kenaikan tegangan dari beban penuh V_fl menuju tanpa beban E_a pada arus eksitasi dan kecepatan tetap [S1]; beban lagging menghasilkan VR positif besar, beban resistif positif kecil, beban leading dapat bernilai negatif [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>VR (%) = ((|E_a| − V_fl) / V_fl) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_a untuk kondisi arus beban penuh dan faktor daya target dengan diagram fasor (Bab 11), lalu substitusi ke rumus VR.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan hasil Bab 11 (V_φ = 400 V): pada beban resistif E_a = 422 V → VR = +5,5%; pada beban 0,8 lagging E_a = 473,8 V → VR = +18,5%; pada beban 0,8 leading E_a = 358,5 V → VR = −10,4%. Latihan: tafsirkan arti fisik nilai VR = −10,4% saat sakelar beban kapasitif dibuka tiba-tiba.</p>
  <h4>Batas Cakupan</h4><p>Nilai VR dihitung tanpa intervensi AVR otomatis (eksitasi konstan).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan langsung mengapa AVR wajib ada pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menukar penyebut V_fl dengan |E_a| saat menghitung persentase VR.</p>
  </details>
  <details>
  <summary><h3>B. Aliran daya aktif, reaktif, dan torsi elektromagnetik lawan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan konversi energi dari poros turbin menjadi daya listrik tiga fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung torsi poros penggerak mula yang dibutuhkan pada beban penuh.</p>
  <h4>Poin bahasan</h4><p>Daya mekanis input P_in = T_app · ω_m berkurang oleh rugi gesek/angin (P_fw) dan rugi inti (P_core) menjadi daya celah udara P_conv = T_ind · ω_m [S1]; dikurangi rugi tembaga stator (P_Cu) menghasilkan daya output P_out = √3 · V_LL · I_L · cos φ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_out = √3 · V_LL · I_L · cos φ; Q_out = √3 · V_LL · I_L · sin φ; T_ind = P_conv / ω_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun diagram neraca daya berurutan dari input turbin menuju terminal keluar generator.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator menyuplai beban 800 kW pada cos φ = 0,8 lagging (1.000 kVA, 600 kVAR) pada kecepatan 1.500 rpm (157,1 rad/s). Dengan rugi tembaga stator 16 kW, daya terkonversi adalah 816 kW sehingga torsi induksi lawan dari beban adalah 816.000 / 157,1 = 5.194 N·m. Latihan: bila rugi inti dan mekanis 20 kW, berapa daya input minimum dari turbin (836 kW)?</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rugi beban liar (stray load loss) yang umumnya 0,5%–1% P_out.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan efisiensi di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap turbin hanya perlu menyediakan torsi untuk P_out saja tanpa mengompensasi rugi inti, mekanis, dan tembaga.</p>
  </details>
  <details>
  <summary><h3>C. Rincian rugi daya dan perhitungan efisiensi pada beban parsial</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan rugi tetap (konstan) dan rugi variabel (kuadratik terhadap arus).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung efisiensi generator pada 100%, 75%, dan 50% beban nominal.</p>
  <h4>Poin bahasan</h4><p>Rugi tetap: rugi gesek-angin (P_fw) dan rugi inti besi (P_core pada tegangan/frekuensi tetap) [S1]; rugi variabel: rugi tembaga stator (3·I_a²·R_a) dan rugi eksitasi rotor (I_f²·R_f) [S3]; efisiensi maksimum tercapai saat rugi variabel ≈ rugi tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>η(x) = (x · P_out,n) / (x · P_out,n + P_const + x² · P_Cu,n) × 100% (x = fraksi beban).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rugi tetap dan rugi tembaga beban penuh secara terpisah, lalu evaluasi efisiensi pada x = 0,25, 0,50, 0,75, dan 1,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 500 kW memiliki rugi tetap P_const = 10 kW dan rugi variabel beban penuh P_var,n = 15 kW (efisiensi 100% = 500/525 = 95,24%). Pada beban 50% (x = 0,5): P_out = 250 kW, P_var = 0,25 × 15 = 3,75 kW, sehingga η = 250 / (250 + 10 + 3,75) = 94,79%. Latihan: pada fraksi beban berapakah efisiensi maksimum terjadi (x = √(10/15) = 81,6%)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan metode kalorimetrik untuk mengukur rugi pembangkit besar berpendingin hidrogen.</p>
  <h4>Keterkaitan</h4><p>Berlaku untuk analisis ekonomis operasi PLTD/PLTA.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan seluruh rugi daya (termasuk rugi gesek dan inti) dengan kuadrat fraksi beban x².</p>
  </details>
  <details>
  <summary><h3>D. Kurva kapabilitas generator (P-Q capability curve)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan area aman operasi daya aktif dan reaktif berdasarkan batas termal mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali tiga batas utama pada kurva kapabilitas: stator, rotor, dan stabilitas.</p>
  <h4>Poin bahasan</h4><p>Batas kanan (stator heating limit): busur lingkaran berpusat di titik asal jari-jari S_rated = V_t·I_a,max [S1]; batas atas (rotor field heating limit): busur lingkaran berpusat di (0, −V_t²/X_s) [S2]; batas bawah (under-excitation/stability limit): menjaga margin sudut beban δ.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_offset = −(3 · V_φ²) / X_s (pusat lingkaran batas arus medan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan titik operasi (P, Q) yang diminta jaringan selalu berada di dalam irisan ketiga kurva batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 10 MVA (cos φ nominal 0,8 → 8 MW, +6 MVAR) memiliki X_s = 1,0 pu. Meskipun turbin mampu menghasilkan 9 MW, pada beban tersebut daya reaktif maksimum yang diizinkan batas stator hanyalah √(10² − 9²) = 4,36 MVAR agar arus stator tidak melampaui rating. Latihan: sebutkan batas mana yang dilanggar bila operator memaksa generator menyerap terlalu banyak daya reaktif (−Q).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas termal ujung inti stator (core-end heating limit).</p>
  <h4>Keterkaitan</h4><p>Jembatan penting menuju kendali eksitasi AVR di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira generator 10 MVA selalu aman bekerja di 10 MW sambil mengekspor +6 MVAR sekaligus.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh faktor daya beban terhadap kapasitas aktif (MW) yang bisa dijual</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa beban lagging ekstrem membatasi pemanfaatan penuh turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung selisih daya aktif tersedia saat faktor daya turun dari 0,85 ke 0,70.</p>
  <h4>Poin bahasan</h4><p>Kapasitas pemanasan stator dibatasi oleh MVA (bukan MW) [S1]; ketika beban memiliki faktor daya rendah (0,7 lagging), arus reaktif menghabiskan ruang termal belitan stator dan memaksa eksitasi rotor naik tajam [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_max = S_rated · cos φ (bila dibatasi arus stator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi manfaat pemasangan bank kapasitor di sisi pelanggan untuk menjaga cos φ ≥ 0,85–0,90.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 1.000 kVA berating cos φ = 0,8 menghasilkan 800 kW. Bila beban pabrik turun faktor dayanya ke 0,6 lagging, kapasitas daya aktif maksimum tanpa melebihi arus stator nominal anjlok menjadi 600 kW (hilang potensi 200 kW!). Latihan: hitung kenaikan daya aktif bila faktor daya diperbaiki menjadi 0,9 lagging.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema denda kVARh utilitas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman teknis dan operasional daya kompleks.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya nyata MW generator tidak dipengaruhi oleh besarnya kebutuhan VAR beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengaturan Tegangan Otomatis (AVR) dan Sistem Eksitasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara kerja umpan balik AVR dalam menjaga tegangan terminal konstan serta menjaga batas aman eksitasi rotor.</p>
  <details>
  <summary><h3>A. Prinsip kerja loop tertutup Automatic Voltage Regulator (AVR)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana sinyal kesalahan tegangan mengatur arus medan eksiter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menelusuri diagram blok sensor PT → komparator → penguat AVR → eksiter → generator.</p>
  <h4>Poin bahasan</h4><p>Sensor potential transformer (PT) membaca tegangan terminal V_t, membandingkannya dengan setpoint V_ref, lalu mengubah duty cycle PWM/sudut SCR eksiter untuk menyesuaikan arus medan I_f [S1][S2]; menghilangkan efek VR beban lagging secara otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>e_V = V_ref − V_t; ΔI_f = f(K_p · e_V + K_i · ∫ e_V dt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga loop tegangan tetap stabil dengan konstanta waktu respons AVR jauh lebih kecil dibanding konstanta waktu medan rotor T'_d0.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat motor besar dinyalakan, V_t turun mendadak 10% (360 V dari target 400 V). AVR mendeteksi error +40 V, meningkatkan tegangan eksiter menuju ceiling voltage sehingga arus medan I_f naik cepat dan memulihkan tegangan ke 400 V dalam waktu di bawah 0,3 detik. Latihan: sebutkan dampak bila penguatan K_p AVR disetel terlalu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan Power System Stabilizer (PSS) untuk osilasi antar-area.</p>
  <h4>Keterkaitan</h4><p>Solusi otomatis atas permasalahan VR Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran AVR langsung ke sisi AC jala-jala tanpa melalui kumparan medan eksiter.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi pembatas eksitasi: OEL, UEL, dan V/Hz limiter</h3></summary>
  <p><strong>Catatan:</strong> Melindungi generator dari panas berlebih rotor, lepas sinkronisasi, dan saturasi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan ambang kerja ketiga limiter standar di dalam AVR digital.</p>
  <h4>Poin bahasan</h4><p>Over-Excitation Limiter (OEL): mencegah arus medan I_f berlebih membakar rotor [S2]; Under-Excitation Limiter (UEL): menjaga batas stabilitas sudut δ saat beban kapasitif; V/Hz Limiter: menurunkan tegangan proporsional saat kecepatan turbin turun agar fluks Φ ∝ V/f tidak menjenuhkan inti besi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ ∝ V / f; batas tipikal V/Hz kontinu ≤ 1,05–1,10 pu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan V/Hz limiter terutama pada proses start-up dan shut-down turbin ketika putaran berada di bawah 95% nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 50 Hz, 11 kV mengalami gangguan sehingga kecepatan turun ke 42,5 Hz (85% nominal). Jika AVR tetap memaksa tegangan 11 kV, rasio V/Hz melonjak ke 1,00 / 0,85 = 1,18 pu (+18% fluks berlebih — inti besi jenuh berat!). V/Hz limiter segera memangkas target tegangan menjadi 0,85 × 11 = 9,35 kV agar fluks aman. Latihan: apa akibatnya jika AVR terus aktif pada 50% putaran tanpa V/Hz limiter?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koordinasi waktu tunda invers OEL dengan relai termal 51F.</p>
  <h4>Keterkaitan</h4><p>Menjaga titik operasi tetap di dalam kurva kapabilitas Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mematikan V/Hz limiter pada genset sehingga trafo step-up dan inti stator panas selama penurunan kecepatan.</p>
  </details>
  <details>
  <summary><h3>C. Pengaturan reactive droop compensation untuk kerja paralel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara dua generator yang bekerja paralel membagi daya reaktif secara adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penurunan target tegangan droop terhadap beban reaktif.</p>
  <h4>Poin bahasan</h4><p>Tanpa droop, selisih setelan tegangan 0,5% antar dua AVR membuat satu generator mengambil seluruh beban reaktif +Q sementara yang lain menyerap −Q [S1]; droop reaktif menurunkan referensi tegangan sebanding arus reaktif keluaran I_q (tipikal 3%–5%) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_ref,eff = V_ref,0 − k_droop · Q_out.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel nilai droop identik (misal 4%) pada kedua AVR saat mengoperasikan generator paralel pada busbar bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua genset identik bekerja paralel dengan droop 4% pada beban penuh reaktif. Genset A tiba-tiba mencoba mengambil +Q lebih banyak, maka tegangan target internalnya turun sedikit sehingga arus reaktif secara otomatis bergeser kembali merata ke Genset B. Latihan: sebutkan perbedaan antara governor speed droop (mengatur P) dan AVR reactive droop (mengatur Q).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cross-current compensation untuk pembagian beban reaktif tanpa drop tegangan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat kerja paralel di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyetel AVR pada mode isochronous voltage murni (droop 0%) saat dua generator terhubung ke busbar yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Mode kendali faktor daya (PF) dan kendali daya reaktif (VAR) tetap</h3></summary>
  <p><strong>Catatan:</strong> Membedakan operasi terisolasi (island mode) vs operasi tersambung ke grid besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih mode AVR tepat saat generator disinkronkan ke jaringan PLN.</p>
  <h4>Poin bahasan</h4><p>Pada mode island (berdiri sendiri), AVR wajib dalam mode Voltage Control [S1]; saat terhubung ke grid besar (infinite bus) di mana tegangan dipegang oleh jaringan, AVR dapat dialihkan ke mode constant PF atau constant VAR [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PF_target = cos(arctan(Q_target / P_meas)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan mode selalu kembali otomatis ke Voltage Control begitu pemutus arus penghubung ke grid (grid tie breaker) terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembangkit industri 5 MW tersambung paralel dengan jaringan utilitas besar. Operator mengatur AVR ke mode constant PF = 0,90 lagging sehingga otomatis menyuplai 2,42 MVAR untuk menghindari denda faktor daya pabrik. Latihan: apa yang terjadi jika mode constant PF tetap aktif saat saluran ke jaringan PLN mendadak putus?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deteksi anti-islanding berbasis ROCOF.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fitur kendali modern generator sinkron.</p>
  <h4>Kesalahan umum</h4><p>Memakai mode constant PF pada satu genset tunggal yang menyuplai beban pabrik terisolasi.</p>
  </details>
  <details>
  <summary><h3>E. Respons transien tegangan saat pengasutan motor induksi besar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kedip tegangan (voltage dip) akibat lonjakan arus start beban berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kemampuan eksitasi generator menghadapi arus asut 5–6× nominal motor.</p>
  <h4>Poin bahasan</h4><p>Kedip tegangan awal ditentukan oleh reaktansi transien X'_d sebelum AVR sempat menaikkan arus medan [S1][S2]; waktu pemulihan tegangan ditentukan oleh ceiling voltage eksiter dan konstanta waktu medan.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV_dip% ≈ (S_start / (S_start + S_sc,gen)) × 100%; S_sc,gen = S_gen / X'_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan daya semu asut motor (kVA_start) terhadap kVA hubung singkat transien generator; batasi kedip tegangan maksimum 15%–20% agar kontaktor kontrol tidak lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Genset 500 kVA memiliki X'_d = 0,20 pu sehingga daya hubung singkat transiennya S_sc,gen = 500 / 0,20 = 2.500 kVA. Saat motor induksi dengan lonjakan start 600 kVA dinyalakan, kedip tegangan awal adalah 600 / (600 + 2.500) = 19,4%. Latihan: hitung ulang kedip tegangan bila dipilih genset dengan X'_d lebih rendah (0,15 pu → 15,3%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kurva pemulihan dinamis menggunakan simulasi simulink.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis penting untuk sizing genset industri.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa kecukupan daya kW tunak genset tanpa menghitung kedip tegangan saat motor terbesar di-start.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Rugi Daya, Pendinginan, dan Sistem Isolasi Generator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pembuangan panas pada alternator kecil hingga raksasa serta standar ketahanan kelas isolasi.</p>
  <details>
  <summary><h3>A. Klasifikasi rugi daya listrik, magnetik, dan mekanis pada generator sinkron</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lokasi fisik timbulnya panas di dalam stator dan rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi sumber rugi dominan pada turbo-alternator dan genset industri.</p>
  <h4>Poin bahasan</h4><p>Rugi tembaga stator (I_a²R_a) dan rotor (I_f²R_f) [S1]; rugi histeresis dan arus pusar inti besi (sebanding frekuensi dan kuadrat fluks) [S2]; rugi angin (windage) yang naik tajam di putaran 3.000 rpm dan rugi gesek bantalan [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>P_loss,tot = P_Cu,s + P_Cu,r + P_Fe + P_fw + P_stray.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau titik suhu tertinggi (hotspot) menggunakan sensor RTD tertanam di alur stator karena panas tidak tersebar seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada generator 2-kutub 3.000 rpm berdaya 100 MW dengan efisiensi 98,5%, total rugi daya tetap mencapai sekitar 1,52 MW! Membuang panas 1,52 MW dari volume sempit memerlukan sistem pendingin canggih. Latihan: sebutkan mengapa rugi windage pada generator 2-kutub jauh lebih tinggi dibanding 4-kutub berdaya sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung distribusi rugi beban liar per komponen gigi stator.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis efisiensi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi 98% berarti panas buang pembangkit besar dapat diabaikan.</p>
  </details>
  <details>
  <summary><h3>B. Metode pendinginan: udara terbuka, TEFC/CACW, hidrogen, dan air murni</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran daya generator (kVA/MVA) dengan medium pendingin paling efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih medium pendinginan sesuai rentang kapasitas generator.</p>
  <h4>Poin bahasan</h4><p>Udara (open drip-proof/CACW) ekonomis hingga sekitar 100 MVA [S5]; hidrogen bertekanan (densitas 1/14 udara, kapasitas kalor tinggi) dipakai pada 100–600 MVA untuk menekan rugi windage dan memperbesar efisiensi; air deionisasi langsung melalui konduktor berongga di atas 500 MVA.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas pendinginan relatif: udara = 1, hidrogen 3–5 bar ≈ 10–14, air langsung ≈ 50+.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko ledakan hidrogen (sistem segel minyak dan purging CO2) terhadap penghematan efisiensi tahunan pada pembangkit besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti udara dengan hidrogen pada rotor 3.000 rpm menurunkan rugi gesek angin (windage) hampir 90% karena kerapatan hidrogen hanya ~7% kerapatan udara! Latihan: mengapa air pendingin yang mengalir langsung di dalam kawat stator wajib berkonduktivitas listrik sangat rendah (demineralized/deionized)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perancangan sistem oil-seal hidrogen dan pompa air stator.</p>
  <h4>Keterkaitan</h4><p>Standar umum industri pembangkit tenaga listrik.</p>
  <h4>Kesalahan umum</h4><p>Mencampur air ledeng biasa ke sistem pendingin langsung belitan yang menyebabkan hubung singkat ke tanah.</p>
  </details>
  <details>
  <summary><h3>C. Kelas isolasi termal IEC 60085 (B, F, H) dan kenaikan suhu yang diizinkan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas suhu material isolasi dengan umur pakai belitan stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan margin suhu aman bila generator kelas H dioperasikan pada kenaikan kelas F.</p>
  <h4>Poin bahasan</h4><p>Standar kelas isolasi IEC 60034-1/60085: kelas B (130 °C), kelas F (155 °C), kelas H (180 °C) [S5]; metode praktis industri: gunakan material isolasi kelas H namun desain kenaikan suhu sebatas kelas F (105 K) untuk umur pakai isolasi sangat panjang dan margin beban lebih.</p>
  <h4>Definisi &amp; notasi</h4><p>T_max = T_amb + ΔT_rise + T_hotspot_margin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan keduanya di spesifikasi pengadaan: 'Insulation Class H, Temperature Rise Class F' (pada ambien 40 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator dengan isolasi kelas H (batas 180 °C) dibatasi kenaikan suhu rata-rata 105 K (kelas F) pada ambien 40 °C sehingga suhu belitan kerja hanya 145 °C — menyisakan margin keamanan 35 °C yang melipatgandakan usia isolasi. Latihan: berapa batas kenaikan suhu maksimum kelas F bila ambien lokasi adalah 50 °C (95 K)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar uji usia percepatan panas IEEE 117.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan suhu operasi dengan umur pakai jangka panjang generator.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas kenaikan suhu kelas H penuh di ruangan mesin ber-ambien 50 °C tanpa derating.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh ketinggian lokasi dan suhu ambien terhadap rating kVA</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan kemampuan daya keluaran alternator di lokasi panas atau dataran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor derating kVA genset PLTD di daerah pegunungan.</p>
  <h4>Poin bahasan</h4><p>Standar rating IEC 60034-1 berlaku untuk ambien ≤ 40 °C dan ketinggian ≤ 1.000 m dpl [S5]; udara tipis di ketinggian tinggi dan udara panas menurunkan kapasitas pelepasan kalor konveksi.</p>
  <h4>Definisi &amp; notasi</h4><p>kVA_eff = kVA_rated · k_alt · k_amb.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva derating pabrikan atau aturan estimasi praktis (penurunan ~0,5%–1% per 100 m di atas 1.000 m dan ~1% per °C di atas 40 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator 1.000 kVA berpendingin udara dipasang di lokasi 2.000 m dpl (k_alt ≈ 0,92) dengan suhu ambien 45 °C (k_amb ≈ 0,95). Kapasitas kVA kontinu efektif turun menjadi 1.000 × 0,92 × 0,95 = 874 kVA. Latihan: berapa daya aktif kW aman pada faktor daya 0,8 lagging (699 kW)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derating mesin diesel penggerak mula (turbocharger).</p>
  <h4>Keterkaitan</h4><p>Aplikasi lapangan untuk instalasi PLTMH pegunungan dan kawasan industri panas.</p>
  <h4>Kesalahan umum</h4><p>Memasang generator rating laut pada lokasi 2.200 m dpl tanpa derating.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan kondensasi dan pelindung ruang anti-kelembapan (space heater)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga resistansi isolasi tetap tinggi saat generator berada dalam mode siaga (standby).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang interlock pemanas ruang otomatis untuk generator cadangan.</p>
  <h4>Poin bahasan</h4><p>Genset siaga yang jarang beroperasi mudah menyerap uap air di malam hari sehingga menurunkan R_ins dan berisiko flashover saat tiba-tiba start [S5]; space heater menjaga suhu belitan 5 °C di atas titik embun udara sekitar.</p>
  <h4>Definisi &amp; notasi</h4><p>R_ins,min ≥ 1 MΩ/kV + 1 MΩ (panduan praktis IEEE 43).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan suplai space heater melalui kontak NC (Normally Closed) dari pemutus arus generator sehingga otomatis menyala saat unit diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator 6,6 kV di ruang pembangkit lembap diberi space heater 400 W terus-menerus selama standby sehingga suhu belitan bertahan 35 °C (ambien 28 °C) dan nilai megger konsisten di atas 500 MΩ. Latihan: mengapa pemanas ruang tidak boleh tetap menyala saat generator memikul beban penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pengeringan arus DC tegangan rendah pasca banjir.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek termal sebelum masuk ke bab pembebanan tak seimbang dan harmonisa beban.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan generator siaga tanpa pemanas selama berbulan-bulan lalu langsung menyalakannya pada tegangan penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Beban Tak Seimbang, Harmonisa Beban, dan Efek Urutan Negatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana ketidakseimbangan arus fasa maupun beban non-linier memengaruhi fluks celah udara, tegangan, dan pemanasan rotor.</p>
  <details>
  <summary><h3>A. Dekomposisi komponen simetris: urutan positif, negatif, dan nol</h3></summary>
  <p><strong>Catatan:</strong> Memecah arus stator tidak seimbang menjadi tiga sistem seimbang yang mudah dianalisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai arus urutan positif (I_1), negatif (I_2), dan nol (I_0) untuk kasus tak seimbang.</p>
  <h4>Poin bahasan</h4><p>Teorema Fortescue memetakan tiga fasa tak seimbang menjadi urutan positif (berputar maju bersama rotor), urutan negatif (berputar mundur terhadap rotor), dan urutan nol (sefasa di ketiga belitan) [S2]; generator sangat rentan terhadap arus I_2 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>I_0 = (1/3)(I_a + I_b + I_c); I_1 = (1/3)(I_a + a·I_b + a²·I_c); I_2 = (1/3)(I_a + a²·I_b + a·I_c); a = 1∠120°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketidakseimbangan fasa dari log amperemeter tiga fasa; pastikan rasio I_2 / I_n tidak melampaui batas kontinu IEC/IEEE.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban satu-fasa ekstrem menarik I_a = 100∠0° A, I_b = 0, I_c = 0. Hasil dekomposisi menunjukkan I_0 = 33,3 A, I_1 = 33,3 A, dan I_2 = 33,3 A (seluruhnya 1/3 dari arus fasa!). Latihan: hitung nilai I_0 bila arus ketiga fasa seimbang sempurna.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis gangguan saluran-ke-saluran (LL) lengkap dengan matriks impedansi bus.</p>
  <h4>Keterkaitan</h4><p>Dasar analisis pemanasan rotor di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek tidak ada fasa yang melebihi I_n tanpa menghitung komponen arus urutan negatif I_2.</p>
  </details>
  <details>
  <summary><h3>B. Pemanasan rotor oleh fluks urutan negatif berfrekuensi ganda (2f)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ketidakseimbangan arus ringan dapat melelehkan permukaan rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung frekuensi arus induksi rotor dan memahami batas I_2²·t generator.</p>
  <h4>Poin bahasan</h4><p>Medan magnet urutan negatif berputar berlawanan arah dengan rotor pada kecepatan −n_s sehingga memotong permukaan rotor dan damper bar pada kecepatan relatif 2·n_s (frekuensi 100 Hz di sistem 50 Hz!) [S2]; memicu panas lokal besar akibat efek kulit.</p>
  <h4>Definisi &amp; notasi</h4><p>f_rotor,neg = 2 · f; batas termal singkat: I_2² · t ≤ K (konstanta pabrikan, tipikal K = 8–40 s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi ketidakseimbangan beban kontinu maksimum sesuai IEC 60034-1 (umumnya I_2 ≤ 5%–8% I_n) dan pasang relai proteksi 46 (negative sequence).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator besar memiliki batas waktu singkat I_2² · t ≤ 10 s (pu). Jika terjadi ketidakseimbangan berat menghasilkan I_2 = 0,5 pu, waktu maksimum sebelum terjadi kerusakan rotor adalah t = 10 / 0,5² = 40 detik. Latihan: hitung waktu aman jika I_2 melonjak menjadi 1,0 pu (10 detik).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan desain slot damper untuk membagi arus 2f di ujung cincin penahan.</p>
  <h4>Keterkaitan</h4><p>Memotivasi pentingnya penyeimbangan beban gedung pada genset 3-fasa.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rotor generator sinkron dingin tanpa arus induksi walaupun beban 3-fasa sangat tidak seimbang.</p>
  </details>
  <details>
  <summary><h3>C. Dampak beban non-linier (UPS, VFD, penyearah) terhadap distorsi tegangan generator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sumber berimpedansi besar lebih mudah terdistorsi oleh arus harmonisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan kenaikan THD tegangan saat alternator menyuplai beban penyearah.</p>
  <h4>Poin bahasan</h4><p>Arus harmonisa beban I_h yang melewati reaktansi subtransien X''_d generator menciptakan jatuh tegangan harmonisa V_h = I_h · h · X''_d [S2]; karena X''_d genset jauh lebih besar dari trafo PLN, genset mengalami distorsi tegangan lebih parah pada beban UPS/VFD yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>V_h = I_h · (h · X''_d) (pendekatan reaktansi pada frekuensi h·f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk beban non-linier besar (di atas 30% rating), perbesar ukuran alternator (oversize frame) atau pilih alternator ber-X''_d rendah dan belitan pitch 2/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator menyuplai beban penyearah berarus harmonisa ke-5 (250 Hz) sebesar I_5 = 0,20 pu. Jika X''_d = 0,18 pu, maka jatuh tegangan harmonisa ke-5 adalah 0,20 × 5 × 0,18 = 0,18 pu (18% distorsi!). Jika X''_d diturunkan menjadi 0,12 pu, distorsi turun ke 12%. Latihan: mengapa genset untuk data center sering di-oversize 1,5×?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter harmonisa aktif shunt.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori harmonisa ruang Bab 7 ke harmonisa beban nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitas kVA genset persis sama dengan total kW beban UPS tanpa memperhitungkan distorsi tegangan.</p>
  </details>
  <details>
  <summary><h3>D. Peran belitan pitch 2/3 untuk mencegah arus sirkulasi netral harmonisa ke-3</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan standar baku genset modern yang menyuplai beban komputer/LED satu fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara matematis mengapa span 2/3 (α = 60°) melenyapkan tegangan harmonisa ke-3.</p>
  <h4>Poin bahasan</h4><p>Beban satu-fasa non-linier (komputer, LED) menghasilkan arus harmonisa ke-3 yang menumpuk di kawat netral hingga 1,5–1,7× arus fasa; belitan generator dengan pitch 2/3 memiliki k_p,3 = cos(3×60°/2) = cos(90°) = 0 sehingga mencegah aliran arus harmonisa ke-3 akibat tegangan internal generator [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>α = 60° (span 2/3 = 120° listrik) → k_p,3 = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan pitch 2/3 untuk seluruh alternator genset komersial yang melayani jaringan bintang 4-kawat (3 fasa + netral).</p>
  <h4>Contoh &amp; latihan</h4><p>Stator 36 slot, 4 kutub (n = 9 slot/kutub) memakai pitch 2/3 yaitu span 6 slot (120° listrik, α = 60°). Nilai faktor kisarnya adalah k_p,1 = 0,866 dan k_p,3 = 0,000. Meskipun perlu sedikit lebih banyak tembaga (15%), alternator aman dari panas netral akibat beban SMPS. Latihan: sebutkan mengapa alternator pembangkit tegangan tinggi tanpa netral lebih suka pitch 5/6 daripada 2/3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kawat netral ukuran ganda (200% neutral) pada panel gedung.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung rumus faktor kisar Bab 5 pada masalah industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyarankan pitch 2/3 untuk turbo-alternator 500 MW tanpa menyadari kerugian tembaga 15% tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Efek impedansi urutan nol (X_0) dan pengukuran standar IEEE 115</h3></summary>
  <p><strong>Catatan:</strong> Membedakan nilai X_0 yang jauh lebih kecil dari X_1 serta ketergantungannya pada pitch kumparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami cara pengujian arus satu-fasa untuk menentukan X_0.</p>
  <h4>Poin bahasan</h4><p>Arus urutan nol sefasa di ketiga belitan menghasilkan medan magnet yang saling meniadakan sebagian sehingga X_0 biasanya sangat kecil (0,05–0,20 pu) [S3]; pengujian dilakukan dengan menghubungkan ketiga fasa seri dan mencatu tegangan AC 1-fasa [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Z_0 = V_1φ / (3 · I_a) pada pengujian tiga fasa paralel, atau V_1φ / (3 · I_1φ) pada koneksi seri (cek konfigurasi IEEE 115).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji nilai X_0 sebelum menghitung arus gangguan hubung singkat satu-fasa-ke-tanah (SLG), sebab arus SLG dapat melampaui arus singkat 3-fasa!</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 10 MVA memiliki X_1 = 0,18 pu (X''_d), X_2 = 0,18 pu, dan X_0 = 0,06 pu (tanpa NGR). Maka arus gangguan SLG adalah 3 / (0,18 + 0,18 + 0,06) = 3 / 0,42 = 7,14 pu — jauh lebih besar dari arus singkat 3-fasa (1 / 0,18 = 5,56 pu)! Latihan: bagaimana cara menurunkan arus SLG tersebut agar aman?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi metode dua-jalur-ke-netral dari IEEE 115 secara detail.</p>
  <h4>Keterkaitan</h4><p>Melengkapi parameter urutan simetris Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus hubung singkat 3-fasa selalu menjadi kasus arus gangguan terbesar pada generator yang ditanahkan langsung.</p>
  </details>
  <details>
  <summary><h3>F. Rekomendasi praktis penyeimbangan beban dan pemantauan kualitas daya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan langkah cepat pencegahan kerusakan akibat ketidakseimbangan dan harmonisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar periksa audit mutu daya di terminal generator.</p>
  <h4>Poin bahasan</h4><p>Aturan lapangan: jaga selisih arus fasa terbesar dan terkecil di bawah 10% [S5]; ukur THD_V dan THD_I secara berkala menggunakan power quality analyzer; pantau suhu kawat netral pada genset gedung.</p>
  <h4>Definisi &amp; notasi</h4><p>Unbalance (%) = (max(|I_fasa − I_avg|) / I_avg) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Distribusikan ulang beban penerangan dan stopkontak 1-fasa antar-fasa R-S-T saat nilai ketidakseimbangan melebihi 10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran panel genset menunjukkan I_R = 120 A, I_S = 95 A, I_T = 85 A (rata-rata I_avg = 100 A). Deviasi maksimum adalah |120 − 100| = 20 A sehingga ketidakseimbangan = 20% (terlalu tinggi!). Pemindahan beban 20 A dari fasa R ke fasa T meratakan menjadi 100 A, 95 A, 105 A (unbalance hanya 5%). Latihan: sebutkan manfaat langsung langkah ini terhadap suhu rotor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit penyeimbangan fasa pada level trafo distribusi PLN.</p>
  <h4>Keterkaitan</h4><p>Menutup bab beban tak seimbang sebelum masuk ke kerja paralel Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyeimbangkan daya saat beban puncak tanpa mengecek kondisi beban malam hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Prinsip Kerja Paralel dan Sinkronisasi Generator</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan empat syarat wajib sinkronisasi alternator serta prinsip pembagian daya aktif (governor) dan reaktif (AVR).</p>
  <details>
  <summary><h3>A. Empat syarat mutlak sinkronisasi ke busbar atau grid</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya torsi kejut bila sakelar pemutus ditutup saat tidak sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi tegangan, frekuensi, urutan fasa, dan sudut fasa sebelum closing breaker.</p>
  <h4>Poin bahasan</h4><p>Empat syarat wajib: (1) besar tegangan RMS sama, (2) frekuensi sama (selisih sangat kecil), (3) urutan fasa A-B-C identik, (4) sudut fasa nol (Δθ ≈ 0°) [S1][S2]; kesalahan sudut fasa 180° setara hubung singkat ganda yang merusak poros dan belitan!</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV ≤ ±2%–5%; Δf ≤ ±0,05–0,1 Hz; Δθ ≤ ±5°–10°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan autosynchronizer atau synchroscope bersama relai synch-check (25) sebagai pengaman keras terhadap kesalahan manusia.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua generator 10 kV disinkronkan secara keliru saat berlawanan fasa (Δθ = 180°), tegangan resultan melintasi reaktansi bocor mencapai 2 × 10 kV = 20 kV — mendorong arus singkat jauh lebih besar daripada gangguan 3-fasa murni! Latihan: mengapa frekuensi generator yang masuk sebaiknya sedikit lebih tinggi (+0,05 Hz) dari busbar saat sinkronisasi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur wiring lampu gelap-terang tradisional secara detail.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori fasor Bab 11 ke operasi jaringan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesamaan frekuensi dan tegangan sudah cukup tanpa memverifikasi urutan fasa A-B-C.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian daya aktif melalui karakteristik speed droop governor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme turbin penggerak mula membagi beban MW secara proporsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung frekuensi sistem dan pembagian MW antara dua generator paralel.</p>
  <h4>Poin bahasan</h4><p>Governor mengatur pasokan uap/air/bahan bakar mengikuti garis droop linier frekuensi terhadap daya [S1]; kenaikan beban aktif tanpa mengubah setpoint menggeser frekuensi turun sedikit; untuk memindahkan beban MW antar-mesin, naikkan setpoint governor mesin target [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P = s_P · (f_nl − f_sys); droop (%) = ((f_nl − f_fl) / f_fl) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel nilai droop identik (tipikal 4%–5%) agar generator berkapasitas berbeda otomatis memikul beban sesuai proporsi rating masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua generator 1 MW (droop 4%, f_nl = 51 Hz) dan 2 MW (droop 4%, f_nl = 51 Hz) bekerja paralel pada sistem berbeban 1,5 MW (50% kapasitas total). Frekuensi sistem stabil di 50 Hz; Generator 1 memikul 0,5 MW dan Generator 2 memikul 1,0 MW (tepat proporsional!). Latihan: jika operator ingin menaikkan beban Generator 1 menjadi 0,7 MW pada frekuensi tetap 50 Hz, apa yang harus diubah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model dinamika governor hidrolik/elektronik PID.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan reactive droop AVR pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menaikkan keluaran daya aktif MW generator dengan cara menaikkan arus medan AVR.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian daya reaktif (VAR) dan pengendalian arus sirkulasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pengaruh perubahan arus eksitasi terhadap arus reaktif tanpa mengubah MW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan efek pengaturan governor vs pengaturan AVR pada kerja paralel.</p>
  <h4>Poin bahasan</h4><p>Menaikkan arus eksitasi I_f pada satu generator paralel menaikkan E_a-nya sehingga ia mengambil porsi daya reaktif +Q lebih besar, sementara pembagian MW praktis tidak berubah [S1]; mencegah arus sirkulasi reaktif yang memanaskan stator [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_circ = (E_a1 − E_a2) / (2 · jX_s) (bersifat reaktif murni bila R_a diabaikan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan arus medan kedua mesin secara simetris hingga kedua indikator faktor daya (cos φ) menunjukkan angka serupa.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua generator paralel menyuplai beban 800 kW, 600 kVAR total. Karena I_f Generator A terlalu tinggi, A mengeluarkan 400 kW + 500 kVAR sementara B mengeluarkan 400 kW + 100 kVAR. Menurunkan I_f Generator A dan menaikkan I_f Generator B meratakan beban reaktif menjadi 300 kVAR masing-masing tanpa mengubah 400 kW. Latihan: sebutkan dampak panas stator akibat arus sirkulasi reaktif yang tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek transformator tap-changer (OLTC) di sisi grid.</p>
  <h4>Keterkaitan</h4><p>Sintesis operasional Bab 11, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengaturan arus medan akan mengubah pembagian beban MW antara dua unit paralel.</p>
  </details>
  <details>
  <summary><h3>D. Operasi paralel pada infinite bus dan perubahan titik kerja P-Q</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan bekerja melawan jaringan raksasa (f dan V terkunci) vs sistem terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan sudut daya δ dan arus jangkar saat I_f diubah di infinite bus.</p>
  <h4>Poin bahasan</h4><p>Pada infinite bus, tegangan V_t dan frekuensi f benar-benar konstan [S1]; menambah daya turbin meningkatkan P dan sudut δ (daya aktif), sedangkan menambah I_f meningkatkan Q dan mengubah faktor daya dari leading ke lagging [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P = (3·V_t·E_a / X_s)·sin δ = konstan (bila katup turbin tetap → E_a·sin δ = konstan!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menganalisis perubahan I_f pada input turbin konstan, gerakkan ujung vektor E_a pada garis lurus sejajar sumbu P = konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator terhubung infinite bus menghasilkan daya aktif tetap 5 MW. Ketika I_f dinaikkan sebesar 20%, E_a membesar namun hasil kali E_a·sin δ tetap konstan sehingga sudut δ mengecil dan arus jangkar berubah menjadi lebih lagging (+Q naik). Latihan: apa yang terjadi jika I_f diturunkan terlalu jauh saat turbin tetap memasok 5 MW (sudut δ melebar menuju batas pull-out 90°!)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas osilasi daya antar-area jaringan transmisi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman kendali pembangkit utilitas.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kenaikan frekuensi grid ketika satu generator pabrik menaikkan bukaan katup turbinnya.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa urutan pemutusan aman (unloading & tripping)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara melepas generator dari busbar tanpa hentakan daya maupun overspeed.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengurutkan langkah aman memindahkan beban dan membuka circuit breaker.</p>
  <h4>Poin bahasan</h4><p>Turunkan setpoint governor hingga daya aktif mendekati 0–5% rating (hindari reverse power terlalu lama) [S2]; sesuaikan AVR hingga Q mendekati 0; buka breaker utama; baru hentikan turbin penggerak mula.</p>
  <h4>Definisi &amp; notasi</h4><p>P_unload ≤ 0,05 × P_rated; Q_unload ≈ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan membuka breaker saat generator masih memikul beban besar (trip mendadak) kecuali pada situasi darurat proteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 2 MW hendak dimatikan untuk perawatan. Operator memindahkan beban perlahan selama 5 menit hingga daya terbaca 40 kW dan 10 kVAR, membuka breaker, lalu membiarkan mesin berputar pendinginan (cool-down) 5 menit sebelum berhenti penuh. Latihan: mengapa mematikan turbin sebelum membuka breaker dapat memicu generator berubah menjadi motor (motoring)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema pelepasan beban (load shedding) otomatis saat blackout.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks gangguan dan proteksi di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membuka sakelar pemutus utama langsung pada beban 100% yang memicu lonjakan kecepatan (overspeed) turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Transien Hubung Singkat dan Parameter Dinamis Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perilaku arus hubung singkat tiga fasa mendadak dari tahap subtransien, transien, menuju keadaan tunak.</p>
  <details>
  <summary><h3>A. Tiga tahap arus hubung singkat: subtransien, transien, dan tunak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan bertahap amplitudo arus gangguan dari X''_d ke X'_d ke X_d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai RMS arus simetris di tiap tahap waktu setelah gangguan.</p>
  <h4>Poin bahasan</h4><p>Pada t = 0 (subtransien, 1–3 siklus): fluks dijaga oleh belitan damper dan medan sehingga reaktansi terkecil X''_d menentukan arus puncak awal [S1][S3]; tahap transien (0,1–1 s): arus damper meluruh dan dikendalikan X'_d; tahap tunak: dikendalikan X_d [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I'' = E_a / X''_d; I' = E_a / X'_d; I_ss = E_a / X_d (X''_d < X'_d < X_d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan I'' untuk memilih kapasitas pemutusan (breaking capacity) pemutus tenaga (circuit breaker) dan ketahanan gaya busbar.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memiliki E_a = 1,0 pu, X''_d = 0,15 pu, X'_d = 0,25 pu, dan X_d = 1,25 pu. Saat terjadi hubung singkat 3-fasa mendadak, arus subtransien mencapai 1/0,15 = 6,67 pu, transien 1/0,25 = 4,00 pu, dan akhirnya meluruh ke tunak 1/1,25 = 0,80 pu. Latihan: mengapa komponen arus searah asimetris (DC offset) dapat memperbesar puncak gelombang pertama hingga ~1,8× arus simetris?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian persamaan diferensial Park dq0 penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter fisik IEEE Std 115-2019 [S3] ke pemilihan switchgear.</p>
  <h4>Kesalahan umum</h4><p>Memakai reaktansi sinkron tunak X_d untuk menentukan rating pemutusan circuit breaker.</p>
  </details>
  <details>
  <summary><h3>B. Komponen arus searah (DC offset) dan gaya elektrodinamik end-winding</h3></summary>
  <p><strong>Catatan:</strong> Menghitung puncak asimetris sesaat pada awal hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan besarnya gaya mekanis pada kepala kumparan stator (sebanding I²).</p>
  <h4>Poin bahasan</h4><p>Karena tegangan sesaat saat gangguan terjadi mungkin melintasi nol, muncul komponen DC yang meluruh dengan konstanta waktu jangkar T_a [S2]; gaya Lorentz antar-batang konduktor sebanding kuadrat arus puncak sehingga dapat mencapai puluhan kali kondisi normal!</p>
  <h4>Definisi &amp; notasi</h4><p>I_peak,max ≈ 1,8 · √2 · I'' (pendekatan konservatif rasio X/R tinggi); F ∝ I_peak².</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ikatan kepala kumparan (end-winding bracing) terinspeksi ketat dan bebas retak resin setelah mengalami gangguan hubung singkat dekat terminal.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila arus subtransien simetris adalah 6 pu, puncak asimetrisnya dapat mencapai 1,8 × √2 × 6 ≈ 15,3 pu. Karena gaya mekanis sebanding kuadrat arus, gaya pada ujung kumparan melonjak hingga ~234× gaya nominal! Latihan: sebutkan dampak gaya ini terhadap isolasi slot bila end-winding kendor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi mekanis getaran keranjang end-winding.</p>
  <h4>Keterkaitan</h4><p>Alasan desain pengikatan kuat kepala kumparan stator Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komponen DC offset saat menghitung rating tahanan puncak mekanis busbar.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta waktu peluruhan T''_d, T'_d, dan T_a</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan peluruhan arus gangguan dengan resistansi dan induktansi belitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca nilai konstanta waktu standar dari datasheet generator.</p>
  <h4>Poin bahasan</h4><p>T''_d (subtransien, tipikal 0,02–0,05 s) terkait jalur damper [S3]; T'_d (transien, tipikal 0,5–2,0 s) terkait belitan medan rotor; T_a (jangkar, tipikal 0,1–0,4 s) meluruhkan komponen DC offset.</p>
  <h4>Definisi &amp; notasi</h4><p>i_ac(t) = (I'' − I')·e^(−t/T''_d) + (I' − I_ss)·e^(−t/T'_d) + I_ss.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi nilai waktu trip relai (misal t = 0,08 s) untuk mengecek besarnya arus gangguan yang sebenarnya harus diputus oleh CB.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan I'' = 6,67 pu, I' = 4,00 pu, I_ss = 0,80 pu, T''_d = 0,03 s, dan T'_d = 1,0 s, pada t = 0,10 s arus subtransien hampir habis (e^(−3,33) = 0,036) sehingga arus yang tersisa sekitar 0,096 + 2,895 + 0,80 = 3,79 pu. Latihan: komponen mana yang mendominasi pada t = 0,5 s?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus konversi konstanta waktu hubung singkat vs rangkaian terbuka T'_d0.</p>
  <h4>Keterkaitan</h4><p>Mengacu langsung pada prosedur uji sudden short-circuit IEEE Std 115-2019 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menukar nilai konstanta waktu subtransien (ms) dengan konstanta waktu transien (detik).</p>
  </details>
  <details>
  <summary><h3>D. Proteksi dasar generator terhadap gangguan internal dan eksternal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi kode ANSI utama untuk melindungi alternator bernilai tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan peran relai 87G, 32, 40, 46, 51V, dan 64G.</p>
  <h4>Poin bahasan</h4><p>Kode proteksi esensial: 87G (diferensial arus stator — gangguan internal cepat), 40 (loss of excitation), 46 (arus urutan negatif), 32 (daya balik/motoring), 51V (arus lebih terkendali tegangan), dan 64G (gangguan tanah stator) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip 87G: I_diff = |I_terminal − I_neutral| ≈ 0 saat operasi normal atau gangguan luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kedua CT (sisi terminal dan sisi netral) memiliki rasio dan kelas akurasi identik agar tidak terjadi false trip saat gangguan eksternal berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat terjadi hubung singkat isolasi di dalam stator, arus masuk sisi netral tidak lagi sama dengan sisi terminal sehingga relai 87G segera trip dalam kurang dari 50 ms, memutus breaker utama sekaligus memutus eksitasi rotor (field breaker). Latihan: mengapa breaker medan wajib ikut dibuka saat 87G trip?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan kurva koordinasi proteksi relai jarak 21G.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep gangguan Bab 17–19 ke arsitektur pengamanan.</p>
  <h4>Kesalahan umum</h4><p>Hanya memutus breaker AC utama saat 87G trip tanpa mematikan eksitasi sehingga generator terus menyuapi gangguan internalnya sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Tindakan inspeksi pasca gangguan hubung singkat dekat terminal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pemeriksaan wajib sebelum mengizinkan generator kembali dioperasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun urutan verifikasi fisik dan elektrik setelah trip 87G atau 51V.</p>
  <h4>Poin bahasan</h4><p>Jangan pernah mencoba menyalakan ulang (re-energize) generator setelah trip diferensial 87G sebelum penyebab diketahui; lakukan uji resistansi isolasi megger, uji keseimbangan R_DC tiga fasa, dan inspeksi visual end-winding [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi selisih R_DC antar-fasa ≤ 1%–2% dan nilai R_ins memenuhi batas aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil data rekaman gangguan (oscillography/COMTRADE) dari relai numerik terlebih dahulu sebelum menghapus alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah trip akibat gangguan busbar dekat terminal, uji megger menunjukkan isolasi normal (350 MΩ) namun inspeksi visual menemukan retak kecil pada blok pengganjal end-winding akibat gaya Lorentz. Perbaikan pengikatan dilakukan sebelum unit kembali sinkron. Latihan: sebutkan bahaya langsung jika teknisi memaksa reset trip 87G tanpa inspeksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur analisis gas terlarut (DGA) pada trafo step-up.</p>
  <h4>Keterkaitan</h4><p>Mendukung keselamatan operasional sebelum bab sintesis akhir.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan trip 87G dengan gangguan sementara jaringan yang boleh dicoba hidupkan ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Perancangan Terpadu dan Panduan Verifikasi Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh persamaan fluks, faktor lilitan, EMF, reaksi jangkar, uji OCC/SCC, dan regulasi tegangan dalam studi kasus utuh.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Desain awal belitan stator alternator 4-kutub 50 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menghitung q, β, k_p, k_d, k_w, dan jumlah lilit N_ph dari target tegangan 400 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan rangkaian perhitungan desain belitan 3-fasa bintang secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi: 3-fasa Y, 400 V (V_φ = 230,9 V), 50 Hz, 4 kutub (1.500 rpm), S = 36 slot (q = 3, β = 20°), belitan double-layer span 8/9 (α = 20°), target Φ_p = 0,025 Wb [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>E_ph = 4,44 · f · N_ph · Φ_p · k_p · k_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k_p, k_d, k_w terlebih dahulu, pecahkan N_ph dari rumus 4,44, lalu bulatkan ke kelipatan jumlah grup kumparan seri.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data: k_p = cos(10°) = 0,9848; k_d = sin(30°) / (3·sin(10°)) = 0,9598; k_w = 0,9452. Maka N_ph = 230,9 / (4,44 × 50 × 0,025 × 0,9452) = 44,0 lilit seri per fasa. Dengan 12 kumparan per fasa (36/3), pilih 4 lilit per kumparan (total 48 lilit) lalu turunkan sedikit Φ_p menjadi 0,0229 Wb! Latihan: hitung nilai k_w,5 pada desain span 8/9 ini dan bandingkan dengan span 7/9.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan luas kawat tembaga dan tinggi slot.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 1, 2, 3, 4, 5, 6, dan 8.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan N_ph tanpa menghitung ulang penyesuaian fluks Φ_p atau kerapatan fluks B_max.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Evaluasi harmonisa dan perbandingan pitch 2/3 vs 5/6</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak pilihan span slot terhadap kandungan harmonisa ke-3, ke-5, dan ke-7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memberikan rekomendasi pitch terbaik berdasarkan jenis beban (linier vs non-linier).</p>
  <h4>Poin bahasan</h4><p>Menggunakan data stator 36 slot, 4 kutub (q = 3, β = 20°): bandingkan pitch 2/3 (span 6 slot, α = 60°) vs pitch mendekati 5/6 (span 8 slot, α = 20°, atau span 7 slot, α = 40°) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>k_w,h = cos(h·α/2) × [sin(q·h·β/2) / (q·sin(h·β/2))].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan k_w,1, k_w,3, k_w,5, dan k_w,7 dalam satu matriks evaluasi lalu cocokkan dengan ada tidaknya beban netral 1-fasa non-linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada span 6 slot (α = 60°): k_w,1 = 0,831, k_w,3 = 0,000 (bersih total!). Pada span 7 slot (α = 40°): k_w,1 = 0,902, k_w,3 = 0,333, k_w,5 = 0,038 (sangat rendah!). Jadi untuk genset gedung 4-kawat pilih span 6 slot (2/3); untuk pembangkit tegangan menengah 3-kawat pilih span 7 atau 8 slot. Latihan: sebutkan kerugian tembaga relatif jika memaksakan span 6 slot.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter harmonisa pasif eksternal.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 5, 6, 7, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih span 6 slot untuk pembangkit utilitas tanpa kebutuhan netral.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Analisis data uji OCC/SCC dan prediksi VR generator 1.000 kVA</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak X_s dari kurva uji pabrik lalu memprediksi E_a dan regulasi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun laporan pengujian penerimaan sederhana berbasis IEEE Std 115-2019.</p>
  <h4>Poin bahasan</h4><p>Alternator Y 1.000 kVA, 400 V (I_n = 1.443 A, V_φ = 230,9 V), R_a = 0,006 Ω. Data uji: OCC menghasilkan 400 V pada I_f = 18 A; SCC menghasilkan 1.443 A pada I_f = 12 A [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Z_s,sat = V_φ(I_f=18 A) / I_SC(I_f=18 A); VR = ((E_a − V_φ) / V_φ) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus hubung singkat proporsional pada I_f = 18 A, hitung Z_s dan SCR, lalu hitung E_a dan VR pada beban cos φ = 0,8 lagging.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada I_f = 18 A, I_SC = 1.443 × (18/12) = 2.164,5 A. Maka Z_s,sat = 230,9 / 2.164,5 = 0,107 Ω (X_s = 0,107 Ω, SCR = 18/12 = 1,50). Pada beban penuh 0,8 lagging: E_a = √((230,9×0,8 + 1.443×0,006)² + (230,9×0,6 + 1.443×0,107)²) = √(193,4² + 292,9²) = 351,0 V → VR = +52,0% (tanpa AVR!). Latihan: tafsirkan pentingnya AVR pada generator dengan VR setinggi ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi segitiga Potier penuh (lihat Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 10, 11, 13, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arus I_SC pada I_f = 12 A untuk dibagi ke V_φ pada I_f = 18 A.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus 4: Evaluasi daya reluktansi dan kerja paralel dua unit PLTA</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kestabilan sudut daya dan koordinasi droop untuk pembangkit air kutub menonjol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung margin daya stabilitas dan pembagian beban proporsional.</p>
  <h4>Poin bahasan</h4><p>Unit PLTA kutub menonjol memiliki X_d = 1,0 pu, X_q = 0,6 pu, V_t = 1,0 pu, E_a = 1,35 pu [S1][S2]; beroperasi paralel pada sistem 50 Hz dengan droop governor 4% dan droop AVR 4%.</p>
  <h4>Definisi &amp; notasi</h4><p>P = (E_a·V_t/X_d)·sin δ + (V_t²/2)·((1/X_q) − (1/X_d))·sin(2δ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi total daya dan rasio kontribusi torsi reluktansi pada sudut kerja δ = 30°, lalu verifikasi pembagian beban saat terjadi lonjakan permintaan 20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada δ = 30°: daya eksitasi = 1,35 × 0,5 = 0,675 pu; daya reluktansi = 0,5 × 0,667 × sin(60°) = 0,289 pu; total P = 0,964 pu (daya reluktansi menyumbang 30% dari total daya!). Ketika permintaan jaringan naik, frekuensi turun merata dan kedua unit otomatis memikul tambahan daya sesuai ratingnya. Latihan: sebutkan dampak bila salah satu unit memakai droop 2% dan unit lain 6%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kestabilan transien pasca gangguan saluran transmisi 3-fasa.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 12, 15, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku daya reluktansi pada perhitungan daya unit PLTA kutub menonjol.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa induk verifikasi teori dan desain generator sinkron</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 8 butir audit cepat sebelum melanjutkan ke buku operasi dan proteksi generator berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi konsistensi seluruh perhitungan desain, belitan, pengujian, dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Delapan gerbang periksa: (1) kesesuaian kecepatan sinkron & tipe rotor, (2) perhitungan Φ_p & faktor Carter, (3) parameter belitan q, β, k_p, k_d, k_w, (4) kemurnian gelombang THD/TIF & koneksi Y/Δ, (5) parameter X_s/X_d/X_q & uji OCC/SCC IEEE 115 [S3], (6) kurva kapabilitas P-Q & VR, (7) koordinasi AVR/limiter & pendinginan IEC 60034-1 [S5], (8) syarat sinkronisasi, urutan negatif, & proteksi 87G.</p>
  <h4>Definisi &amp; notasi</h4><p>Status evaluasi tiap butir: Terverifikasi / Perlu Hitung Ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa ini sebagai gerbang review sebelum naskah buku atau laporan desain diserahkan ke tahap produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat meninjau rancangan genset 750 kVA baru, tujuh butir lulus namun butir (4) menemukan belitan memakai pitch 5/6 pada beban gedung ber-UPS 60%. Revisi menuju pitch 2/3 dan pemeriksaan ulang nilai X''_d mencegah masalah panas netral dan distorsi tegangan pasca instalasi. Latihan: identifikasi butir mana yang paling memengaruhi arus hubung singkat awal (X''_d).</p>
  <h4>Batas Cakupan</h4><p>Merupakan sintesis akhir Blueprint Buku 07 dan tidak menggantikan standar uji resmi IEEE/IEC.</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 07 sekaligus menjadi pijakan kuat menuju Blueprint Buku 08 pada rumpun Mesin Sinkron dan Generator.</p>
  <h4>Kesalahan umum</h4><p>Melompati verifikasi urutan fasa dan uji OCC/SCC sebelum melanjutkan ke tahap kerja paralel.</p>
  </details>
</details>

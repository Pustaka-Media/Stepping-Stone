<h1>Aplikasi Laser: Pengolahan Material dan Kedokteran</h1>

<h2>Daftar Bab Buku 33</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 03. Fisika Atom, Molekul, dan Optik</p>
<p><strong>Batas Cakupan:</strong> Pemotongan dan pengelasan laser; ablasi laser; interaksi laser-jaringan biologis; bedah laser kulit dan mata; aplikasi medis lain (urologi, gigi, PDT); serta safety laser kelas 1-4 dan perhitungan OD. TIDAK membahas proses manufaktur chip dan litografi semikonduktor.</p>

<h2>Daftar Rujukan Utama</h2>
<ul>
<li>Svelto, O. (2010). <em>Principles of Lasers</em> (ed. ke-5). Springer.</li>
<li>Silfvast, W. T. (2008). <em>Laser Fundamentals</em> (ed. ke-2). Cambridge University Press.</li>
<li>ANSI Z136.1 (2022). <em>American National Standard for Safe Use of Lasers</em>. Laser Institute of America.</li>
<li>IEC 60825-1 (2014). <em>Safety of Laser Products - Part 1: Equipment Classification and Requirements</em>.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Buku, Parameter Berkas Laser, dan Keselamatan Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menghubungkan sifat berkas laser dengan interaksi termal/ablasi pada material industri dan jaringan biologis.</p>
  <details>
  <summary><h3>A. Posisi Buku 33 dalam Rumpun Laser dan Optika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani fisika laser dasar ke aplikasi pengolahan material, bedah medis, dan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan bagaimana panjang gelombang, durasi pulsa, dan daya membedakan pemotongan logam dari bedah mata.</p>
  <h4>Poin bahasan</h4>
  <p>Spektrum laser industri (CO2 10,6 um, Nd:YAG/fiber 1064 nm, excimer UV 193 nm); perbandingan rezim CW vs pulsa pendek; batas tidak membahas litografi chip semikonduktor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians I = P/A (W/cm^2); fluence F = E_pulsa/A (J/cm^2); daya puncak P_peak = E_pulsa / tau_p (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: identifikasi panjang gelombang serapan target, pilih rezim pulsa (CW, nanodetik, femtodetik), lalu cek kelas keselamatan laser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser pulsa energi 10 mJ durasi 10 ns difokuskan ke titik luas 1,0e-4 cm^2 menghasilkan fluence F = 100 J/cm^2 dan daya puncak P_peak = 1,0 MW. Latihan: Jika laju pengulangan 100 Hz, berapa daya rata-ratanya? Jawaban: 0,010 x 100 = 1,0 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses manufaktur chip mikroelektronika maupun litografi EUV.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 1 dan Bab 12 menguraikan transformasi berkas laser untuk aplikasi industri; Silfvast (2008), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap daya rata-rata kecil selalu aman meski daya puncak pulsa nanodetik sangat merusak retina.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Notasi Fluence, Iradians, dan Faktor Kualitas M^2</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan simbol geometri berkas Gaussian untuk seluruh analisis pemotongan dan ablasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung diameter titik fokus (spot size) dan kedalaman fokus (Rayleigh range) untuk sistem optik fokus.</p>
  <h4>Poin bahasan</h4>
  <p>Pinggang berkas w_0; panjang Rayleigh z_R = pi w_0^2 / (M^2 lambda); divergensi sudut jauh theta = M^2 lambda / (pi w_0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>w_0 (m atau um); z_R (mm); M^2 &gt;= 1 (faktor kualitas berkas; 1 untuk Gaussian ideal); jarak fokus lensa f (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor M^2 pada setiap desain kepala pemotong untuk memperkirakan kerf width dan batas fokus minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser fiber lambda = 1,064 um dengan M^2 = 1,2 dan pinggang w_0 = 20 um memiliki panjang Rayleigh z_R = pi (20e-6)^2 / (1,2 x 1,064e-6) = 0,984 mm. Latihan: Berapa panjang Rayleigh jika w_0 digandakan menjadi 40 um? Jawaban: 4 x 0,984 = 3,94 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan ulang rongga resonator stabil secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11 membahas parameter M^2 dan perambatan berkas multimode.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara jari-jari pinggang w_0 dan diameter titik 2 w_0 sehingga salah faktor 4 pada luas fokus.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Interaksi Laser dengan Materi (Termal vs Atermal)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pemanasan konduksi, pelelehan, penguapan, dan fotoablasi dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rezim interaksi berdasarkan perbandingan durasi pulsa terhadap waktu relaksasi termal.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu relaksasi termal tau_th ~ d^2 / (4 kappa); pemanasan lambat (CW/ms) vs penguapan (ns) vs ablasi dingin (fs); penyerapan optik hukum Beer-Lambert.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha (cm^-1); kedalaman penetrasi optik delta = 1/alpha; difusivitas termal kappa (m^2/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tau_p terhadap tau_th: jika tau_p &lt;&lt; tau_th, panas terkurung di zona serapan sehingga zona terpengaruh panas (HAZ) minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Material memiliki koefisien absorpsi alpha = 500 cm^-1 sehingga kedalaman penetrasi optik delta = 1/500 = 20 um (0,02 mm). Latihan: Sebutkan fraksi intensitas yang masih tersisa setelah menembus 20 um. Jawaban: 1/e ~ 36,8%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi hidrodinamika plasma penuh pada intensitas &gt; 10^14 W/cm^2.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2.3 mengulas interaksi cahaya dengan bahan padat dan serapan optik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih laser CO2 untuk memotong kaca kuarsa tanpa memeriksa pita serapannya.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Laser Safety Kelas 1 hingga 4</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan standar keselamatan optik internasional sebelum membahas aplikasi daya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan risiko bahaya mata dan kulit menurut batas emisi dapat diakses (AEL).</p>
  <h4>Poin bahasan</h4>
  <p>Kelas 1 (aman tertutup), 1M, 2 (laser tampak &lt; 1 mW refleks kedip), 2M, 3R, 3B (bahaya pantulan langsung/spekular), 4 (bahaya kulit, kebakaran, dan pantulan difus).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>AEL (Accessible Emission Limit); MPE (Maximum Permissible Exposure, W/cm^2 atau J/cm^2); OD (Optical Density kacamata pelindung).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kelas dan OD kacamata: OD = log10(H_0 / MPE) sesuai panjang gelombang operasi laser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser CW 532 nm menghasilkan daya 0,8 mW (di bawah 1 mW) tergolong Kelas 2 karena terlindungi refleks kedip 0,25 detik; sebaliknya laser pemotong fiber 1000 W adalah Kelas 4 yang mewajibkan ruang tertutup interlock. Latihan: Kelas laser mana yang mulai menimbulkan risiko kebakaran dan bahaya pantulan difus? Jawaban: Kelas 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit sertifikasi keselamatan fasilitas lokal atau prosedur medis klinis.</p>
  <h4>Keterkaitan</h4>
  <p>IEC 60825-1 dan ANSI Z136.1 (2022) menetapkan penggolongan resmi Kelas 1-4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kacamata pelindung laser hijau 532 nm saat bekerja dengan laser inframerah 1064 nm.</p>
  </details>
  <details>
  <summary><h3>E. Alur Pemilihan Sumber Laser untuk Aplikasi Spesifik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan spesifikasi target (ketebalan, reflektivitas, presisi) dengan tipe laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa pemilihan panjang gelombang, daya, dan gas bantu.</p>
  <h4>Poin bahasan</h4>
  <p>Logam baja/aluminium (laser fiber 1 um); akrilik/kayu/kain (laser CO2 10,6 um); kornea mata (excimer 193 nm / femtosecond 1040 nm); kulit vaskular (532 nm / 585 nm).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reflektivitas permukaan R(lambda); lebar garitan (kerf); laju alir gas bantu (O2, N2, udara tekan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan seleksi: (1) cocokkan lambda dengan puncak serapan target; (2) pilih tau_p sesuai batas HAZ; (3) tentukan daya rata-rata untuk target kecepatan kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memotong lembaran baja tahan karat 3 mm secara presisi tanpa oksidasi tepi, dipilih laser fiber 1064 nm daya 1500 W dengan gas bantu nitrogen bertekanan tinggi. Latihan: Mengapa laser CO2 10,6 um lebih disukai daripada fiber untuk memotong akrilik bening? Jawaban: Akrilik hampir transparan di 1064 nm tetapi menyerap kuat di 10,6 um.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain catu daya elektronik internal driver dioda laser.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 9-10 membandingkan karakteristik laser CO2, solid-state, fiber, dan excimer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah daya laser terus-menerus pada bahan yang memantulkan &gt; 90% sinar tanpa mengubah panjang gelombang.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 33</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pembagian 18 bab dari fisika pengolahan material hingga bedah medis dan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menavigasi empat blok kerja utama secara efisien.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Parameter &amp; Interaksi Material (Bab 1-5, 26 subbab); Blok II Pemotongan &amp; Pengelasan Laser (Bab 6-9, 20 subbab); Blok III Ablasi &amp; Kedokteran Laser (Bab 10-14, 25 subbab); Blok IV Laser Safety, Regulasi, &amp; Sintesis (Bab 15-18, 20 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Susunan 18 bab, 91 subbab (Bab 1: A-F; Bab 2-18: A-E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur singkat keselamatan &amp; medis: Bab 1.D -&gt; Bab 12 -&gt; Bab 13 -&gt; Bab 15 -&gt; Bab 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi bengkel fabrikasi logam dapat memprioritaskan Bab 1.B, Bab 6, Bab 7, Bab 8, dan Bab 15. Latihan: Bab mana yang membahas perhitungan OD kacamata pelindung laser? Jawaban: Bab 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manufaktur chip atau fotolitografi semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 14-15 melengkapi konteks jenis sumber laser industri dan medis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan sistem laser industri tanpa membaca protokol pengendalian teknis di Blok IV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Penyerapan Optik dan Hukum Beer-Lambert pada Target</h2></summary>
<p><strong>Catatan:</strong> Menghitung fraksi energi terserap pada logam, polimer, dan jaringan.</p>
  <details>
  <summary><h3>A. Hukum Beer-Lambert I(z) = I_0 (1 - R) e^(-alpha z)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.A: memisahkan pantulan permukaan R dan serapan dalam volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko hukum beer-lambert i(z) = i_0 (1 - r) e^(-alpha z) dalam kerangka penyerapan optik dan hukum beer-lambert pada target.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 2.A mengangkat memisahkan pantulan permukaan R dan serapan dalam volume dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur hukum beer-lambert i(z) = i_0 (1 - r) e^(-alpha z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 2.A: evaluasi memisahkan pantulan permukaan R dan serapan dalam volume pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinar 100 W mengenai logam dengan R = 0,60; hanya 40 W yang masuk ke bawah permukaan untuk diserap secara eksponensial. Latihan: Jika R naik ke 0,90 seperti tembaga di 10,6 um, berapa daya yang terserap? Jawaban: 10 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 2.A menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2.3; Svelto (2010), Bab 3 (Bab 2.A, hukum beer-lambert i(z) = i_0 (1 - r) e^(-alpha z)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam hukum beer-lambert i(z) = i_0 (1 - r) e^(-alpha z).</p>
  </details>
  <details>
  <summary><h3>B. Ketergantungan Reflektivitas Logam terhadap Panjang Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.B: perbandingan baja dan tembaga di 1 um vs 10,6 um.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip ketergantungan reflektivitas logam terhadap panjang gelombang pada konteks penyerapan optik dan hukum beer-lambert pada target.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 2.B: perbandingan baja dan tembaga di 1 um vs 10,6 um serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun ketergantungan reflektivitas logam terhadap panjang gelombang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 2.B: cocokkan panjang gelombang lewat perbandingan baja dan tembaga di 1 um vs 10,6 um.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aluminium memantulkan &gt; 95% cahaya 10,6 um tetapi menyerap lebih baik di rentang inframerah dekat 1 um dan UV. Latihan: Apa dampak pantulan balik tinggi terhadap optik resonator laser? Jawaban: Dapat merusak cermin atau serat pengirim bila tanpa isolator optik.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 2.B dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2.3; Svelto (2010), Bab 3 (Bab 2.B, ketergantungan reflektivitas logam terhadap panjang gelombang).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum ketergantungan reflektivitas logam terhadap panjang gelombang.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien Absorpsi Jaringan Biologis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.C: jendela terapeutik 600-1100 nm dan puncak serapan air 2,94 um.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter koefisien absorpsi jaringan biologis di dalam kajian penyerapan optik dan hukum beer-lambert pada target.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 2.C menyoroti jendela terapeutik 600-1100 nm dan puncak serapan air 2,94 um dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan koefisien absorpsi jaringan biologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 2.C: verifikasi satuan daya sebelum memakai jendela terapeutik 600-1100 nm dan puncak serapan air 2,94 um.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser Er:YAG 2940 nm diserap sangat kuat oleh air sehingga kedalaman penetrasinya hanya beberapa mikrometer, cocok untuk pengikisan kulit presisi. Latihan: Kromofor mana yang menjadi target utama laser bedah pembuluh darah? Jawaban: Oksihemoglobin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 2.C.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2.3; Svelto (2010), Bab 3 (Bab 2.C, koefisien absorpsi jaringan biologis).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada koefisien absorpsi jaringan biologis.</p>
  </details>
  <details>
  <summary><h3>D. Kedalaman Penetrasi Termal vs Penetrasi Optik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.D: perbandingan delta_opt = 1/alpha dan L_th = 2 sqrt(kappa t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode kedalaman penetrasi termal vs penetrasi optik untuk sistem penyerapan optik dan hukum beer-lambert pada target.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 2.D memuat perbandingan delta_opt = 1/alpha dan L_th = 2 sqrt(kappa t) beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan kedalaman penetrasi termal vs penetrasi optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 2.D: cek serapan lalu terapkan perbandingan delta_opt = 1/alpha dan L_th = 2 sqrt(kappa t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baja (kappa = 1,2e-5 m^2/s) yang dipanaskan 1 ms, difusi panas mencapai 0,22 mm, jauh lebih dalam daripada penetrasi optik nanometer logam. Latihan: Bagaimana cara memperkecil zona difusi panas pada material tipis? Jawaban: Memperpendek durasi pulsa ke skala pikodetik atau femtodetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 2.D terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2.3; Svelto (2010), Bab 3 (Bab 2.D, kedalaman penetrasi termal vs penetrasi optik).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di kedalaman penetrasi termal vs penetrasi optik.</p>
  </details>
  <details>
  <summary><h3>E. Efek Peningkatan Serapan Saat Material Mulai Meleleh</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.E: lonjakan absorptivitas drastis saat suhu melampaui titik leleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja efek peningkatan serapan saat material mulai meleleh sepanjang penyerapan optik dan hukum beer-lambert pada target.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 2.E ialah lonjakan absorptivitas drastis saat suhu melampaui titik leleh untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari efek peningkatan serapan saat material mulai meleleh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 2.E: hitung parameter lonjakan absorptivitas drastis saat suhu melampaui titik leleh dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika logam mulai menguap membentuk lubang kunci (keyhole), pantulan internal berganda menaikkan absorptivitas efektif mendekati 90%. Latihan: Mengapa memulai pemotongan (piercing) pada pelat mengilap sering paling lambat? Jawaban: Karena reflektivitas permukaan padat awal masih sangat tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 2.E tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2.3; Svelto (2010), Bab 3 (Bab 2.E, efek peningkatan serapan saat material mulai meleleh).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada efek peningkatan serapan saat material mulai meleleh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Laser Industri Utama: CO2, Fiber, dan Nd:YAG</h2></summary>
<p><strong>Catatan:</strong> Membandingkan efisiensi wall-plug, panjang gelombang, dan pengiriman berkas.</p>
  <details>
  <summary><h3>A. Laser CO2 (10,6 um) dan Karakteristiknya</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.A: efisiensi ~10-15% dengan pengiriman cermin terartikulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter laser co2 (10,6 um) dan karakteristiknya di dalam kajian laser industri utama: co2, fiber, dan nd:yag.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 3.A menyoroti efisiensi ~10-15% dengan pengiriman cermin terartikulasi dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan laser co2 (10,6 um) dan karakteristiknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 3.A: verifikasi satuan daya sebelum memakai efisiensi ~10-15% dengan pengiriman cermin terartikulasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser CO2 10,6 um tidak dapat dikirim lewat serat silika biasa karena diserap kaca, sehingga wajib menggunakan rangkaian cermin tembaga/molibdenum. Latihan: Material non-logam apa yang sangat cocok dipotong dengan laser CO2? Jawaban: Kayu, akrilik, karet, tekstil, dan kulit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 3.A.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 9-10; Silfvast (2008), Bab 14-15 (Bab 3.A, laser co2 (10,6 um) dan karakteristiknya).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di laser co2 (10,6 um) dan karakteristiknya.</p>
  </details>
  <details>
  <summary><h3>B. Laser Fiber Doped Ytterbium (1064-1070 nm)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.B: efisiensi listrik ke optik &gt; 30% dan kualitas berkas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode laser fiber doped ytterbium (1064-1070 nm) untuk sistem laser industri utama: co2, fiber, dan nd:yag.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 3.B memuat efisiensi listrik ke optik &gt; 30% dan kualitas berkas tinggi beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan laser fiber doped ytterbium (1064-1070 nm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 3.B: cek serapan lalu terapkan efisiensi listrik ke optik &gt; 30% dan kualitas berkas tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser fiber 2 kW hanya membutuhkan daya listrik sekitar 6 kW dibandingkan CO2 yang membutuhkan &gt; 15 kW, sekaligus bebas penyetelan cermin rutin. Latihan: Keuntungan utama panjang gelombang 1,07 um pada baja dan aluminium? Jawaban: Penyerapan logam lebih tinggi dan mudah disalurkan lewat serat fleksibel.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 3.B terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 9-10; Silfvast (2008), Bab 14-15 (Bab 3.B, laser fiber doped ytterbium (1064-1070 nm)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada laser fiber doped ytterbium (1064-1070 nm).</p>
  </details>
  <details>
  <summary><h3>C. Laser Solid-State Nd:YAG dan Harmonic Generation</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.C: penggandaan frekuensi ke hijau 532 nm dan UV 355 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja laser solid-state nd:yag dan harmonic generation sepanjang laser industri utama: co2, fiber, dan nd:yag.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 3.C ialah penggandaan frekuensi ke hijau 532 nm dan UV 355 nm untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari laser solid-state nd:yag dan harmonic generation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 3.C: hitung parameter penggandaan frekuensi ke hijau 532 nm dan UV 355 nm dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan kristal KTP atau LBO, laser Nd:YAG 1064 nm dikonversi menjadi 532 nm untuk menandai tembaga atau melakukan fotokoagulasi retina. Latihan: Mengapa laser UV 355 nm disebut cold marking pada plastik? Jawaban: Energi foton tinggi memutus ikatan kimia dengan kerusakan panas minimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 3.C tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 9-10; Silfvast (2008), Bab 14-15 (Bab 3.C, laser solid-state nd:yag dan harmonic generation).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam laser solid-state nd:yag dan harmonic generation.</p>
  </details>
  <details>
  <summary><h3>D. Laser Excimer (193 nm ArF dan 248 nm KrF)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.D: emisi UV dalam berpulsa nanodetik untuk bedah refraktif mata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko laser excimer (193 nm arf dan 248 nm krf) dalam kerangka laser industri utama: co2, fiber, dan nd:yag.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 3.D mengangkat emisi UV dalam berpulsa nanodetik untuk bedah refraktif mata dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur laser excimer (193 nm arf dan 248 nm krf).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 3.D: evaluasi emisi UV dalam berpulsa nanodetik untuk bedah refraktif mata pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi foton 193 nm sebesar 6,42 eV cukup untuk memutus langsung ikatan kovalen kolagen kornea secara presisi sub-mikrometer. Latihan: Apa keterbatasan operasional gas halogen pada laser excimer? Jawaban: Memerlukan penanganan tabung gas korosif dan pemeliharaan rutin.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 3.D menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 9-10; Silfvast (2008), Bab 14-15 (Bab 3.D, laser excimer (193 nm arf dan 248 nm krf)).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum laser excimer (193 nm arf dan 248 nm krf).</p>
  </details>
  <details>
  <summary><h3>E. Laser Ultrapendek (Pikodetik dan Femtodetik)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.E: teknik chirped pulse amplification dan pemrosesan minim HAZ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip laser ultrapendek (pikodetik dan femtodetik) pada konteks laser industri utama: co2, fiber, dan nd:yag.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 3.E: teknik chirped pulse amplification dan pemrosesan minim HAZ serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun laser ultrapendek (pikodetik dan femtodetik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 3.E: cocokkan panjang gelombang lewat teknik chirped pulse amplification dan pemrosesan minim HAZ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsa 200 fs berenergi 50 uJ menghasilkan daya puncak 250 MW yang langsung mengionisasi target sebelum panas sempat menyebar ke kisi sekitarnya. Latihan: Mengapa laser femtodetik dipilih untuk pemotongan stent medis? Jawaban: Tepi potongan bersih tanpa geram logam (burr) atau retakan mikro.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 3.E dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 9-10; Silfvast (2008), Bab 14-15 (Bab 3.E, laser ultrapendek (pikodetik dan femtodetik)).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada laser ultrapendek (pikodetik dan femtodetik).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pemanasan Permukaan dan Penguatan Termal Laser</h2></summary>
<p><strong>Catatan:</strong> Menganalisis perlakuan panas tanpa melelehkan substrat logam.</p>
  <details>
  <summary><h3>A. Pengerasan Permukaan Baja (Laser Hardening)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.A: pemanasan cepat di atas suhu austenitisasi lalu pendinginan mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja pengerasan permukaan baja (laser hardening) sepanjang pemanasan permukaan dan penguatan termal laser.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 4.A ialah pemanasan cepat di atas suhu austenitisasi lalu pendinginan mandiri untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari pengerasan permukaan baja (laser hardening).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 4.A: hitung parameter pemanasan cepat di atas suhu austenitisasi lalu pendinginan mandiri dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja karbon dipanaskan lokal hingga 950 derajat C dalam 0,05 s; konduksi panas cepat ke badan baja dingin membentuk lapisan martensit keras 0,5 mm tanpa air pendingin. Latihan: Keunggulan pengerasan laser dibanding tungku konvensional? Jawaban: Distorsi benda kerja minimal dan lokasi dapat dipilih sangat presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 4.A tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 4.A, pengerasan permukaan baja (laser hardening)).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum pengerasan permukaan baja (laser hardening).</p>
  </details>
  <details>
  <summary><h3>B. Laju Pemanasan dan Waktu Interaksi Berkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.B: relasi t_int = d_spot / v_scan untuk berkas bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko laju pemanasan dan waktu interaksi berkas dalam kerangka pemanasan permukaan dan penguatan termal laser.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 4.B mengangkat relasi t_int = d_spot / v_scan untuk berkas bergerak dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur laju pemanasan dan waktu interaksi berkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 4.B: evaluasi relasi t_int = d_spot / v_scan untuk berkas bergerak pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas diameter 2,0 mm dipindai pada v = 20 mm/s menghasilkan waktu interaksi t_int = 0,10 s. Latihan: Jika kecepatan pindai digandakan menjadi 40 mm/s, bagaimana kedalaman pengerasan? Jawaban: Mengecil karena waktu difusi panas berkurang.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 4.B menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 4.B, laju pemanasan dan waktu interaksi berkas).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada laju pemanasan dan waktu interaksi berkas.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Suhu Pirometer Inframerah</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.C: kontrol umpan balik daya tertutup agar permukaan tidak meleleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip pemantauan suhu pirometer inframerah pada konteks pemanasan permukaan dan penguatan termal laser.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 4.C: kontrol umpan balik daya tertutup agar permukaan tidak meleleh serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun pemantauan suhu pirometer inframerah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 4.C: cocokkan panjang gelombang lewat kontrol umpan balik daya tertutup agar permukaan tidak meleleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sensor pirometer membaca pancaran termal titik kerja dan menurunkan daya laser secara otomatis jika suhu mendekati 1400 derajat C. Latihan: Mengapa emisivitas permukaan harus dikalibrasi pada pirometer? Jawaban: Perbedaan oksidasi permukaan mengubah pembacaan suhu semu.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 4.C dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 4.C, pemantauan suhu pirometer inframerah).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di pemantauan suhu pirometer inframerah.</p>
  </details>
  <details>
  <summary><h3>D. Cladding Laser (Pelapisan Bubuk Logam)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.D: peleburan tipis serbuk paduan untuk memperbaiki komponen aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter cladding laser (pelapisan bubuk logam) di dalam kajian pemanasan permukaan dan penguatan termal laser.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 4.D menyoroti peleburan tipis serbuk paduan untuk memperbaiki komponen aus dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan cladding laser (pelapisan bubuk logam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 4.D: verifikasi satuan daya sebelum memakai peleburan tipis serbuk paduan untuk memperbaiki komponen aus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nozel koaksial menyemprotkan serbuk nikel/kobalt ke kolam leleh laser tipis guna membangun ulang permukaan poros turbin. Latihan: Apa kelebihan pengenceran rendah (low dilution) pada cladding laser? Jawaban: Sifat tahan aus lapisan paduan tidak rusak oleh logam dasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 4.D.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 4.D, cladding laser (pelapisan bubuk logam)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada cladding laser (pelapisan bubuk logam).</p>
  </details>
  <details>
  <summary><h3>E. Penandaan Warna dan Annealing Tanpa Pengikisan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.E: oksidasi terkendali pada baja tahan karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode penandaan warna dan annealing tanpa pengikisan untuk sistem pemanasan permukaan dan penguatan termal laser.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 4.E memuat oksidasi terkendali pada baja tahan karat beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan penandaan warna dan annealing tanpa pengikisan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 4.E: cek serapan lalu terapkan oksidasi terkendali pada baja tahan karat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengaturan fluence sedang mengubah ketebalan lapisan oksida tipis nanometer sehingga memantulkan warna interferensi tanpa merusak kehalusan permukaan alat bedah. Latihan: Mengapa penandaan annealing penting bagi instrumen medis? Jawaban: Tidak menciptakan celah kasar yang dapat menjebak bakteri.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 4.E terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 4.E, penandaan warna dan annealing tanpa pengikisan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam penandaan warna dan annealing tanpa pengikisan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengaruh Optik Fokus dan Gas Bantu</h2></summary>
<p><strong>Catatan:</strong> Mengoptimalkan lensa fokus, jarak kerja (standoff), dan aliran gas.</p>
  <details>
  <summary><h3>A. Pemilihan Panjang Fokus Lensa Pemotong</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.A: trade-off antara ukuran titik kecil dan kedalaman fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip pemilihan panjang fokus lensa pemotong pada konteks pengaruh optik fokus dan gas bantu.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 5.A: trade-off antara ukuran titik kecil dan kedalaman fokus serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun pemilihan panjang fokus lensa pemotong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 5.A: cocokkan panjang gelombang lewat trade-off antara ukuran titik kecil dan kedalaman fokus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lensa f = 127 mm memberi titik kecil untuk pelat tipis cepat, sedangkan lensa f = 190 mm memberi z_R lebih panjang untuk pelat baja tebal. Latihan: Mengapa lensa fokus terlalu pendek menyulitkan pemotongan pelat 15 mm? Jawaban: Karena berkas cepat melebar sebelum menembus dasar pelat.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 5.A dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 12 (Bab 5.A, pemilihan panjang fokus lensa pemotong).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada pemilihan panjang fokus lensa pemotong.</p>
  </details>
  <details>
  <summary><h3>B. Peran Gas Bantu Oksigen pada Baja Karbon</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.B: reaksi eksotermis oksidasi menambah energi pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter peran gas bantu oksigen pada baja karbon di dalam kajian pengaruh optik fokus dan gas bantu.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 5.B menyoroti reaksi eksotermis oksidasi menambah energi pemotongan dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan peran gas bantu oksigen pada baja karbon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 5.B: verifikasi satuan daya sebelum memakai reaksi eksotermis oksidasi menambah energi pemotongan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Oksigen melepaskan panas reaksi besi-oksigen sehingga kecepatan potong pelat 10 mm meningkat tajam dengan daya laser lebih rendah. Latihan: Kekurangan tepi potongan hasil gas bantu oksigen? Jawaban: Meninggalkan lapisan oksida gelap yang perlu dibersihkan sebelum pengecatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 5.B.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 12 (Bab 5.B, peran gas bantu oksigen pada baja karbon).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam peran gas bantu oksigen pada baja karbon.</p>
  </details>
  <details>
  <summary><h3>C. Peran Gas Bantu Nitrogen pada Stainless Steel</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.C: pemotongan bersih bebas oksida (fusion cutting).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode peran gas bantu nitrogen pada stainless steel untuk sistem pengaruh optik fokus dan gas bantu.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 5.C memuat pemotongan bersih bebas oksida (fusion cutting) beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan peran gas bantu nitrogen pada stainless steel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 5.C: cek serapan lalu terapkan pemotongan bersih bebas oksida (fusion cutting).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nitrogen tekanan tinggi 10-16 bar meniup logam cair secara mekanis murni keluar dari celah garitan sehingga tepi tetap mengilap. Latihan: Mengapa biaya operasional pemotongan nitrogen lebih tinggi? Jawaban: Memerlukan volume konsumsi gas nitrogen bertekanan tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 5.C terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 12 (Bab 5.C, peran gas bantu nitrogen pada stainless steel).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum peran gas bantu nitrogen pada stainless steel.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan Lensa Fokus dengan Jendela Pelindung</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.D: pencegahan percikan logam (spatter) merusak lensa mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja perlindungan lensa fokus dengan jendela pelindung sepanjang pengaruh optik fokus dan gas bantu.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 5.D ialah pencegahan percikan logam (spatter) merusak lensa mahal untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari perlindungan lensa fokus dengan jendela pelindung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 5.D: hitung parameter pencegahan percikan logam (spatter) merusak lensa mahal dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kaca pelindung berharga murah ditempatkan di bawah lensa fokus; bila percikan mengotori kaca, penyerapan termal lokal segera memicu retakan. Latihan: Apa tanda awal jendela pelindung mulai kotor saat produksi? Jawaban: Fokus bergeser akibat pemanasan termal (thermal lensing) dan muncul geram.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 5.D tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 12 (Bab 5.D, perlindungan lensa fokus dengan jendela pelindung).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada perlindungan lensa fokus dengan jendela pelindung.</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan Posisi Titik Fokus terhadap Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.E: posisi di permukaan, di dalam pelat, atau sedikit di atas pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko penyetelan posisi titik fokus terhadap permukaan dalam kerangka pengaruh optik fokus dan gas bantu.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 5.E mengangkat posisi di permukaan, di dalam pelat, atau sedikit di atas pelat dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur penyetelan posisi titik fokus terhadap permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 5.E: evaluasi posisi di permukaan, di dalam pelat, atau sedikit di atas pelat pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemotongan baja tahan karat dengan nitrogen, fokus biasanya ditempatkan di dalam ketebalan pelat (sekitar -1/3 hingga -2/3 ketebalan) agar celah lebar memudahkan tiupan gas. Latihan: Apa akibat jika titik fokus terlalu tinggi meleset jauh di atas pelat? Jawaban: Iradians turun dan kerf menjadi lebar dengan terak menempel di bawah.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 5.E menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 12 (Bab 5.E, penyetelan posisi titik fokus terhadap permukaan).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di penyetelan posisi titik fokus terhadap permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemotongan Laser (Laser Cutting)</h2></summary>
<p><strong>Catatan:</strong> Menganalisis neraca energi, lebar garitan (kerf), dan kualitas tepi potong.</p>
  <details>
  <summary><h3>A. Neraca Energi Pemotongan Laser</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.A: P_abs = v_cut t w_k rho (c_p Delta T + L_m + eta_v L_v).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode neraca energi pemotongan laser untuk sistem pemotongan laser (laser cutting).</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 6.A memuat P_abs = v_cut t w_k rho (c_p Delta T + L_m + eta_v L_v) beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan neraca energi pemotongan laser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 6.A: cek serapan lalu terapkan P_abs = v_cut t w_k rho (c_p Delta T + L_m + eta_v L_v).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memotong baja tebal t = 2 mm, kerf w_k = 0,15 mm, massa jenis 7850 kg/m^3, laju entalpi ~ 6 MJ/kg pada v = 0,05 m/s, daya terserap minimum sekitar 707 W. Latihan: Berapa kecepatan maksimum jika daya terserap dinaikkan dua kali? Jawaban: Hampir dua kali lipat dalam rezim efisiensi tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 6.A terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 6.A, neraca energi pemotongan laser).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada neraca energi pemotongan laser.</p>
  </details>
  <details>
  <summary><h3>B. Geometri Kerf, Taper, dan Kekasaran Striation</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.B: pembentukan garis alur vertikal periodik pada dinding potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja geometri kerf, taper, dan kekasaran striation sepanjang pemotongan laser (laser cutting).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 6.B ialah pembentukan garis alur vertikal periodik pada dinding potong untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari geometri kerf, taper, dan kekasaran striation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 6.B: hitung parameter pembentukan garis alur vertikal periodik pada dinding potong dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemotongan pulsa atau oksigen, interaksi dinamis kolam leleh dan aliran gas meninggalkan garis striation halus di sisi potongan. Latihan: Apa yang menyebabkan potongan berbentuk miring (taper)? Jawaban: Ketidakcocokan antara posisi fokus dengan ketebalan pelat.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 6.B tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 6.B, geometri kerf, taper, dan kekasaran striation).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di geometri kerf, taper, dan kekasaran striation.</p>
  </details>
  <details>
  <summary><h3>C. Pemotongan Sublimasi untuk Kayu dan Akrilik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.C: penguapan langsung tanpa fase cair dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko pemotongan sublimasi untuk kayu dan akrilik dalam kerangka pemotongan laser (laser cutting).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 6.C mengangkat penguapan langsung tanpa fase cair dominan dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur pemotongan sublimasi untuk kayu dan akrilik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 6.C: evaluasi penguapan langsung tanpa fase cair dominan pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser CO2 memotong akrilik bening menghasilkan tepi bening mengilap seperti dipoles api karena permukaan sempat meleleh tipis lalu membeku halus. Latihan: Mengapa ventilasi pembuangan asap wajib ada saat memotong PVC? Jawaban: Pembakaran PVC melepaskan gas asam klorida beracun dan korosif.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 6.C menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 6.C, pemotongan sublimasi untuk kayu dan akrilik).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada pemotongan sublimasi untuk kayu dan akrilik.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Piercing Tanpa Percikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.D: pulsa ramping naik sebelum gerak potong dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip strategi piercing tanpa percikan pada konteks pemotongan laser (laser cutting).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 6.D: pulsa ramping naik sebelum gerak potong dimulai serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun strategi piercing tanpa percikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 6.D: cocokkan panjang gelombang lewat pulsa ramping naik sebelum gerak potong dimulai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memakai daya pulsa rendah selama 0,2 s mengurangi ledakan logam cair yang dapat menyumbat nozel atau merusak jendela optik. Latihan: Berapa jarak aman nozel dari pelat selama pemotongan presisi? Jawaban: Biasanya dijaga konstan sekitar 0,5-1,5 mm dengan sensor kapasitif.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 6.D dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 6.D, strategi piercing tanpa percikan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam strategi piercing tanpa percikan.</p>
  </details>
  <details>
  <summary><h3>E. Kendali Kualitas: Geram (Dross) dan Lebar HAZ</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.E: diagnosis cepat cacat potongan logam di lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter kendali kualitas: geram (dross) dan lebar haz di dalam kajian pemotongan laser (laser cutting).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 6.E menyoroti diagnosis cepat cacat potongan logam di lantai pabrik dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan kendali kualitas: geram (dross) dan lebar haz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 6.E: verifikasi satuan daya sebelum memakai diagnosis cepat cacat potongan logam di lantai pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dross mengeras menempel di tepi bawah baja tahan karat, solusinya biasanya menaikkan tekanan nitrogen atau menurunkan sedikit kecepatan potong. Latihan: Apa indikasi warna kebiruan pada tepi potongan baja? Jawaban: Akumulasi panas berlebih (kecepatan potong terlalu lambat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 6.E.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 6.E, kendali kualitas: geram (dross) dan lebar haz).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum kendali kualitas: geram (dross) dan lebar haz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengelasan Laser (Laser Welding)</h2></summary>
<p><strong>Catatan:</strong> Membandingkan mode konduksi dangkal dan mode keyhole penetrasi dalam.</p>
  <details>
  <summary><h3>A. Pengelasan Mode Konduksi vs Mode Keyhole</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.A: ambang intensitas sekitar 10^6 W/cm^2 untuk pembentukan uap lubang kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko pengelasan mode konduksi vs mode keyhole dalam kerangka pengelasan laser (laser welding).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 7.A mengangkat ambang intensitas sekitar 10^6 W/cm^2 untuk pembentukan uap lubang kunci dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur pengelasan mode konduksi vs mode keyhole.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 7.A: evaluasi ambang intensitas sekitar 10^6 W/cm^2 untuk pembentukan uap lubang kunci pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di bawah 10^5 W/cm^2 las bersifat dangkal dan lebar (rasio aspek &lt; 1); di atas 10^6 W/cm^2 terbentuk lubang uap sempit dengan penetrasi dalam (rasio &gt; 5). Latihan: Apa risiko utama las mode keyhole jika kolam leleh kolaps? Jawaban: Terperangkapnya gelembung gas membentuk porositas internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 7.A menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 7.A, pengelasan mode konduksi vs mode keyhole).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam pengelasan mode konduksi vs mode keyhole.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Penetrasi dan Kecepatan Tinggi Las Otomotif</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.B: sambungan bodi mobil dan tab baterai kendaraan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip rasio penetrasi dan kecepatan tinggi las otomotif pada konteks pengelasan laser (laser welding).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 7.B: sambungan bodi mobil dan tab baterai kendaraan listrik serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun rasio penetrasi dan kecepatan tinggi las otomotif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 7.B: cocokkan panjang gelombang lewat sambungan bodi mobil dan tab baterai kendaraan listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser fiber 4 kW mampu mengelas baja 2 mm dengan kecepatan &gt; 6 m/menit dengan distorsi termal jauh di bawah las busur MIG/TIG. Latihan: Mengapa las laser populer untuk pengelasan sel baterai litium? Jawaban: Energi lokal tinggi meminimalkan pemanasan pada elektrolit sensitif.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 7.B dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 7.B, rasio penetrasi dan kecepatan tinggi las otomotif).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum rasio penetrasi dan kecepatan tinggi las otomotif.</p>
  </details>
  <details>
  <summary><h3>C. Gas Pelindung (Shielding Gas) dan Plume Plasma</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.C: helium/argon untuk mencegah oksidasi dan menyerap percikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter gas pelindung (shielding gas) dan plume plasma di dalam kajian pengelasan laser (laser welding).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 7.C menyoroti helium/argon untuk mencegah oksidasi dan menyerap percikan dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan gas pelindung (shielding gas) dan plume plasma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 7.C: verifikasi satuan daya sebelum memakai helium/argon untuk mencegah oksidasi dan menyerap percikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pengelasan daya tinggi, uap logam panas dapat membentuk plume yang menyerap sebagian berkas laser sehingga gas pelindung membantu meniup plume tersebut. Latihan: Gas mana yang memiliki energi ionisasi tertinggi untuk menekan plasma? Jawaban: Helium.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 7.C.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 7.C, gas pelindung (shielding gas) dan plume plasma).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada gas pelindung (shielding gas) dan plume plasma.</p>
  </details>
  <details>
  <summary><h3>D. Pengelasan Logam Tak Sejenis (Tembaga-Aluminium)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.D: osilasi berkas (wobble) untuk mengendalikan senyawa intermetalik rapuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode pengelasan logam tak sejenis (tembaga-aluminium) untuk sistem pengelasan laser (laser welding).</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 7.D memuat osilasi berkas (wobble) untuk mengendalikan senyawa intermetalik rapuh beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan pengelasan logam tak sejenis (tembaga-aluminium).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 7.D: cek serapan lalu terapkan osilasi berkas (wobble) untuk mengendalikan senyawa intermetalik rapuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknik pemindaian lingkaran kecil (wobble) memperbaiki stabilitas celah dan meratakan pencampuran paduan. Latihan: Apa cacat umum pada sambungan aluminium akibat penguapan magnesium? Jawaban: Porositas dan retak panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 7.D terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 7.D, pengelasan logam tak sejenis (tembaga-aluminium)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di pengelasan logam tak sejenis (tembaga-aluminium).</p>
  </details>
  <details>
  <summary><h3>E. Pengelasan Laser Plastik Transmisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.E: laser menembus lapisan atas bening dan diserap lapisan bawah gelap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja pengelasan laser plastik transmisi sepanjang pengelasan laser (laser welding).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 7.E ialah laser menembus lapisan atas bening dan diserap lapisan bawah gelap untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari pengelasan laser plastik transmisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 7.E: hitung parameter laser menembus lapisan atas bening dan diserap lapisan bawah gelap dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser dioda 808-980 nm menyambung komponen perangkat medis plastik secara hermetis tanpa serpihan gesek. Latihan: Syarat optik utama untuk pengelasan plastik transmisi? Jawaban: Bagian atas transparan sementara bagian bawah menyerap panjang gelombang laser.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 7.E tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 7.E, pengelasan laser plastik transmisi).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada pengelasan laser plastik transmisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ablasi Laser dan Pemesinan Mikro Presisi</h2></summary>
<p><strong>Catatan:</strong> Menganalisis pengikisan terkendali skala mikrometer menggunakan pulsa singkat.</p>
  <details>
  <summary><h3>A. Ambang Fluence Ablasi (F_th)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.A: model logaritmik kedalaman ablasi L = (1/alpha) ln(F / F_th).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter ambang fluence ablasi (f_th) di dalam kajian ablasi laser dan pemesinan mikro presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 8.A menyoroti model logaritmik kedalaman ablasi L = (1/alpha) ln(F / F_th) dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan ambang fluence ablasi (f_th).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 8.A: verifikasi satuan daya sebelum memakai model logaritmik kedalaman ablasi L = (1/alpha) ln(F / F_th).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika F_th = 0,5 J/cm^2 dan alpha = 2000 cm^-1 (1/alpha = 5 um), fluence 2,5 J/cm^2 mengikis sekitar 5 x ln(5) = 8,05 um per pulsa. Latihan: Apa yang terjadi jika fluence dijaga di bawah ambang F_th? Jawaban: Hanya timbul pemanasan atau modifikasi permukaan tanpa pengikisan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 8.A.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 8.A, ambang fluence ablasi (f_th)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di ambang fluence ablasi (f_th).</p>
  </details>
  <details>
  <summary><h3>B. Ablasi Nanodetik vs Ablasi Femtodetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.B: perbandingan lelehan tepi dan zona panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode ablasi nanodetik vs ablasi femtodetik untuk sistem ablasi laser dan pemesinan mikro presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 8.B memuat perbandingan lelehan tepi dan zona panas beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan ablasi nanodetik vs ablasi femtodetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 8.B: cek serapan lalu terapkan perbandingan lelehan tepi dan zona panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pulsa nanodetik, konduksi panas sempat melelehkan dinding lubang; pada pulsa femtodetik, elektron menyerap energi dan langsung menguapkan kisi sebelum panas menyebar. Latihan: Mengapa ablasi femtodetik sering disebut ablasi dingin? Jawaban: Energi terlepas sebagai uap/plasma dengan pemanasan substrat sangat rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 8.B terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 8.B, ablasi nanodetik vs ablasi femtodetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada ablasi nanodetik vs ablasi femtodetik.</p>
  </details>
  <details>
  <summary><h3>C. Pengeboran Lubang Mikro (Laser Drilling)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.C: teknik percussion, trepanning, dan helical drilling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja pengeboran lubang mikro (laser drilling) sepanjang ablasi laser dan pemesinan mikro presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 8.C ialah teknik percussion, trepanning, dan helical drilling untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari pengeboran lubang mikro (laser drilling).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 8.C: hitung parameter teknik percussion, trepanning, dan helical drilling dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lubang pendingin bilah turbin pesawat diameter 0,3 mm dibor menggunakan rangkaian pulsa laser dengan rasio kedalaman terhadap diameter &gt; 10. Latihan: Teknik mana yang menghasilkan kebulatan lubang terbaik? Jawaban: Trepanning atau helical drilling.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 8.C tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 8.C, pengeboran lubang mikro (laser drilling)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam pengeboran lubang mikro (laser drilling).</p>
  </details>
  <details>
  <summary><h3>D. Teksturisasi Permukaan Laser (LIPSS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.D: pembentukan pola mikro/nano hidrofobik atau anti-refleksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko teksturisasi permukaan laser (lipss) dalam kerangka ablasi laser dan pemesinan mikro presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 8.D mengangkat pembentukan pola mikro/nano hidrofobik atau anti-refleksi dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur teksturisasi permukaan laser (lipss).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 8.D: evaluasi pembentukan pola mikro/nano hidrofobik atau anti-refleksi pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemindaian laser ultrapendek menciptakan struktur gelombang periodik yang meniru permukaan daun teratai sehingga air tidak membasahi logam. Latihan: Aplikasi praktis permukaan anti-refleksi buatan laser? Jawaban: Meningkatkan serapan cahaya pada sel surya dan sensor optik.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 8.D menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 8.D, teksturisasi permukaan laser (lipss)).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum teksturisasi permukaan laser (lipss).</p>
  </details>
  <details>
  <summary><h3>E. Pembersihan Laser (Laser Cleaning)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.E: penguapan karat dan cat tanpa mengikis logam dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip pembersihan laser (laser cleaning) pada konteks ablasi laser dan pemesinan mikro presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 8.E: penguapan karat dan cat tanpa mengikis logam dasar serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun pembersihan laser (laser cleaning).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 8.E: cocokkan panjang gelombang lewat penguapan karat dan cat tanpa mengikis logam dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena ambang ablasi lapisan oksida karat lebih rendah dari logam baja murni, pulsa laser selektif membersihkan permukaan secara ramah lingkungan. Latihan: Keunggulan utama pembersihan laser dibanding sandblasting? Jawaban: Tanpa limbah media pasir abrasif.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 8.E dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 1 (Bab 8.E, pembersihan laser (laser cleaning)).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada pembersihan laser (laser cleaning).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Interaksi Laser dengan Jaringan Biologis</h2></summary>
<p><strong>Catatan:</strong> Memetakan lima mekanisme fotomedis dari fotokimia hingga fotoablasi.</p>
  <details>
  <summary><h3>A. Spektrum Mekanisme Fotobiologis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.A: fotokimia, fototermal, fotoablasi, plasma-induced, dan fotodisrupsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja spektrum mekanisme fotobiologis sepanjang interaksi laser dengan jaringan biologis.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 9.A ialah fotokimia, fototermal, fotoablasi, plasma-induced, dan fotodisrupsi untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari spektrum mekanisme fotobiologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 9.A: hitung parameter fotokimia, fototermal, fotoablasi, plasma-induced, dan fotodisrupsi dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terapi fotodinamik (PDT) bekerja pada intensitas rendah durasi panjang (fotokimia); bedah retina YAG Q-switch bekerja pada pulsa nanodetik berdaya puncak sangat tinggi (fotodisrupsi). Latihan: Mekanisme mana yang memanfaatkan ikatan kimia terputus langsung oleh foton UV? Jawaban: Fotoablasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 9.A tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2; Svelto (2010), Bab 12 (Bab 9.A, spektrum mekanisme fotobiologis).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum spektrum mekanisme fotobiologis.</p>
  </details>
  <details>
  <summary><h3>B. Efek Fototermal: Hipertermia, Koagulasi, Vaporisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.B: pemetaan suhu 42 C, 60 C, dan 100 C pada jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko efek fototermal: hipertermia, koagulasi, vaporisasi dalam kerangka interaksi laser dengan jaringan biologis.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 9.B mengangkat pemetaan suhu 42 C, 60 C, dan 100 C pada jaringan dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur efek fototermal: hipertermia, koagulasi, vaporisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 9.B: evaluasi pemetaan suhu 42 C, 60 C, dan 100 C pada jaringan pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 60-65 derajat C protein mengalami denaturasi dan pembuluh darah menutup (koagulasi); di atas 100 derajat C air menguap cepat memotong jaringan. Latihan: Apa keuntungan tambahan memotong jaringan dengan efek koagulasi? Jawaban: Perdarahan minimal karena pembuluh kapiler kecil langsung menutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 9.B menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2; Svelto (2010), Bab 12 (Bab 9.B, efek fototermal: hipertermia, koagulasi, vaporisasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada efek fototermal: hipertermia, koagulasi, vaporisasi.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Selective Photothermolysis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.C: memilih lambda target kromofor dan tau_p &lt;= waktu relaksasi termal target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip konsep selective photothermolysis pada konteks interaksi laser dengan jaringan biologis.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 9.C: memilih lambda target kromofor dan tau_p &lt;= waktu relaksasi termal target serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun konsep selective photothermolysis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 9.C: cocokkan panjang gelombang lewat memilih lambda target kromofor dan tau_p &lt;= waktu relaksasi termal target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penghapusan tanda lahir merah, laser 585 nm berpulsa 0,45 ms memanaskan pembuluh darah tanpa membakar epidermis sekitar. Latihan: Mengapa kulit gelap memerlukan perhatian ekstra saat laser pigmen? Jawaban: Karena kandungan melanin epidermis lebih tinggi ikut menyerap energi.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 9.C dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2; Svelto (2010), Bab 12 (Bab 9.C, konsep selective photothermolysis).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di konsep selective photothermolysis.</p>
  </details>
  <details>
  <summary><h3>D. Fotoablasi Kornea Tanpa Panas Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.D: pemotongan presisi lapisan stroma kornea.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter fotoablasi kornea tanpa panas berlebih di dalam kajian interaksi laser dengan jaringan biologis.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 9.D menyoroti pemotongan presisi lapisan stroma kornea dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan fotoablasi kornea tanpa panas berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 9.D: verifikasi satuan daya sebelum memakai pemotongan presisi lapisan stroma kornea.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Excimer 193 nm mengikis lapisan tipis sekitar 0,25 um per pulsa dengan kerusakan termal di tepi kurang dari 1 um. Latihan: Mengapa laser 193 nm tidak menembus masuk merusak lensa atau retina? Jawaban: Karena seluruh energinya terserap kuat di lapisan permukaan kornea.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 9.D.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2; Svelto (2010), Bab 12 (Bab 9.D, fotoablasi kornea tanpa panas berlebih).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada fotoablasi kornea tanpa panas berlebih.</p>
  </details>
  <details>
  <summary><h3>E. Fotodisrupsi dan Gelombang Kejut Plasma</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.E: aplikasi laser Nd:YAG pada kapsulotomi pascakatarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode fotodisrupsi dan gelombang kejut plasma untuk sistem interaksi laser dengan jaringan biologis.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 9.E memuat aplikasi laser Nd:YAG pada kapsulotomi pascakatarak beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan fotodisrupsi dan gelombang kejut plasma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 9.E: cek serapan lalu terapkan aplikasi laser Nd:YAG pada kapsulotomi pascakatarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fokus tajam membentuk gelembung plasma mikroskopik yang memotong membran keruh tanpa membuka sayatan luar bola mata. Latihan: Faktor risiko utama fotodisrupsi jika fokus meleset ke belakang? Jawaban: Gelombang kejut dapat merusak lensa implan intraokular.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 9.E terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 2; Svelto (2010), Bab 12 (Bab 9.E, fotodisrupsi dan gelombang kejut plasma).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam fotodisrupsi dan gelombang kejut plasma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Bedah Laser Mata (Oftalmologi)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan prosedur refraktif, fotokoagulasi retina, dan kapsulotomi.</p>
  <details>
  <summary><h3>A. PRK dan LASIK Berbasis Laser Excimer 193 nm</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.A: perubahan kelengkungan kornea untuk mengoreksi miopia dan hiperopia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip prk dan lasik berbasis laser excimer 193 nm pada konteks bedah laser mata (oftalmologi).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 10.A: perubahan kelengkungan kornea untuk mengoreksi miopia dan hiperopia serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun prk dan lasik berbasis laser excimer 193 nm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 10.A: cocokkan panjang gelombang lewat perubahan kelengkungan kornea untuk mengoreksi miopia dan hiperopia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengikis bagian tengah kornea sebanyak beberapa puluh mikrometer mendatarkan kurva fokus sehingga bayangan jatuh tepat di retina. Latihan: Apa peran laser femtodetik pada prosedur LASIK modern? Jawaban: Membuat sayatan flap kornea secara presisi tanpa pisau mekanis (mikrokeratom).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 10.A dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 10.A, prk dan lasik berbasis laser excimer 193 nm).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada prk dan lasik berbasis laser excimer 193 nm.</p>
  </details>
  <details>
  <summary><h3>B. SMILE (Small Incision Lenticule Extraction)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.B: pembentukan lentikula internal dengan laser femtodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter smile (small incision lenticule extraction) di dalam kajian bedah laser mata (oftalmologi).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 10.B menyoroti pembentukan lentikula internal dengan laser femtodetik dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan smile (small incision lenticule extraction).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 10.B: verifikasi satuan daya sebelum memakai pembentukan lentikula internal dengan laser femtodetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa membuat flap penuh, laser femtodetik memahat lensa tipis di dalam stroma lalu dikeluarkan melalui sayatan mikro 2-4 mm. Latihan: Keunggulan biomekanis utama SMILE dibandingkan LASIK? Jawaban: Serat saraf permukaan kornea lebih banyak terlindungi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 10.B.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 10.B, smile (small incision lenticule extraction)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam smile (small incision lenticule extraction).</p>
  </details>
  <details>
  <summary><h3>C. Fotokoagulasi Retina (Laser Hijau 532 nm)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.C: penutupan kebocoran pembuluh darah pada retinopati diabetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode fotokoagulasi retina (laser hijau 532 nm) untuk sistem bedah laser mata (oftalmologi).</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 10.C memuat penutupan kebocoran pembuluh darah pada retinopati diabetik beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan fotokoagulasi retina (laser hijau 532 nm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 10.C: cek serapan lalu terapkan penutupan kebocoran pembuluh darah pada retinopati diabetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cahaya 532 nm menembus kornea dan lensa yang transparan lalu diserap kuat oleh pigmen retina dan hemoglobin. Latihan: Mengapa laser CO2 tidak dapat dipakai untuk fotokoagulasi retina? Jawaban: Karena diserap habis di permukaan depan kornea.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 10.C terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 10.C, fotokoagulasi retina (laser hijau 532 nm)).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum fotokoagulasi retina (laser hijau 532 nm).</p>
  </details>
  <details>
  <summary><h3>D. Kapsulotomi Laser Nd:YAG (1064 nm Q-Switched)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.D: membersihkan kekeruhan kapsul belakang pascaoperasi katarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja kapsulotomi laser nd:yag (1064 nm q-switched) sepanjang bedah laser mata (oftalmologi).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 10.D ialah membersihkan kekeruhan kapsul belakang pascaoperasi katarak untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari kapsulotomi laser nd:yag (1064 nm q-switched).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 10.D: hitung parameter membersihkan kekeruhan kapsul belakang pascaoperasi katarak dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsa tunggal berdurasi beberapa nanodetik memicu pemecahan optik tepat di selaput keruh tanpa memanaskan cairan mata. Latihan: Berapa orde energi pulsa tipikal kapsulotomi Nd:YAG? Jawaban: Sekitar 1-3 mJ per pulsa.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 10.D tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 10.D, kapsulotomi laser nd:yag (1064 nm q-switched)).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada kapsulotomi laser nd:yag (1064 nm q-switched).</p>
  </details>
  <details>
  <summary><h3>E. Pelacakan Gerak Mata dalam Bedah</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.E: penyelarasan posisi tembakan ratusan kali per detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko pelacakan gerak mata dalam bedah dalam kerangka bedah laser mata (oftalmologi).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 10.E mengangkat penyelarasan posisi tembakan ratusan kali per detik dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur pelacakan gerak mata dalam bedah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 10.E: evaluasi penyelarasan posisi tembakan ratusan kali per detik pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena mata melakukan gerakan mikrosakadik tak sadar, sistem pelacak menghentikan atau menggeser pulsa secara instan jika pupil bergeser. Latihan: Mengapa kontrol kelembapan ruang bedah excimer ketat? Jawaban: Perubahan hidrasi kornea memengaruhi laju ablasi per pulsa.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 10.E menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 10.E, pelacakan gerak mata dalam bedah).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di pelacakan gerak mata dalam bedah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Bedah Laser Kulit (Dermatologi dan Estetika)</h2></summary>
<p><strong>Catatan:</strong> Mengkaji resurfacing kulit, penghapusan tato, dan terapi vaskular.</p>
  <details>
  <summary><h3>A. Resurfacing Kulit Ablatif (CO2 dan Er:YAG)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.A: peremajaan kolagen melalui pengikisan epidermis terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode resurfacing kulit ablatif (co2 dan er:yag) untuk sistem bedah laser kulit (dermatologi dan estetika).</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 11.A memuat peremajaan kolagen melalui pengikisan epidermis terkendali beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan resurfacing kulit ablatif (co2 dan er:yag).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 11.A: cek serapan lalu terapkan peremajaan kolagen melalui pengikisan epidermis terkendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser fraksional menembakkan ratusan kolom mikro sehingga menyisakan jaringan sehat di antaranya untuk mempercepat penyembuhan. Latihan: Perbedaan utama CO2 vs Er:YAG pada resurfacing? Jawaban: CO2 memberi efek koagulasi panas lebih dalam, Er:YAG lebih presisi dengan panas lebih tipis.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 11.A terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 11.A, resurfacing kulit ablatif (co2 dan er:yag)).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada resurfacing kulit ablatif (co2 dan er:yag).</p>
  </details>
  <details>
  <summary><h3>B. Penghapusan Tato dengan Laser Q-Switched dan Pikodetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.B: fragmentasi partikel tinta menjadi fragmen mikro untuk dibersihkan makrofag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja penghapusan tato dengan laser q-switched dan pikodetik sepanjang bedah laser kulit (dermatologi dan estetika).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 11.B ialah fragmentasi partikel tinta menjadi fragmen mikro untuk dibersihkan makrofag untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari penghapusan tato dengan laser q-switched dan pikodetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 11.B: hitung parameter fragmentasi partikel tinta menjadi fragmen mikro untuk dibersihkan makrofag dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tinta hitam menyerap lebar di 1064 nm sedangkan tinta merah lebih efektif ditarget menggunakan 532 nm. Latihan: Mengapa diperlukan beberapa sesi berjarak minggu untuk menghilangkan tato? Jawaban: Memberi waktu sistem imun tubuh membersihkan pecahan pigmen.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 11.B tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 11.B, penghapusan tato dengan laser q-switched dan pikodetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di penghapusan tato dengan laser q-switched dan pikodetik.</p>
  </details>
  <details>
  <summary><h3>C. Penghilangan Rambut Berbasis Fototermolisis Melanin</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.C: laser diode 808 nm, alexandrite 755 nm, dan Nd:YAG 1064 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko penghilangan rambut berbasis fototermolisis melanin dalam kerangka bedah laser kulit (dermatologi dan estetika).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 11.C mengangkat laser diode 808 nm, alexandrite 755 nm, dan Nd:YAG 1064 nm dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur penghilangan rambut berbasis fototermolisis melanin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 11.C: evaluasi laser diode 808 nm, alexandrite 755 nm, dan Nd:YAG 1064 nm pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsa milidetik yang cukup panjang memungkinkan panas berdifusi dari batang rambut ke sel induk folikel tanpa membakar kulit. Latihan: Panjang gelombang mana yang paling aman untuk tipe kulit lebih gelap? Jawaban: Nd:YAG 1064 nm karena serapan melanin epidermis lebih rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 11.C menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 11.C, penghilangan rambut berbasis fototermolisis melanin).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada penghilangan rambut berbasis fototermolisis melanin.</p>
  </details>
  <details>
  <summary><h3>D. Terapi Lesi Vaskular dan Pembuluh Darah Halus</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.D: penargetan oksihemoglobin dengan pulsed dye laser 585-595 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip terapi lesi vaskular dan pembuluh darah halus pada konteks bedah laser kulit (dermatologi dan estetika).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 11.D: penargetan oksihemoglobin dengan pulsed dye laser 585-595 nm serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun terapi lesi vaskular dan pembuluh darah halus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 11.D: cocokkan panjang gelombang lewat penargetan oksihemoglobin dengan pulsed dye laser 585-595 nm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyerapan selektif oleh darah dalam kapiler merusak dinding pembuluh secara halus hingga terserap kembali oleh tubuh. Latihan: Peran pendinginan kulit kriogen saat terapi dermatologi? Jawaban: Melindungi lapisan epidermis dari luka bakar termal.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 11.D dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 11.D, terapi lesi vaskular dan pembuluh darah halus).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam terapi lesi vaskular dan pembuluh darah halus.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Asap Bedah Laser (Laser Plume)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.E: bahaya partikel halus aerosol biologis dan bau karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter pengendalian asap bedah laser (laser plume) di dalam kajian bedah laser kulit (dermatologi dan estetika).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 11.E menyoroti bahaya partikel halus aerosol biologis dan bau karbon dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan pengendalian asap bedah laser (laser plume).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 11.E: verifikasi satuan daya sebelum memakai bahaya partikel halus aerosol biologis dan bau karbon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alat penghisap asap (smoke evacuator) berfilter ULPA wajib ditempatkan dekat titik kerja selama ablasi kulit. Latihan: Mengapa masker bedah biasa tidak cukup menyaring asap laser? Jawaban: Ukuran partikel sub-mikrometer dapat menembus pori masker biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 11.E.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; ANSI Z136.1 (2022) (Bab 11.E, pengendalian asap bedah laser (laser plume)).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum pengendalian asap bedah laser (laser plume).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi Medis Lain: Jaringan Lunak, Gigi, dan PDT</h2></summary>
<p><strong>Catatan:</strong> Memperluas wawasan ke urologi, kedokteran gigi, dan onkologi fotodinamik.</p>
  <details>
  <summary><h3>A. Litotripsi Batu Ginjal Menggunakan Holmium:YAG</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.A: pengiriman lewat serat fleksibel tipis dalam endoskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko litotripsi batu ginjal menggunakan holmium:yag dalam kerangka aplikasi medis lain: jaringan lunak, gigi, dan pdt.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 12.A mengangkat pengiriman lewat serat fleksibel tipis dalam endoskop dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur litotripsi batu ginjal menggunakan holmium:yag.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 12.A: evaluasi pengiriman lewat serat fleksibel tipis dalam endoskop pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pulsa Ho:YAG diserap kuat oleh air membentuk gelembung uap dan memecah batu ginjal menjadi debu halus yang mudah keluar. Latihan: Mengapa panjang gelombang 2,1 um aman terhadap dinding saluran kemih? Jawaban: Kedalaman penetrasinya di air sangat dangkal (&lt; 0,5 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 12.A menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 15; Svelto (2010), Bab 12 (Bab 12.A, litotripsi batu ginjal menggunakan holmium:yag).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam litotripsi batu ginjal menggunakan holmium:yag.</p>
  </details>
  <details>
  <summary><h3>B. Laser Kedokteran Gigi (Erbium dan Diode)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.B: preparasi jaringan keras gigi tanpa getaran bor mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip laser kedokteran gigi (erbium dan diode) pada konteks aplikasi medis lain: jaringan lunak, gigi, dan pdt.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 12.B: preparasi jaringan keras gigi tanpa getaran bor mekanis serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun laser kedokteran gigi (erbium dan diode).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 12.B: cocokkan panjang gelombang lewat preparasi jaringan keras gigi tanpa getaran bor mekanis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Er:YAG 2940 nm diserap air dan hidroksiapatit email gigi sehingga mengurangi nyeri dan kebisingan bagi pasien. Latihan: Apa kegunaan laser dioda berdaya rendah pada jaringan lunak gusi? Jawaban: Pemotongan frenulektomi dan penghentian perdarahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 12.B dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 15; Svelto (2010), Bab 12 (Bab 12.B, laser kedokteran gigi (erbium dan diode)).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum laser kedokteran gigi (erbium dan diode).</p>
  </details>
  <details>
  <summary><h3>C. Terapi Fotodinamik (PDT) untuk Kanker Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.C: aktivasi obat fotosensitizer untuk menghasilkan oksigen singlet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter terapi fotodinamik (pdt) untuk kanker permukaan di dalam kajian aplikasi medis lain: jaringan lunak, gigi, dan pdt.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 12.C menyoroti aktivasi obat fotosensitizer untuk menghasilkan oksigen singlet dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan terapi fotodinamik (pdt) untuk kanker permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 12.C: verifikasi satuan daya sebelum memakai aktivasi obat fotosensitizer untuk menghasilkan oksigen singlet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser daya rendah tidak membakar jaringan secara termal melainkan memicu reaksi kimia beracun khusus di dalam sel tumor. Latihan: Mengapa pasien PDT harus menghindari cahaya matahari terang setelah terapi? Jawaban: Obat fotosensitizer masih aktif di kulit selama beberapa hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 12.C.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 15; Svelto (2010), Bab 12 (Bab 12.C, terapi fotodinamik (pdt) untuk kanker permukaan).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada terapi fotodinamik (pdt) untuk kanker permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Endovenous Laser Ablation (EVLA) untuk Varises</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.D: penutupan vena bermasalah dari dalam pembuluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode endovenous laser ablation (evla) untuk varises untuk sistem aplikasi medis lain: jaringan lunak, gigi, dan pdt.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 12.D memuat penutupan vena bermasalah dari dalam pembuluh beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan endovenous laser ablation (evla) untuk varises.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 12.D: cek serapan lalu terapkan penutupan vena bermasalah dari dalam pembuluh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Serat optik dimasukkan ke vena dan ditarik perlahan sambil memancarkan laser 1470 nm untuk mengerutkan dinding pembuluh. Latihan: Keunggulan utama EVLA dibanding operasi pengangkatan vena terbuka? Jawaban: Waktu pemulihan pasien lebih singkat tanpa sayatan besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 12.D terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 15; Svelto (2010), Bab 12 (Bab 12.D, endovenous laser ablation (evla) untuk varises).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di endovenous laser ablation (evla) untuk varises.</p>
  </details>
  <details>
  <summary><h3>E. Pencitraan Medis Berbasis Laser (OCT Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.E: optical coherence tomography beresolusi mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja pencitraan medis berbasis laser (oct pengantar) sepanjang aplikasi medis lain: jaringan lunak, gigi, dan pdt.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 12.E ialah optical coherence tomography beresolusi mikrometer untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari pencitraan medis berbasis laser (oct pengantar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 12.E: hitung parameter optical coherence tomography beresolusi mikrometer dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Interferometri cahaya pita lebar memindai penampang lapisan retina secara non-kontak untuk mendeteksi glaukoma dan degenerasi makula. Latihan: Apakah daya laser pada alat OCT berbahaya bagi mata? Jawaban: Tidak, termasuk kelas 1 karena daya sangat rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 12.E tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Silfvast (2008), Bab 15; Svelto (2010), Bab 12 (Bab 12.E, pencitraan medis berbasis laser (oct pengantar)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada pencitraan medis berbasis laser (oct pengantar).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bahaya Biologis Laser terhadap Mata dan Kulit</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan panjang gelombang dengan anatomi bagian mata yang rentan.</p>
  <details>
  <summary><h3>A. Daerah Bahaya Retina (400-1400 nm)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.A: fokus kornea dan lensa memperbesar iradians hingga 100.000 kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter daerah bahaya retina (400-1400 nm) di dalam kajian bahaya biologis laser terhadap mata dan kulit.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 13.A menyoroti fokus kornea dan lensa memperbesar iradians hingga 100.000 kali dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan daerah bahaya retina (400-1400 nm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 13.A: verifikasi satuan daya sebelum memakai fokus kornea dan lensa memperbesar iradians hingga 100.000 kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinar laser tampak atau inframerah dekat berdaya beberapa miliwatt difokuskan menjadi titik kecil di makula, menimbulkan kerusakan permanen seketika. Latihan: Mengapa laser inframerah dekat 1064 nm lebih berbahaya daripada 532 nm? Jawaban: Karena tidak terlihat sehingga tidak memicu refleks kedip maupun pupil menyempit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 13.A.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 13.A, daerah bahaya retina (400-1400 nm)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di daerah bahaya retina (400-1400 nm).</p>
  </details>
  <details>
  <summary><h3>B. Bahaya Permukaan Kornea dan Lensa (UV dan IR Jauh)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.B: penyerapan di kornea untuk &lt; 400 nm dan &gt; 1400 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode bahaya permukaan kornea dan lensa (uv dan ir jauh) untuk sistem bahaya biologis laser terhadap mata dan kulit.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 13.B memuat penyerapan di kornea untuk &lt; 400 nm dan &gt; 1400 nm beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan bahaya permukaan kornea dan lensa (uv dan ir jauh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 13.B: cek serapan lalu terapkan penyerapan di kornea untuk &lt; 400 nm dan &gt; 1400 nm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser CO2 10,6 um dan Excimer 193 nm tidak mencapai retina tetapi dapat menimbulkan luka bakar kornea (fotokeratitis) yang menyakitkan. Latihan: Efek jangka panjang paparan UV berulang pada lensa mata? Jawaban: Peningkatan risiko katarak dini.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 13.B terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 13.B, bahaya permukaan kornea dan lensa (uv dan ir jauh)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada bahaya permukaan kornea dan lensa (uv dan ir jauh).</p>
  </details>
  <details>
  <summary><h3>C. Bahaya Luka Bakar dan Fotokimia Kulit</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.C: ambang MPE kulit pada pemaparan laser Kelas 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja bahaya luka bakar dan fotokimia kulit sepanjang bahaya biologis laser terhadap mata dan kulit.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 13.C ialah ambang MPE kulit pada pemaparan laser Kelas 4 untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari bahaya luka bakar dan fotokimia kulit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 13.C: hitung parameter ambang MPE kulit pada pemaparan laser Kelas 4 dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paparan berkas laser pemotong atau pantulan spekularnya langsung dapat memicu luka bakar termal derajat dua hingga tiga. Latihan: Apakah pantulan difus dari dinding bata putih bisa berbahaya? Jawaban: Ya, untuk laser Kelas 4 berdaya sangat tinggi pada jarak dekat.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 13.C tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 13.C, bahaya luka bakar dan fotokimia kulit).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam bahaya luka bakar dan fotokimia kulit.</p>
  </details>
  <details>
  <summary><h3>D. Bahaya Sekunder Non-Berkas (Non-Beam Hazards)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.D: tegangan tinggi catu daya, gas beracun, kebakaran, dan asap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko bahaya sekunder non-berkas (non-beam hazards) dalam kerangka bahaya biologis laser terhadap mata dan kulit.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 13.D mengangkat tegangan tinggi catu daya, gas beracun, kebakaran, dan asap dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur bahaya sekunder non-berkas (non-beam hazards).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 13.D: evaluasi tegangan tinggi catu daya, gas beracun, kebakaran, dan asap pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kecelakaan fatal pada sistem laser industri lebih sering disebabkan sengatan listrik tegangan tinggi atau kebakaran tirai dibandingkan berkas optiknya. Latihan: Langkah utama mencegah kebakaran akibat berkas liar? Jawaban: Gunakan beam dump logam berpendingin yang tidak mudah terbakar.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 13.D menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 13.D, bahaya sekunder non-berkas (non-beam hazards)).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum bahaya sekunder non-berkas (non-beam hazards).</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Batas MPE dan Refleks Kedip</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.E: perbedaan waktu acuan 0,25 s untuk tampak vs 10 s untuk IR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip evaluasi batas mpe dan refleks kedip pada konteks bahaya biologis laser terhadap mata dan kulit.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 13.E: perbedaan waktu acuan 0,25 s untuk tampak vs 10 s untuk IR serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun evaluasi batas mpe dan refleks kedip.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 13.E: cocokkan panjang gelombang lewat perbedaan waktu acuan 0,25 s untuk tampak vs 10 s untuk IR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk laser tampak Kelas 2, refleks kedip alami 0,25 s membatasi energi masuk retina; menatap sengaja tetap berisiko merusak. Latihan: Apakah refleks kedip dapat diandalkan untuk laser inframerah? Jawaban: Tidak, karena mata tidak merasakan cahaya inframerah.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 13.E dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 13.E, evaluasi batas mpe dan refleks kedip).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada evaluasi batas mpe dan refleks kedip.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sistem Pengelompokan Kelas Laser 1 sampai 4</h2></summary>
<p><strong>Catatan:</strong> Merinci batasan teknis dan aturan operasional tiap kelas sesuai standar.</p>
  <details>
  <summary><h3>A. Kelas 1 dan 1M: Aman dalam Kondisi Normal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.A: alat pemindai barcode tertutup dan komunikasi serat optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja kelas 1 dan 1m: aman dalam kondisi normal sepanjang sistem pengelompokan kelas laser 1 sampai 4.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 14.A ialah alat pemindai barcode tertutup dan komunikasi serat optik untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari kelas 1 dan 1m: aman dalam kondisi normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 14.A: hitung parameter alat pemindai barcode tertutup dan komunikasi serat optik dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem pemotong logam Kelas 4 berubah menjadi Kelas 1 secara keseluruhan apabila seluruh berkas terkurung rapat dalam kabin interlock bersertifikat. Latihan: Kapan produk Kelas 1M menjadi berbahaya? Jawaban: Bila dilihat langsung menggunakan lup atau teropong pembesar.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 14.A tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>IEC 60825-1 (2014); ANSI Z136.1 (2022) (Bab 14.A, kelas 1 dan 1m: aman dalam kondisi normal).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum kelas 1 dan 1m: aman dalam kondisi normal.</p>
  </details>
  <details>
  <summary><h3>B. Kelas 2 dan 2M: Laser Tampak Daya Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.B: batas &lt;= 1 mW CW pada rentang 400-700 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko kelas 2 dan 2m: laser tampak daya rendah dalam kerangka sistem pengelompokan kelas laser 1 sampai 4.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 14.B mengangkat batas &lt;= 1 mW CW pada rentang 400-700 nm dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur kelas 2 dan 2m: laser tampak daya rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 14.B: evaluasi batas &lt;= 1 mW CW pada rentang 400-700 nm pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pointer presentasi merah/hijau &lt; 1 mW aman untuk paparan sekilas berkat refleks kedip alami. Latihan: Apakah pointer laser 5 mW termasuk Kelas 2? Jawaban: Tidak, itu sudah masuk Kelas 3R.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 14.B menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>IEC 60825-1 (2014); ANSI Z136.1 (2022) (Bab 14.B, kelas 2 dan 2m: laser tampak daya rendah).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada kelas 2 dan 2m: laser tampak daya rendah.</p>
  </details>
  <details>
  <summary><h3>C. Kelas 3R: Risiko Rendah dengan Kehati-hatian</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.C: batas hingga 5 mW untuk CW tampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kelas 3r: risiko rendah dengan kehati-hatian pada konteks sistem pengelompokan kelas laser 1 sampai 4.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 14.C: batas hingga 5 mW untuk CW tampak serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun kelas 3r: risiko rendah dengan kehati-hatian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 14.C: cocokkan panjang gelombang lewat batas hingga 5 mW untuk CW tampak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paparan langsung singkat masih memiliki risiko rendah, namun sengaja menatap berkas atau mengarahkan ke kendaraan sangat dilarang. Latihan: Mengapa aturan penerbangan sangat tegas melarang pointer Kelas 3R ke kokpit? Jawaban: Efek silau sesaat (flashblindness) dapat membahayakan pendaratan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 14.C dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>IEC 60825-1 (2014); ANSI Z136.1 (2022) (Bab 14.C, kelas 3r: risiko rendah dengan kehati-hatian).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di kelas 3r: risiko rendah dengan kehati-hatian.</p>
  </details>
  <details>
  <summary><h3>D. Kelas 3B: Bahaya Paparan Langsung dan Spekular</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.D: rentang 5 mW hingga 500 mW untuk laser CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter kelas 3b: bahaya paparan langsung dan spekular di dalam kajian sistem pengelompokan kelas laser 1 sampai 4.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 14.D menyoroti rentang 5 mW hingga 500 mW untuk laser CW dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan kelas 3b: bahaya paparan langsung dan spekular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 14.D: verifikasi satuan daya sebelum memakai rentang 5 mW hingga 500 mW untuk laser CW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memerlukan kacamata pelindung khusus, saklar kunci, indikator nyala, serta tanda peringatan standar. Latihan: Apakah pantulan difus dari kertas matte pada laser 3B aman? Jawaban: Biasanya aman pada jarak wajar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 14.D.</p>
  <h4>Keterkaitan</h4>
  <p>IEC 60825-1 (2014); ANSI Z136.1 (2022) (Bab 14.D, kelas 3b: bahaya paparan langsung dan spekular).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada kelas 3b: bahaya paparan langsung dan spekular.</p>
  </details>
  <details>
  <summary><h3>E. Kelas 4: Daya Tinggi dan Bahaya Menyeluruh</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.E: daya &gt; 500 mW CW atau energi pulsa tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode kelas 4: daya tinggi dan bahaya menyeluruh untuk sistem sistem pengelompokan kelas laser 1 sampai 4.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 14.E memuat daya &gt; 500 mW CW atau energi pulsa tinggi beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan kelas 4: daya tinggi dan bahaya menyeluruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 14.E: cek serapan lalu terapkan daya &gt; 500 mW CW atau energi pulsa tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Semua laser pemotong, pengelas, dan bedah masuk Kelas 4; wajib kontrol area terbatas, interlock pintu, dan petugas LSO. Latihan: Siapa pejabat yang bertanggung jawab menegakkan SOP laser Kelas 4? Jawaban: Laser Safety Officer (LSO).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 14.E terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>IEC 60825-1 (2014); ANSI Z136.1 (2022) (Bab 14.E, kelas 4: daya tinggi dan bahaya menyeluruh).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam kelas 4: daya tinggi dan bahaya menyeluruh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kacamata Pelindung, OD, dan Kontrol Rekayasa</h2></summary>
<p><strong>Catatan:</strong> Menghitung spesifikasi pengaman optik dan tata ruang kerja aman.</p>
  <details>
  <summary><h3>A. Perhitungan Optical Density OD = log10(H_0 / MPE)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.A: menentukan pengurangan intensitas minimum pada kacamata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip perhitungan optical density od = log10(h_0 / mpe) pada konteks kacamata pelindung, od, dan kontrol rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 15.A: menentukan pengurangan intensitas minimum pada kacamata serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun perhitungan optical density od = log10(h_0 / mpe).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 15.A: cocokkan panjang gelombang lewat menentukan pengurangan intensitas minimum pada kacamata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika H_0 = 10 W/cm^2 dan MPE = 1e-3 W/cm^2, rasio pengurangan 10^4 sehingga diperlukan kacamata minimal OD 4 pada panjang gelombang tersebut. Latihan: Berapa persen cahaya yang masih lolos menembus filter OD 5? Jawaban: 0,001% (faktor 10^-5).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 15.A dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 15.A, perhitungan optical density od = log10(h_0 / mpe)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada perhitungan optical density od = log10(h_0 / mpe).</p>
  </details>
  <details>
  <summary><h3>B. Nominal Ocular Hazard Distance (NOHD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.B: jarak di mana divergensi berkas menurunkan intensitas hingga &lt;= MPE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter nominal ocular hazard distance (nohd) di dalam kajian kacamata pelindung, od, dan kontrol rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 15.B menyoroti jarak di mana divergensi berkas menurunkan intensitas hingga &lt;= MPE dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan nominal ocular hazard distance (nohd).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 15.B: verifikasi satuan daya sebelum memakai jarak di mana divergensi berkas menurunkan intensitas hingga &lt;= MPE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser divergen kecil dengan daya tinggi dapat memiliki NOHD ratusan meter hingga kilometer di ruang terbuka. Latihan: Mengapa nilai NOHD jauh lebih pendek pada laser serat tanpa kolimator? Jawaban: Karena sudut divergensi keluar serat sangat besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 15.B.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 15.B, nominal ocular hazard distance (nohd)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam nominal ocular hazard distance (nohd).</p>
  </details>
  <details>
  <summary><h3>C. Hirarki Pengendalian Bahaya Laser</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.C: eliminasi, rekayasa (enclosure/interlock), administratif, dan APD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode hirarki pengendalian bahaya laser untuk sistem kacamata pelindung, od, dan kontrol rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 15.C memuat eliminasi, rekayasa (enclosure/interlock), administratif, dan APD beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan hirarki pengendalian bahaya laser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 15.C: cek serapan lalu terapkan eliminasi, rekayasa (enclosure/interlock), administratif, dan APD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Enklosur tertutup penuh adalah pengaman utama; kacamata pelindung merupakan garis pertahanan terakhir. Latihan: Mengapa interlock pintu wajib terhubung langsung ke shutter? Jawaban: Memutus berkas seketika saat pintu ruang laser dibuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 15.C terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 15.C, hirarki pengendalian bahaya laser).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum hirarki pengendalian bahaya laser.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Umum Penggunaan APD Laser</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.D: pengecekan label panjang gelombang dan keretakan filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja kesalahan umum penggunaan apd laser sepanjang kacamata pelindung, od, dan kontrol rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 15.D ialah pengecekan label panjang gelombang dan keretakan filter untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari kesalahan umum penggunaan apd laser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 15.D: hitung parameter pengecekan label panjang gelombang dan keretakan filter dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kacamata pelindung dengan goresan dalam atau salah label panjang gelombang tidak mampu menahan berkas Kelas 4. Latihan: Apakah kacamata pelindung laser juga tahan terhadap sinar langsung berlama-lama? Jawaban: Tidak, filter dapat meleleh jika tidak ada batas waktu reaksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 15.D tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 15.D, kesalahan umum penggunaan apd laser).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada kesalahan umum penggunaan apd laser.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Pelabelan dan Tanda Peringatan Pintu</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.E: informasi kelas, panjang gelombang, dan daya maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko prosedur pelabelan dan tanda peringatan pintu dalam kerangka kacamata pelindung, od, dan kontrol rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 15.E mengangkat informasi kelas, panjang gelombang, dan daya maksimum dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur prosedur pelabelan dan tanda peringatan pintu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 15.E: evaluasi informasi kelas, panjang gelombang, dan daya maksimum pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap ruang laser 3B dan 4 wajib memasang rambu segitiga kuning, lampu peringatan menyala, dan nama kontak LSO. Latihan: Apa langkah darurat pertama saat diduga terjadi paparan mata laser? Jawaban: Matikan laser, jangan mengucek mata, dan segera rujuk ke dokter spesialis mata.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 15.E menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); IEC 60825-1 (2014) (Bab 15.E, prosedur pelabelan dan tanda peringatan pintu).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di prosedur pelabelan dan tanda peringatan pintu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Desain Sistem dan Pengendalian Kualitas Industri</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan sensor, CNC, dan pemantauan otomatis pada jalur produksi.</p>
  <details>
  <summary><h3>A. Pemilihan Kepala Galvo Scanner vs Gantry CNC</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.A: kecepatan pindai tinggi untuk penandaan vs area kerja luas untuk pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode pemilihan kepala galvo scanner vs gantry cnc untuk sistem desain sistem dan pengendalian kualitas industri.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 16.A memuat kecepatan pindai tinggi untuk penandaan vs area kerja luas untuk pemotongan beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan pemilihan kepala galvo scanner vs gantry cnc.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 16.A: cek serapan lalu terapkan kecepatan pindai tinggi untuk penandaan vs area kerja luas untuk pemotongan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cermin galvanometer berkecepatan tinggi memindai hingga ribuan mm/s untuk ablasi mikro dan pengelasan baterai. Latihan: Keterbatasan utama lensa f-theta pada sistem galvo? Jawaban: Ukuran bidang kerja terbatas dibandingkan gantry mekanik.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 16.A terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 12 (Bab 16.A, pemilihan kepala galvo scanner vs gantry cnc).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada pemilihan kepala galvo scanner vs gantry cnc.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Daya Menggunakan Thermopile</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.B: verifikasi daya aktual di titik benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja kalibrasi daya menggunakan thermopile sepanjang desain sistem dan pengendalian kualitas industri.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 16.B ialah verifikasi daya aktual di titik benda kerja untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari kalibrasi daya menggunakan thermopile.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 16.B: hitung parameter verifikasi daya aktual di titik benda kerja dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran berkala mendeteksi penurunan daya akibat lensa kotor atau penuaan dioda pompa sebelum cacat produksi muncul. Latihan: Mengapa sensor thermopile lebih lambat dibanding fotodioda? Jawaban: Karena mengukur kenaikan suhu termal dari penyerapan energi.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 16.B tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 12 (Bab 16.B, kalibrasi daya menggunakan thermopile).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di kalibrasi daya menggunakan thermopile.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Coaxial Kamera dan Fotodioda Keyhole</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.C: deteksi real-time percikan dan kegagalan penetrasi las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko pemantauan coaxial kamera dan fotodioda keyhole dalam kerangka desain sistem dan pengendalian kualitas industri.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 16.C mengangkat deteksi real-time percikan dan kegagalan penetrasi las dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur pemantauan coaxial kamera dan fotodioda keyhole.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 16.C: evaluasi deteksi real-time percikan dan kegagalan penetrasi las pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penurunan mendadak emisi cahaya plasma selama pengelasan menandakan celah terlalu lebar atau fokus melenceng. Latihan: Keuntungan pemantauan inline dibandingkan uji rusak setelah las? Jawaban: Mendeteksi cacat seketika pada setiap benda kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 16.C menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 12 (Bab 16.C, pemantauan coaxial kamera dan fotodioda keyhole).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada pemantauan coaxial kamera dan fotodioda keyhole.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Biaya Kepemilikan CO2 vs Fiber</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.D: perbandingan konsumsi listrik, gas, dan pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip analisis biaya kepemilikan co2 vs fiber pada konteks desain sistem dan pengendalian kualitas industri.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 16.D: perbandingan konsumsi listrik, gas, dan pemeliharaan serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun analisis biaya kepemilikan co2 vs fiber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 16.D: cocokkan panjang gelombang lewat perbandingan konsumsi listrik, gas, dan pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Walaupun harga investasi awal sebanding, biaya listrik dan perawatan laser fiber jauh lebih rendah dalam operasi 3 shift. Latihan: Komponen habis pakai rutin pada mesin pemotong fiber? Jawaban: Nozel tembaga, ring keramik, dan jendela pelindung.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 16.D dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 12 (Bab 16.D, analisis biaya kepemilikan co2 vs fiber).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam analisis biaya kepemilikan co2 vs fiber.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Keselamatan Mesin Baru</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.E: verifikasi interlock, emisi bocor, grounding, dan SOP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter daftar periksa audit keselamatan mesin baru di dalam kajian desain sistem dan pengendalian kualitas industri.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 16.E menyoroti verifikasi interlock, emisi bocor, grounding, dan SOP dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan daftar periksa audit keselamatan mesin baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 16.E: verifikasi satuan daya sebelum memakai verifikasi interlock, emisi bocor, grounding, dan SOP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum komisioning produksi, uji kebocoran radiasi di seluruh celah pintu dengan meteran terkalibrasi. Latihan: Dokumen standar mana yang menjadi rujukan utama uji keselamatan tersebut? Jawaban: IEC 60825-1 dan ANSI Z136.1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 16.E.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 12; Silfvast (2008), Bab 12 (Bab 16.E, daftar periksa audit keselamatan mesin baru).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum daftar periksa audit keselamatan mesin baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dalam Aplikasi dan Keselamatan Laser</h2></summary>
<p><strong>Catatan:</strong> Merangkum jebakan teknis tersering di bengkel fabrikasi dan klinik medis.</p>
  <details>
  <summary><h3>A. Mengabaikan Panjang Gelombang Target Bahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.A: kekeliruan memakai 1064 nm untuk akrilik atau kaca bening.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko mengabaikan panjang gelombang target bahan dalam kerangka kesalahan umum dalam aplikasi dan keselamatan laser.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 17.A mengangkat kekeliruan memakai 1064 nm untuk akrilik atau kaca bening dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur mengabaikan panjang gelombang target bahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 17.A: evaluasi kekeliruan memakai 1064 nm untuk akrilik atau kaca bening pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser inframerah dekat menembus akrilik tanpa memotong; diperlukan CO2 10,6 um atau laser UV. Latihan: Uji cepat apa yang wajib dilakukan sebelum membeli sistem? Jawaban: Uji spektrum serapan dan potongan sampel bahan nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 17.A menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); Svelto (2010), Bab 12 (Bab 17.A, mengabaikan panjang gelombang target bahan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam mengabaikan panjang gelombang target bahan.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan Daya Rata-Rata Rendah dengan Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.B: mengabaikan bahaya daya puncak tinggi pada laser Q-switched.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip menyamakan daya rata-rata rendah dengan aman pada konteks kesalahan umum dalam aplikasi dan keselamatan laser.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 17.B: mengabaikan bahaya daya puncak tinggi pada laser Q-switched serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun menyamakan daya rata-rata rendah dengan aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 17.B: cocokkan panjang gelombang lewat mengabaikan bahaya daya puncak tinggi pada laser Q-switched.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser 100 mW rata-rata dalam pulsa 10 ns 100 Hz memiliki daya puncak 100 kW yang langsung melukai retina. Latihan: Besaran mana yang dipakai untuk mengevaluasi MPE pulsa pendek? Jawaban: Energi per pulsa (J/cm^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 17.B dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); Svelto (2010), Bab 12 (Bab 17.B, menyamakan daya rata-rata rendah dengan aman).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum menyamakan daya rata-rata rendah dengan aman.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Bahaya Asap dan Uap Polimer Beracun</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.C: kesalahan memotong bahan tak dikenal di ruangan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter mengabaikan bahaya asap dan uap polimer beracun di dalam kajian kesalahan umum dalam aplikasi dan keselamatan laser.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 17.C menyoroti kesalahan memotong bahan tak dikenal di ruangan tertutup dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan mengabaikan bahaya asap dan uap polimer beracun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 17.C: verifikasi satuan daya sebelum memakai kesalahan memotong bahan tak dikenal di ruangan tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemotongan PVC melepaskan HCl, sedangkan beberapa busa sintetis dapat melepaskan gas toksik berbahaya. Latihan: Langkah pencegahan wajib sebelum memotong bahan polimer baru? Jawaban: Memeriksa Lembar Data Keselamatan (SDS) bahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 17.C.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); Svelto (2010), Bab 12 (Bab 17.C, mengabaikan bahaya asap dan uap polimer beracun).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada mengabaikan bahaya asap dan uap polimer beracun.</p>
  </details>
  <details>
  <summary><h3>D. Salah Posisi Fokus dan Mengira Daya Kurang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.D: mengatasi potongan tak tembus dengan menaikkan daya padahal fokus meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode salah posisi fokus dan mengira daya kurang untuk sistem kesalahan umum dalam aplikasi dan keselamatan laser.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 17.D memuat mengatasi potongan tak tembus dengan menaikkan daya padahal fokus meleset beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan salah posisi fokus dan mengira daya kurang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 17.D: cek serapan lalu terapkan mengatasi potongan tak tembus dengan menaikkan daya padahal fokus meleset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaikkan daya saat fokus melenceng hanya memperbesar lebar HAZ dan risiko merusak lensa. Latihan: Langkah pertama saat hasil potong tiba-tiba memburuk? Jawaban: Periksa kebersihan jendela pelindung dan lakukan uji ramp fokus.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 17.D terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); Svelto (2010), Bab 12 (Bab 17.D, salah posisi fokus dan mengira daya kurang).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di salah posisi fokus dan mengira daya kurang.</p>
  </details>
  <details>
  <summary><h3>E. Melepas Interlock Pintu untuk Mempercepat Setelan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.E: praktik berisiko tinggi yang sering memicu kecelakaan permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja melepas interlock pintu untuk mempercepat setelan sepanjang kesalahan umum dalam aplikasi dan keselamatan laser.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 17.E ialah praktik berisiko tinggi yang sering memicu kecelakaan permanen untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari melepas interlock pintu untuk mempercepat setelan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 17.E: hitung parameter praktik berisiko tinggi yang sering memicu kecelakaan permanen dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menyetel berkas terbuka, wajib memakai mode daya rendah atau prosedur aligned LSO dengan kacamata OD sesuai. Latihan: Apa konsekuensi hukum dan medis jika interlock dipotong? Jawaban: Melanggar standar keselamatan kerja dan meningkatkan risiko cedera berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 17.E tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>ANSI Z136.1 (2022); Svelto (2010), Bab 12 (Bab 17.E, melepas interlock pintu untuk mempercepat setelan).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada melepas interlock pintu untuk mempercepat setelan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Aplikasi, dan Jembatan ke Optika Klasik</h2></summary>
<p><strong>Catatan:</strong> Menutup rangkaian Laser dan Optika Kuantum sebelum berpindah ke Optika Klasik (Buku 34).</p>
  <details>
  <summary><h3>A. Matriks Sintesis Panjang Gelombang vs Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.A: CO2, fiber, Nd:YAG, excimer, dan Er:YAG dalam satu peta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai parameter matriks sintesis panjang gelombang vs aplikasi di dalam kajian sintesis, peta aplikasi, dan jembatan ke optika klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 18.A menyoroti CO2, fiber, Nd:YAG, excimer, dan Er:YAG dalam satu peta dan kendala praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien absorpsi alpha serta reflektivitas R menentukan matriks sintesis panjang gelombang vs aplikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 18.A: verifikasi satuan daya sebelum memakai CO2, fiber, Nd:YAG, excimer, dan Er:YAG dalam satu peta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ringkasan cepat: CO2 (non-logam, resurfacing), fiber (logam tebal, las EV), excimer (kornea), Er:YAG (gigi/kulit), Nd:YAG 532 nm (retina). Latihan: Laser mana yang paling serbaguna untuk pengelasan pelat baterai? Jawaban: Laser fiber 1070 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur chip semikonduktor pada Bab 18.A.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 1-2 (Bab 18.A, matriks sintesis panjang gelombang vs aplikasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan posisi fokus benar sebelum menaikkan daya di matriks sintesis panjang gelombang vs aplikasi.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Konsistensi Fluence, Iradians, dan OD</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.B: soal terpadu merancang pelindung untuk pemotong fiber 1000 W.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode verifikasi konsistensi fluence, iradians, dan od untuk sistem sintesis, peta aplikasi, dan jembatan ke optika klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 18.B memuat soal terpadu merancang pelindung untuk pemotong fiber 1000 W beserta pertimbangan mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas 1-4, MPE, dan OD menjadi acuan verifikasi konsistensi fluence, iradians, dan od.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 18.B: cek serapan lalu terapkan soal terpadu merancang pelindung untuk pemotong fiber 1000 W.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung iradians pada jarak kerja, cek MPE di 1064 nm (~5 mW/cm^2 untuk 10 s), lalu tentukan OD minimum dan kelas 4. Latihan: Apakah hasil OD harus dibulatkan ke atas atau ke bawah? Jawaban: Selalu dibulatkan ke atas untuk margin keamanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 18.B terbatas pada pengolahan material dan medis.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 1-2 (Bab 18.B, verifikasi konsistensi fluence, iradians, dan od).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari salah panjang gelombang bahan target pada verifikasi konsistensi fluence, iradians, dan od.</p>
  </details>
  <details>
  <summary><h3>C. Tren Masa Depan: Laser Biru dan Multi-Berkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.C: efisiensi serapan tembaga di panjang gelombang 450 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kinerja tren masa depan: laser biru dan multi-berkas sepanjang sintesis, peta aplikasi, dan jembatan ke optika klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 18.C ialah efisiensi serapan tembaga di panjang gelombang 450 nm untuk aplikasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Iradians (W/cm^2) dan fluence (J/cm^2) mendasari tren masa depan: laser biru dan multi-berkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 18.C: hitung parameter efisiensi serapan tembaga di panjang gelombang 450 nm dan uji batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laser dioda biru 450 nm diserap jauh lebih kuat oleh tembaga dibandingkan 1064 nm sehingga meningkatkan kualitas las motor listrik. Latihan: Mengapa laser biru kini mulai menggantikan inframerah di perakitan tembaga? Jawaban: Karena reflektivitas tembaga turun tajam di rentang biru.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Bab 18.C tidak menggantikan sertifikasi klinis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 1-2 (Bab 18.C, tren masa depan: laser biru dan multi-berkas).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan daya puncak pulsa singkat dalam tren masa depan: laser biru dan multi-berkas.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Konseptual Menuju Optika Klasik (Buku 34)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.D: pentingnya desain lensa, cermin, dan persamaan paraksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi risiko jembatan konseptual menuju optika klasik (buku 34) dalam kerangka sintesis, peta aplikasi, dan jembatan ke optika klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 18.D mengangkat pentingnya desain lensa, cermin, dan persamaan paraksial dengan contoh terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang lambda dan durasi pulsa tau_p mengatur jembatan konseptual menuju optika klasik (buku 34).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 18.D: evaluasi pentingnya desain lensa, cermin, dan persamaan paraksial pada kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap kepala pemotong laser, beam expander, dan sistem bedah mata bertumpu pada hukum pemantulan, pembiasan, dan lensa tipis yang dikaji sistematis pada Buku 34. Latihan: Rumus dasar apa yang menghubungkan jarak benda, bayangan, dan fokus? Jawaban: 1/f = 1/s + 1/s'.</p>
  <h4>Batas Cakupan</h4>
  <p>Model analitik Bab 18.D menyederhanakan efek plasma kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 1-2 (Bab 18.D, jembatan konseptual menuju optika klasik (buku 34)).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa label OD kacamata pelindung sebelum jembatan konseptual menuju optika klasik (buku 34).</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Naskah Buku 33</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.E: audit akhir batas cakupan dan standar keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip daftar periksa kesiapan naskah buku 33 pada konteks sintesis, peta aplikasi, dan jembatan ke optika klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok Bab 18.E: audit akhir batas cakupan dan standar keselamatan serta batas operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor M^2, spot w_0, dan fokus f menyusun daftar periksa kesiapan naskah buku 33.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 18.E: cocokkan panjang gelombang lewat audit akhir batas cakupan dan standar keselamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pastikan tidak membahas litografi chip, seluruh kelas 1-4 sesuai IEC/ANSI terbaru, dan perhitungan M^2 serta OD terverifikasi. Latihan: Standar internasional mana yang menjadi rujukan klasifikasi utama? Jawaban: IEC 60825-1 dan ANSI Z136.1.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Bab 18.E dibatasi pada prinsip fisika terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Svelto (2010), Bab 11-12; Silfvast (2008), Bab 1-2 (Bab 18.E, daftar periksa kesiapan naskah buku 33).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai bahaya asap dan pantulan liar pada daftar periksa kesiapan naskah buku 33.</p>
  </details>
</details>

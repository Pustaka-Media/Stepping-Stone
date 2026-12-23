<h1>Penggerak Linier dan Rotari: Silinder dan Motor Hidrolik</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Posisi dalam seri:</strong> Bidang 02 (Teknik Mesin) &rarr; Cabang 02 (Kontrol Mekatronika dan Robotika) &rarr; Rumpun Hidrolik, Pneumatik, dan Daya Fluida &rarr; Buku 06.</p>
<p><strong>Sasaran pembaca:</strong> Mahasiswa teknik mesin/mekatronika tingkat menengah, perancang unit aktuator industri, dan teknisi pemeliharaan sistem hidrolik yang telah menguasai pembacaan skematik ISO 1219 (Buku 02) dan pengendalian katup (Buku 05).</p>
<p><strong>Batas Cakupan:</strong> Silinder hidrolik: konstruksi tie-rod dan welded, single/double acting, diferensial area (piston rod) dan kecepatan maju&ndash;mundur, gaya dorong&ndash;tarik, cushion dan end-of-stroke, seal dan kebocoran, mounting dan alignment, beban side-load, evaluasi tekuk Euler batang piston, serta standar ISO 6020-2:2015 dan ISO 6022:2006; motor hidrolik: gear, vane, piston aksial/radial, dan orbit (low-speed high-torque / LSHT), torsi vs tekanan, kecepatan vs debit, efisiensi volumetrik dan hidromekanis, serta standar ISO 3019-2:2001 dan ISO 4391:1983; pemilihan aktuator di dalam keluarga silinder dan motor hidrolik. TIDAK membahas perbandingan lintas teknologi aktuator listrik versus pneumatik versus hidrolik (milik Buku 47 di Kontrol Mekatronika dan Robotika), TIDAK membahas perhitungan kekuatan baut dan dinding silinder secara penuh (milik rumpun Kekuatan Material dan Teori Kegagalan), TIDAK membahas silinder pneumatik (milik Buku 10), dan TIDAK membahas desain profil seal elastomer secara rinci.</p>
<p><strong>Konvensi satuan dan rujukan:</strong> Satuan SI (Pa/MPa/bar, L/min, m&sup3;/s, N/kN, N&middot;m, rpm, W/kW, mm, cm&sup2;) dengan asumsi fluida mineral ISO VG 46 pada 40 &deg;C kecuali dinyatakan berbeda.</p>

<details>
<summary><h2>Bab 1: Peta Aktuator Hidrolik dan Konversi Energi</h2></summary>
<p><strong>Catatan:</strong> Memposisikan silinder dan motor hidrolik sebagai pengubah energi fluida menjadi kerja mekanis linier maupun rotari.</p>
  <details>
  <summary><h3>A. Konversi energi fluida ke gerak linier dan rotari</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Daya masuk hidrolik vs daya keluar mekanis linier ($F v$) dan rotari ($T \omega$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi konversi energi fluida ke gerak linier dan rotari dengan menitikberatkan daya masuk hidrolik vs daya keluar mekanis linier ($F v$) dan rotari ($T \omega$).</p>
  <h4>Poin bahasan</h4><p>Daya masuk hidrolik vs daya keluar mekanis linier ($F v$) dan rotari ($T \omega$).</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{hid} = \Delta p Q$; $P_{lin} = F v$; $P_{rot} = T \omega$; efisiensi total $\eta_t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya masuk motor pada 160 bar dan 60 L/min: $P_{in} = 16,00$ kW; dengan $\eta_t = 82{,}8\%$, $P_{out} = 13,25$ kW [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: neraca daya unit press vs winch hidrolik; latihan: hitung daya linier saat $F = 80$ kN dan $v = 0,08$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dengan motor listrik/pneumatik diserahkan ke Buku 47.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Buku 02 dan Buku 05; berlanjut ke subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan gesekan seal dan kebocoran internal saat menghitung daya aktuator.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi aktuator linier: single-acting, double-acting, dan teleskopik</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Perbedaan ruang kerja bertekanan, pengembalian pegas/beban, dan langkah multi-tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi klasifikasi aktuator linier: single-acting, double-acting, dan teleskopik dengan menitikberatkan perbedaan ruang kerja bertekanan, pengembalian pegas/beban, dan langkah multi-tahap.</p>
  <h4>Poin bahasan</h4><p>Perbedaan ruang kerja bertekanan, pengembalian pegas/beban, dan langkah multi-tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Single-acting (ram/spring return), double-acting, double-rod, telescoping.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan tipe: tentukan apakah gerakan balik dibantu gravitasi/pegas atau butuh gaya tarik penuh; pilih double-rod bila kecepatan maju dan mundur harus identik [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dongkrak/meja angkat memakai single-acting ram; press horizontal memakai double-acting; latihan: bandingkan rasio area double-rod vs single-rod.</p>
  <h4>Batas Cakupan</h4><p>Silinder pneumatik tidak dibahas (Buku 10).</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; mendasari Bab 2&ndash;4.</p>
  <h4>Kesalahan umum</h4><p>Memakai single-acting untuk beban horizontal tanpa pegas atau gaya balik memadai.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi aktuator rotari: motor putaran tinggi vs LSHT</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pembagian motor gear, vane, piston aksial, piston radial, dan orbit berdasarkan torsi dan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi klasifikasi aktuator rotari: motor putaran tinggi vs LSHT dengan menitikberatkan pembagian motor gear, vane, piston aksial, piston radial, dan orbit berdasarkan torsi dan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Pembagian motor gear, vane, piston aksial, piston radial, dan orbit berdasarkan torsi dan kecepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Low-speed high-torque (LSHT); high-speed low-torque (HSLT); displacement $D_m$ (cm&sup3;/rev).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: identifikasi kebutuhan rpm dan torsi kontinyu; pilih LSHT (radial/orbit) untuk menggerakkan drum langsung tanpa gearbox, atau gear/vane/aksial untuk kecepatan tinggi [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konveyor tugas berat memakai motor orbit LSHT; kipas hidrolik memakai motor gear; latihan: petakan 3 aplikasi industri ke tipe motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rotary vane semi-rotary actuator sudut terbatas secara penuh.</p>
  <h4>Keterkaitan</h4><p>Paralel dengan subbab B; mendasari Bab 11&ndash;15.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor gear kecepatan tinggi langsung untuk aplikasi 20 rpm torsi besar tanpa peredam gigi.</p>
  </details>
  <details>
  <summary><h3>D. Definisi efisiensi volumetrik, hidromekanis, dan total</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pemisahan kerugian kebocoran internal ($\eta_v$) dan kerugian gesekan ($\eta_m$) menurut ISO 4391:1983.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi definisi efisiensi volumetrik, hidromekanis, dan total dengan menitikberatkan pemisahan kerugian kebocoran internal ($\eta_v$) dan kerugian gesekan ($\eta_m$) menurut ISO 4391:1983.</p>
  <h4>Poin bahasan</h4><p>Pemisahan kerugian kebocoran internal ($\eta_v$) dan kerugian gesekan ($\eta_m$) menurut ISO 4391:1983.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_v = Q_{th}/Q_{act}$ (motor); $\eta_m = T_{act}/T_{th}$; $\eta_t = \eta_v \cdot \eta_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada silinder $D=100$ mm, $d=56$ mm, $\eta_m=0,92$ dan $\eta_v=0,98$: catat bahwa efisiensi total $\eta_t = 0,92\times 0,98 = 0,9016$ (90,2%) [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor dengan $\eta_v=0,92$ dan $\eta_m=0,90$ menghasilkan $\eta_t = 82,8\%$; latihan: jelaskan mengapa kebocoran menurunkan kecepatan sedangkan gesekan menurunkan gaya/torsi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode uji kalorimetrik laboratorium.</p>
  <h4>Keterkaitan</h4><p>Dasar kuantitatif semua bab silinder dan motor.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus $\eta_v$ pompa dengan $\eta_v$ motor sehingga nilai efisiensi melebihi 100%.</p>
  </details>
  <details>
  <summary><h3>E. Standar antarmuka dan penandaan dalam seri (ISO 6020-2, 6022, 3019-2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Peta standar dimensi pemasangan silinder kompak 160 bar, silinder berat 250 bar, serta flensa motor metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi standar antarmuka dan penandaan dalam seri (ISO 6020-2, 6022, 3019-2) dengan menitikberatkan peta standar dimensi pemasangan silinder kompak 160 bar, silinder berat 250 bar, serta flensa motor metrik.</p>
  <h4>Poin bahasan</h4><p>Peta standar dimensi pemasangan silinder kompak 160 bar, silinder berat 250 bar, serta flensa motor metrik.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 6020-2:2015 (16 MPa); ISO 6022:2006 (25 MPa); ISO 3019-2:2001 (flensa metrik); ISO 4413:1998.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit pertukaran merek: periksa kesesuaian kode mounting, diameter bore/rod, ulir ujung batang, dan kode flensa ISO sebelum memesan pengganti [S1][S2][S3][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti silinder tie-rod 160 bar di lini otomasi antar pabrikan ISO; latihan: cocokkan batas tekanan kerja ISO 6020-2 vs ISO 6022.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggambar ulang seluruh tabel toleransi penuh ISO.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1; menuju konstruksi silinder Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampur dimensi pemasangan NFPA imperial dengan ISO metrik tanpa memeriksa adaptor.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Konstruksi Silinder Hidrolik: Tie-Rod versus Welded</h2></summary>
<p><strong>Catatan:</strong> Membandingkan arsitektur mekanis, perawatan, ketahanan guncangan, dan lingkup aplikasi silinder tie-rod dan welded.</p>
  <details>
  <summary><h3>A. Anatomi silinder tie-rod dan distribusi beban tarik</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Barel, head/cap end, tie-rod berulir eksternal, piston, gland/bushing, serta kemudahan bongkar pasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi anatomi silinder tie-rod dan distribusi beban tarik dengan menitikberatkan barel, head/cap end, tie-rod berulir eksternal, piston, gland/bushing, serta kemudahan bongkar pasang.</p>
  <h4>Poin bahasan</h4><p>Barel, head/cap end, tie-rod berulir eksternal, piston, gland/bushing, serta kemudahan bongkar pasang.</p>
  <h4>Definisi &amp; notasi</h4><p>Tie-rod; barrel; cap end; head end; rod gland; O-ring statis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip perakitan: beban tekanan internal ditahan oleh tie-rod eksternal yang diberi pratekan torsi merata; memungkinkan perbaikan cepat di lapangan [S1][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin perkakas dan otomasi pabrik memilih tie-rod sesuai ISO 6020-2; latihan: identifikasi 6 komponen utama pada gambar potongan tie-rod.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan ulir dan ukuran baut tie-rod dibahas di Kekuatan Material.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1E; dibandingkan dengan welded di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan mur tie-rod satu sisi hingga penuh sehingga barel terpuntir dan bocor.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi silinder welded (mill-type) untuk beban berat</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Konstruksi las penuh, tutup baut/drat, dinding tebal, serta keunggulan profil ringkas dan tahan tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi anatomi silinder welded (mill-type) untuk beban berat dengan menitikberatkan konstruksi las penuh, tutup baut/drat, dinding tebal, serta keunggulan profil ringkas dan tahan tekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>Konstruksi las penuh, tutup baut/drat, dinding tebal, serta keunggulan profil ringkas dan tahan tekanan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Welded barrel; bolted flange head; tekanan 25 MPa (250 bar) hingga 350 bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: silinder welded tidak memiliki tie-rod menonjol sehingga hemat ruang radial dan lebih tahan terhadap getaran serta beban kejut berulang [S2][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin baja, pertambangan, dan konstruksi berat memakai desain ISO 6022 / mill-type; latihan: bandingkan dimensi luar tie-rod vs welded pada bore 125 mm.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kekuatan las dan dinding tebal tabung di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan silinder tie-rod tugas ringan pada lingkungan beban kejut tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Material tabung (honed tube) dan batang piston berlapis krom keras</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Kekasaran permukaan dalam tabung, kekerasan lapisan krom batang, dan ketahanan korosi/gores.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi material tabung (honed tube) dan batang piston berlapis krom keras dengan menitikberatkan kekasaran permukaan dalam tabung, kekerasan lapisan krom batang, dan ketahanan korosi/gores.</p>
  <h4>Poin bahasan</h4><p>Kekasaran permukaan dalam tabung, kekerasan lapisan krom batang, dan ketahanan korosi/gores.</p>
  <h4>Definisi &amp; notasi</h4><p>Baja ST52/E355; honing $R_a = 0,2$–$0,4\,\mu$m; hard chrome 20&ndash;30 &mu;m (HV 850&ndash;1000).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi: periksa permukaan batang dari baret aksial atau pitting karat yang dapat menyobek wiper dan rod seal dalam beberapa ratus langkah [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lingkungan laut atau kimia memakai lapisan Ni-Cr atau induksi hardened; latihan: tentukan dampak kekasaran terlalu licin vs terlalu kasar terhadap lapisan film oli.</p>
  <h4>Batas Cakupan</h4><p>Proses metalurgi elektroplating dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konstruksi ke keawetan seal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengelas atau menggerinda batang piston yang tergores tanpa rekondisi lapisan krom ulang.</p>
  </details>
  <details>
  <summary><h3>D. Rasio batang piston standar ISO 3320 dan pilihan ukuran bore</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Penetapan seri diameter piston dan batang standar metrik untuk memudahkan ketersediaan suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi rasio batang piston standar ISO 3320 dan pilihan ukuran bore dengan menitikberatkan penetapan seri diameter piston dan batang standar metrik untuk memudahkan ketersediaan suku cadang.</p>
  <h4>Poin bahasan</h4><p>Penetapan seri diameter piston dan batang standar metrik untuk memudahkan ketersediaan suku cadang.</p>
  <h4>Definisi &amp; notasi</h4><p>Bore standar 25, 32, 40, 50, 63, 80, 100, 125, 160, 200 mm; rasio area $1:1,4$ hingga $1:2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada bore $D=100$ mm dan batang $d=56$ mm: $A_p=78,54$ cm&sup2;, $A_a=53,91$ cm&sup2;, rasio $A_p/A_a = 1,46$ [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemilihan rasio besar (1:2) untuk langkah panjang agar tahan tekuk Euler; latihan: hitung rasio luas untuk $D=100$ mm dan $d=70$ mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tabel ukuran kustom non-ISO.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan gaya dan kecepatan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter bore ganjil non-standar sehingga biaya seal dan perawatan melonjak.</p>
  </details>
  <details>
  <summary><h3>E. Perawatan, perbaikan lapangan, dan batas umur konstruksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Perbandingan kemudahan rekondisi seal tie-rod dibanding silinder welded tipe las mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi perawatan, perbaikan lapangan, dan batas umur konstruksi dengan menitikberatkan perbandingan kemudahan rekondisi seal tie-rod dibanding silinder welded tipe las mati.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kemudahan rekondisi seal tie-rod dibanding silinder welded tipe las mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Rebuild kit; gland cartridge; hone ulang; uji kebocoran pasca-servis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi: ukur kelonjongan tabung (ovality) dengan bore gauge di 3 titik langkah; jika melampaui batas toleransi pabrikan, ganti tabung [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder tie-rod bisa di-reseal di bengkel pabrik dalam 2 jam; latihan: susun checklist penerimaan ulang silinder rekondisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi biaya tenaga kerja bengkel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2; masuk ke gaya dan kecepatan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seal baru tanpa memeriksa keausan ovality barel sehingga seal cepat bocor lagi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Diferensial Area, Gaya Dorong-Tarik, dan Kecepatan Silinder</h2></summary>
<p><strong>Catatan:</strong> Menguasai perhitungan kuantitatif gaya, kecepatan, dan penguatan aliran balik pada silinder kerja tunggal dan ganda.</p>
  <details>
  <summary><h3>A. Gaya dorong (extend) dan gaya tarik (retract) ideal vs aktual</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pengaruh luas piston penuh $A_p$ dibanding luas anulus $A_a = A_p - A_r$ dan efisiensi mekanis seal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi gaya dorong (extend) dan gaya tarik (retract) ideal vs aktual dengan menitikberatkan pengaruh luas piston penuh $A_p$ dibanding luas anulus $A_a = A_p - A_r$ dan efisiensi mekanis seal.</p>
  <h4>Poin bahasan</h4><p>Pengaruh luas piston penuh $A_p$ dibanding luas anulus $A_a = A_p - A_r$ dan efisiensi mekanis seal.</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{ext} = p A_p \eta_m$; $F_{ret} = p (A_p - A_r) \eta_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $D=100$ mm, $d=56$ mm, $p=160$ bar, $\eta_m=0{,}92$: $F_{ext} = 115,61$ kN dan $F_{ret} = 79,36$ kN [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder press 115 kN dorong tetapi hanya ~79 kN tarik pada tekanan yang sama; latihan: hitung tekanan kerja yang dibutuhkan agar $F_{ext} = 100$ kN.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gesekan beban eksternal dan percepatan inersia (subbab D).</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 2D; berlanjut ke kecepatan subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan luas piston penuh saat menghitung gaya tarik sehingga kapasitas tarik dilebih-lebihkan.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan maju-mundur dan rasio diferensial kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Hubungan debit pompa $Q$ terhadap kecepatan ekstensi dan retraksi silinder single-rod.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi kecepatan maju-mundur dan rasio diferensial kecepatan dengan menitikberatkan hubungan debit pompa $Q$ terhadap kecepatan ekstensi dan retraksi silinder single-rod.</p>
  <h4>Poin bahasan</h4><p>Hubungan debit pompa $Q$ terhadap kecepatan ekstensi dan retraksi silinder single-rod.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_{ext} = Q \eta_v / A_p$; $v_{ret} = Q \eta_v / A_a$; $v_{ret}/v_{ext} = A_p/A_a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $Q=30$ L/min, $\eta_v=0{,}98$, $D=100$ mm, $d=56$ mm: $v_{ext} = 62,4$ mm/s dan $v_{ret} = 90,9$ mm/s [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kecepatan mundur 46% lebih cepat daripada kecepatan maju; latihan: hitung waktu siklus total untuk langkah 500 mm.</p>
  <h4>Batas Cakupan</h4><p>Efek kompresibilitas oli dan redaman cushion dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; relevan untuk sizing katup Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan waktu maju dan waktu mundur sama pada silinder batang tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Amplifikasi aliran balik (return flow) dan intensifikasi tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mengapa aliran keluar port cap saat retraksi lebih besar dari debit pompa dan bahaya tekanan balik tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi amplifikasi aliran balik (return flow) dan intensifikasi tekanan dengan menitikberatkan mengapa aliran keluar port cap saat retraksi lebih besar dari debit pompa dan bahaya tekanan balik tertutup.</p>
  <h4>Poin bahasan</h4><p>Mengapa aliran keluar port cap saat retraksi lebih besar dari debit pompa dan bahaya tekanan balik tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{ret} = v_{ret} A_p = Q (A_p/A_a)$; $p_{intens} = p (A_p/A_a)$ bila sisi cap tertutup. (asumsi efisiensi volumetrik $\eta_v = 0{,}98$ pada kondisi beban nominal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $Q=30$ L/min dan rasio area $1,46$: aliran balik saat mundur melonjak menjadi $Q_{ret} = 42,83$ L/min [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup arah NG6 tercekik saat retraksi meski debit pompa kecil; latihan: hitung lonjakan tekanan sisi cap jika saluran cap tertutup rapat saat sisi rod diberi 160 bar.</p>
  <h4>Batas Cakupan</h4><p>Sizing katup detail telah dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 06 kembali ke Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Hanya memakai debit pompa $Q$ saat memilih ukuran selang balik dan port katup arah.</p>
  </details>
  <details>
  <summary><h3>D. Gaya akselerasi, deselerasi, dan pengaruh back-pressure</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Penambahan komponen gaya inersia $F_a = m a$ serta pengurangan gaya bersih akibat tekanan balik di sisi lawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi gaya akselerasi, deselerasi, dan pengaruh back-pressure dengan menitikberatkan penambahan komponen gaya inersia $F_a = m a$ serta pengurangan gaya bersih akibat tekanan balik di sisi lawan.</p>
  <h4>Poin bahasan</h4><p>Penambahan komponen gaya inersia $F_a = m a$ serta pengurangan gaya bersih akibat tekanan balik di sisi lawan.</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{net} = p_1 A_1 - p_2 A_2 - F_{fric} = m a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mempercepat beban $m=1500$ kg dari 0 ke 0,2 m/s dalam 0,4 s ($a=0,5$ m/s&sup2;): gaya percepatan $F_a = 750$ N (di luar gesekan dan gravitasi) [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beban berat vertikal membutuhkan margin tekanan tambahan untuk percepatan awal; latihan: hitung tekanan tambahan untuk mengangkat 2000 kg dengan $a=0,8$ m/s&sup2;.</p>
  <h4>Batas Cakupan</h4><p>Dinamika getaran elastis fluida tidak diturunkan penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3A&ndash;B menuju peredaman cushion Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung gaya silinder hanya untuk beban statis saat aplikasi menuntut percepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Sirkuit regeneratif silinder untuk kecepatan maju tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Penggabungan aliran balik sisi rod ke sisi cap saat posisi regeneratif agar kecepatan maju meningkat dengan pompa lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi sirkuit regeneratif silinder untuk kecepatan maju tinggi dengan menitikberatkan penggabungan aliran balik sisi rod ke sisi cap saat posisi regeneratif agar kecepatan maju meningkat dengan pompa lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Penggabungan aliran balik sisi rod ke sisi cap saat posisi regeneratif agar kecepatan maju meningkat dengan pompa lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_{regen} = Q / A_r$ (menghasilkan gaya efektif hanya sebesar $p A_r$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila rasio $A_p/A_a = 2$ (luas $A_r = 0,5 A_p$), kecepatan maju regeneratif menjadi dua kali lipat kecepatan normal dengan konsekuensi gaya turun menjadi separuhnya [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gerak cepat pendekatan (rapid approach) pada press logam sebelum beralih ke mode tekan penuh; latihan: bandingkan kebutuhan debit pompa dengan dan tanpa sirkuit regeneratif.</p>
  <h4>Batas Cakupan</h4><p>Desain katup peralih dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3; menuju stabilitas tekuk dan langkah panjang Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai mode regeneratif saat membutuhkan gaya dorong penuh karena luas efektif hanya $A_r$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Analisis Tekuk Euler, Langkah Panjang, dan Pengaman Batang Piston</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi risiko kegagalan tekuk (buckling) batang piston saat mendorong beban tekan pada langkah panjang.</p>
  <details>
  <summary><h3>A. Fenomena tekuk (column buckling) pada batang piston ramping</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mengapa batang yang aman terhadap tegangan tekan luluh tetap dapat melengkung fatal saat langkah panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi fenomena tekuk (column buckling) pada batang piston ramping dengan menitikberatkan mengapa batang yang aman terhadap tegangan tekan luluh tetap dapat melengkung fatal saat langkah panjang.</p>
  <h4>Poin bahasan</h4><p>Mengapa batang yang aman terhadap tegangan tekan luluh tetap dapat melengkung fatal saat langkah panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kelangsingan; momen inersia penampang $I = \pi d^4/64$; panjang efektif $L_e = K L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batang $d=56$ mm ($E=207$ GPa) dengan panjang efektif $L_e = 1{,}0$ m: $F_{cr} = 986,3$ kN; bila $L_e$ naik menjadi 2,0 m, $F_{cr}$ anjlok ke 246,6 kN [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggandakan panjang efektif memangkas beban tekuk kritis hingga seperempatnya ($1/L_e^2$); latihan: hitung faktor keamanan terhadap beban tekan 115,6 kN.</p>
  <h4>Batas Cakupan</h4><p>Teori plastisitas kolom non-linier penuh berada di rumpun Kekuatan Material.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 3A; terkait langsung ke metode mounting Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek tegangan aksial $F/A$ tanpa memverifikasi tekuk Euler.</p>
  </details>
  <details>
  <summary><h3>B. Faktor panjang efektif ($K$) menurut jenis tumpuan mounting</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pengaruh konfigurasi pemasangan (clevis-clevis, fixed-guided, fixed-free, trunnion) terhadap $L_e$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi faktor panjang efektif ($K$) menurut jenis tumpuan mounting dengan menitikberatkan pengaruh konfigurasi pemasangan (clevis-clevis, fixed-guided, fixed-free, trunnion) terhadap $L_e$.</p>
  <h4>Poin bahasan</h4><p>Pengaruh konfigurasi pemasangan (clevis-clevis, fixed-guided, fixed-free, trunnion) terhadap $L_e$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed-free $K=2,0$; pin-pin $K=1,0$; fixed-pinned $K=0,7$; fixed-fixed $K=0,5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konservatif: gunakan nilai praktis $K$ dengan faktor keamanan $SF \ge 3,5$–$5,0$ untuk memperhitungkan eksentrisitas beban dan gesekan pin [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengubah mounting dari fixed-free menjadi pin-pin menaikkan ketahanan tekuk empat kali lipat; latihan: bandingkan $L_e$ untuk langkah 1200 mm pada dua tumpuan berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elemen hingga sambungan rangka.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4A dengan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $K=0,5$ pada konstruksi nyata yang memiliki kelonggaran pin dan rangka fleksibel.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan stop tube untuk mencegah tekuk dan beban radial bushing</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Fungsi selongsong spacer internal di dalam silinder guna membatasi langkah dan menjaga jarak antar titik tumpu piston&ndash;gland.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi penggunaan stop tube untuk mencegah tekuk dan beban radial bushing dengan menitikberatkan fungsi selongsong spacer internal di dalam silinder guna membatasi langkah dan menjaga jarak antar titik tumpu piston&ndash;gland.</p>
  <h4>Poin bahasan</h4><p>Fungsi selongsong spacer internal di dalam silinder guna membatasi langkah dan menjaga jarak antar titik tumpu piston&ndash;gland.</p>
  <h4>Definisi &amp; notasi</h4><p>Stop tube; bearing spacing; pengurangan gaya radial pada bushing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan praktis: tambahkan stop tube bila panjang tekuk melampaui ~1000 mm (umumnya +25 mm per tambahan 250 mm panjang efektif di atas ambang) [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder langkah 1,8 m menggunakan stop tube 100 mm agar piston tidak terlalu dekat ke gland saat ekstensi penuh; latihan: evaluasi dampaknya pada panjang tertutup silinder.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain ulir stop tube.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4A&ndash;B.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan stop tube demi memperpendek panjang badan silinder tanpa menghitung ulang reaksi radial bushing.</p>
  </details>
  <details>
  <summary><h3>D. Memilih diameter batang diperbesar (oversized rod) vs peredam luar</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Evaluasi trade-off menaikkan ukuran batang ($d$) terhadap kecepatan mundur, biaya, dan ketahanan tekuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi memilih diameter batang diperbesar (oversized rod) vs peredam luar dengan menitikberatkan evaluasi trade-off menaikkan ukuran batang ($d$) terhadap kecepatan mundur, biaya, dan ketahanan tekuk.</p>
  <h4>Poin bahasan</h4><p>Evaluasi trade-off menaikkan ukuran batang ($d$) terhadap kecepatan mundur, biaya, dan ketahanan tekuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio area 2:1; kenaikan momen inersia proporsional $d^4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Menaikkan diameter batang dari 56 mm ke 70 mm menaikkan momen inersia sebesar $(70/56)^4 = 2,44$ kali lipat [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila beban tekuk kritis tipis, memperbesar batang jauh lebih efektif daripada menaikkan mutu baja; latihan: cek perubahan gaya tarik saat batang membesar.</p>
  <h4>Batas Cakupan</h4><p>Analisis biaya pabrikasi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 2D dan Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan diameter batang tanpa memeriksa penurunan gaya tarik yang mungkin tak lagi cukup mengangkat beban.</p>
  </details>
  <details>
  <summary><h3>E. Batas kecepatan kritis dan defleksi lentur akibat berat sendiri</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pertimbangan pemasangan horizontal langkah panjang yang menimbulkan lendutan statis batang akibat gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi batas kecepatan kritis dan defleksi lentur akibat berat sendiri dengan menitikberatkan pertimbangan pemasangan horizontal langkah panjang yang menimbulkan lendutan statis batang akibat gravitasi.</p>
  <h4>Poin bahasan</h4><p>Pertimbangan pemasangan horizontal langkah panjang yang menimbulkan lendutan statis batang akibat gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Lendutan balok; batas kelurusan; alignment guide eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: pada silinder horizontal panjang, gunakan rel pemandu eksternal sehingga batang hanya menyalurkan gaya aksial murni [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pintu geser pabrik atau meja transfer panjang; latihan: identifikasi tanda keausan tidak merata di sisi bawah rod bushing.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan balok Euler-Bernoulli penuh.</p>
  <h4>Keterkaitan</h4><p>Menuju Bab 5 (cushion) dan Bab 8 (alignment).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan batang piston berfungsi sebagai pemandu linier beban geser.</p>
  </details>
  <details>
  <summary><h3>F. Studi kasus ringkas: verifikasi tekuk silinder pengangkat 10 ton</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Perhitungan terpadu memilih bore, batang, panjang efektif, faktor keamanan Euler, dan kebutuhan stop tube.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi studi kasus ringkas: verifikasi tekuk silinder pengangkat 10 ton dengan menitikberatkan perhitungan terpadu memilih bore, batang, panjang efektif, faktor keamanan Euler, dan kebutuhan stop tube.</p>
  <h4>Poin bahasan</h4><p>Perhitungan terpadu memilih bore, batang, panjang efektif, faktor keamanan Euler, dan kebutuhan stop tube.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban 98,1 kN; langkah 1,2 m; mounting clevis-clevis ($K=1,0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: dengan $D=100$ mm, $d=56$ mm, $L_e=1,4$ m (termasuk panjang bodi), $F_{cr} = 503,2$ kN &rarr; $SF = 5,13$ (aman) [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengecekan iteratif bila panjang total berubah karena clevis diperpanjang; latihan: hitung ulang $SF$ bila tumpuan berubah menjadi fixed-free ($K=2,0$).</p>
  <h4>Batas Cakupan</h4><p>Perancangan pin dan bracket struktur rangka diserahkan ke Kekuatan Material.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 2&ndash;4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai langkah saja ke $L_e$ tanpa menambahkan jarak ke pusat pin clevis.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Cushioning dan Peredaman Akhir Langkah (End-of-Stroke)</h2></summary>
<p><strong>Catatan:</strong> Membahas teknik memperlambat massa bergerak di akhir langkah silinder untuk mencegah benturan mekanis dan lonjakan tekanan.</p>
  <details>
  <summary><h3>A. Bahaya benturan end-of-stroke dan kebutuhan energi redaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mengapa energi kinetik $E_k = \frac{1}{2} m v^2$ harus diserap secara bertahap sebelum piston menabrak tutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi bahaya benturan end-of-stroke dan kebutuhan energi redaman dengan menitikberatkan mengapa energi kinetik $E_k = \frac{1}{2} m v^2$ harus diserap secara bertahap sebelum piston menabrak tutup.</p>
  <h4>Poin bahasan</h4><p>Mengapa energi kinetik $E_k = \frac{1}{2} m v^2$ harus diserap secara bertahap sebelum piston menabrak tutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik $E_k$; gaya perlambatan; panjang cushion $L_c$ (tipikal 20&ndash;50 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk beban $m=1000$ kg bergerak $v=0,3$ m/s: $E_k = 0,5 \times 1000 \times 0,09 = 45$ J; jika dihentikan sepanjang $L_c = 0,025$ m, gaya redaman rata-rata $45/0,025 = 1800$ N [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa cushion, benturan logam menghancurkan ulir piston dan memicu gelombang tekanan besar; latihan: hitung $E_k$ jika kecepatan digandakan menjadi 0,6 m/s.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan penyerap kejut eksternal karet/gas tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 3D; mendasari subbab B&ndash;E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas tekanan maksimum statis silinder mampu menyerap benturan akhir langkah berulang.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme cushion internal: plunger/spear dan katup jarum pengatur</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Penutupan jalur buang utama sehingga oli terperangkap melewati celah sempit teratur oleh jarum throttle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi mekanisme cushion internal: plunger/spear dan katup jarum pengatur dengan menitikberatkan penutupan jalur buang utama sehingga oli terperangkap melewati celah sempit teratur oleh jarum throttle.</p>
  <h4>Poin bahasan</h4><p>Penutupan jalur buang utama sehingga oli terperangkap melewati celah sempit teratur oleh jarum throttle.</p>
  <h4>Definisi &amp; notasi</h4><p>Cushion spear/sleeve; needle valve adjustment; integral bypass check.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja: saat spear masuk ke rongga, tekanan ruang cushion naik membentuk rem hidrolik; saat arah dibalik, bypass check membuka agar start-up awal tetap cepat [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cushion depan dan belakang terpisah pada silinder cepat; latihan: jelaskan efek bila sekrup jarum cushion disetel tertutup total.</p>
  <h4>Batas Cakupan</h4><p>Dimensi mikro tirus spear dibahas di manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; relevan untuk commissioning subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan sekrup pengatur cushion hingga mati total sehingga tekanan lonjakan meledakkan seal cap.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan tekanan puncak cushion dan profil perlambatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Hubungan gaya pengereman hidrolik, tekanan beban, dan batas tekanan nominal silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi perhitungan tekanan puncak cushion dan profil perlambatan dengan menitikberatkan hubungan gaya pengereman hidrolik, tekanan beban, dan batas tekanan nominal silinder.</p>
  <h4>Poin bahasan</h4><p>Hubungan gaya pengereman hidrolik, tekanan beban, dan batas tekanan nominal silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{cushion} = (F_{load} + m a_{dec}) / A_{cushion}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $p_{cushion}$ tidak melampaui tekanan puncak terizinkan silinder (biasanya 1,5x nominal sesaat); bila terlalu tinggi, perpanjang $L_c$ atau turunkan kecepatan pendekatan [S1][S2][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: profil spear tirus (tapered/stepped) menjaga deselerasi lebih rata dibanding spear silindris lurus; latihan: hitung kenaikan tekanan bila $L_c$ dipotong separuh.</p>
  <h4>Batas Cakupan</h4><p>Simulasi kompresibilitas transien tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan gaya dorong pompa yang tetap bekerja di sisi lawan selama fase cushion.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur penyetelan cushion di lapangan secara aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Langkah awal, pengujian pada kecepatan bertahap, dan pencegahan pantulan (rebound).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi prosedur penyetelan cushion di lapangan secara aman dengan menitikberatkan langkah awal, pengujian pada kecepatan bertahap, dan pencegahan pantulan (rebound).</p>
  <h4>Poin bahasan</h4><p>Langkah awal, pengujian pada kecepatan bertahap, dan pencegahan pantulan (rebound).</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci pas pengatur; pengunci nut; verifikasi suara dan getaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: buka jarum cushion 2&ndash;3 putaran penuh, jalankan silinder, tutup bertahap ¼ putaran tiap kali hingga berhenti halus tanpa benturan maupun lonjakan tajam [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika beban sering berubah, penyetelan dilakukan pada beban terberat; latihan: kenali gejala cushion terlalu ketat (gerak melambat tersendat jauh sebelum ujung).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol ramp elektronik (Buku 05 Bab 13).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pemeliharaan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyetel cushion dengan beban kosong lalu kaget ketika benturan keras terjadi saat beban penuh dipasang.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif eksternal: ramp katup proporsional dan shock absorber</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Kapan peredaman internal tidak lagi memadai sehingga perlu pengendalian deselerasi eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi alternatif eksternal: ramp katup proporsional dan shock absorber dengan menitikberatkan kapan peredaman internal tidak lagi memadai sehingga perlu pengendalian deselerasi eksternal.</p>
  <h4>Poin bahasan</h4><p>Kapan peredaman internal tidak lagi memadai sehingga perlu pengendalian deselerasi eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Soft-stop ramping; hydraulic buffer; proximity switch slowdown.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keputusan desain: gunakan slowdown eksternal (limit switch + katup aliran) untuk kecepatan tinggi di atas 0,5 m/s atau massa bergerak sangat besar [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin transfer baja berat memakai dua tahap kecepatan sebelum menyentuh cushion; latihan: bandingkan keandalan cushion internal vs sensor posisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang sirkuit ramp proporsional Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5; menuju seal dan kebocoran Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memaksa cushion internal standar sepanjang 25 mm menghentikan massa beberapa ton dari kecepatan tinggi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Seal, Kebocoran Internal, dan Pencegahan Kontaminasi Silinder</h2></summary>
<p><strong>Catatan:</strong> Membahas peran tiap jenis seal dalam silinder hidrolik, batas kebocoran piston, dan pencegahan kegagalan dini.</p>
  <details>
  <summary><h3>A. Fungsi tiap kelompok seal: piston, rod, wiper, dan wear ring</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pemetaan lokasi dan peran masing-masing elemen penahan tekanan dan pemandu mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi fungsi tiap kelompok seal: piston, rod, wiper, dan wear ring dengan menitikberatkan pemetaan lokasi dan peran masing-masing elemen penahan tekanan dan pemandu mekanis.</p>
  <h4>Poin bahasan</h4><p>Pemetaan lokasi dan peran masing-masing elemen penahan tekanan dan pemandu mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>Piston seal (double/single acting); rod seal; wiper/scraper; guide/wear ring; O-ring statis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemasangan: pastikan bibir wiper menghadap keluar untuk mengikis debu/air dan tidak pernah merusak film oli tipis yang melumasi rod seal [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kehilangan wear ring membuat kontak logam-ke-logam (scoring) pada barel; latihan: identifikasi fungsi buffer ring pada sistem bertekanan kejut.</p>
  <h4>Batas Cakupan</h4><p>Desain penampang elastomer dan komposisi kimia polimer tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 2C; mendasari subbab B&ndash;E.</p>
  <h4>Kesalahan umum</h4><p>Memasang seal bibir terbalik sehingga tekanan justru membuka bibir alih-alih merapatkannya.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan material seal: NBR, PU (poliuretan), FKM, dan PTFE</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Kesesuaian suhu operasi, ketahanan abrasi, gesekan breakaway, dan kompatibilitas fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pemilihan material seal: NBR, PU (poliuretan), FKM, dan PTFE dengan menitikberatkan kesesuaian suhu operasi, ketahanan abrasi, gesekan breakaway, dan kompatibilitas fluida.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian suhu operasi, ketahanan abrasi, gesekan breakaway, dan kompatibilitas fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>NBR (-30 s.d. +100 &deg;C); PU (tahan aus tinggi); FKM/Viton (suhu tinggi/HFD); PTFE (gesekan rendah/stick-slip minimal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan ringkas: gunakan PU untuk tekanan tinggi tugas berat, PTFE bermuatan perunggu untuk kecepatan tinggi atau anti stick-slip, dan FKM untuk suhu oli di atas 90 &deg;C [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti seal NBR dengan FKM saat beralih ke fluida sintetis tahan api; latihan: evaluasi penyebab seal mengeras dan retak pada silinder di dekat tungku.</p>
  <h4>Batas Cakupan</h4><p>Daftar kimia kompatibilitas ratusan merek oli di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan NBR standar pada lingkungan panas 115 &deg;C sehingga seal mengeras permanen.</p>
  </details>
  <details>
  <summary><h3>C. Kebocoran internal (bypass piston) vs eksternal (rod seal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Perbedaan gejala, risiko keselamatan, dan metode pengujian isolasi kebocoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi kebocoran internal (bypass piston) vs eksternal (rod seal) dengan menitikberatkan perbedaan gejala, risiko keselamatan, dan metode pengujian isolasi kebocoran.</p>
  <h4>Poin bahasan</h4><p>Perbedaan gejala, risiko keselamatan, dan metode pengujian isolasi kebocoran.</p>
  <h4>Definisi &amp; notasi</h4><p>Internal bypass; external weeping/dripping; hydraulic drift.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gejala khas: bila silinder merosot perlahan namun batang luar kering sempurna, curigai kebocoran internal piston seal (atau katup arah); bila batang berminyak menetes, periksa rod seal [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian tekanan satu sisi pada posisi ujung langkah mendeteksi aliran balik di port lawan; latihan: jelaskan bahaya pengujian tanpa pengganjal beban.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kebocoran katup telah dibahas di Buku 05 Bab 17.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke troubleshooting Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar silinder karena drift tanpa mengisolasi apakah penyebabnya seal piston atau spool katup.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena dieseling, ekstrusi seal, dan backup ring</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Kerusakan seal akibat celah terlalu lebar pada tekanan tinggi atau penyalaan kompresi udara terjebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi fenomena dieseling, ekstrusi seal, dan backup ring dengan menitikberatkan kerusakan seal akibat celah terlalu lebar pada tekanan tinggi atau penyalaan kompresi udara terjebak.</p>
  <h4>Poin bahasan</h4><p>Kerusakan seal akibat celah terlalu lebar pada tekanan tinggi atau penyalaan kompresi udara terjebak.</p>
  <h4>Definisi &amp; notasi</h4><p>Extrusion gap; backup ring (PTFE/POM); thermal dieseling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat tekanan melampaui ~160 bar atau celah membesar karena keausan guide ring, backup ring wajib dipasang di sisi tekanan rendah agar elastomer tidak terjepit masuk ke celah logam [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bekas gigitan kecil-kecil (nibbling) pada tepi belakang seal menandakan ekstrusi; latihan: identifikasi ciri hangus hitam pada seal akibat udara terjebak (dieseling).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elemen hingga deformasi elastomer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6A&ndash;B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemasangan backup ring ketika mengganti seal pada silinder 250 bar.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur bleeding udara dan pencegahan masuknya kotoran</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Langkah membuang udara terjebak saat pemasangan baru serta peran breather dan wiper pada lingkungan berdebu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi prosedur bleeding udara dan pencegahan masuknya kotoran dengan menitikberatkan langkah membuang udara terjebak saat pemasangan baru serta peran breather dan wiper pada lingkungan berdebu.</p>
  <h4>Poin bahasan</h4><p>Langkah membuang udara terjebak saat pemasangan baru serta peran breather dan wiper pada lingkungan berdebu.</p>
  <h4>Definisi &amp; notasi</h4><p>Bleed port; aerasi; rod bellows/boot; ISO 4406.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: jalankan silinder tanpa beban dengan tekanan rendah pada langkah penuh bolak-balik hingga gerakan halus dan tidak kenyal; kendurkan bleed plug secara terkendali bila tersedia [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder di pabrik semen memakai tambahan pelindung boot lipat pada batang; latihan: jelaskan bahaya partikel silika terhadap rod seal.</p>
  <h4>Batas Cakupan</h4><p>Detail kode filtrasi ISO 4406 telah dibahas di Buku 05 Bab 16C.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6; berlanjut ke mounting dan alignment Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memulai uji tekanan penuh langsung setelah perakitan silinder ketika udara masih memenuhi ruang cap.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Mounting, Alignment, dan Beban Side-Load</h2></summary>
<p><strong>Catatan:</strong> Menguraikan berbagai konfigurasi pemasangan silinder dan teknik menghindari beban samping yang merusak seal serta bushing.</p>
  <details>
  <summary><h3>A. Klasifikasi mounting: fixed-line, fixed-non-line, dan pivot</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Perbandingan flange depan/belakang, foot mount, clevis, dan trunnion terhadap jalur gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi klasifikasi mounting: fixed-line, fixed-non-line, dan pivot dengan menitikberatkan perbandingan flange depan/belakang, foot mount, clevis, dan trunnion terhadap jalur gaya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan flange depan/belakang, foot mount, clevis, dan trunnion terhadap jalur gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Centerline mount (flange, clevis, trunnion); offset mount (foot/lug).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip utama: gaya dorong ideal harus segaris sumbu batang (centerline) agar tidak menimbulkan momen guling yang menekan baut mounting dan merusak gland [S1][S2][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: foot mount berisiko mengalami momen lentur sehingga perlu pin dowel (shear pin) untuk menahan geser; latihan: kelompokkan 5 gaya mounting standar ISO 6020-2.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan las braket rangka tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 4B; mendasari subbab B&ndash;E.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan gesekan baut foot mount semata tanpa kunci geser (shear key) pada beban berat.</p>
  </details>
  <details>
  <summary><h3>B. Dampak beban side-load terhadap keausan gland dan barel</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mekanisme rusaknya bearing band, kebocoran rod seal, dan ovalisasi tabung akibat gaya tegak lurus sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi dampak beban side-load terhadap keausan gland dan barel dengan menitikberatkan mekanisme rusaknya bearing band, kebocoran rod seal, dan ovalisasi tabung akibat gaya tegak lurus sumbu.</p>
  <h4>Poin bahasan</h4><p>Mekanisme rusaknya bearing band, kebocoran rod seal, dan ovalisasi tabung akibat gaya tegak lurus sumbu.</p>
  <h4>Definisi &amp; notasi</h4><p>Side-load $F_s$; sudut ketidaksejajaran $\theta$; tekanan kontak bushing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Akibat eksentrisitas sekecil $1^\circ$ pada gaya 100 kN, komponen gaya samping mencapai $F_s = 100\sin 1^\circ = 1,75$ kN yang bekerja langsung mengikis sisi samping gland [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang silinder menjadi mengilap satu sisi sebelum mulai bocor; latihan: hitung $F_s$ jika ketidaksejajaran mencapai $3^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Analisis tribologi Archard detail tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7A ke umur pakai seal Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kekencangan seal untuk mengatasi kebocoran akibat side-load tanpa meluruskan rangka.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan clevis, spherical bearing, dan trunnion untuk beban melengkung</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Menyerap perubahan sudut gerak mekanisme lengan/boom secara bebas tanpa menjepit batang piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi penggunaan clevis, spherical bearing, dan trunnion untuk beban melengkung dengan menitikberatkan menyerap perubahan sudut gerak mekanisme lengan/boom secara bebas tanpa menjepit batang piston.</p>
  <h4>Poin bahasan</h4><p>Menyerap perubahan sudut gerak mekanisme lengan/boom secara bebas tanpa menjepit batang piston.</p>
  <h4>Definisi &amp; notasi</h4><p>Clevis pin; spherical plain bearing; central/head/cap trunnion.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan: bila lintasan kerja membentuk busur (mis. pengungkit/boom), wajib gunakan tumpuan pivot di kedua ujung agar silinder bebas mengikuti sudut gerak [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan ekskavator atau pintu angkat ayun; latihan: bandingkan posisi trunnion kepala vs tengah terhadap panjang tekuk.</p>
  <h4>Batas Cakupan</h4><p>Sizing bantalan spherical bearing lengkap berada di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7A&ndash;B.</p>
  <h4>Kesalahan umum</h4><p>Memasang silinder flange kaku pada mekanisme yang bergerak melengkung sehingga batang bengkok.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi alignment dan penggunaan rod eye / coupler fleksibel</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Metode penyetelan kelurusan dengan dial indicator dan penggunan self-aligning coupler untuk mengatasi kesalahan posisi minor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi toleransi alignment dan penggunaan rod eye / coupler fleksibel dengan menitikberatkan metode penyetelan kelurusan dengan dial indicator dan penggunan self-aligning coupler untuk mengatasi kesalahan posisi minor.</p>
  <h4>Poin bahasan</h4><p>Metode penyetelan kelurusan dengan dial indicator dan penggunan self-aligning coupler untuk mengatasi kesalahan posisi minor.</p>
  <h4>Definisi &amp; notasi</h4><p>Parallelism; coaxiality; self-aligning rod coupler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: ukur simpangan sumbu pada posisi tertarik penuh dan terdorong penuh; koreksi dengan shim presisi hingga deviasi masuk batas toleransi pabrikan sebelum mengencangkan baut akhir [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: self-aligning coupler mengizinkan sedikit pergeseran radial (&plusmn;0,5&ndash;1 mm) tanpa mentransfer momen lentur ke batang; latihan: susun urutan pemeriksaan alignment 4 langkah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas laser shaft alignment khusus turbin.</p>
  <h4>Keterkaitan</h4><p>Relevan terhadap instalasi lapangan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengelas sambungan ujung batang kaku ke beban tanpa coupler pada rangka yang mudah melendut.</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi baut mounting, pin, dan keausan bushing pivot</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pencegahan kelonggaran mendadak dan pembesaran lubang telinga clevis (elongation).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi inspeksi baut mounting, pin, dan keausan bushing pivot dengan menitikberatkan pencegahan kelonggaran mendadak dan pembesaran lubang telinga clevis (elongation).</p>
  <h4>Poin bahasan</h4><p>Pencegahan kelonggaran mendadak dan pembesaran lubang telinga clevis (elongation).</p>
  <h4>Definisi &amp; notasi</h4><p>Pin hardening; grease fitting; axial play.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal cek: lumasi spherical bearing sesuai jam kerja, cek kelonggaran radial pin dengan pry bar saat beban ditopang aman, dan periksa retak rambut di sekitar lasan clevis [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keausan pin clevis 1 mm memicu suara benturan berulang dan kelelahan logam; latihan: susun daftar periksa pivot bulanan.</p>
  <h4>Batas Cakupan</h4><p>Metode NDT ultrasonik las penuh di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7; menuju standar ISO silinder Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelumasan pin pivot sehingga pin macet dan mengubah sambungan pivot menjadi kaku.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Standar Dimensi ISO 6020-2:2015 dan ISO 6022:2006</h2></summary>
<p><strong>Catatan:</strong> Menerapkan pembacaan kode identifikasi dan kesesuaian dimensi pemasangan silinder seri 16 MPa dan 25 MPa.</p>
  <details>
  <summary><h3>A. Cakupan ISO 6020-2:2015 (seri kompak 16 MPa / 160 bar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Rentang diameter bore 25&ndash;200 mm, tipe konstruksi tie-rod ringkas, dan kode gaya pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi cakupan ISO 6020-2:2015 (seri kompak 16 MPa / 160 bar) dengan menitikberatkan rentang diameter bore 25&ndash;200 mm, tipe konstruksi tie-rod ringkas, dan kode gaya pemasangan.</p>
  <h4>Poin bahasan</h4><p>Rentang diameter bore 25&ndash;200 mm, tipe konstruksi tie-rod ringkas, dan kode gaya pemasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 6020-2:2015; nominal pressure 16 MPa (160 bar); bore 25&ndash;200 mm; ME5, ME6, MP1, MP3, MP5, MT4, MS2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencocokan: verifikasi tekanan kerja kontinu, kode mounting (mis. MP5 clevis spherical), ukuran ulir ujung batang (KK), dan dimensi port cairan sebelum substitusi antar merek [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini mesin produksi otomotif mengandalkan ISO 6020-2 agar suku cadang dari berbagai pemasok dapat langsung ditukar; latihan: jelaskan arti kode MT4 vs ME5.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin tabel dimensi koordinat penuh milik ISO.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1E dan Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua silinder 160 bar di pasaran otomatis mematuhi dimensi ISO 6020-2.</p>
  </details>
  <details>
  <summary><h3>B. Cakupan ISO 6022:2006 (seri tugas berat 25 MPa / 250 bar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Konstruksi mill-type kokoh, bore 50&ndash;200+ mm, rasio batang 1:1,65 atau 1:2, serta standar port.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi cakupan ISO 6022:2006 (seri tugas berat 25 MPa / 250 bar) dengan menitikberatkan konstruksi mill-type kokoh, bore 50&ndash;200+ mm, rasio batang 1:1,65 atau 1:2, serta standar port.</p>
  <h4>Poin bahasan</h4><p>Konstruksi mill-type kokoh, bore 50&ndash;200+ mm, rasio batang 1:1,65 atau 1:2, serta standar port.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 6022:2006; nominal pressure 25 MPa (250 bar); rasio 1:1,65 &amp; 1:2; MF3, MF4, MP3, MP5, MT4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: pastikan ukuran port dan rating tekanan flensa/drat cocok untuk debit tinggi dan guncangan mekanis seri 250 bar [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik baja, pengepresan berat, dan bendungan air; latihan: bandingkan diameter batang pada bore 100 mm di ISO 6020-2 vs ISO 6022.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji fatik tekan jutaan siklus pabrik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab A.</p>
  <h4>Kesalahan umum</h4><p>Memasang silinder ISO 6020-2 pada sistem 250 bar karena ukuran bore-nya kebetulan sama.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi ulir ujung batang, panjang langkah, dan port fluida</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Konvensi penulisan kode pesanan silinder lengkap agar tidak terjadi kesalahan panjang tertutup maupun jenis drat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi identifikasi ulir ujung batang, panjang langkah, dan port fluida dengan menitikberatkan konvensi penulisan kode pesanan silinder lengkap agar tidak terjadi kesalahan panjang tertutup maupun jenis drat.</p>
  <h4>Poin bahasan</h4><p>Konvensi penulisan kode pesanan silinder lengkap agar tidak terjadi kesalahan panjang tertutup maupun jenis drat.</p>
  <h4>Definisi &amp; notasi</h4><p>Port BSPP (ISO 1179) vs metrik (ISO 6149); female/male rod thread; stroke tolerance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist verifikasi pesanan: (1) bore/rod; (2) stroke aktual; (3) mounting; (4) jenis port dan posisi (12/3/6/9 o'clock); (5) cushion depan/belakang; (6) tipe seal [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: salah posisi port mengharuskan adaptor siku tambahan yang memicu bocor dan rugi tekan; latihan: uraikan spesifikasi lengkap 1 unit silinder ISO 6020-2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar benang NPT/SAE penuh.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung ke BOM Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Memesan silinder hanya dengan menyebutkan bore dan stroke tanpa mengonfirmasi kode mounting dan jenis port.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi pemasangan dan ruang gerak bebas (clearance envelope)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Memastikan badan silinder, port selang, dan baut tidak berbenturan dengan rangka mesin saat bergerak di seluruh langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi toleransi pemasangan dan ruang gerak bebas (clearance envelope) dengan menitikberatkan memastikan badan silinder, port selang, dan baut tidak berbenturan dengan rangka mesin saat bergerak di seluruh langkah.</p>
  <h4>Poin bahasan</h4><p>Memastikan badan silinder, port selang, dan baut tidak berbenturan dengan rangka mesin saat bergerak di seluruh langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Closed length (XV/ZJ); stroke; swept envelope.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa jarak aman saat ekstensi penuh, retraksi penuh, dan sudut pivot maksimum untuk menjamin selang fleksibel tidak tertekuk tajam atau tertarik tegang [S1][S2][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder trunnion berputar sedikit selama langkah sehingga selang kaku langsung patah; latihan: petakan ruang bebas minimum untuk instalasi clevis.</p>
  <h4>Batas Cakupan</h4><p>Desain sistem rantai kabel/selang (energy chain) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan ruang untuk fitting siku dan selang saat membuat tata letak ruang mesin yang sempit.</p>
  </details>
  <details>
  <summary><h3>E. Batas keselamatan tekanan, suhu, dan inspeksi visual sesuai ISO 4413</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Kesesuaian tekanan puncak sistem dengan rating komponen, perlindungan pipa, dan label peringatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi batas keselamatan tekanan, suhu, dan inspeksi visual sesuai ISO 4413 dengan menitikberatkan kesesuaian tekanan puncak sistem dengan rating komponen, perlindungan pipa, dan label peringatan.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian tekanan puncak sistem dengan rating komponen, perlindungan pipa, dan label peringatan.</p>
  <h4>Definisi &amp; notasi</h4><p>MAWP; thermal relief; protective guards; zero-energy LOTO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketentuan EN ISO 4413: tekanan maksimum yang dihasilkan pompa/intensifikasi maupun ekspansi termal ruang tertutup tidak boleh melampaui rating silinder [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder luar ruangan membutuhkan thermal relief atau katup bypass saat mesin dimatikan di bawah terik matahari; latihan: susun 4 titik audit keselamatan silinder.</p>
  <h4>Batas Cakupan</h4><p>Regulasi K3 lokal nasional tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8; berlanjut ke studi kasus pemeliharaan silinder Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahaya intensifikasi tekanan sisi rod saat saluran keluar terblokir.</p>
  </details>
  <details>
  <summary><h3>F. Latihan integrasi seleksi silinder lengkap (berbasis ISO 6020-2/6022)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Latihan ujung-ke-ujung dari kebutuhan gaya dan kecepatan hingga pemilihan seri ISO dan verifikasi tekuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi latihan integrasi seleksi silinder lengkap (berbasis ISO 6020-2/6022) dengan menitikberatkan latihan ujung-ke-ujung dari kebutuhan gaya dan kecepatan hingga pemilihan seri ISO dan verifikasi tekuk.</p>
  <h4>Poin bahasan</h4><p>Latihan ujung-ke-ujung dari kebutuhan gaya dan kecepatan hingga pemilihan seri ISO dan verifikasi tekuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya dorong 80 kN; tekanan maks 160 bar; stroke 800 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hasil hitung: untuk $F_{ext}=80$ kN, $p=160$ bar, $\eta_m=0,92$ &rarr; $A_p \ge 54,35$ cm&sup2; ($D \ge 83,2$ mm) &rarr; pilih bore standar $D=100$ mm (ISO 6020-2) [S1][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memvalidasi kembali apakah beban tarik dan kecepatan mundur sesuai spesifikasi motor pompa; latihan: ulangi pemilihan untuk tekanan kerja 250 bar (ISO 6022).</p>
  <h4>Batas Cakupan</h4><p>Desain rangka dudukan mesin diserahkan ke disiplin struktur.</p>
  <h4>Keterkaitan</h4><p>Sintesis bagian silinder (Bab 2&ndash;8).</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter bore tepat pas di atas batas ideal tanpa menyisakan margin untuk penurunan tekanan jalur.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Troubleshooting dan Pemeliharaan Silinder Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Mendiagnosis gejala kerusakan silinder secara sistematis sebelum membongkar komponen dari mesin.</p>
  <details>
  <summary><h3>A. Pohon diagnosa: silinder tidak bergerak, lambat, atau tersendat (stick-slip)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Memisahkan penyebab hidrolik (debit kurang, relief terbuka, udara) dari penyebab mekanis (binding, misaligned).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pohon diagnosa: silinder tidak bergerak, lambat, atau tersendat (stick-slip) dengan menitikberatkan memisahkan penyebab hidrolik (debit kurang, relief terbuka, udara) dari penyebab mekanis (binding, misaligned).</p>
  <h4>Poin bahasan</h4><p>Memisahkan penyebab hidrolik (debit kurang, relief terbuka, udara) dari penyebab mekanis (binding, misaligned).</p>
  <h4>Definisi &amp; notasi</h4><p>Stick-slip; air entrapment; mechanical binding; internal bypass.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan cek: (1) pantau tekanan gauge saat perintah dijalankan; (2) periksa suhu badan silinder; (3) lakukan uji bleeding udara; (4) lepas beban mekanis untuk cek kelancaran gerak [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gerakan tersendat pada kecepatan sangat lambat umumnya dipicu gesekan seal atau udara terjebak; latihan: bedakan gejala tekanan tinggi (binding) vs tekanan rendah (bocor).</p>
  <h4>Batas Cakupan</h4><p>Diagnostik katup arah/relief dibahas rinci di Buku 05 Bab 18.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 6&ndash;7.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar silinder tanpa memeriksa apakah tekanan pompa benar-benar tiba di port silinder.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosa drift beban dan uji isolasi kebocoran piston seal</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Memastikan sumber kebocoran internal dengan pengujian tekanan terkendali tanpa menebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi diagnosa drift beban dan uji isolasi kebocoran piston seal dengan menitikberatkan memastikan sumber kebocoran internal dengan pengujian tekanan terkendali tanpa menebak.</p>
  <h4>Poin bahasan</h4><p>Memastikan sumber kebocoran internal dengan pengujian tekanan terkendali tanpa menebak.</p>
  <h4>Definisi &amp; notasi</h4><p>End-stroke bypass test; mechanical lock safety.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: ganjal beban aman, jalankan silinder hingga ujung langkah, matikan tekanan dan amati port lawan (hanya oleh personel terlatih dengan LOTO ketat) untuk mendeteksi aliran bypass piston [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aliran kontinu dari port cap saat sisi rod bertekanan di ujung langkah membuktikan piston seal rusak; latihan: catat 3 tindakan pencegahan sebelum melepas selang uji.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan kamera termal manifold dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahaya semprotan oli bertekanan tinggi (injection injury) saat menguji port lepas.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi kebocoran eksternal, goresan batang, dan kontaminasi air</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mengidentifikasi tanda awal kegagalan rod seal, korosi pitting, dan oli berbusa/emulsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi inspeksi kebocoran eksternal, goresan batang, dan kontaminasi air dengan menitikberatkan mengidentifikasi tanda awal kegagalan rod seal, korosi pitting, dan oli berbusa/emulsi.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi tanda awal kegagalan rod seal, korosi pitting, dan oli berbusa/emulsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Weeping vs dripping; chrome flaking; water ingress.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan: periksa kondisi wiper, ukur goresan kuku pada batang krom, dan bersihkan kotoran mengering yang menempel pada permukaan kerja [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lapisan oli keruh seperti susu menandakan kontaminasi air masuk melalui wiper rusak; latihan: susun inspeksi visual harian 5 menit.</p>
  <h4>Batas Cakupan</h4><p>Uji kadar air laboratorium Karl Fischer di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menambal sementara batang tergores dengan pita atau epoksi biasa.</p>
  </details>
  <details>
  <summary><h3>D. Program pemeliharaan preventif dan log kondisi silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pencatatan riwayat jam kerja, siklus langkah, suhu kerja, dan interval penggantian kit seal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi program pemeliharaan preventif dan log kondisi silinder dengan menitikberatkan pencatatan riwayat jam kerja, siklus langkah, suhu kerja, dan interval penggantian kit seal.</p>
  <h4>Poin bahasan</h4><p>Pencatatan riwayat jam kerja, siklus langkah, suhu kerja, dan interval penggantian kit seal.</p>
  <h4>Definisi &amp; notasi</h4><p>PM schedule; MTBF; trending kebocoran; rebuild history.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal ringkas: harian = visual batang/rembesan; bulanan = pelumasan pivot &amp; cek kekencangan baut mounting; tahunan = cek ovality/alignment &amp; evaluasi oli [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mendeteksi kelonggaran pin clevis sejak dini mencegah kerusakan gland mahal; latihan: buat log perawatan 1 lembar untuk 4 silinder press.</p>
  <h4>Batas Cakupan</h4><p>Software CMMS perusahaan di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9; mulai masuk ke motor hidrolik Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan silinder hingga benar-benar bocor besar dan merusak barel sebelum dijadwalkan servis.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur pelepasan dan pemasangan kembali silinder yang aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Langkah LOTO, penopangan beban mekanis, pelindung batang saat pengangkutan, dan pengisian oli awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi prosedur pelepasan dan pemasangan kembali silinder yang aman dengan menitikberatkan langkah LOTO, penopangan beban mekanis, pelindung batang saat pengangkutan, dan pengisian oli awal.</p>
  <h4>Poin bahasan</h4><p>Langkah LOTO, penopangan beban mekanis, pelindung batang saat pengangkutan, dan pengisian oli awal.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO; rigging sling; thread protection; commissioning warm-up.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) turunkan atau ganjal beban secara mekanis; (2) buang seluruh tekanan hidrolik hingga 0 bar; (3) beri label selang sebelum dilepas; (4) tutup semua port dengan plug bersih [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengangkat silinder besar dengan sling kain non-abrasif jauh dari permukaan krom batang; latihan: urutkan kembali 6 langkah pelepasan aman.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi juru ikat (rigger) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjembatani bagian silinder (Bab 2&ndash;9) ke motor hidrolik (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memasang silinder langsung ke tekanan penuh sebelum membuang udara dan memverifikasi arah gerak.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Pengantar Motor Hidrolik: Prinsip, Parameter, dan Persamaan Dasar</h2></summary>
<p><strong>Catatan:</strong> Memulai bagian aktuator rotari dengan pemetaan hubungan tekanan, torsi, debit, dan putaran pada motor hidrolik.</p>
  <details>
  <summary><h3>A. Prinsip kebalikan pompa vs motor dan perbedaan konstruksi kunci</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mengapa motor hidrolik harus dirancang menerima aliran masuk bertekanan di dua arah dan memiliki drain casing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi prinsip kebalikan pompa vs motor dan perbedaan konstruksi kunci dengan menitikberatkan mengapa motor hidrolik harus dirancang menerima aliran masuk bertekanan di dua arah dan memiliki drain casing.</p>
  <h4>Poin bahasan</h4><p>Mengapa motor hidrolik harus dirancang menerima aliran masuk bertekanan di dua arah dan memiliki drain casing.</p>
  <h4>Definisi &amp; notasi</h4><p>Bidirectional rotation; case drain port L; symmetric port sizing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbedaan: pompa mengandalkan tekanan rendah di sisi hisap, sedangkan motor sering mengalami tekanan tinggi di kedua port sekaligus sehingga wajib dilengkapi jalur drain eksternal ke tangki [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengoperasikan pompa gear non-seimbang sebagai motor tanpa drain sering memecahkan shaft seal; latihan: sebutkan 3 perbedaan fisik motor vs pompa.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi detail pompa dibahas di Buku 03/04.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1C&ndash;D; berlanjut ke subbab B&ndash;E.</p>
  <h4>Kesalahan umum</h4><p>Memasang pompa hidrolik standar sebagai motor lalu menutup port drain casing.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan torsi teoritis, torsi aktual, dan starting torque</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Hubungan langsung antara beda tekanan $\Delta p$, volume perpindahan $D_m$, dan efisiensi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi persamaan torsi teoritis, torsi aktual, dan starting torque dengan menitikberatkan hubungan langsung antara beda tekanan $\Delta p$, volume perpindahan $D_m$, dan efisiensi mekanis.</p>
  <h4>Poin bahasan</h4><p>Hubungan langsung antara beda tekanan $\Delta p$, volume perpindahan $D_m$, dan efisiensi mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{th} = \Delta p D_m / (2\pi)$; $T_{act} = T_{th} \eta_m$; $T_{start} \le T_{run}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $D_m = 80$ cm&sup3;/rev, $\Delta p = 160$ bar, $\eta_m = 0{,}90$: $T_{th} = 203,7$ N&middot;m dan $T_{act} = 183,3$ N&middot;m [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: efisiensi mekanis awal (starting) umumnya 10&ndash;20% lebih rendah akibat gesekan statis; latihan: hitung tekanan yang dibutuhkan untuk menghasilkan torsi 250 N&middot;m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika inersia beban torsional penuh.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada semua tipe motor Bab 11&ndash;14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan torsi putar kontinu ($T_{run}$) saat memverifikasi apakah motor mampu memulai beban dari diam.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan kecepatan rotasi, debit aktual, dan kapasitas daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pengaruh efisiensi volumetrik $\eta_v$ dan keausan terhadap penurunan kecepatan di bawah beban berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi persamaan kecepatan rotasi, debit aktual, dan kapasitas daya dengan menitikberatkan pengaruh efisiensi volumetrik $\eta_v$ dan keausan terhadap penurunan kecepatan di bawah beban berat.</p>
  <h4>Poin bahasan</h4><p>Pengaruh efisiensi volumetrik $\eta_v$ dan keausan terhadap penurunan kecepatan di bawah beban berat.</p>
  <h4>Definisi &amp; notasi</h4><p>$n = (Q \eta_v / D_m) \times 60$ dengan $Q$ [m&sup3;/s] dan $D_m$ [m&sup3;/rev]; bentuk praktis: $n\text{ [rpm]} = \frac{1000 \cdot Q\text{ [L/min]} \cdot \eta_v}{D_m\text{ [cm}^3\text{/rev]}}$; $P_{out} = T_{act} \omega = 2\pi n T_{act} / 60$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $Q = 60$ L/min, $D_m = 80$ cm&sup3;/rev, $\eta_v = 0{,}92$: $n = 690,0$ rpm dan $P_{out} = 13,25$ kW [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kecepatan turun saat beban tekanan naik karena kebocoran internal membesar; latihan: hitung debit yang diperlukan agar putaran mencapai 900 rpm.</p>
  <h4>Batas Cakupan</h4><p>Efek variasi viskositas diulas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi satuan $D_m$ dari cm&sup3;/rev ke m&sup3;/rev saat menghitung $n$ dan $T$.</p>
  </details>
  <details>
  <summary><h3>D. Kurva efisiensi dan peta performa (torque-speed-pressure map)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Cara membaca grafik pabrikan untuk menemukan daerah kerja optimal (sweet spot) dan batas kecepatan minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi kurva efisiensi dan peta performa (torque-speed-pressure map) dengan menitikberatkan cara membaca grafik pabrikan untuk menemukan daerah kerja optimal (sweet spot) dan batas kecepatan minimum.</p>
  <h4>Poin bahasan</h4><p>Cara membaca grafik pabrikan untuk menemukan daerah kerja optimal (sweet spot) dan batas kecepatan minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum stable speed; maximum intermittent pressure; power envelope.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca peta: plot titik operasi $(n, T)$ pada kurva motor; pastikan berada di bawah garis tekanan kontinu dan di atas kecepatan minimum stabil agar putaran tidak tersendat [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor piston bekerja paling efisien di tekanan sedang-tinggi dan kecepatan menengah; latihan: identifikasi titik rugi panas terbesar pada peta.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan persamaan energi Bab 1A.</p>
  <h4>Keterkaitan</h4><p>Dipakai saat seleksi akhir Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan motor di luar batas kecepatan minimum stabil hingga terjadi cogging/tersendat.</p>
  </details>
  <details>
  <summary><h3>E. Beban radial dan aksial pada poros motor (shaft bearing limits)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Batas kekuatan bantalan poros saat digandeng langsung ke roda, pulley, atau rantai dibandingkan kopling fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi beban radial dan aksial pada poros motor (shaft bearing limits) dengan menitikberatkan batas kekuatan bantalan poros saat digandeng langsung ke roda, pulley, atau rantai dibandingkan kopling fleksibel.</p>
  <h4>Poin bahasan</h4><p>Batas kekuatan bantalan poros saat digandeng langsung ke roda, pulley, atau rantai dibandingkan kopling fleksibel.</p>
  <h4>Definisi &amp; notasi</h4><p>Overhung load; radial load $F_r$; axial load $F_a$; flexible coupling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keselamatan mekanis: hindari menggantung rantai/pulley berat langsung pada poros motor tanpa memeriksa grafik beban radial katalog atau memasang outboard bearing [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros motor patah kelelahan akibat tarikan sabuk terlalu kencang; latihan: pilih antara direct coupling vs jackshaft bearing untuk penggerak konveyor.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan umur bantalan $L_{10}$ lengkap berada di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10; masuk ke tipe motor gear Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap poros motor hidrolik sanggup menahan tarikan rantai besar seperti poros gearbox berat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Motor Roda Gigi (Gear Motor)</h2></summary>
<p><strong>Catatan:</strong> Membahas konstruksi sederhana, ekonomis, dan ketahanan kontaminasi motor roda gigi eksternal dan internal.</p>
  <details>
  <summary><h3>A. Prinsip kerja motor gear eksternal: keseimbangan dan kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Bagaimana tekanan fluida mendorong profil gigi untuk menghasilkan torsi kontinu dan sumber rugi volumetrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi prinsip kerja motor gear eksternal: keseimbangan dan kebocoran dengan menitikberatkan bagaimana tekanan fluida mendorong profil gigi untuk menghasilkan torsi kontinu dan sumber rugi volumetrik.</p>
  <h4>Poin bahasan</h4><p>Bagaimana tekanan fluida mendorong profil gigi untuk menghasilkan torsi kontinu dan sumber rugi volumetrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Spur/helical gears; tip clearance; axial pressure plate.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip: aliran masuk mendorong sisi luar gigi menuju keluaran; kebocoran terjadi melewati celah ujung gigi dan sisi pelat tekan sehingga $\eta_v$ turun pada tekanan tinggi dan rpm rendah [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggerak kipas radiator mesin industri dan konveyor ringan; latihan: jelaskan mengapa motor gear jarang dipakai untuk aplikasi di bawah 300 rpm.</p>
  <h4>Batas Cakupan</h4><p>Geometri involut roda gigi dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 10; dibandingkan dengan vane di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor gear murah untuk aplikasi torsi awal tinggi putaran lambat.</p>
  </details>
  <details>
  <summary><h3>B. Motor gear internal (gerotor / ring-gear) dan profil kompak</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Keunggulan ukuran ringkas, riak aliran rendah, dan jumlah gigi kontak yang lebih banyak dibanding eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi motor gear internal (gerotor / ring-gear) dan profil kompak dengan menitikberatkan keunggulan ukuran ringkas, riak aliran rendah, dan jumlah gigi kontak yang lebih banyak dibanding eksternal.</p>
  <h4>Poin bahasan</h4><p>Keunggulan ukuran ringkas, riak aliran rendah, dan jumlah gigi kontak yang lebih banyak dibanding eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerotor; crescent seal; inner/outer rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: gerotor memiliki pulsa torsi lebih halus dan tingkat kebisingan lebih rendah daripada gear eksternal sederhana [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit kemudi dan penggerak aksesori berkecepatan menengah; latihan: bandingkan rasio torsi terhadap volume antara gear eksternal vs internal.</p>
  <h4>Batas Cakupan</h4><p>Motor orbit LSHT geroler dibahas khusus di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan filtrasi tetap (ISO 4406 19/17/14) meski motor gear relatif tangguh.</p>
  </details>
  <details>
  <summary><h3>C. Tekanan kerja, kecepatan, dan efisiensi khas motor gear</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Rentang tipikal tekanan (hingga 200&ndash;250 bar), kecepatan (500&ndash;3000+ rpm), dan efisiensi total ~75&ndash;85%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi tekanan kerja, kecepatan, dan efisiensi khas motor gear dengan menitikberatkan rentang tipikal tekanan (hingga 200&ndash;250 bar), kecepatan (500&ndash;3000+ rpm), dan efisiensi total ~75&ndash;85%.</p>
  <h4>Poin bahasan</h4><p>Rentang tipikal tekanan (hingga 200&ndash;250 bar), kecepatan (500&ndash;3000+ rpm), dan efisiensi total ~75&ndash;85%.</p>
  <h4>Definisi &amp; notasi</h4><p>Starting torque ratio (~70&ndash;80% running torque); fixed displacement.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalkulasi: karena $D_m$ tetap, perubahan kecepatan hanya mungkin dilakukan dengan mengubah debit suplai pompa atau memakai flow control [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung torsi motor gear 25 cm&sup3;/rev pada 180 bar dengan $\eta_m = 0,84$ ($T = 60,2$ N&middot;m); latihan: hitung daya keluaran pada 1500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Rugi daya panas throttling telah dibahas di Buku 05 Bab 15.</p>
  <h4>Keterkaitan</h4><p>Relevan terhadap pemilihan ekonomis Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan motor gear memiliki efisiensi 95% atau mampu mengatur displacement secara variabel.</p>
  </details>
  <details>
  <summary><h3>D. Arah putar, konfigurasi port, dan drain casing</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Perbedaan motor gear searah (unidirectional) vs dua arah (bidirectional) dan proteksi tekanan shaft seal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi arah putar, konfigurasi port, dan drain casing dengan menitikberatkan perbedaan motor gear searah (unidirectional) vs dua arah (bidirectional) dan proteksi tekanan shaft seal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan motor gear searah (unidirectional) vs dua arah (bidirectional) dan proteksi tekanan shaft seal.</p>
  <h4>Definisi &amp; notasi</h4><p>Internal check valves vs external case drain; max seal pressure (~3&ndash;5 bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemasangan: bila port T dapat mengalami back-pressure di atas rating shaft seal (tipikal 3&ndash;5 bar), wajib sambungkan saluran drain eksternal langsung ke tangki tanpa sumbatan [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor dua arah yang diseri menyebabkan shaft seal meledak jika port drain ditutup; latihan: audit diagram 2 motor gear seri.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang simbol ISO 1219 penuh (Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menyambung port drain motor ke saluran balik utama bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pemecahan masalah dan aplikasi industri yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Gejala keausan pelat samping (wear plate), suara berdesing, penurunan rpm, dan panduan penggantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pemecahan masalah dan aplikasi industri yang tepat dengan menitikberatkan gejala keausan pelat samping (wear plate), suara berdesing, penurunan rpm, dan panduan penggantian.</p>
  <h4>Poin bahasan</h4><p>Gejala keausan pelat samping (wear plate), suara berdesing, penurunan rpm, dan panduan penggantian.</p>
  <h4>Definisi &amp; notasi</h4><p>Cavitation scoring; case drain flow trend; contamination wear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek: ukur debit drain casing; kenaikan drastis menandakan keausan ujung gigi atau pelat kompensasi internal sehingga motor perlu diganti [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti motor gear sebagai satu kesatuan rakitan (sering lebih ekonomis dari rekondisi); latihan: petakan 3 keunggulan dan 2 kelemahan motor gear.</p>
  <h4>Batas Cakupan</h4><p>Membahas diagnostik keausan dan pemilihan aplikasi motor gear berdasarkan batas tekanan, kebocoran drain casing, dan kekentalan fluida. Tidak membahas analisis getaran harmonik lanjut atau desain ulang profil roda gigi involute (di luar cakupan buku ini) [S4][S6].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11; menuju motor vane Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengecekan arah putar saat memasang motor pengganti yang tidak simetris.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Motor Vane (Baling-Baling)</h2></summary>
<p><strong>Catatan:</strong> Membahas karakteristik suara halus, keseimbangan radial rotor, dan torsi stabil motor baling-baling industri.</p>
  <details>
  <summary><h3>A. Konstruksi cartridge, rotor berimbang, dan peran pegas vane</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Desain dua lubang masuk/keluar berlawanan (balanced design) untuk meniadakan beban radial poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi konstruksi cartridge, rotor berimbang, dan peran pegas vane dengan menitikberatkan desain dua lubang masuk/keluar berlawanan (balanced design) untuk meniadakan beban radial poros.</p>
  <h4>Poin bahasan</h4><p>Desain dua lubang masuk/keluar berlawanan (balanced design) untuk meniadakan beban radial poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Cam ring; slotted rotor; vanes; spring-loaded tips (berbeda dari pompa yang mengandalkan gaya sentrifugal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mengapa motor vane butuh pegas/klip vane: saat start dari diam (0 rpm), tidak ada gaya sentrifugal sehingga pegas wajib menekan vane merapat ke cam ring agar torsi awal terbentuk [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aplikasi mesin cetak, perkakas, dan pemintalan yang menuntut putaran mulus; latihan: jelaskan mengapa motor tanpa pegas vane tidak bisa start di bawah beban.</p>
  <h4>Batas Cakupan</h4><p>Detail geometri kurva cam ring dibahas di literatur khusus.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 10; dibandingkan dengan motor gear Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira cartridge pompa vane biasa bisa langsung dipakai sebagai motor tanpa mekanisme penekan vane.</p>
  </details>
  <details>
  <summary><h3>B. Profil tekanan, kecepatan, dan starting torque motor vane</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Keseimbangan antara kehalusan putaran, kebisingan rendah, dan efisiensi volumetrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi profil tekanan, kecepatan, dan starting torque motor vane dengan menitikberatkan keseimbangan antara kehalusan putaran, kebisingan rendah, dan efisiensi volumetrik.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan antara kehalusan putaran, kebisingan rendah, dan efisiensi volumetrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tipikal $p \le 175$–$210$ bar; rpm menengah (100&ndash;2500 rpm); $\eta_t \approx 80$–$88\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karakteristik: torsi awal mencapai ~80&ndash;85% torsi jalan berkat desain seimbang dan celah vane terkontrol [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor vane menghasilkan riak torsi lebih kecil daripada gear motor standar; latihan: hitung torsi teoritis motor vane 50 cm&sup3;/rev pada 160 bar.</p>
  <h4>Batas Cakupan</h4><p>Batas kebisingan desibel ruang pabrik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan motor vane di atas tekanan katalog 210 bar sehingga cam ring cepat tergores.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas kontaminasi dan keausan cam ring (washboarding)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pengaruh partikel abrasif dan kavitasi terhadap ujung vane dan permukaan dalam cam ring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi sensitivitas kontaminasi dan keausan cam ring (washboarding) dengan menitikberatkan pengaruh partikel abrasif dan kavitasi terhadap ujung vane dan permukaan dalam cam ring.</p>
  <h4>Poin bahasan</h4><p>Pengaruh partikel abrasif dan kavitasi terhadap ujung vane dan permukaan dalam cam ring.</p>
  <h4>Definisi &amp; notasi</h4><p>Washboard wear; sticking vane; target ISO 4406 18/16/13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencegahan: jaga kebersihan oli lebih ketat dibanding motor gear, dan pastikan tekanan port keluar mencukupi agar vane tidak melompat-lompat (chatter) saat deselerasi beban inersia [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pola bergelombang di dalam cam ring akibat getaran vane; latihan: evaluasi penyebab suara gemeretak saat start dingin.</p>
  <h4>Batas Cakupan</h4><p>Detail filtrasi dibahas di Buku 05 Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke umur pakai dan pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Memakai oli kental berlebihan saat startup dingin yang membuat vane tersangkut di slot rotor.</p>
  </details>
  <details>
  <summary><h3>D. Penggantian cartridge kit dan pemeliharaan modular</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Keunggulan desain cartridge yang memungkinkan pemulihan performa seperti baru tanpa melepas rumah motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi penggantian cartridge kit dan pemeliharaan modular dengan menitikberatkan keunggulan desain cartridge yang memungkinkan pemulihan performa seperti baru tanpa melepas rumah motor.</p>
  <h4>Poin bahasan</h4><p>Keunggulan desain cartridge yang memungkinkan pemulihan performa seperti baru tanpa melepas rumah motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Drop-in cartridge kit; alignment dowel pin; rotor direction reversal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tandai orientasi ring, ganti seluruh cartridge kit utuh (rotor, vane, cam ring, side plates), lalu periksa arah putar sebelum pengencangan akhir [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memangkas waktu henti mesin di lini produksi kontinu; latihan: sebutkan 3 pemeriksaan sebelum memasukkan cartridge baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemesinan ulang cam ring.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12A&ndash;C.</p>
  <h4>Kesalahan umum</h4><p>Memasang komponen cartridge lama dan baru campur aduk sehingga celah internal tidak lagi presisi.</p>
  </details>
  <details>
  <summary><h3>E. Batasan aplikasi dan kapan beralih ke motor piston atau LSHT</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Perbandingan efisiensi, tekanan tinggi (lebih dari 250 bar), dan kemampuan beban kejut berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi batasan aplikasi dan kapan beralih ke motor piston atau LSHT dengan menitikberatkan perbandingan efisiensi, tekanan tinggi (lebih dari 250 bar), dan kemampuan beban kejut berat.</p>
  <h4>Poin bahasan</h4><p>Perbandingan efisiensi, tekanan tinggi (lebih dari 250 bar), dan kemampuan beban kejut berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Torque ripple; high-pressure limit; cost-benefit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan seleksi: pilih motor vane untuk tekanan menengah, kebisingan rendah, dan putaran mulus; beralih ke motor piston bila membutuhkan tekanan 280&ndash;400 bar atau displacement variabel [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin frais CNC hidrolik lama vs ekskavator modern; latihan: petakan matriks pemilihan gear vs vane.</p>
  <h4>Batas Cakupan</h4><p>Membatasi evaluasi pada perbandingan operasional motor vane terhadap motor piston dan LSHT untuk keputusan seleksi awal. Rincian konstruksi swashplate, bent-axis, dan rangkaian hidrostatik tertutup dibahas di Bab 13 dan Bab 14 [S4][S6].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12; masuk ke motor piston aksial/radial Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan motor vane pada tugas berat tekanan 350 bar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Motor Piston Aksial dan Radial</h2></summary>
<p><strong>Catatan:</strong> Menguraikan keluarga motor bertekanan tertinggi dan efisiensi terbaik, termasuk opsi bent-axis dan displacement variabel.</p>
  <details>
  <summary><h3>A. Motor piston aksial swashplate: prinsip dan torsi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Konversi tekanan fluida aksial pada blok silinder menjadi gaya tangensial lewat kemiringan swashplate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi motor piston aksial swashplate: prinsip dan torsi tinggi dengan menitikberatkan konversi tekanan fluida aksial pada blok silinder menjadi gaya tangensial lewat kemiringan swashplate.</p>
  <h4>Poin bahasan</h4><p>Konversi tekanan fluida aksial pada blok silinder menjadi gaya tangensial lewat kemiringan swashplate.</p>
  <h4>Definisi &amp; notasi</h4><p>Swashplate angle $\beta$; cylinder barrel; valve plate; slipper shoes.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karakteristik: torsi sebanding dengan $\sin\beta$ (atau $\tan\beta$ bergantung geometri); tekanan kerja hingga 350&ndash;450 bar dengan efisiensi total mencapai 90&ndash;95% [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: transmisi hidrostatik kendaraan berat, press putar, dan mesin industri tugas berat; latihan: jelaskan efek mengubah sudut $\beta$ menjadi setengahnya terhadap kecepatan dan torsi.</p>
  <h4>Batas Cakupan</h4><p>Kontroler servo swashplate elektronik di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 10; dibandingkan dengan bent-axis di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengubah displacement motor selalu menaikkan torsi pada tekanan yang sama (menurunkan $D_m$ justru menurunkan torsi dan menaikkan rpm).</p>
  </details>
  <details>
  <summary><h3>B. Motor piston aksial bent-axis (sumbu bengkok)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Perbandingan efisiensi, starting torque, dan kapasitas beban poros antara desain bent-axis vs swashplate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi motor piston aksial bent-axis (sumbu bengkok) dengan menitikberatkan perbandingan efisiensi, starting torque, dan kapasitas beban poros antara desain bent-axis vs swashplate.</p>
  <h4>Poin bahasan</h4><p>Perbandingan efisiensi, starting torque, dan kapasitas beban poros antara desain bent-axis vs swashplate.</p>
  <h4>Definisi &amp; notasi</h4><p>Bent-axis (sudut tetap/variabel 25&ndash;40&deg;); tapered piston; spherical head.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keunggulan: gaya samping lebih kecil dibanding swashplate sehingga efisiensi mekanis awal lebih tinggi dan ketahanan terhadap putaran sangat tinggi lebih baik [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggerak gergaji hidrolik, pemotong jalan, dan winch berkecepatan tinggi; latihan: bandingkan ruang pemasangan bent-axis vs swashplate.</p>
  <h4>Batas Cakupan</h4><p>Detail manufaktur ball-joint piston tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab A.</p>
  <h4>Kesalahan umum</h4><p>Memilih desain bent-axis pada ruang sumbu sempit tanpa memeriksa offset sudut rumahnya.</p>
  </details>
  <details>
  <summary><h3>C. Motor piston variabel: rentang kecepatan konstan-daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Cara mengatur sudut swashplate untuk memperluas rasio kecepatan-torsi tanpa mengganti ukuran pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi motor piston variabel: rentang kecepatan konstan-daya dengan menitikberatkan cara mengatur sudut swashplate untuk memperluas rasio kecepatan-torsi tanpa mengganti ukuran pompa.</p>
  <h4>Poin bahasan</h4><p>Cara mengatur sudut swashplate untuk memperluas rasio kecepatan-torsi tanpa mengganti ukuran pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum displacement $D_{m,\min}$; constant power hyperbola ($T \cdot n = \text{konstan}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan operasi: saat $D_m$ dikurangi pada debit konstan, kecepatan naik tetapi torsi turun; jaga sudut tidak di bawah batas minimum katalog agar slipper tidak terlepas dan kecepatan tetap stabil [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggerak reel penggulung baja (winder) yang menuntut torsi besar saat diameter gulungan penuh; latihan: hitung perubahan rpm dan torsi bila $D_m$ diturunkan dari 100 ke 50 cm&sup3;/rev.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori kontrol daya otomatis penuh.</p>
  <h4>Keterkaitan</h4><p>Relevan terhadap efisiensi energi sistem.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan displacement ke nol pada motor yang sedang berputar cepat tanpa pengereman beban.</p>
  </details>
  <details>
  <summary><h3>D. Motor piston radial (multi-piston LSHT berkapasitas raksasa)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Arsitektur piston tersusun melingkar menekan cam ring luar/poros eksentrik untuk torsi sangat besar pada rpm sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi motor piston radial (multi-piston LSHT berkapasitas raksasa) dengan menitikberatkan arsitektur piston tersusun melingkar menekan cam ring luar/poros eksentrik untuk torsi sangat besar pada rpm sangat rendah.</p>
  <h4>Poin bahasan</h4><p>Arsitektur piston tersusun melingkar menekan cam ring luar/poros eksentrik untuk torsi sangat besar pada rpm sangat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-lobe cam ring; pintle/commutator valve; torsi hingga puluhan ribu N&middot;m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keunggulan: mampu berputar mulus pada 1&ndash;5 rpm dengan starting torque &gt;90% running torque, menghilangkan kebutuhan gearbox reduksi besar [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: drum winch kelautan, mesin bor terowongan, dan crusher; latihan: hitung torsi motor radial 1000 cm&sup3;/rev pada 250 bar ($\eta_m=0,92$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan struktur pondasi mesin berat tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi transisi langsung ke motor orbit Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ukuran pipa dan debit besar yang diperlukan motor radial pada tekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Persyaratan filtrasi ketat, case drain, dan prosedur pre-fill</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Kewajiban mengisi oli bersih ke dalam casing motor piston sebelum startup pertama agar tidak mengalami dry-run fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi persyaratan filtrasi ketat, case drain, dan prosedur pre-fill dengan menitikberatkan kewajiban mengisi oli bersih ke dalam casing motor piston sebelum startup pertama agar tidak mengalami dry-run fatal.</p>
  <h4>Poin bahasan</h4><p>Kewajiban mengisi oli bersih ke dalam casing motor piston sebelum startup pertama agar tidak mengalami dry-run fatal.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4406 17/15/12&ndash;16/14/11; pre-fill case; flush line.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur wajib: sebelum motor dijalankan pertama kali, isi rumah casing melalui port drain tertinggi menggunakan oli tersaring hingga penuh guna melumasi slipper dan bantalan sejak putaran nol [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyalakan motor piston baru dalam kondisi casing kering langsung menggores valve plate dalam hitungan detik; latihan: petakan jalur drain agar selalu lebih tinggi dari level motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji akustik ruang kedap suara.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13; menuju motor orbit Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan motor piston dalam kondisi kering karena mengira oli masuk akan langsung melumasi casing.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Motor Orbit (Geroler / Gerotor LSHT)</h2></summary>
<p><strong>Catatan:</strong> Membahas teknologi motor berkecepatan rendah bertorsi tinggi yang paling populer untuk konveyor, pertanian, dan mesin kompak.</p>
  <details>
  <summary><h3>A. Prinsip kinematika orbit dan mekanisme komutasi internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Bagaimana rotor bintang dalam bergerak mengorbit di dalam stator geroler dengan rasio gigi (n-1)/n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi prinsip kinematika orbit dan mekanisme komutasi internal dengan menitikberatkan bagaimana rotor bintang dalam bergerak mengorbit di dalam stator geroler dengan rasio gigi (n-1)/n.</p>
  <h4>Poin bahasan</h4><p>Bagaimana rotor bintang dalam bergerak mengorbit di dalam stator geroler dengan rasio gigi (n-1)/n.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerotor vs geroler (dilengkapi roller pereduksi gesek); shaft cardan/drive link; spool/disc valve.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip: satu putaran penuh poros keluaran terjadi setelah beberapa siklus orbit internal, bertindak sebagai reduksi mekanis terpadu di dalam bodi motor yang sangat kompak [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggerak auger, konveyor pakan, dan roda skid-steer; latihan: bedakan gesekan gerotor (sliding) vs geroler (rolling).</p>
  <h4>Batas Cakupan</h4><p>Derivasi geometri trochoid/epikikloid lengkap tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 10; paralel dengan motor radial Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan rotor orbit sama dengan kecepatan poros keluaran.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan katup spool (spool valve) vs katup cakram (disc valve)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pengaruh mekanisme distribusi aliran internal terhadap efisiensi volumetrik dan tekanan kerja maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi perbedaan katup spool (spool valve) vs katup cakram (disc valve) dengan menitikberatkan pengaruh mekanisme distribusi aliran internal terhadap efisiensi volumetrik dan tekanan kerja maksimum.</p>
  <h4>Poin bahasan</h4><p>Pengaruh mekanisme distribusi aliran internal terhadap efisiensi volumetrik dan tekanan kerja maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Spool-valve orbit (kompak, biaya rendah) vs disc-valve orbit (kompensasi aus, tekanan &amp; torsi lebih tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: disc-valve memisahkan fungsi bantalan dan distribusi aliran sehingga mampu menahan tekanan kontinu lebih tinggi dengan efisiensi yang lebih stabil saat aus [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spool-valve untuk aplikasi tugas ringan-menengah; disc-valve untuk winch dan mesin jalan raya; latihan: bandingkan umur pakai keduanya pada debit tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas paten desain spesifik merek.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab A.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor spool-valve termurah untuk aplikasi beban samping dan tekanan puncak berulang.</p>
  </details>
  <details>
  <summary><h3>C. Rentang performa, torsi awal, dan efisiensi motor orbit</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Analisis titik kerja khas: 10&ndash;600 rpm, tekanan 140&ndash;250 bar, dan kebutuhan cekungan torsi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi rentang performa, torsi awal, dan efisiensi motor orbit dengan menitikberatkan analisis titik kerja khas: 10&ndash;600 rpm, tekanan 140&ndash;250 bar, dan kebutuhan cekungan torsi awal.</p>
  <h4>Poin bahasan</h4><p>Analisis titik kerja khas: 10&ndash;600 rpm, tekanan 140&ndash;250 bar, dan kebutuhan cekungan torsi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi kontinu vs intermiten; efisiensi total ~75&ndash;86%; batas tekanan port balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: gunakan kurva katalog yang memetakan batas kontinu dan intermiten secara terpisah; hindari operasi berjam-jam di pita tekanan intermiten karena memicu panas berlebih [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung torsi motor orbit 315 cm&sup3;/rev pada 140 bar ($\eta_m=0,85$ &rarr; $T = 596,6$ N&middot;m); latihan: hitung rpm pada debit 40 L/min ($\eta_v=0,90$).</p>
  <h4>Batas Cakupan</h4><p>Data uji ketahanan korosi garam laut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai torsi puncak intermiten sebagai beban kontinu normal.</p>
  </details>
  <details>
  <summary><h3>D. Konfigurasi bantalan poros dan penggerak roda (wheel motor)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Desain bantalan rol tirus terintegrasi untuk menopang beban radial langsung pada roda dan sproket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi konfigurasi bantalan poros dan penggerak roda (wheel motor) dengan menitikberatkan desain bantalan rol tirus terintegrasi untuk menopang beban radial langsung pada roda dan sproket.</p>
  <h4>Poin bahasan</h4><p>Desain bantalan rol tirus terintegrasi untuk menopang beban radial langsung pada roda dan sproket.</p>
  <h4>Definisi &amp; notasi</h4><p>Wheel mount; taper roller bearings; shaft seal protection.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemasangan: pastikan beban radial terletak di dalam rentang jarak (offset) yang tertera pada grafik beban poros katalog pabrikan [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor roda yang dipasang langsung di hub tanpa poros perantara; latihan: analisis perbedaan mounting 4-bolt flange vs wheel mount.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan suspensi kendaraan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Memasang pulley sangat jauh di ujung poros sehingga momen tekuk mematahkan leher poros.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan rem parkir terintegrasi, drain casing, dan perlindungan tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Integrasi multi-disc spring-applied hydraulic-released (SAHR) brake dan penggunaan shuttle valve pelepas rem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi penggunaan rem parkir terintegrasi, drain casing, dan perlindungan tekanan dengan menitikberatkan integrasi multi-disc spring-applied hydraulic-released (SAHR) brake dan penggunaan shuttle valve pelepas rem.</p>
  <h4>Poin bahasan</h4><p>Integrasi multi-disc spring-applied hydraulic-released (SAHR) brake dan penggunaan shuttle valve pelepas rem.</p>
  <h4>Definisi &amp; notasi</h4><p>SAHR brake; release pressure (tipikal 15&ndash;25 bar); relief silang (cross-port relief).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip pengaman: rem pegas mengunci otomatis saat tekanan hilang (fail-safe); pada beban inersia tinggi pasang cross-port relief agar berhenti mendadak tidak memecahkan rumah motor [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konveyor miring atau winch yang tidak boleh melorot saat selang pecah; latihan: susun jalur sinyal shuttle valve dari dua port kerja ke port rem.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien gesek kampas rem basah di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14; mengaitkan kembali dengan shuttle valve Buku 05 Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kebocoran internal motor hidrolik sebagai rem penahan beban diam.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Pengaruh Viskositas, Suhu, dan Kehilangan Energi Motor Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana temperatur oli mengubah performa, kebocoran, panas casing, dan umur bantalan motor.</p>
  <details>
  <summary><h3>A. Jendela viskositas optimal untuk tiap jenis motor</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Perbandingan rentang viskositas kinematik (cSt) ideal dan batas minimum/maksimum startup dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi jendela viskositas optimal untuk tiap jenis motor dengan menitikberatkan perbandingan rentang viskositas kinematik (cSt) ideal dan batas minimum/maksimum startup dingin.</p>
  <h4>Poin bahasan</h4><p>Perbandingan rentang viskositas kinematik (cSt) ideal dan batas minimum/maksimum startup dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Gear/vane (15&ndash;80 cSt); piston (16&ndash;40 cSt); batas dingin (tipikal 800&ndash;1000 cSt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan: di bawah 12&ndash;16 cSt lapisan film pelumas menipis memicu kontak logam-ke-logam; di atas batas dingin meningkatkan risiko kavitasi dan lonjakan tekanan drain [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: oli terlalu encer pada 80 &deg;C menurunkan $\eta_v$ dan kecepatan motor secara nyata; latihan: periksa grafik viskositas-suhu ISO VG 46 vs VG 68.</p>
  <h4>Batas Cakupan</h4><p>Kimia formulasi base oil dibahas di rumpun Tribologi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1D dan Buku 03/04.</p>
  <h4>Kesalahan umum</h4><p>Hanya memilih merek oli murah tanpa mengecek viskositas aktual pada suhu operasi mesin.</p>
  </details>
  <details>
  <summary><h3>B. Panas yang terbuang di casing dan pentingnya flushing/cooling line</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mengapa seluruh rugi efisiensi ($1 - \eta_t$) muncul sebagai panas yang keluar lewat port L dan jalur balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi panas yang terbuang di casing dan pentingnya flushing/cooling line dengan menitikberatkan mengapa seluruh rugi efisiensi ($1 - \eta_t$) muncul sebagai panas yang keluar lewat port L dan jalur balik.</p>
  <h4>Poin bahasan</h4><p>Mengapa seluruh rugi efisiensi ($1 - \eta_t$) muncul sebagai panas yang keluar lewat port L dan jalur balik.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{heat} = P_{in}(1 - \eta_t)$; laju aliran flushing casing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada motor berdaya masuk 16,00 kW dan $\eta_t = 82{,}8\%$: panas yang dibangkitkan adalah $P_{heat} = 2,75$ kW [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem tertutup (closed-loop) berkecepatan tinggi, saluran case drain dialirkan melewati oil cooler agar suhu casing tetap aman; latihan: hitung panas yang dihasilkan motor 40 kW pada $\eta_t = 80\%$.</p>
  <h4>Batas Cakupan</h4><p>Sizing pendingin oil cooler lengkap di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Mengalirkan case drain langsung tanpa pendinginan pada motor kecepatan tinggi duty cycle 100%.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya overspeed, overrun, dan kavitasi saat beban berbalik mendorong motor</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Ketika beban berinersia tinggi memutar motor lebih cepat dari suplai pompa sehingga motor bertindak seperti pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi bahaya overspeed, overrun, dan kavitasi saat beban berbalik mendorong motor dengan menitikberatkan ketika beban berinersia tinggi memutar motor lebih cepat dari suplai pompa sehingga motor bertindak seperti pompa.</p>
  <h4>Poin bahasan</h4><p>Ketika beban berinersia tinggi memutar motor lebih cepat dari suplai pompa sehingga motor bertindak seperti pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>Overrunning load; free-wheeling; makeup check valve / anti-cavitation check.</p>
  <h4>Rumus &amp; prosedur</h4><p>Proteksi wajib: pasang katup counterbalance/cross-port relief dan anti-cavitation check pada motor penggerak kipas besar, drum, atau kendaraan agar motor tidak mengalami kavitasi parah saat ditutup mendadak [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas pendingin besar terus berputar saat katup arah ditutup tiba-tiba; latihan: gambar arah bypass anti-cavitation check.</p>
  <h4>Batas Cakupan</h4><p>Analisis kontrol rem hidrolik telah dibahas di Buku 05 Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali dengan Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup 4/3 closed center pada motor inersia besar tanpa perlindungan cross-port relief.</p>
  </details>
  <details>
  <summary><h3>D. Kebisingan, pulsa torsi, dan isolasi getaran pada dudukan motor</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Sumber bunyi fluida dan mekanis pada berbagai tipe motor serta cara meredam transmisi getaran ke rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi kebisingan, pulsa torsi, dan isolasi getaran pada dudukan motor dengan menitikberatkan sumber bunyi fluida dan mekanis pada berbagai tipe motor serta cara meredam transmisi getaran ke rangka.</p>
  <h4>Poin bahasan</h4><p>Sumber bunyi fluida dan mekanis pada berbagai tipe motor serta cara meredam transmisi getaran ke rangka.</p>
  <h4>Definisi &amp; notasi</h4><p>Torque ripple; harmonic pulsing; flexible elastomeric coupling; isolator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur praktis: gunakan kopling fleksibel teredam dan selang fleksibel pendek di port motor untuk memutus jalur perambatan getaran ke pipa baja panjang [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor vane/piston berjumlah ganjil lebih senyap dibanding motor gear sederhana; latihan: evaluasi 2 cara menurunkan dB pada ruang kerja pabrik.</p>
  <h4>Batas Cakupan</h4><p>Analisis spektrum akustik FFT tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11&ndash;13.</p>
  <h4>Kesalahan umum</h4><p>Mengikat pipa baja kaku langsung ke motor yang bergetar tanpa segmen peredam.</p>
  </details>
  <details>
  <summary><h3>E. Monitoring suhu dan arus balik casing sebagai indikator dini keausan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Penggunaan tren aliran drain (cm&sup3;/min atau L/min) dan suhu badan sebagai metode predictive maintenance.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi monitoring suhu dan arus balik casing sebagai indikator dini keausan dengan menitikberatkan penggunaan tren aliran drain (cm&sup3;/min atau L/min) dan suhu badan sebagai metode predictive maintenance.</p>
  <h4>Poin bahasan</h4><p>Penggunaan tren aliran drain (cm&sup3;/min atau L/min) dan suhu badan sebagai metode predictive maintenance.</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline drain flow; delta-T ($T_{drain} - T_{in}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan diagnosis: bila laju aliran drain naik melampaui 2&ndash;3 kali nilai baseline baru (pada suhu &amp; tekanan sama) atau $T_{drain}$ melonjak &gt;15 &deg;C di atas suplai, jadwalkan inspeksi/penggantian [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mendeteksi keausan slipper motor piston sebelum terjadi kerusakan serpihan logam ke seluruh sistem; latihan: buat ambang peringatan 2 tingkat (waspada &amp; berhenti).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak prediktif berbasis AI.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15; menuju standar flensa ISO 3019-2 Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menunggu motor kehilangan torsi total sebelum mengukur aliran drain casing.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Standar Mounting ISO 3019-2:2001 dan Instalasi Motor</h2></summary>
<p><strong>Catatan:</strong> Menerapkan pembacaan kode identifikasi flensa dan poros metrik agar pertukaran dan pemasangan motor akurat.</p>
  <details>
  <summary><h3>A. Cakupan ISO 3019-2:2001: seri metrik flensa dan ujung poros</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pemetaan kode identifikasi 2-baut dan 4-baut, diameter pilot/spigot, dan toleransi konsentrisitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi cakupan ISO 3019-2:2001: seri metrik flensa dan ujung poros dengan menitikberatkan pemetaan kode identifikasi 2-baut dan 4-baut, diameter pilot/spigot, dan toleransi konsentrisitas.</p>
  <h4>Poin bahasan</h4><p>Pemetaan kode identifikasi 2-baut dan 4-baut, diameter pilot/spigot, dan toleransi konsentrisitas.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 3019-2:2001; mounting flange A/B/C/D; spigot diameter; bolt circle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: cocokkan kode flensa, jumlah lubang baut, diameter pilot, dan tipe poros (silindris berpasak vs spline vs tirus) sebelum mengganti unit di lapangan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: flensa 2-baut atau 4-baut metrik memudahkan integrasi dengan bellhousing motor listrik/gearbox; latihan: bandingkan fitur keselamatan ISO 3019-2 vs SAE J744.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin tabel toleransi dimensi penuh ISO.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1E dan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memasang motor SAE imperial pada bellhousing ISO metrik dengan memperbesar lubang baut.</p>
  </details>
  <details>
  <summary><h3>B. Pilihan poros: silindris berpasak (keyed), spline (ISO/DIN), dan tirus</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Evaluasi ketahanan torsi bolak-balik, konsentrasi tegangan, dan kemudahan pelepasan masing-masing profil poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pilihan poros: silindris berpasak (keyed), spline (ISO/DIN), dan tirus dengan menitikberatkan evaluasi ketahanan torsi bolak-balik, konsentrasi tegangan, dan kemudahan pelepasan masing-masing profil poros.</p>
  <h4>Poin bahasan</h4><p>Evaluasi ketahanan torsi bolak-balik, konsentrasi tegangan, dan kemudahan pelepasan masing-masing profil poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Parallel key (DIN 6885); involute spline; tapered shaft with nut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aplikasi: untuk beban kejut bolak-balik (reversing), pilih poros spline karena membagi beban ke banyak gigi dan meniadakan kelonggaran pasak [S3][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor drum pengaduk berbeban bolak-balik; latihan: jelaskan mengapa pasak paralel cepat kocak pada operasi start-stop tajam.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan geser pasak detail di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan poros berpasak standar tanpa fit presisi untuk tugas pembalikan arah berkejut tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Keselarasan (alignment) poros dan pemasangan kopling fleksibel</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Toleransi runout radial dan sudut saat menyambung motor hidrolik ke beban mesin atau gearbox.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi keselarasan (alignment) poros dan pemasangan kopling fleksibel dengan menitikberatkan toleransi runout radial dan sudut saat menyambung motor hidrolik ke beban mesin atau gearbox.</p>
  <h4>Poin bahasan</h4><p>Toleransi runout radial dan sudut saat menyambung motor hidrolik ke beban mesin atau gearbox.</p>
  <h4>Definisi &amp; notasi</h4><p>Radial misalignment; angular misalignment; backlash; jaw/disc coupling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa celah aksial dan kesejajaran memakai dial indicator atau straightedge sesuai batas katalog kopling agar bantalan poros motor tidak menanggung gaya tekuk ekstra [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kopling elastis elastomer tidak dirancang untuk mengoreksi kesalahan pemasangan kasar; latihan: catat batas kesalahan yang diizinkan pada satu contoh kopling.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas balancing dinamis rotor berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung ke Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Memukul hub kopling dengan palu baja langsung ke ujung poros motor sehingga merusak bantalan internal.</p>
  </details>
  <details>
  <summary><h3>D. Tata letak perpipaan drain casing dan pencegahan siphon/kantong udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mengapa port drain tertinggi harus selalu digunakan dan diarahkan di atas garis tengah motor sebelum kembali ke tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi tata letak perpipaan drain casing dan pencegahan siphon/kantong udara dengan menitikberatkan mengapa port drain tertinggi harus selalu digunakan dan diarahkan di atas garis tengah motor sebelum kembali ke tangki.</p>
  <h4>Poin bahasan</h4><p>Mengapa port drain tertinggi harus selalu digunakan dan diarahkan di atas garis tengah motor sebelum kembali ke tangki.</p>
  <h4>Definisi &amp; notasi</h4><p>P-trap/siphon loop; submerged return below oil level; zero back-pressure.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas: arahkan pipa drain dari port tertinggi motor naik sesaat di atas bodi (agar casing selalu terisi oli penuh saat mesin mati), lalu turun ke bawah permukaan oli di tangki tanpa check valve berpegas berat [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencegah casing terkuras habis semalaman sehingga tidak terjadi dry-run saat startup pagi; latihan: audit sketsa jalur drain pada dua motor bertingkat.</p>
  <h4>Batas Cakupan</h4><p>Sizing diameter pipa balik panjang di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13E dan Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Memasang ujung pipa drain di atas permukaan oli tangki sehingga udara masuk dan oli berbusa.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan pengoperasian dan perlindungan poros berputar (ISO 4413)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pemasangan pelindung mekanis poros/kopling, tanda arah putar, dan perlindungan pecah selang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi keselamatan pengoperasian dan perlindungan poros berputar (ISO 4413) dengan menitikberatkan pemasangan pelindung mekanis poros/kopling, tanda arah putar, dan perlindungan pecah selang.</p>
  <h4>Poin bahasan</h4><p>Pemasangan pelindung mekanis poros/kopling, tanda arah putar, dan perlindungan pecah selang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rotating shaft guard; direction arrow; whip arrestor; LOTO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketentuan keselamatan: setiap poros dan kopling terbuka wajib ditutup pelindung kaku yang terpasang permanen sebelum mesin diizinkan berputar [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencegah kecelakaan belitan pakaian pada poros konveyor; latihan: audit 4 item keselamatan di sekitar stasiun motor hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Regulasi K3 lokal tidak dikutip pasal demi pasal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16; menuju seleksi terintegrasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji coba awal motor pada kecepatan tinggi tanpa memasang pelindung kopling.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Metodologi Pemilihan Aktuator: Silinder versus Motor Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Menyatukan kriteria teknis pemilihan di dalam keluarga silinder dan motor hidrolik secara terukur.</p>
  <details>
  <summary><h3>A. Peta perbandingan internal keluarga silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Membandingkan tie-rod vs welded, single vs double acting, dan ISO 6020-2 vs ISO 6022.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi peta perbandingan internal keluarga silinder dengan menitikberatkan membandingkan tie-rod vs welded, single vs double acting, dan ISO 6020-2 vs ISO 6022.</p>
  <h4>Poin bahasan</h4><p>Membandingkan tie-rod vs welded, single vs double acting, dan ISO 6020-2 vs ISO 6022.</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle; pressure class; stroke; shock load; repairability.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria seleksi: pilih tie-rod ISO 6020-2 untuk otomasi pabrik 160 bar yang mudah diservis; pilih welded ISO 6022 untuk beban kejut berat 250 bar dan ruang radial sempit [S1][S2][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbandingan 2 kandidat silinder press industri 25 ton; latihan: susun tabel bobot kriteria untuk proyek pengangkat gudang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan terhadap silinder listrik/pneumatik (Buku 47).</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 2&ndash;8.</p>
  <h4>Kesalahan umum</h4><p>Memilih konstruksi hanya dari harga beli awal tanpa menghitung biaya perawatan dan ketahanan kejut.</p>
  </details>
  <details>
  <summary><h3>B. Peta perbandingan internal keluarga motor hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Matriks evaluasi gear, vane, piston aksial, piston radial, dan orbit LSHT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi peta perbandingan internal keluarga motor hidrolik dengan menitikberatkan matriks evaluasi gear, vane, piston aksial, piston radial, dan orbit LSHT.</p>
  <h4>Poin bahasan</h4><p>Matriks evaluasi gear, vane, piston aksial, piston radial, dan orbit LSHT.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan maks; rentang rpm; efisiensi total; starting torque; kebutuhan filtrasi; harga relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan ringkas: gear = murah &amp; tahan kotor (rpm tinggi); vane = halus &amp; senyap (menengah); piston = efisiensi &amp; tekanan puncak tertinggi; radial/orbit = torsi besar rpm rendah tanpa gearbox [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memilih antara motor gear + gearbox vs motor orbit langsung untuk konveyor 45 rpm; latihan: beri skor 3 kandidat motor untuk aplikasi winch 10 kN.</p>
  <h4>Batas Cakupan</h4><p>Analisis komparatif terhadap motor listrik induksi/servo ada di Buku 47.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 10&ndash;16.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor piston mahal dengan tuntutan filtrasi ketat untuk aplikasi kipas sederhana.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi aktuator dengan pompa dan katup (sizing terpadu)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Memastikan tekanan, debit puncak, dan aliran balik aktuator sesuai dengan kurva pompa serta ukuran katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi integrasi aktuator dengan pompa dan katup (sizing terpadu) dengan menitikberatkan memastikan tekanan, debit puncak, dan aliran balik aktuator sesuai dengan kurva pompa serta ukuran katup.</p>
  <h4>Poin bahasan</h4><p>Memastikan tekanan, debit puncak, dan aliran balik aktuator sesuai dengan kurva pompa serta ukuran katup.</p>
  <h4>Definisi &amp; notasi</h4><p>System matching; $\Delta p$ allowance; $Q_{ret}$ check; $p_{relief}$ margin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: hitung tekanan kerja pada beban puncak + rugi $\Delta p$ katup/pipa (10&ndash;20 bar), lalu setel relief 10&ndash;15% di atas total tersebut dan pastikan di bawah batas aktuator [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengecek ulang apakah pompa 30 L/min cukup mencapai waktu siklus target pada silinder 100/56; latihan: verifikasi kecocokan motor 80 cm&sup3;/rev dengan katup NG10.</p>
  <h4>Batas Cakupan</h4><p>Sizing katup rinci berada di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 06 kembali ke Buku 03/04 dan Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Memilih aktuator berkapasitas besar lalu terkejut ketika kecepatannya terlalu lambat karena pompa terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi biaya siklus hidup (LCC) dan keandalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Menghitung dampak efisiensi volumetrik/mekanis, kebutuhan filtrasi, dan waktu henti selama 5&ndash;10 tahun operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi evaluasi biaya siklus hidup (LCC) dan keandalan dengan menitikberatkan menghitung dampak efisiensi volumetrik/mekanis, kebutuhan filtrasi, dan waktu henti selama 5&ndash;10 tahun operasi.</p>
  <h4>Poin bahasan</h4><p>Menghitung dampak efisiensi volumetrik/mekanis, kebutuhan filtrasi, dan waktu henti selama 5&ndash;10 tahun operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Life-Cycle Cost (CAPEX + energi + perawatan + downtime).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan sederhana: perbedaan efisiensi 10% pada motor 20 kW (2000 jam/tahun) setara pemborosan listrik &gt;4000 kWh per tahun plus beban pendingin tambahan [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor piston lebih mahal di awal namun jauh lebih hemat listrik pada duty cycle kontinu 24/7; latihan: hitung titik impas sederhana dua kandidat motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pajak, inflasi, atau diskon finansial kompleks.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17A&ndash;C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya energi dan pemeliharaan filter saat menyusun perbandingan akhir.</p>
  </details>
  <details>
  <summary><h3>E. Checklist keputusan akhir sebelum penerbitan spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Verifikasi kelengkapan 10 parameter kritis sebelum memesan aktuator dan mengintegrasikannya ke gambar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi checklist keputusan akhir sebelum penerbitan spesifikasi dengan menitikberatkan verifikasi kelengkapan 10 parameter kritis sebelum memesan aktuator dan mengintegrasikannya ke gambar kerja.</p>
  <h4>Poin bahasan</h4><p>Verifikasi kelengkapan 10 parameter kritis sebelum memesan aktuator dan mengintegrasikannya ke gambar kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Datasheet; kode ISO; seal; port; mounting; safety margin; drain; cushion.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist final: (1) gaya/torsi termasuk efisiensi; (2) kecepatan/rpm; (3) tekanan kontinu &amp; puncak; (4) tekuk/beban radial; (5) cushion/rem; (6) seal &amp; fluida; (7) ISO 6020-2/6022/3019-2; (8) port &amp; drain; (9) filtrasi; (10) LOTO/ISO 4413 [S1][S2][S3][S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit spesifikasi akhir sebelum dikirim ke pemasok; latihan: temukan 2 parameter penting yang hilang dari permintaan pembelian contoh.</p>
  <h4>Batas Cakupan</h4><p>Mencakup verifikasi kelengkapan 10 parameter kritis datasheet sebelum penerbitan spesifikasi pembelian aktuator. Tidak mencakup prosedur negosiasi kontrak pengadaan, estimasi biaya pabrikasi, maupun pengujian sertifikasi pihak ketiga [S5][S6].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17; menuju studi kasus aplikasi Bab 18&ndash;19.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan pesanan hanya dengan kode parsial tanpa konfirmasi tipe seal atau orientasi port.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Pengujian, Verifikasi, dan Commissioning Aktuator</h2></summary>
<p><strong>Catatan:</strong> Menguraikan langkah uji bangku maupun lapangan untuk memastikan performa silinder dan motor sesuai spesifikasi.</p>
  <details>
  <summary><h3>A. Pengujian dasar silinder: fungsi langkah, seal, dan tekanan uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pemeriksaan kelancaran langkah penuh tanpa beban, uji kebocoran eksternal/internal, dan verifikasi cushion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pengujian dasar silinder: fungsi langkah, seal, dan tekanan uji dengan menitikberatkan pemeriksaan kelancaran langkah penuh tanpa beban, uji kebocoran eksternal/internal, dan verifikasi cushion.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kelancaran langkah penuh tanpa beban, uji kebocoran eksternal/internal, dan verifikasi cushion.</p>
  <h4>Definisi &amp; notasi</h4><p>Proof pressure test (tipikal 1,5x nominal pabrikan); breakaway pressure; cycle test.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: lakukan langkah awal tekanan rendah 15&ndash;25 bar untuk membuang udara dan memeriksa kelurusan sebelum menaikkan ke tekanan nominal [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengukur tekanan minimum yang dibutuhkan untuk menggerakkan silinder kosong (normal ~2&ndash;5 bar); latihan: jelaskan penyebab breakaway melonjak ke 25 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian burst destruktif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 6 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung memberi tekanan penuh 250 bar pada silinder yang baru dirakit.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian dasar motor: arah putar, aliran drain, dan kestabilan rpm</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Verifikasi putaran tanpa beban, pengukuran kebocoran drain casing, dan cek suhu saat warm-up.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pengujian dasar motor: arah putar, aliran drain, dan kestabilan rpm dengan menitikberatkan verifikasi putaran tanpa beban, pengukuran kebocoran drain casing, dan cek suhu saat warm-up.</p>
  <h4>Poin bahasan</h4><p>Verifikasi putaran tanpa beban, pengukuran kebocoran drain casing, dan cek suhu saat warm-up.</p>
  <h4>Definisi &amp; notasi</h4><p>No-load spin test; case drain flow test; tachometer check.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pastikan casing terisi penuh oli tersaring, putar motor pelan di kedua arah, catat aliran drain pada tekanan uji dan bandingkan dengan lembar data pabrikan [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai flowmeter portabel dan tachometer optik untuk memverifikasi $\eta_v$ aktual; latihan: susun tabel uji 3 titik tekanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi dinamometer laboratorium.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 15E.</p>
  <h4>Kesalahan umum</h4><p>Menguji motor tanpa menghubungkan saluran drain ke tangki terbuka berkapasitas memadai.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran torsi, gaya aktual, dan neraca efisiensi di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Menggunakan load cell atau sensor tekanan-debit untuk memvalidasi perhitungan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pengukuran torsi, gaya aktual, dan neraca efisiensi di lapangan dengan menitikberatkan menggunakan load cell atau sensor tekanan-debit untuk memvalidasi perhitungan desain.</p>
  <h4>Poin bahasan</h4><p>Menggunakan load cell atau sensor tekanan-debit untuk memvalidasi perhitungan desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Load cell; pressure transducers; flowmeter; $\eta_t = P_{out}/P_{in}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: bandingkan nilai aktual di lapangan dengan perhitungan teoritis (Buku 06 Bab 3 dan Bab 10); deviasi &gt;10&ndash;15% memicu pemeriksaan kebocoran atau gesekan mekanis berlebih [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menguji torsi winch menggunakan dinamometer tarik dan jari-jari drum efektif; latihan: hitung efisiensi aktual dari data uji 150 bar, 50 L/min, 160 N&middot;m, 620 rpm.</p>
  <h4>Batas Cakupan</h4><p>Analisis ketidakpastian metrologi lengkap di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Relevan terhadap serah terima proyek.</p>
  <h4>Kesalahan umum</h4><p>Mengira pembacaan manometer pompa mencerminkan tekanan bersih tepat di port aktuator.</p>
  </details>
  <details>
  <summary><h3>D. Rekaman data commissioning (baseline record) untuk PM</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Menyimpan data awal tekanan, kecepatan, suhu, getaran, dan aliran drain sebagai pembanding bertahun-tahun ke depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi rekaman data commissioning (baseline record) untuk PM dengan menitikberatkan menyimpan data awal tekanan, kecepatan, suhu, getaran, dan aliran drain sebagai pembanding bertahun-tahun ke depan.</p>
  <h4>Poin bahasan</h4><p>Menyimpan data awal tekanan, kecepatan, suhu, getaran, dan aliran drain sebagai pembanding bertahun-tahun ke depan.</p>
  <h4>Definisi &amp; notasi</h4><p>Commissioning sheet; baseline trend; serial number.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: arsipkan foto instalasi, posisi port, arah putar, setelan cushion, serta kode filter dan oli bersama dokumen as-built mesin [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data baseline memudahkan deteksi penurunan efisiensi motor 2 tahun kemudian; latihan: rancang formulir rekaman commissioning 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format laporan ERP korporasi.</p>
  <h4>Keterkaitan</h4><p>Mendasari predictive maintenance Bab 9 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan unit beroperasi tanpa mencatat baseline aliran drain atau tekanan breakaway.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa serah terima keselamatan dan kesiapan operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Audit akhir pelindung mekanis, label port, katup pengaman, dan pelatihan operator dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi daftar periksa serah terima keselamatan dan kesiapan operasi dengan menitikberatkan audit akhir pelindung mekanis, label port, katup pengaman, dan pelatihan operator dasar.</p>
  <h4>Poin bahasan</h4><p>Audit akhir pelindung mekanis, label port, katup pengaman, dan pelatihan operator dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Guard verification; emergency stop test; operator handover.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan: uji fungsi tombol darurat dan pastikan beban berhenti aman tanpa melorot, cek tidak ada rembesan setelah 1 jam operasi panas, lalu sahkan Berita Acara Serah Terima [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memverifikasi kinerja counterbalance/rem SAHR saat listrik diputus sengaja; latihan: susun 6 poin tanda tangan serah terima.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada daftar periksa serah terima keselamatan operasional aktuator sesuai ISO 4413:1998 dan uji fungsi penghentian darurat. Perancangan sistem penguncian LOTO tingkat pabrik dan audit K3 struktural dirujuk ke prosedur keselamatan fasilitas [S5][S6].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18; menuju studi kasus sistem terpadu Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji pemutusan daya darurat dengan alasan takut mengganggu jadwal.</p>
  </details>
</details>
<details>
<summary><h2>Bab 19: Studi Kasus Terintegrasi: Silinder Press dan Motor Winch</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh konsep Buku 06 pada dua proyek nyata: aktuator linier tekan berat dan aktuator rotari angkat.</p>
  <details>
  <summary><h3>A. Studi kasus 1 (press vertikal 12 ton): spesifikasi dan sizing silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Menurunkan kebutuhan gaya, tekanan, kecepatan pendekatan/tekan, dan diameter bore/batang standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi studi kasus 1 (press vertikal 12 ton): spesifikasi dan sizing silinder dengan menitikberatkan menurunkan kebutuhan gaya, tekanan, kecepatan pendekatan/tekan, dan diameter bore/batang standar.</p>
  <h4>Poin bahasan</h4><p>Menurunkan kebutuhan gaya, tekanan, kecepatan pendekatan/tekan, dan diameter bore/batang standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya 115,6 kN; $p=160$ bar; stroke 600 mm; ISO 6020-2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan: $D=100$ mm, $d=56$ mm menghasilkan $F_{ext}=115,61$ kN dan $F_{ret}=79,36$ kN pada $\eta_m=0{,}92$ [S1][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: verifikasi waktu siklus dengan debit pompa 30 L/min ($v_{ext}=62,4$ mm/s); latihan: evaluasi pilihan jika tekanan dinaikkan ke 210 bar.</p>
  <h4>Batas Cakupan</h4><p>Rancangan rangka baja press diserahkan ke disiplin struktur.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 2&ndash;4 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek margin daya tekan terhadap gesekan pemandu meja press.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 1: verifikasi tekuk, cushion, dan beban side-load</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pengecekan Euler kolom, kebutuhan guide rail eksternal, dan penyerapan energi akhir langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi studi kasus 1: verifikasi tekuk, cushion, dan beban side-load dengan menitikberatkan pengecekan Euler kolom, kebutuhan guide rail eksternal, dan penyerapan energi akhir langkah.</p>
  <h4>Poin bahasan</h4><p>Pengecekan Euler kolom, kebutuhan guide rail eksternal, dan penyerapan energi akhir langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Clevis-pin ($K=1,0$); Euler $SF$; guide rail; adjustable cushion.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $L_e = 1{,}0$ m, $F_{cr} = 986,3$ kN ($SF = 8,53$); pemandu eksternal menyerap beban samping cetakan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cushion belakang meredam massa meja saat retraksi cepat; latihan: cek perubahan $SF$ bila panjang batang diperpanjang menjadi 1,8 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain cetakan stamping.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 19A.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan batang silinder menahan gaya geser pemotongan eksentris tanpa pemandu eksternal.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 2 (winch 10 kN): pemilihan motor orbit LSHT vs piston</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Menentukan torsi drum, kecepatan tarik tali, dan membandingkan kandidat motor langsung vs dengan gearbox.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi studi kasus 2 (winch 10 kN): pemilihan motor orbit LSHT vs piston dengan menitikberatkan menentukan torsi drum, kecepatan tarik tali, dan membandingkan kandidat motor langsung vs dengan gearbox.</p>
  <h4>Poin bahasan</h4><p>Menentukan torsi drum, kecepatan tarik tali, dan membandingkan kandidat motor langsung vs dengan gearbox.</p>
  <h4>Definisi &amp; notasi</h4><p>Radius drum $r=0,15$ m; gaya tali $F=10$ kN &rarr; $T = 1500$ N&middot;m; kecepatan tarik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: motor radial/orbit berkapasitas besar menggerakkan drum langsung dengan rem SAHR terpadu tanpa gearbox besar; verifikasi tekanan kerja kontinu di bawah 200 bar [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memilih displacement ~500&ndash;630 cm&sup3;/rev pada 180&ndash;210 bar; latihan: hitung debit pompa yang dibutuhkan untuk kecepatan drum 30 rpm.</p>
  <h4>Batas Cakupan</h4><p>Kekuatan tali baja dan sertifikasi crane tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 10, Bab 13D, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan rem mekanis fail-safe SAHR pada winch vertikal.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus 2: perlindungan overrunning, drain, dan panas casing</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Integrasi counterbalance/cross-port relief, jalur drain anti-siphon, dan evaluasi kebutuhan pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi studi kasus 2: perlindungan overrunning, drain, dan panas casing dengan menitikberatkan integrasi counterbalance/cross-port relief, jalur drain anti-siphon, dan evaluasi kebutuhan pendingin.</p>
  <h4>Poin bahasan</h4><p>Integrasi counterbalance/cross-port relief, jalur drain anti-siphon, dan evaluasi kebutuhan pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>SAHR brake; counterbalance; flushing line; thermal load.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: hitung daya panas buang dari efisiensi total (~80%) pada operasi kontinu dan pastikan aliran drain selalu mendinginkan rumah motor [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencegah kavitasi saat menurunkan muatan berat; latihan: susun 4 titik proteksi tekanan pada sistem winch.</p>
  <h4>Batas Cakupan</h4><p>Skematik katup detail mengacu ke Buku 05.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 19C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap putaran turun beban bisa dikontrol murni oleh throttle tanpa counterbalance.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi komparatif pelajaran lintas kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Merangkum kesamaan prinsip konservasi energi, margin keselamatan, dan keandalan instalasi pada sistem linier maupun rotari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi evaluasi komparatif pelajaran lintas kasus dengan menitikberatkan merangkum kesamaan prinsip konservasi energi, margin keselamatan, dan keandalan instalasi pada sistem linier maupun rotari.</p>
  <h4>Poin bahasan</h4><p>Merangkum kesamaan prinsip konservasi energi, margin keselamatan, dan keandalan instalasi pada sistem linier maupun rotari.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin safety factor; filtrasi; thermal management; zero-energy LOTO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pelajaran inti: baik silinder maupun motor sangat bergantung pada kebersihan oli, ketepatan alignment, dan manajemen panas agar mendekati umur desain teoretis [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: matriks perbandingan cepat risiko kegagalan dominan silinder (side-load/seal) vs motor (kavitasi/dry-run); latihan: tuliskan 3 aturan desain utama.</p>
  <h4>Batas Cakupan</h4><p>Menyajikan sintesis komparatif pelajaran lintas kasus untuk mengidentifikasi margin keselamatan dan risiko termal pada aktuator linier serta rotari. Analisis kegagalan kelelahan material detail dengan metode elemen hingga berada di luar cakupan bab ini [S4][S6].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19; menuju pemeliharaan dan keselamatan akhir Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Melihat aktuator sebagai komponen terpisah dari ekosistem fluida dan katupnya.</p>
  </details>
</details>
<details>
<summary><h2>Bab 20: Keselamatan Kerja Aktuator Hidrolik dan Kepatuhan ISO 4413</h2></summary>
<p><strong>Catatan:</strong> Menerapkan prinsip keselamatan mekanis-hidrolik khusus aktuator bertekanan tinggi di lingkungan kerja industri.</p>
  <details>
  <summary><h3>A. Bahaya energi tersimpan pada silinder berbeban dan motor berrem</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mengapa mematikan pompa listrik tidak menjamin aktuator linier atau rotari berada pada posisi aman nol-energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi bahaya energi tersimpan pada silinder berbeban dan motor berrem dengan menitikberatkan mengapa mematikan pompa listrik tidak menjamin aktuator linier atau rotari berada pada posisi aman nol-energi.</p>
  <h4>Poin bahasan</h4><p>Mengapa mematikan pompa listrik tidak menjamin aktuator linier atau rotari berada pada posisi aman nol-energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Gravity load; trapped pressure; SAHR fail-safe; mechanical lock.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: selalu turunkan beban ke lantai/tumpuan mati atau pasang penyangga mekanis teruji (safety prop) sebelum bekerja di bawah silinder atau melepas selang [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahaya terjepit akibat kegagalan mendadak selang atau penyetelan katup; latihan: petakan 3 sumber energi tersimpan pada mesin press vertikal.</p>
  <h4>Batas Cakupan</h4><p>Hukum K3 lokal tidak dikutip penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 9E dan Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Bekerja di bawah meja angkat yang hanya ditahan oleh tekanan oli silinder.</p>
  </details>
  <details>
  <summary><h3>B. Pencegahan cedera injeksi cairan bertekanan tinggi (hydraulic injection)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Bahaya fatal semprotan mikro dari pinhole selang atau fitting aktuator bertekanan 100&ndash;350 bar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pencegahan cedera injeksi cairan bertekanan tinggi (hydraulic injection) dengan menitikberatkan bahaya fatal semprotan mikro dari pinhole selang atau fitting aktuator bertekanan 100&ndash;350 bar.</p>
  <h4>Poin bahasan</h4><p>Bahaya fatal semprotan mikro dari pinhole selang atau fitting aktuator bertekanan 100&ndash;350 bar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pinhole leak; hose guard; cardboard/paper test.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan mutlak: jangan pernah meraba sambungan bertekanan dengan tangan telanjang; gunakan selembar karton/kertas untuk melacak kebocoran halus, dan segera cari pertolongan medis darurat bila terjadi penetrasi kulit [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggunaan sarung pelindung tekstil (hose sleeve) di sekitar selang dekat operator; latihan: buat simulasi inspeksi kebocoran aman.</p>
  <h4>Batas Cakupan</h4><p>Prosedur medis operasi cedera tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Relevan terhadap inspeksi Bab 6C dan Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menyapu kebocoran oli panas dari fitting bertekanan menggunakan sarung tangan kain biasa.</p>
  </details>
  <details>
  <summary><h3>C. Pelindung poros berputar, titik jepit (pinch points), dan rambu</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pengamanan fisik area sapuan langkah silinder dan kopling motor berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pelindung poros berputar, titik jepit (pinch points), dan rambu dengan menitikberatkan pengamanan fisik area sapuan langkah silinder dan kopling motor berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Pengamanan fisik area sapuan langkah silinder dan kopling motor berkecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed guard; interlocked door; pinch point labeling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip ISO 4413: batasi akses fisik operator ke seluruh zona gerak linier/rotari dan pasang tanda peringatan arah gerak serta batas tekanan kerja maksimum [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang pagar interlock pada zona kerja silinder press otomatis; latihan: identifikasi seluruh titik jepit pada lengan pivot silinder.</p>
  <h4>Batas Cakupan</h4><p>Standar jarak aman ISO 13857 detail di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Melepas pelindung poros motor untuk sementara lalu lupa memasangnya kembali.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Lockout/Tagout (LOTO) lengkap sebelum servis aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Urutan isolasi listrik, pengosongan akumulator/tekanan terperangkap, pengganjalan mekanis, dan verifikasi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi prosedur Lockout/Tagout (LOTO) lengkap sebelum servis aktuator dengan menitikberatkan urutan isolasi listrik, pengosongan akumulator/tekanan terperangkap, pengganjalan mekanis, dan verifikasi nol.</p>
  <h4>Poin bahasan</h4><p>Urutan isolasi listrik, pengosongan akumulator/tekanan terperangkap, pengganjalan mekanis, dan verifikasi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO padlock; bleed-down; zero-pressure verification.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baku: (1) amankan beban secara mekanis; (2) kunci sakelar utama pompa; (3) lepaskan tekanan terperangkap di kedua port aktuator melalui katup aman; (4) verifikasi gauge tepat 0 bar [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kasus silinder terkunci PO check yang masih menahan 150 bar walau pompa mati; latihan: susun checklist LOTO 1 halaman untuk teknisi baru.</p>
  <h4>Batas Cakupan</h4><p>Aturan izin kerja ruang terbatas tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan tombol Emergency Stop saja sebagai pengganti isolasi LOTO saat membongkar seal.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian perubahan desain (MOC) dan dokumentasi teknis</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Pencatatan resmi saat mengubah ukuran bore/batang, jenis seal, displacement motor, atau setelan relief.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi pengendalian perubahan desain (MOC) dan dokumentasi teknis dengan menitikberatkan pencatatan resmi saat mengubah ukuran bore/batang, jenis seal, displacement motor, atau setelan relief.</p>
  <h4>Poin bahasan</h4><p>Pencatatan resmi saat mengubah ukuran bore/batang, jenis seal, displacement motor, atau setelan relief.</p>
  <h4>Definisi &amp; notasi</h4><p>Management of Change; as-built drawings; BOM update.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: setiap penggantian spesifikasi aktuator wajib diverifikasi ulang terhadap faktor keamanan tekuk, arus balik katup, batas beban poros, dan rating selang sebelum mesin dijalankan kembali [S1][S2][S3][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti silinder bore 80 ke 100 mm tanpa membesarkan katup menyebabkan overheat saat retraksi; latihan: isi lembar dampak perubahan singkat.</p>
  <h4>Batas Cakupan</h4><p>Sistem audit mutu ISO 9001 korporasi di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 20; menuju rangkuman dan jembatan seri Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengganti motor dengan displacement berbeda tanpa memperbarui data torsi dan kecepatan di buku manual.</p>
  </details>
</details>
<details>
<summary><h2>Bab 21: Sintesis Perancangan dan Jembatan Seri Daya Fluida</h2></summary>
<p><strong>Catatan:</strong> Merangkum alur kerja utuh dari kebutuhan fungsional aktuator hingga dokumen pengadaan dan integrasi sistem penuh.</p>
  <details>
  <summary><h3>A. Rekapitulasi persamaan inti silinder dan motor hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Menyatukan rumus gaya, kecepatan, aliran balik, tekuk Euler, torsi, putaran, dan efisiensi dalam satu lembar referensi kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi rekapitulasi persamaan inti silinder dan motor hidrolik dengan menitikberatkan menyatukan rumus gaya, kecepatan, aliran balik, tekuk Euler, torsi, putaran, dan efisiensi dalam satu lembar referensi kerja.</p>
  <h4>Poin bahasan</h4><p>Menyatukan rumus gaya, kecepatan, aliran balik, tekuk Euler, torsi, putaran, dan efisiensi dalam satu lembar referensi kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>$F=pA\eta_m$; $v=Q\eta_v/A$; $F_{cr}=\pi^2 E I/L_e^2$; $T=\Delta p D_m\eta_m/(2\pi)$; $n=Q\eta_v/D_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh verifikasi cepat: cek konsistensi satuan SI pada setiap substitusi (bar &rarr; Pa, cm&sup3;/rev &rarr; m&sup3;/rev, L/min &rarr; m&sup3;/s) sebelum mengunci angka desain [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ringkasan kalkulasi cepat untuk audit skematik di rapat teknik; latihan: buat kartu rumus 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi panjang bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 3, Bab 4, dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan imperial dan metrik tanpa faktor konversi terverifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Penyusunan Bill of Materials (BOM) dan spesifikasi pemesanan aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Mengurai kode pesanan lengkap pabrikan beserta kelengkapan mounting, seal kit, kopling, dan selang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi penyusunan Bill of Materials (BOM) dan spesifikasi pemesanan aktuator dengan menitikberatkan mengurai kode pesanan lengkap pabrikan beserta kelengkapan mounting, seal kit, kopling, dan selang.</p>
  <h4>Poin bahasan</h4><p>Mengurai kode pesanan lengkap pabrikan beserta kelengkapan mounting, seal kit, kopling, dan selang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ordering code; mounting bracket; rod eye/clevis; spare seal kit; coupling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist BOM: cantumkan standar (ISO 6020-2/6022/3019-2), bore/rod/stroke atau displacement, kode mounting, jenis port &amp; orientasi, jenis seal, cushion/rem, dan kode drain casing [S1][S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memverifikasi kompatibilitas baut dan pin clevis dalam satu paket pesanan; latihan: audit 1 contoh BOM silinder + motor.</p>
  <h4>Batas Cakupan</h4><p>Pengadaan tender dan negosiasi harga komersial di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8C dan Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Memesan aktuator tanpa menyertakan suku cadang seal kit atau bracket mounting yang serasi.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi antarmuka menuju Buku 05 (katup) dan Buku 03/04 (unit daya)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Menyelaraskan kembali kebutuhan debit, tekanan puncak, dan aliran balik aktuator dengan pompa serta manifold katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi integrasi antarmuka menuju Buku 05 (katup) dan Buku 03/04 (unit daya) dengan menitikberatkan menyelaraskan kembali kebutuhan debit, tekanan puncak, dan aliran balik aktuator dengan pompa serta manifold katup.</p>
  <h4>Poin bahasan</h4><p>Menyelaraskan kembali kebutuhan debit, tekanan puncak, dan aliran balik aktuator dengan pompa serta manifold katup.</p>
  <h4>Definisi &amp; notasi</h4><p>System boundary; $Q_{ext}/Q_{ret}$; $p_{work}/p_{peak}$; heat load.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit silang: pastikan pompa mampu memasok debit puncak pada suhu kerja, ukuran katup mampu menampung $Q_{ret}$, dan pendingin sanggup membuang panas akumulasi seluruh aktuator [S4][S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memeriksa ulang ukuran saluran balik silinder diferensial sebelum fabrikasi pipa akhir; latihan: susun tabel antarmuka 3 arah (pompa&ndash;katup&ndash;aktuator).</p>
  <h4>Batas Cakupan</h4><p>Perancangan pompa dan katup merujuk ke Buku 03&ndash;05.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran desain dalam rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <h4>Kesalahan umum</h4><p>Mendesain aktuator secara terpisah tanpa memverifikasi kemampuan pompa dan ukuran manifold.</p>
  </details>
  <details>
  <summary><h3>D. Persiapan proyek akhir: paket perancangan aktuator mesin terpadu</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Latihan penutup merancang 1 silinder utama dan 1 motor bantu dalam satu sistem hidrolik industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi persiapan proyek akhir: paket perancangan aktuator mesin terpadu dengan menitikberatkan latihan penutup merancang 1 silinder utama dan 1 motor bantu dalam satu sistem hidrolik industri.</p>
  <h4>Poin bahasan</h4><p>Latihan penutup merancang 1 silinder utama dan 1 motor bantu dalam satu sistem hidrolik industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-actuator cycle; sequential load; BOM; safety checklist.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tugas terpadu: tentukan ukuran silinder tekan 80 kN dan motor pemutar konveyor 300 N&middot;m, hitung seluruh gaya/torsi/kecepatan/panas, periksa tekuk &amp; beban radial, lalu tulis lembar spesifikasi dan rencana PM [S1][S2][S3][S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: verifikasi siklus serentak agar kapasitas pompa mencukupi; latihan: tinjau kembali semua batas cakupan yang dicantumkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi dinamika multi-benda perangkat lunak komersial.</p>
  <h4>Keterkaitan</h4><p>Puncak pembelajaran praktis Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Melupakan salah satu beban simultan saat menjumlahkan debit maksimum pompa.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan transisi ke buku berikutnya dalam rumpun</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan: Arah pengembangan pengetahuan menuju akumulator, filtrasi lanjut, serta perbandingan aktuator lintas teknologi (Buku 47).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan mengevaluasi penutup dan transisi ke buku berikutnya dalam rumpun dengan menitikberatkan arah pengembangan pengetahuan menuju akumulator, filtrasi lanjut, serta perbandingan aktuator lintas teknologi (Buku 47).</p>
  <h4>Poin bahasan</h4><p>Arah pengembangan pengetahuan menuju akumulator, filtrasi lanjut, serta perbandingan aktuator lintas teknologi (Buku 47).</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulator; sistem pneumatik (Buku 10); perbandingan aktuator (Buku 47).</p>
  <h4>Rumus &amp; prosedur</h4><p>Refleksi: setelah menguasai simbol (Buku 02), katup (Buku 05), dan aktuator hidrolik (Buku 06), pembaca siap merancang sistem daya fluida lengkap maupun mengevaluasi alternatif pneumatik dan elektrik [S5][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memetakan kapan tugas industri memerlukan hidraulik vs beralih ke servo elektrik pada kajian Buku 47; latihan: daftar 3 pertanyaan evaluasi lintas teknologi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam pneumatik dan elektrik berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 06 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kinerja dinamika semua teknologi aktuator tanpa mempertimbangkan kepadatan daya dan efisiensi siklus.</p>
  </details>
</details>
<h2>Daftar Pustaka dan Standar Rujukan</h2>
<ul>
<li>[S1] ISO 6020-2:2015. <em>Hydraulic fluid power &mdash; Mounting dimensions for single rod cylinders, 16 MPa (160 bar) series &mdash; Part 2: Compact series</em> (ed. 4). International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/61339/5e4ebe427dc8460998be458808187f40/ISO-6020-2-2015.pdf">Sampel resmi ISO 6020-2:2015</a>.</li>
<li>[S2] ISO 6022:2006. <em>Hydraulic fluid power &mdash; Mounting dimensions for single rod cylinders, 25 MPa (250 bar) series</em> (ed. 2). International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/36109/8ce3cc469b8745859185975263a9c3a3/ISO-6022-2006.pdf">Sampel resmi ISO 6022:2006</a>.</li>
<li>[S3] ISO 3019-2:2001. <em>Hydraulic fluid power &mdash; Dimensions and identification code for mounting flanges and shaft ends of displacement pumps and motors &mdash; Part 2: Metric series</em> (ed. 3). International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/29259/8a82b92c5a4a462db332667ffa363ca9/ISO-3019-2-2001.pdf">Sampel resmi ISO 3019-2:2001</a>.</li>
<li>[S4] ISO 4391:1983. <em>Hydraulic fluid power &mdash; Pumps, motors and integral transmissions &mdash; Parameter definitions and letter symbols</em> (ed. 2). International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/10288/6d972ecf1ab244ec97916e09212b15b9/ISO-4391-1983.pdf">Sampel resmi ISO 4391:1983</a>.</li>
<li>[S5] ISO 4413:1998 (serta padanan EN ISO 4413). <em>Hydraulic fluid power &mdash; General rules and safety requirements for systems and their components</em>. International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/21935/5c15ce3076c746f5b8a252dcbeadfa9b/ISO-4413-1998.pdf">Sampel resmi ISO 4413:1998</a>.</li>
<li>[S6] Esposito, A. (2009). <em>Fluid Power with Applications</em> (ed. 7). Pearson. ISBN-13: 978-0-13-513690-4. <a href="https://www.pearson.com/en-us/subject-catalog/p/fluid-power-with-applications/P200000001006/9780135136904">Halaman katalog Pearson</a>.</li>
<li>[S7] Merritt, H. E. (1967). <em>Hydraulic Control Systems</em>. John Wiley &amp; Sons. ISBN-13: 978-0-471-59617-2.</li>
</ul>

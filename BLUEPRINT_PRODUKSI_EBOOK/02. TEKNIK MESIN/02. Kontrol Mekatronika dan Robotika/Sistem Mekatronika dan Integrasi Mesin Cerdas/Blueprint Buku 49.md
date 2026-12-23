<h1>Mekatronika: Integrasi Mekanika, Elektronika, dan Kontrol</h1>

<h2>Daftar Bab Buku 49</h2>

<p><strong>Batas Cakupan:</strong> Definisi mekatronika dan ruang lingkupnya; V-model desain (spesifikasi → arsitektur → detail → implementasi → integrasi → verifikasi) dan VDI 2206 sebagai acuan metodologi sekilas; pendekatan concurrent mechatronic design; tahap identifikasi kebutuhan, trade-off lintas-domain (mekanik, listrik, kontrol, perangkat lunak); arahan seri ini; peran desainer mekatronik di industri. Tidak membahas Pahl-Beitz dan proses perancangan umum (milik rumpun Metodologi Perancangan Produk di Konstruksi dan Perancangan Mekanikal), tidak membahas detail desain komponen (milik rumpun Elemen Mesin), dan tidak membahas manajemen proyek lengkap (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Definisi, Sejarah Singkat, dan Ruang Lingkup Mekatronika</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan batasan konsep mekatronika sebagai integrasi fungsional dan spasial mekanika, elektronika, kendali, serta perangkat lunak sebelum masuk ke kerangka perancangan V-model.</p>
  <details>
  <summary><h3>A. Asal Istilah dan Evolusi Sistem Elektromekanik ke Mekatronika</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada asal istilah dan evolusi sistem elektromekanik ke mekatronika dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan pergeseran dari mesin mekanik murni menuju sistem terintegrasi berbasis mikrokontroler serta perangkat lunak tertanam.</p>
  <h4>Poin bahasan</h4><p>Asal istilah mekatronika (Yaskawa 1969), empat tahap evolusi sistem mesin, dan integrasi fungsional versus spasial (Bolton, 2019, Ch. 1.1; Alciatore, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Mekatronika: integrasi sinergis teknik mesin, elektronika, kendali, dan komputasi dalam satu arsitektur produk; fungsional = saling melengkapi tugas; spasial = penyatuan fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta evolusi 4 langkah: (1) mekanis murni, (2) elektromekanik relai, (3) kontrol elektronik analog/digital, (4) sistem siber-fisik terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin cuci mekanik memakai timer roda gigi 12 posisi (±5 detik), sedangkan versi mekatronik memakai sensor beban, inverter BLDC, dan mikrokontroler dengan akurasi kecepatan ±15 rpm. Latihan: Klasifikasikan kamera DSLR modern ke empat domain inti beserta satu komponen per domain. Kunci: Mekanik (shutter/lensa), elektronik (sensor CMOS/ADC), kendali (loop autofokus PID), perangkat lunak (algoritma eksposur/JPEG).</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan ruang lingkup disiplin tanpa membahas sejarah industrialisasi umum atau desain sirkuit terinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi Subbab 1B (empat domain inti) dan Bab 2 (peran desainer mekatronik).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan mekatronika dengan sekadar menambahkan mikrokontroler pada mesin mekanik lama tanpa merancang ulang struktur dan antarmukanya.</p>
  </details>
  <details>
  <summary><h3>B. Empat Domain Inti: Mekanika, Elektronika, Kendali, dan Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada empat domain inti: mekanika, elektronika, kendali, dan perangkat lunak dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fungsi, variabel fisik, dan antarmuka pertukaran energi maupun informasi di antara keempat domain utama.</p>
  <h4>Poin bahasan</h4><p>Taksonomi elemen mekanik (struktur, transmisi, bantalan), elektronik (sensor, pengkondisi sinyal, catu daya), kendali (hukum umpan balik), dan perangkat lunak (logika status, penjadwalan) (Bolton, 2019, Ch. 1.3; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel usaha (effort): gaya F (N), torsi τ (N·m), tegangan V (V). Variabel aliran (flow): kecepatan v (m/s), laju sudut ω (rad/s), arus I (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya fisik lintas domain dihitung lewat perkalian usaha dan aliran: P_mek = τ·ω dan P_lis = V·I; efisiensi konversi η = P_keluar / P_masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor DC menerima V = 24 V dan I = 2,5 A (P_lis = 60 W), menghasilkan τ = 0,24 N·m pada ω = 200 rad/s (P_mek = 48 W), sehingga η = 48/60 = 0,80 (80%). Latihan: Jika efisiensi turun menjadi 75% pada beban sama, hitung arus masuk pada 24 V. Kunci: P_lis = 48/0,75 = 64 W, sehingga I = 64/24 = 2,67 A.</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada neraca daya tunak lintas domain, bukan penurunan model termal motor.</p>
  <h4>Keterkaitan</h4><p>Meneruskan konsep Subbab 1A dan menjadi masukan langsung bagi Subbab 1C (ruang lingkup vs otomasi).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan satuan rpm dan rad/s saat menghitung daya mekanik sehingga nilai daya meleset sebesar faktor 9,55.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Mekatronika, Otomasi Industri, dan Sistem Tertanam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan mekatronika, otomasi industri, dan sistem tertanam dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fokus keilmuan, skala sistem, dan batasan kompetensi antara mekatronika, otomasi pabrik, serta sistem tertanam.</p>
  <h4>Poin bahasan</h4><p>Perbandingan skala unit mesin vs lini pabrik, peran perangkat lunak waktu nyata, dan titik temu ketiga disiplin pada mesin cerdas (Alciatore, 2019, Ch. 1; Bolton, 2019, Ch. 1.6).</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem tertanam (embedded system): komputasi terdedikasi dengan batas waktu nyata. Otomasi industri: orkestrasi banyak mesin menggunakan PLC/SCADA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks pembeda 3 kriteria: (1) objek utama (produk vs sel/lini vs node komputasi), (2) kendala dominan (dinamika fisik vs throughput/keselamatan vs memori/daya), (3) antarmuka kunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan robot las 6 sumbu adalah produk mekatronik (torsi sambungan, servo, kinematika), controller internalnya adalah sistem tertanam, dan sinkronisasinya dengan konveyor bodi mobil adalah otomasi industri. Latihan: Tentukan kategori utama dan pendukung bagi sistem ABS mobil. Kunci: Utama mekatronika, pendukung sistem tertanam waktu nyata (latensi kurang dari 5 ms).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman PLC ladder atau arsitektur jaringan SCADA pabrik secara teknis.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas buku terhadap rumpun PLC/SCADA dan Sistem Tertanam pada cabang yang sama.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sistem otomatis pasti memakai PLC industri berukuran besar padahal banyak produk mekatronik memakai MCU tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi Produk Mekatronik Modern: Konsumen, Industri, dan Medis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada taksonomi produk mekatronik modern: konsumen, industri, dan medis dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan produk mekatronik berdasarkan kelas keandalan, toleransi gerak, dan kompleksitas integrasi sensor-aktuator.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan kelas sistem konsumen (printer, gimbal), industri (CNC, AGV), otomotif (EPS, ABS), dan medis (pompa infus, robot bedah) (Bolton, 2019, Ch. 1.7; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = waktu rata-rata antar kegagalan (jam); presisi posisi Δx (mm atau μm); laju pembaruan loop kontrol f_s (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelaikan kelas memakai rasio cakupan: toleransi relatif ε_rel = Δx / L_langkah, serta periode sampel T_s = 1 / f_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumbu X mesin CNC memiliki langkah L = 500 mm dan toleransi Δx = 0,01 mm (ε_rel = 2×10⁻⁵) dengan f_s = 2 kHz (T_s = 0,5 ms). Latihan: Bandingkan T_s sumbu CNC tersebut dengan sistem kontrol suhu oven 5 Hz. Kunci: Oven memiliki T_s = 200 ms, yakni 400 kali lebih lambat daripada CNC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi medis spesifik seperti ISO 13485 atau sertifikasi keselamatan otomotif ISO 26262 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks domain aplikasi untuk analisis kebutuhan pada Bab 5 dan studi kasus Bab 16-18.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan frekuensi sampling terlalu tinggi tanpa mempertimbangkan konstanta waktu mekanik sehingga membebani prosesor secara sia-sia.</p>
  </details>
  <details>
  <summary><h3>E. Peta Arahan Seri dan Posisi Buku 49 dalam Rumpun Mekatronika</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peta arahan seri dan posisi buku 49 dalam rumpun mekatronika dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan belajar rumpun Sistem Mekatronika dan Integrasi Mesin Cerdas serta pembagian materi dengan buku tetangga.</p>
  <h4>Poin bahasan</h4><p>Keterkaitan Buku 49 (metodologi dan integrasi lintas domain), Buku 50 (Model-Based Design), dan Buku 51 (rantai sensor-kontroler-aktuator) (Bolton, 2019, Ch. 1.2; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumpun: kelompok buku berurutan prasyarat. Batas cakupan: pembagian tanggung jawab materi agar bebas tumpang tindih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur baca 3 tahap: (1) definisi &amp; V-model di Buku 49, (2) pemodelan simulasi &amp; verifikasi di Buku 50, (3) implementasi rantai sinyal fisik di Buku 51.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat merancang meja XY presisi, Buku 49 menetapkan kebutuhan 10 μm dan trade-off kekakuan vs daya; Buku 50 mensimulasikan loop PID; Buku 51 memilih encoder, driver, dan motor stepper. Latihan: Tentukan buku mana yang membahas analisis noise ADC 12-bit dan mana yang membahas V-model. Kunci: Noise ADC di Buku 51; V-model di Buku 49.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori kontrol klasik mendalam atau perancangan elemen mesin terinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 dengan Bab 2 dan seluruh buku lanjutan dalam rumpun ini.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke pemilihan sensor/aktuator sebelum kebutuhan fungsional dan trade-off tingkat sistem disepakati.</p>
  </details>
  <details>
  <summary><h3>F. Konvensi Satuan SI dan Analogi Usaha-Aliran Lintas Domain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konvensi satuan si dan analogi usaha-aliran lintas domain dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeragamkan satuan dasar dan menyetarakan variabel energi antar-domain mekanik, elektrik, dan fluida sebelum pemodelan.</p>
  <h4>Poin bahasan</h4><p>Satuan SI dasar untuk gerak translasi, rotasi, listrik, dan fluida beserta tabel analogi effort-flow (Bolton, 2019, Ch. 1.3; Alciatore, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Analogi usaha (effort): F (N), τ (N·m), V (V), Δp (Pa). Analogi aliran (flow): v (m/s), ω (rad/s), I (A), Q (m³/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hasil kali effort dan flow di seluruh domain selalu menghasilkan daya dalam Watt (W): F·v = τ·ω = V·I = Δp·Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silinder hidrolik bekerja pada Δp = 10 MPa (10×10⁶ Pa) dan laju aliran Q = 2×10⁻⁴ m³/s menghasilkan daya fluida P = 2.000 W (2 kW). Latihan: Hitung kecepatan linier piston bila gaya dorong 10.000 N tanpa rugi. Kunci: v = P/F = 2.000/10.000 = 0,20 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan bond-graph formal multi-port secara penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi neraca daya Subbab 1B dan digunakan di seluruh perhitungan Bab 6, 8, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan psi, kgf·cm, dan rpm campur aduk dalam satu persamaan daya tanpa konversi ke SI.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Peran Desainer Mekatronik dan Tim Lintas Disiplin di Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah profil kompetensi insinyur mekatronik, pembagian peran dalam tim multidisiplin, serta pola komunikasi teknis yang mencegah kegagalan integrasi.</p>
  <details>
  <summary><h3>A. Profil Kompetensi Bentuk-T Insinyur Mekatronik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada profil kompetensi bentuk-t insinyur mekatronik dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kombinasi kedalaman keahlian utama dan keluasan pemahaman lintas domain pada insinyur mekatronik.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan kedalaman satu bidang (batang vertikal) dengan literasi membaca skema listrik, diagram blok kontrol, dan alur kode (palang horizontal) (Shetty &amp; Kolk, 2011, Ch. 1; Alciatore, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kompetensi: skor kedalaman (1-5) pada mekanika, elektronika, kontrol, firmware, dan integrasi sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penilaian kesiapan peran memakai rata-rata tertimbang: S_peran = Σ(w_i · c_i) dengan Σw_i = 1 untuk setiap fungsi jabatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insinyur integrasi membutuhkan bobot integrasi 0,30, mekanik 0,20, listrik 0,20, kontrol 0,15, firmware 0,15. Bila nilai kandidat (5, 4, 3, 4, 3), maka S = 1,50 + 0,80 + 0,60 + 0,60 + 0,45 = 3,95/5. Latihan: Hitung skor jika kandidat kuat di listrik (5) tetapi lemah di mekanik (2). Kunci: 1,50 + 0,40 + 1,00 + 0,60 + 0,45 = 3,95, namun risiko mekanik tetap perlu mitigasi rekan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem penilaian HR korporasi atau manajemen karier umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembagian tugas dalam Subbab 2B dan kolaborasi concurrent design pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan satu individu menguasai seluruh empat disiplin pada tingkat pakar ekstrem sehingga desain melambat.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian Tanggung Jawab dalam Tim Lintas Disiplin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembagian tanggung jawab dalam tim lintas disiplin dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun batas akuntabilitas antara insinyur mekanik, elektrik, kontrol, perangkat lunak, dan integrasi sistem.</p>
  <h4>Poin bahasan</h4><p>Definisi kepemilikan antarmuka (interface ownership), titik serah terima model, dan resolusi konflik spesifikasi lintas tim (Bolton, 2019, Ch. 1.2; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>RACI teknis: Responsible (pelaksana), Accountable (penanggung jawab akhir), Consulted (peninjau domain), Informed (penerima info).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap antarmuka fisik atau logis diberi tepat satu Accountable: konektor motor-driver, protokol CAN/SPI, dan dudukan sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dudukan encoder optik, mekanik = R untuk toleransi koaksialitas ≤0,05 mm, kontrol = C untuk resolusi 4.000 pulsa/putaran, integrasi sistem = A. Latihan: Tentukan siapa A/R/C untuk anggaran daya 24 V total 150 W. Kunci: Elektrik = A/R, mekanik = C (beban aktuator), firmware = C (profil puncak PWM), integrasi = I/peninjau.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur organisasi perusahaan atau tata kelola manajemen proyek PMP.</p>
  <h4>Keterkaitan</h4><p>Mendukung tinjauan desain gerbang V-model di Bab 3 dan kontrak antarmuka di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan antarmuka antar-domain tanpa pemilik tunggal sehingga cacat kabel atau toleransi baru muncul saat perakitan.</p>
  </details>
  <details>
  <summary><h3>C. Bahasa Teknis Bersama: Diagram Blok, Skema, dan ICD</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada bahasa teknis bersama: diagram blok, skema, dan icd dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan dokumen jembatan yang dipahami bersama oleh seluruh disiplin selama perancangan mekatronik.</p>
  <h4>Poin bahasan</h4><p>Peran diagram blok fungsional, skematik antarmuka, dan Interface Control Document (ICD) untuk menyamakan satuan, polaritas, dan waktu (Alciatore, 2019, Ch. 11; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>ICD: dokumen kendali antarmuka yang memuat jenis sinyal, rentang tegangan, polaritas aktif, laju data, dimensi pin, dan batas termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi minimum setiap entri ICD: (1) arah aliran sinyal, (2) rentang min/maks, (3) satuan SI, (4) perilaku saat gagal (fail-safe).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal limit switch pada ICD ditulis: 24 V DC PNP, Normally Closed (fail-safe kabel putus = berhenti), waktu debounce 5 ms, konektor M8 3-pin. Latihan: Perbaiki spesifikasi 'sensor suhu kabel standar' menjadi entri ICD lengkap. Kunci: PT100 3-kawat, rentang 0-200 °C, arus eksitasi 1 mA, konektor berpelindung, akurasi ±0,5 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan format CAD atau aturan drafting listrik IEC 60617 secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang sebagai acuan dokumen spesifikasi pada Bab 5 dan verifikasi integrasi pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan istilah ambigu seperti 'cepat', 'kuat', atau 'sinyal normal' tanpa angka dan satuan pada dokumen antarmuka.</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi Masalah Teknis dan Manajemen Asumsi Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada komunikasi masalah teknis dan manajemen asumsi tersembunyi dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi asumsi domain yang sering tidak terucap dan menyusun mekanisme penelusuran risiko sejak awal.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa asumsi lintas domain seperti gesekan statis, jatuh tegangan kabel, saturasi PWM, dan jitter penjadwalan tugas (Shetty &amp; Kolk, 2011, Ch. 1; Bolton, 2019, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi tersembunyi: parameter yang dianggap ideal (misal efisiensi 100% atau kabel tanpa hambatan) tetapi berdampak nyata di sistem fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sensitivitas asumsi cepat: Δy ≈ (∂y/∂p)·Δp untuk mengurutkan asumsi yang paling mengubah performa sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel daya motor 5 m dengan hambatan total 0,2 Ω pada arus 10 A menimbulkan jatuh tegangan V_drop = I·R = 2,0 V (8,3% dari suplai 24 V), menurunkan kecepatan maksimum motor. Latihan: Hitung daya hilang pada kabel tersebut. Kunci: P_rugi = I²·R = 100×0,2 = 20 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas psikologi komunikasi tim atau resolusi konflik interpersonal.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi Bab 6 (analisis trade-off lintas domain) dan Bab 13 (pencegahan kesalahan integrasi).</p>
  <h4>Kesalahan umum</h4><p>Mengunci ukuran catu daya dari arus rata-rata tanpa memperhitungkan arus lonjakan (inrush/stall) dan jatuh tegangan kabel.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Insinyur Mekatronik dari Konsep hingga Uji Terima</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alur kerja insinyur mekatronik dari konsep hingga uji terima dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan kontribusi nyata desainer mekatronik pada setiap tonggak siklus pengembangan produk industri.</p>
  <h4>Poin bahasan</h4><p>Peran pada tinjauan konsep, prototipe cepat (proof-of-concept), uji integrasi bangku uji, hingga pelepasan produksi (VDI 2206, 2021; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>TRL (Technology Readiness Level): skala kematangan teknis 1-9; FAT (Factory Acceptance Test): uji terima di pabrik pembuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist gerbang 4 tahap: (1) validasi kebutuhan, (2) pembuktian fungsi di bangku uji, (3) verifikasi batas lingkungan, (4) dokumentasi produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada bangku uji konveyor penyortir, desainer memverifikasi 1.000 siklus berturut-turut dengan tingkat salah sortir kurang dari 0,5% dan suhu driver ≤65 °C. Latihan: Jika 7 dari 1.000 objek salah sortir, apakah syarat tercapai dan berapa persentasenya? Kunci: Tidak tercapai karena tingkat gagal = 0,7%, melebihi batas 0,5%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses sertifikasi massal pabrik, rantai pasok, atau kalkulasi biaya manufaktur penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca masuk ke pembahasan sistematis V-model pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji durasi panjang di bangku uji sehingga masalah panas berlebih atau keausan baru muncul di lokasi pelanggan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kerangka V-Model Desain dan Acuan VDI 2206</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan V-model sebagai struktur utama dekomposisi, implementasi, serta integrasi bertahap dalam perancangan mekatronik mengacu pada VDI 2206.</p>
  <details>
  <summary><h3>A. Anatomi V-Model: Cabang Kiri, Dasar, dan Cabang Kanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anatomi v-model: cabang kiri, dasar, dan cabang kanan dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan simetris antara tahapan dekomposisi spesifikasi di cabang kiri dan verifikasi berjenjang di cabang kanan.</p>
  <h4>Poin bahasan</h4><p>Struktur V-model: persyaratan sistem, arsitektur sistem, desain detail lintas domain, implementasi, integrasi subsistem, dan verifikasi sistem (VDI 2206, 2021; Graessler &amp; Hentze, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi (kiri): pemecahan fungsi sistem menjadi subsistem. Integrasi (kanan): perakitan bertahap subsistem menjadi mesin utuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangan uji horizontal: (1) kebutuhan ↔ uji validasi sistem, (2) arsitektur ↔ uji integrasi, (3) desain detail ↔ uji unit/komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persyaratan 'berhenti darurat dalam 0,4 s' di cabang kiri dipasangkan langsung dengan skenario uji pengereman beban penuh di cabang kanan. Latihan: Tentukan pasangan uji kanan untuk desain detail 'driver motor arus maksimum 8 A'. Kunci: Uji unit bangku uji pembatasan arus driver pada beban resistif/induktif 8 A.</p>
  <h4>Batas Cakupan</h4><p>Hanya memaparkan konsep V-model untuk sistem mekatronik, bukan metode Pahl-Beitz atau pengembangan perangkat lunak murni.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung bagi Bab 5 (kebutuhan), Bab 7 (arsitektur), Bab 11 (implementasi), dan Bab 12 (verifikasi).</p>
  <h4>Kesalahan umum</h4><p>Menulis prosedur pengujian baru setelah mesin selesai dirakit sehingga persyaratan sulit diukur dan tidak bisa diverifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Pembaruan VDI 2206 (2021) dan Titik Periksa (Checkpoints)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembaruan vdi 2206 (2021) dan titik periksa (checkpoints) dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelaah pembaruan pedoman VDI 2206 dari versi 2004 menuju sistem siber-fisik serta fungsi titik periksa antar-fase.</p>
  <h4>Poin bahasan</h4><p>Integrasi rekayasa persyaratan, gerbang keputusan (checkpoints), serta keterkaitan sistem mekatronik dan sistem siber-fisik (VDI 2206, 2021; Graessler &amp; Hentze, 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Checkpoint: titik tinjauan formal dengan kriteria lulus/ulang sebelum tim melanjutkan ke fase biaya lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi checkpoint mencakup 3 bukti: (1) ketertelusuran kebutuhan, (2) kepatuhan batas teknis, (3) daftar risiko terbuka yang dimitigasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum memesan PCB revisi 1 dan komponen mekanik CNC (biaya Rp18 juta), tim melewati checkpoint arsitektur yang memastikan daya, dimensi, dan pinout MCU konsisten. Latihan: Sebutkan 2 risiko jika checkpoint dilewati. Kunci: Pinout MCU bentrok dengan jalur PWM sehingga perlu cetak PCB ulang dan ruang motor tidak muat di rangka.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan VDI 2206 sebatas acuan metodologis, bukan salinan penuh standar Jerman tersebut.</p>
  <h4>Keterkaitan</h4><p>Memperkuat disiplin gerbang mutu dari Subbab 3A menuju siklus makro-mikro pada Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan checkpoint sekadar rapat seremonial tanpa memeriksa bukti simulasi atau tabel antarmuka.</p>
  </details>
  <details>
  <summary><h3>C. Siklus Mikro Pemecahan Masalah di Dalam Siklus Makro V</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada siklus mikro pemecahan masalah di dalam siklus makro v dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan iterasi cepat analisis-sintesis-evaluasi di setiap fase besar V-model tanpa merusak keterlacakan keseluruhan.</p>
  <h4>Poin bahasan</h4><p>Hubungan siklus makro (tonggak proyek V-model) dan siklus mikro berulang pada level tugas harian (VDI 2206, 2021; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus makro: urutan fase utama dari kebutuhan ke produk. Siklus mikro: iterasi harian (situasi, tujuan, konsep, analisis, keputusan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju iterasi cepat: targetkan waktu satu siklus mikro 1-3 hari kerja pada fase desain detail menggunakan model sederhana sebelum prototipe fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam fase arsitektur sumbu Z, tim menjalankan 2 siklus mikro: siklus 1 menguji leadscrew (efisiensi 40%, perlu motor besar); siklus 2 beralih ke ballscrew (efisiensi 90%, motor 45% lebih kecil). Latihan: Hitung daya motor jika beban daya dorong 90 W pada kedua efisiensi. Kunci: Leadscrew = 90/0,40 = 225 W; ballscrew = 90/0,90 = 100 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata kelola sprint Scrum atau manajemen backlog perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan V-model terstruktur dengan desain konkuren pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengulang siklus mikro tanpa batas waktu atau langsung melompat ke manufaktur tanpa satu siklus evaluasi.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi versus Validasi dalam Sistem Mekatronik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada verifikasi versus validasi dalam sistem mekatronik dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pembuktian kesesuaian terhadap spesifikasi teknis (verifikasi) dan kecocokan penggunaan nyata (validasi).</p>
  <h4>Poin bahasan</h4><p>Definisi formal verifikasi ('apakah kita membangun sistem dengan benar?') dan validasi ('apakah kita membangun sistem yang benar?') (Alciatore, 2019, Ch. 11; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi: uji kesesuaian dokumen spesifikasi terhadap hasil ukur. Validasi: uji kecukupan produk di skenario operasional pengguna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bukti ganda: verifikasi memakai daftar uji kuantitatif (nilai ukur vs batas), sedangkan validasi memakai skenario tugas lapangan nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi membuktikan katup solenoid menutup dalam 18 ms (batas ≤20 ms). Validasi membuktikan pada aliran fluida kental 50 cP di suhu dingin 10 °C, tidak terjadi tetesan berlebih. Latihan: Tentukan jenis uji untuk 'ketepatan pembacaan timbangan ±5 g terhadap anak timbangan standar'. Kunci: Verifikasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik uji keandalan Weibull atau metode eksperimen Taguchi secara detail.</p>
  <h4>Keterkaitan</h4><p>Mendasari strategi penyusunan skenario uji dan kriteria penerimaan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lolos uji meja laboratorium (verifikasi) otomatis menjamin mesin bekerja mulus di lingkungan pabrik berdebu dan bergetar.</p>
  </details>
  <details>
  <summary><h3>E. Ketertelusuran Persyaratan dan Matriks Verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ketertelusuran persyaratan dan matriks verifikasi dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks ketertelusuran agar setiap kebutuhan memiliki komponen pelaksana dan skenario uji yang terukur.</p>
  <h4>Poin bahasan</h4><p>Struktur Requirements Traceability Matrix (RTM) dari kode kebutuhan ke modul arsitektur, berkas uji, dan status kelulusan (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>RTM: tabel silang dengan kolom ID Kebutuhan, Deskripsi Terukur, Pemilik Domain, Metode Uji, Hasil Ukur, dan Status.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cakupan ketertelusuran C_rtm = (N_terpetakan / N_total) × 100%; gerbang rilis menuntut C_rtm = 100% untuk kebutuhan kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ada 24 kebutuhan kritis dan 21 sudah memiliki metode uji dan bukti lolos, maka C_rtm = 21/24 = 87,5% (belum siap rilis). Latihan: Sebutkan 1 kolom wajib yang mencegah kebutuhan ditulis secara kabur. Kunci: Kriteria lulus terukur lengkap dengan angka toleransi dan satuan SI.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan format RTM tingkat ringkas untuk tim kecil-menengah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sekaligus menyiapkan input matriks kebutuhan pada Bab 5 dan verifikasi akhir Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris persyaratan dari RTM tanpa persetujuan saat uji gagal agar laporan tampak lulus 100%.</p>
  </details>
  <details>
  <summary><h3>F. Artefak Keluaran Wajib per Fase V-Model</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada artefak keluaran wajib per fase v-model dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan dokumen dan bukti teknis minimum di akhir setiap fase V-model agar serah terima antar-tim selalu terukur.</p>
  <h4>Poin bahasan</h4><p>Pemetaan keluaran fase: Spesifikasi Sistem, Arsitektur &amp; ICD, BOM &amp; Skematik, Firmware Baseline, Log Uji Integrasi, serta Laporan FAT (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline dokumen: versi resmi yang dikunci dan menjadi acuan tunggal fase berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist fase: tolak transisi menuju pengadaan bahan bila dokumen arsitektur, ICD, dan margin daya belum bertanda persetujuan lintas tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di akhir fase desain detail meja XY, tim menyerahkan gambar STEP rangka, skematik PDF PCB v1.0, BOM akhir, dan kontrak pinout ICD. Latihan: Tentukan artefak wajib paling akhir sebelum pengiriman ke lokasi pelanggan. Kunci: Laporan FAT dan manual operasi serta perawatan ringkas.</p>
  <h4>Batas Cakupan</h4><p>Hanya memaparkan daftar artefak ringkas tanpa template formulir korporasi panjang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan RTM Subbab 3E dengan dokumentasi perakitan Bab 11D dan FAT Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pesan chat singkat sebagai satu-satunya catatan perubahan spesifikasi antar-fase.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pendekatan Concurrent Mechatronic Design</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana merancang mekanika, elektronika, kendali, dan perangkat lunak secara paralel untuk menekan revisi mahal dan mengoptimalkan kinerja keseluruhan.</p>
  <details>
  <summary><h3>A. Desain Sekuensial Tradisional versus Desain Konkuren</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada desain sekuensial tradisional versus desain konkuren dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dampak biaya dan waktu antara pelemparan berkas antar-divisi dan perancangan paralel terkoordinasi.</p>
  <h4>Poin bahasan</h4><p>Kelemahan model sekuensial ('over-the-wall') dibanding pendekatan concurrent engineering pada produk mekatronik (Bolton, 2019, Ch. 1.2; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Over-the-wall: pola kerja saat divisi mekanik menuntaskan desain penuh sebelum elektronika dan kontrol dilibatkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi waktu paralel: T_konkuren ≈ maks(T_mek, T_el, T_sw) + T_integrasi + T_sinkronisasi, umumnya lebih singkat dari ΣT_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tugas mekanik 6 minggu, PCB 4 minggu, firmware 5 minggu, integrasi 2 minggu. Sekuensial butuh 17 minggu, sedangkan paralel dengan sinkronisasi 1 minggu butuh sekitar maks(6,4,5)+2+1 = 9 minggu (hemat 47%). Latihan: Jika desain mekanik tertahan 2 minggu karena spesifikasi motor belum final, berapa total waktu paralel baru? Kunci: 8+2+1 = 11 minggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode CPM/PERT manajemen proyek penuh.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan siklus mikro Bab 3C menuju praktik kerja paralel di Bab 4B-4E.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kerja paralel tanpa pembekuan antarmuka dasar sehingga setiap tim merancang terhadap target bergerak.</p>
  </details>
  <details>
  <summary><h3>B. Substitusi Lintas Domain: Mekanik vs Kontrol/Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada substitusi lintas domain: mekanik vs kontrol/perangkat lunak dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kapan beban desain fisik dapat disederhanakan memakai algoritma kendali atau sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Konsep trade-off kompleksitas mekanik vs kecerdasan kontrol serta contoh peredaman getaran dan koreksi backlash (Shetty &amp; Kolk, 2011, Ch. 1; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompensasi perangkat lunak: koreksi galat deterministik (misal peta kalibrasi atau input shaping) di dalam kontroler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keputusan: perbaiki secara mekanik bila galat bersifat acak/non-linier parah; kompensasi via kontrol bila galat berulang dan terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda gigi dengan backlash 0,2° dapat diganti gearbox presisi seharga Rp4,5 juta atau dikompensasi parsial dengan encoder sisi beban (dual-loop) Rp1,1 juta bila kecepatan pembalikan arah rendah. Latihan: Mengapa kamera ponsel mengandalkan OIS mekanik sekaligus EIS perangkat lunak? Kunci: OIS meredam getaran frekuensi rendah-menengah secara optik sebelum eksposur, EIS merapikan sisa geseran kecil antar-bingkai.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang filter digital atau algoritma input shaping secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti pemikiran bagi analisis trade-off kuantitatif pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Berusaha memperbaiki struktur mekanik yang terlalu lentur (resonansi rendah) hanya dengan menaikkan gain proporsional PID.</p>
  </details>
  <details>
  <summary><h3>C. Pembekuan Antarmuka Bertahap (Interface Freeze)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembekuan antarmuka bertahap (interface freeze) dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jadwal pembekuan dimensi, daya, dan sinyal agar paralelisasi tetap terkendali tanpa mengunci inovasi terlalu dini.</p>
  <h4>Poin bahasan</h4><p>Strategi tiga tingkat freeze: antarmuka mekanik-listrik utama, alokasi daya &amp; termal, dan pemetaan pin/protokol (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Interface freeze: kesepakatan tertulis bahwa parameter antarmuka hanya boleh diubah melalui tinjauan dampak lintas domain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjauan dampak perubahan wajib menghitung 3 delta: Δmassa/dimensi, Δdaya/arus, dan Δlatensi/memori.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perubahan motor dari NEMA 17 (42 mm, 1,5 A) ke NEMA 23 (57 mm, 2,8 A) setelah freeze memaksa ubahan pelat dudukan, kapasitas driver, dan ukuran catu daya. Latihan: Berapa kenaikan persen arus per fase dari contoh tersebut? Kunci: (2,8-1,5)/1,5 = 86,7%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem administrasi Engineering Change Order (ECO) korporasi.</p>
  <h4>Keterkaitan</h4><p>Menopang kelancaran desain arsitektur pada Bab 7 dan integrasi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengubah posisi konektor atau jenis sensor secara diam-diam di cabang lokal tanpa memberi tahu tim mekanik dan firmware.</p>
  </details>
  <details>
  <summary><h3>D. Peran Prototipe Virtual (Simulasi) dalam Desain Konkuren</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peran prototipe virtual (simulasi) dalam desain konkuren dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan model simulasi lintas domain sederhana untuk menguji kelayakan sebelum perangkat keras dibuat.</p>
  <h4>Poin bahasan</h4><p>Konsep prototipe virtual, co-simulation ringan, dan pendeteksian dini konflik daya/torsi/panas (Shetty &amp; Kolk, 2011, Ch. 1; Bolton, 2019, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Prototipe virtual: representasi matematis gabungan (mekanik-listrik-kontrol) untuk memprediksi perilaku sebelum fabrikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi batas cepat: uji 3 titik operasi utama (nominal, beban puncak, kondisi kegagalan) pada model lumped-parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model 1D sumbu linier memprediksi percepatan 2 m/s² pada massa 5 kg butuh gaya 10 N ditambah gesekan 4 N = 14 N; bila margin 1,5 dipakai, aktuator harus mampu memberi ≥21 N. Latihan: Jika efisiensi sekrup 0,85, berapa gaya dorong ekuivalen sebelum efisiensi? Kunci: 21/0,85 = 24,7 N.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan Model-Based Design penuh (SIL/HIL/code-gen) menjadi fokus utama Buku 50.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan eksplisit antara Buku 49 dan Buku 50.</p>
  <h4>Kesalahan umum</h4><p>Membuat simulasi 3D sangat rinci sebelum keseimbangan gaya dasar 1D dihitung secara masuk akal.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kesiapan Desain Konkuren untuk Proyek Skala Kecil-Menengah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kriteria kesiapan desain konkuren untuk proyek skala kecil-menengah dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengadaptasi prinsip desain konkuren bagi tim ramping (2-5 insinyur) tanpa birokrasi berlebih.</p>
  <h4>Poin bahasan</h4><p>Sederhanakan artefak sinkronisasi menjadi papan antarmuka bersama, rapat tinjauan mingguan 30 menit, dan anggaran margin eksplisit (Alciatore, 2019, Ch. 11; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin desain: cadangan terukur (misal 20-30% pada torsi, arus, dan ruang kabel) untuk menyerap ketidakpastian awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis alokasi margin: M_awal = 1,3× untuk beban puncak mekanik, 1,25× untuk arus catu daya, dan 20% ruang kosong PCB/panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika estimasi awal daya seluruh sistem adalah 96 W, catu daya minimal yang dipilih dengan margin 1,25× adalah 120 W. Latihan: Hitung kapasitas flash MCU minimal jika estimasi awal firmware 180 KB dengan cadangan 30%. Kunci: 180×1,30 = 234 KB, sehingga pilih MCU ≥256 KB.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata kelola portofolio perusahaan besar.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan metodologi Bab 4 dan mengantar pembaca ke analisis kebutuhan teknis pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai margin berlebihan secara bertumpuk di setiap subsistem (double margining) sehingga produk menjadi mahal dan kebesaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Identifikasi Kebutuhan dan Spesifikasi Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membimbing penerjemahan masalah pengguna dan kendala fisik menjadi daftar persyaratan fungsional maupun non-fungsional yang terukur dan siap diuji.</p>
  <details>
  <summary><h3>A. Menggali Kebutuhan Pemangku Kepentingan Menjadi Persyaratan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menggali kebutuhan pemangku kepentingan menjadi persyaratan dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah pernyataan kualitatif pengguna menjadi daftar persyaratan teknik yang objektif dan bebas ambiguitas.</p>
  <h4>Poin bahasan</h4><p>Teknik wawancara pengguna, observasi skenario kerja, pemisahan kebutuhan ('harus' vs 'sebaiknya'), serta pola kalimat persyaratan terukur (VDI 2206, 2021; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Must-have (wajib): syarat kelulusan minimum. Nice-to-have (opsional): fitur pembeda jika anggaran/waktu mengizinkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola penulisan wajib: [Subjek sistem] harus [aksi/performa] sebesar [nilai target ± toleransi] pada [kondisi operasi].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pernyataan 'konveyor cepat dan halus' diubah menjadi: 'Konveyor harus menggerakkan beban 5 kg pada kecepatan 0,40±0,02 m/s dengan akselerasi ≤0,5 m/s²'. Latihan: Ubah kalimat 'motor tidak mudah panas' menjadi persyaratan terukur. Kunci: 'Suhu permukaan rumah motor harus ≤65 °C setelah operasi kontinu 2 jam pada beban nominal dan suhu ruang 30 °C'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas riset pasar konsumen luas atau teknik perancangan produk umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi spesifikasi kinerja di Subbab 5B dan RTM di Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menyalin keinginan pengguna mentah-mentah tanpa menerjemahkannya ke kondisi uji dan batas angka.</p>
  </details>
  <details>
  <summary><h3>B. Spesifikasi Kinerja, Keandalan, dan Lingkungan Operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spesifikasi kinerja, keandalan, dan lingkungan operasi dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rentang parameter operasi, batas suhu/kelembapan/debu, dan target umur pakai sistem mekatronik.</p>
  <h4>Poin bahasan</h4><p>Parameter kinerja gerak (kecepatan, akurasi, repeatabilitas), batas lingkungan (IP rating, suhu), dan target umur siklus (Bolton, 2019, Ch. 2.2; Alciatore, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi: kedekatan nilai ukur terhadap target sejati. Repeatabilitas: konsistensi hasil saat perintah diulang pada kondisi sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek siklus umur: N_total = (siklus/menit) × 60 × (jam/hari) × (hari/tahun) × tahun_pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup pemilah bekerja 15 siklus/menit, 8 jam/hari, 250 hari/tahun selama 5 tahun: N_total = 15×60×8×250×5 = 9.000.000 siklus. Latihan: Tentukan apakah solenoid berperingkat 2 juta siklus memenuhi syarat tersebut. Kunci: Tidak memenuhi; butuh komponen ≥10 juta siklus atau jadwal penggantian preventif setiap 1 tahun.</p>
  <h4>Batas Cakupan</h4><p>Hanya menetapkan batas lingkungan sebagai input arsitektur, bukan desain penyegelan mekanik IP67 terinci.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemilihan komponen dan batas keandalan pada Bab 6 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan repeatabilitas tinggi dengan akurasi tinggi padahal sensor atau aktuator bisa mengalami offset sistematis.</p>
  </details>
  <details>
  <summary><h3>C. Kebutuhan Fungsional versus Non-Fungsional dan Kendala</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kebutuhan fungsional versus non-fungsional dan kendala dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan apa yang harus dilakukan mesin dari bagaimana kualitas, keselamatan, dan batas biayanya dijaga.</p>
  <h4>Poin bahasan</h4><p>Kategori fungsional (aksi sistem), non-fungsional (latensi, noise, ergonomi), dan kendala keras (ukuran fisik, suplai listrik, biaya komponen) (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala keras (hard constraint): batas yang tidak boleh dilanggar karena hukum fisik, keselamatan, atau standar pasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pemilahan 3 baris: apakah berkaitan dengan kata kerja aksi (fungsional), kualitas operasi (non-fungsional), atau batas desain luar (kendala)?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Mengangkat beban 20 kg setinggi 1,2 m' = fungsional; 'kebisingan ≤60 dBA pada jarak 1 m' = non-fungsional; 'lebar rangka ≤450 mm agar melewati pintu lab' = kendala. Latihan: Kategorikan 'biaya BOM elektronik ≤Rp650.000'. Kunci: Kendala.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis finansial investasi pabrik atau penetapan harga jual produk.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menyusun bobot kriteria dalam matriks keputusan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan keinginan merek tertentu (solusi prematur) ke dalam daftar persyaratan fungsional.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Fungsi dan Diagram Alir Energi-Material-Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada struktur fungsi dan diagram alir energi-material-sinyal dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan sistem sebagai kotak hitam yang memproses aliran energi, material, dan sinyal menuju subfungsi yang rapi.</p>
  <h4>Poin bahasan</h4><p>Pendekatan black-box dan pemecahan fungsi utama menjadi subfungsi tanpa langsung menetapkan komponen fisik (Bolton, 2019, Ch. 1.3; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga aliran utama: Energi (E, misal listrik ke mekanik), Material (M, objek diproses), Sinyal (S, perintah/umpan balik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) tulis fungsi utama pada kotak hitam, (2) daftarkan E/M/S masuk-keluar, (3) pecah menjadi 4-7 subfungsi berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemotong pita otomatis: E = listrik 24 V → gerak potong; M = gulungan pita → potongan sepanjang L; S = input L → deteksi panjang → status selesai. Latihan: Tambahkan satu sinyal keselamatan wajib pada aliran S. Kunci: Sinyal interlock tutup pelindung terbuka (E-stop) yang memutus energi pemotong.</p>
  <h4>Batas Cakupan</h4><p>Berhenti pada struktur fungsi tingkat sistem tanpa menyalin katalog prinsip solusi Pahl-Beitz.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemetaan arsitektur fisik pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan nama komponen spesifik (misal 'Arduino Uno') ke dalam diagram subfungsi murni.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Kualitas Persyaratan: SMART dan Anti-Kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada validasi kualitas persyaratan: smart dan anti-kontradiksi dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan, konsistensi, serta keterujian seluruh daftar persyaratan sebelum arsitektur dibekukan.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan sifat spesifik, terukur, dapat dicapai, relevan, dan bebas konflik internal antar-domain (VDI 2206, 2021; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontradiksi persyaratan: dua syarat yang secara fisik saling bertentangan pada batas anggaran atau energi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang daya-massa: pastikan kecepatan, beban, dan efisiensi mekanik yang diminta konsisten dengan batas catu daya maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persyaratan meminta angkat 50 kg pada 1 m/s (P_mek = 50×9,81×1 = 490,5 W) dengan suplai USB-C 100 W. Jelas kontradiktif secara hukum kekekalan energi! Latihan: Berapa kecepatan maksimum yang masuk akal jika efisiensi mekanik 70% dan daya masuk 100 W? Kunci: P_mek = 70 W, sehingga v = 70/(50×9,81) = 0,143 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen konflik kepentingan pemangku kepentingan di luar kelayakan teknis.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan Bab 5 dan menyerahkan persyaratan tervalidasi ke Bab 6 (trade-off).</p>
  <h4>Kesalahan umum</h4><p>Menerima persyaratan kontradiktif tanpa menguji neraca energi atau batas kecepatan minimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Trade-Off Lintas Domain dan Matriks Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali desainer metode kuantitatif untuk menyeimbangkan kompromi antara kekakuan mekanik, daya listrik, performa kendali, dan beban komputasi.</p>
  <details>
  <summary><h3>A. Matriks Keputusan Berbobot (Weighted Decision Matrix)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada matriks keputusan berbobot (weighted decision matrix) dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai beberapa kandidat arsitektur mekatronik secara transparan berdasarkan bobot kriteria lintas domain.</p>
  <h4>Poin bahasan</h4><p>Penetapan bobot kriteria (Σw = 1), skala penilaian 1-5 berbasis bukti teknis, dan uji sensitivitas bobot (Shetty &amp; Kolk, 2011, Ch. 1; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor total kandidat: S_k = Σ(w_i · s_{k,i}), dengan s_{k,i} = nilai kandidat k pada kriteria i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 4 langkah: (1) saring kandidat yang melanggar kendala keras, (2) tentukan bobot w_i, (3) beri skor berbasis data, (4) uji ubahan bobot ±0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua penggerak dinilai pada akurasi (0,35), torsi (0,25), biaya (0,25), kompleksitas kabel (0,15). Stepper (3, 4, 5, 4) → 3,90; Servo BLDC (5, 5, 2, 3) → 3,95. Karena selisih hanya 0,05, keputusan sensitif terhadap bobot biaya. Latihan: Jika bobot biaya naik menjadi 0,35 dan akurasi turun menjadi 0,25, siapa pemenangnya? Kunci: Stepper = 4,10 vs Servo = 3,65 (Stepper unggul).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode optimasi multi-objektif Pareto kompleks berbasis komputasi evolusioner.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan persyaratan Bab 5 dengan pemilihan arsitektur utama pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memberi skor berdasarkan selera pribadi tim tanpa mengaitkannya dengan angka lembar data atau hasil hitungan.</p>
  </details>
  <details>
  <summary><h3>B. Trade-Off Mekanik: Massa, Kekakuan, dan Inersia Gerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada trade-off mekanik: massa, kekakuan, dan inersia gerak dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pengaruh pengurangan massa struktur terhadap frekuensi alami dan kebutuhan torsi akselerasi aktuator.</p>
  <h4>Poin bahasan</h4><p>Hubungan kekakuan k, massa m, frekuensi alami f_n, serta kebutuhan torsi motor τ = J·α pada lengan/kereta gerak (Bolton, 2019, Ch. 8; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami: f_n = (1/2π)√(k/m) (Hz); torsi akselerasi: τ = J_total · α (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Optimasi cepat: menaikkan rasio k/m meningkatkan f_n sehingga bandwidth kontrol dapat dinaikkan tanpa memicu resonansi struktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta CNC aluminium memiliki m = 4 kg dan k = 1,6×10⁶ N/m, sehingga f_n = (1/2π)√(4×10⁵) = 100,7 Hz. Jika massa dikurangi menjadi 2,5 kg tanpa kehilangan kekakuan, f_n naik menjadi 127,4 Hz (+26,5%). Latihan: Jika percepatan linier tetap 5 m/s², berapa penurunan gaya inersia? Kunci: Dari 20 N menjadi 12,5 N (-37,5%).</p>
  <h4>Batas Cakupan</h4><p>Analisis elemen hingga (FEA) dan perhitungan tekuk batang rinci berada di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menopang pemilihan aktuator dan evaluasi bandwidth loop kendali di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melubangi rangka sembarangan demi menghemat massa sehingga kekakuan k turun lebih cepat daripada massa m dan f_n justru anjlok.</p>
  </details>
  <details>
  <summary><h3>C. Trade-Off Elektrik: Tegangan Sistem, Arus, dan Disipasi Panas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada trade-off elektrik: tegangan sistem, arus, dan disipasi panas dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arsitektur suplai 12 V, 24 V, dan 48 V DC ditinjau dari rugi tembaga kabel, ukuran kawat, dan keselamatan sentuh.</p>
  <h4>Poin bahasan</h4><p>Hukum Ohm dan rugi daya I²R, batasan tegangan ekstra rendah aman (SELV), serta efisiensi konverter DC-DC (Bolton, 2019, Ch. 3.8; Alciatore, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus daya sama: I = P/V; rugi kabel: P_rugi = (P/V)² · R_kabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan tegangan 2× menurunkan arus 2× dan memangkas rugi daya kabel menjadi 1/4× (faktor 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk beban 240 W dengan kabel R = 0,15 Ω: pada 12 V arus 20 A menghasilkan rugi 60 W; pada 24 V arus 10 A rugi 15 W; pada 48 V arus 5 A rugi 3,75 W. Latihan: Mengapa banyak sistem otomasi meja memilih 24 V DC ketimbang 48 V DC? Kunci: Keseimbangan ketersediaan luas sensor/PLC 24 V, margin keselamatan, dan rugi kabel moderat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain rangkaian catu daya switching SMPS dari level komponen.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman anggaran daya pada Bab 8 dan proteksi listrik pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tegangan ke 48 V tetapi tetap menghubungkan sensor 24 V secara langsung tanpa regulator penurun tegangan.</p>
  </details>
  <details>
  <summary><h3>D. Trade-Off Kontrol: Kecepatan Respons vs Energi &amp; Keausan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada trade-off kontrol: kecepatan respons vs energi &amp; keausan dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan waktu pencapaian target (settling time) terhadap overshoot, arus puncak motor, dan umur mekanis transmisi.</p>
  <h4>Poin bahasan</h4><p>Dampak penguatan loop terhadap daya puncak aktuator, risiko saturasi, serta eksitasi getaran sisa (Ogata, 2010, Ch. 5; Franklin et al., 2019, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Overshoot M_p: lonjakan melewati nilai target (%); settling time t_s: waktu untuk menetap di dalam pita toleransi (misal ±2%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penyeimbang: batasi arus/torsi maksimum ≤80% batas puncak driver selama langkah normal untuk menjaga umur termal dan keandalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mempercepat perpindahan meja dari t_s = 0,40 s ke 0,20 s menuntut percepatan ~4× lebih besar sehingga torsi puncak melonjak dari 0,8 N·m ke 3,2 N·m (melewati batas driver 2,5 N·m). Latihan: Jika waktu gerak dilonggarkan ke 0,30 s, perkirakan torsi baru memakai rasio (0,40/0,30)². Kunci: 0,8×1,78 = 1,42 N·m (aman).</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus PID dan perancangan kompensator frekuensi dijelaskan pada cabang Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 9 (model interaksi kontrol) dan Buku 50.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor hanya berdasarkan torsi konstan tanpa memeriksa apakah torsi puncak tersedia pada kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Trade-Off Perangkat Lunak: Kompleksitas Algoritma vs Determinisme</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada trade-off perangkat lunak: kompleksitas algoritma vs determinisme dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara kontroler deterministik sederhana (loop PID/state machine) dan algoritma berat yang membutuhkan komputasi lebih besar.</p>
  <h4>Poin bahasan</h4><p>Perimbangan waktu eksekusi worst-case (WCET), konsumsi memori, kemudahan debugging, dan biaya prosesor (Alciatore, 2019, Ch. 7; Bolton, 2019, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi CPU: U = Σ(C_i / T_i), dengan C_i = waktu eksekusi tugas ke-i dan T_i = periodenya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas aman penjadwalan: jaga utilisasi CPU rata-rata ≤60-70% agar ada ruang bagi interupsi darurat dan komunikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tugas kendali motor butuh C_1 = 0,18 ms setiap T_1 = 0,50 ms (36%), pembacaan sensor C_2 = 0,25 ms setiap T_2 = 2,0 ms (12,5%), telemetri C_3 = 0,40 ms setiap T_3 = 10 ms (4%). Total U = 52,5% (aman). Latihan: Jika tugas telemetri membengkak menjadi 3 ms setiap 10 ms, berapa U baru? Kunci: 52,5% + 26% = 78,5% (melewati batas aman 70%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur RTOS mendalam atau penjadwalan Rate Monotonic formal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantar pembaca ke arsitektur sistem mekatronik pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menambah fitur logika kompleks atau cetak debug serial di dalam interrupt loop kontrol cepat sehingga menimbulkan jitter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Arsitektur Sistem Mekatronik dan Kontrak Antarmuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan arsitektur fisik-logis terpadu: topologi kendali terpusat vs terdistribusi, pemetaan subsistem, dan kontrak antarmuka formal.</p>
  <details>
  <summary><h3>A. Topologi Kontrol Terpusat versus Terdistribusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada topologi kontrol terpusat versus terdistribusi dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih penempatan kecerdasan kendali antara satu kontroler pusat atau beberapa node pintar dekat sensor/aktuator.</p>
  <h4>Poin bahasan</h4><p>Perbandingan arsitektur terpusat (kabel analog panjang, perawatan satu titik) dan terdistribusi (bus digital CAN/RS-485, modularitas) (Bolton, 2019, Ch. 15; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi terpusat: semua I/O ditarik ke satu papan kontrol. Terdistribusi: subsistem memiliki MCU lokal yang berkomunikasi lewat bus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan: jika jumlah sumbu ≤3 dan jarak kabel ≤1 m, terpusat biasanya lebih hemat; di atas 4 sumbu atau lebih dari 2 m, terdistribusi mengurangi noise dan kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin 6 sumbu dengan kabel analog 3 m rentan noise EMI. Memakai 6 node driver cerdas lewat CAN bus mengurangi jumlah kabel sinyal dari 36 kawat menjadi 4 kawat (daya + CAN_H/CAN_L). Latihan: Hitung pengurangan persen jumlah kawat sinyal tersebut. Kunci: (36-4)/36 = 88,9%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail protokol lapisan fisik CAN FD atau EtherCAT (dibahas di rumpun PLC/SCADA &amp; Sistem Tertanam).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemetaan kabel dan modul daya pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang arsitektur terdistribusi berbiaya tinggi untuk produk mini sederhana yang sebenarnya cukup satu MCU.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Blok Arsitektur Lengkap Lintas Domain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada diagram blok arsitektur lengkap lintas domain dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta arsitektur satu halaman yang menghubungkan mekanik, catu daya, sensor, kontroler, aktuator, dan HMI.</p>
  <h4>Poin bahasan</h4><p>Aturan penggambaran batas modul, pembedaan garis daya tebal vs garis sinyal tipis, dan penandaan isolasi galvanik (Alciatore, 2019, Ch. 11; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi galvanik: pemisahan jalur referensi listrik antar-bagian (misal memakai optocoupler atau isolator digital) untuk mencegah arus tanah merusak MCU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keterbacaan: alirkan perintah dari kiri ke kanan, umpan balik sensor di bawah kanan ke kiri, dan catu daya secara vertikal dari atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diagram mesin pengisian botol memuat blok HMI/tombol di kiri, MCU di tengah, driver pompa &amp; katup di kanan (berisolasi 24 V), serta sensor berat &amp; optik kembali ke ADC/GPIO di bawah. Latihan: Mengapa garis umpan balik encoder berkecepatan tinggi tidak boleh sejajar rapat dengan kabel motor PWM? Kunci: Menghindari kopling EMI induktif/kapasitif yang menyebabkan pulsa palsu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain layout PCB multi-lapis secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi cetak biru bersama sebelum masuk ke spesifikasi rinci daya di Bab 8 dan sinyal di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggambar diagram blok tanpa menunjukkan jalur pentanahan (grounding) dan antarmuka pengaman darurat (E-stop).</p>
  </details>
  <details>
  <summary><h3>C. Kontrak Antarmuka Mekanik, Elektrik, dan Logis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kontrak antarmuka mekanik, elektrik, dan logis dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan spesifikasi antarmuka eksplisit yang mengikat seluruh sub-tim tanpa ruang tafsir ganda.</p>
  <h4>Poin bahasan</h4><p>Elemen kontrak mekanik (datum, baut, toleransi koaksial), elektrik (level tegangan, arus, proteksi polaritas terbalik), dan logis (satuan, rentang nilai, kode galat) (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Datum mekanik: bidang atau sumbu acuan utama tempat seluruh komponen lain diukur dan dipasang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Template kontrak 4 kolom: ID Antarmuka | Domain Asal-Tujuan | Parameter Terukur &amp; Toleransi | Perilaku Saat Galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antarmuka IF-03 (Motor ↔ Rangka): pola baut NEMA 23 (47,14 mm), poros Ø6,35 mm dengan runout ≤0,03 mm, konektor terkunci (keyed) 4-pin 5 A. Latihan: Lengkapi perilaku saat galat untuk kabel sensor suhu putus (open circuit). Kunci: Pembacaan keluar rentang (lebih dari 250 °C) memicu penonaktifan pemanas dan status ALARM_SENSOR.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur kontrak antarmuka sistem, bukan detail perhitungan tegangan geser baut.</p>
  <h4>Keterkaitan</h4><p>Memperkuat akuntabilitas antarmuka dari Bab 2B dan menjadi acuan uji integrasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi saat konektor lepas atau kabel putus pada kontrak antarmuka logis.</p>
  </details>
  <details>
  <summary><h3>D. Modularitas, Kemudahan Perakitan, dan Servis (DFA/DFM Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada modularitas, kemudahan perakitan, dan servis (dfa/dfm ringkas) dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang batas modul agar setiap subsistem dapat dirakit, diuji terpisah, dan diganti dengan cepat saat rusak.</p>
  <h4>Poin bahasan</h4><p>Prinsip dasar konektor modular, akses alat kunci, dan pemisahan unit berumur pendek (aus) dari unit inti (Bolton, 2019, Ch. 1.2; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>MTTR (Mean Time To Repair): waktu rata-rata untuk mendiagnosis, mengganti, dan memulihkan mesin yang rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target desain servis: modul cepat aus (roller, belt, sekering, relay) harus dapat diganti ≤15 menit tanpa membongkar rangka utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang panel driver dengan konektor pluggable terminal block memangkas waktu ganti driver dari 45 menit (melepas solder/12 kabel acak) menjadi 8 menit (-82%). Latihan: Jika mesin berhenti produksi bernilai Rp2 juta/jam, berapa penghematan per kejadian kerusakan? Kunci: Penghematan 37 menit = 0,617 jam × Rp2 juta = Rp1,23 juta/kejadian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis biaya manufaktur penuh atau DFA Boothroyd-Dewhurst secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mendukung kelayakan operasional dan pemeliharaan pada Bab 10 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyolder langsung kabel motor ke papan PCB utama sehingga penggantian satu motor rusak memaksa pembongkaran panel penuh.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur Keselamatan Dasar dan Interlock Perangkat Keras</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur keselamatan dasar dan interlock perangkat keras dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan fungsi henti darurat bekerja secara independen dari bug perangkat lunak atau macetnya mikrokontroler.</p>
  <h4>Poin bahasan</h4><p>Pemisahan jalur keselamatan perangkat keras (E-stop, relay pengaman, limit switch fisik) dari logika kontrol utama (Bolton, 2019, Ch. 1.5; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Fail-safe: kondisi aman default saat daya listrik hilang atau kabel kendali terputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas: sinyal E-stop wajib memutus suplai daya ke aktuator berbahaya secara langsung melalui kontak Normally Closed (NC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tombol E-stop NC memutus koil kontaktor daya 24 V motor sekaligus mengirim sinyal bacaan status ke GPIO MCU. Jika MCU hang, daya motor tetap terputus. Latihan: Mengapa tombol E-stop yang hanya dibaca oleh perangkat lunak berbahaya? Kunci: Bila firmware crash, deadlock, atau tersendat, perintah berhenti tidak akan dieksekusi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian standar keselamatan mesin ISO 13849 atau IEC 61508 penuh.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan strategi keandalan Bab 10 dan uji keselamatan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kabel E-stop sebagai Normally Open (NO) sehingga kabel putus membuat tombol mati tanpa peringatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Integrasi Mekanika dan Elektronika Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyatuan fisik elemen gerak mekanik dengan subsistem catu daya, driver aktuator, pengkabelan, dan manajemen panas.</p>
  <details>
  <summary><h3>A. Anggaran Daya Total, Arus Puncak, dan Catu Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anggaran daya total, arus puncak, dan catu daya dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsumsi daya nominal, puncak, dan faktor serempak untuk memilih catu daya tanpa memicu drop tegangan.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan daya beban kontinu vs intermiten, arus stall motor, dan pemilihan margin kapasitas PSU (Bolton, 2019, Ch. 9.9; Alciatore, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya total: P_total = Σ(P_kontinu,i) + k_sim · Σ(P_puncak,j), dengan k_sim = faktor keserempakan gerak (0,5-1,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tegangan: pastikan PSU mampu menahan arus lonjakan tanpa masuk ke mode proteksi hiccup atau shut-down.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 24 V memiliki MCU/sensor 12 W kontinu, 2 motor sumbu masing-masing 60 W nominal (120 W puncak), dan solenoid 24 W intermiten. Dengan k_sim = 0,7 untuk puncak: P = 12 + 0,7×(240) + 24 = 204 W; dengan margin 1,25× → PSU ≥255 W (pilih 24 V 15 A / 360 W). Latihan: Berapa persen cadangan daya PSU 360 W terhadap beban nominal kontinu 156 W? Kunci: (360-156)/360 = 56,7% cadangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian penyearah AC-DC internal catu daya.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis tegangan Bab 6C menuju manajemen kabel pada Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Hanya menjumlahkan daya nominal motor sehingga PSU drop saat kedua sumbu berakselerasi serentak.</p>
  </details>
  <details>
  <summary><h3>B. Pengkabelan, Penampang Kawat, dan Pemisahan Jalur EMI</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengkabelan, penampang kawat, dan pemisahan jalur emi dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ukuran kawat AWG/mm² yang aman dan menata rute kabel agar pulsa PWM tidak mengganggu sinyal sensor lemah.</p>
  <h4>Poin bahasan</h4><p>Kapasitas hantar arus kabel, jatuh tegangan maksimum (≤3% logika, ≤5% daya), serta pemisahan fisik jalur daya dan sinyal (Alciatore, 2019, Ch. 2; Bolton, 2019, Ch. 3.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Jatuh tegangan dua arah (pulang-pergi): V_drop = I · (2 · ρ · L / A), dengan ρ tembaga ≈ 0,0172 Ω·mm²/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rute: pisahkan kabel daya PWM dari kabel sensor analog ≥10 cm atau silangkan secara tegak lurus 90° bila wajib bertemu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel motor 24 V panjang L = 4 m, arus I = 8 A, penampang A = 1,5 mm². R_total = 2×0,0172×4/1,5 = 0,092 Ω, sehingga V_drop = 8×0,092 = 0,736 V (3,1% dari 24 V, aman). Latihan: Hitung V_drop jika penampang diperkecil menjadi 0,5 mm². Kunci: R = 0,275 Ω, V_drop = 2,20 V (9,2%, terlalu besar).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar instalasi gedung PLN/PUIL tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Mengamankan keutuhan sinyal dari sensor yang dibahas lebih mendalam pada Buku 51.</p>
  <h4>Kesalahan umum</h4><p>Mengikat kabel motor PWM dan kabel sensor load-cell dalam satu selongsong spiral rapat.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Termal pada Panel, Driver, dan Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada manajemen termal pada panel, driver, dan aktuator dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan panas buangan driver dan kumparan motor dapat dilepas agar suhu komponen tetap di bawah batas derating.</p>
  <h4>Poin bahasan</h4><p>Rugi konduksi MOSFET/driver, neraca panas kotak panel tertutup, dan perhitungan luas heatsink dasar (Alciatore, 2019, Ch. 3; Bolton, 2019, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan suhu tunak: ΔT = P_rugi · R_th, dengan R_th = resistansi termal (°C/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek suhu sambungan: T_j = T_amb + P_rugi · (R_jc + R_cs + R_sa) ≤ T_j,max (dengan margin aman ≥20 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver motor melepas P_rugi = 6 W di suhu lingkungan T_amb = 40 °C, dengan R_jc = 1,5 °C/W, R_cs = 0,5 °C/W, dan heatsink R_sa = 4,0 °C/W. Maka T_j = 40 + 6×6,0 = 76 °C (aman terhadap batas 125 °C). Latihan: Jika heatsink tidak dipasang (R_sa = 25 °C/W), berapa T_j? Kunci: 40 + 6×27 = 202 °C (gagal terbakar).</p>
  <h4>Batas Cakupan</h4><p>Simulasi CFD aliran udara kipas panel berada di rumpun Perpindahan Panas.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan keandalan jangka panjang pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panas pada suhu ruang 25 °C tanpa memperhitungkan suhu di dalam kabinet tertutup yang bisa mencapai 45-50 °C.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Arus Lebih, Polaritas Terbalik, dan Flyback Induktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada proteksi arus lebih, polaritas terbalik, dan flyback induktif dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi papan kontrol dari kerusakan listrik akibat lonjakan arus, kesalahan pasang daya, atau gaya gerak listrik balik.</p>
  <h4>Poin bahasan</h4><p>Pemilihan sekering/MCB, dioda flyback pada beban induktif (relay/solenoid), dan TVS/Schottky proteksi polaritas (Bolton, 2019, Ch. 3.3 &amp; Ch. 9.4).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi induktor: E_L = ½ · L · I² (J); tegangan kejut saat putus mendadak: V_L = -L · (dI/dt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan proteksi input: sekering cepat → proteksi polaritas terbalik → TVS peredam lonjakan → filter kapasitor bulk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koil solenoid L = 50 mH berarus I = 1,2 A menyimpan energi E_L = 0,5×0,05×1,44 = 0,036 J. Tanpa dioda flyback, pemutusan dalam 0,1 ms memicu lonjakan tegangan ~600 V yang merusak transistor driver. Latihan: Jika koil diganti L = 100 mH pada arus sama, berapa energi tersimpan? Kunci: 0,072 J (dua kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan proteksi petir bangunan atau koordinasi relai gardu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek keselamatan elektrik sebelum integrasi mekanik-kontrol Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda flyback terbalik (bias maju terhadap suplai) sehingga terjadi hubung singkat saat daya dinyalakan.</p>
  </details>
  <details>
  <summary><h3>E. Pemasangan Fisik Sensor dan Aktuator pada Struktur Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemasangan fisik sensor dan aktuator pada struktur mesin dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kaidah mekanik saat menempelkan komponen elektronik agar kebal terhadap getaran, ketidaksejajaran, dan debu.</p>
  <h4>Poin bahasan</h4><p>Kopling fleksibel poros motor-encoder, peredam getaran karet, serta orientasi kabel dengan lengkungan pelepasan regangan (strain relief) (Bolton, 2019, Ch. 8; Alciatore, 2019, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidaksejajaran poros: radial (offset sejajar) dan angular (sudut miring) yang memicu beban radial berlebih pada bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perakitan: pasang encoder pada dudukan bebas regangan, sisakan loop gerak (service loop) ≥3× radius tekuk minimum pada kabel bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel kontrol fleksibel berdiameter luar 6 mm dengan radius tekuk minimum 8×D tidak boleh ditekuk lebih tajam dari radius 48 mm pada drag-chain. Latihan: Berapa jarak minimum tinggi lengkungan drag-chain? Kunci: Diameter dalam lengkungan minimal 2×48 mm = 96 mm.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan katalog bantalan dan jenis kopling elastis secara rinci dipelajari di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bab 8 sekaligus prasyarat integrasi kontrol di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengikat kabel sensor kaku langsung ke bagian bergerak tanpa drag-chain sehingga inti tembaga patah setelah beberapa ribu siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Integrasi Kontrol dan Perangkat Lunak Tertanam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan dinamika fisik mesin dengan implementasi logika status, loop kendali waktu nyata, serta pemantauan galat di dalam mikrokontroler atau kontroler gerak.</p>
  <details>
  <summary><h3>A. Pemilihan Laju Sampling dan Disfungsi Aliasing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan laju sampling dan disfungsi aliasing dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi baca sensor dan eksekusi loop kendali agar dinamika penting tertangkap tanpa membebani prosesor.</p>
  <h4>Poin bahasan</h4><p>Teorema Nyquist sebagai batas bawah, aturan praktis f_s = 10-20× bandwidth loop tertutup, dan filter anti-aliasing (Alciatore, 2019, Ch. 8; Franklin et al., 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi Nyquist: f_N = f_s / 2; periode sampel: T_s = 1 / f_s (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penerapan praktis: pasang filter low-pass analog sebelum ADC dengan frekuensi potong f_c ≤ f_s / 4 untuk menekan noise tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem posisi meja memiliki bandwidth tertutup 15 Hz. Dengan aturan 20×, pilih f_s = 300 Hz (T_s = 3,33 ms) dan f_c anti-aliasing sekitar 75 Hz. Latihan: Jika sinyal getaran motor 220 Hz bocor tanpa filter ke sampler 300 Hz, di frekuensi alias mana ia muncul? Kunci: |300 - 220| = 80 Hz.</p>
  <h4>Batas Cakupan</h4><p>Penurunan transformasi Z dan desain filter IIR/FIR lengkap dibahas pada cabang Pemrosesan Sinyal dan Kendali Digital.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke implementasi pengkondisi sinyal pada Buku 51.</p>
  <h4>Kesalahan umum</h4><p>Memilih laju sampling 10 kHz untuk sistem suhu berkonstanta waktu 60 detik atau lupa memasang filter analog sebelum ADC.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Mesin Status Berhingga (Finite State Machine)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur mesin status berhingga (finite state machine) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengorganisasi mode operasi mesin (Init, Homing, Ready, Run, Pause, Fault) agar perilaku sistem selalu terprediksi.</p>
  <h4>Poin bahasan</h4><p>State, event pemicu, guard condition, aksi masuk/keluar, serta larangan transisi ilegal dalam kode mesin (Bolton, 2019, Ch. 10; Alciatore, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>FSM: model perilaku diskret dengan himpunan status terbatas S, input pemicu E, dan fungsi transisi δ(S, E).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) definisikan status aman default (INIT/FAULT), (2) gambar seluruh panah transisi, (3) pastikan tiap status punya jalur ke FAULT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari status RUN, event E_STOP atau OVERCURRENT wajib langsung berpindah ke FAULT dan mematikan PWM. Keluar dari FAULT tidak boleh langsung ke RUN, harus melalui RESET → HOMING → READY. Latihan: Berapa jumlah transisi minimum yang mengikat status PAUSE agar aman? Kunci: Tiga (RUN→PAUSE, PAUSE→RUN jika aman, PAUSE→FAULT saat darurat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bahasa UML lengkap atau verifikasi model formal matematis.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan strategi penanganan galat dan watchdog pada Subbab 9D.</p>
  <h4>Kesalahan umum</h4><p>Memakai variabel bendera boolean (flag) tersebar tanpa FSM sehingga dua mode berbahaya bisa aktif bersamaan.</p>
  </details>
  <details>
  <summary><h3>C. Loop Kendali Waktu Nyata, Anti-Windup, dan Saturasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada loop kendali waktu nyata, anti-windup, dan saturasi dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah ketidakstabilan akibat aktuator mencapai batas daya fisik saat error masih terakumulasi di suku integral.</p>
  <h4>Poin bahasan</h4><p>Efek windup integrator, metode clamping/back-calculation anti-windup, dan batasan laju perubahan perintah (slew-rate limiter) (Ogata, 2010, Ch. 8; Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Saturasi aktuator: kondisi u_aktual = clamp(u_hitung, u_min, u_max).</p>
  <h4>Rumus &amp; prosedur</h4><p>Logika anti-windup clamping sederhana: hentikan penambahan akumulator integral apabila output sudah saturasi dan tanda error sama dengan tanda saturasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver motor terbatas ±100% PWM. Saat beban macet 3 detik dengan error besar, integrator membengkak menjadi +450%. Saat macet lepas, motor melompat liar selama detik pertama hingga integral habis. Latihan: Sebutkan 1 pengaman tambahan selain anti-windup saat beban macet. Kunci: Deteksi error besar bertahan lama (following error timeout) untuk memicu FAULT.</p>
  <h4>Batas Cakupan</h4><p>Penalaan Ziegler-Nichols atau analisis Bode/Root-Locus dipelajari di cabang Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi uji langkah dan beban terganggu pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menulis algoritma PID di buku teks murni tanpa batas keluaran, batas laju, dan anti-windup.</p>
  </details>
  <details>
  <summary><h3>D. Watchdog Timer, Penanganan Galat, dan Fail-Safe Firmware</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada watchdog timer, penanganan galat, dan fail-safe firmware dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin perangkat lunak dapat mendeteksi kemacetan eksekusi sendiri dan membawa mesin ke kondisi aman.</p>
  <h4>Poin bahasan</h4><p>Penggunaan watchdog hardware, deteksi nilai ADC keluar rentang, timeout komunikasi bus, dan kode galat terstruktur (Alciatore, 2019, Ch. 7; Bolton, 2019, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Watchdog timer (WDT): pencacah perangkat keras independen yang me-reset MCU jika tidak di-refresh dalam jendela waktu T_wdt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penempatan refresh WDT: panggil refresh hanya di akhir siklus loop utama setelah semua cek kesehatan tugas dinyatakan hidup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika siklus kontrol berjalan tiap 10 ms dengan jitter maksimum 2 ms, tetapkan T_wdt = 50 ms. Saat program masuk infinite loop akibat bug, MCU otomatis reset dan pin PWM kembali ke kondisi aman (pull-down). Latihan: Mengapa me-refresh WDT di dalam timer interrupt adalah praktik buruk? Kunci: Meski loop utama sudah hang, timer interrupt bisa tetap jalan sehingga WDT tidak pernah mendeteksi macet.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup keamanan siber tingkat jaringan atau enkripsi firmware.</p>
  <h4>Keterkaitan</h4><p>Menopang arsitektur keselamatan perangkat keras Bab 7E dan analisis kegagalan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pin output penggerak motor mengambang (floating) selama proses reset atau boot awal MCU.</p>
  </details>
  <details>
  <summary><h3>E. Logging Data Ringan dan Diagnostik Waktu Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada logging data ringan dan diagnostik waktu nyata dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam variabel kunci secara efisien untuk memudahkan penalaan kontrol dan investigasi penyebab kegagalan di lapangan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan ring buffer di RAM, pencatatan berbasis peristiwa (event log), dan stempel waktu milidetik tanpa mengganggu loop cepat (Alciatore, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan memori log: M = N_sampel × ukuran_struct (byte).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi pemisahan: simpan data loop cepat ke ring buffer RAM dalam mikrodetik, kirim ke PC/SD card lewat tugas prioritas rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Merekam 5 variabel float (20 byte) ditambah timestamp uint32_t (4 byte) = 24 byte/sampel pada laju 200 Hz selama 10 detik butuh 24×200×10 = 48.000 byte (≈46,9 KB RAM). Latihan: Jika RAM bebas hanya 32 KB, berapa detik maksimum yang dapat direkam? Kunci: 32.768 / (24×200) = 6,82 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur basis data cloud atau analitik big-data IoT.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat bukti penting selama pengujian dan debug pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencetak teks printf panjang lewat UART lambat di tengah loop PID 1 kHz sehingga kontrol menjadi tidak stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Analisis Risiko, Keandalan, dan Mode Kegagalan Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengidentifikasi jalur kegagalan lintas domain memakai pendekatan FMEA ringkas serta teknik perambatan galat agar mesin aman dan tahan lama.</p>
  <details>
  <summary><h3>A. FMEA Lintas Domain untuk Sistem Mekatronik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fmea lintas domain untuk sistem mekatronik dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan mode kegagalan, dampak terhadap mesin, penyebab akar, dan tindakan deteksi dengan skor prioritas risiko.</p>
  <h4>Poin bahasan</h4><p>Pengisian tabel Failure Mode and Effects Analysis (FMEA): Severity (S), Occurrence (O), Detection (D), dan RPN = S×O×D (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>RPN = S × O × D, dengan setiap skor 1-10 (10 = paling parah/sering/sulit terdeteksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan mitigasi desain terlebih dahulu pada baris dengan RPN tertinggi atau skor Severity S ≥ 9 (risiko keselamatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mode gagal 'encoder lepas saat bergerak cepat' memiliki S=9, O=3, D=6 → RPN=162. Setelah ditambahkan cek timeout pulsa saat PWM aktif (D turun ke 2), RPN baru = 9×3×2 = 54 (-66,7%). Latihan: Jika S=10, O=1, D=2 (RPN=20), apakah tetap perlu ditinjau? Kunci: Ya, karena S=10 menyangkut potensi cedera manusia atau kerusakan fatal.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan FMEA tingkat desain dasar, bukan standar otomotif AIAG-VDA lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari desain proteksi Bab 8-9 menuju uji ketahanan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan nilai Severity (S) secara buatan di tabel hanya agar angka RPN terlihat kecil padahal bahaya fisiknya sama.</p>
  </details>
  <details>
  <summary><h3>B. Perambatan Kegagalan (Fault Propagation) Antar-Domain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perambatan kegagalan (fault propagation) antar-domain dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak bagaimana gangguan kecil di satu domain memicu kegagalan berantai pada domain lainnya.</p>
  <h4>Poin bahasan</h4><p>Contoh rantai sebab-akibat: aus bantalan mekanik → torsi naik → arus driver memuncak → suhu naik → shut-down termal atau reset MCU (Bolton, 2019, Ch. 1.3; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemutus rantai (barrier): batas arus, batas suhu, sekering, atau interlock perangkat lunak yang menahan rambatan galat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis 3 langkah: (1) titik pemicu awal, (2) gejala antara yang terukur sebelum rusak, (3) titik pemasangan alarm peringatan dini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada konveyor beban berat, gesekan sabuk naik 30% menaikkan arus motor dari 4,0 A ke 5,2 A. Menetapkan alarm pemeliharaan pada 4,8 A memberi waktu teknisi melumasi sebelum driver putus di 6,0 A. Latihan: Tentukan rasio margin peringatan dini dari contoh tersebut. Kunci: (6,0-4,8)/6,0 = 20% di bawah trip.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan fault propagation berbasis graf mendalam dan diagnostic observer dibahas lebih lanjut di Buku 51.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan pemasangan sensor pemantau kesehatan pada Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Hanya menangani gejala terakhir (misal menaikkan batas sekering) tanpa menyelidiki pemicu mekanik awalnya.</p>
  </details>
  <details>
  <summary><h3>C. Redundansi Selektif dan Deteksi Kegagalan Sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada redundansi selektif dan deteksi kegagalan sensor dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kapan penambahan sensor atau jalur cadangan sebanding dengan biaya untuk mencegah kegagalan tunggal.</p>
  <h4>Poin bahasan</h4><p>Konsep single point of failure (SPOF), pemeriksaan kewajaran sinyal (plausibility check), serta redundansi perangkat keras vs analitis (Bolton, 2019, Ch. 2; Fraden, 2016, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>SPOF: komponen tunggal yang jika gagal langsung melumpuhkan seluruh fungsi keselamatan atau misi utama mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kewajaran (plausibility): bandingkan pembacaan sensor dengan laju ubah fisik maksimum |Δy/Δt| ≤ v_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor suhu tangki air tiba-tiba melompat dari 42 °C ke 180 °C dalam 100 ms. Secara termal mustahil (laju maksimum 1 °C/s), sehingga perangkat lunak menandai sensor rusak. Latihan: Jika ada dua sensor posisi berbeda selisih lebih dari 2 mm (toleransi 0,5 mm), tindakan aman apa yang diambil? Kunci: Masuk status FAULT, hentikan gerak, minta inspeksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur triple modular redundancy (TMR) pesawat terbang.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung bagi skenario uji injeksi galat pada Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu sensor tunggal untuk batas posisi paling ujung tanpa pembatas mekanik keras (hard stop).</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Keandalan Seri Dasar dan Bottleneck Umur Pakai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi keandalan seri dasar dan bottleneck umur pakai dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang sukses gabungan beberapa subsistem yang terpasang seri untuk menemukan titik terlemah sistem.</p>
  <h4>Poin bahasan</h4><p>Model keandalan seri R_sys = Π R_i dan tingkat kegagalan λ_sys = Σ λ_i pada laju kegagalan konstan (Bolton, 2019, Ch. 1.7).</p>
  <h4>Definisi &amp; notasi</h4><p>R(t) = exp(-λ·t), dengan λ = 1/MTBF (kegagalan/jam) dan t = waktu operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan peningkatan: naikkan keandalan subsistem dengan nilai λ_i terbesar terlebih dahulu untuk dampak terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem seri terdiri dari PSU (R=0,98), kontroler (R=0,99), driver (R=0,97), dan motor+kabel (R=0,96). Keandalan total R_sys = 0,98×0,99×0,97×0,96 = 0,903 (90,3%). Latihan: Mana yang lebih menaikkan R_sys: menaikkan kontroler ke 0,999 atau motor+kabel ke 0,99? Kunci: Motor+kabel → 0,932 vs kontroler → 0,912.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai model seri dasar; analisis distribusi Weibull dan pemeliharaan terencana penuh berada di rumpun Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis kuantitatif keandalan sebelum implementasi prototipe di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira keandalan sistem gabungan sama dengan rata-rata keandalan komponennya, bukan hasil kalinya.</p>
  </details>
  <details>
  <summary><h3>E. Perancangan Degradasi Anggun (Graceful Degradation)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perancangan degradasi anggun (graceful degradation) dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan mode kerja terbatas saat subsistem non-kritis gagal agar mesin tetap aman atau dapat menyelesaikan siklus.</p>
  <h4>Poin bahasan</h4><p>Pemisahan kegagalan kritis (wajib henti segera) dan kegagalan minor (pindah ke mode lambat atau peringatan operator) (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Degradasi anggun: penurunan fungsi terkontrol yang mempertahankan keselamatan tanpa menghentikan paksa seluruh layanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks 3 tingkat respons: (1) Peringatan (lanjut penuh), (2) Terbatas/derating (turunkan kecepatan/daya), (3) Henti darurat (cabut daya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat sensor suhu heatsink driver mencapai 75 °C (batas mati 90 °C), kontroler menurunkan batas kecepatan menjadi 60% untuk menjaga produksi tetap berjalan tanpa merusak driver. Latihan: Termasuk tingkat mana bila sensor jarak belakang AGV mati di gudang? Kunci: Tingkat 2 (larang gerak mundur, izinkan gerak maju lambat) atau Tingkat 3 bila area sempit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem fault-tolerant penerbangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi FSM Bab 9B dan skenario validasi operasional Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mematikan mesin secara mendadak pada kegagalan lampu indikator LED yang sebenarnya tidak mengancam keselamatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Implementasi Prototipe dan Integrasi Bertahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu transisi dari desain di atas kertas menuju perakitan fisik di cabang kanan bawah V-model tanpa merusak komponen saat daya pertama kali dinyalakan.</p>
  <details>
  <summary><h3>A. Strategi Bring-Up Bertahap: Daya, Logika, Sensor, Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi bring-up bertahap: daya, logika, sensor, aktuator dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan penyalaan pertama secara disiplin agar hubung singkat atau kesalahan kabel terdeteksi sebelum kerusakan menjalar.</p>
  <h4>Poin bahasan</h4><p>Prosedur power-on tanpa IC/beban, uji rel tegangan, upload firmware minimal, uji baca sensor, lalu uji aktuator bertahap (Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Current-limited PSU: catu daya laboratorium dengan batas arus terprogram untuk mencegah terbakarnya jalur PCB saat bring-up.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan 5 tahap: (1) cek kontinuitas tanpa daya, (2) nyalakan PSU terbatas 0,1 A, (3) ukur 3,3 V/5 V/24 V, (4) uji sensor pasif, (5) aktifkan aktuator tanpa beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat bring-up driver 24 V pertama kali, batas arus PSU disetel 0,5 A. Bila arus langsung mentok 0,5 A dan tegangan jatuh ke 2 V, ada hubung singkat yang bisa dilacak tanpa membakar MOSFET. Latihan: Mengapa aktuator wajib diuji lepas dari beban mekanik terlebih dahulu? Kunci: Agar kesalahan arah putaran atau polaritas sensor tidak menabrakkan mekanik ke ujung langkah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan teknik penyolderan SMD atau penggunaan osiloskop lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik balik cabang kanan V-model dari Bab 3A menuju pengujian sistem Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghubungkan baterai berarus tinggi atau PSU 30 A pada PCB baru tanpa uji kontinuitas terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Subsistem Satu per Satu (Bottom-Up Assembly)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada integrasi subsistem satu per satu (bottom-up assembly) dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan modul yang sudah terverifikasi mandiri secara bertahap agar sumber masalah baru langsung terisolasi.</p>
  <h4>Poin bahasan</h4><p>Prinsip satu perubahan besar pada satu waktu, verifikasi antarmuka ICD di setiap langkah penggabungan (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline kerja: kondisi sistem terakhir yang diketahui berjalan baik sebelum modul berikutnya dihubungkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan integrasi: (1) rangka + penggerak manual, (2) motor + driver, (3) sensor homing + limit switch, (4) loop kendali, (5) HMI/komunikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika encoder dipasang dan arah gerak terbalik (positive feedback, motor lari cepat), karena langkah sebelumnya sudah teruji, tim langsung tahu masalah hanya terletak pada polaritas fase A/B encoder. Latihan: Berapa variabel baru yang ideal diuji setiap kali langkah integrasi naik? Kunci: Satu modul/antarmuka utama agar isolasi galat cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak lini perakitan massal di pabrik.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kontrak antarmuka Bab 7C dan mendahului uji terintegrasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Merakit seluruh rangka, semua motor, seluruh kabel, dan seluruh firmware sekaligus lalu menyalakannya pertama kali.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi Awal Sensor dan Pengenalan Parameter Fisik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kalibrasi awal sensor dan pengenalan parameter fisik dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur offset nol, faktor skala, dan arah gerak sebenarnya untuk menyamakan model dengan perangkat keras nyata.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi titik nol (homing/tare), skala dua titik, dan pengujian gesekan awal serta batas langkah (Bolton, 2019, Ch. 6.8; Fraden, 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Offset b: nilai bacaan saat masukan fisik nol. Gain/skala m: rasio perubahan keluaran terhadap masukan sejati (y = m·x + b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi 2 titik: ukur keluaran y_1 pada beban acuan x_1 dan y_2 pada x_2, lalu hitung m = (y_2-y_1)/(x_2-x_1) dan b = y_1 - m·x_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor berat membaca y_1 = 210 pada beban x_1 = 0 kg dan y_2 = 1.210 pada x_2 = 5 kg. Maka m = 200 hitungan/kg dan b = 210; sehingga bacaan 710 berarti (710-210)/200 = 2,50 kg. Latihan: Hitung kesalahan jika offset diabaikan. Kunci: 710/200 = 3,55 kg (meleset +1,05 kg atau +42%).</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi multi-titik non-linier polinomial mendalam dibahas pada Buku 51.</p>
  <h4>Keterkaitan</h4><p>Memastikan akurasi pembacaan sebelum verifikasi performa Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sensitivitas di lembar data selalu persis tanpa menguji unit fisik yang terpasang.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Perakitan dan Kendali Revisi Hardware-Firmware</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dokumentasi perakitan dan kendali revisi hardware-firmware dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat versi mekanik, revisi PCB, dan tag versi firmware yang kompatibel agar hasil uji selalu dapat diulang.</p>
  <h4>Poin bahasan</h4><p>Pasangan kompatibilitas HW-FW (misal Mech v1.2 + PCB v2.0 + FW v1.4.1), catatan perubahan jumper/kabel, dan foto dokumentasi (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline konfigurasi: kombinasi versi perangkat keras dan perangkat lunak yang terikat pada satu laporan uji tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penomoran semantik untuk firmware (Major.Minor.Patch) dan cetak stiker revisi pada setiap papan PCB serta rangka prototipe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil uji menunjukkan akurasi ±0,02 mm dicapai oleh Mech v1.1 + PCB v1.0 + FW v1.2.3. Saat PCB v1.1 menukar pin dir motor, FW v1.2.3 tidak lagi kompatibel dan harus naik ke v1.3.0. Latihan: Mengapa menyimpan foto orientasi konektor itu penting? Kunci: Mencegah salah pasang terbalik saat teknisi membongkar unit untuk perawatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem ERP/PLM skala perusahaan besar.</p>
  <h4>Keterkaitan</h4><p>Mendukung penelusuran bukti pada laporan verifikasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan banyak berkas kode bernama final_revisi_baru tanpa keterkaitan dengan versi perangkat keras.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pra-Pengujian Sistem Penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa pra-pengujian sistem penuh dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan keamanan fisik, ketersediaan alat ukur, dan prosedur penghentian sebelum sistem dijalankan pada kapasitas penuh.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan torsi baut utama, pelindung komponen berputar, fungsi E-stop, dan kesiapan pencatat data (Bolton, 2019, Ch. 6.7; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-flight checklist: daftar verifikasi wajib sebelum setiap sesi uji berdaya tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga verifikasi wajib sebelum run: (1) uji tekan E-stop benar memutus daya motor, (2) area gerak bebas penghalang, (3) batas arus PSU/driver aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum menguji meja XY pada kecepatan puncak 1,5 m/s, operator menekan E-stop saat gerak lambat 0,1 m/s dan memastikan jarak henti ≤15 mm tanpa geseran liar. Latihan: Sebutkan satu alat ukur yang wajib terhubung saat uji beban penuh perdana. Kunci: Amperemeter/power analyzer (atau kamera termal/termokopel pada driver).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen K3 pabrik atau SOP operasi mesin industri.</p>
  <h4>Keterkaitan</h4><p>Membuka pintu menuju seluruh rangkaian verifikasi dan validasi pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melewati pemeriksaan kekencangan baut kopling dan pelindung transparan hanya karena uji singkat dirasa sepele.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Verifikasi, Validasi, dan Uji Penerimaan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup cabang kanan V-model dengan menyusun prosedur uji terukur, uji injeksi gangguan, uji ketahanan, dan bukti penerimaan pelanggan.</p>
  <details>
  <summary><h3>A. Perencanaan Skenario Uji dari Persyaratan (RTM ke Test Case)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perencanaan skenario uji dari persyaratan (rtm ke test case) dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan setiap baris matriks persyaratan menjadi kasus uji objektif dengan kriteria lulus/gagal yang jelas.</p>
  <h4>Poin bahasan</h4><p>Struktur Test Case: ID, Prasyarat, Langkah Uji, Input Stimulus, Hasil Diharapkan (± toleransi), dan Bukti Rekaman (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Test Case: dokumen prosedur terulang yang memungkinkan dua penguji berbeda memperoleh putusan lulus/gagal yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimal 1 Test Case per persyaratan kritis, plus pengujian titik batas (minimum, nominal, maksimum).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persyaratan 'akurasi posisi ±0,10 mm pada rentang 0-300 mm' diuji pada posisi 0, 50, 150, 250, dan 300 mm masing-masing 10 kali dari dua arah (mendekati naik dan turun). Latihan: Mengapa pengujian harus dilakukan dari dua arah? Kunci: Untuk mengungkap efek backlash mekanik atau histeresis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerangka uji otomatis perangkat lunak CI/CD.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan RTM pada Bab 3E dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menulis hasil uji sebagai 'tampak baik' atau 'sudah jalan' tanpa mencantumkan angka ukur dan nilai toleransi.</p>
  </details>
  <details>
  <summary><h3>B. Uji Respons Dinamis, Akurasi, dan Repeatabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji respons dinamis, akurasi, dan repeatabilitas dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kualitas gerak sistem mekatronik nyata menggunakan uji langkah, kecepatan mantap, dan pengulangan siklus.</p>
  <h4>Poin bahasan</h4><p>Pengukuran rise time, overshoot, settling time, galat tunak, serta perhitungan standar deviasi repeatabilitas ISO 9283 ringkas (Ogata, 2010, Ch. 5; Bolton, 2019, Ch. 6.8).</p>
  <h4>Definisi &amp; notasi</h4><p>Repeatabilitas sederhana: RP = 3 · σ_posisi (mencakup ~99,7% sebaran acak bila terdistribusi normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata x̄ = (1/n)Σx_i, galat akurasi e = |x̄ - x_target|, dan standar deviasi sampel σ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Target posisi 100,00 mm diuji 5 kali menghasilkan [99,96; 100,02; 99,98; 100,04; 100,00] mm. Rata-rata x̄ = 100,00 mm (akurasi 0,00 mm), σ = 0,032 mm, sehingga RP = 3×0,032 = 0,095 mm. Latihan: Jika seluruh hasil bergeser +0,20 mm menjadi rata-rata 100,20 mm, berapa akurasi dan repeatabilitasnya? Kunci: Galat akurasi 0,20 mm, repeatabilitas tetap 0,095 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup metrik uji gerak 1D dasar, bukan kalibrasi volumetrik laser tracker 6-DOF.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan logging data Bab 9E untuk bukti terukur.</p>
  <h4>Kesalahan umum</h4><p>Menghapus 1 data outlier ekstrem tanpa mencatat penyebabnya di laporan pengujian.</p>
  </details>
  <details>
  <summary><h3>C. Uji Gangguan, Injeksi Galat, dan Keamanan E-Stop</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji gangguan, injeksi galat, dan keamanan e-stop dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketahanan sistem terhadap kejadian tidak normal: beban kejut, kabel sensor lepas, catu daya drop, dan henti darurat.</p>
  <h4>Poin bahasan</h4><p>Prosedur fault injection aman, pengukuran waktu henti E-stop, dan verifikasi perilaku pemulihan tanpa gerakan liar (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Fault injection: pemberian gangguan terkendali untuk memastikan deteksi dan mekanisme fail-safe bekerja sesuai kontrak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skenario minimum 4 uji: (1) cabut konektor sensor posisi, (2) tahan beban sesaat (stall), (3) tekan E-stop saat kecepatan puncak, (4) matikan lalu nyalakan daya mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konveyor bergerak 0,8 m/s saat E-stop ditekan; daya terputus dalam 15 ms dan sabuk berhenti dalam jarak 160 mm (waktu henti 0,40 s). Latihan: Apakah syarat 'jarak henti ≤200 mm' terpenuhi dan berapa perlambatan rata-ratanya? Kunci: Terpenuhi (160 ≤ 200 mm); a = v/t = 0,8/0,40 = 2,0 m/s².</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji kepatuhan EMC laboratorium terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi kontrak fail-safe Bab 7C dan analisis FMEA Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah menguji fungsi cabut kabel sensor karena menganggap sistem akan selalu dalam kondisi ideal.</p>
  </details>
  <details>
  <summary><h3>D. Uji Ketahanan (Burn-In) dan Stabilitas Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji ketahanan (burn-in) dan stabilitas termal dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan sistem secara kontinu selama berjam-jam untuk mengungkap cacat awal (infant mortality) dan kenaikan suhu tunak.</p>
  <h4>Poin bahasan</h4><p>Konsep kurva bathtub (kegagalan awal), pemantauan suhu driver/motor hingga mencapai keseimbangan termal (ΔT kurang dari 1 °C/jam) (Bolton, 2019, Ch. 6.7; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi tunak termal: saat suhu seluruh komponen kritis berubah kurang dari 1 °C selama 60 menit berturut-turut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Durasi burn-in dasar prototipe: 4-8 jam kontinu pada profil siklus kerja nominal ditambah pencatatan suhu setiap 15 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suhu driver naik dari 32 °C (t=0) → 52 °C (t=1 jam) → 61 °C (t=2 jam) → 63 °C (t=3 jam) → 63,5 °C (t=4 jam). Suhu tunak tercapai sekitar 63,5 °C (aman di bawah batas 75 °C). Latihan: Jika suhu masih naik 5 °C/jam di jam ke-4, apakah uji boleh dihentikan? Kunci: Tidak boleh; lanjutkan pemantauan hingga mencapai tunak atau batas bahaya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji umur dipercepat (HALT/HAST) berskala ruang lingkungan khusus.</p>
  <h4>Keterkaitan</h4><p>Menutup validasi termal yang dimulai pada Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menguji mesin hanya 2 menit lalu menyimpulkan sistem aman untuk bekerja 8 jam nonstop di pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Laporan Uji Terima (FAT/SAT) dan Serah Terima Produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada laporan uji terima (fat/sat) dan serah terima produksi dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun paket dokumentasi akhir yang merangkum status seluruh persyaratan, deviasi yang disetujui, dan kesiapan operasi.</p>
  <h4>Poin bahasan</h4><p>Struktur laporan FAT (pabrik pembuat) dan SAT (lokasi pengguna), daftar punch-list cacat minor, serta persetujuan rilis (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Punch list: daftar temuan minor terbuka yang tidak menghalangi keselamatan, disertai pemilik dan tenggat perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Paket rilis lengkap berisi 4 berkas: (1) RTM terisi, (2) gambar/BOM final, (3) kode/firmware ter-tag, (4) panduan operasi &amp; perawatan ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 30 uji penerimaan FAT, 28 lulus penuh dan 2 temuan minor (label konektor miring, bahasa HMI belum baku) dicatat di punch-list dengan tenggat 5 hari kerja sebelum pengiriman. Latihan: Mengapa cacat pada fungsi E-stop tidak boleh masuk punch-list? Kunci: Cacat keselamatan adalah syarat gagal kritis (blocker) yang wajib diperbaiki sebelum rilis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses hukum kontrak pengadaan barang industri.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan siklus penuh V-model dan menyiapkan materi pendalaman kesalahan umum pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan mesin kepada pengguna akhir tanpa daftar suku cadang aus dan panduan kode galat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum Integrasi Mekatronik dan Cara Menghindarinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kegagalan nyata yang paling sering terjadi saat menggabungkan mekanika, elektronika, dan kendali di industri maupun proyek kampus.</p>
  <details>
  <summary><h3>A. Salah Menetapkan Batas Cakupan dan Overspecification</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada salah menetapkan batas cakupan dan overspecification dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dampak penambahan fitur yang tidak diminta terhadap biaya, waktu, dan stabilitas desain.</p>
  <h4>Poin bahasan</h4><p>Gejala feature creep, penambahan margin bertumpuk, dan cara mengembalikan fokus ke persyaratan wajib (Shetty &amp; Kolk, 2011, Ch. 1; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Feature creep: pembengkakan fitur tanpa pembaruan anggaran daya, ruang, waktu, maupun jadwal uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji saringan cepat untuk setiap fitur baru: apakah mengubah Must-have? Jika tidak, simpan ke backlog versi 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambah layar sentuh 7 inci dan Wi-Fi pada penyortir baut sederhana menaikkan BOM sebesar Rp850 ribu dan menambah 3 minggu firmware padahal pengguna cukup butuh 2 tombol dan indikator LED. Latihan: Hitung persentase kenaikan biaya bila BOM awal Rp1,7 juta. Kunci: +50%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi produk bisnis atau pemasaran.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali disiplin persyaratan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih komponen terlalu mahal 'untuk jaga-jaga' sehingga produk tidak lagi layak secara ekonomi.</p>
  </details>
  <details>
  <summary><h3>B. Konflik Grounding, Noise EMI, dan Reset Acak Mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konflik grounding, noise emi, dan reset acak mikrokontroler dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis penyebab MCU sering reset sendiri tepat saat aktuator atau relay berdaya tinggi aktif.</p>
  <h4>Poin bahasan</h4><p>Masalah ground loop, kopling kapasitif kabel PWM, kekurangan kapasitor decoupling, dan teknik star-grounding (Alciatore, 2019, Ch. 2; Bolton, 2019, Ch. 3.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Star grounding: menyatukan titik balik ground logika dan ground daya di satu titik referensi utama dekat catu daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnostik 4 urutan: (1) pisahkan jalur balik arus motor dari GND sensor, (2) pasang dioda flyback/snubber, (3) tambah kapasitor bulk 470-1.000 μF dekat driver, (4) uji ulang pakai osiloskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus balik motor 10 A yang melewati jalur GND PCB tipis 0,08 Ω menimbulkan lonjakan tegangan GND sebesar 0,8 V, cukup untuk mengacaukan pembacaan ADC 3,3 V sebesar 24%. Latihan: Berapa error pembacaan dalam hitungan ADC 12-bit (0-4095)? Kunci: 0,242 × 4095 ≈ 992 hitungan.</p>
  <h4>Batas Cakupan</h4><p>Perancangan filter EMI ruang anechoic berada di bidang Teknik Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat praktik pengkabelan pada Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jalur ground sensor analog presisi secara seri di ujung jalur ground motor.</p>
  </details>
  <details>
  <summary><h3>C. Ketidaksesuaian Inersia Beban dan Motor (Mismatch)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ketidaksesuaian inersia beban dan motor (mismatch) dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa rasio inersia beban terhadap rotor motor yang terlalu besar menurunkan performa kontrol posisi.</p>
  <h4>Poin bahasan</h4><p>Pengaruh rasio inersia R_J = J_beban / J_motor dan penggunaan gearbox sebagai penyesuai impedansi mekanik (Bolton, 2019, Ch. 8.5 &amp; Ch. 9.9; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia terpantul ke poros motor melalui rasio gigi N: J_ref = J_beban / N².</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan praktis gerak presisi: jaga rasio J_ref / J_motor ≤ 10 (ideal ≤ 5 untuk akselerasi tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban berinersia J_beban = 4×10⁻³ kg·m² digerakkan motor J_motor = 2×10⁻⁵ kg·m² (rasio 200:1, sangat sulit ditala). Dengan gearbox N = 10, J_ref turun menjadi 4×10⁻⁵ kg·m², sehingga rasio baru 2:1 (ideal). Latihan: Hitung rasio bila gearbox hanya N = 5. Kunci: J_ref = 1,6×10⁻⁴ kg·m², rasio = 8:1 (masih layak).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan kekuatan gigi dan umur bantalan gearbox.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis trade-off mekanik Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Memilih gearbox berdasarkan kecepatan saja tanpa menghitung penurunan kuadratik inersia (1/N²).</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan Berlebihan pada Koreksi Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ketergantungan berlebihan pada koreksi perangkat lunak dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan batas di mana algoritma kontrol tidak mampu lagi menutupi cacat fisik mekanik atau elektronik.</p>
  <h4>Poin bahasan</h4><p>Kasus backlash berat, kabel longgar, rangka bergetar rendah, serta saturasi sensor ADC yang tidak dapat diselamatkan kode (Alciatore, 2019, Ch. 11; Åström &amp; Murray, 2021, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Saturasi pengukuran: kondisi sinyal masukan melampaui rentang maksimum sensor/ADC sehingga informasi puncak terpotong (clipping).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji realitas: perbaiki fisik lebih dahulu bila sinyal terpotong, mekanik longgar secara acak, atau tegangan suplai drop lebih dari 10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Load cell 5 kg diberi beban 8 kg sehingga keluaran ADC terkunci pada 4.095. Tidak ada algoritma filter atau Kalman yang dapat menebak apakah bebannya 5,5 kg atau 8 kg. Latihan: Berapa nilai kapasitas load cell yang aman jika beban puncak 8 kg dengan margin 1,5×? Kunci: ≥12 kg (pilih 15 kg atau 20 kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma estimasi state tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas substitusi lintas domain Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Terus menala ulang konstanta PID selama berhari-hari pada baut kopling motor yang ternyata kendor.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan Pemeliharaan dan Aksesibilitas Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengabaikan pemeliharaan dan aksesibilitas lapangan dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah desain yang sukses di meja lab tetapi mustahil dirawat atau dikalibrasi ulang oleh teknisi lapangan.</p>
  <h4>Poin bahasan</h4><p>Masalah pengikatan kabel tanpa label, baut tertutup rangka, serta absennya titik uji tegangan (test point) (Bolton, 2019, Ch. 1.2; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Test point (TP): pin atau bantalan uji mudah dijangkau untuk memeriksa rel 5 V, 24 V, dan sinyal sensor dengan multimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek 3 pertanyaan servis: dapatkah sekering diganti tanpa membuka casing belakang? Apakah setiap kabel diberi label? Apakah kode galat menjelaskan lokasi?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang 4 test point (GND, 3V3, 5V, 24V) di tepi PCB menambah biaya kurang dari Rp2.000 namun menghemat 20 menit diagnosis setiap kali ada gangguan daya. Latihan: Sebutkan 1 label wajib di samping konektor catu daya. Kunci: Tegangan nominal, polaritas (+ / -), dan batas arus maksimum (misal '24V DC, maks 10A').</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem CMMS manajemen perawatan pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali konsep modularitas Bab 7D dan penutupan Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Menutup semua akses kalibrasi sensor di balik panel berpaku keling.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Evaluasi Performa, Biaya, dan Kelayakan Teknis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metrik evaluasi objektif untuk menilai apakah rancangan mekatronik tidak hanya berfungsi secara teknis tetapi juga efisien dan ekonomis.</p>
  <details>
  <summary><h3>A. Anggaran Biaya Material (BOM) per Domain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anggaran biaya material (bom) per domain dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur biaya komponen mekanik, elektrik, sensor, aktuator, dan fabrikasi secara transparan.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan BOM per subsistem, identifikasi 20% komponen penyumbang 80% biaya (analisis Pareto biaya) (Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>BOM (Bill of Materials): daftar lengkap komponen, jumlah, spesifikasi, dan harga satuan per unit produk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pangsa biaya domain: p_d = (C_d / C_total) × 100% untuk mengarahkan fokus efisiensi ke pos terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Total BOM mesin meja XY Rp4.000.000 terdiri dari mekanik/rel Rp1.600.000 (40%), motor/driver Rp1.200.000 (30%), PSU/panel Rp600.000 (15%), sensor/MCU Rp600.000 (15%). Memangkas harga MCU 50% hanya menghemat 7,5% total, sedangkan optimasi mekanik 25% menghemat 10%. Latihan: Berapa penghematan rupiah jika mekanik ditekan 20%? Kunci: Rp320.000/unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan overhead pabrik, pajak, atau biaya pemasaran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi matriks keputusan biaya pada Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan biaya kecil namun banyak seperti baut stainless, konektor berpelindung, dan klem kabel ke dalam BOM.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Energi Total dari Sumber ke Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada efisiensi energi total dari sumber ke beban dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi berantai setiap tahap konversi daya agar pemborosan energi mudah dilacak.</p>
  <h4>Poin bahasan</h4><p>Perkalian efisiensi berantai η_total = η_PSU · η_driver · η_motor · η_transmisi (Bolton, 2019, Ch. 8 &amp; Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi berantai: rasio daya kerja mekanik akhir terhadap daya listrik AC dari jala-jala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tahap terlemah dengan menghitung selisih (1 - η_i) terbesar; setiap perbaikan pada tahap tersebut langsung menaikkan η_total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: η_PSU = 0,88, η_driver = 0,92, η_motor = 0,82, η_leadscrew = 0,45 → η_total = 0,299 (29,9%). Jika leadscrew diganti ballscrew (0,90), η_total melonjak menjadi 0,597 (59,7%, dua kali lipat). Latihan: Untuk beban mekanik 90 W, berapa daya listrik AC yang dibutuhkan pada kedua kasus? Kunci: Leadscrew = 301 W; ballscrew = 151 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit energi gedung atau kualitas faktor daya harmonisa PLN.</p>
  <h4>Keterkaitan</h4><p>Meneruskan neraca daya Bab 1B dan Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan atau merata-ratakan efisiensi setiap blok alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>C. Indikator Kecepatan Produksi (Cycle Time dan Throughput)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada indikator kecepatan produksi (cycle time dan throughput) dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu satu siklus gerak lengkap dan kapasitas keluaran jam-an untuk menilai kecukupan desain.</p>
  <h4>Poin bahasan</h4><p>Pemecahan cycle time menjadi waktu gerak, waktu tunggu stabilisasi (settling), dan waktu proses/aktuasi (Bolton, 2019, Ch. 1.7; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Throughput: laju keluaran unit/jam = 3.600 / t_siklus (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi bottleneck dengan memperpendek segmen waktu terlama pada diagram urutan siklus (Gantt mikro).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu siklus mesin pengisi terdiri dari gerak masuk 1,2 s + stabilisasi 0,3 s + pengisian 2,5 s + keluar 1,0 s = 5,0 s. Throughput ideal = 3.600/5,0 = 720 botol/jam. Latihan: Jika waktu pengisian dipotong menjadi 1,5 s, berapa throughput baru? Kunci: t_siklus = 4,0 s → 900 botol/jam (+25%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyeimbangan lini banyak mesin (line balancing).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan performa dinamis Bab 12B dengan kebutuhan pengguna di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu gerak teoritis motor tanpa memasukkan jeda debounce sensor dan stabilisasi mekanik.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Risiko Rantai Pasok dan Ketersediaan Komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada analisis risiko rantai pasok dan ketersediaan komponen dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi ketergantungan pada satu komponen langka (single-source) agar produksi dan perawatan tidak terhenti.</p>
  <h4>Poin bahasan</h4><p>Evaluasi waktu tunggu (lead time), siklus hidup komponen (status aktif vs EOL), dan kesiapan substitusi pin-compatible (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>EOL (End of Life): pemberitahuan resmi pabrikan bahwa komponen akan dihentikan produksinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai komponen kritis ber-lead time lebih dari 8 minggu atau hanya memiliki 1 pemasok sebagai risiko rantai pasok tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor tekanan khusus memiliki lead time 16 minggu dari 1 pemasok. Merancang dudukan mekanik dan penguat sinyal agar mendukung 2 merek standar (lead time 2 minggu) melindungi jadwal perakitan. Latihan: Jika pemakaian 50 unit/bulan dan lead time 2 bulan, berapa stok pengaman minimum dasar (tanpa variabilitas)? Kunci: 100 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup strategi pengadaan korporasi atau negosiasi harga kontrak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan keandalan pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih komponen dari stok obral tanpa memeriksa apakah masih diproduksi 5 tahun ke depan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kelayakan Prototipe Sebelum Naik Skala</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan kelayakan prototipe sebelum naik skala dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan skor performa, biaya, energi, dan ketersediaan komponen ke dalam keputusan siap lanjut ke tahap produksi kecil.</p>
  <h4>Poin bahasan</h4><p>Daftar gerbang Go/No-Go kelayakan: pemenuhan spesifikasi wajib, margin biaya, kesiapan dokumentasi, dan kemudahan servis (VDI 2206, 2021; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Pilot run: produksi percobaan skala kecil (misal 5-20 unit) untuk menguji konsistensi perakitan sebelum mass production.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi 4 pilar (0-100%): Teknis (100% wajib kritis), Biaya (≤ anggaran BOM), Energi/Termal (margin ≥15 °C), Rantai pasok (tidak ada EOL).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prototipe lolos semua 24 uji kritis (100%), BOM Rp3,85 juta (anggaran Rp4,0 juta), suhu driver 62 °C (batas 80 °C), namun 1 IC driver berstatus EOL → status 'Go bersyarat' (revisi pengganti IC sebelum pilot run). Latihan: Hitung persentase selisih biaya terhadap anggaran. Kunci: -Rp150.000 atau 3,75% di bawah anggaran.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perencanaan modal investasi cetakan injeksi massal.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian evaluasi analitis dan menyiapkan pembaca masuk ke latihan serta studi kasus Bab 15-18.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan prototipe langsung ke produksi massal tanpa melakukan pilot run skala kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Terapan: Perumusan Kebutuhan dan Trade-Off</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca mempraktikkan langsung perhitungan neraca energi, penulisan kontrak antarmuka, dan matriks keputusan pada kasus mini lintas domain.</p>
  <details>
  <summary><h3>A. Latihan Merumuskan Spesifikasi Mesin Sortir Mini</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan merumuskan spesifikasi mesin sortir mini dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar persyaratan terukur dari narasi kebutuhan pengguna untuk konveyor sortir paket ringan.</p>
  <h4>Poin bahasan</h4><p>Penerjemahan narasi menjadi persyaratan fungsional, non-fungsional, kendala, dan kriteria uji yang terukur (VDI 2206, 2021; Bolton, 2019, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Paket target: massa 0,2-2,0 kg, ukuran 100-300 mm, laju 30 paket/menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pola kalimat baku Bab 5A dan lampirkan metode uji untuk setiap baris persyaratan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laju 30 paket/menit berarti t_siklus ≤ 2,0 detik/paket; jika panjang jarak antar-paket minimal 0,4 m dan panjang paket 0,3 m, maka kecepatan konveyor minimum v = 0,7/2,0 = 0,35 m/s. Latihan: Tulis 1 persyaratan keselamatan terukur untuk pintu akses area sortir. Kunci: 'Pembukaan pintu pelindung harus memutus daya aktuator pendorong dalam waktu ≤50 ms dan menampilkan status DOOR_OPEN'.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perumusan spesifikasi, bukan detail desain mekanik pendorong.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung konsep Bab 3E dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan kecepatan konveyor tanpa menyisakan celah jarak antar-paket untuk proses sensor dan diverter.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Neraca Daya dan Pemilihan Catu Daya 24 V</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan neraca daya dan pemilihan catu daya 24 v dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban daya nominal, puncak, jatuh tegangan kabel, dan kapasitas PSU pada sistem 2 sumbu.</p>
  <h4>Poin bahasan</h4><p>Kombinasi beban kontinu, intermiten, faktor keserempakan, dan verifikasi penampang kawat (Alciatore, 2019, Ch. 2; Bolton, 2019, Ch. 9.9).</p>
  <h4>Definisi &amp; notasi</h4><p>Beban: MCU+sensor 10 W, 2 motor @ 48 W nominal (96 W puncak), katup 18 W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya puncak terkombinasi dengan k_sim = 0,75, lalu terapkan margin 1,25×.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: P_gab = 10 + 0,75×(192) + 18 = 172 W. Dengan margin 1,25× → P_PSU ≥ 215 W (pilih PSU 24 V 10 A / 240 W). Latihan: Jika kabel utama 3 m memakai kawat 0,75 mm² (ρ = 0,0172 Ω·mm²/m) pada arus nominal 5,17 A, hitung jatuh tegangan pulang-pergi. Kunci: R = 2×0,0172×3/0,75 = 0,138 Ω; V_drop = 5,17×0,138 = 0,71 V (2,96%, batas aman ≤3-5%).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas sisi sekunder DC 24 V.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus Bab 6C dan Bab 8A-8B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panjang kabel pulang sehingga jatuh tegangan terhitung hanya separuh nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Matriks Keputusan: Stepper vs Servo BLDC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan matriks keputusan: stepper vs servo bldc dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua teknologi penggerak menggunakan pembobotan lintas domain dan analisis sensitivitas.</p>
  <h4>Poin bahasan</h4><p>Pengisian skor berbasis data torsi, akurasi, efisiensi panas, biaya, dan kerumitan tuning (Shetty &amp; Kolk, 2011, Ch. 1; Bolton, 2019, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot dasar: biaya (0,30), akurasi/umpan balik (0,30), efisiensi (0,20), kemudahan integrasi (0,20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sensitivitas dengan menggeser bobot biaya ±0,10 untuk melihat titik balik keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Stepper open-loop (skor: 5, 3, 2, 5) → 1,50+0,90+0,40+1,00 = 3,80. Servo BLDC (skor: 2, 5, 5, 3) → 0,60+1,50+1,00+0,60 = 3,70. Stepper menang tipis untuk beban ringan berbiaya rendah. Latihan: Hitung skor keduanya jika bobot efisiensi naik menjadi 0,30 dan biaya turun menjadi 0,20. Kunci: Stepper = 3,50; Servo = 4,00 (Servo unggul).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penalaan parameter loop dalam servo drive.</p>
  <h4>Keterkaitan</h4><p>Menguji keterampilan evaluasi dari Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga motor saja tanpa memasukkan harga driver dan kabel encoder.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Menyusun Kontrak Antarmuka (ICD) Sensor-MCU</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan menyusun kontrak antarmuka (icd) sensor-mcu dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan tabel antarmuka ringkas antara sensor limit switch, encoder inkremental, dan papan kontrol.</p>
  <h4>Poin bahasan</h4><p>Penetapan level tegangan, resistor pull-up/down, polaritas logika aktif, frekuensi maksimum, dan perilaku saat kabel putus (Alciatore, 2019, Ch. 7; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Encoder: 1.000 PPR kuadratur (4× = 4.000 hitungan/putaran) pada kecepatan maksimum 1.200 rpm (20 putaran/detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi pulsa maksimum per kanal f_max = PPR × (rpm / 60) dan total tepi kuadratur = 4 × f_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f_max = 1.000 × (1.200/60) = 20 kHz per kanal, atau 80.000 tepi/detik pada mode 4×. Pastikan timer hardware encoder MCU mampu membaca ≥100 kHz. Latihan: Jika kecepatan naik menjadi 3.000 rpm, berapa frekuensi per kanal dan laju tepi 4×? Kunci: 50 kHz per kanal; 200.000 tepi/detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan isolator optik berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2C dan Bab 7C ke skenario nyata.</p>
  <h4>Kesalahan umum</h4><p>Membaca encoder 80.000 tepi/detik dengan polling perangkat lunak di loop lambat sehingga banyak pulsa hilang.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Penyusunan FMEA Cepat untuk Pengangkat Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan penyusunan fmea cepat untuk pengangkat vertikal dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi 3 mode kegagalan kritis pada sumbu Z berbeban gravitasi dan menentukan pencegahannya.</p>
  <h4>Poin bahasan</h4><p>Penanganan bahaya beban jatuh saat daya padam menggunakan rem elektromagnetik spring-applied atau sekrup self-locking (Bolton, 2019, Ch. 8.9; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi potensial beban: E_p = m · g · h (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan baris dengan Severity S ≥ 9 (beban jatuh) dan tambahkan barrier mekanik yang bekerja tanpa listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban 15 kg pada ketinggian 1,5 m menyimpan E_p = 15×9,81×1,5 = 220,7 J. Memakai ballscrew efisien tinggi tanpa rem berisiko jatuh saat listrik mati (S=10, O=5, D=5, RPN=250). Pemasangan rem power-off menurunkan O menjadi 1 (RPN=50). Latihan: Sebutkan 1 alternatif mekanik lain yang mencegah jatuh saat mati listrik. Kunci: Leadscrew self-locking (efisiensi kurang dari 50%) atau counterweight.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian keselamatan lift atau crane berstandar EN/ISO.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan Bab 10A dan menutup latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan holding torque motor listrik sebagai satu-satunya penahan beban vertikal saat listrik padam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 1: Konveyor Penyortir Otomatis Lintas Domain</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah aplikasi penuh V-model dan desain konkuren pada mesin konveyor penyortir paket 3 jalur mulai dari spesifikasi hingga rencana uji.</p>
  <details>
  <summary><h3>A. Persyaratan Sistem dan Diagram Alir Energi-Material-Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada persyaratan sistem dan diagram alir energi-material-sinyal dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan persyaratan kunci mesin penyortir 3 jalur beserta peta aliran E, M, dan S pada kotak hitam sistem.</p>
  <h4>Poin bahasan</h4><p>Pemetaan input kotak/bobot/barcode, energi penggerak sabuk dan lengan diverter, serta sinyal keluaran status jalur (Bolton, 2019, Ch. 1.7; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Target sistem: kapasitas 40 paket/menit (t_siklus = 1,5 s), tingkat salah jalur ≤0,5%, lebar sabuk 400 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jarak sensor baca ke lengan diverter agar kontroler memiliki jendela waktu hitung t_jendela = d / v.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan sabuk v = 0,60 m/s dan jarak sensor optik ke diverter d = 0,72 m, waktu tempuh t_jendela = 0,72/0,60 = 1,20 s. Latihan: Jika waktu pemrosesan kamera/barcode adalah 0,18 s, berapa sisa waktu untuk aktuasi diverter? Kunci: 1,20 - 0,18 = 1,02 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma computer vision pembaca barcode secara teknis.</p>
  <h4>Keterkaitan</h4><p>Membuka studi kasus terpadu yang menyatukan Bab 3 sampai Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan sensor terlalu dekat ke lengan diverter sehingga paket sudah lewat sebelum keputusan jalur selesai.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Mekanik, Elektrik, Kontrol, dan Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur mekanik, elektrik, kontrol, dan perangkat lunak dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan topologi kontrol, daftar modul fisik utama, dan pembagian kepemilikan antarmuka antar-disiplin.</p>
  <h4>Poin bahasan</h4><p>Penggunaan 1 motor sabuk BLDC berkecepatan konstan, 2 solenoid/pneumatik diverter, 3 sensor fotoelektrik, dan 1 kontroler utama (Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi: terpusat (jarak sabuk 2,5 m, jumlah aktuator kecil), suplai 24 V DC SELV dengan pemutus E-stop NC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan 3 antarmuka paling kritis ke dalam ICD: encoder sabuk (pelacakan posisi), relay katup diverter (waktu buka), dan tombol E-stop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor fotoelektrik tipe PNP 24 V memicu timer pelacak berbasis encoder sabuk (bukan sekadar delay waktu) agar posisi dorong tetap tepat walau kecepatan sabuk berfluktuasi ±10%. Latihan: Mengapa pelacakan berbasis delay waktu tetap rentan salah jalur? Kunci: Bila sabuk melambat sesaat saat beban berat, paket belum sampai ketika diverter mendorong.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sirkuit pneumatik rinci (dipelajari di rumpun Hidrolik dan Pneumatik).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar analisis trade-off dan pemilihan diverter pada Subbab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan catu daya solenoid yang memicu lonjakan arus langsung ke regulator MCU tanpa isolasi atau filter.</p>
  </details>
  <details>
  <summary><h3>C. Trade-Off Aktuator Diverter: Solenoid vs Pneumatik vs Servo</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada trade-off aktuator diverter: solenoid vs pneumatik vs servo dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknologi pendorong paket berdasarkan kecepatan, gaya dorong, ketersediaan udara bertekanan, dan kebisingan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan efisiensi, biaya instalasi awal (kompresor), kecepatan langkah 250 mm, dan umur pakai (Bolton, 2019, Ch. 7 &amp; Ch. 9; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi dorong: gaya F = m · a + μ · m · g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila fasilitas tidak memiliki saluran udara bertekanan, biaya kompresor baru wajib dimasukkan ke analisis BOM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket 2 kg didorong sejauh 0,25 m dalam 0,30 s (a ≈ 5,56 m/s², gesekan μ = 0,4). Gaya total F = 2×5,56 + 0,4×2×9,81 = 18,97 N (margin 1,5× → ≥28,5 N). Solenoid standar lemah untuk langkah 250 mm, sehingga motor linier/servo sabuk atau pneumatik lebih tepat. Latihan: Jika tekanan pneumatik 5 bar (500 kPa), berapa diameter dalam silinder minimum untuk gaya 30 N? Kunci: A = 30/500.000 = 6×10⁻⁵ m² → D = √(4A/π) ≈ 8,7 mm (pilih silinder Ø12-16 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung konsumsi udara bebas NL/menit secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti optimasi lintas domain pada studi kasus ini.</p>
  <h4>Kesalahan umum</h4><p>Memilih aktuator solenoid untuk langkah panjang 250 mm padahal gaya magnetnya jatuh drastis setelah 15-20 mm.</p>
  </details>
  <details>
  <summary><h3>D. FSM Operasi, Deteksi Macet (Jam Detection), dan Fail-Safe</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fsm operasi, deteksi macet (jam detection), dan fail-safe dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang status mesin dan mekanisme deteksi paket tersangkut agar motor sabuk dan diverter tidak rusak.</p>
  <h4>Poin bahasan</h4><p>Status INIT, READY, RUN, JAM_DETECTED, dan E_STOP; logika timeout sensor keluar jika paket tidak muncul tepat waktu (Alciatore, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Jam timeout: t_jam = 1,5 × (jarak_sensor / v_nominal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat paket masuk sensor A namun belum lewat sensor B setelah t_jam, hentikan sabuk, matikan diverter, dan nyalakan alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jarak sensor masuk ke sensor ujung jalur adalah 1,2 m pada kecepatan 0,6 m/s (waktu tempuh normal 2,0 s). Maka t_jam = 1,5×2,0 = 3,0 s. Latihan: Apa bahaya jika t_jam disetel terlalu kecil misalnya 2,05 s? Kunci: False alarm akibat fluktuasi kecil kecepatan sabuk atau selip sesaat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi SCADA pabrik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep Bab 9B, 9D, dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sabuk terus berputar saat paket macet di depan diverter sehingga gesekan merusak permukaan paket.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Uji Integrasi dan Verifikasi FAT Konveyor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rencana uji integrasi dan verifikasi fat konveyor dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan urutan uji bangku uji hingga uji terima 1.000 paket berturut-turut dengan kriteria lulus kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Uji bring-up, uji laju 40 paket/menit, uji salah jalur ≤0,5%, uji injeksi paket macet, dan uji jarak henti E-stop (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria FAT: ≥995 dari 1.000 paket tepat jalur; E-stop berhenti ≤150 mm; suhu driver ≤65 °C setelah 2 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap paket yang salah jalur bersama waktu dan status sensor di ring buffer untuk analisis akar masalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam uji 1.000 paket, 997 berhasil tepat jalur (akurasi 99,7%, salah jalur 0,3% ≤ 0,5%), jarak henti E-stop 125 mm, suhu driver 58 °C → LULUS FAT. Latihan: Jika ada 8 paket salah jalur, berapakah persentase salah jalurnya dan putusannya? Kunci: 0,8% (GAGAL, wajib investigasi sensor/timing).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata cara pengepakan pengiriman mesin ke pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 1 dan memberi perbandingan skala dengan Studi Kasus 2 pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji 10 paket ringan saat demo lalu menyimpulkan tingkat salah jalur 0%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 2: Meja XY Presisi untuk Inspeksi Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menampilkan aplikasi mekatronik presisi tinggi di mana kekakuan struktur, rasio inersia, dan akurasi penempatan menjadi faktor penentu utama.</p>
  <details>
  <summary><h3>A. Spesifikasi Presisi, Beban Kamera, dan Envelope Gerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spesifikasi presisi, beban kamera, dan envelope gerak dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ruang gerak, kecepatan pemindaian, repeatabilitas posisi, dan batas getaran untuk inspeksi PCB.</p>
  <h4>Poin bahasan</h4><p>Target langkah 300×300 mm, massa kamera/lensa 1,2 kg, repeatabilitas ±10 μm, dan waktu pindah antar-titik ≤0,4 s (Bolton, 2019, Ch. 8.9; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Profil gerak trapesium: 1/3 waktu akselerasi, 1/3 jelajah konstan, 1/3 deselerasi untuk langkah menengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung percepatan langkah pendek: untuk jarak d = 0,05 m dan t = 0,4 s (profil segitiga), a = 4·d / t².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada langkah 50 mm dalam 0,40 s (profil segitiga), a = 4×0,05/0,16 = 1,25 m/s² dan kecepatan puncak v_p = 2×0,05/0,40 = 0,25 m/s. Latihan: Jika waktu gerak diperketat menjadi 0,25 s, berapa percepatan baru? Kunci: a = 4×0,05/0,0625 = 3,20 m/s² (+156%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optik kamera telecentric atau pencahayaan inspeksi.</p>
  <h4>Keterkaitan</h4><p>Membandingkan kebutuhan presisi mikro di sini dengan konveyor kasar pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu tunggu redaman getaran (settling time) setelah meja berhenti sebelum kamera memotret.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Transmisi: Belt GT2 versus Ballscrew Presisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan transmisi: belt gt2 versus ballscrew presisi dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan trade-off mekanik antara transmisi sabuk murah dan ballscrew ber-kekakuan tinggi untuk mencapai ±10 μm.</p>
  <h4>Poin bahasan</h4><p>Perbandingan backlash, kekakuan aksial, kecepatan maksimum, dan biaya kedua jenis transmisi (Bolton, 2019, Ch. 8.7 &amp; Ch. 8.9; Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Lead ballscrew p = jarak maju per satu putaran penuh (misal 5 mm/putaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung resolusi mekanik dasar: Δx_min = p / resolusi_encoder (contoh: 5.000 μm / 4.000 pulsa = 1,25 μm/pulsa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sabuk karet GT2 elastis mengalami mulur dan histeresis ±40-80 μm saat pembalikan arah (gagal syarat ±10 μm). Ballscrew kelas C5 (lead 5 mm) dengan nut preloaded memberi repeatabilitas ±5 μm (lolos). Latihan: Berapa putaran per detik yang diperlukan ballscrew lead 5 mm untuk v = 0,25 m/s? Kunci: 250 mm/s ÷ 5 mm/putaran = 50 rps (3.000 rpm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung umur lelah L10 ballscrew secara penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metode trade-off Bab 6A-6B secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Memilih ballscrew ber-lead terlalu kecil sehingga kecepatan 0,25 m/s memaksa motor berputar melewati kecepatan kritis.</p>
  </details>
  <details>
  <summary><h3>C. Pencocokan Motor, Encoder, dan Kekakuan Rangka</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pencocokan motor, encoder, dan kekakuan rangka dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ukuran motor servo/stepper closed-loop dan verifikasi frekuensi alami rangka agar tidak beresonansi.</p>
  <h4>Poin bahasan</h4><p>Rasio inersia terpantul, resolusi umpan balik, serta perkiraan frekuensi alami rangka gantry aluminium (Bolton, 2019, Ch. 9.9; Ogata, 2010, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia linier terpantul ke poros sekrup: J_lin = m · (p / 2π)² (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan inersia batang sekrup J_screw untuk mendapatkan total inersia beban sebelum memilih motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk m = 3,0 kg (kamera + pelat sumbu) dan p = 0,005 m, J_lin = 3,0×(0,005/6,283)² = 1,90×10⁻⁶ kg·m². Bila J_screw = 1,5×10⁻⁵ kg·m² dan J_motor = 2,0×10⁻⁵ kg·m², maka rasio J_beban/J_motor = 0,85:1 (sangat responsif). Latihan: Jika lead digandakan menjadi 10 mm, berapa nilai J_lin baru? Kunci: Naik 4× menjadi 7,60×10⁻⁶ kg·m².</p>
  <h4>Batas Cakupan</h4><p>Pemodelan getaran lentur pelat 2D melalui FEA berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan aturan rasio inersia Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan inersia batang sekrup sendiri yang sering kali justru lebih besar daripada inersia kamera.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Dual-Axis, Homing Presisi, dan Kompensasi Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur dual-axis, homing presisi, dan kompensasi termal dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur sinkronisasi sumbu X dan Y, prosedur penemuan titik nol berulang, serta stabilitas posisi terhadap pemanasan.</p>
  <h4>Poin bahasan</h4><p>Prosedur homing dua tahap (cepat ke limit switch lalu lambat ke pulsa indeks Z encoder) dan pemuaian termal aluminium (Alciatore, 2019, Ch. 9; Fraden, 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemuaian linier: ΔL = α · L · ΔT, dengan α_aluminium ≈ 23×10⁻⁶ /°C dan α_baja ≈ 11,5×10⁻⁶ /°C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan limit switch untuk deteksi kasar dan pulsa indeks Z encoder untuk penguncian titik nol berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang ballscrew baja sepanjang 300 mm yang memanas ΔT = 10 °C memuai sebesar ΔL = 11,5×10⁻⁶×0,3×10 = 34,5 μm (lebih besar dari toleransi ±10 μm!). Latihan: Berapa pemuaian bila materialnya aluminium? Kunci: 23×10⁻⁶×0,3×10 = 69 μm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi error 2D berbasis interferometri laser.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan isu termal Bab 8C langsung ke akurasi mekanik.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan microswitch mekanik murah sebagai satu-satunya acuan titik nol presisi ±10 μm.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Verifikasi Akurasi, Backlash, dan Waktu Settling</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi verifikasi akurasi, backlash, dan waktu settling dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun metode pengujian memakai dial indicator/mikrometer optik dan pencatatan error posisi internal encoder.</p>
  <h4>Poin bahasan</h4><p>Uji bolak-balik pada 5 titik sumbu, pengukuran waktu menetap ≤50 ms di pita ±5 μm, dan verifikasi gerak diagonal serentak (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Backlash terukur: selisih rata-rata posisi antara pendekatan arah positif dan negatif pada target yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus: repeatabilitas 3σ ≤ 10 μm dan tidak ada osilasi tersisa setelah 50 ms perintah gerak berakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji 2 arah di x = 150 mm menghasilkan rata-rata naik 149,998 mm dan turun 150,004 mm → backlash = 6 μm (memenuhi syarat ≤10 μm). Latihan: Jika waktu settling terukur 120 ms pada setiap titik dari 50 titik inspeksi per PCB, berapa total waktu tunggu per papan? Kunci: 50×0,12 s = 6,0 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar kalibrasi mesin CMM ISO 10360 penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 2 sebelum sintesis akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengukur akurasi hanya dari pembacaan encoder motor tanpa alat ukur independen eksternal pada meja beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Metodologi dan Jembatan Menuju Buku 50</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur kerja terpadu lintas domain dari definisi kebutuhan hingga penerimaan sistem serta mengarahkan pembaca ke tahap pemodelan penuh di Buku 50.</p>
  <details>
  <summary><h3>A. Daftar Periksa Lengkap Desain Mekatronik dari Awal ke Akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa lengkap desain mekatronik dari awal ke akhir dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan peta kendali ringkas yang dapat langsung dipakai tim saat memulai proyek mesin cerdas baru.</p>
  <h4>Poin bahasan</h4><p>Rangkuman 6 gerbang V-model: kebutuhan terukur, arsitektur &amp; ICD, trade-off kuantitatif, bring-up aman, verifikasi RTM, dan paket rilis (VDI 2206, 2021; Bolton, 2019, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Gate review: keputusan formal lanjut/perbaiki berbasis bukti fisik atau simulasi yang terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada gerbang yang dilewati dengan status 'ditangani belakangan' untuk item keselamatan dan antarmuka utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum mencetak PCB revisi pertama, 5 bukti wajib sudah hijau: anggaran daya 24 V (margin 25%), tabel pinout ICD final, proteksi flyback/E-stop, ukuran mekanik ruang PCB, dan estimasi beban CPU ≤65%. Latihan: Tentukan mana yang wajib diselesaikan paling awal di antara 5 bukti tersebut. Kunci: Anggaran daya &amp; ruang mekanik (paling memengaruhi komponen lain).</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai ringkasan praktis lintas bab tanpa menambah konsep baru.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1 sampai Bab 17 menjadi satu panduan eksekusi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan checklist hanya di akhir proyek sebagai laporan administratif.</p>
  </details>
  <details>
  <summary><h3>B. Menyesuaikan Kedalaman Proses untuk Skala Proyek Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyesuaikan kedalaman proses untuk skala proyek berbeda dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tingkat keketatan dokumentasi antara purwarupa riset cepat, mesin industri khusus, dan produk massal.</p>
  <h4>Poin bahasan</h4><p>Tailoring V-model: tetap menjaga inti (kebutuhan terukur, ICD, E-stop, uji dasar) sambil menyesuaikan jumlah formalitas (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Tailoring: penyesuaian proporsional proses rekayasa agar tidak membebani tim kecil atau meremehkan risiko tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks 3 kelas: (1) purwarupa lab (dokumen 5 halaman), (2) mesin khusus (ICD + RTM + FAT), (3) produk massal (pilot run + FMEA lengkap).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim mahasiswa beranggotakan 3 orang cukup membuat dokumen spesifikasi 1 halaman, diagram blok + ICD pinout, anggaran daya, dan tabel uji 10 baris. Latihan: Dokumen mana yang tetap tidak boleh dihapus meski proyek berskala sangat kecil? Kunci: Daftar batas aman E-stop/proteksi arus dan verifikasi anggaran daya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata kelola sertifikasi regulasi eksternal.</p>
  <h4>Keterkaitan</h4><p>Memastikan prinsip Buku 49 relevan baik bagi pemula maupun praktisi industri.</p>
  <h4>Kesalahan umum</h4><p>Meniru seluruh template korporasi berat pada proyek 2 minggu atau meniadakan semua pengujian pada mesin berbahaya.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Kematangan Integrasi Mekatronik dalam Tim</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengukur kematangan integrasi mekatronik dalam tim dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai seberapa baik alur kerja lintas domain sudah berjalan melalui indikator teknis yang teramati.</p>
  <h4>Poin bahasan</h4><p>Indikator praktis: jumlah revisi PCB akibat konflik mekanik, persentase kebutuhan dengan RTM terisi, dan waktu isolasi galat saat integrasi (Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rework ratio: rasio jam perbaikan ulang integrasi terhadap total jam desain awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau tren dari proyek ke proyek: targetkan penurunan rework ratio akibat salah antarmuka sebesar ≥30% setelah ICD diterapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim sebelumnya menghabiskan 120 jam rework dari 400 jam desain (30%). Setelah menerapkan freeze ICD dan cek margin daya awal, rework turun menjadi 48 jam dari 400 jam (12%). Latihan: Hitung persentase penghematan jam rework. Kunci: (120-48)/120 = 60%.</p>
  <h4>Batas Cakupan</h4><p>Bukan kerangka audit CMMI resmi perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan perbaikan proses Bab 2 dan Bab 4 dengan metrik hasil nyata.</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai keberhasilan proyek dari cepatnya tanggal demo pertama tanpa mencatat besarnya rework tersembunyi.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Pustaka Inti dan Jalur Belajar Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar pustaka inti dan jalur belajar lanjutan dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan acuan buku teks resmi dan standar kunci agar pembaca dapat mendalami setiap domain sesuai kebutuhan.</p>
  <h4>Poin bahasan</h4><p>Rujukan utama terverifikasi: Bolton (2019), Alciatore (2019), Shetty &amp; Kolk (2011), Ogata (2010), Fraden (2016), Åström &amp; Murray (2021), dan VDI 2206 (2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Literatur primer: buku teks edisi mapan dan pedoman standar resmi dari organisasi profesi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih jalur lanjutan: (1) pemodelan sistem → Buku 50, (2) rantai sensor-aktuator → Buku 51, (3) kontrol lanjut → rumpun Teori Sistem Kendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembaca yang ingin memperdalam pengkondisi sinyal jembatan Wheatstone dan op-amp dirujuk ke Bolton (2019, Ch. 3) atau Alciatore (2019, Ch. 5). Latihan: Sebutkan 1 sumber primer untuk desain sistem siber-fisik V-model terbaru. Kunci: VDI 2206 (2021).</p>
  <h4>Batas Cakupan</h4><p>Menjadi penunjuk referensi tepercaya tanpa menyalin isi buku sumber.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh rujukan yang dikutip pada Bab 1-17.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan blog tidak tepercaya atau lembar data salinan tak resmi untuk nilai batas keselamatan komponen.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Menuju Buku 50: Model-Based Design</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada transisi menuju buku 50: model-based design dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan rancangan mekatronik perlu naik kelas dari diagram blok sederhana ke pemodelan dan verifikasi simulasi terstruktur.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan evaluasi hitungan tangan 1D saat sistem bersifat non-linier/multi-sumbu serta pengantar peran SIL/HIL di Buku 50 (Franklin et al., 2019, Ch. 1; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Model-Based Design (MBD): penggunaan model matematis terkomputasi sebagai acuan utama sejak spesifikasi hingga verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah siap lanjut: bawa (1) persyaratan terukur, (2) diagram blok lintas domain, dan (3) parameter awal massa/inersia/daya dari Buku 49 ke dalam simulasi Buku 50.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk meja XY Buku 17, hitungan tangan cukup menetapkan motor dan ballscrew awal, tetapi interaksi saturasi driver, getaran rangka, dan tuning PID multi-mode paling efisien divalidasi lewat simulasi Model-Based Design di Buku 50. Latihan: Sebutkan 2 data wajib dari Buku 49 yang harus diinput ke model Buku 50. Kunci: Inersia beban/motor (J) dan konstanta torsi/tegangan driver.</p>
  <h4>Batas Cakupan</h4><p>Tidak memaparkan cara mengoperasikan MATLAB/Simulink di Buku 49 (fokus Buku 50).</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 49 secara utuh dan menyerahkan estafet langsung ke Buku 50.</p>
  <h4>Kesalahan umum</h4><p>Langsung membangun simulasi blok rumit di Buku 50 tanpa menyelesaikan batasan cakupan dan anggaran daya dasar di Buku 49.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Alciatore, D. G. (2019). <em>Introduction to Mechatronics and Measurement Systems</em> (5th ed.). McGraw-Hill Education. ISBN 978-1-259-89234-9.</li>
  <li>Åström, K. J., &amp; Murray, R. M. (2021). <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (2nd ed.). Princeton University Press. ISBN 978-0-691-19398-4.</li>
  <li>Bolton, W. (2019). <em>Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering</em> (7th ed.). Pearson Education Limited. ISBN 978-1-292-25097-7.</li>
  <li>Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (5th ed.). Springer. ISBN 978-3-319-19302-1.</li>
  <li>Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019). <em>Feedback Control of Dynamic Systems</em> (8th ed.). Pearson. ISBN 978-0-13-468571-7.</li>
  <li>Graessler, I., &amp; Hentze, J. (2020). The new V-Model of VDI 2206 and its validation. <em>at - Automatisierungstechnik</em>, 68(5), 312-324.</li>
  <li>Ogata, K. (2010). <em>Modern Control Engineering</em> (5th ed.). Prentice Hall / Pearson. ISBN 978-0-13-615673-4.</li>
  <li>Shetty, D., &amp; Kolk, R. A. (2011). <em>Mechatronics System Design</em> (2nd ed.). Cengage Learning. ISBN 978-1-439-06198-5.</li>
  <li>VDI 2206. (2021). <em>Development of Mechatronic and Cyber-Physical Systems</em>. Verein Deutscher Ingenieure.</li>
</ul>

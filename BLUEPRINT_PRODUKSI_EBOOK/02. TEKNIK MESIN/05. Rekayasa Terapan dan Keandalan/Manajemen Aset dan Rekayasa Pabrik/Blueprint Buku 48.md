<h1>Integritas Pabrik Proses: Studi Kasus dari Insiden ke Keputusan</h1>

<h2>Daftar Bab Buku 48</h2>

<p><strong>Batas Cakupan:</strong> Studi kasus terintegrasi integritas peralatan statis pabrik proses: (1) insiden penipisan dinding pipa akibat CUI menuju RBI (API 580/581), inspeksi terarah, FFS (API 579-1 Bagian 4 &amp; 5), hingga keputusan perbaikan &amp; mitigasi; (2) kebocoran bejana tekan (API 510) menuju investigasi teknis (API RP 585), analisis akar masalah sistemik (RCA), tindakan korektif, serta verifikasi CAPA; (3) penurunan unjuk kerja penukar kalor shell-and-tube menuju pemodelan fouling &amp; penurunan tekanan, diagnostik &amp; pembersihan, inspeksi bundel (RFT/IRIS), serta plugging; ditambah integrasi dokumen (CCD/IDMS), Integrity Operating Windows (IOW), dan tata kelola risiko portofolio. TIDAK membahas perancangan termal dasar penukar kalor baru (milik Buku 42 di rumpun Konversi Energi dan Termofluida), tidak membahas analisis kegagalan mesin berputar (milik rumpun Analisis Kegagalan Mesin dan FMEA), tidak membahas elektrokimia korosi mendalam (milik rumpun Korosi dan Proteksi Permukaan), dan tidak membahas perizinan inspeksi ketel uap statuter.</p>

<details>
<summary><h2>Bab 1: Kerangka Integritas Pabrik Proses dan Arsitektur Kasus</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan arsitektur integritas mekanis peralatan statis dari insiden lapangan menuju keputusan manajemen berbasis bukti. Seluruh tiga kasus buku (CUI perpipaan, kebocoran bejana tekan, dan fouling penukar kalor) ditempatkan pada kerangka standar API 580, API 581, API 583, API 584, API 585, API 579-1, serta API RP 970.</p>

  <details>
  <summary><h3>A. Posisi integritas peralatan statis dalam manajemen aset ISO 55001</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 1.A mencakup posisi integritas peralatan statis dalam manajemen aset iso 55001 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan hubungan antara tujuan keandalan aset ISO 55001 dan program integritas peralatan statis (fixed equipment mechanical integrity).</p>
  <h4>Poin bahasan</h4>
  <p>Siklus hidup peralatan statis (desain, fabrikasi, operasi, inspeksi, perbaikan, dekomisioning); peran API 510, API 570, dan API 580 sebagai tulang punggung kepatuhan operasional; pembagian tanggung jawab operasi, inspeksi, korosi, dan manajemen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FIM (Fixed Equipment Integrity Management); LOC (Loss of Containment); RBI (Risk-Based Inspection); FFS (Fitness-For-Service); IOW (Integrity Operating Window); CCD (Corrosion Control Document).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap 1: petakan seluruh peralatan bertekanan ke register aset CMMS. Tahap 2: klasifikasikan risiko awal berdasarkan jenis fluida, tekanan operasi, dan temperatur. Tahap 3: tautkan setiap aset kritis ke dokumen standar inspeksi dan jendela operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Studi pemetaan 3 unit kasus: jalur pipa 8 inci hidrokarbon (API 570/583), bejana pemisah tiga fasa diameter 2.000 mm (API 510/585), dan penukar kalor shell-and-tube 180 m² (TEMA/API 510). Latihan: buat matriks RACI untuk ketiga aset saat terjadi anomali ketebalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi personal inspektur secara administratif maupun integritas mesin berputar (pompa, kompresor, turbin) yang berada pada rumpun Analisis Kegagalan Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi Bab 2 sampai Bab 20 serta acuan pemetaan dokumen teknis pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan manajemen integritas peralatan statis dengan inspeksi tahunan rutin tanpa mengaitkannya ke siklus risiko dan keputusan operasi.</p>
  <p><em>Sumber: ISO 55001; API RP 580 Edisi 4 (2023); API RP 754; API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>B. Taksonomi insiden proses dan indikator Tier 1 hingga Tier 4 API RP 754</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 1.B mencakup taksonomi insiden proses dan indikator tier 1 hingga tier 4 api rp 754 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan kejadian kehilangan selubung fluida (LOC) dan nyaris celaka (near-miss) secara terukur untuk memicu investigasi.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang batas rilis API RP 754 Tier 1 (konsekuensi besar) dan Tier 2 (konsekuensi sedang); indikator leading Tier 3 (tantangan terhadap sistem keselamatan, pelanggaran IOW) dan Tier 4 (disiplin operasi, keterlambatan inspeksi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{PSE Tier 1 Rate} = \frac{N_{\text{Tier 1}} \times 200.000}{H_{\text{kerja}}}$ dengan $H_{\text{kerja}}$ total jam kerja tahunan fasilitas dan satuan kejadian per 200.000 jam kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: identifikasi massa bahan berbahaya yang terlepas dalam jendela 1 jam. Langkah 2: bandingkan dengan ambang batas kategori material API RP 754. Langkah 3: tentukan tingkat pelaporan internal dan kebutuhan investigasi formal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika fasilitas mencatat 1.250.000 jam kerja per tahun dan mengalami 1 insiden kebocoran bejana tekan Tier 1, laju PSE Tier 1 adalah $(1 \times 200.000)/1.250.000 = 0{,}16$. Latihan: klasifikasikan pelanggaran suhu permukaan pipa di bawah insulasi selama 48 jam sebagai Tier 3 atau Tier 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan hanya pada klasifikasi peristiwa untuk memicu investigasi teknis; aspek pelaporan hukum ketenagakerjaan nasional tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung menuju kronologi kebocoran bejana tekan di Bab 7 dan perancangan KPI audit pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat insiden yang menimbulkan cedera personel sambil mengabaikan kebocoran kecil dan pelanggaran IOW sebagai sinyal awal.</p>
  <p><em>Sumber: ISO 55001; API RP 580 Edisi 4 (2023); API RP 754; API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>C. Arsitektur alur data dari deteksi lapangan ke keputusan rekayasa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 1.C mencakup arsitektur alur data dari deteksi lapangan ke keputusan rekayasa dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang rantai informasi end-to-end agar data mentah sensor dan NDE dapat ditelusuri menjadi keputusan lanjut operasi, derating, atau perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan lapisan data mentah (DCS historian, log UT, foto visual), lapisan informasi rekayasa (laju korosi, Rf, status PoF/CoF), dan lapisan keputusan (izin operasi bersyarat, work order CMMS, anggaran turnaround).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IDMS (Inspection Data Management System); CMMS (Computerized Maintenance Management System); DCS (Distributed Control System); CML (Condition Monitoring Location); traceability ID.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tautan satu-arah berbasis kode aset unik (tag number): ID temuan lapangan ke ID laporan NDE, ke ID evaluasi RBI/FFS, ke ID rekomendasi kerja, dan ke ID verifikasi penutupan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jalur pipa 08-HC-1042 mencatat anomali PEC, menghasilkan nomor rekomendasi REC-2026-041 pada IDMS, ditautkan ke evaluasi FFS Bagian 5, dan ditutup dengan work order WO-88421. Latihan: rancang skema penomoran ID lintas dokumen untuk bejana tekan V-301.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi skema basis data SQL, konfigurasi server, atau arsitektur jaringan SCADA industri.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan secara menyeluruh pada Kasus 1 (Bab 4–6), Kasus 2 (Bab 8–11), dan integrasi CCD/IDMS di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil inspeksi hanya sebagai berkas PDF terpisah sehingga perhitungan tren penipisan dinding tidak dapat diperbarui secara otomatis.</p>
  <p><em>Sumber: ISO 55001; API RP 580 Edisi 4 (2023); API RP 754; API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>D. Peran paralel mekanisme kerusakan API RP 571 dalam ketiga kasus</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 1.D mencakup peran paralel mekanisme kerusakan api rp 571 dalam ketiga kasus dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan mekanisme kerusakan dominan sesuai API RP 571 (edisi 3, Maret 2020) yang menggerakkan risiko pada tiga studi kasus.</p>
  <h4>Poin bahasan</h4>
  <p>CUI (Corrosion Under Insulation) untuk baja karbon dan ECSCC untuk baja tahan karat; retak tegangan lokal di zona las/nosel; pengotoran (fouling) serta korosi di bawah deposit (UDC) pada bundel penukar kalor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>API RP 571 Edisi 3 (2020); CUI; ECSCC (External Chloride Stress Corrosion Cracking); UDC (Under-Deposit Corrosion); HAZ (Heat-Affected Zone).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan material konstruksi, temperatur operasi, lingkungan eksternal, dan kimia fluida. Cocokkan keempat parameter terhadap katalog API RP 571 untuk menetapkan daftar mekanisme kerusakan aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa baja karbon A106 Gr B pada suhu operasi 95 °C dengan insulasi wol mineral basah termasuk zona puncak CUI (sekitar 50–120 °C menurut API RP 571 dan API RP 583). Latihan: petakan 3 mekanisme kerusakan pada nosel bejana SA-516 Gr 70 yang membawa fluida asam basah.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan kimia elektrokimia korosi mendalam diserahkan kepada rumpun Korosi dan Proteksi Permukaan; bab ini fokus pada pemetaan praktis untuk inspeksi dan keputusan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk perhitungan damage factor RBI pada Bab 3 dan rekonstruksi kegagalan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan laju korosi seragam untuk seluruh pipa padahal mekanisme dominan di lapangan adalah kehilangan logam lokal di bawah insulasi.</p>
  <p><em>Sumber: ISO 55001; API RP 580 Edisi 4 (2023); API RP 754; API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>E. Batas cakupan buku dan pembedaan dari buku tetangga</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 1.E mencakup batas cakupan buku dan pembedaan dari buku tetangga dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas tegas antara integritas kasus operasional buku ini dan materi perancangan termal maupun kegagalan mesin berputar.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan domain: heat exchanger dibatasi pada penurunan unjuk kerja operasional, fouling, dan inspeksi bundel (bukan perancangan termal baru); kegagalan mekanis fokus pada peralatan bertekanan statis; perizinan ketel uap statuter berada di luar lingkup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Statuter (statutory boiler inspection); desain termal dasar; RCM mesin berputar; FMEA; boundary diagram.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji tiga pertanyaan: (1) apakah peralatan bersifat statis bertekanan, (2) apakah alurnya berujung pada keputusan integritas, (3) apakah perhitungan utamanya bukan desain awal pabrik?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan evaluasi fouling penukar kalor eksisting ($R_f$ naik dari 0,00035 ke 0,001059 m²·K/W) dengan perancangan dimensi shell-and-tube baru (domain Buku 42). Latihan: tandai 5 skenario pabrik sebagai masuk atau keluar cakupan Buku 48.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori perpindahan panas konveksi dasar maupun mekanika retak elastis-plastis turunan dari buku mekanika material.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kohesi buku dalam cabang Rekayasa Terapan dan Keandalan, khususnya relasi terhadap Buku 42 dan rumpun Analisis Kegagalan Mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan analisis kegagalan bantalan pompa sentrifugal ke dalam laporan investigasi kebocoran bejana tekan.</p>
  <p><em>Sumber: ISO 55001; API RP 580 Edisi 4 (2023); API RP 754; API RP 571 Edisi 3 (2020).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kasus 1 — Deteksi Awal Penipisan Dinding Pipa Akibat CUI</h2></summary>

<p><strong>Catatan:</strong> Bab ini memulai Kasus 1 pada jalur pipa proses hidrokarbon 8 inci NPS Sch 40 berinsulasi termal. Fokus pembahasan bergerak dari identifikasi kerentanan suhu menurut API RP 583 Edisi 3 (2026), survei visual kondisi jaket pelindung, hingga penapisan NDE non-intrusif sebelum keputusan pengupasan insulasi.</p>

  <details>
  <summary><h3>A. Profil teknis sistem pipa 08-HC-1042 dan sejarah layanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 2.A mencakup profil teknis sistem pipa 08-hc-1042 dan sejarah layanan dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun lembar data dasar (baseline) pipa proses berinsulasi untuk analisis kerentanan CUI yang akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Material pipa karbon baja ASTM A106 Grade B seamless, ukuran nominal 8 inci NPS (OD 219,1 mm), ketebalan nominal $t_{\text{nom}} = 8{,}18\text{ mm}$, toleransi pabrik 12,5%, tekanan operasi 1,8 MPa, suhu proses 95 °C, usia layanan 15 tahun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$OD = 219{,}1\text{ mm}$; $t_{\text{nom}} = 8{,}18\text{ mm}$; $t_{\text{furn}} = t_{\text{nom}}(1 - 0{,}125) = 7{,}158\text{ mm}$; tekanan desain $P = 1{,}8\text{ MPa}$; tegangan izin $S = 137{,}9\text{ MPa}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketebalan awal minimum pabrik dengan mengalikan ketebalan nominal terhadap $(1 - 0{,}125)$. Catat riwayat modifikasi insulasi, kebocoran drainase, serta paparan hujan/lingkungan pantai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pipa 8 inci Sch 40, $t_{\text{furn}} = 8{,}18 \times 0{,}875 = 7{,}158\text{ mm}$. Jika pipa beroperasi pada layanan siklik antara 60 °C dan 110 °C, masukkan pipa ke daftar prioritas tinggi CUI. Latihan: hitung $t_{\text{furn}}$ untuk pipa 6 inci Sch 40 ($t_{\text{nom}} = 7{,}11\text{ mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain jaringan perpipaan atau perhitungan hidrolika kehilangan tekanan aliran fluida di dalam pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Data dasar ini dipakai langsung untuk kalkulasi PoF RBI pada Bab 3, perhitungan laju korosi pada Bab 4, dan FFS pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ketebalan nominal 8,18 mm sebagai titik awal perhitungan laju korosi tanpa memperhitungkan toleransi pabrik 12,5%.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); API 570 Edisi 5 (2024); API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>B. Jendela suhu rentan CUI dan CUF sesuai API RP 583 Edisi 3 (2026)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 2.B mencakup jendela suhu rentan cui dan cuf sesuai api rp 583 edisi 3 (2026) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu jalur pipa atau penyangga berada pada pita temperatur aktif CUI untuk baja karbon dan baja tahan karat.</p>
  <h4>Poin bahasan</h4>
  <p>Pita kerentanan baja karbon dan paduan rendah (-12 °C hingga 175 °C, puncak laju korosi sekitar 50–120 °C dalam kondisi basah); baja tahan karat austenitik/dupleks (ECSCC); layanan siklik, intermitten, dan pipa mati (deadleg).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>API RP 583 (Edisi 3, 22 April 2026); CUI (Corrosion Under Insulation); CUF (Corrosion Under Fireproofing); deadleg; cyclic thermal service.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: tarik data temperatur operasi maksimum, minimum, dan siklik dari DCS selama 12 bulan. Langkah 2: tandai area titik rendah, tumpuan pipa, dan penetrasi jaket. Langkah 3: dokumentasikan alasan eksklusi bila jalur berada jauh di luar pita rentan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Segmen pipa hidrokarbon 95 °C yang melintasi area terbuka bercurah hujan tinggi berada tepat di tengah pita puncak CUI. Pipa uap kontinu 260 °C tanpa siklus pendinginan memiliki risiko lebih rendah kecuali pada titik mati atau shutdown panjang. Latihan: kelompokkan 6 jalur pipa dengan suhu berbeda ke kategori kerentanan API RP 583.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian tidak mendalami kimia penghambat korosi di dalam pelapis epoksi fenolik atau metalurgi thermal spray aluminum secara laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat skrining awal sebelum masuk ke penilaian probabilitas kegagalan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pipa yang suhunya rata-rata di atas 175 °C kebal total terhadap CUI padahal sering mengalami siklus dingin saat shutdown.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); API 570 Edisi 5 (2024); API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>C. Survei walk-down visual jaket pelindung dan titik masuk air</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 2.C mencakup survei walk-down visual jaket pelindung dan titik masuk air dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan pemetaan lapangan sistematis untuk menemukan cacat selubung insulasi yang memicu ingress air.</p>
  <h4>Poin bahasan</h4>
  <p>Kerusakan overlap jaket aluminium/baja tahan karat, caulking retak atau hilang di sekitar nosel/katup, ujung terminasi insulasi tanpa end-cap, serta insulasi penyok atau tergenang pada titik rendah dan pipe support.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Walk-down survey; Jacketing/cladding; caulking seal; water trap; insulation plug; photo-tag ID.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan inspeksi berjalan searah aliran proses dari rak pipa utama ke titik rendah. Beri kode GPS/stasiun isometrik dan ambil foto bertanda skala pada setiap kerusakan jaket. Kategorikan kondisi jaket: baik, sedang, buruk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada jalur 08-HC-1042 ditemukan 7 lokasi caulking rusak dekat sambungan tee, 3 penutup lubang pengukuran UT tidak terpasang, dan 2 tumpuan pipa menahan air hujan. Latihan: susun daftar periksa walk-down 10 butir untuk sirkuit pipa sepanjang 120 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Survei visual tidak mengukur sisa ketebalan dinding pipa; area yang tampak mulus di luar tetap dapat mengalami korosi tersembunyi.</p>
  <h4>Keterkaitan</h4>
  <p>Lokasi temuan walk-down menentukan titik prioritas penapisan NDE pada subbab 2.D hingga 2.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lubang kecil bekas steker inspeksi ketebalan karena dianggap tidak signifikan terhadap laju korosi jangka panjang.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); API 570 Edisi 5 (2024); API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>D. Penapisan radiografi profil (Profile RT) untuk pipa diameter kecil dan fitting</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 2.D mencakup penapisan radiografi profil (profile rt) untuk pipa diameter kecil dan fitting dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan penerapan dan keterbatasan radiografi profil melalui insulasi untuk mendeteksi profil ketebalan tanpa membuka selubung.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip atenuasi sinar-X/gamma menembus jaket, insulasi, dan dinding baja; kemampuan melihat pitting terlokalisasi dan profil luar pada sambungan elbow/tee; koreksi perbesaran geometris bayangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Profile RT (Profile Radiography); $\mu$ (koefisien atenuasi linear); penumbra geometris $U_g = f \cdot d / D$; densitas film/DR (Digital Radiography).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan jarak sumber-ke-objek yang memadai untuk meminimalkan distorsi bayangan. Pasang penetrameter/banding ketebalan di tepi pipa. Gunakan RT digital bila pipa masih beroperasi guna mempercepat interpretasi citra.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada cabang deadleg 2 inci terisolasi, citra Profile RT menunjukkan pengurangan dinding eksternal hingga 3,2 mm pada sisi bawah (posisi jam 6) di balik jaket utuh. Latihan: jelaskan kapan Profile RT lebih dipilih dibanding Pulsed Eddy Current untuk fitting 4 inci.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi perisai radiasi atau prosedur perizinan proteksi radiasi nasional untuk operator lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil penapisan RT profil digunakan untuk menentukan titik pembukaan insulasi pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan radiografi profil untuk mengukur korosi presisi pada pipa berdiameter sangat besar berisi fluida padat tanpa memperhitungkan atenuasi internal.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); API 570 Edisi 5 (2024); API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>E. Teknologi Pulsed Eddy Current (PEC) untuk penapisan tanpa pengupasan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 2.E mencakup teknologi pulsed eddy current (pec) untuk penapisan tanpa pengupasan dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi penggunaan PEC sebagai alat skrining cepat penipisan dinding baja karbon di bawah insulasi setebal hingga 150 mm.</p>
  <h4>Poin bahasan</h4>
  <p>Induksi pulsa elektromagnetik dan analisis waktu peluruhan arus eddy pada dinding baja; konsep ketebalan rata-rata dalam jejak sensor (footprint averaging); keterbatasan resolusi pada pitting sangat sempit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PEC (Pulsed Eddy Current); footprint diameter; liftoff (jarak sensor ke permukaan baja melalui insulasi); average wall thickness.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasi alat pada bagian pipa referensi dengan ketebalan diketahui dan liftoff setara. Lakukan pemindaian grid pada zona rentan (tumpuan, elbow bawah, titik rendah). Tandai setiap grid yang menunjukkan penurunan ketebalan lebih dari 15%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tebal insulasi 75 mm dan jaket aluminium 0,6 mm, pembacaan PEC di posisi jam 6 mendeteksi rata-rata dinding 4,4 mm terhadap baseline 7,2 mm (indikasi penipisan signifikan ~39%). Latihan: tentukan apakah indikasi pitting berdiameter 15 mm dapat terlewat oleh jejak sensor PEC 60 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>PEC merupakan metode skrining untuk baja karbon/feromagnetik dan tidak menggantikan verifikasi ketebalan UT langsung untuk kalkulasi FFS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan peta anomali untuk kampanye pembukaan insulasi terarah pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka ketebalan rata-rata PEC secara langsung ke rumus RSF API 579-1 tanpa melakukan verifikasi UT pasca-pengupasan.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); API 570 Edisi 5 (2024); API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>F. Gelombang terpandu ultrasonik (GWT) untuk jalur lurus dan area sulit dijangkau</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 2.F mencakup gelombang terpandu ultrasonik (gwt) untuk jalur lurus dan area sulit dijangkau dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pemanfaatan Guided Wave Testing pada rentang panjang untuk pipa melintas jalan atau rak tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Transmisi gelombang torsional/longitudinal berfrekuensi rendah (10–100 kHz) dari cincin transduser; identifikasi pantulan dari cacat pengurangan luas penampang (CSC); atenuasi akibat insulasi basah dan tumpuan kaku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GWT/GWUT (Guided Wave Ultrasonic Testing); jarak cakupan (diagnostic range); DAC (Distance Amplitude Correction); pengurangan luas penampang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang cincin transduser setelah mengupas strip kecil insulasi (sekitar 0,5 m). Lakukan kalibrasi DAC menggunakan pantulan las keliling yang diketahui. Klasifikasikan indikasi menjadi kategori 1 (kecil), 2 (sedang), hingga 3 (parah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada segmen pipa lurus sepanjang 24 m melintasi jalan akses pabrik, GWT mendeteksi pantulan indikasi kategori 2 pada jarak 11,4 m ke arah utara dari cincin uji. Latihan: uraikan keterbatasan GWT ketika pipa memiliki lapisan aspal tebal atau insulasi semen basah.</p>
  <h4>Batas Cakupan</h4>
  <p>GWT tidak memberikan ketebalan sisa absolut secara milimeter; seluruh indikasi kategori 2 dan 3 wajib diverifikasi dengan UT atau RT.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi portofolio skrining Bab 2 dan terintegrasi ke matriks strategi inspeksi RBI di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketiadaan pantulan pada jarak jauh berarti seluruh pipa bebas korosi tanpa memeriksa batas atenuasi sinyal pada las pertama.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); API 570 Edisi 5 (2024); API RP 571 Edisi 3 (2020).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Kasus 1 — Perumusan Risk-Based Inspection (RBI) Berbasis API 580/581</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah indikasi skrining awal CUI menjadi kuantifikasi risiko semi-kuantitatif sesuai kerangka tata kelola API RP 580 Edisi 4 (2023) dan metodologi perhitungan API RP 581 Edisi 4 (Januari 2025). Risiko digunakan untuk menetapkan prioritas inspeksi dan alokasi anggaran pengujian.</p>

  <details>
  <summary><h3>A. Segmentasi corrosion loop dan definisi batas inventori peralatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 3.A mencakup segmentasi corrosion loop dan definisi batas inventori peralatan dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk batas sirkuit korosi yang konsisten agar penilaian RBI mencerminkan keseragaman mekanisme kerusakan.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria pengelompokan corrosion loop: kesamaan kimia fluida, suhu operasi, tekanan, material konstruksi, serta kondisi isolasi/lingkungan; penentuan unit batas inventori untuk perhitungan massa rilis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Corrosion loop; inventory group; representative fluid; API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan segmen pipa 08-HC-1042 yang berinsulasi di luar ruang (terpapar hujan) dari segmen kering di dalam bangunan. Tetapkan batas katup isolasi darurat terdekat sebagai batas inventori fluida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari total 320 m jalur pipa 8 inci, 185 m dikelompokkan dalam loop CL-CUI-04 (luar ruang, 95 °C, baja karbon berinsulasi) dan 135 m dalam loop CL-DRY-02. Latihan: sebutkan dua alasan mengapa pipa baja tahan karat 316L tidak boleh digabung ke loop baja karbon.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan diagram P&ID baru; segmentasi memanfaatkan P&ID revisi mutakhir yang diverifikasi di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan Probability of Failure (PoF) dan Consequence of Failure (CoF) di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pipa berinsulasi dan tidak berinsulasi ke dalam satu loop risiko sehingga nilai PoF tertinggi tertutup oleh nilai rata-rata.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>B. Perhitungan Probability of Failure (PoF) dengan damage factor CUI</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 3.B mencakup perhitungan probability of failure (pof) dengan damage factor cui dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang kegagalan tahunan peralatan akibat CUI menggunakan faktor kerusakan (damage factor) dan manajemen sistem integritas.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur persamaan PoF API RP 581: perkalian frekuensi kegagalan generik ($gff$), faktor kerusakan gabungan ($D_f$), dan faktor sistem manajemen keselamatan ($F_{MS}$); pengaruh usia layanan, laju korosi CUI, dan efektivitas inspeksi sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_f(t) = gff_{\text{total}} \cdot D_f(t) \cdot F_{MS}$, dengan $P_f(t)$ peluang kegagalan (kejadian/tahun), $D_f(t)$ faktor kerusakan tak berdimensi, dan $F_{MS}$ faktor sistem manajemen (umumnya $0{,}1$ hingga $10$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: ambil nilai $gff_{\text{total}}$ dari tabel referensi API RP 581 untuk pipa 8 inci. Langkah 2: hitung rasio pengurangan ketebalan $A_{rt}$ berdasarkan laju korosi CUI. Langkah 3: tentukan kategori kepercayaan data inspeksi untuk mendapatkan $D_f$. Langkah 4: kalikan dengan $F_{MS}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan $gff_{\text{total}} = 3{,}06 \times 10^{-5}$ per tahun, $D_f = 180$ (akibat CUI tanpa inspeksi efektif selama 15 tahun), dan $F_{MS} = 1{,}0$. Maka $P_f = 3{,}06 \times 10^{-5} \times 180 \times 1{,}0 = 5{,}51 \times 10^{-3}$ kejadian/tahun. Latihan: hitung penurunan $P_f$ jika inspeksi efektif menurunkan $D_f$ menjadi 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mereproduksi seluruh tabel lookup resmi berhak cipta API RP 581; nilai ilustratif diberi penandaan untuk latihan metodologis.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai PoF dikombinasikan dengan nilai CoF pada subbab 3.C untuk menghasilkan tingkat risiko di subbab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $F_{MS}$ rendah (optimistis) tanpa bukti audit independen atas kepatuhan sistem manajemen keselamatan proses.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>C. Pemodelan Consequence of Failure (CoF) untuk kebocoran hidrokarbon</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 3.C mencakup pemodelan consequence of failure (cof) untuk kebocoran hidrokarbon dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan besaran konsekuensi finansial dan area dampak keselamatan akibat kebocoran lubang kecil hingga pecah penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Skenario ukuran lubang API RP 581 (kecil, sedang, besar, rupture); perhitungan laju rilis fluida cair/uap, penaksiran massa terlepas dalam 3 menit respons deteksi-isolasi, estimasi area dampak mudah terbakar/beracun, serta biaya kerusakan aset.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CoF (Consequence of Failure); $CA$ (Consequence Area, m²); $FC$ (Financial Consequence, USD); $t_{\text{det}}$ (waktu deteksi); $t_{\text{iso}}$ (waktu isolasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan fluida representatif (setara heptana/nafta C7–C8). Tentukan tekanan dan suhu operasi. Hitung laju kebocoran untuk setiap kategori lubang dan bobot probabilitas kondisionalnya guna memperoleh konsekuensi rata-rata berbobot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika area dampak keselamatan terhitung sebesar 1.450 m² dan total biaya konsekuensi finansial mencapai USD 1.800.000 (gabungan perbaikan, downtime produksi, dan pemulihan lingkungan), aset masuk kategori CoF tinggi. Latihan: analisis dampak penurunan waktu isolasi katup otomatis dari 10 menit ke 3 menit terhadap massa rilis.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan dispersi CFD tiga dimensi dan simulasi ledakan uap detail berada di luar cakupan RBI semi-kuantitatif bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan $P_f(t)$ di subbab 3.D untuk menyusun matriks risiko 5×5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan fluida bertekanan rendah selalu memiliki konsekuensi rendah tanpa memeriksa sifat toksisitas atau potensi terbakar.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>D. Pemetaan risiko pada matriks 5×5 dan penentuan target risiko</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 3.D mencakup pemetaan risiko pada matriks 5×5 dan penentuan target risiko dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai risiko dan memvisualisasikan posisi aset pada matriks risiko fasilitas untuk memprioritaskan tindakan.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi risiko kuantitatif sebagai perkalian peluang dan konsekuensi; ambang batas kategori risiko Rendah, Sedang, Menengah-Tinggi, dan Tinggi; pergeseran titik risiko seiring waktu (risk curve).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R(t) = P_f(t) \times CoF(t)$, dengan satuan area risiko (m²/tahun) atau finansial (USD/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot koordinat $(PoF, CoF)$ untuk pipa 08-HC-1042 saat ini dan proyeksi 3 tahun mendatang tanpa inspeksi. Bandingkan dengan batas risiko maksimum yang dapat diterima (risk target) perusahaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $P_f = 5{,}51 \times 10^{-3}$/tahun dan $FC = 1.800.000$ USD, risiko finansial tahunan mencapai USD 9.918/tahun pada koordinat matriks PoF 4 / CoF D (Risiko Menengah-Tinggi). Latihan: tentukan posisi titik risiko bila $D_f$ berhasil diturunkan dari 180 menjadi 15 setelah perbaikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Ambang batas angka matriks 5×5 bersifat spesifik terhadap toleransi risiko tiap perusahaan dan tidak diseragamkan lintas negara.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan cakupan serta jadwal inspeksi terarah pada subbab 3.E dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan batas risiko terlalu longgar semata-mata untuk menghemat biaya inspeksi pada periode turnaround berjalan.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>E. Optimasi efektivitas dan interval inspeksi pengganti aturan preskriptif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 3.E mencakup optimasi efektivitas dan interval inspeksi pengganti aturan preskriptif dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan tingkat efektivitas inspeksi (A sampai E) dan interval inspeksi berikutnya berdasarkan kurva penurunan risiko.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori efektivitas API RP 581: A (sangat efektif, mis. pengupasan 100% + UT grid), B (biasanya efektif), C (cukup efektif), D (kurang efektif), E (tidak ada inspeksi); penggantian batas preskriptif API 570 Kelas 1 (maks. 5 tahun) dengan batas risiko.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>API 570 (Edisi 5, Februari 2024); Inspection Effectiveness (A–E); remaining life $RL$; target risk date.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji beberapa kombinasi efektivitas dan tanggal inspeksi dalam perangkat lunak atau lembar hitung RBI. Pilih jadwal paling ekonomis yang menjaga $R(t)$ selalu tetap pada zona aman sepanjang siklus operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tanpa tindakan risiko melewati batas pada bulan ke-14, inspeksi kategori C (PEC saja pada 30% panjang) hanya menunda risiko 8 bulan, sedangkan inspeksi kategori B/A pada titik kritis mengembalikan interval ke 48 bulan. Latihan: bandingkan efisiensi biaya 2 kali inspeksi D vs 1 kali inspeksi B.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila regulasi setempat mewajibkan batas waktu inspeksi statuter tetap, aturan statuter wajib dipatuhi sebagai batas atas mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan rencana kerja inspeksi rinci yang dieksekusi di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut inspeksi visual eksternal jaket sebagai inspeksi efektivitas tinggi (A/B) terhadap kerusakan CUI di dalam.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>F. Audit kualitas data RBI dan pencatatan asumsi konservatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 3.F mencakup audit kualitas data rbi dan pencatatan asumsi konservatif dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin setiap keluaran perhitungan RBI dapat diaudit, ditelusuri asumsi ketidaktahuannya, dan diperbarui bila data baru masuk.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar cek kualitas data input (suhu ekstrem, laju korosi estimasi, ketebalan nominal, material aktual); dokumentasi asumsi konservatif untuk celah data; siklus tinjauan ulang (evergreen RBI).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evergreen RBI; data confidence rating; assumption log; management sign-off.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau seluruh parameter masukan RBI bersama insinyur proses dan inspektur. Tandai parameter yang masih berupa estimasi. Buat rencana penutupan celah data dalam rekomendasi inspeksi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan laju korosi estimasi 0,30 mm/tahun dari API RP 583 untuk kondisi basah sementara dicatat pada log asumsi dan dijadwalkan diganti data UT aktual pasca-inspeksi Bab 4. Latihan: identifikasi 3 asumsi input RBI yang paling sensitif mengubah nilai $D_f$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tata kelola tanda tangan digital atau arsitektur perangkat lunak komersial tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat pemutakhiran data pasca-pengukuran Bab 4 dan pengintegrasian CCD pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan studi RBI membeku selama 10 tahun tanpa pernah memperbarui nilai laju korosi setelah terjadi perubahan bahan baku.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); API 570 Edisi 5 (2024).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kasus 1 — Eksekusi Inspeksi Terarah dan Karakterisasi Ketebalan</h2></summary>

<p><strong>Catatan:</strong> Setelah RBI menandai jalur pipa 08-HC-1042 sebagai risiko tinggi, bab ini membahas eksekusi pengupasan insulasi terarah, pemetaan ketebalan ultrasonik (UT), analisis statistik data ketebalan, serta perhitungan laju korosi dan umur sisa yang menjadi input langsung evaluasi FFS.</p>

  <details>
  <summary><h3>A. Strategi pembukaan insulasi terarah dan perluasan area (extent rule)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 4.A mencakup strategi pembukaan insulasi terarah dan perluasan area (extent rule) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun aturan praktis berapa luas insulasi yang harus dibuka bila ditemukan kerusakan jaket atau anomali PEC/RT.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria prioritas lokasi pembukaan (indikasi NDE, titik rendah, tumpuan, percabangan); aturan perluasan area (extent rule) minimal 300–600 mm ke kedua sisi dari tepi terluar zona korosi sampai ditemukan baja sehat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Extent rule; insulation stripping; surface preparation (SSPC-SP2/SP3 atau blasting ringan); NDT prep.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai perimeter lokasi anomali di jaket. Buka insulasi dengan prosedur kerja aman (izin kerja panas/dingin sesuai lokasi). Bersihkan kerak oksida dengan sikat kawat hingga logam dasar rata sebelum penempatan probe UT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika area korosi teramati sepanjang 220 mm dekat tumpuan PS-14, insulasi wajib diperluas 450 mm ke kiri dan kanan hingga ketebalan dinding kembali melampaui 6,5 mm. Latihan: buat peta zona buka insulasi untuk 4 titik anomali berdekatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan limbah insulasi yang mengandung asbes atau serat mineral khusus tunduk pada peraturan K3L setempat dan tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil penapisan Bab 2 dengan pengambilan data ketebalan presisi pada subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuka lubang jendela kecil 10 × 10 cm tepat di titik baca CML sehingga area korosi yang lebih parah di sebelahnya tidak terlihat.</p>
  <p><em>Sumber: API 570 Edisi 5 (2024); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021).</em></p>
  </details>

  <details>
  <summary><h3>B. Pemetaan ketebalan UT grid dan pengukuran kedalaman pit</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 4.B mencakup pemetaan ketebalan ut grid dan pengukuran kedalaman pit dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan data ketebalan dinding pipa yang akurat untuk membedakan penipisan merata dari korosi lokal/pitting.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan transduser ultrasonik dual-element untuk permukaan korosif kasar; kerapatan grid (25 × 25 mm atau 50 × 50 mm); penggunaan pit gauge digital untuk lubang terisolasi dan dokumentasi foto berskala.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>UT thickness mapping (C-scan/grid); pit gauge; couplant suhu tinggi; dual-element transducer; resolution 0,1 mm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasi blok langkah baja karbon sesuai tebal perkiraan (2–10 mm). Rekam nilai ketebalan pada matriks aksial-keliling $(s, c)$ dengan origin yang ditandai permanen pada pipa agar dapat diulang pada inspeksi mendatang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemetaan pada area terkorosi 200 × 150 mm menghasilkan nilai ketebalan rata-rata $t_{\text{avg}} = 4{,}55\text{ mm}$, rata-rata profil kritis $t_{\text{am}} = 4{,}20\text{ mm}$, dan ketebalan minimum lokal $t_{\text{mm}} = 3{,}10\text{ mm}$ pada cekungan berdiameter 35 mm. Latihan: tentukan jarak grid minimum agar pit berdiameter 30 mm tidak terlewat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kualifikasi personel ASNT/ISO 9712 maupun fisika gelombang geser Phased Array UT untuk deteksi retak las.</p>
  <h4>Keterkaitan</h4>
  <p>Data grid $(s, c)$ dipakai secara langsung untuk analisis statistik (4.C) dan profil FFS Bagian 4/5 (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil satu titik baca UT dengan probe lebar di atas permukaan berkerak tanpa mengikis produk korosi, menghasilkan pembacaan lebih tebal dari kenyataan.</p>
  <p><em>Sumber: API 570 Edisi 5 (2024); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021).</em></p>
  </details>

  <details>
  <summary><h3>C. Koreksi statistik nilai ekstrem dan verifikasi pembacaan tipis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 4.C mencakup koreksi statistik nilai ekstrem dan verifikasi pembacaan tipis dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi sebaran data ketebalan untuk menghindari bias rata-rata dan memenuhi rekomendasi verifikasi API 579-1 Edisi 2021.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi nilai minimum (Gumbel/ekstrem) untuk sampel korosi lokal; deteksi pencilan (outlier) akibat salah tempel probe; ketentuan API 579-1 (2021) untuk memvalidasi pembacaan ketebalan kurang dari atau sama dengan 2,5 mm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gumbel extreme value; mean $\bar{t}$; simpangan baku $s_t$; persentil ke-5 $t_{05}$; ambang validasi API 579-1 ($2{,}5\text{ mm}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau seluruh nilai yang menyimpang lebih dari $2s_t$ dari rata-rata. Lakukan pengukuran ulang langsung pada titik minimum dengan dua probe berbeda atau verifikasi menggunakan RT bila nilai berada dekat 2,5 mm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 60 pembacaan grid dengan $\bar{t} = 4{,}55\text{ mm}$ dan $s_t = 0{,}62\text{ mm}$, nilai $t_{\text{min}} = 3{,}10\text{ mm}$ berada sekitar $2{,}34 s_t$ lebih rendah dari rata-rata sehingga wajib diverifikasi ulang secara visual dan pit gauge. Latihan: tentukan apakah pembacaan tunggal 2,20 mm boleh langsung dipakai tanpa konfirmasi ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan statistik teori keandalan parametrik tingkat lanjut (Weibull/Bayesian hierarchical) berada di luar lingkup kerja lapangan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan input ketebalan untuk laju korosi (4.D) dan evaluasi FFS (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus titik baca paling tipis dari laporan karena dianggap data pencilan kesalahan alat tanpa mengecek kondisi fisik pipa.</p>
  <p><em>Sumber: API 570 Edisi 5 (2024); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021).</em></p>
  </details>

  <details>
  <summary><h3>D. Perhitungan laju korosi jangka pendek dan jangka panjang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 4.D mencakup perhitungan laju korosi jangka pendek dan jangka panjang dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju penipisan dinding ($CR_{LT}$ dan $CR_{ST}$) sesuai API 570 Edisi 5 (2024) dan memilih nilai paling representatif.</p>
  <h4>Poin bahasan</h4>
  <p>Laju korosi jangka panjang berdasarkan ketebalan awal ($t_{\text{furn}}$ atau $t_{\text{init}}$); laju korosi jangka pendek berdasarkan dua inspeksi terakhir; alasan memilih nilai konservatif ketika kondisi insulasi memburuk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CR_{LT} = \frac{t_{\text{init}} - t_{\text{act}}}{\Delta t_{LT}}$; $CR_{ST} = \frac{t_{\text{prev}} - t_{\text{act}}}{\Delta t_{ST}}$ (satuan mm/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: gunakan $t_{\text{furn}} = 7{,}158\text{ mm}$ (usia 15 tahun), $t_{\text{prev}} = 6{,}80\text{ mm}$ (5 tahun lalu), dan nilai minimum terverifikasi $t_{\text{act}} = 3{,}60\text{ mm}$. Langkah 2: hitung keduanya. Langkah 3: pilih nilai terbesar atau nilai sesuai riwayat perubahan layanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil verifikasi Python: $CR_{LT} = (7{,}158 - 3{,}60)/15 = 0{,}237\text{ mm/tahun}$ dan $CR_{ST} = (6{,}80 - 3{,}60)/5 = 0{,}640\text{ mm/tahun}$. Lonjakan hampir tiga kali lipat ini mengindikasikan insulasi basah parah dalam 5 tahun terakhir. Latihan: hitung $CR_{ST}$ bila $t_{\text{act}}$ turun menjadi 3,10 mm pada inspeksi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus linear ini mengasumsikan laju korosi konstan pada masing-masing interval; tidak memperhitungkan akselerasi non-linear bila lingkungan berubah drastis.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada perhitungan umur sisa ($RL$) di subbab 4.E dan penentuan Corrosion Allowance masa depan ($FCA$) pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $CR_{LT}$ saja karena angkanya lebih kecil padahal kerusakan jaket baru terjadi 4 tahun terakhir dan terdeteksi pada $CR_{ST}$.</p>
  <p><em>Sumber: API 570 Edisi 5 (2024); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021).</em></p>
  </details>

  <details>
  <summary><h3>E. Estimasi umur sisa (Remaining Life) terhadap ketebalan minimum dan struktural</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 4.E mencakup estimasi umur sisa (remaining life) terhadap ketebalan minimum dan struktural dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisa masa pakai aman jalur pipa berdasarkan dua batas ketebalan: tekanan ($t_{\min}$) dan batas struktural ($t_{\text{struct}}$).</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan $t_{\min}$ tekan ASME B31.3; perbedaan batas tekanan dengan ketebalan struktural minimum (2,50 mm untuk mencegah kegagalan lentur/penanganan); penentuan tanggal inspeksi berikutnya sesuai aturan setengah umur sisa API 570.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$RL = \frac{t_{\text{act}} - t_{\text{req}}}{CR}$, dengan $t_{\text{req}} = \max(t_{\min}, t_{\text{struct}})$ (mm) dan $CR$ laju korosi terpilih (mm/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $t_{\min}$ (1,423 mm dari ASME B31.3, dirinci pada Bab 5) dan $t_{\text{struct}} = 2{,}50\text{ mm}$. Gunakan $CR_{ST} = 0{,}640\text{ mm/tahun}$ untuk proyeksi konservatif jangka pendek. Bandingkan hasil setengah $RL$ terhadap batas maksimum API 570.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $t_{\text{act}} = 3{,}60\text{ mm}$: terhadap $t_{\min} = 1{,}423\text{ mm}$, $RL_{LT} = 9{,}18\text{ tahun}$ dan $RL_{ST} = 3{,}40\text{ tahun}$; terhadap $t_{\text{struct}} = 2{,}50\text{ mm}$, $RL_{ST} = (3{,}60 - 2{,}50)/0{,}640 = 1{,}72\text{ tahun}$. Interval inspeksi berikutnya adalah $RL/2 = 0{,}86\text{ tahun}$ (~10 bulan) bila tidak diperbaiki. Latihan: hitung kembali $RL$ jika CUI dihentikan sehingga $CR$ turun menjadi 0,05 mm/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan beban angin, gempa, atau tegangan ekspansi termal berat yang dapat menuntut nilai $t_{\text{struct}}$ lebih besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan urgensi dilakukannya analisis Fitness-For-Service pada Bab 5 dan keputusan perbaikan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung umur sisa hanya terhadap ketebalan tekan ($t_{\min}$) sebesar 1,42 mm tanpa memeriksa batas struktural minimum pipa di lapangan.</p>
  <p><em>Sumber: API 570 Edisi 5 (2024); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Kasus 1 — Evaluasi Fitness-For-Service (FFS) API 579-1 Bagian 4 dan 5</h2></summary>

<p><strong>Catatan:</strong> Ketika ketebalan lokal pipa turun mendekati batas peringatan, bab ini memandu penilaian kelayakan operasi terkuantifikasi menggunakan API 579-1/ASME FFS-1 Edisi Desember 2021 (Bagian 4 kehilangan logam merata dan Bagian 5 kehilangan logam lokal).</p>

  <details>
  <summary><h3>A. Parameter desain ASME B31.3 dan perhitungan ketebalan tekan minimum</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 5.A mencakup parameter desain asme b31.3 dan perhitungan ketebalan tekan minimum dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi nilai $t_{\min}$ tekan untuk pipa lurus tanpa kampuh berdasarkan tegangan izin dan faktor desain ASME B31.3.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus dasar pipa silinder bertekanan internal ASME B31.3 (Pers. 3a); penentuan koefisien $Y$ (0,4 untuk baja karbon hingga 482 °C), faktor kualitas las $E$ (1,0 seamless), dan faktor kekuatan las $W$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\min} = \frac{P \cdot OD}{2(S \cdot E \cdot W + P \cdot Y)}$, dengan $P$ tekanan desain (MPa), $OD$ diameter luar (mm), $S$ tegangan izin (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan seluruh parameter desain dalam satuan konsisten SI (MPa dan mm). Pastikan $S$ diambil pada temperatur desain maksimum (110 °C), bukan temperatur kamar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 08-HC-1042: $P = 1{,}8\text{ MPa}$, $OD = 219{,}1\text{ mm}$, $S = 137{,}9\text{ MPa}$, $E = 1{,}0$, $W = 1{,}0$, $Y = 0{,}4$. Perhitungan Python menghasilkan $t_{\min} = 1{,}423\text{ mm}$. Latihan: hitung kenaikan $t_{\min}$ jika tekanan desain dinaikkan menjadi 2,8 MPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk pipa lurus berdiameter tipis ($t < OD/6$); area percabangan tee dan elbow memerlukan faktor geometri terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai $t_{\min}$ menjadi penyebut utama rasio ketebalan ($R_t$) dan evaluasi $MAWP$ di subbab 5.B hingga 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter dalam ($ID$) pada rumus ASME B31.3 alih-alih diameter luar ($OD$) seperti yang disyaratkan kode.</p>
  <p><em>Sumber: API 579-1/ASME FFS-1 (2021, Bagian 4–6); ASME B31.3.</em></p>
  </details>

  <details>
  <summary><h3>B. Konsep Remaining Strength Factor (RSF) dan kriteria penerimaan FFS</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 5.B mencakup konsep remaining strength factor (rsf) dan kriteria penerimaan ffs dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep kekuatan sisa ($RSF$) sebagai pembanding beban batas komponen cacat terhadap komponen utuh.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $RSF$ sebagai rasio beban batas terdegradasi terhadap utuh; nilai ambang batas izin standar $RSF_a = 0{,}90$ untuk peralatan proses umum (API 579-1/ASME FFS-1 Edisi 2021); implikasi bila $RSF < RSF_a$ (derating tekanan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$RSF = \frac{L_{DC}}{L_{UC}} \ge RSF_a$ (umumnya $0{,}90$); $MAWP_r = MAWP \cdot \left(\frac{RSF}{RSF_a}\right)$ bila $RSF < RSF_a$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $RSF$ hasil perhitungan Level 1 atau Level 2 terhadap $RSF_a = 0{,}90$. Bila nilai melampaui atau sama dengan 0,90, komponen layak beroperasi pada $MAWP$ penuh dengan catatan tunjangan korosi $FCA$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu segmen pipa memiliki $MAWP$ utuh 6,0 MPa tetapi $RSF = 0{,}81 < 0{,}90$, maka tekanan kerja maksimum ter-derating adalah $MAWP_r = 6{,}0 \times (0{,}81/0{,}90) = 5{,}40\text{ MPa}$. Latihan: tafsirkan apakah $RSF = 0{,}94$ memungkinkan kelanjutan operasi tanpa menurunkan tekanan kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penurunan nilai $RSF_a$ kustom lebih rendah dari 0,90 yang membutuhkan persetujuan rekayasa tingkat tinggi dan analisis Level 3 elemen hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kriteria penerimaan untuk Bagian 4 (5.C) dan Bagian 5 (5.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa $RSF = 0{,}90$ berarti sisa ketebalan pipa tinggal 90% dari tebal nominal padahal keduanya besaran fisik yang berbeda.</p>
  <p><em>Sumber: API 579-1/ASME FFS-1 (2021, Bagian 4–6); ASME B31.3.</em></p>
  </details>

  <details>
  <summary><h3>C. Evaluasi Level 1 kehilangan logam merata (API 579-1 Bagian 4)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 5.C mencakup evaluasi level 1 kehilangan logam merata (api 579-1 bagian 4) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan asesmen Level 1 untuk area penipisan luas dengan membandingkan ketebalan rata-rata terhadap $t_{\min}$ dan menghitung $MAWP$.</p>
  <h4>Poin bahasan</h4>
  <p>Penentuan $t_{am}$ (rata-rata ketebalan profil penipisan kritis sepanjang panjang rata-rata $L$), pengurangan tunjangan korosi masa depan ($FCA$), dan verifikasi $MAWP$ aktual pipa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$MAWP_{\text{aktual}} = \frac{2 \cdot S \cdot E \cdot W \cdot t_{am}}{OD - 2 \cdot Y \cdot t_{am}}$; syarat lulus Level 1: $t_{am} - FCA \ge t_{\min}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah profil ketebalan memenuhi kriteria variasi ketebalan Bagian 4. Hitung $t_{am} - FCA$ menggunakan laju korosi Bab 4 untuk periode operasi hingga turnaround berikutnya (2 tahun). Bandingkan terhadap $t_{\min}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $t_{am} = 4{,}20\text{ mm}$ dan $FCA = 0$ (sesaat setelah inspeksi), $MAWP_{\text{aktual}} = 5{,}369\text{ MPa}$ dan rasio $t_{am}/t_{\min} = 2{,}953$. Bila digunakan $FCA = 0{,}640 \times 2 = 1{,}28\text{ mm}$, sisa efektif $2{,}92\text{ mm} > 1{,}423\text{ mm}$. Latihan: uji ulang kelulusan bila periode operasi diperpanjang menjadi 5 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Bagian 4 tidak boleh digunakan sendirian bila terdapat cekungan/pitting lokal dalam yang jauh lebih tipis daripada rata-rata.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah skrining sebelum melangkah ke kehilangan logam lokal Bagian 5 pada subbab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan $FCA$ untuk operasi beberapa tahun ke depan sehingga komponen terlihat aman hari ini padahal gagal sebelum jadwal turnaround.</p>
  <p><em>Sumber: API 579-1/ASME FFS-1 (2021, Bagian 4–6); ASME B31.3.</em></p>
  </details>

  <details>
  <summary><h3>D. Evaluasi Level 2 kehilangan logam lokal (API 579-1 Bagian 5)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 5.D mencakup evaluasi level 2 kehilangan logam lokal (api 579-1 bagian 5) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan penilaian kehilangan logam lokal (LTA) untuk cekungan CUI yang lebih dalam dari profil rata-rata.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter panjang aksial cacat ($s$), parameter ketebalan sisa ($R_t$), parameter panjang shell ($\lambda$), dan faktor Folias ($M_t$) untuk menghitung $RSF$ lokal pada dinding silinder.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_t = \frac{t_{mm} - FCA}{t_{\min}}$; $\lambda = \frac{1{,}285 \cdot s}{\sqrt{D \cdot t_{\min}}}$; $M_t$ (faktor pengali tegangan akibat geometri cekungan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan profil ketebalan minimum sepanjang aksial ($s$) dan keliling ($c$). Hitung $R_t$ dan $\lambda$. Cek kurva penyaringan Level 1 terlebih dahulu; jika tidak lulus atau berada pada batas kritis, lanjutkan perhitungan $RSF$ Level 2 memakai integrasi profil Folias.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada cekungan lokal 08-HC-1042 dengan $t_{mm} = 3{,}10\text{ mm}$ dan $FCA = 0$, rasio $R_t = 3{,}10/1{,}423 = 2{,}179$. Rasio melampaui 1,0 menunjukkan pipa masih memiliki margin tekanan internal kuat selama korosi tidak meluas tajam. Latihan: hitung nilai $\lambda$ bila panjang aksial cacat $s = 80\text{ mm}$ dan $D = 212{,}9\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ini terbatas pada beban tekanan internal dominan; jika ada beban lentur pipa besar akibat tumpuan macet, beban tambahan harus dimasukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan dasar kuantitatif bagi tim untuk memilih apakah perlu perbaikan sementara atau penggantian penuh pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur panjang aksial cacat ($s$) secara kasar tanpa menyertakan daerah transisi penipisan hingga mencapai ketebalan sehat.</p>
  <p><em>Sumber: API 579-1/ASME FFS-1 (2021, Bagian 4–6); ASME B31.3.</em></p>
  </details>

  <details>
  <summary><h3>E. Validasi ketebalan <= 2,5 mm dan pemeriksaan pitting Bagian 6</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 5.E mencakup validasi ketebalan <= 2,5 mm dan pemeriksaan pitting bagian 6 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kepatuhan terhadap persyaratan validasi baru edisi 2021 untuk pembacaan tipis serta kapan harus beralih ke evaluasi pitting.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang batas validasi ketebalan 2,5 mm (0,100 inci) pada API 579-1 Edisi 2021 (Bagian 4, 5, dan 6); kriteria pembeda antara LTA (lebar signifikan) dan pitting terisolasi/tersebar Bagian 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>API 579-1/ASME FFS-1 (2021); pitting resistance ratio; threshold $2{,}5\text{ mm}$; thickness confirmation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah ada titik grid UT yang bernilai $\le 2{,}5\text{ mm}$. Bila ada, jadwalkan konfirmasi langsung dengan pit gauge dan/atau RT profil sebelum menerima hasil perhitungan FFS. Pisahkan pola lubang terisolasi berdiameter kecil ke metode Bagian 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam kasus 08-HC-1042, nilai $t_{mm} = 3{,}10\text{ mm}$ masih melampaui batas 2,5 mm, tetapi dengan proyeksi $CR_{ST} = 0{,}640\text{ mm/tahun}$, ketebalan akan menembus 2,5 mm dalam 0,94 tahun (~11 bulan) bila CUI dibiarkan. Latihan: susun kriteria inspeksi verifikasi untuk pipa dengan 3 titik pada 2,3–2,4 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan mekanika retak (fracture mechanics) Bagian 9 untuk cacat mirip retak seperti retak las atau ECSCC.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup gap ketidakpastian data pengukuran Bab 4 sebelum keputusan akhir di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan perhitungan perangkat lunak FFS otomatis tanpa memeriksa apakah ketebalan lokal telah memasuki zona rawan lubang tembus (pinhole leak).</p>
  <p><em>Sumber: API 579-1/ASME FFS-1 (2021, Bagian 4–6); ASME B31.3.</em></p>
  </details>

  <details>
  <summary><h3>F. Pelaporan rekayasa FFS dan syarat batas operasi sementara</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 5.F mencakup pelaporan rekayasa ffs dan syarat batas operasi sementara dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun dokumentasi formal hasil FFS yang siap diaudit dan disetujui oleh otoritas teknis pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen wajib laporan FFS (ringkasan eksekutif, basis data, perhitungan, asumsi, keputusan lanjut/derating, tanggal inspeksi ulang, dan tanda tangan insinyur berkualifikasi); penetapan syarat monitoring sementara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FFS Report; authorization to operate; conditional release; rerating certificate.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan lampiran data mentah UT grid, foto sebelum/sesudah pembersihan, lembar perhitungan terverifikasi, serta batas waktu berlakunya persetujuan operasi. Catat syarat inspeksi ulang wajib sebelum tanggal jatuh tempo.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan FFS 08-HC-1042 merekomendasikan operasi lanjut maksimal 10 bulan pada tekanan 1,8 MPa dengan syarat pengeringan/perbaikan jaket sementara dan pemantauan UT ulang pada bulan ke-6. Latihan: tulis butir syarat operasional yang wajib dimasukkan ke izin kerja operasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Persetujuan FFS merupakan dokumen teknis internal pemilik fasilitas dan tidak menggantikan persetujuan regulator bila diwajibkan hukum nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Dokumen ini diserahkan langsung ke proses keputusan perbaikan dan mitigasi pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan persetujuan operasi lanjut tanpa mencantumkan tanggal kedaluwarsa dan pemicu tindakan darurat jika terjadi kebocoran.</p>
  <p><em>Sumber: API 579-1/ASME FFS-1 (2021, Bagian 4–6); ASME B31.3.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kasus 1 — Keputusan Perbaikan, Derating, dan Mitigasi CUI</h2></summary>

<p><strong>Catatan:</strong> Bab penutup Kasus 1 menerjemahkan hasil FFS menjadi keputusan rekayasa dan finansial yang konkret: perbandingan opsi lanjut operasi bersyarat, perbaikan sementara (clamp/composite wrap), penggantian segmen permanen, hingga desain ulang sistem insulasi anti-CUI.</p>

  <details>
  <summary><h3>A. Matriks evaluasi opsi keputusan integritas pasca-FFS</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 6.A mencakup matriks evaluasi opsi keputusan integritas pasca-ffs dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara objektif empat opsi utama penanganan pipa berisiko CUI berdasarkan keselamatan, biaya, dan dampak jadwal.</p>
  <h4>Poin bahasan</h4>
  <p>Opsi 1: lanjut operasi + perbaikan insulasi (monitor ketat); Opsi 2: derating tekanan kerja; Opsi 3: perbaikan sementara (engineered composite wrap/leak clamp sesuai PCC-2); Opsi 4: penggantian segmen pipa penuh saat turnaround.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ASME PCC-2 (Repair of Pressure Equipment and Piping); engineered repair; temporary vs permanent repair; outage window.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri bobot pada empat kriteria: reduksi risiko keselamatan, kelayakan durasi (hingga turnaround berikutnya), biaya langsung perbaikan, dan kebutuhan penghentian operasi (downtime).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $RL_{ST}$ terhadap $t_{\text{struct}} = 2{,}50\text{ mm}$ hanya 1,72 tahun dan turnaround dijadwalkan 18 bulan lagi, opsi penggantian segmen permanen pada turnaround dikombinasikan perbaikan jaket sementara saat ini memberikan nilai risiko terendah. Latihan: buat matriks keputusan berbobot untuk pipa yang $RL$-nya tersisa 4 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mencakup metode perhitungan tebal lilitan serat komposit secara detail (ranah ASME PCC-2 Bagian 4).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan seluruh keluaran Bab 4 dan Bab 5, serta terhubung ke analisis biaya siklus hidup pada subbab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang clamp perbaikan sementara tanpa batas waktu penggantian sehingga berubah menjadi perbaikan permanen yang tidak disetujui kode.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); ASME PCC-2; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>B. Analisis biaya siklus hidup (LCC) antara perbaikan sementara dan penggantian</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 6.B mencakup analisis biaya siklus hidup (lcc) antara perbaikan sementara dan penggantian dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perbandingan total biaya kepemilikan antara menunda penggantian menggunakan mitigasi sementara versus mengganti lebih cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen biaya langsung (material, scaffolding, las, NDE, insulasi), biaya tidak langsung (kehilangan produksi akibat shutdown darurat), dan nilai waktu uang sederhana (NPV/EAC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$LCC = C_{\text{cap}} + \sum_{t=1}^{n} \frac{C_{\text{op},t} + C_{\text{risk},t}}{(1+r)^t}$, dengan $r$ tingkat diskonto tahunan dan $C_{\text{risk},t} = P_f(t) \cdot CoF$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung estimasi biaya total selama horizon 5 tahun untuk dua skenario: (A) ganti saat turnaround terencana; (B) perbaikan sementara berulang plus inspeksi intensif tiap tahun. Bandingkan selisih risikonya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggantian segmen 12 m saat turnaround terencana berbiaya USD 28.000 dengan risiko sisa rendah, sedangkan shutdown tak terencana akibat kebocoran dapat mencapai USD 180.000. Biaya perbaikan jaket sementara USD 3.500 sangat ekonomis sebagai jembatan 18 bulan. Latihan: hitung titik impas (break-even) jika downtime darurat bernilai USD 50.000/hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tingkat diskonto dan tarif kerugian produksi harus disesuaikan dengan data finansial internal pabrik masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung prioritisasi portofolio biaya pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan biaya material pipa tanpa memperhitungkan biaya perancah (scaffolding), pengujian NDE, dan risiko kehilangan produksi.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); ASME PCC-2; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>C. Desain ulang insulasi, jaket pelindung, dan sistem pembuangan air</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 6.C mencakup desain ulang insulasi, jaket pelindung, dan sistem pembuangan air dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan praktik terbaik API RP 583 Edisi 3 (2026) untuk menghilangkan jebakan air agar CUI tidak berulang pada segmen baru.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan insulasi hidrofobik/rendah klorida, detail tumpang tindih jaket (overlap minimal 50 mm mengarah ke bawah mengikuti gravitasi), penutup ujung (end caps), penyegelan penetrasi dengan mastic/caulking tahan UV, dan lubang drainase.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Water-shedding design; hydrophobic insulation; overlap orientation; drain hole; personnel protection cage.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau apakah insulasi benar-benar diperlukan untuk proses atau hanya perlindungan personel. Bila hanya perlindungan personel, pertimbangkan penggantian insulasi dengan sangkar pelindung (cage/guard) agar pipa dapat diperiksa visual langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada segmen pengganti 08-HC-1042, 100% insulasi perlindungan personel diganti sangkar kawat galvanis, sedangkan area proses utama diberi insulasi wol hidrofobik dengan overlap jaket rapat ke arah bawah. Latihan: identifikasi 4 kesalahan pemasangan jaket yang paling sering menjebak air hujan.</p>
  <h4>Batas Cakupan</h4>
  <p>Spesifikasi termal efisiensi kehilangan panas insulasi mengikuti perhitungan energi utilitas pabrik, bukan fokus utama integritas ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan mitigasi langsung dari pelajaran survei visual Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang ulang jenis insulasi dan detail jaket yang persis sama setelah mengganti pipa sehingga CUI akan kembali muncul dalam 5 tahun.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); ASME PCC-2; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>D. Pelapisan pelindung di bawah insulasi (TSA dan sistem coating)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 6.D mencakup pelapisan pelindung di bawah insulasi (tsa dan sistem coating) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai pemilihan pelapis permukaan tahan korosi dan panas untuk memperpanjang umur pipa baja karbon di bawah insulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Sistem coating organik suhu tinggi (epoksi fenolik/novolak) versus Thermal Spray Aluminum (TSA) yang memberi perlindungan penghalang sekaligus katodik; pentingnya persiapan permukaan blasting sesuai spesifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TSA (Thermal Spray Aluminum); DFT (Dry Film Thickness); abrasive blasting Sa 2.5; cathodic protection barrier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan rentang suhu operasi dengan tabel ketahanan pelapis API RP 583. Pastikan pengawasan mutu (QA/QC) saat pengaplikasian meliputi pemeriksaan kadar garam permukaan, kekasaran profil, dan ketebalan film kering.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pipa baja karbon beroperasi 95 °C dengan kondisi lembap luar ruang, sistem TSA ketebalan 200–300 μm memberikan proteksi jangka panjang lebih dari 20 tahun tanpa risiko pengelupasan cepat akibat siklus termal. Latihan: bandingkan keunggulan biaya awal vs umur pakai TSA dibanding epoksi fenolik.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur pengoperasian alat semprot termal busur listrik (arc-spray) dan uji daya rekat tarik spesifik mengacu pada standar NACE/AMPP terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar konstruksi ulang saat penutupan temuan CUI dan diperbarui pada CCD Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaplikasikan cat primer alkyd standar di bawah insulasi panas yang akan langsung rusak dalam beberapa bulan akibat uap lembap.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); ASME PCC-2; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>E. Penutupan siklus Kasus 1 dan pembaruan dokumen integritas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 6.E mencakup penutupan siklus kasus 1 dan pembaruan dokumen integritas dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh hasil perbaikan, ketebalan baru (new baseline), dan penutupan rekomendasi tersinkronisasi penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Inspeksi akhir QA/QC pasca-penggantian (RT/UT las baru, uji hidrostatik/pneumatik bila berlaku, pembacaan baseline CML baru); pembaruan peta isometrik, IDMS, dan penurunan kembali skor PoF pada model RBI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>New baseline; MOC closure; RBI update; P&ID redline; close-out audit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tebal aktual pipa baru sebagai $t_{\text{init}}$ baru pada IDMS. Ubah status rekomendasi REC-2026-041 menjadi tertutup hanya setelah bukti foto, laporan NDT las, dan sertifikat uji masuk repositori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah segmen 08-HC-1042 diganti pipa baru $t_{\text{init}} = 8{,}18\text{ mm}$ dengan pelapis TSA, laju korosi proyeksi diturunkan ke 0,05 mm/tahun dan status risiko pada matriks RBI kembali dari Menengah-Tinggi menjadi Rendah. Latihan: buat daftar 6 dokumen wajib yang harus diperbarui saat menutup Kasus 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup arsip hukum kepemilikan aset komersial antar-perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri Kasus 1 dan menjadi templat penutupan yang disandingkan dengan Kasus 2 (Bab 11) dan Kasus 3 (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup work order di CMMS begitu pipa selesai dilas tanpa pernah memperbarui nilai ketebalan awal pada perangkat lunak RBI.</p>
  <p><em>Sumber: API RP 583 Edisi 3 (2026); ASME PCC-2; API 570 Edisi 5 (2024).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Kasus 2 — Kronologi Kebocoran Bejana Tekan dan Tanggap Darurat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka Kasus 2: kebocoran pada bejana pemisah tiga fasa (ASME VIII Div. 1) bertekanan desain 2,5 MPa. Pembahasan fokus pada kronologi kehilangan selubung fluida, isolasi energi darurat, pelestarian bukti fisik sesuai API RP 585, dan klasifikasi awal tingkat insiden.</p>

  <details>
  <summary><h3>A. Identitas rekayasa bejana pemisah tiga fasa V-301</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 7.A mencakup identitas rekayasa bejana pemisah tiga fasa v-301 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan spesifikasi dasar bejana tekan untuk dijadikan acuan verifikasi desain dan perhitungan pasca-insiden.</p>
  <h4>Poin bahasan</h4>
  <p>Diameter dalam $D_i = 2.000\text{ mm}$, tekanan desain $P_d = 2{,}5\text{ MPa}$, material cangkang SA-516 Gr 70, tegangan izin $S = 138\text{ MPa}$, efisiensi las $E = 0{,}85$ (spot RT), ketebalan nominal cangkang 28 mm, lokasi bocor dekat sambungan nosel saluran air asam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ASME VIII Div. 1; $t_{\min,v} = \frac{P_d R_i}{S E - 0{,}6 P_d}$; SA-516 Gr 70; spot radiography.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik berkas U-1A Manufacturer's Data Report dan gambar fabrikasi asli. Hitung ketebalan minimum tekan bejana untuk membandingkan kondisi desain terhadap ketebalan lokal saat insiden.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $R_i = 1.000\text{ mm}$, $P_d = 2{,}5\text{ MPa}$, $S = 138\text{ MPa}$, dan $E = 0{,}85$, perhitungan Python memberikan $t_{\min,v} = 21{,}59\text{ mm}$. Latihan: hitung $t_{\min,v}$ jika efisiensi sambungan las ditingkatkan ke $E = 1{,}0$ (full RT).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk cangkang silinder; kepala bejana elipsoidal dan penguatan bukaan nosel memiliki rumus ASME VIII terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi patokan teknis untuk investigasi mekanisme kegagalan nosel pada Bab 9 dan verifikasi perbaikan pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan investigasi kebocoran tanpa mengambil gambar fabrikasi asli sehingga spesifikasi material las nosel tidak terverifikasi.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME VIII Div. 1; API RP 585; API RP 754.</em></p>
  </details>

  <details>
  <summary><h3>B. Kronologi deteksi kebocoran dan tanggap isolasi energi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 7.B mencakup kronologi deteksi kebocoran dan tanggap isolasi energi dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan waktu objektif dari anomali pertama pada panel kontrol hingga bejana berhasil diisolasi dan depresurisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Garis waktu deteksi gas H2S/LEL, alarm penurunan tekanan mendadak, respons operator menutup katup isolasi inlet/outlet, aktivasi sistem depressuring ke flare, serta barikade zona aman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ESD (Emergency Shutdown); LEL (Lower Explosive Limit); blowdown/flare; depressurization rate; LOTO (Lock-Out Tag-Out).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan log waktu presisi (jam:menit:detik) dari sistem DCS, fire &amp; gas panel, dan laporan radio lapangan. Sinkronkan perbedaan jam antar-server sebelum memetakan kronologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>02:14 alarm LEL rendah pada area V-301; 02:16 deteksi gas H2S melebihi 10 ppm; 02:18 operator mengaktifkan isolasi manual dan depressuring; 02:29 tekanan turun dari 2,1 MPa ke 0,05 MPa tanpa cedera maupun kebakaran. Latihan: identifikasi kesenjangan waktu respons kritis yang berpotensi diperpendek.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pemadaman kebakaran atau prosedur evakuasi medis darurat secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Kronologi terverifikasi ini menjadi fondasi pengumpulan bukti pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun urutan waktu hanya berdasarkan ingatan saksi mata beberapa hari kemudian tanpa mencocokkannya dengan timestamp DCS.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME VIII Div. 1; API RP 585; API RP 754.</em></p>
  </details>

  <details>
  <summary><h3>C. Pelestarian lokasi dan pengamanan bukti fisik sesuai API RP 585</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 7.C mencakup pelestarian lokasi dan pengamanan bukti fisik sesuai api rp 585 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melindungi keaslian permukaan retak, deposit korosi, dan pengaturan katup dari kerusakan sekunder selama pembersihan awal.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatasan akses area insiden (cordoning), larangan mencuci/menggosok area bocor sebelum tim investigasi hadir, pemotretan makro bertahap dengan penggaris skala, serta pengemasan sampel deposit kedap udara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>API RP 585 (Pressure Equipment Integrity Incident Investigation); chain of custody; fracture face preservation; sealed sample.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terbitkan perintah pembekuan lokasi (scene preservation). Ambil foto orientasi umum, detail nosel, dan jarak dekat celah bocor. Bila pembersihan diperlukan karena alasan keselamatan, dokumentasikan kondisi sebelum pembersihan terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Permukaan retak pada leher nosel N-4 disegel dengan pengering (desiccant) dan kertas anti-karat sebelum dipotong untuk mencegah oksidasi atmosfer yang merusak bukti fraktografi. Latihan: sebutkan 3 barang bukti non-logam yang harus diamankan segera dari lokasi kebocoran.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur penyitaan bukti pidana oleh aparat penegak hukum berada di luar cakupan prosedur teknis API RP 585.</p>
  <h4>Keterkaitan</h4>
  <p>Bukti fisik yang utuh menjadi prasyarat mutlak keberhasilan uji metalurgi pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tim pemeliharaan langsung menggerinda area bocor untuk mempercepat persiapan las perbaikan sebelum sampel kegagalan diambil.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME VIII Div. 1; API RP 585; API RP 754.</em></p>
  </details>

  <details>
  <summary><h3>D. Klasifikasi tingkat keparahan dan keputusan cakupan investigasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 7.D mencakup klasifikasi tingkat keparahan dan keputusan cakupan investigasi dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan tingkat kedalaman investigasi yang proporsional terhadap potensi risiko dan dampak aktual insiden.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan kebocoran bejana terhadap kategori API RP 754 Tier 1/2 dan matriks eskalasi internal; penentuan apakah kasus cukup dianalisis oleh tim internal lokal atau wajib dipimpin fasilitator independen lintas unit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Escalation matrix; high-potential near-miss (HIPO); Tier 1/2 threshold; charter of investigation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung estimasi massa fluida yang terlepas dalam 11 menit durasi kebocoran. Gabungkan potensi kebakaran/toksisitas H2S untuk menentukan mandat sumber daya tim investigasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Walaupun tidak terjadi cedera, kebocoran fluida asam bertekanan dengan kandungan H2S tinggi selama lebih dari 10 menit diklasifikasikan sebagai insiden Tier 1/HIPO sehingga memicu investigasi formal penuh berbasis API RP 585. Latihan: bedakan syarat investigasi rembesan gasket flange minor vs retak leher nosel.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi sanksi administratif perusahaan atau asuransi tidak dibahas pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan mandat resmi (charter) pembentukan tim investigasi pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan kelas investigasi hanya karena kebocoran kebetulan terjadi saat malam hari ketika tidak ada pekerja di sekitar bejana.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME VIII Div. 1; API RP 585; API RP 754.</em></p>
  </details>

  <details>
  <summary><h3>E. Komunikasi awal pemangku kepentingan dan pengamanan aset sejenis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 7.E mencakup komunikasi awal pemangku kepentingan dan pengamanan aset sejenis dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi peralatan kembar (sister equipment) di unit lain yang berpotensi mengalami cacat serupa dan mencegah insiden berulang.</p>
  <h4>Poin bahasan</h4>
  <p>Pengiriman buletin keselamatan awal (preliminary safety alert) berisi fakta terverifikasi tanpa spekulasi penyebab; skrining sementara pada bejana tekan paralel dengan fluida dan umur layanan serupa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sister asset; preliminary alert; interim operating restriction; fact vs speculation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun ringkasan satu halaman yang hanya berisi data lokasi, gejala bocor, tindakan isolasi, dan langkah kewaspadaan sementara. Jadwalkan inspeksi screening cepat pada aset kembar dalam 72 jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua bejana pemisah paralel (V-302 dan V-303) langsung dikenai inspeksi visual dan pengurangan tekanan operasi sementara 10% hingga hasil awal investigasi nosel N-4 keluar. Latihan: periksa apakah kalimat dugaan penyebab boleh dicantumkan dalam safety alert hari pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi hubungan masyarakat atau komunikasi media eksternal tidak berada dalam ruang lingkup teknis rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keamanan pabrik secara keseluruhan sembari investigasi teknis berjalan di Bab 8–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebarkan spekulasi menyalahkan operator tertentu dalam pengumuman awal sebelum bukti fisik selesai diperiksa.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME VIII Div. 1; API RP 585; API RP 754.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kasus 2 — Perencanaan Investigasi Teknis Berbasis API RP 585</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun metodologi investigasi terstruktur berdasarkan API RP 585: pembentukan tim lintas disiplin, pengumpulan bukti data/dokumen/manusia, rekonstruksi timeline rinci, pemodelan Fault Tree dan Why-Tree, serta pengujian hipotesis berbasis bukti.</p>

  <details>
  <summary><h3>A. Pembentukan tim multidisiplin dan tata kelola independensi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 8.A mencakup pembentukan tim multidisiplin dan tata kelola independensi dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang komposisi tim investigasi yang memiliki kompetensi memadai dan bebas dari benturan kepentingan.</p>
  <h4>Poin bahasan</h4>
  <p>Peran fasilitator RCA, insinyur integritas/material, inspektur API 510, insinyur proses, perwakilan operator lapangan, dan spesialis faktor manusia; aturan kerahasiaan dan objektivitas bukti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lead investigator; subject matter expert (SME); conflict of interest; terms of reference.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjuk ketua tim dari luar pengawasan langsung unit operasi terkait. Tetapkan jadwal rapat harian, tenggat laporan sementara (14 hari), dan laporan akhir (30 hari).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim investigasi V-301 beranggotakan 6 orang termasuk spesialis metalurgi eksternal untuk memverifikasi pola retak. Latihan: jelaskan mengapa supervisor pemeliharaan area tidak sebaiknya menjadi ketua tunggal tim investigasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aspek hukum ketenagakerjaan terkait sanksi disiplin internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjalankan prosedur pengumpulan bukti pada subbab 8.B dan analisis penyebab pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membentuk tim yang seluruh anggotanya berasal dari departemen sama sehingga bias konfirmasi dan rasa saling melindungi mudah terjadi.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>B. Protokol pengumpulan bukti empat dimensi (People, Parts, Paper, Position)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 8.B mencakup protokol pengumpulan bukti empat dimensi (people, parts, paper, position) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kategori bukti yang terlewat melalui pendekatan 4P (People, Parts, Paper, Position).</p>
  <h4>Poin bahasan</h4>
  <p>People (wawancara terstruktur operator/inspektur), Parts (spesimen nosel, gasket, sampel fluida), Paper (catatan API 510, log MOC, riwayat las ASME IX, IOW), Position (geometri tumpuan, kemiringan pipa, posisi katup).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>4P evidence framework; structured interview; open-ended question; DCS historian export.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan wawancara secara individual dalam lingkungan non-intimidatif dalam 48 jam pertama. Ekspor data tren DCS minimal 30 hari sebelum kejadian untuk mendeteksi penyimpangan proses bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari bukti Paper ditemukan bahwa 18 bulan lalu terjadi pergantian sumber umpan minyak yang menaikkan kadar air dan klorida namun tidak melalui prosedur MOC formal. Latihan: susun 5 pertanyaan wawancara terbuka untuk operator shift malam.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik interogasi forensik kepolisian tidak sesuai untuk budaya pelaporan keselamatan proses.</p>
  <h4>Keterkaitan</h4>
  <p>Seluruh fakta dari empat dimensi 4P disusun ke dalam timeline pada subbab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan pertanyaan mengarahkan (leading question) seperti apakah operator lupa mengecek katup penguras saat wawancara.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>C. Rekonstruksi timeline kejadian dan pemisahan fakta dari asumsi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 8.C mencakup rekonstruksi timeline kejadian dan pemisahan fakta dari asumsi dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun urutan kronologis terpadu mulai dari perubahan desain/proses jauh sebelum insiden hingga kejadian kebocoran.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan garis waktu multi-skala: jangka panjang (tahun/bulan: konstruksi, inspeksi, perubahan umpan), jangka menengah (hari/jam: anomali suhu/pH), dan jangka pendek (menit: kebocoran dan isolasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Timeline charting; fact verification tag; gap identification; sequence of events.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis setiap peristiwa pada kartu/tabel dengan tiga kolom: timestamp, deskripsi faktual, dan kode sumber bukti. Tandai celah waktu tanpa bukti dengan label khusus agar dapat dicari tindak lanjutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Timeline mengungkap urutan: T-18 bln (kadar klorida umpan naik 3×), T-10 bln (inspeksi internal terakhir ditunda karena jadwal), T-2 bln (suhu saluran air asam melampaui batas IOW 12 kali), T-0 (kebocoran pada las nosel N-4). Latihan: kelompokkan 8 pernyataan kasus ke dalam kolom Fakta vs Asumsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perangkat lunak animasi 3D rekonstruksi kejadian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input visual langsung bagi penyusunan Fault Tree (8.D) dan RCA sistemik (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan interpretasi atau opini sebab-akibat langsung ke dalam baris fakta garis waktu.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>D. Pemetaan logika kegagalan dengan Fault Tree dan Logic Tree</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 8.D mencakup pemetaan logika kegagalan dengan fault tree dan logic tree dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan peristiwa puncak (top event) dengan kombinasi penyebab fisik dan laten menggunakan gerbang logika AND/OR.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur Fault Tree: kejadian puncak (kebocoran nosel N-4), gerbang OR (beberapa jalur kegagalan alternatif), gerbang AND (syarat simultan agar kegagalan terjadi); perbedaan mekanisme fisik dengan kegagalan penghalang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FTA (Fault Tree Analysis); Top Event; AND/OR gate; minimal cut set; API RP 585 logic tree.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari gejala fisik teramati (bocor pada las nosel). Ajukan pertanyaan bagaimana ini mungkin terjadi secara fisik. Lanjutkan bercabang hingga setiap cabang memiliki metode uji validasi (terbukti atau disingkirkan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cabang kegagalan utama V-301: [Kebocoran] akibat [Retak tembus dinding] karena kombinasi AND antara [Tegangan sisa tinggi / tanpa PWHT], [Lingkungan fluida korosif asam/klorida], serta [Material rentan]. Latihan: tambahkan cabang alternatif kegagalan mekanis akibat beban getaran berlebih.</p>
  <h4>Batas Cakupan</h4>
  <p>Kuantifikasi probabilitas biner FTA tingkat lanjut (cut-set calculation) bukan fokus utama investigasi satu kejadian nyata ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memandu pengujian hipotesis fisik (8.E) agar laboratorium hanya melakukan uji yang relevan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pohon logika pada cabang pertama yang tampak masuk akal tanpa memeriksa apakah cabang lain terjadi bersamaan.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>E. Pengujian dan eliminasi hipotesis berbasis bukti fisik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 8.E mencakup pengujian dan eliminasi hipotesis berbasis bukti fisik dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji setiap cabang hipotesis pada logic tree secara objektif menggunakan data uji laboratorium, inspeksi, dan analisis teknik.</p>
  <h4>Poin bahasan</h4>
  <p>Status hipotesis: Confirmed (terbukti kuat), Possible/Unverified (perlu bukti lanjut), Refuted (gugur oleh bukti); pemanfaatan analisis tegangan atau pengujian NDT pembanding untuk menyingkirkan dugaan lemah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hypothesis matrix; falsification test; confirmation bias control; root cause gate.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap hipotesis, tuliskan dua hal: (1) bukti yang akan membuktikannya, (2) bukti yang akan menggugurkannya. Jalankan pengujian laboratorium atau pengecekan log data guna menilai status masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hipotesis tekanan berlebih mendadak dinyatakan Refuted karena grafik DCS dan catatan PSV menunjukkan tekanan maksimum 2,25 MPa (< 2,5 MPa desain). Hipotesis retak tegangan lingkungan asam pada zona HAZ dinyatakan Confirmed setelah metalografi Bab 9. Latihan: rancang uji verifikasi sederhana untuk menggugurkan hipotesis salah spesifikasi tebal pipa nosel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar akreditasi laboratorium kimia komersial ISO/IEC 17025 secara administratif.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil konfirmasi hipotesis fisik diserahkan untuk pendalaman fraktografi pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pengujian laboratorium mahal secara acak tanpa mengaitkannya ke hipotesis spesifik pada logic tree.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>F. Penjaminan mutu temuan investigasi dan review sejawat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 8.F mencakup penjaminan mutu temuan investigasi dan review sejawat dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan verifikasi silang atas kelengkapan bukti sebelum menyimpulkan akar masalah akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Tinjauan sejawat (peer review) oleh insinyur senior independen; pemeriksaan apakah seluruh pertanyaan Mengapa sudah terhubung ke kegagalan sistem manajemen yang dapat diperbaiki, bukan sekadar kesalahan individu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peer review; causal consistency check; systemic root cause test; API RP 585 closure check.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan uji kausalitas balik (necessary and sufficient test): jika penyebab akar yang diusulkan dihilangkan, apakah kejadian serupa benar-benar dapat dicegah terulang?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika perbaikan hanya menambah catatan instruksi kerja, uji kausalitas menunjukkan belum cukup; menambahkan pengawasan IOW otomatis + inspeksi PWHT terverifikasi lolos uji. Latihan: evaluasi 3 contoh kesimpulan akar masalah terhadap kriteria necessary and sufficient.</p>
  <h4>Batas Cakupan</h4>
  <p>Review tidak bermaksud menyusun opini hukum pertanggungjawaban perdata.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil pengujian hipotesis ke sintesis mekanisme kegagalan Bab 9 dan RCA organisasi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan human error sebagai akar masalah akhir tanpa menyelidiki kondisi desain, prosedur, atau sistem kerja yang memicu kesalahan.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kasus 2 — Rekonstruksi Mekanisme Kegagalan di Sekitar Nosel dan Las</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendalami bukti fisik pada nosel N-4 bejana V-301: fraktografi makro/mikro, pemeriksaan sifat metalurgi zona terpengaruh panas (HAZ), audit riwayat IOW sebelum kejadian, verifikasi material positif (PMI API 578), dan evaluasi daktilitas retak.</p>

  <details>
  <summary><h3>A. Pemeriksaan makro dan mikro fraktografi permukaan retak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 9.A mencakup pemeriksaan makro dan mikro fraktografi permukaan retak dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi morfologi patahan untuk membedakan retak lelah, retak getas, atau retak tegangan lingkungan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan stereomikroskop makro (arah rambat retak, titik inisiasi, beach marks, warna deposit); mikroskop elektron pemindai (SEM) untuk melihat modus patahan intergranular vs transgranular dan bercabang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SEM (Scanning Electron Microscopy); EDS (Energy Dispersive Spectroscopy); beach marks; intergranular/transgranular cracking; branching.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan oksida lepas secara hati-hati menggunakan metode replika atau pembersihan kimia ringan terkontrol tanpa mengikis fitur mikro. Petakan titik asal retak dan ukur kedalaman relatif zona rambat lambat vs patah akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil SEM memperlihatkan retak bercabang (branching) bersifat transgranular/campuran yang berawal dari permukaan dalam zona HAZ las nosel dengan deteksi spektrum unsur belerang (S) dan klorin (Cl) via EDS. Latihan: bedakan ciri visual permukaan retak fatik akibat getaran vs retak lingkungan akibat korosi tegangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fisika pembentukan berkas elektron pada instrumen SEM.</p>
  <h4>Keterkaitan</h4>
  <p>Temuan morfologi retak dikonfirmasi oleh data kimia proses IOW pada subbab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan mekanisme patahan hanya dari foto ponsel buram tanpa melakukan pemotongan metalografi atau SEM.</p>
  <p><em>Sumber: API RP 571 Edisi 3 (2020); API RP 578; API 579-1/ASME FFS-1 (2021, Bagian 3).</em></p>
  </details>

  <details>
  <summary><h3>B. Analisis kekerasan dan struktur mikro zona HAZ sambungan las</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 9.B mencakup analisis kekerasan dan struktur mikro zona haz sambungan las dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah prosedur pengelasan atau ketiadaan PWHT menciptakan kekerasan tinggi yang memicu kerentanan retak.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan uji kekerasan mikro Vickers (HV) melintasi base metal, HAZ, dan weld metal; batas kekerasan umum layanan asam ($\le 248\text{ HV}$ atau ~22 HRC menurut praktik NACE MR0103/ISO 15156); identifikasi fasa martensit keras.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HAZ (Heat-Affected Zone); Vickers hardness (HV); PWHT (Post-Weld Heat Treatment); NACE MR0103/API RP 581.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat penampang melintang tegak lurus arah las, poles dan etsa dengan larutan nital 2%. Lakukan jejak uji kekerasan setiap jarak 0,5 mm melintasi garis fusi hingga logam induk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran kekerasan menunjukkan base metal 165 HV, weld metal 195 HV, namun puncak pada HAZ dekat akar las mencapai 285 HV akibat pendinginan cepat tanpa PWHT. Nilai ini jauh melampaui ambang aman 248 HV. Latihan: identifikasi apakah kekerasan 285 HV menunjukkan perlunya audit prosedur las (WPS/PQR).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar kualifikasi juru las baru dan perancangan WPS baru mengikuti ASME Section IX secara terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Data kekerasan dan residu tegangan menjadi dasar penetapan spesifikasi perbaikan las pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kekerasan hanya pada permukaan luar logam induk tanpa menguji garis fusi dalam yang bersentuhan langsung dengan fluida.</p>
  <p><em>Sumber: API RP 571 Edisi 3 (2020); API RP 578; API 579-1/ASME FFS-1 (2021, Bagian 3).</em></p>
  </details>

  <details>
  <summary><h3>C. Audit penyimpangan Integrity Operating Windows (IOW) sebelum insiden</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 9.C mencakup audit penyimpangan integrity operating windows (iow) sebelum insiden dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan riwayat aktual parameter kimia dan suhu operasi terhadap batas aman korosi selama 12 bulan terakhir.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis tren historis pH, konsentrasi H2S/klorida, temperatur operasi, dan laju alir air asam; durasi total eksursi melampaui ambang IOW Critical atau Standard.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IOW excursion; cumulative exposure time; sour water; chloride ppm; pH drop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik rata-rata harian dan nilai puncak ekstrem dari sistem laboratorium (LIMS) dan DCS. Hitung persentase waktu operasi yang melanggar batas IOW untuk mengorelasikan kecepatan inisiasi retak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data LIMS menunjukkan kadar klorida meningkat dari 30 ppm menjadi 140 ppm dan pH turun dari 6,8 ke 4,9 dalam 6 bulan terakhir — melampaui batas IOW kritis selama 42 hari kumulatif. Latihan: tentukan metrik eksursi kumulatif yang wajib memicu peringatan inspeksi dini.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem perancangan alarm DCS dibahas terpisah pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kegagalan material langsung ke celah pemantauan proses dan menjadi dasar perbaikan IOW Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa rata-rata bulanan parameter kimia proses sehingga lonjakan keasaman tajam selama 24 jam tidak terlihat.</p>
  <p><em>Sumber: API RP 571 Edisi 3 (2020); API RP 578; API 579-1/ASME FFS-1 (2021, Bagian 3).</em></p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Positive Material Identification (PMI API 578)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 9.D mencakup verifikasi positive material identification (pmi api 578) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan material cangkang, leher nosel, dan logam pengisi las sesuai dengan spesifikasi gambar desain.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan penganalisis XRF (X-ray Fluorescence) atau LIBS portabel untuk memeriksa komposisi paduan (Mn, Cr, Ni, Mo); potensi tertukarnya elektroda las atau komponen pengganti selama perawatan sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PMI (Positive Material Identification); API RP 578; XRF; LIBS; material mix-up.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan area logam dari cat dan kerak. Lakukan pengujian minimal 100% pada logam las, leher nosel, dan area perbaikan terdahulu yang dicurigai. Catat hasil spektrum kimia terhadap batas spesifikasi ASTM/ASME.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji XRF pada logam induk menunjukkan baja karbon SA-516 Gr 70 yang sesuai, namun ditemukan ketidaksesuaian komposisi pada bagian tambalan pipa nosel yang menunjukkan kandungan mangan lebih tinggi tanpa sertifikat penunjang. Latihan: susun daftar komponen prioritas wajib PMI setelah turnaround besar.</p>
  <h4>Batas Cakupan</h4>
  <p>XRF genggam memiliki keterbatasan dalam mengukur unsur ringan seperti karbon (C) secara presisi; diperlukan OES/LIBS bila kadar karbon kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi apakah salah material turut berkontribusi dalam retak HAZ.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh komponen baja karbon di pabrik kebal dari risiko salah material sehingga meniadakan PMI pada area perbaikan.</p>
  <p><em>Sumber: API RP 571 Edisi 3 (2020); API RP 578; API 579-1/ASME FFS-1 (2021, Bagian 3).</em></p>
  </details>

  <details>
  <summary><h3>E. Evaluasi ketangguhan impak dan risiko patah getas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 9.E mencakup evaluasi ketangguhan impak dan risiko patah getas dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah kondisi beban dingin atau tekanan uji berpotensi memicu perpatahan getas mendadak dari cacat retak nosel.</p>
  <h4>Poin bahasan</h4>
  <p>Kurva transisi daktil-getas (DBTT) baja karbon; energi impak Charpy V-notch; perbandingan suhu operasi minimum ($MDMT$) terhadap suhu aktual saat terjadi kebocoran atau depressuring.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MDMT (Minimum Design Metal Temperature); Charpy V-notch (Joule); brittle fracture screening; API 579-1 Part 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa suhu metal minimum saat kejadian, termasuk pendinginan Joule-Thomson ketika gas bertekanan dilepas cepat ke flare. Bandingkan dengan kurva exempt temperature ASME VIII Div. 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat kebocoran dan blowdown cepat, suhu metal lokal turun dari 55 °C ke 8 °C. Karena nilai Charpy masih memenuhi batas pada 0 °C, insiden berhenti pada kebocoran stabil tanpa patah getas katastrofik (leak-before-break). Latihan: jelaskan risiko bila kebocoran serupa terjadi saat pengujian hidrostatik dengan air dingin 5 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi mekanika retak linear-elastis ($K_{Ic}$) dan kurva Wallin Master Curve API 579-1 Bagian 9 berada di luar kedalaman bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan keselamatan penting saat menyusun syarat uji hidrostatik perbaikan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan depressuring cepat tanpa memperhitungkan penurunan suhu dinding bejana melampaui batas dingin MDMT desainnya.</p>
  <p><em>Sumber: API RP 571 Edisi 3 (2020); API RP 578; API 579-1/ASME FFS-1 (2021, Bagian 3).</em></p>
  </details>

  <details>
  <summary><h3>F. Sintesis kesimpulan mekanisme kerusakan fisik Kasus 2</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 9.F mencakup sintesis kesimpulan mekanisme kerusakan fisik kasus 2 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pernyataan mekanisme kegagalan fisik tunggal yang terverifikasi penuh oleh seluruh bukti laboratorium dan proses.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi bukti SEM/EDS (retak bercabang berdeposit S/Cl), kekerasan mikro (HAZ 285 HV tanpa PWHT), dan eksursi IOW (klorida tinggi dan pH rendah); kesimpulan akhir: retak tegangan sulfida/lingkungan terlokalisasi di zona HAZ nosel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SSC/SCC mechanism summary; causal linkage; physical evidence package; API RP 571 cross-reference.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada kontradiksi antara satu bukti uji dan bukti lainnya. Tulis kesimpulan fisik dalam satu paragraf tegas yang menyebutkan lokasi tepat, mekanisme, dan tiga kondisi pemicunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan akhir: Kebocoran tembus dinding pada nosel N-4 bejana V-301 disebabkan oleh retak tegangan lingkungan asam yang berawal dari permukaan dalam zona HAZ berkekerasan 285 HV akibat kombinasi eksursi pH rendah/klorida tinggi dan ketiadaan PWHT. Latihan: tinjau apakah tiga kondisi pemicu tersebut konsisten dengan Fault Tree Bab 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesimpulan fisik ini belum mencakup aspek organisasi dan faktor manusia yang diuraikan terpisah pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan utama menuju Analisis Akar Masalah (RCA) sistemik pada Bab 10 dan spesifikasi tindakan korektif Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kesimpulan mekanisme kerusakan terlalu umum (sekadar korosi) sehingga tindakan perbaikannya tidak tepat sasaran.</p>
  <p><em>Sumber: API RP 571 Edisi 3 (2020); API RP 578; API 579-1/ASME FFS-1 (2021, Bagian 3).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kasus 2 — Analisis Akar Masalah (RCA) Sistemik dan Faktor Manusia</h2></summary>

<p><strong>Catatan:</strong> Setelah penyebab fisik terbukti pada Bab 9, bab ini menggali lebih dalam untuk mengungkap penyebab laten organisasi, kegagalan penghalang (barriers), kelemahan Management of Change (MOC), dan faktor manusia agar kebocoran serupa tidak berulang di seluruh pabrik.</p>

  <details>
  <summary><h3>A. Pemisahan penyebab langsung fisik vs penyebab laten organisasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 10.A mencakup pemisahan penyebab langsung fisik vs penyebab laten organisasi dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelusuri rantai sebab-akibat dari pemicu fisik pada nosel hingga celah kebijakan, anggaran, atau pengawasan manajemen.</p>
  <h4>Poin bahasan</h4>
  <p>Model Swiss Cheese Reason: kegagalan aktif (tindakan atau kondisi langsung) vs kegagalan laten (proses desain, perencanaan, audit, dan budaya organisasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Direct/physical cause; latent/systemic root cause; Swiss Cheese model; causal chain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari penyebab fisik terverifikasi (HAZ keras + eksursi IOW + inspeksi tertunda), ajukan 3–5 tingkat pertanyaan Mengapa kondisi ini diizinkan terjadi dalam sistem hingga mencapai faktor yang berada dalam kendali manajemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rantai kausal V-301: eksursi IOW tidak terhenti karena alarm hanya bersifat informasi, tidak ada protokol wajib, karena tidak ada tinjauan ulang IOW saat sumber umpan berganti, karena prosedur MOC belum mewajibkan review korosi untuk perubahan kualitas umpan. Latihan: petakan rantai kausal alasan absennya PWHT.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak bertujuan mengaudit struktur penggajian atau struktur kepemilikan perusahaan induk.</p>
  <h4>Keterkaitan</h4>
  <p>Menyusun daftar penyebab laten untuk ditangani oleh tindakan korektif CAPA pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada penyebab teknis permukaan tanpa mengaitkannya ke kegagalan proses MOC dan penundaan inspeksi.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11; API RP 584.</em></p>
  </details>

  <details>
  <summary><h3>B. Analisis penghalang (Barrier Analysis) dan diagram Bow-Tie</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 10.B mencakup analisis penghalang (barrier analysis) dan diagram bow-tie dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi penghalang preventif dan mitigatif apa saja yang ada, gagal, atau tidak terpasang di sekeliling bejana V-301.</p>
  <h4>Poin bahasan</h4>
  <p>Penghalang preventif (desain material/PWHT, IOW, inspeksi API 510, MOC) dan penghalang mitigatif (deteksi gas H2S, isolasi ESD, sistem depressuring flare, tanggap darurat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bow-tie diagram; prevention barrier; mitigation barrier; barrier degradation factor; barrier failure.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel penghalang dari kiri (ancaman: perubahan umpan/tegangan sisa) ke kanan (dampak: cedera/kebakaran). Nilai kinerja masing-masing penghalang saat insiden: Efektif, Gagal Sebagian, Gagal Total, atau Tidak Ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada V-301, 3 penghalang preventif gagal (MOC tidak aktif, IOW pasif, inspeksi ditunda), sementara 2 penghalang mitigatif berfungsi efektif (deteksi H2S cepat dan depressuring flare sukses mencegah eskalasi). Latihan: rancang satu penghalang preventif baru berbasis verifikasi otomatis LIMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan kuantitatif Layer of Protection Analysis (LOPA) dengan kalkulasi SIL instrumen keselamatan tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan hierarki pengendalian risiko pada subbab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran penting penghalang mitigatif yang sukses mencegah bencana hanya karena fokus pada penghalang yang gagal.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11; API RP 584.</em></p>
  </details>

  <details>
  <summary><h3>C. Evaluasi celah Management of Change (MOC) perubahan bahan baku</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 10.C mencakup evaluasi celah management of change (moc) perubahan bahan baku dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa perubahan sumber minyak mentah dengan kadar klorida tinggi lolos tanpa penilaian risiko korosi.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang lingkup MOC teknis (perubahan kimia fluida, suhu, laju alir, material, prosedur) vs MOC administratif; kriteria wajib keterlibatan insinyur material/korosi dalam tanda tangan persetujuan MOC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MOC (Management of Change); feedstock change; corrosion review gate; PSSR (Pre-Startup Safety Review).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa seluruh riwayat dokumen perubahan umpan selama 24 bulan terakhir. Identifikasi apakah perubahan komposisi fluida telah memicu formulir MOC dan apakah Corrosion Control Document ditinjau ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ditemukan bahwa batas klorida yang naik 3× dikategorikan staf pengadaan sebagai fluktuasi komersial biasa sehingga melewati alur MOC rekayasa. Latihan: usulkan batas numerik parameter umpan yang wajib memicu tinjauan MOC otomatis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tata kelola kontrak pembelian minyak mentah atau negosiasi pemasok.</p>
  <h4>Keterkaitan</h4>
  <p>Diterjemahkan menjadi pembaruan prosedur MOC dan CCD pada Bab 11 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyempitkan cakupan MOC hanya untuk perubahan perangkat keras fisik seperti penggantian pipa atau pompa baru.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11; API RP 584.</em></p>
  </details>

  <details>
  <summary><h3>D. Analisis faktor manusia, beban kognitif, dan komunikasi handover</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 10.D mencakup analisis faktor manusia, beban kognitif, dan komunikasi handover dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai secara objektif faktor lingkungan kerja yang memengaruhi keputusan operator saat melihat tren eksursi IOW.</p>
  <h4>Poin bahasan</h4>
  <p>Kelelahan alarm (alarm flooding), kejelasan batas tindakan operasi pada layar DCS, kualitas catatan serah terima shift (handover), serta pelatihan pengenalan bahaya korosi bagi operator proses.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Human factors; alarm fatigue; shift handover; situational awareness; task-based instruction.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau jumlah rata-rata alarm per jam di konsol operator selama 7 hari sebelum insiden. Wawancarai operator untuk mengetahui apakah mereka memahami konsekuensi fisik dari penurunan pH air asam pada bejana tekan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konsol operator menerima 48 alarm/jam sehingga peringatan kenaikan klorida Informatif tertumpuk dan tidak ditindaklanjuti dalam buku serah terima antar-shift. Latihan: susun ulang hierarki notifikasi agar eksursi IOW kritis tampil mencolok dan mewajibkan tindakan spesifik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis psikologi klinis atau penilaian kinerja individu.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya desain ulang respons IOW terpadu pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan operator kurang teliti padahal antarmuka layar DCS membanjiri operator dengan alarm tak terprioritas.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11; API RP 584.</em></p>
  </details>

  <details>
  <summary><h3>E. Evaluasi tata kelola penundaan inspeksi (inspection deferral)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 10.E mencakup evaluasi tata kelola penundaan inspeksi (inspection deferral) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah keputusan menunda inspeksi internal V-301 10 bulan lalu telah melalui kajian risiko yang sah.</p>
  <h4>Poin bahasan</h4>
  <p>Proses deferral justification berdasarkan API 510/580; perbedaan antara penundaan berbasis evaluasi teknis tertulis dengan penundaan sepihak akibat tekanan target produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inspection deferral; risk acceptance authority; temporary mitigation; API 510 compliance.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit dokumen penundaan inspeksi terakhir. Periksa apakah ada perhitungan laju korosi terbaru, evaluasi kondisi fluida terkini, dan tanda tangan otoritas manajemen tertinggi yang berwenang menerima risiko.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penundaan inspeksi V-301 disetujui hanya melalui email singkat tanpa tinjauan insinyur korosi maupun verifikasi eksursi kadar klorida terbaru. Latihan: tetapkan 5 syarat mutlak yang wajib dipenuhi sebelum permintaan penundaan inspeksi boleh disetujui.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian perizinan perpanjangan masa pakai statuter dari lembaga inspeksi pemerintah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pelajaran kunci tata kelola portofolio dan pemodelan penundaan inspeksi pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan penundaan inspeksi sebagai rutinitas operasional untuk menekan anggaran tahunan tanpa meninjau konsekuensi akumulasi risiko.</p>
  <p><em>Sumber: API RP 585; API 510 Edisi 11; API RP 584.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kasus 2 — Desain Ulang Tindakan Korektif dan Verifikasi Penutupan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup Kasus 2 mengonversi seluruh akar masalah fisik dan sistemik menjadi rencana Tindakan Korektif dan Preventif (CAPA) yang terukur: perbaikan las ASME IX/API 510, uji hidrostatik pasca-perbaikan, pembaruan CCD/IOW, serta audit efektivitas.</p>

  <details>
  <summary><h3>A. Hierarki pengendalian risiko dalam penyusunan rekomendasi CAPA</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 11.A mencakup hierarki pengendalian risiko dalam penyusunan rekomendasi capa dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprioritaskan rekomendasi perbaikan berdasarkan kekuatan pengendalian: eliminasi, substitusi, rekayasa, administratif, dan APD.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan setiap akar masalah dari Bab 9–10 ke minimal satu tindakan CAPA spesifik, memiliki penanggung jawab tunggal (owner), tenggat waktu realistis, serta indikator keberhasilan terukur (SMART).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CAPA (Corrective and Preventive Action); hierarchy of controls; SMART criteria; action tracking.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak rekomendasi yang hanya bersifat administratif lemah (meningkatkan kewaspadaan) bila ada alternatif rekayasa (penggantian material tahan asam atau interlok alarm otomatis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akar masalah HAZ keras ditangani dengan penggantian nosel ber-PWHT penuh (rekayasa); celah IOW ditangani dengan alarm kritis + prosedur respons otomatis pada DCS (rekayasa + administratif). Latihan: naikkan level pengendalian dua rekomendasi administratif menjadi kontrol rekayasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengelolaan proyek konstruksi skala penuh EPC.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pekerjaan fisik perbaikan pada subbab 11.B dan verifikasi penutupan pada subbab 11.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat puluhan rekomendasi tanpa menetapkan prioritas sehingga tindakan berisiko tinggi tertunda di balik tugas administratif kecil.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME Section IX; ASME VIII Div. 1; API RP 970; API RP 584.</em></p>
  </details>

  <details>
  <summary><h3>B. Perbaikan pengelasan nosel sesuai API 510 dan ASME Section IX</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 11.B mencakup perbaikan pengelasan nosel sesuai api 510 dan asme section ix dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan urutan perbaikan permanen nosel N-4 agar bebas dari kekerasan berlebih dan cacat retak sisa.</p>
  <h4>Poin bahasan</h4>
  <p>Penggantian segmen nosel utuh dengan prosedur las berkualifikasi (WPS/PQR ASME IX); pelaksanaan PWHT wajib untuk menurunkan tegangan sisa dan kekerasan HAZ hingga maksimum 248 HV; inspeksi 100% MT/WFMT dan UT/RT sambungan baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>API 510 (Edisi 11); WPS/PQR (ASME IX); PWHT; WFMT (Wet Fluorescent Magnetic Particle Testing).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pembersihan area las hingga dipastikan bebas retak lama dengan uji WFMT/PT. Pasang elektroda rendah hidrogen sesuai WPS. Kendalikan laju pemanasan/pendinginan PWHT dengan perekam grafik termokopel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah pengelasan ulang nosel N-4 dan PWHT pada suhu 620 °C selama 1 jam per 25 mm tebal, uji kekerasan lapangan memastikan nilai puncak HAZ turun dari 285 HV menjadi 198 HV. Latihan: identifikasi parameter kritis pada grafik rekaman PWHT yang wajib diverifikasi inspektur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mereproduksi dokumen formulir WPS/PQR lengkap atau tabel kelompok P-number material ASME IX.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib diikuti oleh pengujian tekanan pasca-perbaikan pada subbab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan las tambal lokal (weld overlay sementara) pada area retak lingkungan asam tanpa mengganti logam terdampak dan tanpa PWHT.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME Section IX; ASME VIII Div. 1; API RP 970; API RP 584.</em></p>
  </details>

  <details>
  <summary><h3>C. Uji hidrostatik pasca-perbaikan dan inspeksi NDT verifikasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 11.C mencakup uji hidrostatik pasca-perbaikan dan inspeksi ndt verifikasi dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi integritas struktural bejana V-301 sebelum dikembalikan ke layanan bertekanan penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor tekanan uji hidrostatik ASME VIII Div. 1 (1,3 × tekanan desain × rasio tegangan izin) sesuai otorisasi API 510; kontrol temperatur air uji untuk menghindari patah getas (MDMT + margin aman); alternatif NDE bila uji hidrostatik tidak praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{hydro}} = 1{,}3 \cdot P_d \cdot \left(\frac{S_{\text{test}}}{S_{\text{design}}}\right)$; hold time; visual leak inspection; MDMT margin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kondisi tumpuan bejana agar kuat menahan massa air penuh. Isi air bersih dengan suhu minimal 15 °C di atas MDMT (termasuk margin aman). Naikkan tekanan bertahap hingga 100% $P_{\text{hydro}}$, tahan, lalu turunkan ke tekanan inspeksi untuk pemeriksaan visual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk V-301 dengan $P_d = 2{,}5\text{ MPa}$ dan rasio tegangan izin 1,0, perhitungan Python memberikan $P_{\text{hydro}} = 1{,}3 \times 2{,}5 = 3{,}25\text{ MPa}$ (32,5 bar). Latihan: hitung kenaikan $P_{\text{hydro}}$ jika rasio tegangan izin pada suhu ruang terhadap suhu desain adalah 1,08.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketentuan pengujian pneumatik berenergi tinggi jauh lebih berbahaya dan hanya diizinkan dengan persetujuan rekayasa khusus di luar lingkup umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup syarat rekayasa fisik sebelum pembaruan CCD/IOW pada subbab 11.D–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan air uji terlalu dingin pada musim hujan atau dataran tinggi tanpa memeriksa ambang suhu aman MDMT material bejana.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME Section IX; ASME VIII Div. 1; API RP 970; API RP 584.</em></p>
  </details>

  <details>
  <summary><h3>D. Pembaruan CCD (API RP 970) dan batas IOW (API RP 584)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 11.D mencakup pembaruan ccd (api rp 970) dan batas iow (api rp 584) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyuntikkan seluruh pelajaran insiden V-301 ke dalam dokumen kontrol korosi dan jendela operasi pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Pembaruan peta kerentanan retak lingkungan asam pada CCD; penetapan batas IOW kritis baru untuk pH ($\ge 5{,}5$) dan kadar klorida ($\le 50\text{ ppm}$) disertai instruksi respons berjenjang bila dilanggar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>API RP 970 (CCD); API RP 584 (IOW); IOW Critical/Standard; response guide.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Revisi CCD unit pemisah gas-minyak dan distribusikan salinan baru ke insinyur proses dan operasi. Konfigurasikan alarm batas baru pada sistem DCS dan LIMS dengan tanda prioritas tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah pembaruan, lonjakan klorida melampaui 50 ppm langsung memicu peringatan ke insinyur korosi dalam 24 jam, dan pH kurang dari 5,5 memicu alarm prioritas tinggi pada ruang kontrol dengan opsi injeksi penetral. Latihan: susun panduan respons operator jika pH air asam turun ke 5,0 selama 2 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian teknis sistem integrasi arsitektur CCD lintas seluruh unit pabrik dibahas lebih menyeluruh pada Bab 16 dan Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin penghalang preventif yang baru terus bekerja selama operasi harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai alarm IOW pada DCS tanpa memperbarui dokumen referensi CCD maupun melatih operator mengenai batas barunya.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME Section IX; ASME VIII Div. 1; API RP 970; API RP 584.</em></p>
  </details>

  <details>
  <summary><h3>E. Perbaikan prosedur MOC dan tata kelola penundaan inspeksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 11.E mencakup perbaikan prosedur moc dan tata kelola penundaan inspeksi dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup akar masalah organisasi terkait perubahan mutu umpan dan persetujuan deferral inspeksi.</p>
  <h4>Poin bahasan</h4>
  <p>Penambahan checklist skrining kimia korosif wajib pada formulir MOC pengadaan/perubahan umpan; penetapan matriks otoritas persetujuan deferral berbasis tingkat risiko RBI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MOC gatekeeper; feedstock screening checklist; deferral risk matrix; management audit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan bahwa setiap deferral inspeksi peralatan risiko tinggi wajib menyertakan memo FFS/RBI tertulis dan tanda tangan minimal Manajer Rekayasa dan Manajer Operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sejak pembaruan prosedur, 3 perubahan pemasok minyak dalam 6 bulan berikutnya berhasil melewati tinjauan MOC korosi terlebih dahulu sebelum dialirkan ke V-301. Latihan: sebutkan dua tanda peringatan bahwa prosedur deferral kembali dilonggarkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti audit sistem manajemen mutu ISO 9001 perusahaan secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbaikan teknis Kasus 2 dengan perbaikan tata kelola jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan revisi SOP di server tanpa melakukan sosialisasi praktis dan uji coba simulasi pengisian MOC dengan tim terkait.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME Section IX; ASME VIII Div. 1; API RP 970; API RP 584.</em></p>
  </details>

  <details>
  <summary><h3>F. Audit efektivitas CAPA (6 dan 12 bulan pasca-insiden)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 11.F mencakup audit efektivitas capa (6 dan 12 bulan pasca-insiden) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh tindakan korektif yang ditutup benar-benar bertahan efektif dan tidak mengalami degradasi kembali.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan antara status tertutup administratif (dokumen selesai) dan efektif secara operasional (bukti lapangan konsisten); pemeriksaan ulang kepatuhan alarm IOW, uji NDT tindak lanjut, serta sampel MOC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Effectiveness verification; closed-loop audit; sustainability check; lessons learned share.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan audit independen 6 dan 12 bulan setelah startup kembali bejana V-301. Periksa sampel nyata data LIMS, riwayat inspeksi bejana kembar V-302/V-303, serta tren kepatuhan IOW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit bulan ke-6 memastikan 100% alarm IOW kritis memiliki catatan respons tepat waktu dan inspeksi WFMT pada bejana kembar V-302 tidak menemukan indikasi retak baru. Latihan: tentukan tindakan eskalasi jika audit menemukan 2 pelanggaran IOW berulang tanpa investigasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutupan audit internal ini tetap terpisah dari inspeksi berkala oleh instansi pengawas keselamatan nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Kasus 2 dan menyediakan referensi KPI audit pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup tiket CAPA segera setelah pelatihan berlangsung tanpa pernah memverifikasi apakah perilaku operasional dan kondisi fisik benar-benar berubah.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME Section IX; ASME VIII Div. 1; API RP 970; API RP 584.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kasus 3 — Gejala Penurunan Unjuk Kerja Penukar Kalor di Lapangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka Kasus 3 pada penukar kalor shell-and-tube (E-405, luas perpindahan panas 180 m²) sebagai bagian penting integritas pabrik proses. Berbeda dari Buku 42 yang membahas perancangan termal dasar, bab ini memfokuskan diagnosis penurunan kinerja aktual di lapangan dari data DCS.</p>

  <details>
  <summary><h3>A. Identitas operasional penukar kalor E-405 dan basis desain</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 12.A mencakup identitas operasional penukar kalor e-405 dan basis desain dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter desain termal dan mekanis penukar kalor sebagai tolok ukur (baseline) evaluasi penurunan kinerja.</p>
  <h4>Poin bahasan</h4>
  <p>Tipe shell-and-tube standar TEMA (AES), luas efektif $A = 180\text{ m}^2$, jumlah tabung 420 buah, fluida panas sisi shell (160 °C ke 100 °C), fluida dingin sisi tube (40 °C ke 85 °C), beban panas desain $Q_d = 4{,}5\text{ MW}$, faktor koreksi aliran $F_t = 0{,}88$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TEMA AES; $A = 180\text{ m}^2$; $Q_d = 4{,}5\text{ MW}$; $F_t = 0{,}88$; koefisien desain ($U_d$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik TEMA datasheet asli dan periksa kondisi bersih awal (clean overall coefficient) serta hambatan fouling desain yang diizinkan pada saat komisioning.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbedaan suhu ujung desain: $\Delta T_1 = 160 - 85 = 75\text{ °C}$ dan $\Delta T_2 = 100 - 40 = 60\text{ °C}$. Diperoleh $LMTD_d = 67{,}22\text{ °C}$ dan $U_d = 422{,}6\text{ W/(m}^2\cdot\text{K)}$. Latihan: hitung ulang $U_d$ jika luas efektif berkurang akibat plugging 30 tabung.</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan ulang geometri baffle, diameter tabung, atau seleksi tipe TEMA baru berada di ranah Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur langsung pemodelan fouling dan penurunan tekanan pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan data operasi kotor hari ini dengan spesifikasi panas teoritis tanpa memeriksa apakah fluida aktual sama dengan fluida desain.</p>
  <p><em>Sumber: Standar TEMA (Metric Data Sheet); API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>B. Akuisisi data DCS dan validasi neraca panas aktual</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 12.B mencakup akuisisi data dcs dan validasi neraca panas aktual dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan data suhu, tekanan, dan laju alir stabil serta memenuhi hukum kekekalan energi sebelum menghitung koefisien perpindahan panas.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan kondisi operasi tunak (steady-state); perbandingan duty panas sisi panas ($Q_{\text{hot}}$) vs sisi dingin ($Q_{\text{cold}}$); aturan toleransi ketidakseimbangan neraca panas (umumnya $\le 5\%$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q = \dot{m} \cdot c_p \cdot \Delta T$; $\%\text{Error} = \frac{|Q_{\text{hot}} - Q_{\text{cold}}|}{Q_{\text{avg}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil rata-rata data 24 jam tanpa gangguan transien. Verifikasi pembacaan termokopel dan sensor laju alir terhadap data kalibrasi terakhir. Tolak kalkulasi fouling bila error neraca panas melampaui 5–10%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat kondisi kotor, suhu keluar sisi panas naik menjadi 112 °C (seharusnya 100 °C) dan suhu keluar sisi dingin turun menjadi 76 °C (seharusnya 85 °C). Duty panas turun dari 4,50 MW menjadi 3,60 MW (turun 20%). Latihan: sebutkan 3 kesalahan instrumen lapangan yang paling sering memicu error neraca panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemeliharaan kalibrasi elektronik transmitter diferensial tekanan.</p>
  <h4>Keterkaitan</h4>
  <p>Data bersih tervalidasi menjadi input utama perhitungan $U_{\text{aktual}}$ (12.C) dan $R_f$ (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koefisien fouling dari satu pembacaan sesaat saat pabrik baru saja mengalami perubahan beban produksi mendadak.</p>
  <p><em>Sumber: Standar TEMA (Metric Data Sheet); API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>C. Perhitungan LMTD aktual dan koefisien perpindahan panas keseluruhan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 12.C mencakup perhitungan lmtd aktual dan koefisien perpindahan panas keseluruhan dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan kemampuan transfer panas aktual ($U_{\text{aktual}}$) dibanding kondisi desain ($U_d$).</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan beda suhu rata-rata logaritmik ($LMTD$) aliran berlawanan arah (counter-current) aktual; efek koreksi $F_t$ untuk aliran shell-and-tube multi-pass; perbandingan rasio $U_{\text{aktual}}/U_d$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$LMTD = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$; $U_a = \frac{Q_{\text{act}}}{A \cdot F_t \cdot LMTD_a}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Delta T_1 = T_{h,in} - T_{c,out}$ dan $\Delta T_2 = T_{h,out} - T_{c,in}$. Hitung $LMTD_a$ lalu masukkan ke persamaan $U_a$. Bandingkan langsung terhadap $U_d$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondisi kotor E-405: $\Delta T_1 = 84\text{ °C}$, $\Delta T_2 = 72\text{ °C}$, sehingga $LMTD_a = 77{,}85\text{ °C}$. Dengan $Q_{\text{act}} = 3{,}60\text{ MW}$, diperoleh $U_a = 292{,}0\text{ W/(m}^2\cdot\text{K)}$ (turun 30,9% dari $U_d$). Latihan: tafsirkan mengapa $LMTD$ justru naik ketika unjuk kerja exchanger memburuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kalor jenis fluida ($c_p$) konstan sepanjang perubahan suhu moderat dan tidak terjadi perubahan fasa parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan angka $U_a$ untuk dikonversi menjadi hambatan fouling $R_f$ pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rata-rata aritmatika sederhana suhu dibanding rumus logaritmik ketika perbedaan ujung $\Delta T_1$ dan $\Delta T_2$ cukup lebar.</p>
  <p><em>Sumber: Standar TEMA (Metric Data Sheet); API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>D. Indikator penurunan unjuk kerja di unit hilir (energy penalty)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 12.D mencakup indikator penurunan unjuk kerja di unit hilir (energy penalty) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi dampak hilangnya beban transfer panas E-405 terhadap konsumsi bahan bakar furnace dan beban pendingin utilitas.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan beban pemanas tambahan (duty deficit = 0,90 MW) yang harus ditutup oleh furnace hilir atau menara pendingin; konversi defisit energi menjadi estimasi biaya bahan bakar harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energy penalty: $\Delta Q = Q_d - Q_{\text{act}}$; biaya bahan bakar tambahan $= \frac{\Delta Q}{\eta_f} \cdot t \cdot C_{\text{fuel}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kehilangan panas dalam satuan MW atau MMBtu/jam. Bagi dengan efisiensi termal furnace hilir (85%) untuk mengetahui energi bahan bakar ekstra yang dibakar per hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Defisit 0,90 MW (setara 3,07 MMBtu/jam) dengan efisiensi furnace 85% membutuhkan tambahan bahan bakar 3,61 MMBtu/jam. Pada harga energi USD 6/MMBtu, biaya penalti mencapai USD 520/hari (~USD 15.600/bulan). Latihan: hitung penghematan per tahun jika exchanger dipulihkan penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan pasar energi listrik atau pajak emisi karbon regional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter biaya kunci untuk menghitung jadwal pembersihan ekonomis pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kinerja penukar kalor semata-mata dari angka suhu keluar tanpa menghitung biaya bahan bakar yang terbuang akibat fouling.</p>
  <p><em>Sumber: Standar TEMA (Metric Data Sheet); API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa awal penyebab non-fouling penurunan kinerja</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 12.E mencakup daftar periksa awal penyebab non-fouling penurunan kinerja dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyingkirkan kemungkinan gangguan mekanis atau proses sebelum menyimpulkan penyebab tunggal adalah kerak/fouling.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan bypass katup terbuka sebagian, kebocoran internal sekat pass (pass-partition leak), gas/udara terjebak (vapor binding), perubahan laju alir pompa, serta perubahan sifat viskositas fluida umpan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bypass valve; pass-partition leakage; vapor binding; air-lock; troubleshooting tree.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan verifikasi posisi fisik katup bypass di lapangan, periksa pembacaan tekanan masuk/keluar sisi shell dan tube, serta cek apakah terdapat riwayat penurunan debit pompa pengumpan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengecekan lapangan pada E-405 memastikan katup bypass tertutup rapat dan debit fluida tetap sesuai desain 100%, sehingga indikasi menguat pada akumulasi fouling. Latihan: jelaskan bagaimana bypass terbuka 15% memengaruhi kurva suhu dan $\Delta P$ dibandingkan fouling berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran akustik ultrasonik internal sekat pass hanya dibahas sebagai opsi lanjutan pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari pembersihan kimia sia-sia bila masalah sebenarnya adalah kebocoran internal mekanis.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjadwalkan pencucian exchanger saat turnaround tanpa pernah memeriksa apakah katup bypass sedang terbuka.</p>
  <p><em>Sumber: Standar TEMA (Metric Data Sheet); API 510 Edisi 11.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kasus 3 — Pemodelan Fouling dan Evaluasi Penurunan Tekanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah penurunan koefisien perpindahan panas menjadi hambatan pengotoran ($R_f$), memodelkan pola pertumbuhan fouling (linear vs asimtotik Kern–Seaton), memantau kenaikan penurunan tekanan ($\Delta P$), serta mengidentifikasi risiko korosi di bawah deposit.</p>

  <details>
  <summary><h3>A. Perhitungan hambatan pengotoran aktual (Rf) berbasis TEMA</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 13.A mencakup perhitungan hambatan pengotoran aktual (rf) berbasis tema dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai numerik hambatan termal fouling aktual ($R_f$) yang menempel pada permukaan tabung.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan penjumlahan tahanan termal seri antara kondisi bersih/desain dan kondisi kotor; perbandingan nilai $R_f$ aktual terhadap batas fouling desain TEMA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_f = \frac{1}{U_a} - \frac{1}{U_d}$, dengan satuan $\text{m}^2\cdot\text{K/W}$ (atau dikalikan $1.000$ untuk $(\text{m}^2\cdot\text{K})/\text{kW}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan $U_a$ dan $U_d$ dihitung dengan luas referensi permukaan yang sama (umumnya luas luar tabung). Bila dibandingkan dengan desain bersih ($U_c$), nyatakan secara eksplisit bahwa hasilnya adalah $R_f$ total, bukan selisih tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $U_d = 422{,}6\text{ W/(m}^2\cdot\text{K)}$ dan $U_a = 292{,}0\text{ W/(m}^2\cdot\text{K)}$, perhitungan Python menghasilkan $R_f = 0{,}001059\text{ m}^2\cdot\text{K/W}$ (setara 1,059 $\text{m}^2\cdot\text{K/kW}$). Latihan: bandingkan hasil tersebut dengan batas fouling desain hidrokarbon berat TEMA (~0,00053 $\text{m}^2\cdot\text{K/W}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan mengasumsikan koefisien konveksi film kedua sisi fluida tidak berubah tajam selama periode perbandingan.</p>
  <h4>Keterkaitan</h4>
  <p>Deret waktu $R_f(t)$ diplot pada subbab 13.B untuk memprediksi kapan exchanger harus dibersihkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan satuan imperial dan satuan SI pada nilai $R_f$ tanpa menerapkan faktor konversi $0{,}1761$.</p>
  <p><em>Sumber: Standar TEMA; API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>B. Model pertumbuhan fouling linear vs asimtotik Kern–Seaton</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 13.B mencakup model pertumbuhan fouling linear vs asimtotik kern–seaton dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pola akumulasi kerak dari data historis untuk memproyeksikan sisa waktu operasi menuju batas unjuk kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Fouling linear (deposit terus bertambah tanpa batas, kristalisasi/polimerisasi); fouling asimtotik Kern–Seaton (laju deposisi diseimbangkan laju pengikisan aliran hingga mencapai nilai jenuh $R_f^*$); periode induksi awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_f(t) = R_f^* \left(1 - e^{-t/\tau}\right)$ (Kern–Seaton), dengan $\tau$ konstanta waktu karakteristik; model linear $R_f(t) = k_f \cdot t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot data $R_f(t)$ mingguan sejak pembersihan terakhir. Periksa apakah kemiringan kurva melandai menuju batas datar (asimtotik) atau terus menanjak tajam (linear/polimerisasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika E-405 mencapai $R_f = 0{,}001059\text{ m}^2\cdot\text{K/W}$ dalam 12 bulan dengan pola mendekati linear ($k_f \approx 8{,}8 \times 10^{-5}\text{ m}^2\cdot\text{K/(W}\cdot\text{bulan)}$), proyeksi 6 bulan ke depan dapat menurunkan duty melewati batas minimum proses. Latihan: tafsirkan mengapa peningkatan kecepatan aliran tabung cenderung menurunkan nilai jenuh $R_f^*$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model kimia deposisi aspalten kompleks tingkat molekuler.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input model optimasi siklus pembersihan ekonomis pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan ekstrapolasi linear jangka panjang pada mekanisme yang sebenarnya menunjukkan perilaku eksponensial atau asimtotik.</p>
  <p><em>Sumber: Standar TEMA; API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>C. Pemantauan kenaikan penurunan tekanan (Delta P) sisi shell dan tube</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 13.C mencakup pemantauan kenaikan penurunan tekanan (delta p) sisi shell dan tube dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan akumulasi ketebalan deposit terhadap penyempitan diameter hidrolik dan kenaikan beban daya pompa.</p>
  <h4>Poin bahasan</h4>
  <p>Korelasi kenaikan $\Delta P$ terhadap penyusutan luas penampang bebas tabung (sebanding dengan $1/d_i^5$ untuk aliran turbulen) atau penyumbatan celah baffle di sisi shell.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta P \propto \frac{f \cdot L \cdot \rho v^2}{2 d_i}$; kenaikan daya pompa $\Delta W_p = \frac{\dot{V} \cdot \Delta(\Delta P)}{\eta_p}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selisih tekanan inlet–outlet kedua sisi secara paralel dengan perhitungan $R_f$. Bila $\Delta P$ naik tajam lebih dulu dibanding $R_f$, curigai penyumbatan mekanis lokal atau kerak kasar pada ujung tabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sisi tube E-405 mengalami kenaikan $\Delta P$ dari 0,45 bar (bersih) menjadi 1,18 bar (+162%) yang mendekati batas tekanan kepala pompa pengumpan. Latihan: hitung persen kenaikan daya pompa bila debit aliran dijaga konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan sifat fluida inkompresibel dan fasa tunggal cair di seluruh lintasan.</p>
  <h4>Keterkaitan</h4>
  <p>Memisahkan gejala fouling dari masalah kerusakan baffle internal pada subbab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau penurunan efisiensi termal dan melupakan bahwa lonjakan $\Delta P$ dapat merusak pompa atau melebihi batas tekanan desain baffle.</p>
  <p><em>Sumber: Standar TEMA; API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>D. Membedakan gejala fouling dari kebocoran baffle atau penyumbatan parsial</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 13.D mencakup membedakan gejala fouling dari kebocoran baffle atau penyumbatan parsial dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tanda silang ($U_a$ dan $\Delta P$) untuk mendiagnosis akar gangguan hidraulik internal penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks diagnostik: ($U$ turun, $\Delta P$ naik berarti fouling/kerak); ($U$ turun, $\Delta P$ turun berarti bypass/kebocoran baffle internal); ($U$ tetap, $\Delta P$ naik berarti penyumbatan parsial di saringan inlet).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagnostic matrix; short-circuiting; baffle leakage; tube-sheet blockage.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan arah perubahan $U_a$ dan $\Delta P$ terhadap baseline bersih secara bersamaan. Bila ditemukan gejala penurunan kedua parameter sekaligus, rencanakan inspeksi visual/endoskopi internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus E-405, $U_a$ turun 30,9% sedangkan $\Delta P$ naik 162%; kombinasi ini mengonfirmasi fouling tebal, bukan bypass internal. Latihan: tentukan diagnosis yang paling mungkin jika $U_a$ turun 25% tetapi $\Delta P$ shell ikut turun 20%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode pelacakan zat warna (tracer test) isotop radioaktif saat beroperasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pemilihan metode pembersihan di Bab 14 serta titik fokus inspeksi mekanis di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh penurunan unjuk kerja exchanger selalu disebabkan oleh fouling sehingga kegagalan sekat internal tidak terdiagnosis.</p>
  <p><em>Sumber: Standar TEMA; API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>E. Risiko korosi di bawah deposit (UDC) akibat akumulasi fouling</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 13.E mencakup risiko korosi di bawah deposit (udc) akibat akumulasi fouling dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai ancaman integritas dinding tabung ketika lapisan kerak/lumpur menciptakan sel konsentrasi lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme jebakan klorida, mikroba (MIC), dan oksigen terlarut di bawah deposit lambat aliran; transisi dari masalah efisiensi energi menjadi kebocoran fluida antar-sisi (tube-to-shell leak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>UDC (Under-Deposit Corrosion); MIC (Microbiologically Influenced Corrosion); differential aeration cell; cross-contamination.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah aliran air pendingin atau hidrokarbon berada lebih rendah dari kecepatan minimum anti-sedimentasi (umumnya $1{,}0\text{ m/s}$ untuk air pendingin dalam tabung). Masukkan bundel berdeposit berat ke daftar risiko tinggi inspeksi RFT/IRIS Bab 15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena penyumbatan deposit memperlambat aliran pada baris tabung bawah E-405 hingga $< 0{,}5\text{ m/s}$, risiko pitting UDC meningkat drastis yang memicu kebutuhan pemeriksaan bundel penuh saat pencucian. Latihan: jelaskan mengapa tabung berkecepatan aliran sangat rendah sering bocor lebih dulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme elektrokimia sel aerasi diferensial tingkat laboratorium berada di rumpun Korosi dan Proteksi Permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung masalah kinerja energi Bab 12–13 ke integritas mekanis tabung Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan exchanger berdeposit berat tetap beroperasi dengan alasan panas masih cukup tanpa menyadari kerak sedang memicu korosi tembus dinding.</p>
  <p><em>Sumber: Standar TEMA; API RP 571 Edisi 3 (2020).</em></p>
  </details>

  <details>
  <summary><h3>F. Pencegahan operasional melalui kontrol kecepatan aliran dan aditif kimia</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 13.F mencakup pencegahan operasional melalui kontrol kecepatan aliran dan aditif kimia dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas operasi preventif untuk memperlambat laju fouling setelah exchanger dibersihkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaturan laju alir minimum agar tegangan geser aliran mampu menghambat deposisi awal; penerapan dispersan/antiskalan/biocide pada sistem air pendingin; pencatatan parameter kimia dalam IOW.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Minimum velocity; wall shear stress; antifoulant/dispersant; fouling mitigation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan batas kecepatan minimum sisi tube dan pantau konsistensi injeksi kimia penghambat kerak bersama tim pengolahan air utilitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan laju alir sisi tube dari 0,8 m/s menjadi 1,5 m/s pasca-pembersihan diharapkan mengurangi laju akumulasi deposit hingga separuhnya. Latihan: susun dua parameter IOW untuk memantau keefektifan injeksi antiskalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi kimia khusus merek aditif komersial disesuaikan dengan spesifikasi pemasok water treatment.</p>
  <h4>Keterkaitan</h4>
  <p>Terintegrasi dengan penetapan batas jendela operasi pabrik pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan dosis bahan kimia antifoulant secara berlebihan tanpa uji kompatibilitas korosi terhadap material tabung.</p>
  <p><em>Sumber: Standar TEMA; API RP 571 Edisi 3 (2020).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kasus 3 — Strategi Diagnostik Online dan Perencanaan Pembersihan</h2></summary>

<p><strong>Catatan:</strong> Bab ini fokus pada keputusan operasional sebelum penghentian: metode diagnostik saat penukar kalor masih beroperasi (on-stream), penentuan interval pembersihan ekonomis (optimasi penalti energi vs biaya cuci), pemilihan teknik pembersihan mekanis/kimia, serta pengelolaan limbahnya.</p>

  <details>
  <summary><h3>A. Diagnostik on-stream menggunakan termografi inframerah dan akustik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 14.A mencakup diagnostik on-stream menggunakan termografi inframerah dan akustik dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi pola penyumbatan dan distribusi aliran tidak merata tanpa membuka penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <p>Pemindaian kamera termal IR pada selubung shell dan tutup channel untuk mendeteksi zona dingin (penyumbatan) atau panas ekstrem (bypass); pendengaran akustik indikasi getaran tabung (flow-induced vibration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Infrared thermography (IRT); thermal gradient; cold spot; acoustic leak detection.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemindaian pada kondisi beban stabil dan catat emisivitas permukaan logam (atau gunakan area tanpa cat mengilap). Dokumentasikan profil suhu sepanjang sumbu shell dari nozzle inlet ke outlet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Citra IR pada tutup channel E-405 menunjukkan zona bagian bawah 12 °C lebih dingin daripada bagian atas, menandakan penumpukan sedimen padat pada deret tabung bawah. Latihan: jelaskan keterbatasan kamera IR bila permukaan shell tertutup lapisan insulasi penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>IRT hanya membaca suhu permukaan eksternal dan tidak mengukur ketebalan dinding tabung internal.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menyusun ekspektasi tingkat kotoran sebelum perencanaan pencucian pada subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu menggunakan kamera IR pada permukaan baja tahan karat mengilap tanpa mengoreksi nilai emisivitas.</p>
  <p><em>Sumber: Standar TEMA; praktik pembersihan industri API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>B. Optimasi interval pembersihan ekonomis (energi vs downtime)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 14.B mencakup optimasi interval pembersihan ekonomis (energi vs downtime) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jadwal siklus pembersihan optimal yang meminimalkan total biaya rata-rata per bulan operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Trade-off antara biaya tetap setiap kali pembersihan ($C_c$, termasuk buka tutup, hydrojetting, downtime) dan akumulasi biaya penalti energi akibat fouling ($k_{\text{cost}} \cdot t^2$ untuk fouling linear).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{opt}} = \sqrt{\frac{C_c}{k_{\text{cost}}}}$, dengan $C_c$ biaya sekali pembersihan (USD) dan $k_{\text{cost}}$ koefisien laju penalti energi (USD/bulan²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan biaya total satu siklus pencucian terencana (termasuk perancah dan downtime) serta laju kenaikan biaya bahan bakar per bulan. Hitung $t_{\text{opt}}$ dan cocokkan terhadap jendela turnaround atau ketersediaan exchanger cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan biaya cuci $C_c = 18.000$ USD dan laju penalti energi $k_{\text{cost}} = 150$ USD/bulan², perhitungan Python memberikan $t_{\text{opt}} = \sqrt{18.000/150} = 10{,}95\text{ bulan}$ (~11 bulan). Latihan: hitung ulang $t_{\text{opt}}$ bila biaya cuci naik menjadi USD 32.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus analitik sederhana berlaku untuk laju biaya penalti meningkat linear terhadap waktu; bila ada batas maksimum $\Delta P$ pompa yang lebih cepat tercapai, batas $\Delta P$ wajib menjadi pemicu utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan jadwal pembersihan dengan portofolio anggaran turnaround pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu hingga turnaround 3 tahun sekali padahal titik optimal ekonomis pencucian hanya 11 bulan, sehingga biaya energi terbuang jauh melampaui biaya cuci.</p>
  <p><em>Sumber: Standar TEMA; praktik pembersihan industri API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>C. Pemilihan metode pembersihan: mekanis hydrojetting vs kimia</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 14.C mencakup pemilihan metode pembersihan: mekanis hydrojetting vs kimia dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih teknologi pencucian yang efektif mengangkat jenis kerak tanpa merusak ketebalan dinding tabung maupun lingkungan.</p>
  <h4>Poin bahasan</h4>
  <p>High-pressure water jetting (HPWJ, 500–1.500 bar) untuk kerak keras dan endapan dalam tabung lurus; chemical cleaning (asam/basa/kelat terkendali) untuk fouling sisi shell yang rumit atau tabung berbentuk U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HPWJ (High-Pressure Water Jetting); chemical circulation; inhibitor korosi; passivation; U-tube bundle.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sampel kerak/deposit untuk uji kelarutan laboratorium sebelum menyetujui pencucian kimia. Jika kerak tidak larut secara kimia atau mengandung hidrokarbon berat, pilih pencucian uap/degreasing diikuti hydrojetting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk deposit lumpur berminyak dan kerak tipis sisi tube E-405, pencucian HPWJ 700 bar dipilih karena cepat, tidak meninggalkan residu asam korosif, dan aman bagi baja karbon maupun paduan. Latihan: sebutkan dua risiko keselamatan utama yang harus dikendalikan saat operasi HPWJ 1.000 bar.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur izin kerja ruang terbatas dan kualifikasi operator pompa bertekanan tinggi merujuk pada SOP K3 perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan permukaan tabung bersih agar layak dilakukan pengujian RFT/IRIS pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan larutan asam kuat tanpa inhibitor korosi yang tepat sehingga menyebabkan penipisan dinding tabung merata saat pencucian.</p>
  <p><em>Sumber: Standar TEMA; praktik pembersihan industri API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>D. Pengendalian risiko korosi dan limbah pasca-pencucian kimia</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 14.D mencakup pengendalian risiko korosi dan limbah pasca-pencucian kimia dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola parameter pH, suhu, dan konsentrasi inhibitor selama pencucian kimia serta memastikan netralisasi limbah sesuai regulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pemantauan laju korosi menggunakan coupon korosi selama sirkulasi kimia; pembuangan/netralisasi cairan limbah asam/basa dan pengelolaan lumpur hidrokarbon B3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Corrosion coupon; neutralization; spent cleaning fluid; hazardous waste manifest.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi konsentrasi inhibitor sebelum larutan dipanaskan. Pantau kadar besi terlarut ($\text{Fe}^{2+}$) secara berkala; hentikan sirkulasi bila kenaikan kadar besi melambat datar untuk mencegah korosi logam induk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sirkulasi larutan pembersih dibatasi maksimal 6 jam pada suhu 50 °C dengan laju korosi coupon wajib maksimum $0{,}5\text{ mm/tahun}$ ekuivalen; cairan bekas wajib dinetralkan hingga pH 6,5–8,5 sebelum masuk unit pengolah limbah. Latihan: tentukan tindakan darurat jika kadar gas H2S melonjak saat pencucian asam.</p>
  <h4>Batas Cakupan</h4>
  <p>Peraturan baku mutu air limbah nasional dan provinsi dirujuk terpisah sesuai lokasi fasilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kriteria keberhasilan eksekusi pembersihan sebelum inspeksi mekanis dimulai pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang cairan bilasan pertama hasil pencucian kimia langsung ke saluran drainase air hujan tanpa pemeriksaan pH maupun kadar minyak.</p>
  <p><em>Sumber: Standar TEMA; praktik pembersihan industri API 510 Edisi 11.</em></p>
  </details>

  <details>
  <summary><h3>E. Evaluasi efektivitas pembersihan melalui pemulihan baseline</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 14.E mencakup evaluasi efektivitas pembersihan melalui pemulihan baseline dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi secara kuantitatif apakah pembersihan telah mengembalikan kinerja termal dan penurunan tekanan mendekati desain.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan ulang $U_{\text{pasca-cuci}}$ dan $\Delta P_{\text{pasca-cuci}}$ setelah operasi kembali stabil 48 jam; faktor pemulihan kinerja (recovery factor).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Recovery ratio $= \frac{U_{\text{after}} - U_{\text{before}}}{U_d - U_{\text{before}}} \times 100\%$; residual fouling.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $U$ pasca-cuci terhadap $U_d$. Bila rasio pemulihan lebih rendah dari 80%, selidiki kemungkinan masih adanya kerak tertinggal atau masalah mekanis internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pasca-pencucian E-405 menghasilkan $U_{\text{after}} = 408\text{ W/(m}^2\cdot\text{K)}$ dari sebelumnya $292{,}0\text{ W/(m}^2\cdot\text{K)}$ (desain 422,6), maka rasio pemulihan adalah $88{,}8\%$ (sangat baik). Latihan: hitung ulang titik mulai kurva fouling baru pada IDMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup klaim garansi kontrak jasa pembersihan pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus kinerja Bab 12–14 sekaligus memulai inspeksi mekanis bundel pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan pencucian berhasil hanya dari inspeksi visual ujung luar tabung tanpa pernah mengukur ulang nilai $U$ dan $\Delta P$ setelah beroperasi kembali.</p>
  <p><em>Sumber: Standar TEMA; praktik pembersihan industri API 510 Edisi 11.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Kasus 3 — Inspeksi Bundel Tabung dan Integritas Mekanis Exchanger</h2></summary>

<p><strong>Catatan:</strong> Setelah bundel tabung dibersihkan, bab ini membahas pemeriksaan integritas mekanis penukar kalor: uji Eddy Current (ECT), Remote Field Testing (RFT), Internal Rotary Inspection System (IRIS), penilaian zona tube-sheet dan baffle, kriteria penyumbatan (plugging) tabung, serta evaluasi umur sisa komponen bertekanan.</p>

  <details>
  <summary><h3>A. Pemilihan metode NDT tabung: ECT, RFT, dan IRIS</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 15.A mencakup pemilihan metode ndt tabung: ect, rft, dan iris dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih teknik inspeksi elektromagnetik atau ultrasonik yang tepat berdasarkan material tabung (feromagnetik vs non-feromagnetik).</p>
  <h4>Poin bahasan</h4>
  <p>ECT (Eddy Current Testing) untuk tabung non-feromagnetik (tembaga, titanium, baja tahan karat austenitik); RFT/NFT/MFL untuk tabung baja karbon feromagnetik; IRIS (Internal Rotary Inspection System) untuk verifikasi presisi kehilangan dinding pada tabung baja karbon maupun paduan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ECT; RFT (Remote Field Testing); IRIS; ferromagnetic vs non-ferromagnetic; wall loss %.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: verifikasi material tabung. Langkah 2: gunakan metode skrining cepat (ECT/RFT) pada 100% tabung kritis atau sampel representatif. Langkah 3: konfirmasi setiap indikasi penipisan melampaui 40% dengan IRIS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena bundel E-405 menggunakan tabung baja karbon feromagnetik A179, dilakukan skrining RFT 100% (420 tabung) dilanjutkan verifikasi IRIS pada 45 tabung yang menunjukkan indikasi kehilangan dinding $> 40\%$. Latihan: jelaskan mengapa probe ECT standar tidak efektif pada tabung baja karbon berdinding tebal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi operator NDT Level II/III maupun fisika sinyal Lissajous secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan peta distribusi tabung rusak untuk kriteria plugging pada subbab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan jasa inspeksi ECT standar untuk bundel tabung baja karbon tanpa mengklarifikasi bahwa material bersifat feromagnetik.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME PCC-1; Standar TEMA.</em></p>
  </details>

  <details>
  <summary><h3>B. Identifikasi cacat kritis di zona tube-sheet, baffle, dan tikungan U</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 15.B mencakup identifikasi cacat kritis di zona tube-sheet, baffle, dan tikungan u dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan lokasi rawan keausan mekanis dan korosi celah di sepanjang bundel penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <p>Fretting/keausan gesek pada kontak tabung-baffle akibat getaran (flow-induced vibration); korosi celah (crevice corrosion) di balik ekspansi rol tube-sheet; penipisan erosi di depan nozzle inlet shell.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baffle cut; tube-to-tubesheet joint; fretting wear; impingement plate; crevice corrosion.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa data peta tabung (tube sheet map) hasil RFT/IRIS untuk melihat pola pengelompokan kerusakan. Kerusakan berderet dekat inlet mengindikasikan erosi/impingement; kerusakan acak di tengah mengindikasikan UDC atau fretting baffle.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 45 tabung terverifikasi IRIS pada E-405, 24 tabung mengalami penipisan >60% tepat di zona bawah penyangga baffle ke-3 dan 8 tabung berlubang kecil akibat UDC. Latihan: sebutkan tindakan mekanis tambahan jika kerusakan terkumpul tepat di bawah nozzle masuk shell.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis modal numerik getaran aliran (CFD/FEA) untuk mendesain ulang jarak baffle.</p>
  <h4>Keterkaitan</h4>
  <p>Data pola kerusakan digunakan untuk menetapkan persentase plugging (15.C) dan jadwal penggantian bundel (15.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan inspeksi hanya 10% tabung acak sehingga kantong kerusakan berat tepat di bawah nozzle inlet tidak terdeteksi.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME PCC-1; Standar TEMA.</em></p>
  </details>

  <details>
  <summary><h3>C. Kriteria plugging tabung dan batas maksimum kehilangan luas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 15.C mencakup kriteria plugging tabung dan batas maksimum kehilangan luas dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kapan sebuah tabung harus disumbat (plugging) dan memantau dampak kumulatifnya terhadap kapasitas proses.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang batas plugging berdasarkan kehilangan tebal dinding (umumnya $\ge 60$–$80\%$ sesuai API 510/prosedur pemilik); jenis sumbat mekanis (tapered plug/expander plug); batas maksimum plugging sebelum retubing/penggantian bundel (10–15%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\%\text{Plug} = \frac{N_{\text{plugged}}}{N_{\text{total}}} \times 100\%$; tapered plug; tube stabilization.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap tabung rusak pada tube-sheet map dengan koordinat baris-kolom. Pastikan kedua ujung tabung disumbat rapat dan tabung bocor diberi lubang ventilasi kecil agar tidak terperangkap tekanan saat pemanasan ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan total $N_{\text{total}} = 420$ tabung dan $N_{\text{plugged}} = 32$ tabung, perhitungan Python memberikan $\%\text{Plug} = 7{,}62\%$ (masih di batas aman <10%, sehingga bundel layak dilanjutkan hingga siklus turnaround berikutnya). Latihan: hitung sisa cadangan tabung sebelum mencapai batas 12%.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila terlalu banyak tabung disumbat, kecepatan aliran tabung tersisa meningkat tajam sehingga meningkatkan $\Delta P$ dan risiko erosi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input bagi analisis ekonomi penggantian bundel pada subbab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyumbat tabung bocor hanya pada satu sisi saja sehingga fluida bertekanan tetap masuk ke tabung dan menimbulkan bahaya pecah saat ekspansi termal.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME PCC-1; Standar TEMA.</em></p>
  </details>

  <details>
  <summary><h3>D. Inspeksi shell, channel, dan komponen bertekanan dengan API 510</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 15.D mencakup inspeksi shell, channel, dan komponen bertekanan dengan api 510 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan bagian penahan tekanan eksternal penukar kalor tidak terabaikan saat fokus tertuju pada bundel tabung.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran ketebalan UT CML pada shell, kepala channel, sekat pass-partition, nozzle, dan permukaan dudukan gasket flange; evaluasi deformasi atau korosi celah di bawah pelat penyekat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pass-partition plate; gasket seating face; shell CML; API 510 external component check.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selagi bundel ditarik keluar, lakukan inspeksi visual menyeluruh dan UT grid pada dinding dalam shell (khususnya bagian dasar tempat sedimen berkumpul) serta cek kelurusan flange.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan bagian dalam shell E-405 menemukan korosi umum ringan dengan tebal sisa 13,2 mm (terhadap $t_{\min} = 9{,}8\text{ mm}$) dan laju korosi 0,15 mm/tahun sehingga umur sisa shell lebih dari 20 tahun. Latihan: identifikasi potensi risiko jika sekat pass-partition melengkung akibat tekanan diferensial.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi integritas baut flange bertekanan mengacu pada prosedur pengencangan torsi terkendali ASME PCC-1.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi berkas API 510 unit penukar kalor dan memperbarui basis data IDMS Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa bundel tabung yang ditarik sambil mengabaikan inspeksi visual kondisi internal shell yang jarang bisa diakses.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME PCC-1; Standar TEMA.</em></p>
  </details>

  <details>
  <summary><h3>E. Evaluasi umur sisa bundel dan keputusan retubing vs bundel baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 15.E mencakup evaluasi umur sisa bundel dan keputusan retubing vs bundel baru dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan biaya dan waktu pelaksanaan antara menyumbat ulang, retubing, atau fabrikasi bundel baru lengkap.</p>
  <h4>Poin bahasan</h4>
  <p>Proyeksi jumlah tabung yang diperkirakan gagal pada inspeksi berikutnya berdasarkan laju pertumbuhan UDC/fretting; perbandingan biaya serta waktu tunggu pengadaan (lead time).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Retubing vs new bundle; remaining bundle life; plugging projection; lead time procurement.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung proyeksi $\%\text{Plug}$ kumulatif untuk siklus 2 tahun dan 4 tahun ke depan. Jika diproyeksikan melampaui batas 10–15% sebelum turnaround berikutnya, ajukan pengadaan bundel baru sedini mungkin (mengingat lead time fabrikasi 6–12 bulan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada laju kerusakan saat ini (~15 tabung/2 tahun), dalam 4 tahun total plugging diproyeksikan mencapai $(32+30)/420 = 14{,}8\%$. Manajemen memutuskan memesan bundel pengganti (material upgrade) untuk dipasang pada turnaround besar mendatang. Latihan: tentukan kapan retubing di lokasi lebih ekonomis dibanding membeli bundel baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi waktu pengadaan material khusus bergantung pada kondisi rantai pasok global terkini.</p>
  <h4>Keterkaitan</h4>
  <p>Terintegrasi ke perencanaan CAPEX/OPEX turnaround pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda pemesanan bundel pengganti hingga tingkat plugging mencapai 15%, lalu terpaksa melakukan shutdown panjang menunggu pengiriman pabrik.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME PCC-1; Standar TEMA.</em></p>
  </details>

  <details>
  <summary><h3>F. Uji tekanan diferensial shell-tube dan penutupan Kasus 3</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 15.F mencakup uji tekanan diferensial shell-tube dan penutupan kasus 3 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi tidak adanya kebocoran tabung atau sumbat baru sebelum penukar kalor dikembalikan ke operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Uji hidrostatik sisi shell terlebih dahulu untuk mendeteksi tetesan air pada ujung tabung atau sumbat baru pada tube-sheet; dilanjutkan uji sisi tube dan perakitan gasket baru sesuai standar pengencangan baut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Shell-side hydrotest; tube-plug leak check; flange bolting torque; ASME PCC-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keringkan kedua ujung tube-sheet sebelum menaikkan tekanan sisi shell. Amati seluruh 420 lubang tabung dan 32 sumbat selama minimal 30 menit pada tekanan uji. Pasang gasket baru satu kali pakai saat menutup channel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji sisi shell pada 1,8 MPa menunjukkan 0 tetesan pada seluruh 32 sumbat mekanis maupun sambungan rol tube-sheet; exchanger ditutup dan siap masuk layanan dengan kurva baseline $U$ baru. Latihan: jelaskan mengapa uji sisi shell wajib dilakukan lebih dulu sebelum menutup penutup channel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji kebocoran helium tingkat ultra-presisi untuk aplikasi nuklir atau vakum tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Kasus 3 dan membawa seluruh temuan kasus 1–3 ke sistem integrasi data lintas pabrik pada Bab 16–20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kembali gasket spiral wound lama setelah membuka channel sehingga memicu kebocoran eksternal saat start-up.</p>
  <p><em>Sumber: API 510 Edisi 11; ASME PCC-1; Standar TEMA.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Integrasi Dokumen Teknis dan Corrosion Control Document (CCD)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengikat seluruh dokumen dari tiga kasus ke dalam satu arsitektur dokumentasi teknis hidup sesuai API RP 970: Corrosion Control Document (CCD), penandaan corrosion loop pada P&amp;ID, sinkronisasi IDMS–CMMS–ERP, serta tata kelola revisi pasca-MOC.</p>

  <details>
  <summary><h3>A. Arsitektur Corrosion Control Document (CCD) berbasis API RP 970</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 16.A mencakup arsitektur corrosion control document (ccd) berbasis api rp 970 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang isi inti CCD sebagai dokumen rujukan tunggal mengenai mekanisme kerusakan, material, dan strategi kontrol tiap unit proses.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen wajib CCD: deskripsi proses dan kimia fluida, peta korosi pada PFD/P&amp;ID, tabel mekanisme API RP 571 aktif, daftar batas IOW, strategi injeksi kimia, serta tautan ke lokasi inspeksi kritis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>API RP 970 (CCD); PFD/P&amp;ID markup; metallurgy diagram; living document.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun satu CCD per unit proses. Pastikan informasi dari ketiga kasus (peta CUI pipa, kerentanan retak HAZ bejana, dan area fouling/UDC exchanger) tercatat pada bab risiko yang sesuai pada CCD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>CCD Unit Pemisah 300 menggabungkan peta zona CUI jalur 08-HC-1042, batas klorida/pH V-301, serta profil risiko UDC bundel E-405 dalam satu buku indeks yang mudah dicari. Latihan: buat kerangka 6 bagian utama CCD untuk unit pengolahan gas.</p>
  <h4>Batas Cakupan</h4>
  <p>Dokumen tidak menggantikan spesifikasi teknis detail pabrikasi peralatan atau SOP start-up/shutdown operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi induk bagi konfigurasi IDMS (16.C) dan pengendalian alarm IOW (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan CCD sebagai dokumen proyek serah-terima setebal ratusan halaman yang tidak pernah diperbarui setelah pabrik mulai beroperasi.</p>
  <p><em>Sumber: API RP 970; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>B. Penandaan corrosion loop pada P&amp;ID dan isometrik CML</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 16.B mencakup penandaan corrosion loop pada p&amp;id dan isometrik cml dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga kesesuaian visual antara jalur fisik di lapangan, gambar teknik isometrik, dan batas sistem pada basis data inspeksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengkodean warna atau penomoran batas corrosion loop pada P&amp;ID; penomoran unik titik CML pada gambar isometrik; aturan penambahan/penghapusan CML saat segmen pipa diganti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Corrosion loop ID; isometric drawing; CML map; redline markup; as-built status.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi gambar isometrik ke lapangan setiap kali dilakukan penggantian pipa (walking the line). Tandai titik pengukuran baru (baseline) dengan label tahan cuaca yang sama persis dengan kode pada IDMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada segmen pengganti 08-HC-1042, 6 titik CML lama yang telah terpotong diberi status non-aktif (retired) pada IDMS sambil melampirkan 6 titik CML baru (CML-14A s.d. 14F) beserta koordinat isometrik revisi 4. Latihan: identifikasi risiko jika CML lama dihapus permanen dari riwayat basis data.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan perangkat lunak CAD 3D BIM/PDMS tingkat lanjut tidak dibahas secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan konsistensi lokasi pengambilan data pada Bab 4 dan keutuhan riwayat tren ketebalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat nilai pengukuran UT baru pada nomor CML yang salah akibat perbedaan urutan penomoran antara gambar lapangan dan berkas komputer.</p>
  <p><em>Sumber: API RP 970; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>C. Sinkronisasi data antara IDMS, CMMS, dan sistem ERP</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 16.C mencakup sinkronisasi data antara idms, cmms, dan sistem erp dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan silo informasi antara tim inspeksi, pemeliharaan, dan perencanaan pengadaan material.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan master data aset (tag number tunggal); aliran rekomendasi inspeksi dari IDMS menjadi work order pada CMMS; status penyelesaian kerja pada ERP otomatis memicu pemberitahuan verifikasi inspeksi kembali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IDMS; CMMS; ERP; master asset register; bi-directional sync.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan IDMS sebagai sumber kebenaran tunggal untuk data ketebalan dan jadwal RBI, sedangkan CMMS untuk eksekusi kerja fisik dan biaya tenaga kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi penggantian bundel E-405 terbit pada IDMS (REC-405-02), otomatis menciptakan permintaan pembelian material pada ERP (PR-99201) dan tugas kerja turnaround pada CMMS (WO-77105). Latihan: rancang mekanisme validasi agar work order tidak dapat ditutup sebelum laporan NDT diunggah ke IDMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi API webhook atau integrasi middleware TI khusus bukan ranah rekayasa mekanis bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat keterlacakan alur data yang telah diperkenalkan pada Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelola rekomendasi inspeksi menggunakan lembar kerja spreadsheet terpisah sehingga sering hilang saat personel kunci berganti jabatan.</p>
  <p><em>Sumber: API RP 970; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>D. Tata kelola revisi dokumen dan kendali versi pasca-MOC</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 16.D mencakup tata kelola revisi dokumen dan kendali versi pasca-moc dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh dokumen integritas selalu merefleksikan kondisi mutakhir peralatan setelah setiap perubahan.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan penomoran revisi (minor vs mayor), waktu penyelesaian pembaruan as-built (umumnya 30–60 hari pasca-startup), audit kesesuaian dokumen sebelum penutupan MOC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Document control; revision log; as-built deadline; MOC closure checklist.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan izinkan tiket MOC berstatus closed secara penuh jika daftar gambar isometrik, CCD, dan data dasar RBI belum diperbarui dan disahkan pemilik dokumen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan pelapis TSA baru pada pipa 08-HC-1042 serta revisi PWHT nosel N-4 bejana V-301 tercatat dalam log revisi CCD v3.2 dengan tanggal berlaku efektif dan tautan nomor MOC terkait. Latihan: sebutkan 3 akibat fatal bila P&amp;ID pada ruang kontrol tidak mutakhir saat terjadi keadaan darurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar keamanan siber penyimpanan cloud eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan seluruh program integritas terhadap perubahan operasional pada Bab 17–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup seluruh modifikasi fisik langsung di lapangan sambil menumpuk berkas perubahan redline di lemari tanpa pernah direvisi ke versi resmi.</p>
  <p><em>Sumber: API RP 970; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>E. Standarisasi templat pelaporan inspeksi dan bukti pendukung</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 16.E mencakup standarisasi templat pelaporan inspeksi dan bukti pendukung dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan kecepatan tinjauan dan audit dengan menyamakan struktur laporan lapangan di seluruh kontraktor inspeksi.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur minimum laporan NDT/API 510/570: identitas alat/CML, kondisi operasi, jenis alat/kalibrasi, tabel temuan, foto berpenanda lokasi, tanda tangan inspektur bersertifikat, dan perbandingan terhadap nilai sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standard report template; metadata tagging; certifiable signature; audit trail.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan pemasok jasa inspeksi menyerahkan berkas data mentah digital (Excel/CSV) selain versi PDF terkunci agar tim internal dapat langsung memasukkannya ke kalkulasi laju korosi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Standarisasi templat mempersingkat waktu validasi data UT/IRIS dari 2 minggu menjadi 2 hari kerja karena format kolom ID CML dan tebal minimum seragam di seluruh unit. Latihan: tandai 4 kolom wajib pada tabel mentah hasil uji ketebalan UT.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menentukan format baku antarmuka pengguna aplikasi pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi input data untuk pembaruan RBI dan KPI Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima laporan pemindaian ketebalan berupa kumpulan foto buram yang diunggah pada aplikasi pesan tanpa penomoran CML.</p>
  <p><em>Sumber: API RP 970; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>F. Pengelolaan arsip umur hidup (lifetime records) peralatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 16.F mencakup pengelolaan arsip umur hidup (lifetime records) peralatan dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin seluruh dokumen wajib dari sejak pabrik dibangun tetap terbaca dan mudah dicari sepanjang puluhan tahun masa operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kewajiban penyimpanan U-1A, sertifikat material (MTR), riwayat perbaikan las/PWHT, laporan FFS, serta rekam jejak investigasi insiden; mitigasi format berkas usang (migrasi digital).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lifetime record; MTR (Mill Test Report); U-1A data report; digital archiving.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pencadangan berkala pada dua lokasi terpisah serta beri indeks pencarian berdasarkan tag number, tahun, dan jenis dokumen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keberadaan salinan asli laporan U-1A bejana V-301 tahun 2009 memungkinkan tim investigasi Bab 7 menghitung nilai $t_{\min,v}$ dengan cepat tanpa perlu melakukan uji kimia ulang untuk seluruh cangkang. Latihan: identifikasi dokumen paling penting yang paling sering hilang saat pabrik berpindah kepemilikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kewajiban retensi dokumen perpajakan atau keuangan korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup arsitektur dokumentasi integritas sebelum beralih ke data operasi waktu nyata pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang dokumen konstruksi lama saat ruang arsip penuh tanpa terlebih dahulu memindai berkas ke repositori digital.</p>
  <p><em>Sumber: API RP 970; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Integrity Operating Windows (IOW) dan Pengendalian Data Operasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengoperasionalkan API RP 584: mengubah temuan korosi dari ketiga kasus menjadi batas operasi terukur yang dipantau langsung di ruang kontrol agar kerusakan peralatan dapat dicegah sejak di level proses.</p>

  <details>
  <summary><h3>A. Klasifikasi tiga tingkat IOW sesuai API RP 584</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 17.A mencakup klasifikasi tiga tingkat iow sesuai api rp 584 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan urgensi respons berdasarkan tiga kategori jendela operasi: Critical, Standard, dan Informational.</p>
  <h4>Poin bahasan</h4>
  <p>IOW Critical (risiko kerusakan cepat/bencana, respons wajib segera termasuk penurunan beban/shutdown); IOW Standard (memengaruhi laju korosi jangka menengah dalam hitungan hari/minggu); IOW Informational (data latar untuk evaluasi korosi dan tren).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>API RP 584; IOW Critical; IOW Standard; IOW Informational; safe operating limit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan IOW (pencegahan degradasi peralatan bertahap) dari SOL/Safe Operating Limit (pencegahan pecah/meledak langsung terkait PSV). Tetapkan batas untuk ketiga kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada V-301, pH $< 5{,}5$ pada fluida asam adalah IOW Critical (pemicu retak cepat); kadar klorida $> 50\text{ ppm}$ adalah IOW Standard; sedangkan pemantauan kelembapan udara luar untuk CUI 08-HC-1042 adalah IOW Informational. Latihan: klasifikasikan suhu keluar penukar kalor E-405 melampaui ambang desain 115 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan nilai trip otomatis interlock darurat (SIS/ESD) tunduk pada standar keselamatan instrumen IEC 61511.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan pelajaran IOW Kasus 2 (Bab 9–10) ke sistem pemantauan pabrik penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan seluruh parameter proses ke dalam kategori IOW Critical sehingga operator kehilangan fokus terhadap risiko yang benar-benar mendesak.</p>
  <p><em>Sumber: API RP 584; API RP 970; API RP 580 Edisi 4 (2023).</em></p>
  </details>

  <details>
  <summary><h3>B. Penetapan batas numerik IOW spesifik untuk ketiga kasus</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 17.B mencakup penetapan batas numerik iow spesifik untuk ketiga kasus dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai batas atas dan bawah parameter fisik serta kimia berdasarkan mekanisme kerusakan teridentifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Penetapan suhu rentan siklus CUI pada pipa, pH dan klorida pada bejana asam, serta batas temperatur dan kecepatan alir minimum pada penukar kalor untuk mencegah fouling/UDC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Upper/lower threshold; deadband; alarm persistence; corrosion envelope.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil setiap mekanisme kerusakan aktif dari CCD (Bab 16). Cari variabel proses utama yang paling mempercepat laju kerusakan tersebut dan tetapkan ambang terukur beserta waktu toleransi sebelum eskalasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel batas: 08-HC-1042 (suhu operasi 50–120 °C dalam kondisi basah = zona aktif CUI); V-301 (pH $\ge 5{,}5$, $\text{Cl}^- \le 50\text{ ppm}$); E-405 ($v_{\text{tube}} \ge 1{,}0\text{ m/s}$, $\Delta P_{\text{tube}} \le 1{,}3\text{ bar}$). Latihan: tentukan batas IOW tambahan untuk mencegah terjadinya retak tegangan klorida pada baja tahan karat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas kimia eksak harus dikonfirmasi melalui simulasi proses atau rekomendasi spesialis korosi sesuai komposisi unik pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter dasar untuk konfigurasi alarm DCS pada subbab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin tabel angka batas IOW dari pabrik lain tanpa menyesuaikan perbedaan material konstruksi dan jenis bahan baku.</p>
  <p><em>Sumber: API RP 584; API RP 970; API RP 580 Edisi 4 (2023).</em></p>
  </details>

  <details>
  <summary><h3>C. Integrasi alarm DCS dengan panduan respons operator</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 17.C mencakup integrasi alarm dcs dengan panduan respons operator dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan pelanggaran IOW secara visual dengan tindakan korektif spesifik yang harus dilakukan oleh panelman ruang kontrol.</p>
  <h4>Poin bahasan</h4>
  <p>Rasionalisasi alarm DCS agar bebas dari noise berlebih; penyediaan popup panduan respons berisi: penyebab mungkin, konsekuensi mekanis jika diabaikan, tindakan penyesuaian proses, serta kontak eskalasi teknis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alarm rationalization; response guide; DCS graphic; escalation timer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi bunyi alarm hanya untuk IOW Critical yang membutuhkan intervensi dalam hitungan jam. Untuk IOW Standard, gunakan tampilan dasbor harian yang ditinjau bersama insinyur proses dan korosi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pH V-301 turun ke 5,4, layar DCS memunculkan panduan singkat untuk mengecek laju injeksi amina penetral, menghubungi Lead Corrosion Engineer jika melebihi 2 jam, dan mempertimbangkan penurunan beban. Latihan: rancang teks panduan respons 3 langkah untuk lonjakan $\Delta P$ penukar kalor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman skrip PLC/DCS spesifik merek tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Secara langsung menyelesaikan temuan kelelahan alarm (alarm fatigue) dari Kasus 2 Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang alarm IOW baru pada DCS tanpa pernah melengkapi buku panduan tindakan yang jelas bagi operator shift malam.</p>
  <p><em>Sumber: API RP 584; API RP 970; API RP 580 Edisi 4 (2023).</em></p>
  </details>

  <details>
  <summary><h3>D. Kalkulasi indeks kepatuhan IOW dan analisis eksursi kumulatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 17.D mencakup kalkulasi indeks kepatuhan iow dan analisis eksursi kumulatif dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kesehatan operasi pabrik terhadap batas integritas menggunakan indikator kepatuhan bulanan.</p>
  <h4>Poin bahasan</h4>
  <p>Persentase waktu operasi dalam batas aman (in-window compliance); hitungan durasi total pelanggaran berulang; korelasi tren eksursi terhadap kenaikan laju korosi aktual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{IOW Compliance} = \left(1 - \frac{\sum t_{\text{excursion}}}{t_{\text{total}}}\right) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspor data log eksursi dari historian tiap akhir bulan. Hitung indeks kepatuhan per kategori (Critical vs Standard) dan bahas setiap pelanggaran berulang dalam rapat bulanan keandalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dalam 1 bulan (720 jam) tercatat 18 jam pelanggaran IOW Standard kadar klorida pada V-301, maka kepatuhan adalah $97{,}5\%$. Target fasilitas untuk Critical wajib $100\%$ dan Standard $\ge 95\%$. Latihan: tafsirkan mengapa kepatuhan 98% masih berbahaya jika 14 jam eksursinya terjadi terus-menerus pada pH ekstrem.</p>
  <h4>Batas Cakupan</h4>
  <p>Data sensor yang sedang dalam kalibrasi/perbaikan harus ditandai agar tidak merusak keabsahan statistik bulanan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi indikator kinerja leading yang masuk ke dashboard KPI audit pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung rata-rata indeks kepatuhan seluruh pabrik sehingga pelanggaran berat di satu unit kritis tertutupi oleh unit lain yang tenang.</p>
  <p><em>Sumber: API RP 584; API RP 970; API RP 580 Edisi 4 (2023).</em></p>
  </details>

  <details>
  <summary><h3>E. Siklus tinjauan dan penyesuaian IOW dinamis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 17.E mencakup siklus tinjauan dan penyesuaian iow dinamis dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga relevansi ambang batas IOW seiring perubahan umur aset, hasil inspeksi terbaru, maupun komposisi bahan baku.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan IOW wajib direvisi: pasca-insiden, pasca-hasil inspeksi menunjukkan laju korosi lebih cepat dari prediksi, pasca-penggantian material (upgrade), serta tinjauan berkala tahunan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periodic review; dynamic window; inspection feedback loop; approval authority.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk rapat tinjauan lintas fungsi (proses, operasi, korosi, inspeksi) minimal satu kali setahun. Dokumentasikan setiap penyesuaian angka batas IOW melalui prosedur MOC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 08-HC-1042 dilapisi TSA penuh dan E-405 direncanakan penggantian bundel tahan korosi, ambang sensitivitas pemantauan IOW pada kedua aset disesuaikan dengan batas ketahanan material baru. Latihan: identifikasi siapa yang berwenang melonggarkan batas IOW Critical.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperbolehkan operator lapangan menaikkan atau menurunkan ambang alarm IOW secara sementara tanpa izin MOC resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali sistem pemantauan waktu nyata ke penyesuaian strategi inspeksi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan ambang alarm tetap dikunci pada nilai usang setelah pabrik melakukan perubahan kapasitas besar-besaran.</p>
  <p><em>Sumber: API RP 584; API RP 970; API RP 580 Edisi 4 (2023).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kuantifikasi Risiko Portofolio dan Prioritas Sumber Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengangkat perspektif dari satu aset ke seluruh portofolio pabrik: mengagregasi risiko gabungan dari ketiga kasus, menghitung Value of Information (VoI) inspeksi, mengoptimalkan anggaran turnaround, serta memodelkan justifikasi penundaan inspeksi secara defensif.</p>

  <details>
  <summary><h3>A. Agregasi profil risiko portofolio dari Kasus 1, 2, dan 3</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 18.A mencakup agregasi profil risiko portofolio dari kasus 1, 2, dan 3 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peringkat prioritas terpadu seluruh aset kritis agar anggaran perbaikan terbatas tepat sasaran.</p>
  <h4>Poin bahasan</h4>
  <p>Normalisasi nilai risiko tahunan (USD/tahun) di seluruh peralatan statis: pipa berinsulasi (CUI), bejana tekan (retak lingkungan), dan penukar kalor (fouling + UDC); pemetaan kurva Pareto (80/20) risiko.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Portfolio risk $= \sum_{i=1}^{N} (P_{f,i} \cdot CoF_i)$; Pareto cumulative risk; risk ranking.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel seluruh aset dari nilai risiko finansial maupun keselamatan tertinggi ke terendah. Identifikasi 20% aset teratas yang menyumbang sekitar 80% total risiko pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika portofolio 3 aset menghasilkan estimasi risiko tahunan: V-301 sebelum perbaikan (USD 45.000/th), 08-HC-1042 (USD 9.918/th), dan E-405 termasuk penalti energi (USD 18.000/th), maka prioritas sumber daya perbaikan nomor satu jatuh ke V-301. Latihan: tambahkan bobot risiko keselamatan non-finansial pada peringkat akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi konsekuensi finansial bergantung pada asumsi harga komoditas dan margin produksi tahun berjalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar alokasi anggaran OPEX/CAPEX pada subbab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi rata anggaran pemeliharaan ke seluruh unit produksi secara merata tanpa memperhatikan perbedaan profil risiko tiap unit.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>B. Analisis Value of Information (VoI) untuk kegiatan inspeksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 18.B mencakup analisis value of information (voi) untuk kegiatan inspeksi dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan secara ekonomi kapan sebuah inspeksi tambahan layak dibayar karena mengurangi ketidakpastian keputusan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan biaya inspeksi ($C_{\text{insp}}$) terhadap penurunan ekspektasi risiko dan potensi penghematan biaya perbaikan salah sasaran berkat data akurat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$VoI = E[\text{Value with Info}] - E[\text{Value without Info}]$; layak jika $VoI > C_{\text{insp}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai ekspektasi biaya keputusan bila hanya mengandalkan tebakan (mengganti seluruh pipa padahal hanya 20% rusak) dibanding biaya setelah dilakukan skrining PEC/UT terarah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa skrining, mengganti seluruh 185 m pipa berinsulasi berbiaya USD 160.000. Dengan inspeksi PEC + UT terarah seharga USD 12.000, diketahui hanya 12 m pipa rusak parah (ganti USD 28.000). Penghematan bersih VoI adalah USD 120.000. Latihan: hitung VoI jika peluang ditemukannya korosi berat hanya 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan nilai tak berwujud seperti reputasi perusahaan dan kepercayaan regulator.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemilihan strategi inspeksi berjenjang Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap biaya inspeksi sebagai biaya murni (overhead) tanpa mengukur nilai penghematan perbaikan berlebih yang berhasil dicegah.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>C. Penyeimbangan anggaran OPEX dan CAPEX saat perencanaan turnaround</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 18.C mencakup penyeimbangan anggaran opex dan capex saat perencanaan turnaround dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan portofolio belanja perawatan rutin dan penggantian aset besar terhadap kendala jendela waktu shutdown.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan biaya pemeliharaan/inspeksi/pembersihan (OPEX) dari penggantian segmen/bundel material upgrade (CAPEX); teknik risk-based budget cutoff untuk menunda pekerjaan berisiko rendah secara terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OPEX vs CAPEX; turnaround scope freeze; risk-cost efficiency $= \frac{\Delta R}{\text{Cost}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan setiap paket pekerjaan turnaround berdasarkan rasio penurunan risiko per dolar yang dihabiskan. Kunci daftar ruang lingkup (scope freeze) minimal 6–9 bulan sebelum shutdown untuk meminimalkan scope creep.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang pelapis TSA pada 08-HC-1042 dan membeli bundel baru E-405 (CAPEX) menurunkan total biaya risiko 10 tahun jauh lebih besar dibanding memperpanjang pencucian berulang (OPEX). Latihan: tentukan proyek mana yang diprioritaskan jika anggaran tahunan dipotong 20%.</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur akuntansi depresiasi aset atau perpajakan lokal bukan fokus bahasan rekayasa ini.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke penentuan batas deferral yang aman pada subbab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pekerjaan perbaikan berisiko rendah hanya karena lebih mudah dikerjakan sambil menunda penggantian aset berisiko tinggi yang rumit.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>D. Pemodelan skenario dan justifikasi penundaan inspeksi (deferral)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 18.D mencakup pemodelan skenario dan justifikasi penundaan inspeksi (deferral) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun evaluasi risiko defensif bila kendala operasional memaksa penundaan inspeksi melewati jadwal awal.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran tambahan risiko ($\Delta R$) selama periode perpanjangan waktu tunda; penerapan kontrol kompensasi wajib (penurunan tekanan, peningkatan pemantauan on-stream, pengujian IOW ketat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deferral risk delta $\Delta R = R(t_{\text{new}}) - R(t_{\text{old}})$; compensating control; formal sign-off.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang $P_f$ menggunakan laju korosi konservatif pada tanggal tunda baru. Pastikan total risiko tidak pernah melewati garis risiko merah perusahaan. Wajibkan tanda tangan otoritas teknis independen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penundaan inspeksi pipa 08-HC-1042 selama 6 bulan hanya diizinkan jika disertai penambalan jaket sementara, pemeriksaan PEC bulanan tambahan, dan pemantauan tren suhu ketat untuk menekan kenaikan $P_f$. Latihan: susun daftar 4 alasan yang tidak sah untuk menunda inspeksi peralatan statis.</p>
  <h4>Batas Cakupan</h4>
  <p>Deferral internal tidak berlaku bagi inspeksi wajib statuter kecuali disetujui tertulis oleh regulator pemerintah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah kelemahan tata kelola yang sebelumnya memicu insiden Kasus 2 pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui perpanjangan jadwal inspeksi hanya dengan alasan keterbatasan anggaran tanpa menganalisis besaran kenaikan risiko kegagalan.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>E. Manajemen risiko rantai pasok suku cadang dan peralatan pengganti</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 18.E mencakup manajemen risiko rantai pasok suku cadang dan peralatan pengganti dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah tertundanya pekerjaan perbaikan kritis akibat keterlambatan pengadaan material baja khusus, gasket, atau bundel.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi suku cadang waktu tunggu panjang (long-lead items) seperti pipa paduan khusus, nosel tempa, serta bundel penukar kalor; penetapan stok penyangga (safety stock) berbasis tingkat kekritisan aset.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Long-lead item; critical spare; procurement lead time; vendor qualification.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan daftar aset berisiko tinggi dari matriks Pareto (18.A) dengan daftar suku cadang pada ERP. Pastikan ketersediaan stok atau perjanjian kontrak pasokan darurat dengan vendor terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemesanan bundel pengganti E-405 dan material nosel N-4 (SA-516 Gr 70 teruji impak) dijadwalkan 9 bulan sebelum turnaround agar terhindar dari keterlambatan jadwal pengoperasian kembali. Latihan: tentukan tiga item kecil murah namun sangat kritis yang sering menghambat penutupan turnaround.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi negosiasi harga kontrak pemasok global tidak dibahas dalam bab teknis ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan teknis turnaround pada subbab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan stok suku cadang gasket khusus kosong sampai hari pertama shutdown berlangsung.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>F. Pelaporan risiko eksekutif untuk pengambilan keputusan manajemen puncak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 18.F mencakup pelaporan risiko eksekutif untuk pengambilan keputusan manajemen puncak dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan analisis teknis rumit dari ratusan halaman inspeksi menjadi ringkasan visual satu halaman yang dapat diputuskan manajemen.</p>
  <h4>Poin bahasan</h4>
  <p>Bahasa bisnis manajemen: konversi metrik milimeter/tahun menjadi opsi keputusan, eksposur biaya downtime, target risiko keselamatan, dan kebutuhan sumber daya; visualisasi heatmap risiko kuartalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Executive risk brief; risk heatmap; decision request; option comparison.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi laporan eksekutif maksimal 1–2 halaman. Letakkan keputusan yang diminta di bagian paling atas, diikuti tiga opsi beserta biaya, risiko sisa, dan batas waktu persetujuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan untuk direksi menyoroti 3 aset utama: persetujuan CAPEX bundel E-405 (ROI 2,4 tahun dari efisiensi energi + hindaran downtime), pembaruan sistem IOW V-301, serta program kampanye CUI jalur prioritas. Latihan: ubah laporan teknis 3 paragraf tentang $R_f$ menjadi 2 kalimat keputusan bisnis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup laporan keuangan tahunan pemegang saham publik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan komunikasi puncak antara tim integritas dan audit tata kelola pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan tabel panjang berisi ratusan data ketebalan UT mentah langsung kepada manajemen puncak tanpa kesimpulan opsi keputusan.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 581 Edisi 4 (2025); ISO 55001.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Audit Tata Kelola, Kesiapan Regulasi, dan Budaya Pelaporan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji keberlanjutan program integritas pabrik melalui indikator kinerja utama (KPI) leading dan lagging, kesiapan audit sistem manajemen aset ISO 55001, manajemen kompetensi inspektur/insinyur, dan pembelajaran lintas unit.</p>

  <details>
  <summary><h3>A. Desain KPI leading dan lagging berbasis API RP 754</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 19.A mencakup desain kpi leading dan lagging berbasis api rp 754 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun papan indikator kinerja seimbang agar manajemen dapat mencegah insiden sebelum terjadi, bukan hanya menghitung kecelakaan.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator lagging (jumlah kebocoran Tier 1/2, unplanned downtime akibat peralatan statis); indikator leading (kepatuhan jadwal inspeksi tepat waktu, kepatuhan IOW Critical/Standard, ketepatan waktu penutupan CAPA dan MOC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Leading KPI; lagging KPI; API RP 754; on-time inspection %; overdue recommendation count.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang target numerik untuk masing-masing KPI (inspeksi tepat waktu $\ge 95\%$, CAPA risiko tinggi tepat waktu $100\%$, kepatuhan IOW Critical $100\%$). Tinjau tren bulanan, bukan hanya angka satu titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Walaupun pabrik mencatat 0 insiden Tier 1 selama 12 bulan terakhir, turunnya KPI leading kepatuhan IOW Standard dari 97% menjadi 86% wajib memicu intervensi manajemen dini. Latihan: usulkan satu KPI leading khusus untuk memantau efektivitas program CUI.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengaitkan KPI secara langsung ke skema bonus individu guna menghindari risiko manipulasi pelaporan insiden.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan indikator teknis dari Bab 1, Bab 11, dan Bab 17 ke dalam satu dashboard manajemen.</p>
  <h4>Kesalahan umum</h4>
  <p>Merasa aman hanya karena angka kecelakaan nihil (lagging = 0) sambil mengabaikan tumpukan rekomendasi inspeksi yang terlambat.</p>
  <p><em>Sumber: ISO 55001; API RP 754; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>B. Kesiapan audit sistem manajemen aset ISO 55001</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 19.B mencakup kesiapan audit sistem manajemen aset iso 55001 dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kesesuaian program integritas mekanis terhadap klausul utama ISO 55001 (khususnya siklus PDCA dan kepemimpinan).</p>
  <h4>Poin bahasan</h4>
  <p>Audit keselarasan tujuan aset (SAMP), bukti pemantauan kondisi peralatan, pengendalian dokumentasi, analisis ketidaksesuaian/insiden, serta tinjauan manajemen berkala.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ISO 55001; SAMP (Strategic Asset Management Plan); PDCA cycle; audit finding (major/minor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit internal simulasi (mock audit) setiap 6 bulan. Pilih sampel 3 peralatan (satu pipa CUI, satu bejana tekan, satu exchanger) dan telusuri jejak buktinya dari P&amp;ID hingga penutupan work order.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat uji telusur bejana V-301, auditor memeriksa apakah CCD mutakhir, apakah sertifikat PWHT perbaikan tersimpan, apakah data IOW aktif pada DCS, dan apakah jadwal inspeksi berikutnya masuk kalender CMMS. Latihan: buat daftar 5 dokumen wajib saat menghadapi audit ISO 55001.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit ini bukan pengganti sertifikasi resmi pihak ketiga yang dilakukan badan akreditasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keberlangsungan arsitektur dokumen Bab 16 dan perbaikan sistemik Bab 10–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun bukti dokumen secara tergesa-gesa hanya sepekan sebelum auditor eksternal datang alih-alih menjaganya mutakhir sepanjang tahun.</p>
  <p><em>Sumber: ISO 55001; API RP 754; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>C. Manajemen kompetensi inspektur dan insinyur integritas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 19.C mencakup manajemen kompetensi inspektur dan insinyur integritas dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap peran teknis kunci diisi personel yang memiliki sertifikasi aktif dan pengalaman lapangan memadai.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan kebutuhan sertifikasi API 510 (bejana tekan), API 570 (perpipaan), API 580 (RBI), dan kualifikasi NDT (UT/RT/ECT/IRIS); sistem resertifikasi berkala dan mentoring insinyur muda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Competency matrix; API ICP certification; recertification cycle (3 tahun); qualification gap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit daftar masa berlaku sertifikat seluruh tim dan kontraktor. Tetapkan kewajiban bahwa setiap evaluasi FFS maupun peninjauan deferral berisiko tinggi wajib diverifikasi oleh insinyur senior berkualifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum mengeksekusi kampanye CUI jalur 08-HC-1042, manajemen memastikan ketua tim memiliki sertifikasi API 570 aktif dan teknisi PEC memiliki rekam jejak jam terbang terverifikasi. Latihan: susun matriks kompetensi minimal untuk 4 peran inti tim integritas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kurikulum pelatihan atau tata cara pendaftaran ujian sertifikasi internasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan interpretasi data NDE atau FFS seperti diulas pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menugaskan inspektur baru tanpa pendampingan untuk memverifikasi ketebalan kritis pipa berisiko tinggi di bawah tekanan jadwal.</p>
  <p><em>Sumber: ISO 55001; API RP 754; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>D. Budaya pelaporan terbuka dan pembelajaran lintas unit</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 19.D mencakup budaya pelaporan terbuka dan pembelajaran lintas unit dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendorong pelaporan dini potensi bahaya (near-miss, rembesan minor, jaket rusak) tanpa ketakutan disalahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip Just Culture (membedakan kesalahan tak disengaja, perilaku berisiko, dan kelalaian disengaja); forum rutin berbagi lessons learned dari kasus pabrik sendiri maupun insiden industri global.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Just Culture; psychological safety; lessons learned bulletin; cross-unit sharing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri umpan balik balik (feedback loop) kepada pelapor temuan lapangan agar mereka melihat bahwa laporannya ditindaklanjuti menjadi perbaikan nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelajaran retak HAZ bejana V-301 disebarkan ke seluruh unit proses sejenis dalam format buletin 1 halaman disertai permintaan pengecekan serupa pada seluruh nosel air asam. Latihan: rancang satu cara praktis untuk menghargai operator yang melaporkan kerusakan jaket insulasi lebih awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian tidak menggantikan kebijakan hubungan industrial atau kode etik ketenagakerjaan perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keefektifan jangka panjang tindakan korektif Kasus 2 (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghukum operator yang melaporkan pelanggaran IOW sehingga insiden kecil mulai disembunyikan hingga berubah menjadi kebocoran besar.</p>
  <p><em>Sumber: ISO 55001; API RP 754; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

  <details>
  <summary><h3>E. Tinjauan manajemen tahunan dan perbaikan berkelanjutan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 19.E mencakup tinjauan manajemen tahunan dan perbaikan berkelanjutan dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan forum formal tahunan agar manajemen puncak mengevaluasi kecukupan sumber daya dan efektivitas program integritas.</p>
  <h4>Poin bahasan</h4>
  <p>Agenda tinjauan tahunan: tren KPI, status penutupan temuan audit/insiden, risiko portofolio tersisa, perubahan regulasi/standar terbaru (pembaruan edisi API RP 583/581), dan persetujuan rencana tahun depan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Management review; regulatory tracking; continuous improvement; resource allocation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan ringkasan perbandingan tahun-ke-tahun (YoY) untuk menunjukkan kemajuan pengurangan risiko dan penutupan tunggakan kerja. Tetapkan komitmen tertulis anggaran tahun berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tinjauan akhir tahun 2026, pembaruan standar API RP 583 Edisi 3 (2026) dan API RP 581 Edisi 4 (2025) diadopsi resmi ke dalam prosedur internal pabrik mulai kuartal I tahun depan. Latihan: sebutkan 3 keputusan konkret yang wajib dihasilkan dalam rapat tinjauan manajemen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penetapan target produksi komersial atau penjualan tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh lapisan tata kelola ke sintesis peta jalan akhir pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan rapat tinjauan manajemen sekadar acara presentasi satu arah tanpa mencatat keputusan sumber daya maupun tenggat tindak lanjut.</p>
  <p><em>Sumber: ISO 55001; API RP 754; API 510 Edisi 11; API 570 Edisi 5 (2024).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis Keputusan Terpadu dan Peta Jalan Penerapan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menyatukan ketiga studi kasus menjadi satu kerangka keputusan terpadu end-to-end (dari deteksi/insiden hingga penutupan terukur), menyajikan desain dasbor keputusan integritas, meninjau arah digitalisasi dan digital twin, serta menguraikan batas penerapan praktis buku ini.</p>

  <details>
  <summary><h3>A. Rekapitulasi end-to-end ketiga studi kasus (insiden ke keputusan)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 20.A mencakup rekapitulasi end-to-end ketiga studi kasus (insiden ke keputusan) dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menarik benang merah metodologis yang menyatukan penanganan CUI perpipaan, kebocoran bejana tekan, dan fouling penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan pemicu awal (skrining NDE, LOC darurat, penurunan unjuk kerja termal), metode evaluasi teknis (RBI/FFS, RCA/API 585, model fouling/RFT-IRIS), serta keputusan akhir masing-masing kasus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Case synthesis; decision arc; risk closure; integrated integrity loop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sandingkan metrik kunci dari ketiga kasus dalam satu tabel matriks terpadu agar pembaca dapat melihat kesamaan pola alur data, analisis, keputusan, dan verifikasi penutupan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus 1 (08-HC-1042): $RL_{ST} = 1{,}72$ tahun, ganti segmen + TSA. Kasus 2 (V-301): retak HAZ 285 HV, PWHT + IOW pH/Cl baru. Kasus 3 (E-405): $R_f = 0{,}001059\text{ m}^2\cdot\text{K/W}$, plugging 7,62%, HPWJ + rencanakan bundel baru. Latihan: jelaskan pelajaran bersama terpenting yang muncul pada ketiga kasus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambah studi kasus baru di luar cakupan yang sudah teruji pada Bab 2–15.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh rangkaian materi teknis Bab 2 hingga Bab 19 dalam satu tinjauan kohesif.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan setiap jenis peralatan seolah memerlukan sistem manajemen yang terpisah sepenuhnya padahal tulang punggung data dan risikonya identik.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>B. Matriks integrasi RBI–IOW–FFS–RCA dalam operasi harian</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 20.B mencakup matriks integrasi rbi–iow–ffs–rca dalam operasi harian dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan hubungan dua arah antara empat pilar teknis utama integritas pabrik proses.</p>
  <h4>Poin bahasan</h4>
  <p>RCA (reaktif, mencari penyebab kegagalan) memberi umpan balik ke IOW (pencegahan waktu nyata) dan CCD; IOW dan inspeksi lapangan memberi masukan laju kerusakan ke RBI (perencanaan risiko proaktif); FFS (penilaian kelayakan lokal) menentukan kelayakan operasi saat ditemukan cacat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RBI–IOW–FFS–RCA loop; proactive vs reactive integration; continuous feedback.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri satu perubahan operasional nyata melintasi keempat pilar untuk membuktikan tidak ada celah komunikasi antar-departemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika inspeksi menemukan CUI lebih cepat (Kasus 1), RBI diperbarui, IOW suhu/kelembapan dipantau, FFS menentukan kelayakan sementara, dan bila kelak bocor, RCA API 585 mengaudit mengapa penghalang sebelumnya gagal. Latihan: petakan posisi tim pemeliharaan dan insinyur proses pada tiap pilar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan satu merek perangkat lunak terpadu tunggal; integrasi dapat dimulai dengan tata kelola data disiplin.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan visi arsitektur data Bab 1 dan dokumen terpadu Bab 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan proyek RBI, IOW, dan RCA oleh tiga konsultan berbeda yang tidak pernah saling berbagi hasil maupun memperbarui data bersama.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>C. Desain dashboard keputusan manajemen integritas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 20.C mencakup desain dashboard keputusan manajemen integritas dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tampilan visual ringkas yang mengawinkan metrik risiko peralatan, kepatuhan IOW, dan status rekomendasi kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Lima panel inti dashboard: (1) Peta panas risiko 5×5 dan daftar 10 aset teratas, (2) Kepatuhan IOW Critical/Standard, (3) Status jadwal inspeksi dan tunggakan CAPA, (4) Tren efisiensi energi exchanger ($U$ dan $R_f$), (5) Indikator API RP 754 Tier 1–4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrity dashboard; drill-down capability; RAG status (Red/Amber/Green); refresh cadence.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan frekuensi pembaruan tiap panel (IOW dan unjuk kerja exchanger harian; kepatuhan inspeksi bulanan; matriks risiko RBI kuartalan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Status merah pada V-301 langsung muncul pada panel atas saat terdapat pelanggaran IOW kritis >1 jam, memungkinkan manajer operasi mengeklik langsung ke tren pH dan panduan respons terkait. Latihan: rancang kriteria ambang warna Merah, Kuning, dan Hijau untuk metrik tunggakan rekomendasi inspeksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kode pemrograman HTML/BI dashboard maupun desain UI grafis tingkat produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Memfasilitasi keputusan eksekutif yang dibahas pada Bab 18 dan tinjauan manajemen Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memenuhi layar dashboard dengan puluhan grafik rumit tanpa kejelasan metrik mana yang memerlukan tindakan hari ini.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>D. Peta jalan penerapan bertahap 12–24 bulan bagi pabrik proses</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 20.D mencakup peta jalan penerapan bertahap 12–24 bulan bagi pabrik proses dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan panduan praktis implementasi program integritas bagi fasilitas yang masih berjalan dengan metode inspeksi reaktif.</p>
  <h4>Poin bahasan</h4>
  <p>Fase 1 (Bulan 1–6): pembersihan register aset, identifikasi aset kritis, penataan dasar P&amp;ID/CML dan program CUI awal. Fase 2 (Bulan 7–12): penyusunan CCD/IOW kritis dan penerapan RBI dasar pada unit risiko tertinggi. Fase 3 (Bulan 13–24): integrasi IDMS–CMMS, audit ISO 55001, serta optimasi siklus turnaround.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Implementation roadmap; quick wins; phased rollout; change management.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari satu unit percontohan (pilot unit) dengan risiko tertinggi atau sering mengalami downtime. Ukur keberhasilan awal sebelum memperluas cakupan ke seluruh kompleks pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan bertahap memungkinkan tim mengklaim quick win dari penurunan penalti energi pembersihan exchanger dan pencegahan kebocoran CUI sebelum berinvestasi besar pada digitalisasi penuh. Latihan: susun daftar 3 hambatan budaya terbesar pada Fase 1 beserta cara mengatasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Durasi 12–24 bulan bersifat indikatif untuk pabrik menengah dan dapat memanjang untuk kompleks kilang terintegrasi sangat besar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah teori dari Bab 1–19 menjadi rencana kerja operasional yang dapat langsung dijalankan pembaca.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengimplementasikan RBI kuantitatif penuh dan digitalisasi sekaligus di seluruh pabrik pada bulan pertama ketika data dasar CML masih kacau.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>E. Transisi menuju pemeliharaan prediktif dan digital twin aset statis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 20.E mencakup transisi menuju pemeliharaan prediktif dan digital twin aset statis dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau secara realistis peluang dan batasan penerapan sensor IIoT nirkabel, analitik prediktif fouling, dan digital twin.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor ketebalan UT nirkabel permanen (fixed UT) pada titik korosi kritis; model machine learning untuk memprediksi laju fouling penukar kalor dari data proses; syarat kualitas data historis sebelum adopsi AI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Digital twin; permanently installed UT sensor; predictive fouling model; IIoT; data maturity.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kematangan data pabrik terlebih dahulu (Level 1 Kertas hingga Level 5 Prediktif). Pastikan biaya pemasangan sensor permanen sebanding dengan pengurangan biaya perancah/inspeksi manual berulang (prinsip VoI Bab 18).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan 8 sensor UT nirkabel pada titik kritis jalur 08-HC-1042 yang tinggi tanpa perancah memberikan data laju korosi harian secara langsung ke model RBI dinamis. Latihan: sebutkan satu risiko bila model prediktif AI dilatih dengan data historis DCS yang mengandung banyak sensor belum terkalibrasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur cloud computing atau algoritma pembelajaran mendalam secara matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan praktik standar API hari ini menuju arah perkembangan industri proses masa depan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli platform digital twin mahal ketika data dasar gambar isometrik dan catatan tebal awal pipa masih tidak lengkap.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021); ISO 55001.</em></p>
  </details>

  <details>
  <summary><h3>F. Keterbatasan metodologi, catatan regulasi, dan arah pengembangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab 20.F mencakup keterbatasan metodologi, catatan regulasi, dan arah pengembangan dengan keluaran terukur untuk mendukung alur keputusan integritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan secara transparan batas keabsahan pendekatan studi kasus buku ini serta arah pengembangan edisi lanjutan.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat ilustratif angka perhitungan untuk pembelajaran dibandingkan data operasi nyata berlisensi; variasi regulasi keselamatan tekanan nasional antar-negara; perlunya verifikasi insinyur berwenang untuk setiap keputusan fisik di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Regulatory disclaimer; engineering judgment; standard updates; future editions.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan buku ini sebagai cetak biru metodologi keputusan dan pelatihan tim. Selalu periksa versi standar terkini (API, ASME, TEMA, ISO) dan peraturan perundangan lokal sebelum mengeksekusi perbaikan berisiko tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga kasus menggunakan kombinasi angka verifikasi rekayasa ilustratif dan acuan edisi standar aktif hingga 2026 (API RP 583 Edisi 3, API RP 581 Edisi 4, API 570 Edisi 5, API 579-1 Edisi 2021). Latihan: buat daftar 3 standar di lingkungan industri lokal Anda yang wajib disandingkan dengan standar API/ASME.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan jasa konsultasi rekayasa berizin, inspektur statuter pemerintah, atau dokumen kontrak berlisensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan struktur Blueprint Buku 48 secara lengkap dan dapat diaudit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan contoh angka ilustratif buku langsung ke peralatan bertekanan nyata di lapangan tanpa menghitung ulang menggunakan parameter desain spesifik aset.</p>
  <p><em>Sumber: API RP 580 Edisi 4 (2023); API RP 583 Edisi 3 (2026); API 579-1/ASME FFS-1 (2021); ISO 55001.</em></p>
  </details>

</details>

<h2>Daftar Pustaka Kunci</h2>
<ul>
  <li>American Petroleum Institute (API) &amp; ASME. (2021). <em>API 579-1/ASME FFS-1: Fitness-For-Service</em> (Edisi Desember 2021, ISBN 978-0-7918-7449-3). Bagian 4 (General Metal Loss), Bagian 5 (Local Metal Loss), dan Bagian 6 (Pitting). https://www.asme.org/getmedia/5726e673-eb65-456e-913d-3d0dce0359ff/asme-ffs-1_2021_toc.pdf</li>
  <li>American Petroleum Institute (API). (2026). <em>API Recommended Practice 583: Corrosion Under Insulation and Fireproofing</em> (Edisi ke-3, April 2026; menggantikan edisi 2021). https://www.intertekinform.com/en-au/standards/api-rp-583-2026-98118_saig_api_api_4011160/</li>
  <li>American Petroleum Institute (API). (2025). <em>API Recommended Practice 581: Risk-Based Inspection Methodology</em> (Edisi ke-4, Januari 2025; menggantikan edisi 2016 + Add. 1/2). https://www.intertekinform.com/en-au/standards/api-rp-581-2025-97015_saig_api_api_3519736/</li>
  <li>American Petroleum Institute (API). (2023). <em>API Recommended Practice 580: Elements of a Risk-Based Inspection Program</em> (Edisi ke-4, 2023). https://www.api.org/products-and-services/individual-certification-programs/certifications/api580</li>
  <li>American Petroleum Institute (API). (2024). <em>API Standard 570: Piping Inspection Code — In-service Inspection, Rating, Repair, and Alteration of Piping Systems</em> (Edisi ke-5, Februari 2024). https://www.api.org/products-and-services/standards/important-standards-announcements/std570</li>
  <li>American Petroleum Institute (API). (2022). <em>API 510: Pressure Vessel Inspection Code — In-service Inspection, Rating, Repair and Alteration</em> (Edisi ke-11). https://www.api.org/products-and-services/standards/important-standards-announcements/tradeannouncement-api510</li>
  <li>American Petroleum Institute (API). (2020). <em>ANSI/API Recommended Practice 571: Damage Mechanisms Affecting Fixed Equipment in the Refining Industry</em> (Edisi ke-3, Maret 2020). https://inspectioneering.com/news/2020-04-01/9137/api-publishes-new-edition-of-rp-571---damage-mechanisms-affecting-fixed-equipmen</li>
  <li>American Petroleum Institute (API). <em>API Recommended Practice 584: Integrity Operating Windows</em>, <em>API Recommended Practice 585: Pressure Equipment Integrity Incident Investigation</em>, dan <em>API Recommended Practice 970: Corrosion Control Documents</em> (dirujuk dalam API RP 571 Edisi ke-3, 2020).</li>
  <li>American Petroleum Institute (API). <em>API Recommended Practice 754: Process Safety Performance Indicators for the Refining and Petrochemical Industries</em> dan <em>API Recommended Practice 578: Material Verification Program for New and Existing Alloy Piping Systems</em>.</li>
  <li>Tubular Exchanger Manufacturers Association (TEMA). <em>Standards of the Tubular Exchanger Manufacturers Association</em> (Metric Data Sheet &amp; Fouling Resistance Reference). https://support.tema.org/images/TEMA_MetricDataSheet.pdf</li>
  <li>International Organization for Standardization (ISO). <em>ISO 55001: Asset Management — Management Systems — Requirements</em> dan <em>ASME B31.3: Process Piping</em> serta <em>ASME Boiler and Pressure Vessel Code, Section VIII Division 1 &amp; Section IX</em>.</li>
</ul>

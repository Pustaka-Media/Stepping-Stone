<h1>Blueprint Buku 23 — Preventive Maintenance yang Tepat: Tugas dan Interval</h1>

<p><strong>Bidang:</strong> 02 — Teknik Mesin<br>
<strong>Cabang:</strong> Rekayasa Terapan dan Keandalan<br>
<strong>Rumpun:</strong> Manajemen Perawatan dan RCM<br>
<strong>Nomor / Berkas:</strong> Buku 23 — <code>Blueprint Buku 23.md</code><br>
<strong>Judul:</strong> Preventive Maintenance yang Tepat: Tugas dan Interval<br>
<strong>Target Pembaca:</strong> Perencana perawatan (<em>maintenance planner</em>), penjadwal, supervisor bengkel, insinyur keandalan, dan manajer pemeliharaan pabrik manufaktur maupun utilitas.<br>
<strong>Prasyarat:</strong> Pemahaman dasar fungsi peralatan mekanik dan klasifikasi strategi perawatan tingkat pengantar (RCM pada Buku 22).</p>

<p><strong>Tujuan Buku:</strong> Menyajikan kerangka kerja operasional untuk merancang, mengoptimalkan, mengonsolidasikan, menjadwalkan, dan mengaudit program <em>Preventive Maintenance</em> (PM) berbasis waktu dan meter—mulai dari arsitektur <em>PM task library</em>, pemanfaatan manual OEM, optimasi interval dengan data keandalan Weibull (<em>block</em> dan <em>age replacement</em>), konsolidasi tugas dalam jendela <em>outage</em>, perataan beban kerja tahunan 52 minggu, kitting suku cadang terkait PM, hingga rasionalisasi tugas melalui PMO.</p>

<p><strong>Batas Cakupan:</strong> PM terstruktur: PM task library, penentuan interval (time-based, meter-based); optimasi interval dengan data keandalan; konsolidasi tugas dalam satu outage; penjadwalan tahunan; manajemen suku cadang terkait PM. Pemilihan tugas dan konsekuensinya ada di Buku 22 (Rekayasa Terapan dan Keandalan); pemantauan berbasis kondisi ada di Buku 27 (Rekayasa Terapan dan Keandalan); di sini interval PM berbasis waktu dan meter. TIDAK membahas RCM dan pemilihan strategi tugas (milik Buku 22 (Rekayasa Terapan dan Keandalan)), tidak membahas condition-based monitoring (milik Buku 27 (Rekayasa Terapan dan Keandalan)), dan tidak membahas supply chain dan gudang suku cadang penuh (di luar cakupan seri ini).</p>

<h2>Daftar Bab Buku 23</h2>
<ol>
<li>Bab 1: Landasan Preventive Maintenance dalam Taksonomi Perawatan</li>
<li>Bab 2: Arsitektur PM Task Library yang Terstandar</li>
<li>Bab 3: Pemanfaatan Manual OEM dan Penyesuaian Konteks Operasi</li>
<li>Bab 4: Pemicu Tugas PM: Waktu, Jam Operasi, Siklus, dan Hibrida</li>
<li>Bab 5: Metode Penentuan Interval Awal Berbasis Teknik dan Risiko</li>
<li>Bab 6: Optimasi Interval dengan Data Keandalan Dasar</li>
<li>Bab 7: Model Block Replacement dan Penggantian Berkelompok</li>
<li>Bab 8: Model Age Replacement dan Optimasi Berbasis Umur Individu</li>
<li>Bab 9: Optimasi Inspeksi dan Strategi Delay-Time</li>
<li>Bab 10: Konsolidasi Tugas PM dalam Satu Jendela Penghentian (Outage)</li>
<li>Bab 11: Penjadwalan PM Tahunan dan Perataan Beban Kerja (Leveling)</li>
<li>Bab 12: Eksekusi Harian, Kepatuhan Jadwal, dan Penanganan PM Terlambat</li>
<li>Bab 13: Manajemen Suku Cadang Terkait PM dan Kitting</li>
<li>Bab 14: Perhitungan Sumber Daya, Keahlian, dan Peralatan Kerja PM</li>
<li>Bab 15: Preventive Maintenance Optimization (PMO) di Pabrik Berjalan</li>
<li>Bab 16: Monitoring Kepatuhan, Kualitas Eksekusi, dan Audit PM</li>
<li>Bab 17: Studi Kasus Terapan Lintas Industri</li>
<li>Bab 18: Peta Jalan Implementasi dan Tata Kelola Berkelanjutan</li>
</ol>

<details>
<summary><h2>Bab 1: Landasan Preventive Maintenance dalam Taksonomi Perawatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan perawatan preventif terstruktur berbasis waktu dan meter dalam kerangka istilah standar EN 13306 dan batasannya terhadap strategi lain.</p>
  <details>
  <summary><h3>A. Posisi PM Predetermined Menurut EN 13306</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perawatan terjadwal (predetermined) dari berbasis kondisi dan korektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan setiap aktivitas perawatan pabrik sesuai taksonomi EN 13306 tanpa mencampuradukkan pemicu meter dan kondisi.</p>
  <h4>Poin bahasan</h4><p>Definisi predetermined maintenance, condition-based maintenance, corrective immediate, dan corrective deferred; tiga pertanyaan klasifikasi tugas; keputusan eksplisit run-to-failure.</p>
  <h4>Definisi &amp; notasi</h4><p>PM = perawatan preventif; $T_p$ = interval terjadwal (jam atau hari); mode predetermined berarti aksi dilakukan tetap pada interval meski kondisi fisik belum diukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi: (1) apakah dilakukan sebelum kegagalan fungsional; (2) apakah aksi dieksekusi otomatis pada interval tetap; (3) jika menunggu batas ukur maka masuk kategori condition-based.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian oli kompresor setiap 4.000 jam operasi tergolong predetermined (bukan condition-based). Latihan: klasifikasikan 8 tugas bengkel utilitas (ganti filter, uji getaran mingguan, las bocor darurat).</p>
  <h4>Batas Cakupan</h4><p>Hanya taksonomi dan posisi konseptual PM predetermined; pemilihan strategi RCM dijelaskan di Buku 22 dan teknik pemantauan kondisi di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 2 tentang pustaka tugas PM serta dasar Bab 5 mengenai pemilihan pemicu interval. Sumber: [S1] EN 13306; [S2] FreeMaint Academy (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggunaan hour meter otomatis menjadikan suatu tugas sebagai condition-based maintenance.</p>
  </details>

  <details>
  <summary><h3>B. Siklus Hidup Degradasi dan Asumsi Wear-Out</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan tugas berbasis interval benar-benar menurunkan risiko kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah mode kegagalan memenuhi syarat keausan ($\beta > 1$) sebelum menerapkan penggantian preventif tetap.</p>
  <h4>Poin bahasan</h4><p>Hubungan laju kegagalan $h(t)$ terhadap umur komponen; parameter bentuk Weibull $\beta$ dan umur karakteristik $\eta$; kurva bathtub versus pola kegagalan acak Nowlan-Heap.</p>
  <h4>Definisi &amp; notasi</h4><p>$h(t)$: laju kegagalan sesaat (kegagalan/jam); $\beta$: parameter bentuk Weibull (tak berdimensi, $\beta>1$ menandakan keausan); $\eta$: umur karakteristik (jam atau hari, titik 63,2% gagal); $C_p, C_f$: biaya preventif dan biaya gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk distribusi Weibull dua parameter: $h(t)=(\beta/\eta)(t/\eta)^{\beta-1}$. Syarat efektif penggantian berbasis waktu adalah $\beta > 1$ dan biaya kegagalan $C_f > C_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan rol kelelahan dengan $\beta=2{,}4$ layak dievaluasi interval PM-nya, sedangkan modul elektronik dengan $\beta\approx 1{,}0$ tidak membaik oleh ganti berkala. Latihan: tafsirkan tiga profil $\beta=0{,}7; 1{,}0; 2{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan regresi Weibull dari data sensor mentah atau analisis RCM lengkap (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1A dengan optimasi umur pada Bab 6 dan Bab 7. Sumber: [S3] MetricGate (2026); [S4] Abernethy (2006) via SigmaXL.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan penggantian komponen elektronik secara tahunan padahal laju kegagalannya konstan atau acak.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan Kritikalitas Aset dengan Intensitas PM</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan prioritas alokasi jam orang PM menurut tingkat kekritisan peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kelas aset A/B/C ke tingkat cakupan dan toleransi keterlambatan PM.</p>
  <h4>Poin bahasan</h4><p>Skor dampak keselamatan, lingkungan, produksi, dan biaya perbaikan; alokasi porsi tugas terjadwal pada aset kritis; target kepatuhan berbeda antara aset A dan C.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas A (kritis tinggi, target kepatuhan PM $\ge 95\%$); kelas B (menengah, target $\ge 90\%$); kelas C (rendah, evaluasi run-to-failure terkelola).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeringkatan: (1) inventarisasi aset; (2) beri bobot risiko K3 dan henti lini; (3) urutkan Pareto downtime; (4) kunci standar cakupan PM per kelas aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 120 pompa proses, 14 unit kelas A menyerap 62% nilai risiko downtime. Latihan: susun matriks prioritas untuk 6 mesin lini pengemasan beserta justifikasi kelas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sistem FMEA detail maupun arsitektur hierarki CMMS penuh (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengelompokan prioritas pada pustaka tugas Bab 2 dan jadwal tahunan Bab 11. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026); [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Memberikan frekuensi PM dan batas toleransi seragam untuk semua mesin tanpa mempertimbangkan dampak kegagalan.</p>
  </details>

  <details>
  <summary><h3>D. Batas Antara PM, PdM, dan Run-to-Failure</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas operasional agar portofolio tugas tidak menumpuk di PM berbasis waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilah tugas mana yang dipertahankan sebagai PM terjadwal dan mana yang dialihkan ke run-to-failure terdokumentasi.</p>
  <h4>Poin bahasan</h4><p>Kriteria keputusan run-to-failure terencana (kegagalan terlihat, aman, biaya perbaikan rendah); risiko over-maintenance dan infant mortality akibat pembongkaran terlalu sering.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Run-to-failure</em> (RTF) terencana: keputusan resmi membiarkan komponen non-kritis beroperasi hingga gagal karena aman dan ekonomis; <em>over-maintenance</em>: pembongkaran berlebih yang memicu <em>infant mortality</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan: (1) periksa konsekuensi K3; (2) bandingkan $C_p$ terhadap $C_f$ termasuk downtime; (3) jika aman dan $C_f$ rendah, dokumentasikan RTF bertanggal dan berpersetujuan manajer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu indikator kabin operator yang tidak mengganggu fungsi mesin diberi status RTF resmi dengan stok cadangan siap pakai. Latihan: evaluasi 5 tugas PM berbiaya tinggi yang belum pernah menemukan cacat.</p>
  <h4>Batas Cakupan</h4><p>Teknik diagnosis vibrasi, termografi, dan analisis oli di luar buku ini (Buku 27).</p>
  <h4>Keterkaitan</h4><p>Mengacu langsung pada hasil pemilihan tugas Buku 22 dan menuntun pemangkasan tugas di Bab 15. Sumber: [S2] FreeMaint Academy (2026); [S1] EN 13306.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tugas RTF tanpa catatan resmi sehingga terlihat sebagai celah perencanaan di audit.</p>
  </details>

  <details>
  <summary><h3>E. Sasaran Kuantitatif Program PM yang Sehat</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tolok ukur kinerja yang dapat diverifikasi untuk memantau efektivitas program PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan indikator leading dan lagging untuk menilai apakah jadwal PM benar-benar menekan kegagalan.</p>
  <h4>Poin bahasan</h4><p>PM compliance rate (aturan jendela $\pm 10\%$ interval); planned maintenance percentage (PMP); rasio emergency work order; kaitan dengan penurunan unplanned downtime.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PM Compliance</em> (%): rasio PM selesai dalam jendela $\pm 10\%$ interval terhadap total terjadwal; <em>PMP</em> (%): persentase jam kerja terencana dari total jam pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{PM Compliance} = (\text{PM selesai tepat waktu}/\text{PM terjadwal})\times 100\%$; $\text{PMP}=(\text{jam terencana}/\text{total jam perawatan})\times 100\%$. Tolok ukur SMRP: PM compliance $\ge 90\%$ (aset A $\ge 95\%$), PMP $\ge 85\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PM bulanan 30 hari wajib rampung dalam jendela $\pm 3$ hari; jika 18 dari 22 tugas selesai tepat jendela, kepatuhan hanya 81,8% (risiko efektivitas). Latihan: hitung jendela $\pm 10\%$ untuk interval kuartalan dan tahunan.</p>
  <h4>Batas Cakupan</h4><p>Definisi operasional lengkap MTBF, MTTR, OEE, dan dashboard eksekutif dibahas terpisah di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan menjadi pengait ke evaluasi kepatuhan Bab 16. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Menghitung kepatuhan PM tanpa batas toleransi jendela sehingga tugas terlambat 2 minggu tetap tercatat patuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Arsitektur PM Task Library yang Terstandar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang struktur pustaka tugas PM yang konsisten, bebas duplikasi, dan siap diunggah ke sistem manajemen perawatan.</p>
  <details>
  <summary><h3>A. Anatomi Sebuah Tugas PM yang Dapat Dieksekusi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan komponen wajib agar instruksi kerja PM tidak multitafsir di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun satu template tugas PM yang memuat kata kerja aksi, standar terima, estimasi jam, perkakas, dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Judul tugas, kode unik, asset class, trade/keahlian, status mesin (online/offline), estimasi durasi, perkakas khusus, LOTO/izin kerja, kriteria lulus/gagal, dan catatan temuan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Task template</em>: spesifikasi kerja baku berkode <code>PM-[KELAS]-[DISIPLIN]-[FREK]-[URUT]</code>; <em>trade</em>: kualifikasi keahlian (MEC/ELE/INS); kriteria terima: nilai kuantitatif batas lulus/gagal (misal torsi dalam $\text{N}\cdot\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format kode tugas: <code>PM-[KELAS]-[DISIPLIN]-[FREK]-[URUT]</code>, misal <code>PM-PMP-MEC-03M-004</code>. Setiap langkah memakai kata kerja terukur (ukur, kencangkan ke torsi $X\text{ N}\cdot\text{m}$, bukan periksa seperlunya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: job plan <code>PM-PMP-MEC-03M-004</code> mencantumkan langkah terukur 'kencangkan 8 baut flensa pompa ke torsi $65\text{ N}\cdot\text{m}$ secara menyilang dan ukur getaran aksial $<2{,}8\text{ mm/s}$'. Prosedur penulisan: mulai dari mode kegagalan sasaran, pisahkan langkah persiapan/LOTO, langkah inti terurut, titik ukur kuantitatif, hingga restorasi dan uji fungsi. Latihan: revisi checklist 'cek kopling' menjadi 6 langkah terukur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi data induk atau workflow work order di CMMS (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Dasar penyusunan standar prosedur pada Bab 3 dan paket tugas pada Bab 4. Sumber: [S6] Fluke (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Memakai instruksi kabur seperti 'periksa baut dan bersihkan bila kotor' tanpa nilai torsi atau batas terima.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi Jenis Tugas: Servis, Inspeksi, Restorasi, dan Ganti</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan keluarga tugas PM berdasarkan tujuan teknis dan dampaknya terhadap komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan pustaka tugas ke dalam kategori servis ringan, inspeksi visual/sensorik, restorasi terjadwal, dan penggantian terjadwal.</p>
  <h4>Poin bahasan</h4><p>Servicing (pelumasan, pembersihan, pengencangan); inspeksi terjadwal; scheduled restoration (overhaul); scheduled discard (ganti komponen habis pakai); failure-finding test (FFT) untuk perangkat proteksi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Servicing</em>: pemeliharaan ringan rutin (pelumasan/bersih); <em>scheduled restoration</em>: pemulihan kondisi (overhaul); <em>scheduled discard</em>: penggantian unit baru; <em>failure-finding test</em> (FFT): uji fungsi perangkat proteksi tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemisahan: tugas FFT dihitung dari ketersediaan proteksi yang ditargetkan; tugas discard mengganti unit baru; tugas restoration memulihkan kondisi awal. Setiap tugas hanya memiliki satu kategori utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti seal mekanis pompa setiap 12.000 jam adalah scheduled discard, sementara menguji trip switch tekanan tinggi setiap 6 bulan adalah failure-finding. Latihan: kelompokkan 10 aktivitas mesin kompresor.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan tugas berbasis pohon keputusan RCM tetap berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 2A dengan pengelompokan jam orang dan kebutuhan suku cadang di Bab 13. Sumber: [S1] EN 13306; [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan inspeksi ringan dan overhaul tahunan ke dalam satu job plan sehingga estimasi durasi membengkak.</p>
  </details>

  <details>
  <summary><h3>C. Standardisasi Daftar Tugas per Kelas Aset (Generic Template)</h3></summary>
  <p><strong>Catatan:</strong> Membangun pustaka referensi lintas unit serupa agar tidak menyusun instruksi dari nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat master template PM untuk satu keluarga peralatan (misal pompa sentrifugal) dengan parameter lokal yang dapat disesuaikan.</p>
  <h4>Poin bahasan</h4><p>Konsep generic vs site-specific task list; variabel lokal (jenis pelumas, tekanan kerja, suhu lingkungan, torsi baut); pengendalian versi template dan riwayat revisi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Generic template</em>: daftar tugas dasar seragam per kelas peralatan; <em>site-specific parameter</em>: variabel lokal (suhu, beban, korosivitas fluida, torsi baut) yang disesuaikan per tag unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio adaptasi: 80% isi template generik seragam per kelas aset, 20% parameter spesifik lokasi (suhu, beban, korosivitas fluida) yang diverifikasi sebelum diaktifkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: template generik pompa sentrifugal menetapkan pelumasan dasar 4.000 jam, sementara unit pompa air panas ($85^\circ\text{C}$) disesuaikan menjadi 2.500 jam dengan oli sintetis ISO VG 68. Prosedur penerapan: (1) buat master class template; (2) petakan ke tag unit; (3) sesuaikan kapasitas dan lingkungan; (4) beri tanda tangan tinjauan insinyur keandalan. Latihan: adaptasi template kipas industri ke dua kondisi debu berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas taksonomi ISO 14224 sembilan tingkat secara rinci (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Mempercepat pembangunan pustaka Bab 2D dan mengurangi duplikasi saat konsolidasi outage Bab 10. Sumber: [S6] Fluke (2026); [S1] EN 13306.</p>
  <h4>Kesalahan umum</h4><p>Menyalin template OEM ke semua unit identik tanpa menyesuaikan jam operasi atau tingkat beban.</p>
  </details>

  <details>
  <summary><h3>D. Menghubungkan Tugas PM dengan Mode Kegagalan Sasaran</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada tugas PM yatim yang tidak mencegah mode kegagalan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit keterlacakan satu-ke-satu atau banyak-ke-satu antara tugas PM dan mode kegagalan spesifik.</p>
  <h4>Poin bahasan</h4><p>Traceability matrix (kode tugas → mode kegagalan → mekanisme degradasi → efek operasional); identifikasi tugas tanpa dasar teknis (ghost PM); eliminasi redundansi antar-disiplin.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Traceability matrix</em>: tabel pemetaan relasional ID tugas terhadap komponen, mode kegagalan, dan mekanisme degradasi; <em>ghost PM</em>: tugas aktif yang tidak mencegah mode kegagalan nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kolom matriks minimum: <code>ID Tugas | Komponen | Mode Kegagalan | Mekanisme | Interval Saat Ini | Status Validasi</code>. Tugas tanpa mode kegagalan teridentifikasi ditandai untuk evaluasi penghapusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kode tugas <code>PM-CMP-MEC-01M-002</code> (bersihkan sirip pendingin kompresor) ditautkan ke mode kegagalan 'overheat tahap 2' akibat mekanisme penumpukan debu. Latihan: audit 5 tugas rutin di bengkel dan identifikasi tugas mana yang tidak punya mekanisme jelas.</p>
  <h4>Batas Cakupan</h4><p>Analisis FMEA/RPN lengkap dibahas pada rumpun Analisis Kegagalan Mesin dan FMEA (Buku 12–14).</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama sesi PMO pada Bab 15 dan pengkajian interval Bab 5. Sumber: [S8] Jurnal Rekayasa Industri UWM (2021); [S2] FreeMaint Academy (2026).</p>
  <h4>Kesalahan umum</h4><p>Menambah tugas PM baru setiap kali terjadi insiden tanpa memeriksa apakah tugas lama sudah menyasar mode kegagalan yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Tata Kelola Revisi, Kontrol Dokumen, dan Persetujuan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar pustaka tugas tetap akurat saat terjadi modifikasi peralatan atau pengalaman lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan alur perubahan terkendali (change control) untuk menambah, mengubah interval, atau menghapus tugas PM.</p>
  <h4>Poin bahasan</h4><p>Peran pemilik dokumen (reliability engineer, planner, supervisor); frekuensi tinjauan berkala (tahunan untuk aset A); alasan teknis tertulis, analisis risiko, dan nomor revisi; pengarsipan versi lama.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Change control</em>: tata kelola perubahan terkendali mencakup usulan tertulis, tinjauan risiko teknis/K3, nomor revisi dokumen, dan persetujuan pemilik proses sebelum pembaruan master list.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur perubahan: usulan tertulis → tinjauan teknis dan K3 → validasi dampak suku cadang → persetujuan manajer perawatan → pembaruan master list dan sosialisasi teknisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: usulan <code>CHG-2026-014</code> memperpanjang interval filter oli hidrolik dari 2.000 ke 3.000 jam dengan lampiran bukti tiga siklus hasil uji analisis oli bersih (ISO 4406 16/14/11). Latihan: rancang formulir permohonan perubahan interval 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen dokumen ISO 9001 perusahaan secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dengan audit kepatuhan dan perbaikan berkelanjutan Bab 16–18. Sumber: [S7] IAEA TECDOC-1383; [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Membolehkan perubahan frekuensi langsung di lapangan secara lisan tanpa pembaruan pustaka induk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pemanfaatan Manual OEM dan Penyesuaian Konteks Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menerjemahkan rekomendasi pabrikan secara kritis ke dalam kondisi beban, iklim, dan siklus kerja aktual pabrik.</p>
  <details>
  <summary><h3>A. Mengekstrak Rekomendasi Pemeliharaan dari Manual OEM</h3></summary>
  <p><strong>Catatan:</strong> Menarik jadwal dasar dari buku panduan pabrikan secara sistematis tanpa kehilangan syarat garansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilah rekomendasi OEM menjadi tugas wajib garansi, tugas perawatan dasar, dan saran konservatif yang perlu diverifikasi.</p>
  <h4>Poin bahasan</h4><p>Tabel jadwal servis OEM; batasan garansi pabrikan; daftar pelumas dan torsi resmi; peringatan keselamatan dan prosedur penghentian darurat sebelum servis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Manual OEM</em>: dokumen pabrikan resmi memuat jadwal servis, spesifikasi pelumas, torsi standar, dan klausul masa garansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi ekstraksi: <code>Wajib Garansi</code> (dieksekusi sesuai interval OEM selama masa garansi), <code>Standar Teknis</code> (basis awal), <code>Opsional/Konservatif</code> (kandidat optimasi pasca-garansi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari manual kompresor sekrup, penggantian oli 4.000 jam dan filter udara 2.000 jam diklasifikasikan sebagai <code>Wajib Garansi</code> selama 24 bulan pertama, sedangkan pembersihan bodi mingguan sebagai <code>Opsional/Konservatif</code>. Latihan: ekstrak 6 item wajib dari jadwal kompresor udara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen klaim hukum atau kontrak pengadaan OEM.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal penentuan interval awal pada Bab 5 sebelum data keandalan terkumpul. Sumber: [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan seluruh saran pabrikan sebagai hukum mutlak selamanya bahkan setelah masa garansi berakhir.</p>
  </details>

  <details>
  <summary><h3>B. Bias Konservatif OEM dan Rasionalisasi Interval</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa pabrikan cenderung merekomendasikan interval lebih pendek dari optimum ekonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi tugas OEM yang terlalu sering dan menyusun hipotesis pengujian untuk memperpanjang interval dengan aman.</p>
  <h4>Poin bahasan</h4><p>Faktor risiko litigasi dan penjualan suku cadang OEM; perbedaan antara keandalan komponen tunggal dan konteks lini produksi; kriteria keamanan sebelum perpanjangan bertahap.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Step-out</em> (%): kenaikan interval bertahap terkendali (umumnya $+15\%$ hingga $+25\%$ per siklus) pada evaluasi pasca-garansi tanpa indikasi cacat atau risiko K3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan bertahap (<em>step-out</em>) aman umumnya $+15\%$ hingga $+25\%$ per siklus hanya bila tidak ada indikasi degradasi berlebih pada pembongkaran sebelumnya dan bukan item K3 kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: OEM menyarankan penggantian filter udara setiap 500 jam untuk lingkungan tambang berdebu; di ruang kompresor ber-AC bersih, interval dinaikkan bertahap ke 750 lalu 1.000 jam berbasis inspeksi beda tekan. Latihan: susun rencana uji 3 tahap.</p>
  <h4>Batas Cakupan</h4><p>Pengujian akselerasi umur laboratorium berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan optimasi berbasis data Bab 6–8 dan sesi PMO Bab 15. Sumber: [S7] IAEA TECDOC-1383; [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Melipatgandakan interval dua kali sekaligus tanpa inspeksi antara atau tanpa analisis risiko kegagalan.</p>
  </details>

  <details>
  <summary><h3>C. Koreksi Faktor Lingkungan dan Siklus Kerja (Duty Cycle)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan interval PM terhadap suhu, kelembapan, debu, getaran eksternal, dan beban puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor penyesuaian interval berdasarkan profil beban dan tingkat keparahan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Profil duty cycle (ringan, kontinyu, start-stop berat); suhu operasi bantalan dan pelumas (aturan Arrhenius/umur pelumas turun saat suhu naik); paparan korosi kimia atau debu abrasif.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{adj}}$: interval disesuaikan (jam/hari); $T_{\text{OEM}}$: interval awal pabrikan; $k_{\text{env}}, k_{\text{duty}} \in [0{,}5; 1{,}0]$: faktor koreksi keparahan lingkungan dan siklus beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan faktor koreksi sederhana: $T_{\text{adj}} = T_{\text{OEM}} \times k_{\text{env}} \times k_{\text{duty}}$, dengan $k \in [0{,}5; 1{,}0]$ untuk lingkungan berat atau beban puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor yang beroperasi pada suhu ambien $48^\circ\text{C}$ berdebu tebal ($k_{\text{env}}=0{,}70$, $k_{\text{duty}}=0{,}85$) menyesuaikan interval pelumasan dasar 4.000 jam menjadi $4.000\times 0{,}70\times 0{,}85=2.380$ jam. Latihan: hitung untuk 3 pompa berbeda.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti model fisika kegagalan termal atau triboligi mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyuplai interval realistis untuk jadwal meter Bab 5 dan rencana outage Bab 10. Sumber: [S1] EN 13306; [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor koreksi tanpa mencatat justifikasi fisik sehingga sulit diaudit setahun kemudian.</p>
  </details>

  <details>
  <summary><h3>D. Validasi Transisi dari Masa Garansi ke Operasi Penuh</h3></summary>
  <p><strong>Catatan:</strong> Merancang tinjauan teknis saat peralatan baru keluar dari masa garansi OEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun protokol evaluasi 90 hari sebelum berakhirnya garansi untuk menetapkan interval operasi permanen.</p>
  <h4>Poin bahasan</h4><p>Rekam jejak kegagalan dan temuan PM selama masa garansi; verifikasi kesesuaian konsumsi suku cadang; keputusan mempertahankan, melonggarkan, atau memperketat tugas pasca-garansi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>End-of-warranty review</em>: audit teknis formal menjelang berakhirnya garansi (H-90) untuk menetapkan jadwal operasi permanen berbasis riwayat kegagalan tahun pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist tinjauan: (1) rekap seluruh temuan abnormal; (2) bandingkan jam aktual vs asumsi desain; (3) periksa apakah ada modifikasi proses; (4) kunci jadwal PM versi operasi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller baru selama 12 bulan garansi mencatat 0 temuan kerak kondensor pada pembersihan kuartalan; jadwal dievaluasi menjadi semi-tahunan sambil memantau $\Delta T$. Latihan: buat agenda rapat tinjauan akhir garansi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penerimaan komisioning pabrik (commissioning handover penuh).</p>
  <h4>Keterkaitan</h4><p>Menutup fase awal aset dan mengalirkan data riil ke Bab 6 mengenai analisis keandalan. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan disiplin pencatatan PM segera setelah garansi habis sehingga data umur tahun pertama hilang.</p>
  </details>

  <details>
  <summary><h3>E. Penyelarasan Manual OEM dengan Standar Regulasi Lokal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan interval teknis pabrikan tidak bertentangan dengan batas inspeksi wajib regulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan interval OEM dan interval statutori lalu menetapkan batas terketat sebagai jadwal pengikat.</p>
  <h4>Poin bahasan</h4><p>Inspeksi wajib statutori (bejana tekan, katup pengaman, pesawat angkat dan angkut, instalasi listrik); prinsip $T_{\text{wajib}} = \min(T_{\text{OEM}}, T_{\text{regulasi}})$; dokumentasi bukti kepatuhan.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{wajib}}$: interval pengikat resmi (hari); $T_{\text{OEM}}$: saran pabrikan; $T_{\text{regulasi}}$: batas waktu inspeksi statutori wajib yang tidak boleh dilampaui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika regulasi menetapkan uji riksa tahunan ($365$ hari) dan OEM menyarankan setiap $18$ bulan ($540$ hari), maka jadwal yang berlaku di pustaka adalah $365$ hari dengan status kalender tetap (fixed).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji fungsi safety relief valve bejana tekan wajib terjadwal tetap sesuai ketentuan keselamatan lokal tanpa toleransi mundur (fixed schedule). Latihan: tentukan jadwal pengikat dari 4 pasangan angka OEM vs regulasi.</p>
  <h4>Batas Cakupan</h4><p>Rincian hukum K3 nasional dan perizinan ketenagalistrikan di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan pembatas wajib pada jadwal tahunan Bab 11 dan audit kepatuhan Bab 16. Sumber: [S1] EN 13306; [S2] FreeMaint Academy (2026).</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan inspeksi statutori dengan tipe floating sehingga tanggal uji bergeser melampaui masa berlaku izin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Pemicu Tugas PM: Waktu, Jam Operasi, Siklus, dan Hibrida</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan aturan pemilihan jenis pemicu (trigger) yang paling akurat menggambarkan mekanisme keausan komponen.</p>
  <details>
  <summary><h3>A. Pemicu Berbasis Kalender (Time-Based Fixed dan Floating)</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara jadwal kalender tetap dan mengambang sesuai karakteristik tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan konsekuensi matematis fixed schedule dan floating schedule terhadap kepatuhan dan penumpukan tugas.</p>
  <h4>Poin bahasan</h4><p>Fixed schedule (tanggal jatuh tempo terkunci pada kalender awal); floating schedule (jatuh tempo berikutnya dihitung dari tanggal selesai aktual); risiko creep pada tugas statutori.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Fixed schedule</em>: jatuh tempo terkunci kalender ($t_{k+1}=t_0+(k+1)T$); <em>floating schedule</em>: jatuh tempo dihitung dari tanggal selesai aktual ($t_{k+1}=t_{\text{selesai},k}+T$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus jatuh tempo: Fixed $t_{k+1}=t_0+(k+1)T$; Floating $t_{k+1}=t_{\text{selesai},k}+T$. Gunakan fixed untuk inspeksi regulasi/shutdown; floating untuk servis berkala biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: servis mingguan selesai terlambat 2 hari; pada floating jatuh tempo geser +2 hari agar jarak servis tetap 7 hari penuh, sedangkan fixed tetap kembali ke jadwal semula. Latihan: simulasikan 4 siklus keterlambatan.</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan algoritma sumber daya CMMS dibahas pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Mendasari konfigurasi pemicu pada Bab 5 dan pengendalian kepatuhan Bab 16. Sumber: [S1] Optruss EN 13306 Glossary (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan floating schedule pada inspeksi regulasi atau sebaliknya memakai fixed untuk servis ringan yang terlambat sehingga dua servis bertumpuk.</p>
  </details>

  <details>
  <summary><h3>B. Pemicu Berbasis Jam Operasi (Running Hours)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan jam jalan lebih mencerminkan keausan daripada waktu kalender.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kesiapan data hour meter dan aturan pemeliharaan berbasis jam operasi pada mesin intermiten.</p>
  <h4>Poin bahasan</h4><p>Peralatan beban berfluktuasi atau standby bergilir (pompa A/B, genset, kompresor); metode pencatatan jam manual vs SCADA/PLC; batas toleransi pembacaan meter dan penanganan meter rusak/reset.</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{t}_{\text{due}}$: proyeksi tanggal jatuh tempo; $H_{\text{target}}$: target jam operasi; $H_{\text{now}}$: pembacaan meter saat ini; $\bar{r}$: laju operasi rata-rata (jam/hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>Proyeksi tanggal jatuh tempo: $\hat{t}_{\text{due}} = t_{\text{now}} + (H_{\text{target}} - H_{\text{now}})/\bar{r}$, dengan $\bar{r}$ rata-rata jam jalan per hari dari histori 30–90 hari terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa cadangan hanya jalan 4 jam/hari; interval 1.000 jam tercapai tiap 250 hari (bukan 42 hari). Latihan: hitung proyeksi tanggal servis untuk 3 pompa dengan pola jalan berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi sensor elektronik atau arsitektur jaringan SCADA.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama bagi kalkulasi interval Bab 5 dan perencanaan suku cadang Bab 13. Sumber: [S1] Optruss EN 13306 Glossary (2026); [S2] FreeMaint Academy (2026).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kalender 30 hari pada unit standby yang jarang beroperasi sehingga oli diganti sebelum terpakai.</p>
  </details>

  <details>
  <summary><h3>C. Pemicu Berbasis Siklus, Langkah, Kilometer, atau Tonase</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan interval dengan beban mekanik diskrit seperti start-stop atau volume produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih satuan meter fisik yang paling berkorelasi dengan mekanisme kelelahan komponen.</p>
  <h4>Poin bahasan</h4><p>Komponen sensitif siklus: katup on-off (strokes), mesin press (tonase/pukulan), derek (siklus angkat), konveyor (ton-km); korelasi $R^2$ sederhana antara jumlah siklus dan kejadian aus.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cycle-based trigger</em>: pemicu interval berbasis hitungan beban diskrit (langkah katup, pukulan press, siklus angkat, ton-km) dengan koefisien determinasi $R^2$ korelasi keausan tertinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan satuan: pilih meter dengan variansi umur terkecil saat diuji pada histori penggantian (misal kopling rem press lebih konsisten per $100.000$ pukulan daripada per bulan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup kontrol mengalami keausan packing setelah $\sim 50.000$ langkah; mengganti berdasarkan siklus mencegah bocor pada lini beban puncak. Latihan: pilih satuan meter terbaik untuk 6 aset industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik fatigue S-N curve perancangan elemen mesin (Bidang Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan validasi interval Bab 6 dan manajemen meter Bab 4E. Sumber: [S1] Optruss EN 13306 Glossary (2026).</p>
  <h4>Kesalahan umum</h4><p>Memilih jam operasi untuk aset yang kerusakan utamanya dipicu oleh lonjakan arus saat start-stop.</p>
  </details>

  <details>
  <summary><h3>D. Pemicu Hibrida (Whichever Comes First)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua pemicu secara paralel untuk melindungi komponen dari keausan ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang aturan pemicu gabungan seperti jam operasi atau waktu kalender, mana yang tercapai lebih dulu.</p>
  <h4>Poin bahasan</h4><p>Mekanisme degradasi ganda (oksidasi kimia saat diam vs keausan mekanik saat jalan); contoh klasik oli dan baterai cadangan; sinkronisasi ulang counter setelah salah satu pemicu aktif.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Hybrid trigger</em>: logika OR antara batas waktu kalender $\Delta t \ge T_{\max}$ dan batas meter $\Delta H \ge H_{\max}$, mana yang tercapai lebih dulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan reset: $\text{trigger} = (\Delta t \ge T_{\max}) \lor (\Delta H \ge H_{\max})$. Setelah tugas selesai, kedua penghitung ($\Delta t$ dan $\Delta H$) direset bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian oli mesin diesel darurat setiap 250 jam atau 6 bulan, mana yang lebih dulu; unit yang hanya dites 2 jam/minggu tetap diganti olinya pada bulan ke-6. Latihan: tentukan aturan hibrida untuk 4 aset standby.</p>
  <h4>Batas Cakupan</h4><p>Optimasi multi-variat stokastik penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4A–C dengan konsolidasi tugas pada Bab 10. Sumber: [S1] Optruss EN 13306 Glossary (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya mereset satu penghitung saat eksekusi sehingga tugas terpicu dua kali berturut-turut dalam selang singkat.</p>
  </details>

  <details>
  <summary><h3>E. Disiplin Data Pembacaan Meter dan Penanganan Anomali</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kualitas input meter agar pemicu otomatis tidak menghasilkan jadwal menyesatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat prosedur verifikasi kewajaran angka meter dan pemulihan saat meter diganti atau direset.</p>
  <h4>Poin bahasan</h4><p>Validasi monotonicity (nilai baru $\ge$ nilai lama); batas laju wajar harian (maks 24 jam/hari untuk hour meter); pencatatan nilai rollover saat penggantian alat ukur; audit selisih data.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Monotonicity check</em>: syarat matematis pembacaan baru $H_k \ge H_{k-1}$; $H_k-H_{k-1}$: selisih jam antara dua pencatatan; <em>rollover</em>: kembalinya penghitung ke nol saat batas maksimum atau ganti alat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan kewajaran: jika $(H_k - H_{k-1})/\Delta d > 24\text{ jam/hari}$ atau $H_k < H_{k-1}$, sistem wajib menandai anomali dan menahan pembuatan work order otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meter pompa tercatat melompat dari 1.240 ke 12.400 jam akibat salah ketik satu angka nol; aturan batas 24 jam/hari langsung menangkap kesalahan. Latihan: periksa tabel 10 baris pembacaan meter untuk menemukan 3 anomali.</p>
  <h4>Batas Cakupan</h4><p>Integrasi teknis API PLC-ke-CMMS dibahas pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjamin akurasi kalkulasi data Bab 6 dan mencegah lonjakan palsu di jadwal Bab 11. Sumber: [S2] FreeMaint Academy (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembacaan meter yang macet di angka tetap sehingga PM tidak pernah terpicu selama berbulan-bulan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Metode Penentuan Interval Awal Berbasis Teknik dan Risiko</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan praktis menentukan interval pertama ketika data kegagalan historis belum mencukupi.</p>
  <details>
  <summary><h3>A. Pendekatan Praktis Saat Data Historis Masih Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan bukti OEM, pengalaman teknisi senior, dan informasi aset sejenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun estimasi interval awal yang dapat dipertanggungjawabkan untuk fasilitas baru atau aset berdata minim.</p>
  <h4>Poin bahasan</h4><p>Triangulasi tiga sumber (manual OEM, konsensus tim perawatan/operasi, database industri seperti referensi umum proses); dokumentasi tingkat ketidakpastian estimasi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_0$: interval awal sementara (<em>provisional</em>) saat data kegagalan lokal belum mencukupi, diturunkan dari triangulasi manual OEM, pengalaman lapangan, dan aset sejenis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema estimasi awal konservatif: tetapkan interval awal $T_0$ beserta tanda <code>PROVISIONAL</code> dan jadwal tinjauan ulang eksplisit setelah 3 siklus eksekusi atau 12 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup putar pabrik baru belum punya histori; dari manual OEM 12 bulan dan pengalaman unit sejenis 8 bulan berdebu, ditetapkan $T_0=9$ bulan status sementara. Latihan: isi lembar justifikasi $T_0$ untuk 3 mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan nilai database eksternal sebagai angka pasti tanpa validasi lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan antara Bab 3 dan optimasi statistik Bab 6–8 setelah data terkumpul. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda provisional sehingga interval tebakan awal bertahan sepuluh tahun tanpa pernah dikaji ulang.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan Interval Inspeksi dari Perkiraan P-F Interval</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jarak inspeksi berdasarkan rentang waktu deteksi cacat hingga gagal total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung interval inspeksi praktis sebagai pecahan aman dari estimasi interval P-F.</p>
  <h4>Poin bahasan</h4><p>Definisi titik P (potensi kegagalan terdeteksi) dan titik F (kegagalan fungsional); aturan praktis $T_{\text{insp}} \le \frac{1}{2}\text{ s.d. }\frac{1}{3}\times (P\text{-}F)$ tergantung konsekuensi dan waktu eksekusi perbaikan.</p>
  <h4>Definisi &amp; notasi</h4><p>$P\text{-}F$: rentang waktu dari deteksi potensi cacat ($P$) hingga kegagalan fungsional ($F$); $T_{\text{insp}}$: interval inspeksi; $n$: faktor pembagi keamanan (umumnya $2$ atau $3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Formula: $T_{\text{insp}} = (P\text{-}F)/n$, umumnya $n=2$ untuk tugas berbiaya rendah dan $n=3$ bila konsekuensi K3/downtime tinggi atau ada ketidakpastian estimasi P-F.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keausan sabuk konveyor mulai terlihat retak 6 minggu sebelum putus; inspeksi visual ditetapkan tiap 2 minggu ($n=3$). Latihan: hitung $T_{\text{insp}}$ untuk 4 mode degradasi dan jelaskan pemilihan nilai $n$.</p>
  <h4>Batas Cakupan</h4><p>Teknik sensorik getaran/termografi untuk memperpanjang P-F dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pemilihan tugas pada Buku 22 dan penyesuaian interval pada Bab 15. Sumber: [S1] Optruss EN 13306 Glossary (2026).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan interval inspeksi dengan seluruh panjang P-F sehingga kegagalan terjadi sebelum cacat sempat diperbaiki.</p>
  </details>

  <details>
  <summary><h3>C. Penentuan Interval Uji Temu Kegagalan (Failure-Finding Interval)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi pengujian perangkat proteksi yang kerusakannya tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan interval uji (FFI) menggunakan pendekatan target ketidaktersediaan rata-rata (unavailability).</p>
  <h4>Poin bahasan</h4><p>Kegagalan tersembunyi (hidden failure) pada alarm, katup pelepas, sakelar level; konsep Mean Time Between Failures ($M_{\text{TBF}}$) perangkat proteksi; target unavailability $U$ rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{FFI}$: interval uji temu kegagalan (tahun/bulan); $U$: target ketidaktersediaan rata-rata perangkat proteksi (tak berdimensi); $M_{\text{TBF}}$: waktu rata-rata antar-kegagalan perangkat proteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan sederhana Moubray (untuk $U$ kecil): $\text{FFI} \approx 2 \times U \times M_{\text{TBF}}$. Semakin tinggi risiko kegagalan ganda, semakin kecil nilai $U$ yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $M_{\text{TBF}}$ perangkat proteksi $=10$ tahun dan target $U=0{,}01$ (ketersediaan 99%), maka $\text{FFI} = 2\times 0{,}01\times 10=0{,}2$ tahun ($\approx 2{,}4$ bulan). Latihan: hitung ulang bila $U$ diperketat ke 0,005.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan Markov dan SIL IEC 61508 penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung klasifikasi tugas FFT pada Bab 2B dan kepatuhan regulasi Bab 3E. Sumber: [S1] Optruss EN 13306 Glossary (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perangkat proteksi cadangan dari daftar PM karena 'tidak pernah rusak' saat tidak terpakai.</p>
  </details>

  <details>
  <summary><h3>D. Menyelaraskan Interval dengan Jendela Operasi dan Musim</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan hasil hitungan teoretis ke kelipatan kalender pabrik yang praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membulatkan interval matematis ke kelipatan minggu/bulan/shift yang selaras dengan kalender operasional.</p>
  <h4>Poin bahasan</h4><p>Pembulatan ke kelipatan standar (7, 14, 30, 90, 180, 365 hari); sifat kurva biaya yang landai di sekitar optimum ($T^*$); sinkronisasi dengan hari libur atau penghentian terencana.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Flat optimum</em>: sifat landainya kurva biaya $C(T)$ di sekitar $T^*$ sehingga pembulatan ke kelipatan kalender standar (7/14/30/90/180/365 hari) menambah biaya minimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip toleransi: karena kurva laju biaya di sekitar optimum relatif landai (flat optimum), membulatkan 24 hari menjadi 30 hari atau 82 hari menjadi 90 hari umumnya menambah biaya minimal sambil mempermudah penjadwalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perhitungan menghasilkan 167 jam kerja untuk lini 24 jam (6,96 hari) lalu dibulatkan menjadi 1 minggu tetap agar mudah dikunci di jadwal mingguan. Latihan: bulatkan 5 interval mentah ke standar pabrik.</p>
  <h4>Batas Cakupan</h4><p>Penyeimbangan beban tenaga kerja tahunan diuraikan lengkap pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil kuantitatif Bab 5–7 dengan eksekusi operasional Bab 10–12. Sumber: [S3] MetricGate (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan interval kaku seperti 19 hari atau 43 hari sehingga jadwal selalu berantakan dan teknisi bingung.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi Asumsi Interval dan Jadwal Re-Evaluasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga transparansi alasan di balik setiap angka interval di pustaka PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencatat asumsi, dasar rujukan, dan pemicu evaluasi ulang pada setiap kartu interval PM.</p>
  <h4>Poin bahasan</h4><p>Format catatan dasar interval (OEM/P-F/FFI/data Weibull); batas pemicu re-evaluasi (misal 2 kegagalan tak terduga dalam 6 bulan); penanggung jawab evaluasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Re-evaluation trigger</em>: batas kuantitatif kondisi lapangan (jumlah gagal berulang, deviasi durasi $>25\%$, atau perubahan beban) yang mewajibkan tinjauan ulang interval $T_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemicu cepat: evaluasi ulang wajib dilakukan bila (a) terjadi kegagalan berulang pada mode yang sama sebelum jatuh tempo; (b) waktu eksekusi meleset $>25\%$; (c) terjadi perubahan beban produksi signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kartu interval pompa mencatat 'dasar: estimasi P-F 30 hari, n=2 → 14 hari; tinjau ulang bila 2 kali temuan vibrasi berlebih'. Latihan: lengkapi tabel asumsi untuk 4 tugas utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit manajemen aset ISO 55001 secara luas (Buku 42).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar audit efektivitas dan siklus perbaikan berkelanjutan di Bab 17–18. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kolom alasan interval kosong sehingga perubahan tim menyebabkan hilangnya konteks teknis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Optimasi Interval dengan Data Keandalan Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pengumpulan dan pembersihan data umur komponen sebagai fondasi matematis penentuan interval optimal.</p>
  <details>
  <summary><h3>A. Pengumpulan Data TTF dan TTR dari Histori Work Order</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak data umur komponen yang bersih dari catatan perawatan sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan kegagalan lengkap (failure) dan data tersensor kanan (suspension/censored) dari riwayat penggantian.</p>
  <h4>Poin bahasan</h4><p>Time to Failure (TTF); right-censored data (komponen masih berjalan baik atau diganti preventif sebelum rusak); pemisahan downtime perbaikan dari waktu tunggu suku cadang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>TTF</em>: <em>Time to Failure</em> (jam operasi hingga rusak fungsional); <em>right-censored</em> (<code>C</code>): pengamatan dihentikan saat unit masih baik atau diganti preventif; $n_f$: jumlah kejadian gagal penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perhitungan reliabilitas dasar: $\text{MTTF}=\text{total jam operasi sebelum gagal}/n_f$ (komponen tak diperbaiki); $\text{MTBF}=\text{total jam operasi}/n_f$ (komponen diperbaiki). Pastikan hanya kerusakan fungsional yang dihitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 10 bantalan, 6 rusak di jam tertentu dan 4 diganti saat PM (masih baik); keempat data terakhir wajib dicatat sebagai <em>censored</em> (<code>C</code>), bukan <em>failure</em> (<code>F</code>). Latihan: beri kode <code>F</code>/<code>C</code> pada 8 catatan bengkel.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola pencatatan work order dan kode kegagalan di CMMS dibahas di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak bagi fitting Weibull Bab 6B serta model optimasi Bab 7 dan Bab 8. Sumber: [S4] Aptisi ATT (2022); [S3] MetricGate (2026).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan penggantian preventif sebagai kegagalan sehingga umur komponen tampak lebih pendek dari kenyataan.</p>
  </details>

  <details>
  <summary><h3>B. Fitting Distribusi Weibull Dua Parameter Secara Praktis</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pola keausan komponen dari sekumpulan data umur yang bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan parameter bentuk ($\beta$) dan umur karakteristik ($\eta$) serta memverifikasi kecocokan model.</p>
  <h4>Poin bahasan</h4><p>Fungsi distribusi kumulatif Weibull $F(t)=1-e^{-(t/\eta)^\beta}$; fungsi reliabilitas $R(t)=e^{-(t/\eta)^\beta}$; interpretasi $\beta<1$ (infant mortality), $\beta=1$ (acak), $\beta>1$ (wear-out); uji kecocokan (Anderson-Darling atau Mann).</p>
  <h4>Definisi &amp; notasi</h4><p>$F(t)$: probabilitas gagal kumulatif; $R(t)=1-F(t)$: reliabilitas; $\beta$: parameter bentuk; $\eta$: umur karakteristik; statistik Anderson-Darling (AD): ukuran kecocokan distribusi (semakin kecil semakin cocok).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ukuran sampel kecil, gunakan estimasi <em>median rank</em> dan regresi plot probabilitas (atau perangkat lunak statistik) serta periksa nilai $p$ / statistik Anderson-Darling terkecil terhadap distribusi pesaing (normal/lognormal/eksponensial).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data kerusakan selang pasokan udara kompresor CNG menunjukkan distribusi Weibull dengan statistik Anderson-Darling terendah sebesar 1,153 (dibanding normal/eksponensial). Latihan: simulasikan interpretasi $\beta=1{,}8, \eta=120$ jam.</p>
  <h4>Batas Cakupan</h4><p>Derivasi estimasi maksimum likelihood (MLE) lanjutan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Input langsung bagi rumus interval optimal block replacement Bab 7 dan age replacement Bab 8. Sumber: [S4] Aptisi ATT (2022); [S3] MetricGate (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus optimasi Weibull pada data dengan $\beta \le 1$ yang justru memperburuk atau memboroskan umur komponen.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali Campuran Mode Kegagalan (Competing Risks)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah bias parameter ketika satu komponen gagal akibat beberapa mekanisme berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan data kegagalan berdasarkan mode spesifik sebelum melakukan analisis umur.</p>
  <h4>Poin bahasan</h4><p>Konsep competing failure modes; indikasi visual patahan atau belokan tajam pada plot Weibull (<em>dog-leg</em>); risiko mencampur kegagalan salah pasang dengan kelelahan normal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Competing risks</em>: keberadaan dua atau lebih mode kegagalan independen pada satu unit; <em>dog-leg</em>: patahan kemiringan pada plot probabilitas Weibull akibat data mode bercampur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemisahan: ketika menganalisis mode $i$, seluruh kegagalan akibat mode $j \ne i$ diperlakukan sebagai data tersensor kanan pada saat kegagalan terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan rusak akibat kurang pelumas di 400 jam dicampur dengan kelelahan normal di 4.200 jam membuat $\beta$ turun semu mendekati 1. Latihan: pisahkan 10 data menjadi dua kelompok mode dan amati perubahannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan competing risks multivariat stokastik kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjaga keabsahan optimasi biaya pada Bab 7 dan Bab 8. Sumber: [S9] SigmaXL (2026).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan semua kejadian rusak pada satu pompa ke satu kolom TTF tanpa membaca kode penyebab.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung Biaya Riil Preventive ($C_p$) vs Failure ($C_f$)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan biaya yang lengkap dan jujur sebelum optimasi interval.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total biaya penggantian terencana ($C_p$) dan biaya kegagalan mendadak ($C_f$) termasuk dampak produksi.</p>
  <h4>Poin bahasan</h4><p>Komponen $C_p$: harga suku cadang, jam kerja terencana, kehilangan produksi terjadwal (sering nol bila saat libur). Komponen $C_f$: suku cadang darurat/kirim kilat, lembur, kerusakan sekunder, kerugian downtime produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_p$: total biaya penggantian terencana (suku cadang, tenaga kerja, kehilangan produksi terjadwal); $C_f$: total biaya kegagalan mendadak termasuk lembur, kirim kilat, kerusakan sekunder, dan downtime.</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_p = C_{\text{part,p}} + C_{\text{labor,p}} + C_{\text{loss,p}}$; $C_f = C_{\text{part,f}} + C_{\text{labor,f}} + C_{\text{sec}} + C_{\text{loss,f}}$. Syarat ekonomi PM: $C_f > C_p$ secara signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ganti seal terencana $C_p = \text{Rp4.000.000}$, sedangkan bocor mendadak menghentikan lini sehingga $C_f = \text{Rp15.000.000}$ (rasio 3,75). Latihan: hitung rasio $C_f/C_p$ dari tabel biaya bengkel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan NPV akuntansi perusahaan penuh atau manajemen modal kerja.</p>
  <h4>Keterkaitan</h4><p>Variabel biaya wajib untuk Bab 7 (Block Replacement) dan Bab 8 (Age Replacement). Sumber: [S3] MetricGate (2026); [S4] Aptisi ATT (2022).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $C_f$ hanya dari harga suku cadang sehingga PM tampak boros padahal downtime sangat mahal.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Sensitivitas Model Sebelum Mengubah Jadwal</h3></summary>
  <p><strong>Catatan:</strong> Menguji seberapa stabil interval optimal terhadap perubahan asumsi biaya dan $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji sensitivitas sederhana pada rentang $\pm 20\%$ biaya dan $\beta$ sebelum merekomendasikan interval baru.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian parameter sampel kecil; efek kesalahan estimasi $\beta$ terhadap $T^*$; kurva biaya landai (flat optimum) sebagai pelindung keputusan operasional.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Robustness check</em>: uji sensitivitas parameter $T^*$ terhadap variasi $\pm 20\%$ pada input biaya $C_f/C_p$ dan estimasi parameter bentuk $\beta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji rentang: hitung $T^*$ pada skenario pesimis ($C_f$ $-20\%$), dasar, dan optimis ($C_f$ $+20\%$); jika ketiga nilai berdekatan, rekomendasi interval sangat kokoh (robust).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan biaya dari rasio 3,5 ke 4,2 hanya menggeser $T^*$ sekitar 9%, sehingga pembulatan kalender bulanan tetap ekonomis. Latihan: buat tabel sensitivitas 3×3 untuk $\beta$ dan $C_f$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi Monte Carlo distribusi biaya di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengawal penerapan praktis Bab 7–8. Sumber: [S3] MetricGate (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka $T^*$ hasil satu kali hitung sebagai kepastian mutlak hingga satu desimal di belakang koma.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Model Block Replacement dan Penggantian Berkelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan strategi penggantian serentak berbasis interval tetap yang mudah dijadwalkan untuk banyak unit identik.</p>
  <details>
  <summary><h3>A. Konsep Block Replacement dan Kasus Penggunaan Ideal</h3></summary>
  <p><strong>Catatan:</strong> Memilih penggantian berkelompok saat penghematan koordinasi melampaui sisa umur komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kelompok aset yang tepat untuk kebijakan block replacement (seperti lampu industri, seal identik, atau filter massal).</p>
  <h4>Poin bahasan</h4><p>Ciri block replacement (seluruh unit diganti setiap interval $T$ tanpa mempedulikan umur individu); perbaikan minimal (minimal repair) untuk gagal di tengah siklus; efisiensi biaya setup tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Block replacement</em>: penggantian preventif seluruh unit populasi homogen pada interval tetap $T$ tanpa melihat umur masing-masing individu; <em>minimal repair</em>: perbaikan sementara hingga fungsi pulih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat kelayakan: komponen murah atau setup mahal/butuh shutdown bersama, populasi homogen, dan laju keausan meningkat ($\beta > 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti 40 seal penukar panas sekaligus saat pembersihan tahunan jauh lebih hemat daripada membongkar satu per satu sepanjang tahun. Latihan: bandingkan 4 skenario aset apakah cocok block atau age replacement.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan biaya penuh terhadap age replacement dilakukan pada Bab 8D.</p>
  <h4>Keterkaitan</h4><p>Menerapkan data Weibull Bab 6 pada formulasi tertutup Bab 7B. Sumber: [S3] MetricGate (2026); [S9] SigmaXL (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan block replacement pada unit mahal yang baru saja diganti darurat kemarin tanpa mempertimbangkan pemborosan umur.</p>
  </details>

  <details>
  <summary><h3>B. Rumus Tertutup Interval Optimal Block Replacement (Weibull)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan interval optimal menggunakan model perbaikan minimal Weibull.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung interval $T^*$ dan laju biaya minimum $C(T^*)$ dari parameter $\beta$, $\eta$, $C_p$, dan $C_f$.</p>
  <h4>Poin bahasan</h4><p>Fungsi ekspektasi kegagalan kumulatif $H(T)=(T/\eta)^\beta$; fungsi biaya per satuan waktu $C(T) = [C_p + C_f (T/\eta)^\beta]/T$; kondisi turunan pertama nol $C'(T)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$H(T)=(T/\eta)^\beta$: ekspektasi jumlah kegagalan kumulatif dalam blok panjang $T$; $C(T)$: laju biaya per satuan waktu; $T^*$: interval blok optimal pada $\beta>1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus tertutup untuk $\beta > 1$: $T^* = \eta \left(\dfrac{C_p}{C_f(\beta - 1)}\right)^{1/\beta}$. Laju biaya minimum diperoleh dengan mensubstitusikan $T^*$ kembali ke $C(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (data MetricGate): $\beta=1{,}8$, $\eta=120$ jam, $C_p=400$, $C_f=1.500$. Rasio $400/(1.500\times 0{,}8)=0{,}3333$, sehingga $T^*=120\times(0{,}3333)^{1/1{,}8}\approx 65{,}1$ jam. Latihan: hitung ulang jika $C_f$ naik ke $2.500$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk asumsi perbaikan minimal tanpa diskonto arus kas.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur langsung saat dibandingkan dengan age replacement di Bab 8. Sumber: [S3] MetricGate (2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus ini ketika $\beta \le 1$ yang menyebabkan pembagian nol atau nilai negatif.</p>
  </details>

  <details>
  <summary><h3>C. Analisis Kurva Laju Biaya dan Toleransi Pembulatan</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa sensitif biaya harian jika jadwal digeser demi kemudahan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kurva $C(T)$ di sekitar $T^*$ untuk memilih interval kalender yang paling praktis dengan kenaikan biaya minimal.</p>
  <h4>Poin bahasan</h4><p>Plot biaya $C(T)$ pada $0{,}7T^*$ hingga $1{,}3T^*$; konsep penalti biaya $\Delta C = (C(T_{\text{praktis}})-C(T^*))/C(T^*)\times 100\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta C$ (%): persentase penalti kenaikan biaya saat menggunakan interval kalender praktis $T_{\text{praktis}}$ dibandingkan titik optimum matematis $T^*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: hitung $C(T)$ pada minimal 5 titik (termasuk $T^*$ dan dua kelipatan jadwal terdekat); pilih kelipatan kalender bila penalti biaya $<3\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus $\beta=1{,}8, \eta=120$, menggeser interval dari 65,2 jam ke 60 jam atau 72 jam biasanya menaikkan laju biaya kurang dari 1%. Latihan: hitung penalti biaya pada $T=50$ dan $T=80$ jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kendala ketersediaan teknisi serentak (dibahas pada Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan landasan matematis aturan pembulatan praktis di Bab 5D. Sumber: [S3] MetricGate (2026).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan interval aneh seperti 65 jam demi mengejar penghematan 0,2% yang justru mengacaukan jadwal shift.</p>
  </details>

  <details>
  <summary><h3>D. Menangani Kegagalan di Tengah Siklus (Minimal Repair vs Ganti Penuh)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konsekuensi penggantian komponen saat terjadi kerusakan sebelum jatuh tempo blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah komponen yang gagal di tengah blok harus diperbaiki minimal atau diganti baru dengan catatan umur.</p>
  <h4>Poin bahasan</h4><p>Definisi minimal repair (<em>as bad as old</em>) vs full replacement (<em>as good as new</em>); dampak terhadap jumlah ekspektasi kegagalan $M(T)$ dibandingkan $H(T)$ pada blok.</p>
  <h4>Definisi &amp; notasi</h4><p><em>As bad as old</em>: asumsi perbaikan minimal (laju kegagalan tak berubah); <em>as good as new</em>: penggantian penuh (umur tereset ke nol); $M(T)$: fungsi pembaruan ekspektasi kegagalan numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penggantian penuh di tengah blok, $M(T)$ harus dihitung secara numerik menggunakan fungsi pembaruan (renewal function), sedangkan perbaikan minimal cukup memakai $H(T)=(T/\eta)^\beta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seal pompa yang bocor sebelum shutdown tahunan diganti penuh, tetapi bila masih tersisa 5 hari menuju jadwal blok, tim menimbang apakah langsung dimajukan. Latihan: susun aturan keputusan untuk 3 kasus kerusakan dini.</p>
  <h4>Batas Cakupan</h4><p>Penurunan analitik persamaan integral renewal di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7B dengan pencatatan histori CMMS dan penjadwalan ulang di Bab 12. Sumber: [S9] SigmaXL (2026); [S3] MetricGate (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua kerusakan di tengah blok mengikuti rumus $H(T)$ meski komponen yang diganti adalah unit baru utuh.</p>
  </details>

  <details>
  <summary><h3>E. Koordinasi Suku Cadang Massal untuk Block Replacement</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ketersediaan stok penuh tepat sebelum gelombang penggantian serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah paket komponen dan buffer kegagalan antara untuk satu siklus blok.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan terencana ($N$ unit dalam blok); estimasi cadangan kegagalan selama siklus $N \times H(T)$; sinkronisasi lead time pemesanan.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\text{siklus}}$: total kebutuhan stok satu siklus blok; $N$: jumlah unit terpasang; $z$: faktor layanan normal (misal $z=1{,}65$ untuk tingkat layanan ~95%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total kebutuhan stok per siklus: $Q_{\text{siklus}} = N + \lceil N \cdot (T/\eta)^\beta + z\sqrt{N\cdot(T/\eta)^\beta}\rceil$ sebagai estimasi awal Poisson.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 20 unit dengan $H(T)=0{,}25$ memerlukan 20 unit pasti + sekitar 5 unit ekspektasi gagal + buffer 4 unit ($z=1{,}65$) agar aman dari stockout. Latihan: hitung kebutuhan untuk $N=12, H(T)=0{,}15$.</p>
  <h4>Batas Cakupan</h4><p>Optimasi multi-eselon gudang penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Diperdalam secara praktis pada Bab 13 tentang kitting dan suku cadang PM. Sumber: [S3] MetricGate (2026); [S9] SigmaXL (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya memesan $N$ buah komponen tanpa cadangan untuk kerusakan yang terjadi di antara jadwal blok.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Model Age Replacement dan Optimasi Berbasis Umur Individu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggantian preventif berbasis umur pakai aktual masing-masing komponen untuk memaksimalkan pemanfaatan umur teknis.</p>
  <details>
  <summary><h3>A. Prinsip Age Replacement dan Reset Jam Komponen</h3></summary>
  <p><strong>Catatan:</strong> Mengatur jadwal penggantian ketika komponen mencapai batas umur $t_p$ atau saat gagal, mana yang lebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alur kerja pelacakan umur individu komponen dan manfaat penghematannya dibanding blok tetap.</p>
  <h4>Poin bahasan</h4><p>Penggantian saat umur $t_p$ tercapai; reset penghitung ke nol baik setelah PM maupun setelah perbaikan gagal; pelacakan serial number atau tag unit individu.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Age replacement</em>: penggantian preventif tepat saat umur pakai individu mencapai $t_p$ atau saat gagal, mana yang lebih dulu; $T_p, T_f$: durasi waktu henti ganti preventif dan ganti gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua jenis siklus yang mungkin terjadi: siklus pencegahan sepanjang $t_p + T_p$ (peluang $R(t_p)$) dan siklus kegagalan sepanjang $E[T|T<t_p] + T_f$ (peluang $1-R(t_p)$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selang udara kompresor diganti setelah berumur 30 hari kerja sejak pemasangan terakhir, baik pemasangan itu berasal dari PM maupun penggantian darurat. Latihan: gambar garis waktu 3 siklus berturut-turut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pelacakan barcode/RFID gudang secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan perbandingan langsung terhadap block replacement pada Bab 7. Sumber: [S4] Aptisi ATT (2022); [S9] SigmaXL (2026).</p>
  <h4>Kesalahan umum</h4><p>Tidak mereset tanggal jatuh tempo setelah terjadi penggantian darurat sehingga komponen baru langsung diganti lagi sebulan kemudian.</p>
  </details>

  <details>
  <summary><h3>B. Formulasi Laju Biaya dan Ketersediaan pada Age Replacement</h3></summary>
  <p><strong>Catatan:</strong> Menghitung interval umur optimal $t_p^*$ yang meminimalkan biaya per satuan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel evaluasi numerik fungsi biaya $C(t_p)$ dari persamaan pembaruan umur.</p>
  <h4>Poin bahasan</h4><p>Fungsi biaya per satuan waktu: $C(t_p) = \dfrac{C_p R(t_p) + C_f(1 - R(t_p))}{\int_0^{t_p} R(t)\,dt + T_p R(t_p) + T_f(1 - R(t_p))}$; peran waktu ganti preventif $T_p$ dan waktu henti gagal $T_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C(t_p)$: laju biaya per satuan waktu siklus umur; $R(t_p)$: reliabilitas pada umur $t_p$; $\int_0^{t_p} R(t)\,dt$: ekspektasi umur operasi tercapai sebelum $t_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah numerik (spreadsheet): tabulasi $t_p$ dalam kelipatan tetap; hitung $R(t_p)=e^{-(t_p/\eta)^\beta}$, integral kumulatif trapesium $\int_0^{t_p} R(t)\,dt$, pembilang biaya, penyebut panjang siklus, lalu pilih $t_p^*$ dengan $C(t_p)$ minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh spreadsheet: evaluasi <em>mechanical seal</em> pompa sentrifugal P-204 dengan parameter Weibull ($\beta=2{,}0$, $\eta=4.000$ jam), biaya PM terencana $C_p=\text{Rp}2{,}5$ juta, biaya korektif darurat $C_f=\text{Rp}12{,}0$ juta, durasi PM $T_p=4$ jam, dan durasi perbaikan darurat $T_f=14$ jam (dengan $E[\text{siklus}]=\int_0^{t_p} R(t)\,dt + T_p R(t_p) + T_f[1-R(t_p)]$). Evaluasi <em>grid</em> kandidat: $t_p=1.200$ jam ($R=0{,}9139$; $E[\text{siklus}]=1.169{,}8$ jam; $C(t_p)=\text{Rp}2.836/\text{jam}$); $t_p=1.600$ jam ($R=0{,}8521$; $E[\text{siklus}]=1.524{,}1$ jam; $C(t_p)=\text{Rp}2.562/\text{jam}$); $t_p=2.000$ jam ($R=0{,}7788$; $E[\text{siklus}]=1.851{,}3$ jam; $C(t_p)=\text{Rp}2.485/\text{jam}$); $t_p=2.400$ jam ($R=0{,}6977$; $E[\text{siklus}]=2.147{,}6$ jam; $C(t_p)=\text{Rp}2.501/\text{jam}$); dan $t_p=3.000$ jam ($R=0{,}5698$; $E[\text{siklus}]=2.529{,}3$ jam; $C(t_p)=\text{Rp}2.604/\text{jam}$). Titik minimum numerik berada pada $t_p^*\approx 2.100$ jam ($\text{Rp}2.483/\text{jam}$). Latihan: naikkan $C_f$ menjadi $\text{Rp}18{,}0$ juta pada lembar kerja dan verifikasi bahwa optimum bergeser turun ke $t_p^*\approx 1.650$ jam ($\text{Rp}3.144/\text{jam}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan integral Gamma tak lengkap secara analitik tertutup.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan parameter Weibull dan rasio biaya $C_p/C_f$ dari Bab 6. Sumber: [S4] Aptisi ATT (2022); [S9] SigmaXL (2026).</p>
  <h4>Kesalahan umum</h4><p>Melupakan waktu henti $T_p$ dan $T_f$ di penyebut pada aset produksi kontinyu dengan siklus umur sangat pendek.</p>
  </details>

  <details>
  <summary><h3>C. Maksimasi Availability Operasional vs Minimasi Biaya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa interval untuk uptime tertinggi bisa berbeda dari interval untuk biaya terendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan titik optimum berbasis biaya $C(t_p)$ dan berbasis ketersediaan inheren $A(t_p)$.</p>
  <h4>Poin bahasan</h4><p>Fungsi ketersediaan siklus: $A(t_p) = \dfrac{\int_0^{t_p} R(t)\,dt}{\int_0^{t_p} R(t)\,dt + T_p R(t_p) + T_f(1 - R(t_p))}$; trade-off pada lini bottleneck pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>$A(t_p)$: ketersediaan inheren jangka panjang sebagai rasio waktu operasi rata-rata terhadap panjang siklus total (operasi ditambah waktu henti $T_p$ dan $T_f$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi paralel: plot $C(t_p)$ dan $1-A(t_p)$ pada sumbu $t_p$ yang sama; pilih kompromi jika mesin adalah bottleneck berprofit tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lini pengemasan utama, memperpendek interval dari 90 ke 75 hari menaikkan biaya suku cadang sedikit namun menurunkan downtime tak terduga sehingga ketersediaan naik. Latihan: bandingkan dua skenario rasio $T_f/T_p$.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran ketersediaan sistem seri-paralel penuh dibahas di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengambilan keputusan pada tinjauan aset kritis Bab 15. Sumber: [S4] Aptisi ATT (2022); [S9] SigmaXL (2026).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus biaya minimum untuk lini bottleneck tanpa memperhitungkan nilai marjinal output per jam.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria Memilih Age Replacement vs Block Replacement</h3></summary>
  <p><strong>Catatan:</strong> Memberikan matriks keputusan operasional untuk menentukan kebijakan paling sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kebijakan blok atau umur berdasarkan biaya administrasi, keseragaman unit, dan biaya downtime.</p>
  <h4>Poin bahasan</h4><p>Perbandingan 5 dimensi: pemborosan sisa umur (blok lebih tinggi), kompleksitas administrasi CMMS (umur lebih tinggi), koordinasi shutdown (blok unggul), biaya setup (blok unggul), dan risiko infant mortality.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks pemilihan kebijakan: perbandingan <em>age replacement</em> vs <em>block replacement</em> pada lima dimensi (sisa umur terbuang, administrasi CMMS, koordinasi shutdown, biaya setup, risiko <em>infant mortality</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan ringkas: pilih <strong>age replacement</strong> untuk aset mahal/kritis tunggal berdata baik; pilih <strong>block replacement</strong> untuk komponen murah dalam jumlah banyak yang mudah diganti serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gearbox utama turbin menggunakan age replacement berbasis jam jalan, sedangkan 50 filter panel HVAC menggunakan block replacement kuartalan. Latihan: petakan 6 jenis komponen pabrik ke kebijakan terbaik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas inspeksi berbasis kondisi (Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan model matematis Bab 6–8 sebelum masuk konsolidasi eksekusi Bab 9–12. Sumber: [S9] SigmaXL (2026); [S3] MetricGate (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan age replacement pada ratusan komponen kecil sehingga beban administrasi pelacakan melebihi penghematan suku cadang.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan Multi-Mode Kegagalan dalam Kebijakan Umur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menetapkan interval saat satu unit memiliki beberapa mode aus independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi mode penggerak dominan (<em>governing mode</em>) saat satu komponen tunduk pada lebih dari satu mekanisme aus.</p>
  <h4>Poin bahasan</h4><p>Konsep sistem seri multi-mode; peluang bertahan total $R_{\text{tot}}(t)=\prod R_i(t)$; peluang gagal akibat mode $i$ sebelum $t$ ($G_i(t)$).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{tot}}(t)=\prod R_i(t)$: reliabilitas sistem seri multi-mode independen; $G_i(t)$: peluang gagal akibat mode $i$ sebelum waktu $t$; $C_{fi}$: biaya kegagalan khusus mode $i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila tiap mode $i$ punya biaya gagal berbeda $C_{fi}$, laju biaya diperluas menjadi $[C_p R_{\text{tot}}(t)+\sum C_{fi} G_i(t)]/\int_0^t R_{\text{tot}}(u)\,du$. Mode dengan laju bahaya tertinggi mendominasi keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan memiliki mode aus kelelahan (6.000 jam) dan pengerasan seal (4.000 jam); bila tidak terpisah, interval penggantian perakitan mengikuti mode paling kritis. Latihan: hitung $R_{\text{tot}}(t)$ untuk dua mode Weibull independen.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan ketergantungan antar-mode dengan kopula di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali temuan competing risks Bab 6C ke keputusan penggantian nyata. Sumber: [S9] SigmaXL (2026).</p>
  <h4>Kesalahan umum</h4><p>Memilih interval dari mode paling lambat padahal mode lain sudah memicu kegagalan jauh sebelumnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Optimasi Inspeksi dan Strategi Delay-Time</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara meminimalkan total biaya perawatan untuk komponen yang kerusakannya didahului tanda peringatan fisik.</p>
  <details>
  <summary><h3>A. Konsep Delay-Time: Dari Cacat Awal ($u$) hingga Kegagalan ($h$)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan jeda waktu antara munculnya tanda kerusakan dan terjadinya gangguan fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan waktu tunggu cacat (delay time $h$) dari interval P-F deterministik.</p>
  <h4>Poin bahasan</h4><p>Definisi waktu kedatangan cacat $u$ dan delay time $h$; skenario cacat terdeteksi pada inspeksi ke-$k$ vs terlanjur gagal di antara dua inspeksi; keunggulan model stokastik saat $h$ bervariasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Delay time</em> ($h$): selang waktu acak sejak cacat fisik awal muncul pada waktu $u$ hingga berubah menjadi kegagalan fungsional pada waktu $u+h$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika inspeksi dilakukan setiap $T$, cacat yang muncul dengan delay time $h < T$ berisiko tinggi lolos menjadi kegagalan mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak halus poros yang berkembang menjadi patah dalam 10–30 hari memiliki distribusi delay time acak yang menentukan seberapa sering inspeksi diperlukan. Latihan: gambarkan 3 skenario cacat lolos vs tertangkap.</p>
  <h4>Batas Cakupan</h4><p>Analisis data getaran dan citra termal tetap berada di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan praktis P-F Bab 5B dengan optimasi kuantitatif inspeksi. Sumber: [S3] MetricGate (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh cacat selalu tumbuh dengan kecepatan tetap sehingga satu inspeksi terlewat langsung berujung bencana.</p>
  </details>

  <details>
  <summary><h3>B. Trade-Off Biaya Inspeksi vs Risiko Cacat Lolos</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik keseimbangan antara frekuensi inspeksi dan biaya kegagalan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total ekspektasi biaya per siklus untuk membandingkan beberapa opsi interval inspeksi.</p>
  <h4>Poin bahasan</h4><p>Biaya satu kali inspeksi ($C_i$), biaya perbaikan dini saat ditemukan ($C_d$), dan biaya kegagalan bila lolos ($C_f$); syarat $C_i \ll C_f$ dan $C_d < C_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_i$: biaya satu kali inspeksi; $C_d$: biaya perbaikan dini saat cacat tertangkap; $C_f$: biaya gagal mendadak bila cacat lolos; $\lambda$: laju kedatangan cacat; $P_{\text{lolos}}(T)$: peluang cacat lolos.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspektasi biaya sederhana per periode: $C(T) = C_i/T + \lambda [P_{\text{lolos}}(T) C_f + (1 - P_{\text{lolos}}(T)) C_d]$, dengan $\lambda$ laju kedatangan cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi mingguan menambah biaya $C_i$ namun menurunkan peluang cacat lolos dari 0,35 ke 0,08, menghemat ekspektasi kerugian. Latihan: bandingkan biaya total untuk interval 7, 14, dan 30 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi parameter distribusi delay time multivariat.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keputusan penyaringan tugas pada sesi PMO Bab 15. Sumber: [S3] MetricGate (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Melakukan inspeksi harian berbiaya tinggi untuk mode kegagalan yang biaya perbaikan mendadaknya sangat murah.</p>
  </details>

  <details>
  <summary><h3>C. Inspeksi Saat Mesin Beroperasi (Online) vs Berhenti (Offline)</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan cakupan pemantauan tanpa mengorbankan jam produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memindahkan tugas inspeksi yang aman dari kategori offline ke online tanpa menurunkan kualitas deteksi.</p>
  <h4>Poin bahasan</h4><p>Kriteria keselamatan inspeksi online (tanpa membuka pelindung berputar atau paparan tegangan); penggunaan jendela inspeksi, termografi luar panel, inspeksi visual cepat; pemisahan tugas yang benar-benar butuh stop.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Online inspection</em>: pemeriksaan kondisi dari luar batas aman tanpa menghentikan mesin; <em>offline inspection</em>: pemeriksaan yang menuntut penghentian dan isolasi energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: daftar tugas offline → periksa apakah cacat terdeteksi dari luar dengan aman → modifikasi titik ukur/alat bantu → pindahkan ke rute mingguan online.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memeriksa suhu rumah bantalan dengan termometer inframerah dan level oli lewat <em>sight glass</em> dilakukan saat operasi normal sehingga waktu henti turun. Latihan: pilih 5 item checklist offline untuk dikonversi ke online.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur keselamatan kerja bertegangan tinggi (Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Mengurangi beban waktu henti yang harus dijadwalkan saat outage Bab 10. Sumber: [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Memaksa operator membuka pengaman mesin yang berputar hanya demi menghindari penghentian produksi.</p>
  </details>

  <details>
  <summary><h3>D. Perancangan Rute Inspeksi (PM Inspection Route)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa aset berdekatan menjadi satu perjalanan inspeksi yang efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan rute inspeksi harian atau mingguan untuk menekan waktu jalan teknisi.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan geografis/lantai; pemisahan rute berdasarkan status mesin dan kualifikasi disiplin; pencatatan anomali ringkas (meter/batas terima); standar durasi 60–90 menit per rute.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PM inspection route</em>: penggabungan titik periksa beberapa aset berdekatan dalam satu zona geografis ke satu jadwal perjalanan terurut berdurasi 60–90 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pembuatan rute: (1) satu zona fisik; (2) semua aset dalam status jalan seragam; (3) estimasi langkah terukur maksimal 15–25 titik per rute; (4) mekanisme tindak lanjut cepat bila ditemukan anomali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggabungkan 18 pompa area utilitas lantai 1 ke satu rute harian 45 menit menggantikan 18 work order terpisah yang membebani administrasi. Latihan: rancang rute mingguan untuk 10 aset gedung utilitas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi rute mobile CMMS secara perangkat lunak (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Meningkatkan efisiensi jam orang yang diukur pada jadwal Bab 11–12. Sumber: [S6] Fluke (2026); [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Mencampur pemeriksaan ruang boiler lantai dasar dan menara pendingin atap dalam satu rute sehingga waktu jalan habis di tangga.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria Tindak Lanjut dari Temuan Inspeksi (Follow-Up WO)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap kelainan yang ditemukan dalam rute PM benar-benar diolah menjadi perbaikan terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan matriks prioritas tindak lanjut (P1 darurat, P2 mendesak, P3 terjadwal, P4 minor) untuk temuan inspeksi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tugas inspeksi dari perbaikan besar; pencatatan kondisi aktual (bukan sekadar centang OK); pengaitan tiket lanjutan ke aset induk; umpan balik untuk penyesuaian interval.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Follow-up WO</em>: tiket perbaikan korektif terencana yang lahir dari temuan di luar batas terima saat inspeksi rute, diprioritaskan P1–P4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur tindak lanjut: temuan di luar batas terima → buat <em>corrective work request</em> dengan kode prioritas → planner siapkan suku cadang & estimasi jam → masukkan ke jadwal mingguan (kecuali bahaya K3 langsung).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rembesan oli ringan pada gasket pompa diberi prioritas P3 untuk diperbaiki pada jendela PM kuartalan, bukan ditambal seadanya di tengah rute. Latihan: beri kode prioritas pada 6 contoh temuan lapangan.</p>
  <h4>Batas Cakupan</h4><p>Alur kerja detail sistem work order CMMS dibahas pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rute PM dengan stabilitas jadwal mingguan Bab 12. Sumber: [S1] EN 13306; [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan temuan kecil di luar lingkup tanpa pencatatan sehingga riwayat kerusakan aset hilang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Konsolidasi Tugas PM dalam Satu Jendela Penghentian (Outage)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik pengemasan (bundling) tugas PM lintas disiplin untuk memaksimalkan pekerjaan dalam satu kali henti terencana.</p>
  <details>
  <summary><h3>A. Prinsip Opportunity Maintenance dan Pengemasan Tugas</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan beberapa tugas yang sama-sama menuntut mesin berhenti agar kehilangan produksi ditekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi tugas PM yang memiliki kesamaan kebutuhan isolasi atau penghentian produksi untuk digabung dalam satu jendela.</p>
  <h4>Poin bahasan</h4><p>Konsep setup cost sharing; kriteria kompatibilitas tugas (status LOTO sama, area akses sama, tidak saling menghalangi ruang kerja); perbedaan bundling penuh vs parsial.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Opportunity maintenance / bundling</em>: penyatuan tugas yang menuntut status isolasi serupa dalam satu jendela henti; $\Delta D = \sum d_i - d_{\text{bundled}}$: penghematan total durasi henti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio penghematan henti: $\Delta D = \sum d_i - d_{\text{bundled}}$. Penggabungan layak secara operasional apabila durasi paralel mengurangi total waktu henti lini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembersihan kondensor, penggantian seal pompa sirkulasi, dan kalibrasi sensor suhu dilakukan bersama dalam penghentian 1 shift alih-alih 3 kali stop terpisah. Latihan: petakan 8 tugas ke dalam 2 paket outage.</p>
  <h4>Batas Cakupan</h4><p>Manajemen proyek turnaround skala besar kilang (puluhan hari) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pemicu Bab 4 dan menjadi input langsung jadwal tahunan Bab 11. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan tugas yang membutuhkan kondisi berlawanan (satu perlu uji jalan panas, satu perlu dingin terkunci).</p>
  </details>

  <details>
  <summary><h3>B. Penyelarasan Harmonisasi Interval ke Kelipatan Bersama</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan interval beberapa tugas agar jatuh pada tanggal penghentian yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih basis kelipatan harmonik (misal 1–3–6–12 bulan) supaya paket tugas berulang rapi sepanjang tahun.</p>
  <h4>Poin bahasan</h4><p>Harmonik interval (mingguan → 4 mingguan → 12 mingguan → 24 mingguan → 52 mingguan); <em>nested PM hierarchy</em> (paket B mencakup A, paket C mencakup A dan B); toleransi penarikan/pengunduran jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Nested PM hierarchy</em>: struktur paket interval harmonik (1–3–6–12 bulan) di mana paket periode panjang mencakup seluruh isi paket periode pendek tanpa duplikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan <em>nesting</em>: setiap paket periode panjang menampung seluruh langkah periode pendek tanpa menduplikasi pekerjaan (misal tugas kuartalan mencakup bulanan ditambah item khusus kuartalan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian saringan 10 minggu dan pengencangan baut 12 minggu diselaraskan ke 12 minggu (atau 8/12) agar selalu jatuh pada shutdown kuartalan. Latihan: susun kalender nesting 52 minggu untuk 4 interval berbeda.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan sensitivitas biaya tetap mengacu pada Bab 7C.</p>
  <h4>Keterkaitan</h4><p>Mencegah tabrakan beban kerja berulang yang merusak jadwal tahunan Bab 11. Sumber: [S1] Optruss EN 13306 Glossary (2026).</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan PM 30 hari dan PM 90 hari secara terpisah sehingga pada bulan ke-3 dua work order ganda muncul untuk aset yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Koordinasi Lintas Disiplin (Mekanik, Listrik, Instrumentasi)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur urutan eksekusi paralel tanpa konflik ruang kerja maupun keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan kerja sederhana berbasis ketergantungan (predecessor/successor) pada satu mesin yang sedang berhenti.</p>
  <h4>Poin bahasan</h4><p>Titik temu isolasi energi tunggal; pembagian zona kerja aman; urutan kritikal (isolasi → bongkar → inspeksi → rakit → uji tanpa beban → serah terima operasi); pengurangan waktu tunggu antar-regu.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Critical path</em>: rangkaian aktivitas berurutan dengan durasi terpanjang yang menentukan batas minimum penghentian produksi pada koordinasi lintas disiplin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan paket outage: (1) tetapkan <em>critical path</em> durasi terpanjang; (2) tempatkan tugas disiplin lain secara paralel di jendela aman; (3) tentukan titik koordinasi uji bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mekanik mengganti bantalan pompa (4 jam), teknisi listrik memeriksa tahanan isolasi motor (1,5 jam) dan instrumentasi mengkalibrasi transmitter tekanan (1 jam) secara paralel. Latihan: hitung penghematan jam stop dari diagram batang sederhana.</p>
  <h4>Batas Cakupan</h4><p>Rincian keselamatan kerja ketenagalistrikan di luar cakupan (Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menunjang eksekusi kerja terencana yang diukur pada Bab 12. Sumber: [S6] Fluke (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan lima teknisi dari tiga disiplin di ruang panel sempit pada jam yang sama tanpa urutan akses.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun Paket Outage Berbasis Window Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan ruang lingkup paket PM dengan durasi penghentian yang diizinkan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas muat pekerjaan (<em>scope freeze</em>) berdasarkan ketersediaan jam kerja dan panjang jendela henti.</p>
  <h4>Poin bahasan</h4><p>Aturan kapasitas (alokasi 80–85% jam tersedia untuk pekerjaan pasti, sisakan 15–20% cadangan temuan tak terduga); daftar tugas cadangan (<em>fill-in work</em>); tenggat kunci lingkup sebelum eksekusi.</p>
  <h4>Definisi &amp; notasi</h4><p>$H_{\text{maks}}$: kapasitas jam orang efektif dalam satu jendela outage; $n_{\text{teknisi}}$: jumlah personel; $D_{\text{window}}$: panjang jendela (jam); $\eta_{\text{efektif}}$: faktor efisiensi lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitas paket: $H_{\text{maks}} = n_{\text{teknisi}} \times D_{\text{window}} \times \eta_{\text{efektif}}$, dengan faktor efisiensi lapangan realistis (memperhitungkan persiapan, LOTO, dan pembersihan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jendela stop 8 jam dengan 3 teknisi mekanik dan efisiensi 0,75 menghasilkan kapasitas efektif 18 jam orang; lingkup dibatasi maksimal 15 jam orang agar 3 jam siap menyerap temuan. Latihan: hitung paket untuk jendela 6 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi jadwal produksi induk pabrik (MPS/MRP).</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan penyusunan kalender tahunan Bab 11. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengisi 100% durasi penghentian tanpa ruang bernapas sehingga satu baut macet menyebabkan keterlambatan startup lini.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi Pasca-Outage dan Umpan Balik Paket Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menangkap pelajaran lapangan segera setelah mesin beroperasi kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memimpin tinjauan singkat 30 menit pasca-outage untuk menyempurnakan estimasi waktu dan daftar suku cadang paket berikutnya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan durasi rencana vs aktual; keterlambatan akibat suku cadang atau akses; temuan cacat baru yang perlu dimasukkan ke paket masa depan; pembaruan langsung instruksi kerja.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Post-outage review</em>: evaluasi terstruktur pasca-eksekusi untuk merekam deviasi durasi ($>20\%$), hambatan tunggu, dan penyempurnaan instruksi kerja siklus berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga pertanyaan evaluasi: (1) pekerjaan mana yang meleset $>20\%$ dari estimasi; (2) hambatan tunggu apa yang dapat dieliminasi; (3) bagian mana yang tidak perlu dibongkar lagi pada siklus berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembongkaran penukar panas memakan waktu 2 jam lebih lama akibat baut korosif tanpa cairan penetrasi; bahan dan 30 menit persiapan langsung ditambahkan ke job plan. Latihan: buat format lembar evaluasi 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Analisis akar masalah kegagalan mesin pasca-startup dibahas di rumpun FMEA/RCA.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus outage dan mengalirkan perbaikan langsung ke Bab 15. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menutup work order segera tanpa catatan penyimpangan sehingga kesalahan estimasi terulang di setiap shutdown.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Penjadwalan PM Tahunan dan Perataan Beban Kerja (Leveling)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang kalender perawatan 52 minggu yang seimbang agar tidak terjadi lonjakan jam orang atau bentrokan musim produksi.</p>
  <details>
  <summary><h3>A. Membangun Master Kalender PM 52 Minggu</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh kewajiban PM tahunan ke dalam tampilan mingguan yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan distribusi jam orang PM per minggu selama satu tahun penuh untuk mendeteksi puncak beban.</p>
  <h4>Poin bahasan</h4><p>Baris aset/paket tugas, kolom minggu M01–M52; pencatatan tanggal merah, musim puncak produksi, dan jadwal shutdown terencana; agregasi jam per disiplin (mekanik, listrik, instrumen).</p>
  <h4>Definisi &amp; notasi</h4><p>$H_w$: total beban jam orang terjadwal pada minggu ke-$w$; $K_w$: kapasitas bersih regu pada minggu tersebut; puncak beban ditandai saat $H_w > 0{,}85 K_w$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total jam mingguan: $H_w = \sum_{i \in w} h_i$ dibandingkan terhadap kapasitas bersih regu $K_w$. Puncak beban ditandai apabila $H_w > 0{,}85 K_w$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh tugas tahunan dan kuartalan pabrik pengemasan menumpuk di minggu ke-13 (180 jam) padahal kapasitas mekanik hanya 120 jam/minggu. Latihan: susun tabel beban 12 minggu dari daftar 8 tugas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemrograman linier penjadwalan otomatis.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi teknik perataan beban kerja pada Bab 11B. Sumber: [S6] Fluke (2026); [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh PM bulanan/tahunan jatuh pada tanggal 1 setiap bulan sehingga hari kerja pertama selalu kewalahan.</p>
  </details>

  <details>
  <summary><h3>B. Teknik Resource Leveling dan Pergeseran Tanggal Awal</h3></summary>
  <p><strong>Catatan:</strong> Meratakan puncak beban mingguan dengan menyebar tanggal mulai siklus tanpa mengubah interval.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memindahkan tanggal mulai (<em>offset</em>) tugas-tugas yang fleksibel agar kurva jam orang mendatar sepanjang tahun.</p>
  <h4>Poin bahasan</h4><p>Staggering beban antar-lini atau antar-unit serupa (misal pompa A minggu 1, pompa B minggu 2); prioritas penguncian tugas statutori dan shutdown tetap; penggunaan jendela toleransi $\pm 10\%$ untuk pergeseran kecil.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Resource leveling / staggering</em>: perataan kurva beban tahunan dengan menggeser tanggal mulai (<em>offset</em>) tugas fleksibel tanpa mengubah interval teknisnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur leveling: (1) kunci tugas fixed/statutori; (2) urutkan beban dari minggu terpadat; (3) geser tugas floating/non-kritis ke minggu dengan beban terendah hingga selisih puncak–lembah $<20\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4 unit pendingin (chiller) yang sebelumnya diservis serentak di minggu ke-1 digeser ke minggu 1, 4, 7, dan 10 sehingga beban teknisi HVAC stabil. Latihan: ratakan beban 4 minggu yang awalnya [160, 60, 60, 120] jam.</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan kru harian dan lembur dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan rasio kepatuhan PM tanpa menambah jumlah personel. Sumber: [S1] Optruss EN 13306 Glossary (2026).</p>
  <h4>Kesalahan umum</h4><p>Menggeser tanggal tugas statutori untuk meratakan beban padahal tenggat hukumnya tidak boleh mundur.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan Kapasitas Bersih Tim Perawatan (Net Available Hours)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jam kerja realistis yang tersedia untuk PM setelah dikurangi aktivitas non-tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitas bersih mingguan tiap disiplin dengan memperhitungkan cuti, pelatihan, rapat, dan cadangan reaktif.</p>
  <h4>Poin bahasan</h4><p>Jam kotor dibayar (<em>gross paid hours</em>); pengurang tetap (istirahat, briefing K3, pelatihan, cuti); cadangan pekerjaan darurat/reaktif (target $<15\%$–$20\%$ pada program matang).</p>
  <h4>Definisi &amp; notasi</h4><p>$K_{\text{bersih}}$: jam kerja bersih mingguan tersedia; $N_{\text{tek}}$: jumlah teknisi; $H_{\text{shift/mgg}}$: jam kotor per teknisi; $f_{\text{absen}}, f_{\text{non-WO}}, f_{\text{reaktif}}$: fraksi pengurang jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>$K_{\text{bersih}} = N_{\text{tek}} \times H_{\text{shift/mgg}} \times (1 - f_{\text{absen}} - f_{\text{non-WO}})$, lalu alokasi PM & terjadwal $= K_{\text{bersih}} \times (1 - f_{\text{reaktif}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 mekanik × 40 jam = 200 jam kotor; dikurangi 15% cuti/briefing/pelatihan menjadi 170 jam bersih; dikurangi 20% cadangan darurat menjadi 136 jam efektif untuk jadwal terencana. Latihan: hitung untuk regu 4 teknisi listrik.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran wrench time lapangan dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas atas realistis saat menyusun jadwal 52 minggu Bab 11A. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan 100% jam kerja kotor untuk PM sehingga satu hari cuti sakit langsung menggagalkan seluruh jadwal.</p>
  </details>

  <details>
  <summary><h3>D. Menyeimbangkan Tugas PM dengan Pekerjaan Korektif Terencana</h3></summary>
  <p><strong>Catatan:</strong> Memastikan PM tidak memakan seluruh ruang sehingga tiket perbaikan backlog terbengkalai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi porsi jam bersih mingguan secara proporsional antara PM, PdM, dan backlog korektif terencana.</p>
  <h4>Poin bahasan</h4><p>Porsi ideal program matang: PM terjadwal, tindak lanjut PdM, korektif terencana (backlog siap kerja), dan buffer darurat kecil; pencegahan pertumbuhan backlog tak terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Alokasi kapasitas: pembagian jam bersih mingguan di antara $H_{\text{PM/statutori}}$, $H_{\text{PdM}}$, dan $H_{\text{korektif terencana}}$ agar backlog tetap terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan alokasi mingguan: $\text{Kapasitas Terjadwal} = H_{\text{PM/statutori}} + H_{\text{PdM}} + H_{\text{korektif terencana}} \le K_{\text{tersedia}}$. PM tidak boleh ditunda terus demi pekerjaan korektif non-darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 136 jam efektif, 45 jam dialokasikan untuk PM rutin, 25 jam untuk inspeksi/PdM, dan 66 jam untuk penyelesaian backlog terencana. Latihan: susun pembagian jam untuk pabrik dengan backlog naik.</p>
  <h4>Batas Cakupan</h4><p>Definisi operasional siap-kerja dan ukuran backlog minggu-kru mengikuti Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menjaga keseimbangan program perawatan antara pencegahan dan pemulihan. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Terus-menerus membatalkan PM untuk mengejar pekerjaan korektif ringan yang sebenarnya bisa menunggu.</p>
  </details>

  <details>
  <summary><h3>E. Penyesuaian Kalender Tahunan terhadap Rencana Produksi Musiman</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan perawatan besar saat permintaan pasar rendah atau pergantian musim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengintegrasikan kalender libur pabrik dan proyeksi volume produksi tahunan ke jadwal PM utama.</p>
  <h4>Poin bahasan</h4><p>Identifikasi musim sepi (<em>low season</em>) untuk overhaul besar; larangan penghentian besar saat puncak penjualan (<em>blackout dates</em>); tinjauan ulang kalender setiap kuartal bersama manajer produksi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Blackout dates</em>: periode puncak permintaan produksi yang dilarang untuk penghentian overhaul besar; <em>low season</em>: jendela utama pemeliharaan tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist sinkronisasi: (1) petakan bulan puncak dan landai produksi; (2) kunci jendela <em>overhaul</em> di bulan landai; (3) siapkan tugas online pengganti selama bulan puncak; (4) tanda tangani kesepakatan jadwal bersama operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik minuman memadatkan overhaul lini pengisian di bulan pasca-libur panjang ketika stok gudang cukup untuk menopang penghentian 3 hari. Latihan: tandai <em>blackout dates</em> pada template 12 bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen kapasitas produksi atau perencanaan penjualan (S&OP).</p>
  <h4>Keterkaitan</h4><p>Menutup fase perencanaan tahunan dan masuk ke eksekusi mingguan Bab 12. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan shutdown overhaul pada kuartal tertinggi permintaan sehingga ditolak sepihak oleh departemen produksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Eksekusi Harian, Kepatuhan Jadwal, dan Penanganan PM Terlambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas disiplin eksekusi mingguan hingga penutupan pekerjaan agar rencana tahunan benar-benar terjadi di lantai pabrik.</p>
  <details>
  <summary><h3>A. Mekanisme Penguncian Jadwal Mingguan (Weekly Schedule Freeze)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stabilitas pelaksanaan dengan mengunci daftar PM sebelum minggu kerja dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan alur penerbitan, koordinasi operasi, dan penguncian jadwal mingguan pada batas waktu yang disepakati.</p>
  <h4>Poin bahasan</h4><p>Pertemuan koordinasi jadwal (planner, supervisor perawatan, supervisor operasi); konfirmasi kesiapan izin akses mesin dan suku cadang; aturan perubahan pasca-penguncian (<em>break-in approval</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Weekly schedule freeze</em>: penguncian resmi daftar pekerjaan terjadwal pada H-2 sebelum minggu eksekusi; <em>break-in work</em>: pekerjaan mendesak yang menyela jadwal terkunci.</p>
  <h4>Rumus &amp; prosedur</h4><p>Timeline mingguan: H-3 verifikasi suku cadang dan izin; H-2 rapat penguncian jadwal bersama operasi; H0 eksekusi sesuai hari; H+1 rekap kepatuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan jadwal setelah Jumat pukul 14.00 hanya diizinkan oleh manajer perawatan untuk kerusakan darurat keselamatan atau penghentian lini utama. Latihan: susun SOP penguncian jadwal 5 langkah.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan KPI schedule compliance dan break-in work dijelaskan di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung operasional antara kalender tahunan Bab 11 dan pelaksanaan lapangan. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengubah jadwal setiap pagi saat briefing sehingga teknisi terus bekerja secara reaktif tanpa persiapan alat.</p>
  </details>

  <details>
  <summary><h3>B. Aturan Jendela Toleransi Eksekusi (Aturan 10% Interval)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara objektif kapan suatu tugas PM dinilai selesai tepat waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan batas toleransi $\pm 10\%$ (atau aturan korporat setara) secara konsisten di semua kelas interval.</p>
  <h4>Poin bahasan</h4><p>Jendela kepatuhan (grace period): PM bulanan (30 hari) $\pm 3$ hari; kuartalan (90 hari) $\pm 9$ hari; tahunan (365 hari) $\pm 36$ hari (atau 1 bulan); pengecualian tegas untuk inspeksi regulasi (tidak boleh melewati tanggal kedaluwarsa).</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela kepatuhan (<em>compliance window</em>): batas toleransi waktu $\pm 0{,}1T$ di sekitar tanggal jatuh tempo $t_{\text{due}}$ untuk menilai status selesai tepat waktu (dikecualikan untuk tugas statutori).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kepatuhan: $\text{Patuh} \iff (t_{\text{due}} - 0{,}1T) \le t_{\text{selesai}} \le (t_{\text{due}} + 0{,}1T)$. Tugas yang diselesaikan terlalu dini di luar jendela juga dapat mengindikasikan pemborosan interval.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PM mingguan 7 hari punya toleransi kurang dari 1 hari; PM 14 hari punya jendela $\pm 1{,}4$ hari. Latihan: tentukan apakah 6 tanggal penyelesaian PM tercatat patuh atau terlambat.</p>
  <h4>Batas Cakupan</h4><p>Target tolok ukur SMRP $\ge 90\%$ (aset A $\ge 95\%$) dirujuk konsisten dari Bab 1E.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar audit kepatuhan PM Bab 16 dan evaluasi KPI Buku 25. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan PM tahunan dua bulan lebih awal hanya untuk mengejar angka kepatuhan bulanan.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur Penundaan Resmi (PM Deferral) dan Analisis Risiko</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan penundaan PM agar tidak menjadi kebiasaan tanpa tinjauan teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun mekanisme persetujuan penundaan berjenjang berdasarkan kelas kekritisan aset.</p>
  <h4>Poin bahasan</h4><p>Formulir permohonan tunda (alasan, risiko sementara, tindakan mitigasi, tanggal jatuh tempo baru maksimal); persetujuan berbeda untuk aset A vs aset C; larangan tunda sepihak pada tugas K3/statutori.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PM deferral</em>: penundaan resmi berbatas waktu terhadap tugas PM yang disertai analisis risiko tertulis, langkah mitigasi sementara, dan persetujuan berjenjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan batas: aset A hanya boleh ditunda maksimal 1 siklus jendela toleransi dengan persetujuan manajer pabrik dan inspeksi pengaman sementara; penundaan kedua kali wajib memicu eskalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa umpan boiler kelas A tidak dapat dihentikan pada jadwal kuartalan akibat permintaan produksi darurat; diizinkan tunda 5 hari dengan syarat pengecekan vibrasi dan suhu harian oleh tim kondisi. Latihan: lengkapi formulir deferral untuk 2 kasus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem izin kerja (PTW) rinci yang diatur pada Buku 70.</p>
  <h4>Keterkaitan</h4><p>Mencegah penumpukan PM terlambat tak terkendali di Bab 12D. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menutup tugas PM yang tidak sempat dikerjakan dengan alasan 'selesai ditinjau' atau menghapus work order tanpa jejak.</p>
  </details>

  <details>
  <summary><h3>D. Strategi Pemulihan PM Terlambat (PM Backlog Recovery)</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan tunggakan PM secara realistis tanpa memicu kelelahan tim atau pengabaian keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilah tumpukan PM terlambat ke dalam kategori eksekusi segera, gabung siklus berikutnya, atau hapus sementara berbasis risiko.</p>
  <h4>Poin bahasan</h4><p>Triase tunggakan: (1) aset K3/statutori & kelas A (eksekusi prioritas); (2) tugas yang intervalnya sudah lewat lebih dari 1 periode (jangan kerjakan dua kali bertumpuk, cukup satu kali penuh + reset); (3) tinjau ulang tugas berbeban tinggi yang ternyata tidak bernilai.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Skip-double rule</em>: aturan pemulihan tunggakan di mana tugas periodik yang terlewat beberapa siklus cukup dikerjakan satu kali penuh lalu direset (bukan dieksekusi bertumpuk ganda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan <em>skip-double</em>: jika PM ganti oli bulanan terlewat 2 bulan, lakukan 1 kali penggantian menyeluruh sekarang (bukan 2 kali berurutan) dan catat deviasi kepatuhannya secara jujur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik memiliki 45 PM overdue; setelah triase, 12 item K3/A diselesaikan minggu ini, 20 item rutin digabung ke jadwal berikut, dan 13 item duplikat diusulkan untuk dievaluasi di PMO. Latihan: buat rencana pemulihan 4 minggu.</p>
  <h4>Batas Cakupan</h4><p>Pemangkasan permanen pustaka PM dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan disiplin eksekusi dengan umpan balik kesehatan jadwal Bab 16. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Menghukum tim tanpa memperbaiki penyebab akar keterlambatan (kurang suku cadang, tidak ada akses mesin, atau interval terlalu rapat).</p>
  </details>

  <details>
  <summary><h3>E. Penutupan Work Order PM dan Umpan Balik Kualitas Data</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap pelaksanaan PM menghasilkan catatan teknis berharga untuk optimasi masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelengkapan data wajib saat penutupan tiket PM (nilai ukur, kondisi temuan, jam aktual, suku cadang terpakai).</p>
  <h4>Poin bahasan</h4><p>Perbedaan status <em>completed</em> vs <em>technically closed</em>; pencatatan kondisi awal (<em>as-found</em>) dan akhir (<em>as-left</em>); verifikasi jam kerja aktual vs estimasi; foto atau nilai numerik batas terima.</p>
  <h4>Definisi &amp; notasi</h4><p><em>As-found</em>: kondisi terukur komponen sebelum disentuh/diperbaiki; <em>as-left</em>: kondisi akhir setelah servis; <em>technically closed</em>: status tutup lengkap beserta data ukur dan temuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist tutup PM: (1) seluruh baris pengukuran terisi angka nyata; (2) status <em>as-found</em> dicatat (baik/ada gejala/rusak ringan); (3) jam aktual dicatat; (4) suku cadang terpakai sesuai; (5) catatan saran perubahan instruksi bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi mencatat <em>as-found</em> ketebalan kampas rem 3,2 mm (batas ganti 2,0 mm) sehingga insinyur dapat memprediksi sisa umur tanpa membongkar ulang terlalu cepat. Latihan: evaluasi 5 contoh catatan tutup PM yang buruk dan perbaiki.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi field wajib di layar sistem CMMS dibahas pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemasok data utama bagi analisis optimasi Bab 6 dan audit efektivitas Bab 17. Sumber: [S1] Optruss EN 13306 Glossary (2026); [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Menutup 20 tiket PM sekaligus dengan tulisan seragam 'OK' tanpa angka pengukuran atau catatan kondisi aktual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Manajemen Suku Cadang Terkait PM dan Kitting</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan suku cadang hanya pada kebutuhan langsung eksekusi PM (BOM tugas, kitting, dan sinkronisasi waktu pesan), bukan rantai pasok gudang penuh.</p>
  <details>
  <summary><h3>A. Menautkan Bill of Materials (BOM) ke Tugas PM</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan setiap tugas PM dengan daftar suku cadang dan bahan habis pakai yang akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar material PM (PM kit list) mencakup nomor katalog, spesifikasi, kuantitas standar, dan status stok.</p>
  <h4>Poin bahasan</h4><p>Perbedaan komponen pasti ganti (seal, filter, O-ring, pelumas) vs komponen kontinjensi (cek bila aus); kode part unik; verifikasi ukuran sebelum pemesanan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PM kit list</em>: daftar suku cadang spesifik untuk satu tugas PM; item <em>Pasti</em> (selalu diganti tiap siklus) vs item <em>Kontinjensi</em> (hanya dipasang bila hasil inspeksi aus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format kit list: <code>Kode Tugas | Part No. | Deskripsi | Qty | Kategori (Pasti/Kontinjensi) | Lead Time</code>. Hanya item pasti ganti yang otomatis dipesan tiap siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PM servis kompresor 4.000 jam selalu mengikat 1 filter oli, 1 separator udara-oli, 2 filter udara, dan 20 L oli sintetis sebagai paket tetap. Latihan: buat kit list untuk PM pompa sentrifugal kuartalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur master gudang MRO dan ERP penuh (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengadaan tepat waktu pada Bab 13B dan kitting Bab 13C. Sumber: [S6] Fluke (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan ingatan teknisi untuk mencari suku cadang di pagi hari saat jadwal PM sudah dimulai.</p>
  </details>

  <details>
  <summary><h3>B. Sinkronisasi Lead Time Pengadaan dengan Tanggal Jatuh Tempo PM</h3></summary>
  <p><strong>Catatan:</strong> Memastikan material khusus tiba sebelum jadwal penguncian mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tanggal pemicu pemesanan (<em>order release date</em>) dari tanggal jatuh tempo PM dan lead time pemasok.</p>
  <h4>Poin bahasan</h4><p>Lead time pembelian + pengiriman + inspeksi masuk + buffer pengaman; pembedaan barang stok rutin vs barang pesan khusus (<em>non-stock direct buy</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{order}}$: tanggal pemicu pemesanan; $t_{\text{due}}$: jatuh tempo PM; $L_{\text{pemasok}}, L_{\text{buffer}}, L_{\text{kitting}}$: durasi pengadaan, penyangga risiko, dan persiapan paket (hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus tanggal pesan: $t_{\text{order}} = t_{\text{due}} - (L_{\text{pemasok}} + L_{\text{buffer}} + L_{\text{kitting}})$. Untuk proyeksi meter, gunakan $\hat{t}_{\text{due}}$ dari Bab 4B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gasket khusus ber-lead time 28 hari dengan buffer 7 hari dan kitting 3 hari wajib dipesan 38 hari sebelum jadwal shutdown. Latihan: tentukan tanggal pemesanan untuk 4 paket PM berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evaluasi pemasok strategis atau negosiasi kontrak pembelian penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan jadwal tahunan Bab 11 dengan kesiapan eksekusi Bab 12A. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan permintaan pembelian barang non-stok saat work order PM baru saja tercetak seminggu sebelum pelaksanaan.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur Kitting dan Staging Paket Suku Cadang PM</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan seluruh komponen dan bahan kerja dalam satu kotak berlabel sebelum hari eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur kitting H-3 hingga pengembalian sisa material yang rapi pasca-pekerjaan.</p>
  <h4>Poin bahasan</h4><p>Area staging khusus; label nomor WO, tag mesin, dan tanggal jadwal; pemeriksaan fisik kelengkapan dan masa kedaluwarsa (lem, pelumas, sealant); verifikasi sebelum penguncian jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kitting & staging</em>: pengemasan fisik seluruh suku cadang PM ke wadah berlabel nomor WO dan tag mesin pada area tunggu sebelum jadwal dikunci (H-3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kitting: (1) cocokkan kode part fisik dengan kit list; (2) periksa kondisi kemasan segel; (3) cantumkan daftar isi di luar wadah; (4) simpan di rak zona hari eksekusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh filter, gasket, dan baut pengganti untuk 6 PM minggu depan sudah dikemas dalam 6 kontainer berlabel pada Rabu sore. Latihan: susun daftar periksa audit rak staging mingguan.</p>
  <h4>Batas Cakupan</h4><p>Tata letak gudang skala besar dan otomatisasi AS/RS di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Langsung menekan waktu tunggu teknisi (mengangkat wrench time) saat pelaksanaan Bab 12. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan suku cadang tanpa reservasi sehingga komponen untuk PM kritis diambil duluan oleh perbaikan lain.</p>
  </details>

  <details>
  <summary><h3>D. Menjaga Akurasi Konsumsi dan Pengembalian Sisa Material PM</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembengkakan stok semu akibat pencatatan pemakaian yang asal-asalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan pengembalian barang tak terpakai dan pembaruan kuantitas standar kit list.</p>
  <h4>Poin bahasan</h4><p>Rekonsiliasi antara kuantitas yang diambil dan kuantitas yang benar-benar dipasang; pencatatan <em>unused return</em> ke gudang dengan referensi WO; revisi kit list bila berulang kali ada sisa.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Unused return</em>: pengembalian suku cadang tersegel yang tidak jadi dipasang dari lapangan kembali ke stok gudang dengan referensi nomor WO asal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika selama 3 siklus berturut-turut suatu item dalam kit list selalu dikembalikan utuh, pindahkan statusnya dari <code>Pasti</code> ke <code>Kontinjensi</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paket PM sebelumnya selalu menyiapkan 4 gasket padahal desain terbaru hanya membutuhkan 2; setelah rekonsiliasi 3 siklus, kit list dikoreksi menjadi 2 unit. Latihan: evaluasi 5 baris transaksi material PM.</p>
  <h4>Batas Cakupan</h4><p>Audit akuntansi nilai persediaan (FIFO/average cost) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung keakuratan data biaya $C_p$ pada model optimasi Bab 6D. Sumber: [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sisa baut dan pelumas menumpuk di loker teknisi sehingga tercatat habis di buku stok.</p>
  </details>

  <details>
  <summary><h3>E. Mengurangi Risiko Stockout Suku Cadang Kritis PM</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembatalan PM aset kelas A akibat keterlambatan suku cadang khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan daftar <em>PM-critical spares</em> yang memerlukan pengamanan stok minimum sederhana.</p>
  <h4>Poin bahasan</h4><p>Identifikasi item <em>single-source</em>, <em>long-lead</em>, dan berdampak langsung pada jadwal PM aset A; titik pemesanan ulang sederhana (<em>reorder point</em>) berbasis konsumsi PM tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{ROP}_{\text{PM}}$: titik pemesanan ulang khusus kebutuhan PM; $D_{\text{PM,tahunan}}$: pemakaian PM setahun; $L$: lead time (hari); $\text{SS}$: cadangan pengaman (<em>safety stock</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi sederhana kebutuhan PM: $\text{ROP}_{\text{PM}} = (D_{\text{PM,tahunan}}/365) \times L + \text{SS}$, dengan $\text{SS}$ cadangan pengaman untuk lonjakan kerusakan antara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elemen filter khusus kompresor dipakai 4 kali/tahun ($L=45$ hari) dengan permintaan rata-rata 0,5 unit selama lead time; titik pesan ulang ditetapkan minimal 2 unit agar 1 siklus PM dan 1 darurat terlindungi. Latihan: hitung ROP untuk 3 komponen.</p>
  <h4>Batas Cakupan</h4><p>Optimasi stok persediaan multi-lokasi dan EOQ korporat berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinasi suku cadang block replacement pada Bab 7E. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh barang habis pakai PM sama pentingnya sehingga anggaran terkuras pada item murah ber-lead time cepat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Perhitungan Sumber Daya, Keahlian, dan Peralatan Kerja PM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas estimasi jam orang, kualifikasi teknisi, dan kesiapan perkakas khusus agar eksekusi PM berjalan aman dan tepat durasi.</p>
  <details>
  <summary><h3>A. Metode Estimasi Jam Orang (Labor Estimation) yang Realistis</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar waktu kerja per tugas berdasarkan langkah kerja nyata, bukan tebakan kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun estimasi jam orang yang mencakup persiapan, eksekusi inti, pengujian, dan pembersihan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan <em>wrench time</em> aktual dari waktu perjalanan/LOTO/persiapan; penggunaan waktu historis rata-rata (<em>median</em>) dari 5+ tiket tertutup; pengelompokan menurut jumlah kru ($n \times d$).</p>
  <h4>Definisi &amp; notasi</h4><p>$H_{\text{est}}$: total jam orang estimasi terdiri atas persiapan ($H_{\text{prep}}$), eksekusi inti ($H_{\text{inti}}$), pengujian ($H_{\text{uji}}$), dan pembersihan ($H_{\text{rapih}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total jam kerja rencana: $H_{\text{est}} = H_{\text{prep}} + H_{\text{inti}} + H_{\text{uji}} + H_{\text{rapih}}$. Tinjau ulang estimasi apabila akurasi rencana meleset di luar rentang $90\%$–$110\%$ secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian bantalan pompa butuh 1 jam persiapan/LOTO, 3 jam bongkar-pasang, 0,5 jam alignment & uji, 0,5 jam rapih (total 5 jam × 2 teknisi = 10 jam orang). Latihan: rinci estimasi untuk 1 tugas overhaul kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metodologi <em>time-motion study</em> MTM industri secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama kapasitas jadwal mingguan Bab 11C. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung waktu bongkar-pasang inti tanpa waktu izin kerja, pelepasan pengaman, dan uji fungsi.</p>
  </details>

  <details>
  <summary><h3>B. Pemetaan Kualifikasi dan Sertifikasi Teknisi per Tugas</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan teknisi berkualifikasi tepat pada setiap tugas PM berisiko atau presisi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan matriks keterampilan (<em>skill matrix</em>) minimum terhadap kode tugas PM.</p>
  <h4>Poin bahasan</h4><p>Kualifikasi mekanik dasar vs spesialis alignment/hydraulic; sertifikasi wajib (kerja panas, ruang terbatas, ketinggian, operator angkat); pasangan teknisi senior-junior untuk transfer keterampilan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Skill matrix</em>: pemetaan level kompetensi teknis dan sertifikasi keselamatan minimum wajib (misal <code>MEC-L2</code> + LOTO) terhadap tiap kode tugas PM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penugasan: setiap tugas di pustaka memuat tag <code>Keahlian Minimum</code> (misal <code>MEC-L2</code> + sertifikat LOTO). Supervisor tidak boleh menugaskan kru di bawah batas minimum tanpa pendamping resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alignment poros motor berkecepatan 3.000 rpm wajib dikerjakan teknisi level <code>MEC-L3</code> tersertifikasi laser alignment. Latihan: susun matriks kecocokan 5 tugas terhadap 4 profil teknisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurikulum pelatihan HRD perusahaan secara luas.</p>
  <h4>Keterkaitan</h4><p>Menunjang ketepatan kualitas eksekusi dan pencegahan <em>infant mortality</em> pada Bab 16. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menugaskan teknisi magang seorang diri pada PM aset kelas A demi mengejar angka kepatuhan jadwal.</p>
  </details>

  <details>
  <summary><h3>C. Kesiapan Perkakas Khusus, Alat Ukur, dan Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perkakas presisi tersedia dan terkalibrasi sebelum hari pelaksanaan PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencantumkan daftar perkakas khusus (<em>special tools</em>) dan status kalibrasi alat ukur pada setiap job plan PM.</p>
  <h4>Poin bahasan</h4><p>Alat tarik bantalan, kunci torsi terkalibrasi, alat laser alignment, jangka sorong/mikrometer; pencegahan salah ukur akibat alat tidak terkalibrasi; aturan pemesanan alat sewa untuk tugas tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Special tools</em>: perkakas presisi atau alat angkat non-standar; status kalibrasi: bukti stiker tanggal kedaluwarsa alat ukur aktif pada header job plan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kontrol alat: cantumkan kode alat, rentang ukur, dan tenggat kalibrasi di bagian header job plan; verifikasi fisik dilakukan bersamaan dengan kitting H-3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PM pengencangan baut flensa uap mencantumkan kunci torsi rentang 50–300 N·m dengan stiker kalibrasi aktif. Latihan: audit 3 instruksi PM untuk menambahkan spesifikasi alat ukur yang hilang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen laboratorium metrologi ISO/IEC 17025 penuh.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan nilai ukur <em>as-found/as-left</em> pada penutupan Bab 12E. Sumber: [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kunci pas biasa dengan sambungan pipa untuk mengencangkan baut kritis karena kunci torsi sedang dipinjam tim lain.</p>
  </details>

  <details>
  <summary><h3>D. Pengelolaan Tugas PM yang Dialihdayakan (Kontraktor/OEM)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur koordinasi jadwal, lingkup kerja, dan serah terima untuk PM yang dikerjakan pihak ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lingkup kerja tertulis (SOW) dan daftar periksa penerimaan pekerjaan kontraktor PM.</p>
  <h4>Poin bahasan</h4><p>Tugas spesialis (kalibrasi timbangan statutori, overhaul kompresor besar, riksa uji bejana tekan); jadwal kedatangan selaras dengan kalender Bab 11; pendampingan keselamatan dan serah terima laporan teknis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Scope of Work</em> (SOW): dokumen lingkup tertulis untuk kontraktor PM mencakup target hasil ukur, syarat keselamatan, dan berita acara serah terima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat serah terima kontraktor: (1) laporan temuan dan foto <em>as-found/as-left</em>; (2) sertifikat uji/kalibrasi bila relevan; (3) daftar rekomendasi suku cadang siklus berikutnya; (4) tanda tangan supervisor area.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: servis 8.000 jam kompresor sekrup dikerjakan teknisi resmi OEM; pabrik menyiapkan isolasi energi dan menerima berita acara hasil ukur sebelum pembayaran disetujui. Latihan: buat checklist penerimaan kontraktor 8 butir.</p>
  <h4>Batas Cakupan</h4><p>Aspek hukum kontrak pengadaan dan tender vendor di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjaga keutuhan riwayat aset saat sebagian PM dieksekusi pihak luar. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menerima invoice kontraktor tanpa mengarsipkan laporan hasil pengukuran ke dalam riwayat aset pabrik.</p>
  </details>

  <details>
  <summary><h3>E. Keselamatan Kerja, LOTO, dan Akses Mesin dalam Job Plan PM</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan kontrol bahaya langsung pada langkah kerja PM, bukan di lembar terpisah yang dilupakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyisipkan titik henti keselamatan (<em>hold point</em>) isolasi energi pada setiap job plan PM offline.</p>
  <h4>Poin bahasan</h4><p>Daftar titik isolasi (listrik, hidrolik, pneumatik, fluida panas/kimia, energi gravitasi); verifikasi energi nol (<em>try-out</em>); kebutuhan APD spesifik; rujukan izin kerja khusus bila ada pekerjaan panas/ruang terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Hold point</em>: titik berhenti wajib dalam job plan untuk memverifikasi isolasi energi (LOTO) dan uji energi nol (<em>try-out</em>) sebelum pembongkaran dimulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur blok keselamatan awal: (1) sumber energi berbahaya; (2) lokasi katup/sakelar isolasi; (3) metode pelepasan tekanan sisa; (4) verifikasi nol sebelum pembongkaran dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum membuka pelindung sabuk konveyor, job plan mewajibkan isolasi MCC, kunci gembok pribadi, dan uji tekan tombol start (<em>zero energy check</em>). Latihan: lengkapi blok isolasi untuk 1 tugas pompa.</p>
  <h4>Batas Cakupan</h4><p>Rincian sistem izin kerja PTW dan rescue plan ruang terbatas dibahas khusus di Buku 70.</p>
  <h4>Keterkaitan</h4><p>Memastikan seluruh paket outage Bab 10 aman sebelum eksekusi. Sumber: [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Menulis instruksi keselamatan klise 'bekerja dengan hati-hati' tanpa menyebut lokasi titik isolasi spesifik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Preventive Maintenance Optimization (PMO) di Pabrik Berjalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metodologi peninjauan ulang dan pemangkasan program PM yang sudah berjalan agar lebih ramping dan tepat sasaran.</p>
  <details>
  <summary><h3>A. Kapan Program PM Membutuhkan Proyek PMO?</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala program PM yang membengkak, mahal, namun gagal menurunkan kerusakan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis tanda-tanda <em>PM bloat</em> dan memilih sistem percontohan (<em>pilot</em>) dengan potensi penghematan terbesar.</p>
  <h4>Poin bahasan</h4><p>Gejala PMO diperlukan: jam PM tinggi namun breakdown tidak turun, kepatuhan rendah akibat beban berlebih, banyak tugas duplikat/tanpa temuan, atau perubahan proses pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PM bloat</em>: penumpukan tugas PM yang mahal dan menyita jam kerja tetapi tidak menurunkan angka kegagalan; <em>pilot area</em>: satu lini prioritas Pareto untuk uji coba PMO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria seleksi pilot: pilih 1 lini produksi dengan downtime tertinggi atau serapan jam PM terbesar (top 20% Pareto) selama 12 bulan terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik menemukan 38% tugas PM mekanik hanya menghasilkan catatan 'OK' selama 24 bulan berturut-turut tanpa satu pun tindakan korektif. Latihan: identifikasi 3 gejala <em>PM bloat</em> dari data rekap bengkel fiktif.</p>
  <h4>Batas Cakupan</h4><p>PMO berbeda dari RCM penuh dari nol (Buku 22); PMO bertumpu pada perbaikan tugas yang sudah ada.</p>
  <h4>Keterkaitan</h4><p>Menggunakan data <em>as-found</em> dari Bab 12E dan matriks keterlacakan Bab 2D. Sumber: [S7] IAEA TECDOC-1383; [S2] FreeMaint Academy (2026).</p>
  <h4>Kesalahan umum</h4><p>Memulai proyek PMO di seluruh pabrik sekaligus sehingga tim kelelahan dan tidak pernah tuntas.</p>
  </details>

  <details>
  <summary><h3>B. Siklus Keputusan PMO: Keep, Modify, Merge, Switch, atau Delete</h3></summary>
  <p><strong>Catatan:</strong> Menilai setiap tugas PM eksisting secara objektif dengan lima keputusan baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi satu daftar tugas PM dan memutuskan apakah dipertahankan, diubah intervalnya, digabung, dialihkan ke kondisi/RTF, atau dihapus.</p>
  <h4>Poin bahasan</h4><p>Definisi 5 opsi: <code>Keep</code> (terbukti efektif & optimal), <code>Modify</code> (ubah interval/isi langkah), <code>Merge</code> (satukan tugas berulang pada aset sama), <code>Switch</code> (alihkan ke PdM atau RTF resmi), <code>Delete</code> (tidak bernilai/duplikat).</p>
  <h4>Definisi &amp; notasi</h4><p>Lima keputusan PMO: <code>Keep</code> (pertahankan), <code>Modify</code> (ubah interval/isi), <code>Merge</code> (gabungkan), <code>Switch</code> (alihkan ke PdM/RTF), dan <code>Delete</code> (hapus karena duplikat/tak bernilai).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pertanyaan cepat: (1) mode kegagalan apa yang dicegah; (2) apakah tugas ini benar-benar mendeteksi/mencegahnya; (3) apakah intervalnya selaras dengan data aus; (4) dapatkah digabung atau dipantau online.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4 tugas inspeksi visual berbeda pada satu motor digabung (<em>Merge</em>) menjadi 1 rute, sedangkan ganti bantalan tetap tiap 12 bulan pada kipas bergetar halus diubah (<em>Switch</em>) ke pemantauan getaran. Latihan: tentukan keputusan untuk 6 tugas.</p>
  <h4>Batas Cakupan</h4><p>Persetujuan penghapusan tugas K3/statutori tetap wajib melalui tinjauan regulasi Bab 3E.</p>
  <h4>Keterkaitan</h4><p>Merapikan langsung pustaka tugas Bab 2 dan menurunkan puncak beban Bab 11. Sumber: [S2] FreeMaint Academy (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tugas PM semata-mata karena alasan penghematan anggaran tanpa menilai konsekuensi kegagalan.</p>
  </details>

  <details>
  <summary><h3>C. Mengurangi Over-Maintenance dan Risiko Kegagalan Akibat Intervensi</h3></summary>
  <p><strong>Catatan:</strong> Memahami paradoks bahwa terlalu sering membongkar mesin justru memicu kerusakan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali indikator <em>maintenance-induced failure</em> (kegagalan akibat salah rakit/kontaminasi saat PM).</p>
  <h4>Poin bahasan</h4><p>Kasus kegagalan segera setelah PM (grafik <em>infant mortality</em> pasca-servis); risiko masuknya kotoran saat membuka penutup oli/bearing; kesalahan torsi baut atau misalignment ulang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Maintenance-induced failure</em>: kerusakan baru yang dipicu langsung oleh aktivitas pembongkaran atau salah rakit selama pelaksanaan PM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kehati-hatian: jika tingkat kegagalan 7 hari pasca-PM lebih tinggi dari rata-rata minggu biasa, hentikan pembongkaran invasif dan evaluasi ulang instruksi serta interval tugas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3 dari 5 kerusakan pompa dalam setahun terjadi dalam 48 jam setelah bongkar-pasang PM rutin akibat salah pasang seal; tugas diubah ke inspeksi kebocoran non-invasif. Latihan: hitung rasio gagal pasca-PM dari log 12 bulan.</p>
  <h4>Batas Cakupan</h4><p>Analisis akar masalah teknis kegagalan mesin dibahas di rumpun FMEA/RCA.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keputusan peralihan dari <em>invasive PM</em> ke inspeksi online Bab 9C. Sumber: [S2] FreeMaint Academy (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semakin sering sebuah mesin dibongkar semakin tinggi keandalannya.</p>
  </details>

  <details>
  <summary><h3>D. Menjalankan Lokakarya PMO Lintas Fungsi yang Efektif</h3></summary>
  <p><strong>Catatan:</strong> Memimpin rapat peninjauan tugas yang melibatkan insinyur keandalan, planner, teknisi lapangan, dan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfasilitasi sesi PMO 2–3 jam yang menghasilkan daftar perubahan tugas siap eksekusi.</p>
  <h4>Poin bahasan</h4><p>Komposisi peserta wajib (fasilitator, planner, teknisi senior, operator lini, wakil K3 bila relevan); persiapan data pra-rapat (riwayat WO 12–24 bulan); pencatatan keputusan beserta justifikasi tertulis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>PMO workshop</em>: lokakarya peninjauan lintas fungsi (fasilitator, planner, teknisi senior, operator, K3) berbekal histori WO 12–24 bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Agenda 4 tahap: (1) tinjau data kegagalan dan temuan; (2) telusuri setiap tugas menggunakan 5 opsi keputusan; (3) estimasi dampak jam orang dan suku cadang; (4) jadwalkan pembaruan pustaka induk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam satu sesi 2 jam untuk 1 sistem kompresor, tim berhasil memangkas 18 jam/bulan tugas duplikat dan memperbaiki 4 checklist yang tidak akurat. Latihan: susun lembar notulensi keputusan PMO 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen perubahan organisasi skala korporat.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan masukan langsung bagi mekanisme kontrol revisi Bab 2E. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Mengadakan rapat PMO tanpa mengundang teknisi pelaksana lapangan yang paling memahami kondisi riil mesin.</p>
  </details>

  <details>
  <summary><h3>E. Mengukur Dampak Nyata Pasca-PMO (Before vs After)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa pemangkasan atau penyesuaian PM tidak menaikkan risiko kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan jam PM, kepatuhan jadwal, temuan cacat, dan kegagalan tak terduga selama 6 bulan sebelum vs sesudah PMO.</p>
  <h4>Poin bahasan</h4><p>Indikator evaluasi: penurunan jam PM non-nilai tambah, kenaikan PM compliance, stabilitas atau kenaikan MTBF, penurunan rasio korektif darurat, dan penghematan suku cadang langsung.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Before-after baseline</em>: perbandingan terukur jam PM, kepatuhan jadwal, MTBF, dan rasio darurat selama 6–12 bulan sebelum dan sesudah implementasi PMO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan verifikasi: simpan <em>baseline</em> 6–12 bulan sebelum PMO; tinjau hasil setiap 30, 90, dan 180 hari pasca-implementasi; siap mengembalikan interval lama jika muncul lonjakan kegagalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah PMO pada lini pengemasan, jam PM turun 22%, kepatuhan naik dari 74% ke 93%, dan unplanned downtime tetap turun 15%. Latihan: buat tabel perbandingan <em>before-after</em> 4 indikator utama.</p>
  <h4>Batas Cakupan</h4><p>Dashboard eksekutif dan pelaporan manajemen lengkap diulas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi bukti audit perbaikan berkelanjutan Bab 18. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim proyek PMO sukses hanya dari pengurangan jam kerja tanpa memantau tren kegagalan dalam 6 bulan berikutnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Monitoring Kepatuhan, Kualitas Eksekusi, dan Audit PM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara memastikan program PM tidak hanya tinggi secara angka persentase selesai, tetapi juga benar secara kualitas teknis.</p>
  <details>
  <summary><h3>A. Audit Kepatuhan Jadwal vs Audit Kualitas Eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pengukuran ketepatan waktu dari ketepatan teknis pengerjaan di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan inspeksi kualitas acak pada minimal 5–10% tiket PM yang sudah selesai setiap bulan.</p>
  <h4>Poin bahasan</h4><p>Kepatuhan waktu (kuantitatif) vs kualitas pengerjaan (checklist terisi angka nyata, torsi sesuai, kebersihan area, kondisi <em>as-found</em> lengkap); bahaya praktik <em>pencil-whipping</em> (centang tanpa kerja).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pencil-whipping</em>: praktik mencentang 'OK' pada daftar periksa tanpa melakukan pekerjaan atau pengukuran fisik sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor audit kualitas sederhana (0–100): bobot 25% ketepatan waktu, 30% kelengkapan angka ukur, 25% verifikasi fisik lapangan, 20% ketepatan pencatatan suku cadang/temuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim mencatat kepatuhan PM 96%, namun audit lapangan menemukan 3 dari 10 checklist tercentang 'OK' padahal penutup baut masih berdebu tebal dan tak pernah dibuka. Latihan: rancang formulir audit 10 butir.</p>
  <h4>Batas Cakupan</h4><p>Audit sistem manajemen aset ISO 55001 menyeluruh dibahas pada Buku 42.</p>
  <h4>Keterkaitan</h4><p>Mengawasi kualitas input yang dihasilkan dari Bab 12E. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai supervisor berdasarkan angka persentase PM selesai tanpa pernah mengecek kebenaran fisik di mesin.</p>
  </details>

  <details>
  <summary><h3>B. Mendeteksi Pola Kegagalan Berulang Meskipun PM Patuh</h3></summary>
  <p><strong>Catatan:</strong> Menangkap indikasi bahwa tugas PM saat ini salah sasaran atau intervalnya masih terlalu panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi aset <em>bad actor</em> yang sering rusak meski seluruh jadwal PM-nya selesai tepat waktu.</p>
  <h4>Poin bahasan</h4><p>Analisis silang <em>PM compliance tinggi + breakdown tinggi</em>; kemungkinan penyebab (interval terlalu panjang, mode kegagalan tidak tercakup PM, kualitas suku cadang buruk, atau salah prosedur kerja).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Bad actor</em>: aset dengan frekuensi kegagalan berulang tinggi meskipun tingkat kepatuhan jadwal PM-nya tercatat $\ge 90\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon diagnosis cepat: jika PM patuh $\ge 90\%$ tetapi terjadi $>2$ kegagalan dalam 6 bulan pada mode sama → periksa kualitas pengerjaan → jika benar, evaluasi apakah interval terlalu panjang atau perlu pindah strategi ke Buku 22/27.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konveyor memiliki kepatuhan PM 100% tetapi bantalan tetap rusak tiap 4 bulan; investigasi menemukan pemasangan kurang pelumas akibat spesifikasi grease di job plan salah. Latihan: diagnosis 3 kasus <em>bad actor</em>.</p>
  <h4>Batas Cakupan</h4><p>Investigasi akar masalah (RCA) mendalam berada di rumpun FMEA.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemantauan kualitas dengan proyek PMO Bab 15. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menanggapi kegagalan berulang dengan memendekkan interval setengahnya tanpa mencari tahu apakah langkah kerjanya sendiri keliru.</p>
  </details>

  <details>
  <summary><h3>C. Mengukur Rasio Temuan PM (PM Yield / Work Order Generated)</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa efektif tugas inspeksi PM dalam menemukan cacat sebelum menjadi kerusakan parah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase tiket PM inspeksi yang menghasilkan temuan tindak lanjut (<em>follow-up corrective WO</em>).</p>
  <h4>Poin bahasan</h4><p>Definisi <em>PM Yield</em> $= (\text{jumlah PM menghasilkan temuan/WO lanjutan} / \text{total PM inspeksi})\times 100\%$; interpretasi nilai terlalu rendah ($<2\%$, kemungkinan over-inspected atau pencil-whipping) vs terlalu tinggi ($>30\%$, interval terlalu panjang).</p>
  <h4>Definisi &amp; notasi</h4><p><em>PM Yield</em> (%): persentase tugas PM inspeksi yang menghasilkan temuan cacat atau tiket korektif lanjutan (indikator efektivitas deteksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau tren <em>PM Yield</em> per kelas aset setiap kuartal; gunakan sebagai alarm awal untuk rapat PMO tanpa menunggu mesin mogok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rute inspeksi sabuk mingguan tidak menghasilkan satu pun temuan selama 52 minggu berturut-turut (0%), memicu evaluasi untuk memperpanjang interval menjadi 2 mingguan. Latihan: tafsirkan tren yield 0%, 10%, dan 45%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan satu angka universal baku karena sangat bergantung pada kelas aset.</p>
  <h4>Keterkaitan</h4><p>Melengkapi indikator kepatuhan Bab 1E dan umpan balik Bab 15. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka temuan 0% selama setahun selalu berarti kondisi mesin sempurna tanpa memeriksa kepekaan checklist.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun Laporan Bulanan Kesehatan Program PM</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ringkasan kinerja PM satu halaman yang ringkas dan dapat ditindaklanjuti manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun laporan bulanan memuat tren kepatuhan aset A/B/C, jumlah PM tertunda, temuan kritis, dan daftar hambatan utama.</p>
  <h4>Poin bahasan</h4><p>Struktur 4 kuadran: (1) kepatuhan PM vs target 90%/95%; (2) umur tunggakan (overdue aging); (3) rasio jam PM vs total jam (PMP) & temuan lanjutan; (4) tiga hambatan teratas dan aksi perbaikan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Overdue aging</em>: pengelompokan umur keterlambatan PM (1–7 hari, 8–30 hari, $>30$ hari) untuk memantau penumpukan risiko tertahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip satu halaman: tampilkan tren minimal 6 bulan bergulir (bukan satu angka bulan ini saja) agar manajemen dapat melihat apakah program membaik atau memburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan menampilkan kepatuhan aset A turun dari 95% ke 86% bulan ini karena keterlambatan pengiriman filter impor, langsung memicu revisi ROP Bab 13E. Latihan: susun draf laporan bulanan dari data simulasi.</p>
  <h4>Batas Cakupan</h4><p>Standar dashboard korporat dan definisi penuh KPI perawatan dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjembatani tim lapangan dengan pengambil keputusan anggaran pabrik. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengirim spreadsheet mentah berisi ribuan baris status WO tanpa ringkasan tren atau daftar aksi korektif.</p>
  </details>

  <details>
  <summary><h3>E. Penghapusan Hambatan Struktural Kepatuhan PM</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi penyebab sistemik yang terus menggagalkan pelaksanaan PM setiap bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan alasan keterlambatan PM menggunakan kode penyebab baku untuk diperbaiki secara permanen.</p>
  <h4>Poin bahasan</h4><p>Kode alasan gagal PM: <code>MAT</code> (kurang suku cadang), <code>ACC</code> (mesin tidak dilepas operasi), <code>LAB</code> (kurang tenaga kerja), <code>DOC</code> (instruksi salah), <code>EMG</code> (tersedot darurat), <code>TOOL</code> (perkakas tidak ada).</p>
  <h4>Definisi &amp; notasi</h4><p>Kode alasan gagal PM: klasifikasi akar penghambat eksekusi (<code>MAT</code> material, <code>ACC</code> akses mesin, <code>LAB</code> tenaga kerja, <code>DOC</code> instruksi, <code>EMG</code> darurat, <code>TOOL</code> perkakas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan kode penyebab dengan diagram Pareto setiap kuartal; selesaikan 2 penyebab terbesar secara struktural bersama departemen terkait (produksi, gudang, atau pengadaan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 60% kegagalan PM kuartal ini disebabkan kode <code>ACC</code> karena tidak adanya kesepakatan jendela stop mingguan dengan produksi. Latihan: susun rencana aksi untuk mengatasi kode dominan <code>MAT</code> dan <code>ACC</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian konflik hubungan kerja antar-departemen secara psikologis.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran evaluasi Bab 16 sebelum masuk studi kasus Bab 17. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan disiplin teknisi ketika akar masalah sebenarnya adalah ketiadaan suku cadang atau akses mesin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terapan Lintas Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan seluruh prinsip tugas, interval, optimasi, konsolidasi, dan suku cadang pada skenario industri nyata.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Stasiun Kompresor Gas dan Age Replacement</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan analisis Weibull dan age replacement pada unit kompresor bertekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri langkah penuh mulai dari Pareto kerusakan, uji kecocokan Weibull, hingga penghematan biaya interval optimal.</p>
  <h4>Poin bahasan</h4><p>Data breakdown 40 kejadian pada stasiun CNG (kompresor gas 26 kejadian / 65%); komponen selang udara dan <em>Double Nipple Stage 4</em>; uji Anderson-Darling dan Mann; jadwal tahunan optimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter studi CNG (Aptisi ATT 2022): total 40 kejadian gagal, 26 kejadian (65%) pada kompresor gas; evaluasi distribusi Weibull memakai uji Anderson-Darling dan uji Mann.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kasus (Aptisi ATT 2022): Pareto → distribusi TTF Weibull → hitung $C_p, C_f, T_p, T_f$ → optimasi $C(t_p)$ → penjadwalan tahunan dan proyeksi penghematan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terpublikasi: interval penggantian preventif optimal komponen <em>Double Nipple Stage 4</em> adalah 24 hari (16 penggantian/tahun) dengan estimasi penurunan biaya hingga 29,1%. Latihan: diskusikan apakah 24 hari praktis dibulatkan menjadi 3 minggu atau tetap.</p>
  <h4>Batas Cakupan</h4><p>Data spesifik mengacu pada hasil publikasi studi kasus Aptisi ATT (2022), bukan angka wajib seluruh pabrik gas.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan konsep Bab 6, Bab 7C, dan Bab 8 dalam satu alur lengkap. Sumber: [S4] Aptisi ATT (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyalin mentah angka 24 hari ke kompresor merek atau tekanan berbeda tanpa menghitung ulang data lokal.</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Optimasi PM Berkelompok pada Penukar Panas Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menggabungkan jadwal pembersihan, penggantian seal, dan inspeksi dalam satu paket outage.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jadwal <em>nesting</em> dan perhitungan kebutuhan paket suku cadang untuk 6 unit penukar panas paralel.</p>
  <h4>Poin bahasan</h4><p>Situasi awal (jadwal terpisah menyebabkan 12 kali stop lini/tahun); pengelompokan kuartalan–tahunan; pembagian beban bergilir (staggering) 2 unit per kuartal; daftar kitting standar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Staggered outage</em>: penjadwalan bergilir paket pemeliharaan unit paralel (misal 2 dari 6 penukar panas per kuartal) guna menjaga kapasitas minimum pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: petakan seluruh tugas → pilih kelipatan harmonik 3/6/12 bulan → hitung kapasitas jam kru untuk 2 unit/jendela → siapkan paket seal + cadangan kegagalan antara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: jumlah gangguan penghentian produksi berkurang dari 12 kali menjadi 4 kali/tahun tanpa menaikkan jumlah teknisi. Latihan: sesuaikan skema bila hanya tersedia 1 shift (8 jam) per jendela.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan perpindahan panas termal penukar panas (Bidang Termofluida).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsolidasi Bab 10, perataan beban Bab 11, dan kitting Bab 13. Sumber: [S7] IAEA TECDOC-1383; [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan seluruh 6 penukar panas bersamaan saat lini membutuhkan kapasitas minimum 60%.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Rasionalisasi PM pada Fasilitas Gedung dan HVAC</h3></summary>
  <p><strong>Catatan:</strong> Mengubah jadwal PM bulanan seragam berbasis kalender menjadi kombinasi jam jalan, inspeksi online, dan blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan PMO ringan untuk menurunkan beban jam PM yang tidak produktif pada peralatan utilitas gedung.</p>
  <h4>Poin bahasan</h4><p>Daftar 30 unit kipas, pompa sirkulasi, dan chiller; pemisahan unit <em>duty</em> vs <em>standby</em>; peralihan ke pemicu hibrida (jam/bulan); penggabungan rute inspeksi harian per lantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Peralatan <em>duty vs standby</em>: pemisahan perlakuan unit operasi utama dan unit cadangan bergilir menggunakan pemicu jam jalan atau hibrida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: klasifikasikan aset A/B/C → tetapkan pemicu sesuai profil jalan → gabungkan 30 titik inspeksi menjadi 2 rute geografis → pangkas ganti filter berdasarkan beda tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: waktu kerja rutin HVAC turun 28% sementara keluhan suhu ruangan dan kegagalan mendadak ikut menurun. Latihan: usulkan perubahan pemicu untuk 4 pompa standby bergilir.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kontrol otomatis gedung (BMS) penuh.</p>
  <h4>Keterkaitan</h4><p>Memadukan pemicu Bab 4, rute Bab 9D, dan PMO Bab 15. Sumber: [S1] Optruss EN 13306 Glossary (2026); [S6] Fluke (2026).</p>
  <h4>Kesalahan umum</h4><p>Tetap mengganti sabuk dan filter pada unit cadangan yang baru beroperasi 20 jam dalam setahun.</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus 4: Pemulihan Program PM dari Kepatuhan 62% ke 92%</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta jalan 6 bulan untuk memulihkan fasilitas yang didominasi perawatan reaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan prioritas perbaikan bertahap tanpa membebani tim yang sedang kewalahan.</p>
  <h4>Poin bahasan</h4><p>Bulan 1–2: bersihkan data aset kritis A dan aturan triase tunggakan; Bulan 3–4: terapkan penguncian jadwal mingguan dan kitting H-3; Bulan 5–6: jalankan PMO pada aset paling menyita jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahapan pemulihan kepatuhan: penstabilan indikator <em>leading</em> (PM compliance dan PMP) sebelum mengevaluasi perbaikan indikator <em>lagging</em> (MTBF dan OEE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator antara: pantau dulu <em>PM compliance</em> dan <em>PMP</em> sebelum mengharapkan kenaikan MTBF dan OEE yang baru terlihat stabil setelah 90–180 hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: setelah penguncian jadwal dan triase selesai, kepatuhan aset A naik melewati 92% dan rasio kerja darurat turun di bawah 15%. Latihan: identifikasi langkah minggu ke-1 hingga ke-4 untuk pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Integrasi perangkat lunak CMMS baru tidak wajib di bulan pertama (dapat berjalan dengan lembar kerja terstruktur).</p>
  <h4>Keterkaitan</h4><p>Mengikuti panduan urutan penerapan bertahap SMRP pada Bab 1E dan Bab 12. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Membeli perangkat lunak mahal di awal tanpa memperbaiki kualitas tugas, disiplin jadwal, dan kesiapan suku cadang.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus 5: Transisi Tugas Waktu ke Pemantauan Kondisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memigrasi tugas PM invasif berisiko <em>infant mortality</em> ke kolaborasi dengan tim prediktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kapan sebuah tugas penggantian tetap harus diserahkan ke rumpun pemantauan kondisi.</p>
  <h4>Poin bahasan</h4><p>Motor dan bantalan pompa besar; biaya bongkar tinggi; histori menunjukkan sering rusak akibat salah pasang pasca-PM; syarat kesiapan titik ukur vibrasi dan oli.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Parallel run gate</em>: periode uji coba dua siklus pemantauan kondisi sebelum pembongkaran PM terjadwal lama resmi dihentikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur serah terima: verifikasi bahwa mode kegagalan punya tanda P-F terukur → pasang rute inspeksi kondisi (Buku 27) selama 2 siklus paralel → baru hentikan pembongkaran terjadwal lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: pembongkaran motor 150 kW setiap 12 bulan dihentikan dan diganti pemantauan getaran bulanan; perbaikan hanya dijadwalkan saat tren melewati batas peringatan. Latihan: buat kriteria gerbang pelepasan PM lama.</p>
  <h4>Batas Cakupan</h4><p>Detail spektrum getaran dan analisis oli tetap berada di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas sehat antara buku ini dan rumpun Perawatan Prediktif. Sumber: [S2] FreeMaint Academy (2026); [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghapus tugas PM lama sebelum sistem pemantauan kondisi benar-benar berjalan stabil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Peta Jalan Implementasi dan Tata Kelola Berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum urutan penerapan program PM berdisiplin tinggi dari fondasi hingga perbaikan berkelanjutan dalam jangka panjang.</p>
  <details>
  <summary><h3>A. Tahap Fondasi (Hari 1–90): Aset Kritis dan Pustaka Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kerangka kerja minimum yang langsung memberi perlindungan pada aset terpenting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan daftar tugas PM bersih untuk aset kelas A dan aturan pemicu dasar dalam 90 hari pertama.</p>
  <h4>Poin bahasan</h4><p>Inventarisasi dan pemeringkatan A/B/C; penyusunan task list standar 20% aset penyumbang risiko terbesar; penandaan jadwal statutori fixed; mulai pencatatan <em>as-found</em> di penutupan WO.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Foundation phase</em> (Hari 1–90): pemeringkatan aset A/B/C, pustaka dasar aset kelas A, dan penandaan jadwal statutori tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus Hari 90: seluruh aset kelas A memiliki kode tugas standar, titik isolasi keselamatan jelas, dan tanggal jatuh tempo tercatat tanpa duplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim pabrik kecil fokus merapikan 15 mesin utama terlebih dahulu daripada mencoba mendokumentasikan 400 aset sekaligus. Latihan: susun daftar periksa target 30, 60, dan 90 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas seleksi vendor CMMS (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Mengikat hasil Bab 1, Bab 2, Bab 3, dan Bab 4 menjadi rencana kerja nyata. Sumber: [S6] Fluke (2026); [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencapai kesempurnaan 100% semua aset sebelum mulai menjalankan jadwal mingguan pertama.</p>
  </details>

  <details>
  <summary><h3>B. Tahap Stabilisasi (Bulan 4–6): Penjadwalan dan Kitting</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan disiplin penguncian jadwal mingguan, perataan beban, dan kesiapan material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoperasikan kalender 52 minggu yang seimbang dengan kepatuhan PM menuju 90%.</p>
  <h4>Poin bahasan</h4><p>Aktivasi rapat penguncian jadwal mingguan bersama operasi; penerapan kitting H-3; pelacakan kode penyebab keterlambatan (<code>MAT</code>, <code>ACC</code>, <code>LAB</code>); mulai hitung <em>PM compliance</em> dengan jendela $\pm 10\%$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stabilization phase</em> (Bulan 4–6): aktivasi penguncian jadwal mingguan, kitting H-3, dan pelaporan kepatuhan jendela $\pm 10\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus Bulan 6: akurasi jadwal konsisten naik, beban puncak mingguan telah diratakan, dan pembatalan akibat suku cadang turun drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap Jumat jadwal minggu depan telah terkunci, seluruh kotak suku cadang berlabel tersedia di area staging. Latihan: evaluasi kesiapan 5 kebiasaan mingguan stabilisasi.</p>
  <h4>Batas Cakupan</h4><p>Target tolok ukur SMRP diuraikan kembali secara lengkap pada Buku 25.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan Bab 10, Bab 11, Bab 12, dan Bab 13. Sumber: [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengukur kepatuhan PM tanpa membangun proses penguncian jadwal dan kitting terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>C. Tahap Optimasi (Bulan 7–12): Analisis Data dan PMO</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan nilai ekonomi program PM melalui data umur dan pemangkasan tugas tidak bernilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan siklus PMO pertama serta optimasi interval Weibull pada 10 komponen paling boros.</p>
  <h4>Poin bahasan</h4><p>Ekstraksi data TTF bersih dari WO tertutup; pemilahan data gagal vs tersensor; penerapan model blok/umur (Bab 7–8); lokakarya PMO 5 keputusan pada satu lini pilot.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Optimization phase</em> (Bulan 7–12): pengolahan data TTF/tersensor, pemodelan Weibull blok/umur, serta lokakarya PMO pilot pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus Bulan 12: tersedia bukti tertulis sebelum-sesudah (<em>before-after</em>) penurunan jam PM non-nilai tambah atau biaya downtime pada lini pilot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 10 komponen berbiaya tertinggi dievaluasi ulang intervalnya berbasis data aktual setahun terakhir. Latihan: pilih 3 komponen kandidat optimasi Weibull di fasilitas Anda.</p>
  <h4>Batas Cakupan</h4><p>Lanjutan pemodelan keandalan sistem kompleks dibahas di Buku 07 dan rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6, Bab 7, Bab 8, dan Bab 15. Sumber: [S3] MetricGate (2026); [S4] Aptisi ATT (2022).</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke analisis statistik lanjutan saat kualitas pencatatan penutupan WO masih buruk.</p>
  </details>

  <details>
  <summary><h3>D. Peran Kepemimpinan dan Budaya Disiplin PM</h3></summary>
  <p><strong>Catatan:</strong> Menjaga dukungan lintas departemen agar program PM tidak luntur saat tekanan produksi meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pembagian peran manajer pabrik, manajer produksi, manajer perawatan, planner, dan teknisi dalam menjaga kepatuhan PM.</p>
  <h4>Poin bahasan</h4><p>Komitmen pelepasan mesin tepat jadwal oleh produksi; dukungan anggaran suku cadang PM tepat waktu; apresiasi pada temuan dini berkualitas (bukan hanya pemadaman darurat).</p>
  <h4>Definisi &amp; notasi</h4><p>Akuntabilitas lintas fungsi: kesepakatan peran antara produksi (pelepasan mesin), perawatan (eksekusi mutu), perencanaan (kesiapan paket), dan pimpinan (dukungan sumber daya).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapat tinjauan bulanan bersama produksi: tampilkan dampak langsung kepatuhan PM terhadap stabilitas produksi agar kedua tim memiliki tujuan yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: manajer produksi dan perawatan menyepakati jendela PM tetap setiap Selasa pagi untuk lini 1 sehingga angka darurat turun bersama. Latihan: susun daftar tanggung jawab 5 peran utama.</p>
  <h4>Batas Cakupan</h4><p>Program budaya keselamatan K3 dan BBS secara khusus dibahas pada Buku 72.</p>
  <h4>Keterkaitan</h4><p>Menopang keberlanjutan Bab 12 dan Bab 16. Sumber: [S7] IAEA TECDOC-1383.</p>
  <h4>Kesalahan umum</h4><p>Merayakan teknisi yang selalu menyelamatkan mesin mogok sambil mengabaikan tim yang disiplin mencegah mogok.</p>
  </details>

  <details>
  <summary><h3>E. Transisi Terarah Menuju Buku Terkait dalam Rumpun</h3></summary>
  <p><strong>Catatan:</strong> Memandu pembaca melanjutkan pendalaman ke buku tetangga tanpa tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan lanjutan tim ke buku pasangan dalam cabang Rekayasa Terapan dan Keandalan.</p>
  <h4>Poin bahasan</h4><p>Jalur lanjutan: penentuan strategi tugas berbasis risiko (Buku 22), manajemen data induk dan alur WO di CMMS (Buku 24), indikator kinerja perawatan MTBF/MTTR/OEE (Buku 25), perencanaan-penjadwalan operasional dan backlog (Buku 26), serta pemantauan berbasis kondisi (Buku 27).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta keterhubungan rumpun: pembagian batas tugas antara Buku 22 (RCM), Buku 23 (PM tugas & interval), Buku 24 (CMMS), Buku 25 (KPI), Buku 26 (penjadwalan & backlog), dan Buku 27 (PdM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel rujukan cepat: masalah <em>apa tugasnya</em> → Buku 22; <em>kapan dan berapa intervalnya</em> → Buku 23 (buku ini); <em>di mana datanya disimpan</em> → Buku 24; <em>seberapa efektif hasilnya</em> → Buku 25; <em>bagaimana mengeksekusi backlog</em> → Buku 26; <em>bagaimana memprediksi kondisi</em> → Buku 27.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pabrik mengalami keterlambatan penyelesaian jadwal akibat tumpukan backlog maka rujuk Buku 26; bila bantalan pompa gagal berulang karena strategi tugas belum tepat maka rujuk Buku 22 atau Buku 27. Latihan: petakan 5 masalah utama perawatan pabrik saat ini ke buku lanjutan yang paling relevan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas ulang isi detail buku-buku tetangga tersebut.</p>
  <h4>Keterkaitan</h4><p>Menutup peta besar rumpun Manajemen Perawatan dan RCM. Sumber: [S1] EN 13306; [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu buku PM berbasis waktu saja sudah cukup menggantikan seluruh disiplin RCM, CMMS, dan PdM.</p>
  </details>

  <details>
  <summary><h3>F. Audit Tahunan dan Pencegahan Regresi Program PM</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ritme tinjauan tahunan agar program PM terus relevan seiring perubahan usia aset dan teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan tinjauan tahunan komprehensif meliputi validitas interval, perubahan aset, dan kesehatan data.</p>
  <h4>Poin bahasan</h4><p>Siklus <em>living program</em>: pemutakhiran pustaka setelah modifikasi mesin; penghapusan tugas untuk aset yang sudah dipensiunkan; peninjauan ulang tolok ukur kepatuhan dan akurasi estimasi jam kerja.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Living program audit</em>: peninjauan tahunan menyeluruh untuk membersihkan jadwal aset pensiun, memverifikasi tugas statutori, dan menjadwalkan siklus PMO ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa tinjauan tahunan: (1) pastikan 0 aset pensiun masih punya jadwal PM aktif; (2) periksa seluruh jadwal statutori tahun depan; (3) pilih 10% aset untuk PMO ulang; (4) arsipkan ringkasan pembelajaran tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit tahunan menemukan 14 jadwal PM masih aktif untuk 3 motor yang sudah dibongkar 2 tahun lalu sehingga membebani statistik kepatuhan secara semu. Latihan: buat kalender tinjauan tahunan 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan siklus hidup aset penuh dan anggaran modal mengikuti standar ISO 55001 (Buku 42).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 23 dan mengembalikan umpan balik ke Bab 1. Sumber: [S7] IAEA TECDOC-1383; [S5] SMRP Best Practices via eWorkOrders (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penyusunan pustaka PM sebagai proyek sekali selesai lalu membiarkannya usang.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[S1]</strong> CEN — <em>EN 13306:2017 Maintenance — Maintenance Terminology</em> (ringkasan istilah dirujuk melalui <a href="https://optruss.com/en-sa/resources/glossary/preventive-maintenance/">Optruss Preventive Maintenance Glossary</a>, diakses Desember 2026).</li>
<li><strong>[S2]</strong> FreeMaint Academy (2026) — <em>Types of Maintenance Under EN 13306</em> (<a href="https://freemaint.com/academy/preventive-maintenance-training/types-of-maintenance">https://freemaint.com/academy/preventive-maintenance-training/types-of-maintenance</a>, diakses Desember 2026).</li>
<li><strong>[S3]</strong> MetricGate (2026) — <em>Block Replacement Policy Optimization Calculator &amp; Weibull Renewal Model</em> (<a href="https://metricgate.com/docs/block-replacement-renewal/">https://metricgate.com/docs/block-replacement-renewal/</a>, diakses Desember 2026).</li>
<li><strong>[S4]</strong> Aptisi Transactions on Technopreneurship (ATT), Vol. 4 No. 2 (2022) — <em>Preventive Maintenance Scheduling with Age Replacement Method at CNG Station</em> (<a href="https://att.aptisi.or.id/index.php/att/article/download/260/173">PDF</a>, diakses Desember 2026).</li>
<li><strong>[S5]</strong> Society for Maintenance &amp; Reliability Professionals (SMRP) Best Practices (6th Edition), diringkas pada eWorkOrders (2026) — <em>Preventive Maintenance KPIs: The 7 Metrics That Prove Your PM Program Is Working</em> (<a href="https://eworkorders.com/preventive-maintenance/preventive-maintenance-kpis/">https://eworkorders.com/preventive-maintenance/preventive-maintenance-kpis/</a>, diakses Desember 2026).</li>
<li><strong>[S6]</strong> Fluke Reliability — <em>What Is Preventive Maintenance? Definition, Examples &amp; Best Practices</em> (<a href="https://www.fluke.com/en-us/learn/blog/maintenance-monitoring/what-is-preventive-maintenance-definition-examples-best-practices">https://www.fluke.com/en-us/learn/blog/maintenance-monitoring/what-is-preventive-maintenance-definition-examples-best-practices</a>, diakses Desember 2026).</li>
<li><strong>[S7]</strong> International Atomic Energy Agency (IAEA) — <em>IAEA-TECDOC-1383: Guidance for Optimizing Nuclear Power Plant Maintenance Programmes</em> (<a href="https://www-pub.iaea.org/MTCD/Publications/PDF/te_1383_web.pdf">PDF</a>).</li>
<li><strong>[S8]</strong> Jurnal Rekayasa Industri Universitas Widya Mataram (2021) — <em>Analisa Perawatan pada Mesin Bubut dengan Pendekatan RCM</em> (<a href="https://ejournal.widyamataram.ac.id/index.php/JRI/article/download/485/269">PDF</a>).</li>
<li><strong>[S9]</strong> SigmaXL Reliability Templates — <em>Optimal Preventive Replacement Interval</em>, merujuk Abernethy (2006) <em>The New Weibull Handbook</em> dan Rausand, Barros &amp; Høyland (2021) (<a href="https://www.sigmaxl.com/reliability-optimal-preventive-replacement-interval.html">https://www.sigmaxl.com/reliability-optimal-preventive-replacement-interval.html</a>, diakses Desember 2026).</li>
</ol>

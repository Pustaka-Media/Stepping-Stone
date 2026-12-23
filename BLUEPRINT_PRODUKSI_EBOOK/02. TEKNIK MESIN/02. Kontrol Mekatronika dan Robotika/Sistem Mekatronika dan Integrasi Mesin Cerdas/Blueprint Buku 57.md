<h1>Belajar dari Mesin Nyata: Studi Kasus Retrofit dan Mesin Adaptif</h1>

<h2>Daftar Bab Buku 57</h2>

<p><strong>Batas Cakupan:</strong> Studi kasus terintegrasi: retrofit mesin konvensional menjadi mesin cerdas (sensor + kontroler + HMI); mesin CNC dengan pengukuran otomatis dan kompensasi tool wear pengantar; sel pengemasan adaptif (vision + robot); mesin kompresor dengan predictive alarm pengantar; analisis trade-off retrofit versus mesin baru; pelajaran kegagalan integrasi (grounding, noise, sekuensing); struktur laporan studi kasus dan kriteria keberhasilan. TIDAK membahas detail CNC dan pemrogramannya (milik rumpun Teknologi Pemesinan dan CNC di Teknik Produksi dan Manufaktur), tidak membahas predictive maintenance sebagai program (milik rumpun Perawatan Prediktif dan Condition Monitoring di Rekayasa Terapan dan Keandalan), dan tidak membahas business case dan justifikasi investasi penuh (di luar cakupan seri ini).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ol>
  <li><strong>ISO 12100:2010</strong> — <em>Safety of machinery — General principles for design — Risk assessment and risk reduction</em>. International Organization for Standardization (ISO). URL: https://cdn.standards.iteh.ai/samples/51528/510735adf40846879b3a026ecf6956a2/ISO-12100-2010.pdf</li>
  <li><strong>ISO 13849-1:2023</strong> — <em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em> (4th ed., April 2023). International Organization for Standardization (ISO). URL: https://www.alekvs.com/wp-content/uploads/2025/06/ISO-13849-1-2023.pdf</li>
  <li><strong>IEC 60204-1:2016</strong> — <em>Safety of machinery — Electrical equipment of machines — Part 1: General requirements</em> (6th ed., 13 Oktober 2016). International Electrotechnical Commission (IEC). URL: https://webstore.iec.ch/en/publication/26037</li>
  <li><strong>ISO 10218-2:2025</strong> — <em>Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells</em> (2nd ed., Februari 2025). International Organization for Standardization (ISO). URL: https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-10218-2-2025-en.html</li>
  <li><strong>ISO 22400-2:2014</strong> — <em>Automation systems and integration — Key performance indicators (KPIs) for manufacturing operations management — Part 2: Definitions and descriptions</em> (15 Januari 2014). International Organization for Standardization (ISO). URL: https://cdn.standards.iteh.ai/samples/54497/10e33d2a34c144558b5e3024ee5e1cb0/ISO-22400-2-2014.pdf</li>
</ol>

<details>
<summary><h2>Bab 1: Posisi Buku, Taksonomi Retrofit, dan Kriteria Keberhasilan Integrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan kedudukan Buku 57 sebagai sintesis studi kasus terapan mekatronika, membedakan tingkat retrofit, dan menegaskan batas cakupan seri.</p>

  <details>
  <summary><h3>A. Peta Empat Studi Kasus Mesin Nyata dalam Buku 57</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pilihan empat sistem representatif untuk merangkum pelajaran integrasi mesin cerdas dari lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan karakteristik teknis utama dari retrofit mesin konvensional, CNC adaptif, sel pengemasan vision-robot, dan kompresor dengan predictive alarm.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri lintas studi kasus (brownfield vs greenfield, laju siklus, jenis sensor, kebutuhan safety); alasan pemilihan keempat objek untuk mewakili manufaktur diskrit dan utilitas pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Retrofit berarti peningkatan subsistem sensor, kendali, atau antarmuka pada rangka mekanis yang sudah ada. Adaptif berarti mesin mampu menyesuaikan parameter operasi dari umpan balik real-time.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks pemetaan 4×4: baris berupa empat studi kasus, kolom berupa (sensor tambahan, lapisan kendali, mode interaksi HMI/alarm, standar keselamatan rujukan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 4 kasus, 3 bekerja pada siklus diskrit (0,5–60 s) dan 1 (kompresor) bekerja kontinu (24/7) dengan jendela alarm menit hingga jam. Latihan: petakan satu mesin di fasilitas Anda ke kuadran diskrit atau kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan ulang rangka besi atau pengelasan struktur mekanis utama.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka peta Buku 57 dan mengantar audit awal di Bab 2. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan seluruh strategi integrasi mesin kontinu dan mesin diskrit dengan satu templat logika PLC yang kaku.</p>
  </details>

  <details>
  <summary><h3>B. Taksonomi Tingkat Retrofit: Minor, Fungsional, dan Cerdas</h3></summary>

  <p><strong>Catatan:</strong> Mengklasifikasikan kedalaman modifikasi mesin tua agar cakupan teknis dan risiko proyek terukur sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tiga tingkatan retrofit berdasarkan komponen yang diganti serta dampaknya terhadap keselamatan dan dokumentasi.</p>
  <h4>Poin bahasan</h4>
  <p>Retrofit minor (penggantian sensor/indikator setara); retrofit fungsional (PLC baru, VFD, HMI); retrofit cerdas (akuisisi data, adaptasi proses, alarm prediktif, konektivitas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks lingkup perubahan r_chg = N_sub_baru / N_sub_total (tak berdimensi). Bila r_chg &gt; 0,5 atau mengubah energi/kecepatan, mesin wajib dinilai ulang risikonya secara penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur klasifikasi: (1) hitung subsistem yang dimodifikasi; (2) periksa apakah fungsi keselamatan berubah; (3) tentukan apakah kategori berubah menjadi modifikasi substansial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti tombol mekanis lama dengan HMI sentuh plus PLC dan 6 sensor baru pada 12 subsistem memberi r_chg = 8/12 = 0,67 (retrofit fungsional/cerdas). Latihan: hitung r_chg untuk penambahan 2 sensor suhu saja pada kompresor 10 subsistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek pajak aset atau depresiasi akuntansi tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat penentuan batas penilaian risiko di Bab 4 dan trade-off Bab 13. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penambahan mode otomatis penuh sebagai perbaikan ringan sehingga melewati audit keselamatan ulang.</p>
  </details>

  <details>
  <summary><h3>C. Batas Disiplin terhadap CNC, Perawatan Prediktif, dan Bisnis</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan garis pemisah antara integrasi mekatronika pada Buku 57 dan rumpun ilmu tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi bagian masalah yang diselesaikan di dalam Buku 57 serta bagian yang dirujuk ke buku atau rumpun lain.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan antara integrasi pengukuran/kompensasi CNC versus pemrograman G-code penuh; predictive alarm dasar versus program PdM penuh; trade-off teknis versus studi kelayakan finansial NPV/IRR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkup teknis mencakup sensor, sinyal, kendali, HMI, EMC, sekuensing, safety dasar, dan KPI operasional. Perhitungan ROI/IRR penuh berada di luar cakupan seri ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar saring masalah: (1) jika menyangkut strategi pahat/G-code kompleks → rumpun Pemesinan &amp; CNC; (2) jika menyangkut manajemen reliabilitas multi-tahun → rumpun PdM; (3) jika fokus pada sinyal-kontrol-alarm → Buku 57.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada proyek CNC, pemilihan probe sentuh dan pengiriman offset ke register CNC termasuk Buku 57, sedangkan optimasi kecepatan potong 5-sumbu termasuk rumpun CNC. Latihan: klasifikasikan 4 aktivitas proyek retrofit kompresor ke dalam atau luar cakupan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan template proposal bisnis, analisis pajak, atau pembiayaan bank.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga fokus disiplin Buku 57 di seluruh Bab 2–18. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlebar dokumen teknis menjadi proposal investasi finansial sehingga mengaburkan pengujian sinyal dan keselamatan.</p>
  </details>

  <details>
  <summary><h3>D. Peran Standar Keselamatan dan KPI dalam Studi Kasus Terpadu</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan standar keselamatan mesin internasional dengan indikator kinerja operasi sebagai tolok ukur obyektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih standar rujukan yang relevan bagi setiap tipe studi kasus agar kriteria lulus proyek dapat diaudit.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi ISO 12100 sebagai kerangka risiko; ISO 13849-1 untuk sirkuit keselamatan; IEC 60204-1 untuk panel listrik; ISO 10218-2 untuk sel robot; ISO 22400-2 untuk KPI OEE.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian proyek diuji dua sisi: lolos keselamatan (risiko sisa ≤ batas diterima) dan lolos kinerja (target OEE, waktu siklus, atau tingkat scrap tercapai).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penautan: petakan bahaya → tetapkan PL_r → rancang sirkuit sesuai IEC 60204-1 → ukur KPI sebelum dan sesudah retrofit memakai definisi ISO 22400-2 yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan kecepatan sel pengemasan 20% (Performance naik dari 80% ke 96%) dianggap gagal bila waktu henti pintu pengaman melampaui jarak aman ISO 10218-2. Latihan: tentukan standar utama untuk retrofit panel listrik mesin pres tua.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan inspeksi resmi lembaga sertifikasi atau auditor K3 tersertifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka verifikasi Bab 4, Bab 10, dan Bab 17. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan retrofit hanya dari turunnya waktu siklus tanpa memvalidasi fungsi keselamatan yang ikut berubah.</p>
  </details>

  <details>
  <summary><h3>E. Definisi Kriteria Keberhasilan Berbasis Data Sebelum-Sesudah</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan aturan pengukuran baseline agar klaim perbaikan pasca-retrofit dapat dibuktikan secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel target keberhasilan yang terukur, memiliki rentang waktu uji, dan memisahkan peningkatan akibat retrofit dari perubahan beban kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Baseline pra-retrofit minimal 10–20 shift representatif; metrik kualitas, ketersediaan, laju produksi, waktu setel, dan frekuensi alarm palsu; kriteria penerimaan uji FAT dan SAT.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbaikan relatif ΔM% = ((M_{sesudah} - M_{sebelum}) / M_{sebelum}) × 100%, dengan M menyatakan nilai metrik rata-rata pada kondisi beban sebanding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) kunci definisi tiap metrik; (2) ukur baseline sebelum pembongkaran; (3) uji coba 2–4 minggu pasca-SAT; (4) hitung ΔM% dan uji apakah variasi acak masih besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika baseline scrap mesin bubut adalah 4,2% dan turun menjadi 1,8% setelah retrofit kompensasi keausan, maka reduksi relatifnya (1,8 - 4,2)/4,2 = -57,1%. Latihan: hitung perubahan OEE bila naik dari 62% menjadi 74,4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode uji hipotesis statistik lanjutan (ANOVA multi-faktor) hanya disinggung sebagai rujukan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada validasi hasil di Bab 6, Bab 17, dan laporan akhir Bab 18. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membongkar panel mesin lama sebelum merekam data baseline sehingga manfaat retrofit tidak pernah bisa dibuktikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Audit Awal Mesin Konvensional dan Pemetaan Kesenjangan Teknis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan langkah sistematis pemeriksaan kondisi fisik, kelistrikan, dokumentasi, dan keterbatasan mesin lama sebelum desain retrofit dimulai.</p>

  <details>
  <summary><h3>A. Inspeksi Kondisi Mekanis dan Kelayakan Rangka Dasar</h3></summary>

  <p><strong>Catatan:</strong> Memastikan struktur mekanik mesin lama masih layak dipertahankan sebelum menanam investasi sensor dan kontroler baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai keausan bantalan, kelurusan rel pemandu, backlash transmisi, dan getaran rangka sebagai syarat dasar retrofit.</p>
  <h4>Poin bahasan</h4>
  <p>Uji backlash dengan dial indicator; inspeksi keausan spindel/bantalan; pengecekan kebocoran hidrolik/pneumatik; penilaian apakah cacat mekanis dapat ditangani lewat pemeliharaan ringan atau harus dirombak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Backlash terukur b_m (mm atau arcmin) harus lebih kecil dari toleransi proses target Δ_tol (biasanya b_m ≤ 0,3 Δ_tol untuk posisi akurat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit mekanik: (1) bersihkan mesin; (2) ukur runout dan backlash pada 3 titik jangkauan; (3) catat suhu kerja bantalan setelah 30 menit operasi; (4) beri skor kelayakan Hijau/Kuning/Merah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin bubut konvensional dengan backlash leadscrew 0,25 mm tidak layak diberi kompensasi otomatis presisi ±0,02 mm sebelum sekrup bola (ballscrew) diganti atau diperbaiki. Latihan: tentukan batas backlash aman bila toleransi produk ±0,10 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur perancangan ulang komponen mekanis mesin perkakas berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi filter kelayakan pertama sebelum analisis trade-off Bab 13 dan desain sensor Bab 5. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kontroler CNC/PLC canggih di atas bantalan aus sambil berharap perangkat lunak akan menyembunyikan goyangan mekanis.</p>
  </details>

  <details>
  <summary><h3>B. Audit Panel Listrik, Catu Daya, dan Kelengkapan Dokumentasi</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kesesuaian instalasi listrik eksisting terhadap standar IEC 60204-1 serta mengidentifikasi kabel usang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menginventarisasi kapasitas suplai daya, ruang panel, kondisi isolasi kabel, dan kecocokan skema gambar terhadap kabel nyata di lapangan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan diagram skema lama (as-built) vs pengkabelan aktual; ruang bebas untuk modul PLC/PSU/filter EMC baru; kondisi kontaktor, MCB, dan terminal pentanahan (PE); beban arus total.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin kapasitas catu daya kontrol 24 V DC: M_{PSU} = (I_{rated} - I_{load}) / I_{rated} × 100%, disarankan M_{PSU} ≥ 25% untuk ekspansi sensor dan keandalan termal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) ukur tegangan fasa-ke-fasa dan fasa-ke-netral tanpa beban dan berbeban; (2) lacak kabel tak berlabel (mystery wires); (3) hitung arus total beban baru + 25% cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panel lama memiliki PSU 24 V DC / 5 A dengan beban eksisting 3,2 A; penambahan PLC, HMI, dan 8 sensor menambah 1,4 A (total 4,6 A, margin tinggal 8%), sehingga PSU harus dinaikkan minimal ke 10 A. Latihan: hitung sisa ruang rel DIN bila komponen baru butuh 420 mm pada rel 600 mm yang tersisa 350 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji tahan isolasi tegangan tinggi (hipot) hanya boleh dilakukan oleh teknisi listrik berwenang dengan prosedur LOTO.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi desain kelistrikan Bab 3 dan mencegah kegagalan grounding/EMC di Bab 14–15. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan gambar skema pabrikan berusia 20 tahun masih akurat tanpa menelusuri modifikasi darurat yang pernah dilakukan teknisi.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan I/O Eksisting dan Inventarisasi Sinyal Tambahan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun daftar induk titik masukan-keluaran (I/O) untuk menjamin tidak ada sinyal terlewat atau tipe tegangan tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan seluruh sinyal lama dan baru ke dalam DI, DO, AI, AO, serta sinyal komunikasi lapangan beserta cadangannya.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar sinyal per tipe (24 V DC sink/source, 4–20 mA, 0–10 V, RTD, pulsa encoder); laju pembaruan tiap sinyal; cadangan kapasitas I/O minimal 20%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total kebutuhan kanal terpasang: N_{alloc} = ceil(1,20 × N_{aktif}) per jenis I/O agar tersedia ruang ekspansi sensor saat komisioning.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur penyusunan: (1) beri tag unik tiap sinyal; (2) catat rentang ukur, resolusi, dan isolasi; (3) jumlahkan per jenis I/O; (4) kalikan 1,20 lalu bulatkan ke ukuran modul standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika proyek membutuhkan 19 DI, 13 DO, dan 5 AI, maka alokasi minimum dengan cadangan 20% adalah 23 DI, 16 DO, dan 6 AI (mis. modul 32 DI, 16 DO, 8 AI). Latihan: hitung modul minimum jika kebutuhan aktif 11 DI dan 7 AI (4–20 mA).</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan protokol komunikasi internal modul tidak dibahas mendalam; fokus pada pemetaan kebutuhan titik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk spesifikasi kontroler Bab 3 dan pengujian I/O check Bab 6. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur sinyal arus 4–20 mA dan tegangan 0–10 V pada terminal yang tidak dikonfigurasi ulang sehingga merusak saluran input.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Bottleneck Operasi dan Sumber Henti Tak Terjadwal</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi titik rugi waktu terbesar agar penambahan sensor dan otomatisasi tepat sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan data waktu henti (downtime) untuk memprioritaskan masalah yang paling menguras kapasitas mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram Pareto penyebab berhenti; pembedaan micro-stop (&lt; 5 menit) vs breakdown panjang; keterbatasan ketergantungan pada keterampilan operator; peluang pengurangan waktu changeover.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kehilangan ketersediaan akibat penyebab ke-k: L_k = T_{stop,k} / T_{planned} × 100%, dengan ∑ L_k = 100% - Availability.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah prioritas: (1) kumpulkan catatan henti minimal 30 hari; (2) kelompokkan ke 5–8 kategori akar penyebab; (3) urutkan dari terbesar ke terkecil dan fokuskan retrofit pada 2–3 kategori teratas (aturan 80/20).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari total 60 jam downtime per bulan, 32 jam berasal dari salah setting dimensi manual (53%) dan 15 jam dari macet umpan material (25%), sedangkan kerusakan motor hanya 2 jam (3%). Latihan: tentukan prioritas sensor pertama dari distribusi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis keandalan Weibull lanjutan tidak dibahas dalam bab audit awal ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data masalah nyata ke definisi KPI Bab 17 dan perancangan HMI/alarm Bab 3. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan dasbor cloud canggih pada mesin yang masalah utamanya adalah penyumbatan mekanis konveyor setiap 15 menit.</p>
  </details>

  <details>
  <summary><h3>E. Penyusunan Spesifikasi Kebutuhan Teknis Retrofit (TRS)</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh hasil audit menjadi dokumen kontrak teknis terukur antara tim rekayasa dan pemilik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis spesifikasi teknis yang memuat kondisi awal, lingkup modifikasi, batasan downtime pemasangan, dan kriteria terima SAT.</p>
  <h4>Poin bahasan</h4>
  <p>Kandungan wajib TRS: batas lingkup, daftar komponen yang dipertahankan vs diganti, anggaran waktu henti pemasangan (jendela shutdown), syarat pelatihan, dan parameter uji lulus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jendela waktu henti instalasi maksimum T_{win} (jam) menentukan apakah pra-rakit panel (off-machine staging) wajib dilakukan sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format periksa TRS: (1) setiap fitur memiliki angka target; (2) setiap perubahan keselamatan menyebut PL_r; (3) memuat skenario uji gagal dan prosedur rollback ke panel lama bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jendela shutdown pabrik hanya 48 jam di akhir pekan; karena itu panel baru dirakit dan diuji simulasi I/O penuh di bengkel selama 2 minggu sebelumnya sehingga waktu cabut-pasang tinggal 28 jam. Latihan: tuliskan 3 kriteria lulus SAT terukur untuk mesin retrofit.</p>
  <h4>Batas Cakupan</h4>
  <p>Klausul hukum kontrak pengadaan dan penalti keterlambatan berada di luar cakupan teknis Buku 57.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menjadi acuan desain arsitektur di Bab 3–6. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pengadaan komponen sebelum batas jendela shutdown dan ukuran panel terverifikasi di lapangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Arsitektur Retrofit Mesin Cerdas: Sensor, Kontroler, dan HMI</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pola arsitektur berlapis untuk memodernisasi mesin lama dengan memisahkan fungsi keselamatan, kendali deterministik, antarmuka operator, dan pengumpulan data.</p>

  <details>
  <summary><h3>A. Prinsip Pemisahan Lapisan: Safety, Kontrol, HMI, dan Data</h3></summary>

  <p><strong>Catatan:</strong> Mencegah gangguan atau beban grafis HMI maupun analitik mengganggu ketepatan waktu kendali dan keamanan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang diagram blok arsitektur berlapis yang menjaga independensi jalur keselamatan dari jaringan data non-deterministik.</p>
  <h4>Poin bahasan</h4>
  <p>Lapis 0 (aktuator &amp; sensor lapangan), Lapis 1 (safety relay / safety PLC terisolasi), Lapis 2 (PLC/PAC waktu nyata), Lapis 3 (HMI lokal), dan Lapis 4 (gateway data / alarm).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Independensi keselamatan berarti kegagalan penuh pada Lapis 3 (HMI hang) atau Lapis 4 (putus jaringan IT) tidak boleh menghalangi Lapis 1 menghentikan mesin secara aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan arsitektur: (1) jalur E-stop dan interlock selalu masuk langsung ke Lapis 1; (2) gunakan komunikasi baca-saja (read-only) menuju gateway IT bila tidak ada kebutuhan kendali jarak jauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat gateway analitik kompresor mengalami restart selama 45 detik akibat pembaruan sistem, kompresor tetap berjalan normal di bawah PLC Lapis 2 dan proteksi trip tetap siaga di Lapis 1. Latihan: gambarkan posisi tombol E-stop dan lampu indikator tekanan pada 4 lapisan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Arsitektur keamanan siber jaringan enterprise (DMZ/firewall) dirujuk ke buku integrasi otomasi sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari seluruh desain studi kasus di Bab 5–12. Sumber: ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan fungsi keselamatan E-stop atau pembacaan sakelar pintu pengaman melalui aplikasi komputer PC non-real-time.</p>
  </details>

  <details>
  <summary><h3>B. Strategi Pemilihan Sensor Tambahan untuk Mesin Brownfield</h3></summary>

  <p><strong>Catatan:</strong> Memilih sensor yang tahan terhadap kondisi kotor, lembap, panas, dan getaran mesin lama tanpa merusak rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tipe keluaran, peringkat IP, serta metode pemasangan mekanis sensor retrofit agar andal dan mudah diservis.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor non-kontak (induktif, fotoelektrik, ultrasonik) versus kontak (limit switch, probe sentuh); pemilihan sinyal arus 4–20 mA dibanding 0–10 V pada jarak jauh; peringkat IP65–IP67.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan tegangan kabel untuk sinyal tegangan 0–10 V sepanjang L dengan resistansi total R_w: ΔV = I_s R_w. Pada 4–20 mA, arus tetap terjaga selama V_supply ≥ I_{max}(R_w + R_{load}) + V_{min}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria seleksi: (1) pilih 4–20 mA untuk kabel &gt; 10 m di dekat VFD; (2) pilih konektor M12 berperingkat IP67 agar mudah diganti; (3) gunakan braket baut tanpa pengelasan pada rangka presisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor tekanan hidrolik berjarak 25 m dari panel dihubungkan dengan 4–20 mA (beban 250 Ω, resistansi kabel 2 Ω). Pada 20 mA, tegangan jatuh total hanya 5,04 V sehingga masih sangat aman pada suplai 24 V DC. Latihan: hitung tegangan jatuh bila kabel diperpanjang menjadi 100 m (8 Ω).</p>
  <h4>Batas Cakupan</h4>
  <p>Fisika internal transduser dibahas di rumpun sensor dan aktuator (Buku 37–40).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada studi kasus mesin konvensional (Bab 5) dan kompresor (Bab 11). Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sensor berkabel 0–10 V tanpa perisai sepanjang 30 m sejajar kabel daya motor 3-fasa.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan Kontroler Retrofit: PLC, PAC, dan Edge Controller</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kebutuhan kecepatan siklus, kapasitas memori, dan kemudahan pemeliharaan teknisi lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih platform kontroler yang sepadan dengan kompleksitas mesin tanpa melakukan over-engineering.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu pindai (scan time) PLC klasik vs kontrol gerak terintegrasi; kemampuan dukungan fieldbus eksisting; ketersediaan suku cadang dan keahlian teknisi internal pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas waktu pindai efektif: T_{scan} ≤ 0,1 × T_{event,min}, dengan T_{event,min} durasi pulsa atau tenggat reaksi terpendek yang harus ditangkap tanpa terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: (1) tentukan laju proses tercepat; (2) cek apakah butuh interpolasi gerak cepat atau hanya logika sekuensial; (3) nilai kesiapan pemeliharaan staf lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor fotosel pada konveyor 1 m/s mendeteksi kotak berjarak celah 20 mm (pulsa 20 ms). Dengan aturan 0,1×, scan time PLC maksimum adalah 2 ms — atau gunakan modul high-speed input bila kotak lebih rapat. Latihan: hitung scan time maksimum bila kecepatan naik ke 2 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas benchmark prosesor mikrokontroler spesifik merek.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perancangan kendali Bab 6, Bab 10, dan Bab 12. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih komputer industri berbasis OS desktop umum untuk mesin sederhana yang dapat ditangani PLC kompak jauh lebih andal.</p>
  </details>

  <details>
  <summary><h3>D. Perancangan Antarmuka Operator (HMI) Berorientasi Diagnosis</h3></summary>

  <p><strong>Catatan:</strong> Menyusun layar HMI yang mempercepat pengenalan anomali serta mengurangi salah operasi saat masa transisi retrofit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan tata letak HMI yang jelas dengan hirarki status, tampilan alarm prioritas, dan tombol kontrol aman.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan warna netral untuk kondisi normal dan warna tajam hanya untuk kondisi abnormal; tampilan mode Auto/Manual/Bypass; layar diagnostik I/O untuk teknisi; perlindungan kata sandi bertingkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pengenalan kondisi abnormal t_{ack} idealnya ≤ 5 detik pada layar ringkasan utama, tanpa harus berpindah lebih dari 2 tingkat menu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur 4 layar inti: (1) Ringkasan mesin &amp; OEE; (2) Kontrol manual/set-up berpagar izin; (3) Diagnostik I/O &amp; sinyal sensor hidup; (4) Log alarm historis dengan stempel waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti 14 lampu indikator tua dengan layar utama monokrom-abu-abu yang hanya menyorot merah pada katup tersangkut memangkas waktu identifikasi gangguan teknisi dari 3 menit menjadi 20 detik. Latihan: sebutkan 3 informasi wajib di bilah atas layar HMI.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar detail grafis HMI tingkat kilang dibahas pada Buku 21; di sini fokus pada kebutuhan mesin tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Berperan penting dalam keberhasilan adopsi operator di Bab 6 dan tampilan predictive alarm di Bab 12. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat animasi 3D berwarna-warni penuh kedipan pada HMI yang justru mengaburkan alarm kritis.</p>
  </details>

  <details>
  <summary><h3>E. Strategi Transisi Paralel dan Pengujian Simulasi Pra-Pemasangan</h3></summary>

  <p><strong>Catatan:</strong> Mengurangi risiko downtime berkepanjangan saat berpindah dari kontrol lama ke kontrol hasil retrofit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rencana uji simulasi logika (FAT internal) dan prosedur rollback aman apabila ditemukan gangguan serius.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian bench-test panel lengkap memakai sakelar simulasi/potensiometer; verifikasi skrip alarm dan batas interlock; dokumentasi langkah kembali ke sistem lama dalam kondisi darurat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio keberhasilan uji FAT: 100% titik I/O kritis dan 100% skenario interlock keselamatan lulus sebelum panel dikirim ke lantai produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur staging: (1) rakit dan uji kontinu panel di bengkel minimal 24 jam (burn-in); (2) jalankan uji injeksi kesalahan (putus kabel sensor simulasi); (3) tandai semua kabel siap sambung (pre-labeled harness).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulasi sinyal putus kabel 4–20 mA (0 mA) di bengkel menemukan bug logika yang sebelumnya menganggap 0 mA sebagai tekanan nol normal alih-alih sensor rusak. Latihan: susun 3 uji injeksi kesalahan sebelum mesin dinyalakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode pengujian perangkat lunak otomatis penuh (unit testing HIL mahal) hanya disebut ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan menjembatani ke prosedur komisioning lapangan di Bab 6 dan Bab 16. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasang program PLC dan panel yang belum pernah diuji simulasi pada jam kerja produksi aktif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Penilaian Risiko Ulang dan Kepatuhan Keselamatan pada Mesin Retrofit</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kewajiban evaluasi ulang bahaya sesuai ISO 12100, penentuan PL_r sesuai ISO 13849-1, dan pembaruan instalasi pengamanan listrik IEC 60204-1.</p>

  <details>
  <summary><h3>A. Kapan Retrofit Memicu Penilaian Risiko Ulang (ISO 12100)</h3></summary>

  <p><strong>Catatan:</strong> Mengenali perubahan teknis yang mengubah profil bahaya mesin lama sehingga tidak boleh lagi mengandalkan penilaian awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah modifikasi mesin membutuhkan pembaruan dokumen penilaian risiko dan pengamanan baru.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga langkah pengurangan risiko ISO 12100 (desain aman bawaan, pengamanan/guarding, informasi penggunaan); modifikasi siklus otomatis, penambahan kecepatan/daya, serta penghapusan interaksi manual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Risiko R merupakan fungsi tingkat keparahan bahaya S dan probabilitas terjadinya cedera P (frekuensi paparan F, peluang kejadian O, kemungkinan menghindar A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pemicu wajib: lakukan penilaian risiko ulang bila retrofit (1) menambah sumber energi/gerak baru, (2) mengubah cara kerja keselamatan, atau (3) membuka ruang bagi mode operasi otomatis tanpa pengawas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti engkol manual mesin tekan dengan aktuator pneumatik otomatis mengubah bahaya terjepit dari risiko rendah menjadi tinggi sehingga wajib memasang pengaman tirai cahaya atau tombol dua tangan. Latihan: identifikasi 2 bahaya baru saat menambahkan robot di dekat mesin pengemasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tanda tangan penilaian risiko resmi oleh ahli K3/safety engineer tersertifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi payung keselamatan bagi keempat studi kasus Buku 57. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap label sertifikasi lama pabrikan masih berlaku otomatis setelah mesin dirombak menjadi otomatis penuh.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan Performance Level (PL_r) Dasar menurut ISO 13849-1:2023</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan grafik risiko standar untuk menetapkan tingkat keandalan fungsi keselamatan yang diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kategori PL_r (a hingga e) berdasarkan parameter keparahan (S1/S2), paparan (F1/F2), dan penghindaran (P1/P2).</p>
  <h4>Poin bahasan</h4>
  <p>Arti fisis tingkat PL a (terendah) hingga PL e (tertinggi); hubungan ke kategori arsitektur (B, 1, 2, 3, 4); peran MTTF_D, Diagnostic Coverage (DC), dan perlindungan CCF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas probabilitas kegagalan berbahaya per jam (PFH_D) pada ISO 13849-1: PL c (≥10^{-6} hingga &lt;3×10^{-6}), PL d (≥10^{-7} hingga &lt;10^{-6}), PL e (≥10^{-8} hingga &lt;10^{-7}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur grafik risiko: (1) pilih S1 (ringan/pulih) atau S2 (parah/permanen); (2) pilih F1 (jarang) atau F2 (sering); (3) pilih P1 (dapat menghindar) atau P2 (sulit); (4) baca PL_r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pintu pengaman mesin potong otomatis dengan risiko cedera permanen (S2), dibuka tiap pergantian gulungan (F2), dan gerak cepat sulit dihindari (P2) menuntut PL_r = e. Latihan: tentukan PL_r untuk jalur pemuatan lambat berisiko memar (S1, F1, P1).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan penuh PFH_D menggunakan perangkat lunak SISTEMA dirujuk ke literatur keselamatan fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan sakelar pintu, relay keselamatan, dan arsitektur kanal ganda di Bab 6 dan Bab 10. Sumber: ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang satu sakelar limit standar non-safety pada pintu berisiko S2 lalu menganggap sudah memenuhi PL_r = d/e.</p>
  </details>

  <details>
  <summary><h3>C. Persyaratan Panel Listrik, Proteksi, dan E-Stop (IEC 60204-1:2016)</h3></summary>

  <p><strong>Catatan:</strong> Memastikan modifikasi panel mesin mematuhi aturan dasar pemutus arus, bonding pelindung, dan tombol berhenti darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kepatuhan warna tombol, posisi sakelar pemutus utama, penandaan kabel, dan rangkaian proteksi arus lebih pada panel retrofit.</p>
  <h4>Poin bahasan</h4>
  <p>Pemutus daya utama dapat digembok (LOTO); sirkuit proteksi hubung singkat dan beban lebih; warna tombol E-stop merah berlatar kuning; kontinuitas PE (protective bonding).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar tombol darurat IEC 60204-1 mewajibkan aksi penguncian mekanis (latching) dan reset manual terpisah yang tidak langsung menyalakan kembali mesin secara otomatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist panel: (1) uji kontinuitas konduktor PE ke semua pintu dan bodi motor (&lt; 0,1 Ω tipikal uji lapangan); (2) verifikasi reset E-stop tidak memicu restart otomatis; (3) perbarui penomoran semua kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah mengganti motor 5,5 kW dengan VFD, kabel daya disambungkan dengan ferrules rapi dan sakelar utama tetap mampu memutus seluruh daya saat perbaikan dilakukan. Latihan: sebutkan 3 alasan restart otomatis pasca-reset E-stop dilarang keras.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian desain koordinasi selektivitas sekering tegangan menengah berada di ranah teknik kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan perbaikan grounding di Bab 14 dan mitigasi derau VFD di Bab 15. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung kabel E-stop seri melalui tombol lunak pada layar sentuh HMI alih-alih kontak mekanis langsung.</p>
  </details>

  <details>
  <summary><h3>D. Pengamanan Integrasi Sel Robot Menurut ISO 10218-2:2025</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan tata letak pagar, tirai cahaya, serta mode kolaboratif saat menambahkan lengan robot ke lini mesin lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi zona bahaya dan jarak pemisahan pelindung dalam sel pengemasan adaptif maupun pemuatan mesin CNC.</p>
  <h4>Poin bahasan</h4>
  <p>Cakupan aplikasi robot (bukan hanya unit lengan) mencakup gripper dan benda kerja; 4 mode operasi kolaboratif (standstill, hand-guiding, SSM, PFL); pemantauan batas kecepatan dan area.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak pemisahan minimum mempertimbangkan waktu berhenti total t_{stop}, kecepatan mendekat manusia v_h, dan jarak tambahan sensor penetrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) uji setiap fungsi pengaman pintu dengan mode jalan; (2) ukur jarak henti aktual pada kecepatan penuh dan beban maksimum; (3) pastikan tidak ada titik jebak tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sel pengemasan robotik dengan tirai cahaya, bila waktu reaksi + henti robot 0,25 s dan v_h = 1,6 m/s, jarak gerak manusia mencapai 0,40 m sebelum robot berhenti — tirai harus diletakkan lebih jauh dari angka tersebut plus margin. Latihan: hitung ulang jarak bila t_{stop} naik ke 0,40 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian gaya biofidelik PFL mendalam dibahas ringkas sebagai verifikasi spesialis.</p>
  <h4>Keterkaitan</h4>
  <p>Diaplikasikan langsung pada Studi Kasus 3 (Sel Pengemasan Adaptif) di Bab 10. Sumber: ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap robot bertanda kolaboratif otomatis aman dipakai tanpa menilai ketajaman gripper atau berat kardus yang dibawa.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Keselamatan, Uji Coba Fault, dan Dokumentasi Teknis</h3></summary>

  <p><strong>Catatan:</strong> Menyusun bukti verifikasi keselamatan yang harus disimpan di arsip mesin setelah proyek retrofit selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan protokol pengujian fungsi keselamatan termasuk simulasi kesalahan tunggal (single fault) dan memperbarui manual operator.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan verifikasi (desain sesuai spesifikasi) dan validasi (fungsi bekerja benar saat diuji); pengujian kanal ganda; pembaruan label peringatan bahaya dan manual operasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi keselamatan wajib memiliki catatan baris uji: ID fungsi, pemicu, respons diharapkan, waktu henti terukur, hasil Lulus/Gagal, dan tanda tangan penguji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur validasi: (1) buat rencana uji berdasarkan spesifikasi keselamatan; (2) uji pemutusan satu kabel pada sensor kanal ganda untuk memastikan deteksi fault; (3) arsipkan skema as-built terbaru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menguji pintu ber-PL_r = d dengan 2 sakelar pengaman, mencabut salah satu kabel sakelar harus mencegah reset ulang mesin sampai kesalahan diperbaiki. Latihan: buat format singkat 4 kolom untuk lembar validasi tombol E-stop.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur hukum sertifikasi CE/SNI produk dijual ulang berada di luar cakupan internal pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi syarat wajib sebelum mesin diserahterimakan di Bab 6 dan Bab 18. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan mesin hasil retrofit ke bagian produksi sementara skema kelistrikan terbaru belum tercetak di dalam pintu panel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Studi Kasus 1 (Bagian I): Retrofit Mesin Konvensional — Audit dan Desain Sensor</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah paruh pertama studi kasus terintegrasi retrofit mesin konvensional (mis. mesin cetak/press semi-otomatis) mulai dari profil awal hingga pemilihan sensor.</p>

  <details>
  <summary><h3>A. Profil Mesin Awal dan Gejala Masalah Produksi</h3></summary>

  <p><strong>Catatan:</strong> Mendokumentasikan kondisi nyata sebuah mesin press hidrolik semi-otomatis berusia 18 tahun sebelum dimodernisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan parameter operasi utama, sistem kendali relay lama, serta akar masalah kualitas dan ketersediaan mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas gaya tekan 600 kN; waktu siklus nominal 12 s; panel relay elektromekanis tanpa pencatat data; keluhan utama berupa tekanan tak konsisten, salah hitung jumlah cetak, dan downtime pencarian relay macet.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline pra-retrofit selama 20 shift: Availability = 78%, Effectiveness = 82%, Quality = 94% sehingga OEE awal = 0,78 × 0,82 × 0,94 = 60,1%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis masalah: pisahkan waktu henti akibat gangguan mekanis (segel silinder bocor) dari gangguan kontrol (kontak relay lengket, operator salah baca gauge analog).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata 4 kali per shift terjadi tekanan turun di bawah 180 bar tanpa terdeteksi operator sehingga 6% produk cacat sempat masuk ke lot produksi. Latihan: hitung ulang OEE awal jika Quality naik dari 94% ke 98,5% sementara A dan E tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain ulang silinder hidrolik dan pompa daya besar tidak termasuk lingkup studi kasus retrofit ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik berangkat konkret bagi desain sensor (Bab 5B–5E) dan implementasi PLC/HMI (Bab 6). Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membeli PLC mahal tanpa lebih dulu mengonfirmasi bahwa akar masalah terbesar adalah tekanan tak terpantau dan relay tua.</p>
  </details>

  <details>
  <summary><h3>B. Sasaran Retrofit dan Pemilihan Subsistem yang Dipertahankan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan batas teknis yang realistis agar biaya dan waktu henti instalasi tetap terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilah komponen mesin lama yang masih layak dipakai versus komponen yang harus diganti demi keandalan dan keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen dipertahankan: rangka C-frame baja, silinder utama, tangki hidrolik, motor pompa 15 kW. Komponen diganti: logika relay → PLC kompak, gauge analog → transduser tekanan + HMI, pengaman dua tangan lama → safety relay PL_d.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target keberhasilan terukur: OEE ≥ 75% (naik ≥ 14,9 poin persen), deteksi tekanan abnormal otomatis 100%, waktu diagnosa gangguan &lt; 2 menit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: uji integritas setiap komponen lama (tekanan pompa, kebocoran silinder, arus motor). Hanya pertahankan bagian yang lulus uji fungsional minimal 85% spesifikasi awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mempertahankan rangka dan pompa menghemat sekitar 65% dibandingkan membeli unit mesin baru setara, sementara mengganti panel dan sensor cukup membutuhkan shutdown 48 jam. Latihan: sebutkan dua komponen yang tidak boleh dipertahankan bila sudah retak atau bocor berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian harga penawaran vendor tidak dibahas di luar perbandingan rasio relatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kriteria audit Bab 2 ke objek fisik nyata. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghemat biaya secara keliru dengan tetap memakai kabel kontrol getas berusia 18 tahun di dalam panel baru.</p>
  </details>

  <details>
  <summary><h3>C. Desain Instrumentasi: Tekanan, Posisi Ram, Suhu Oli, dan Beban</h3></summary>

  <p><strong>Catatan:</strong> Menentukan spesifikasi dan lokasi pemasangan sensor inti untuk mengubah mesin buta menjadi mesin terpantau penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih rentang ukur, akurasi, tipe sinyal, dan lokasi pasang keempat sensor utama pada mesin press hidrolik.</p>
  <h4>Poin bahasan</h4>
  <p>Transduser tekanan 0–250 bar (4–20 mA, overload 400 bar); sensor posisi linier magnetostriktif 0–300 mm (4–20 mA atau IO-Link); RTD Pt100 suhu oli 0–100 °C; sensor arus motor CT 0–50 A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi efektif sensor tekanan 0–250 bar pada ADC 12-bit (4.096 langkah): ΔP = 250 / 4.095 ≈ 0,061 bar per langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemasangan: (1) beri port uji (test point) sejajar transduser untuk kalibrasi; (2) jauhkan kabel posisi linier dari pipa panas dan kabel daya 3-fasa; (3) gunakan snubber pada sensor tekanan untuk meredam lonjakan hidrolik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tekanan kerja nominal 180 bar, pemilihan rentang 0–250 bar menempatkan titik kerja di 72% skala penuh (ideal untuk akurasi sekaligus aman dari lonjakan kejut 220 bar). Latihan: hitung resolusi mm/langkah sensor posisi 300 mm pada ADC 12-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan dinamika aliran katup proporsional servo-hidrolik berada di luar cakupan studi kasus ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan peta sinyal terukur yang masuk ke daftar I/O dan logika PLC Bab 6. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor tekanan tepat di dekat keluaran pompa tanpa snubber sehingga bacaan berayun liar mengikuti denyut piston pompa.</p>
  </details>

  <details>
  <summary><h3>D. Sensor Keselamatan: Tirai Cahaya, Tombol Dua Tangan, dan Posisi Katup</h3></summary>

  <p><strong>Catatan:</strong> Merancang antarmuka penginderaan keselamatan yang terhubung langsung ke safety relay independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kombinasi sensor keselamatan yang mencegah cedera terjepit saat operator memuat dan menurunkan benda kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Tirai cahaya tipe 4 (resolusi jari 14 mm atau tangan 30 mm); tombol kendali dua tangan sinkron (jeda tekan ≤ 0,5 s); umpan balik status spool katup hidrolik (anti-tie-down dan EDM).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai ISO 12100 dan ISO 13849-1, risiko terjepit pada mesin press (S2, F2, P2) menuntut arsitektur keselamatan minimal PL_r = d/e.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi jarak pasang tirai cahaya: S = K × T + C. Dengan K = 1.600 mm/s, waktu henti total T = 0,22 s, dan C = 0 (resolusi 14 mm), jarak minimum S = 352 mm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasang tirai cahaya 400 mm di depan zona tekan memberi margin keamanan 48 mm sekaligus tidak mengganggu kenyamanan operator meraih meja kerja. Latihan: hitung ulang S jika waktu henti katup melambat menjadi 0,30 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain blok manifold hidrolik ganda bersertifikat keselamatan hanya diringkas prinsipnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Bab 4B–4C secara langsung pada objek mesin press nyata. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan operator menahan salah satu tombol dua tangan dengan selotip sehingga menghilangkan fungsi anti-tie-down keselamatan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar I/O Final dan Peta Interkoneksi Kabel Lapangan</h3></summary>

  <p><strong>Catatan:</strong> Membekukan dokumen pemetaan terminal sebelum perakitan panel dimulai untuk mencegah salah sambung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rincian lengkap jumlah kanal DI/DO/AI beserta nomor tag, tipe sinyal, isolasi, dan cadangan 20%.</p>
  <h4>Poin bahasan</h4>
  <p>Total sinyal aktif: 14 DI (sakelar batas, status motor, tombol panel), 8 DO (solenoid arah, lampu status, klakson), 4 AI (tekanan, posisi, suhu oli, arus motor); sinyal safety terpisah ke safety relay.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan cadangan 20%, kebutuhan kanal PLC: 17 DI (dipilih 24 DI), 10 DO (dipilih 16 DO), 5 AI (dipilih 8 AI).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemisahan jalur kabel: (1) kanal 1 untuk kabel daya motor 3-fasa; (2) kanal 2 untuk 24 V DC diskret; (3) kanal 3 untuk kabel perisai analog 4–20 mA dengan jarak ≥ 100 mm dari kanal daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memberi label unik seperti `AI_01_PRESS_MAIN` pada kedua ujung kabel dan di dokumen terminal menghemat hingga 4 jam waktu pelacakan saat uji I/O check. Latihan: tentukan ukuran modul cadangan jika ada rencana menambah 2 sensor getaran analog di masa depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Format dokumen CAD EPLAN spesifik vendor tidak menjadi keharusan format.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk pemrograman dan pengujian Bab 6. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan kabel daya motor 15 kW dan kabel sinyal 4–20 mA dalam satu pipa konduit logam yang sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Studi Kasus 1 (Bagian II): Kontroler, HMI, Komisioning, dan Hasil Uji</h2></summary>

<p><strong>Catatan:</strong> Bab ini melanjutkan studi kasus mesin press dengan memaparkan logika sekuensing, tata letak HMI, uji komisioning lapangan, dan perbandingan KPI sebelum-sesudah.</p>

  <details>
  <summary><h3>A. Arsitektur Logika Sekuensing dan Penanganan Mode Operasi</h3></summary>

  <p><strong>Catatan:</strong> Merancang mesin keadaan (state machine) PLC yang tegas untuk mencegah konflik antara mode otomatis, manual, dan reset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun diagram transisi keadaan lengkap beserta syarat penguncian antar-tahap untuk siklus tekan hidrolik.</p>
  <h4>Poin bahasan</h4>
  <p>Tahapan siklus: SIAGA → TURUN_CEPAT → TEKAN_KERJA → TAHAN_TEKANAN → NAIK_PULANG → SELESAI; penanganan kondisi jeda, suhu oli berlebih, dan abort aman; logika anti-repeat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan TAHAN_TEKANAN wajib memenuhi dua syarat simultan: P_{aktual} ∈ [P_min, P_max] selama waktu t_{hold} (mis. 1,5 s). Jika keluar rentang, produk otomatis ditandai NG.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemrograman: (1) hanya satu keadaan aktif dalam satu waktu; (2) syarat transisi mengandalkan posisi &amp; tekanan terukur, bukan sekadar pewaktu buta; (3) tombol reset tidak boleh memicu gerak langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum retrofit, pewaktu tetap 2 s sering melepas tekanan padahal oli dingin baru mencapai 140 bar. Logika baru menahan timer sampai sensor membaca ≥ 175 bar. Latihan: tuliskan syarat transisi darurat dari TAHAN_TEKANAN apabila tirai cahaya terpotong.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar bahasa IEC 61131-3 lengkap (ST/FBD/SFC) dibahas di Buku 18–19; di sini fokus pada logika integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan data sensor Bab 5 menjadi perilaku mesin yang terkendali dan mudah diaudit. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan syarat verifikasi posisi awal (home) sehingga siklus dimulai saat ram masih di tengah langkah kerja.</p>
  </details>

  <details>
  <summary><h3>B. Desain Layar HMI untuk Operator dan Teknisi</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tampilan HMI yang menampilkan status tekanan aktual terhadap pita toleransi dan memandu perbaikan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang tata letak indikator tren, resep tekanan per produk, penghitung OK/NG otomatis, dan layar diagnostik I/O.</p>
  <h4>Poin bahasan</h4>
  <p>Grafik tren 60 detik tekanan dan posisi ram; warna abu-abu untuk normal dan kuning/merah untuk peringatan/trip; pembatasan akses ubah resep hanya untuk level supervisor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alarm terbagi 3 tingkat: Info (putih/biru), Peringatan/Warning (kuning — mis. suhu oli &gt; 55 °C), dan Kritis/Trip (merah — mis. suhu &gt; 65 °C atau tekanan kurang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip tata letak: tempatkan tombol kontrol utama dan jumlah produksi di sepertiga atas, grafik proses di tengah, serta bilah alarm aktif tetap di bagian bawah semua layar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penambahan layar diagnostik I/O bergambar silinder memungkinkan teknisi langsung melihat bahwa sensor `DI_06_HOME` belum menyala dalam 10 detik tanpa membuka panel listrik. Latihan: identifikasi 3 parameter resep yang wajib dikunci kata sandi.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi dasbor MES tingkat pabrik dirujuk ke Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan prinsip HMI Bab 3D pada studi kasus nyata mesin press. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh terlalu banyak angka desimal tak perlu (mis. 180,3421 bar) sehingga menyulitkan pembacaan cepat oleh operator.</p>
  </details>

  <details>
  <summary><h3>C. Protokol Komisioning: Uji I/O, Uji Kering, dan Uji Berbeban</h3></summary>

  <p><strong>Catatan:</strong> Melaksanakan urutan penyalaan bertahap dari tanpa daya hingga produksi penuh guna menangkap kesalahan sejak dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan 4 tahap komisioning (cold check, I/O check, dry run, load run) dengan kriteria lulus yang jelas.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi polaritas kabel dan tegangan; uji gerak satu per satu di mode manual tanpa benda kerja; uji siklus penuh 100 kali tanpa beban; uji beban produksi dengan verifikasi dimensi hasil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kelulusan uji kering: 100 siklus berturut-turut tanpa satu pun kesalahan sekuensing atau alarm palsu sebelum benda kerja pertama boleh dimasukkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengujian: (1) pastikan LOTO dilepas sesuai prosedur; (2) aktifkan 24 V DC terlebih dahulu sambil cek arus; (3) uji E-stop dan tirai cahaya pada setiap tahap; (4) lanjutkan uji beban bertahap 50% → 80% → 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat uji I/O check, ditemukan dua kabel limit switch tertukar (`HOME` dan `BOTTOM`) sebelum pompa dinyalakan, mencegah ram menekan batas mekanis terus-menerus. Latihan: sebutkan dua bahaya apabila langsung melompat ke uji beban penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji terima akhir kontrak pembelian (legal acceptance).</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langkah validasi keselamatan Bab 4E pada kondisi lantai pabrik. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pengujian interlock keselamatan dengan cara mem-bypass sementara di dalam kode PLC lalu lupa mengembalikannya.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi KPI Pasca-Retrofit dan Analisis Selisih Target</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan hasil pengukuran 4 minggu pasca-SAT terhadap baseline pra-retrofit untuk membuktikan dampak teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung perubahan OEE, laju cacat, dan waktu diagnosis gangguan secara konsisten memakai rumus ISO 22400-2.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan A, E, Q pra vs pasca; pengurangan waktu henti tak terencana; penurunan scrap akibat tekanan kurang; identifikasi sisa kerugian terbesar setelah retrofit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil uji 4 minggu: Availability = 89% (+11 pp), Effectiveness = 86% (+4 pp), Quality = 98,5% (+4,5 pp). OEE baru = 0,89 × 0,86 × 0,985 = 75,4%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus pencapaian target: ΔOEE = 75,4% - 60,1% = +15,3 poin persen (peningkatan relatif +25,5% terhadap baseline awal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu pencarian gangguan listrik rata-rata turun dari 28 menit menjadi 6 menit karena log alarm HMI langsung menunjuk nomor sensor atau relay yang bermasalah. Latihan: hitung berapa produk baik tambahan yang dihasilkan per 1.000 siklus saat Quality naik dari 94% ke 98,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan penghematan rupiah per tahun berada di luar fokus teknis studi kasus ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi templat evaluasi kuantitatif untuk studi kasus berikutnya dan Bab 17. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim OEE naik dari data uji satu shift terbaik sambil menyembunyikan data shift malam yang masih mengalami alarm palsu.</p>
  </details>

  <details>
  <summary><h3>E. Pelajaran Lapangan dan Daftar Perbaikan Berkelanjutan</h3></summary>

  <p><strong>Catatan:</strong> Merangkum hal-hal tak terduga selama retrofit agar tidak terulang pada proyek mesin serupa berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi langkah korektif kecil pasca-serah terima yang menyempurnakan keandalan jangka panjang mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Pentingnya pelatihan langsung operator senior di depan HMI; dampak suhu oli pagi hari terhadap kecepatan turun ram; perbaikan penutup debu sensor posisi; penjadwalan kalibrasi ulang transduser tekanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang kalibrasi ulang transduser: bila selisih pembacaan HMI terhadap manometer standar &gt; ±1,5% skala penuh (3,75 bar), lakukan penyesuaian nol/span.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus evaluasi pasca-serah terima: lakukan peninjauan 30 hari dan 90 hari bersama operator serta teknisi untuk membersihkan alarm tak perlu (alarm rationalization).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah 2 minggu operasi, peringatan suhu oli 55 °C berbunyi setiap pagi musim panas sehingga batas peringatan disesuaikan menjadi 58 °C (dengan trip tetap 65 °C) dan pendingin oli dibersihkan. Latihan: sebutkan dua alasan mengapa keterlibatan operator sejak awal proyek menekan penolakan teknologi baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen perubahan organisasi penuh (change management) dibahas pada literatur manajemen rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 1 dan menjadi jembatan ke aplikasi mesin adaptif Bab 7–12. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan mesin tepat setelah tanda tangan SAT tanpa melatih teknisi shift untuk membaca log alarm dan melakukan reset aman.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Studi Kasus 2 (Bagian I): Pengantar Pengukuran Otomatis pada Mesin CNC</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan prinsip pengantar integrasi sensor pengukuran otomatis (probe benda dan probe pahat) pada mesin CNC tanpa masuk ke pemrograman G-code lanjut.</p>

  <details>
  <summary><h3>A. Mengapa Pengukuran Otomatis Diperlukan pada Sel CNC Modern</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keterbatasan penyetelan offset manual dan pemeriksaan sampel di luar mesin pada toleransi ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi keuntungan integrasi in-process/on-machine gauging terhadap pengurangan waktu setel dan tingkat cacat.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi posisi pencekaman benda kerja; pergeseran termal spindel sepanjang shift; penumpukan galat akibat pemindahan benda ke ruang metrologi; umpan balik cepat sebelum pemotongan finish.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu setel datum manual rata-rata t_{man} ≈ 8–15 menit per benda kerja, sedangkan siklus probing otomatis t_{auto} ≈ 30–90 detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan waktu siklus: penghematan per lot = N_{set} × (t_{man} - t_{auto}). Pastikan tambahan waktu probing tidak menjadi bottleneck baru pada mesin cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 10 pergantian fixture per hari, memangkas waktu setel dari 10 menit menjadi 1,5 menit menghemat 85 menit jam mesin produktif per hari. Latihan: sebutkan satu risiko jika pemeriksaan dimensi hanya dilakukan sekali di akhir shift.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pemrograman CAM atau teknik pemesinan kecepatan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Studi Kasus 2 sebagai dasar kompensasi keausan pahat di Bab 8. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan probe on-machine untuk memvalidasi akurasi absolut apabila geometri sumbu mesin itu sendiri sudah tidak lurus.</p>
  </details>

  <details>
  <summary><h3>B. Jenis Sensor Pengukuran: Probe Sentuh Benda, Tool Setter, dan Laser</h3></summary>

  <p><strong>Catatan:</strong> Membedakan prinsip kerja serta kesesuaian lingkungan masing-masing sensor pengukuran di dalam ruang potong CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih teknologi probe yang tahan terhadap cairan pendingin (coolant), serpihan logam, dan getaran spindel.</p>
  <h4>Poin bahasan</h4>
  <p>Touch-trigger probe nirkabel (radio/inframerah) untuk benda kerja; tool setter kontak meja untuk panjang/diameter pahat; sensor laser non-kontak untuk deteksi patah pahat mikro.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengulangan searah (unidirectional repeatability) probe sentuh industri tipikal berkisar 1–2 μm (2σ) pada kecepatan pendekatan 100–500 mm/min.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan: (1) pakai probe sentuh untuk datum benda dan lubang; (2) pakai laser non-kontak untuk pahat halus (&lt; 1 mm) yang mudah patah jika disentuh; (3) sediakan semprotan udara pembersih sebelum pengukuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mata bor berdiameter 0,5 mm yang memutar cepat lebih aman dicek keutuhannya oleh sinar laser non-kontak daripada ditekan ke blok tool setter mekanis. Latihan: jelaskan pengaruh cip logam yang menempel di stylus terhadap hasil pengukuran lubang.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian optik internal laser atau mekanisme tri-point kinematic seat hanya disinggung konsepnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan data umpan balik mentah untuk logika kompensasi Bab 8. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur benda kerja tepat setelah pemotongan basah tanpa menyalakan tiupan udara pembersih sehingga lapisan cairan menipu pembacaan diameter.</p>
  </details>

  <details>
  <summary><h3>C. Sumber Kesalahan Pengukuran: Termal, Stylus, dan Pre-Travel</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis faktor sistematik yang memengaruhi ketelitian pembacaan probe otomatis di dalam kabin mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dan mengkalibrasi offset pre-travel serta membatasi efek perubahan suhu ruangan terhadap benda kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak pre-travel (tekukan stylus sebelum sakelar memicu); perubahan panjang batang akibat suhu (ΔL = α L ΔT); kebersihan permukaan kontak; laju pendekatan probe.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi termal linier baja (α ≈ 11,5×10^{-6} /°C) pada komponen 200 mm bila suhu naik 5 °C: ΔL = 11,5×10^{-6} × 200 × 5 = 0,0115 mm (11,5 μm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kalibrasi: (1) lakukan kalibrasi probe memakai ring gauge atau bola referensi tersertifikasi; (2) simpan diameter efektif bola dan arah pre-travel; (3) ukur pada suhu stabil setelah pemanasan spindel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada toleransi lubang ±0,015 mm, ekspansi termal 11,5 μm akibat komponen masih panas habis memakan lebih dari 75% anggaran toleransi! Latihan: hitung ekspansi termal aluminium (α ≈ 23×10^{-6} /°C) sepanjang 150 mm pada ΔT = 4 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Model kompensasi termal 3D matriks penuh sumbu CNC berada di rumpun mesin perkakas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga validitas input data sebelum dimasukkan ke perhitungan offset Bab 8. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengkalibrasi probe pada ruangan ber-AC 20 °C lalu mengukur benda kerja yang baru saja digerinda pada suhu 35 °C tanpa koreksi.</p>
  </details>

  <details>
  <summary><h3>D. Alur Antarmuka Sinyal Probe ke Kontroler CNC</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan jalur sinyal trigger kecepatan tinggi (skip signal) agar posisi sumbu terekam akurat saat sentuhan terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan perbedaan sinyal skip perangkat keras berlatensi mikrodetik dari input PLC biasa yang terlalu lambat.</p>
  <h4>Poin bahasan</h4>
  <p>Perekaman posisi secara perangkat keras (hardware latch); jeda komunikasi nirkabel inframerah/radio; penghentian perlambatan terkendali agar stylus tidak patah setelah menyentuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan posisi akibat latensi Δt pada kecepatan probing v_p: Δx = v_p · Δt. Pada v_p = 300 mm/min (5 mm/s) dan Δt = 2 ms, muncul galat 10 μm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aman: (1) gunakan selalu input skip khusus CNC (bukan DI standar); (2) pastikan batas langkah lebih (overtravel) cukup untuk berhenti dari v_p tanpa menekan bodi probe.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sensor terhubung ke DI PLC berwaktu pindai 5 ms pada kecepatan probing 600 mm/min (10 mm/s), galat posisi melonjak ke 50 μm — jauh melebihi presisi mekanis probe. Latihan: hitung galat jika v_p diturunkan ke 120 mm/min pada Δt = 0,2 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks makro vendor spesifik (seperti variabel #500 Fanuc atau R-parameter Siemens).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung perangkat keras antara sensor Bab 7B dan pembaruan offset Bab 8. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sinyal trigger probe ke saluran input I/O lambat sehingga hasil pengukuran berubah-ubah tak konsisten.</p>
  </details>

  <details>
  <summary><h3>E. Keselamatan Operasi Probing dan Pencegahan Tabrakan Stylus</h3></summary>

  <p><strong>Catatan:</strong> Menjaga agar kegagalan deteksi benda atau salah posisi datum tidak menghancurkan probe mahal di spindel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun syarat pengamanan dasar seperti mode gerak terlindung (protected move) dan pengecekan jangkauan maksimum.</p>
  <h4>Poin bahasan</h4>
  <p>Batas gaya gerak saat probing; deteksi tabrakan awal sebelum titik target; sinyal baterai lemah pada probe nirkabel; batas suhu ruang potong dan interlock pintu tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika probe gagal mengirim sinyal hingga jarak maksimum d_{max} (mis. 5 mm melewati posisi nominal), kontroler wajib segera memicu alarm dan menghentikan spindel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur periksa pra-siklus: (1) konfirmasi status baterai &amp; tautan radio 'READY'; (2) jalankan uji sentuh ringan di luar benda kerja saat pertama kali memasang; (3) batasi kecepatan gerak cepat (rapid) saat mendekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat baterai probe habis tepat sebelum menyentuh dinding aluminium, pemeriksaan interlock status baterai di awal siklus mencegah kerugian patahnya stylus dan kerusakan permukaan benda. Latihan: sebutkan 3 akibat jika fitur protected move dimatikan saat mencari benda kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar keselamatan penuh kabin mesin CNC merujuk ke ISO 23125 dan IEC 60204-1.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan kesiapan data bersih bagi kompensasi keausan pahat di Bab 8. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan siklus probing tetap berjalan walau lampu indikator kesalahan transmisi nirkabel menyala di receiver.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Studi Kasus 2 (Bagian II): Kompensasi Tool Wear Tingkat Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas logika umpan balik tertutup sederhana untuk memperbarui offset keausan pahat berdasarkan hasil pengukuran otomatis secara aman dan terbatas.</p>

  <details>
  <summary><h3>A. Mekanisme Pergeseran Dimensi Akibat Keausan Pahat</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan perubahan fisik ujung pahat potong dengan pergeseran sistematis dimensi benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan pergeseran ukuran linier akibat aus bertahap dari lonjakan mendadak akibat pahat patah atau sumbing.</p>
  <h4>Poin bahasan</h4>
  <p>Tren pergeseran positif pada diameter luar (bubut) atau negatif pada lubang (frais); pola kurva keausan tiga zona (run-in, stabil, aus cepat); ambang akhir umur pahat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika jari-jari pahat aus sebesar Δr (mm), maka diameter benda bubut membesar sebesar ΔD = +2 Δr (mm), sedangkan ukuran lubang frais mengecil sebesar ΔD = -2 Δr (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi tren: plot hasil pengukuran 10–20 komponen berurutan; bedakan kemiringan bertahap (mm/komponen) dari titik pencilan tunggal yang menandakan chip menempel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila keausan radial pahat karbida rata-rata 0,002 mm setiap 5 komponen, setelah 25 komponen diameter poros akan bergeser +0,020 mm jika tanpa kompensasi. Latihan: hitung perubahan offset jari-jari yang diperlukan untuk mengembalikan diameter poros yang membesar 0,024 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Metalurgi keausan kawah dan pemilihan pelapisan pahat TiAlN berada di rumpun Teknologi Pemesinan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari logika kontrol proporsional berbatas di subbab 8B–8D. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengubah offset sebesar lonjakan satu pengukuran tunggal padahal lonjakan itu hanya disebabkan serpihan menempel di permukaan ukur.</p>
  </details>

  <details>
  <summary><h3>B. Hukum Kompensasi Tertutup Terbatas (Damped Feedback Offset)</h3></summary>

  <p><strong>Catatan:</strong> Merancang algoritma koreksi offset yang cukup cepat mengikuti keausan namun kebal terhadap derau acak pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai pembaruan offset memakai faktor redaman gain k_c dan deadband toleransi.</p>
  <h4>Poin bahasan</h4>
  <p>Pemakaian deadband agar mesin tidak sibuk mengoreksi derau kecil; faktor penguatan k_c ∈ (0, 1] (biasanya 0,5–0,8); pemisahan register geometri dasar dan register wear offset.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan pembaruan: e_k = y_{target} - y_{ukur,k}. Jika |e_k| &gt; DB, maka ΔO_k = clip(k_c · e_k, -ΔO_{max}, +ΔO_{max}) dan O_{baru} = O_{lama} + ΔO_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penyetelan: (1) tetapkan DB ≈ 2–3× pengulangan probe (mis. 0,004–0,006 mm); (2) gunakan k_c = 0,6 agar tidak terjadi koreksi berlebih (overcompensation) akibat variasi acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target diameter = 20,000 mm, hasil ukur = 20,016 mm (e_k = -0,016 mm), DB = 0,005 mm, k_c = 0,6. Koreksi offset diameter = -0,0096 mm (untuk radius = -0,0048 mm). Latihan: berapa koreksi yang diterapkan bila hasil ukur 20,003 mm pada DB = 0,005 mm?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengendali SPC multivariabel atau optimasi prediktif lanjut berbasis AI berada di luar lingkup pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori umpan balik sederhana ke register offset CNC yang aman. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel k_c = 1,0 tanpa deadband sehingga setiap derau 3 μm langsung diubah menjadi osilasi ukuran zig-zag pada produk berikutnya.</p>
  </details>

  <details>
  <summary><h3>C. Pagar Keamanan Kompensasi: Batas Langkah dan Batas Total</h3></summary>

  <p><strong>Catatan:</strong> Melindungi mesin dari kerusakan parah bila probe memberikan angka anomali besar atau pahat sudah mencapai akhir umur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan tiga lapis batas numerik (peringatan, batas langkah tunggal, batas kumulatif) pada logika kompensasi.</p>
  <h4>Poin bahasan</h4>
  <p>Batas koreksi per siklus ΔO_{max}; batas kumulatif total O_{lim} (tanda pahat habis); aturan stop wajib saat galat melewati batas kritis (indikasi pahat patah/benda bergeser).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas logika: (1) |ΔO_k| ≤ ΔO_{max} (mis. 0,02 mm); (2) |O_{total}| ≤ O_{lim} (mis. 0,25 mm); (3) jika |e_k| &gt; E_{abort} (mis. 0,10 mm), bekukan offset dan hentikan mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur respons anomali: alih-alih mencoba mengompensasi galat 0,15 mm, hentikan otomatis, nyalakan alarm merah HMI, dan minta inspeksi fisik oleh operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila serpihan besar mengganjal stylus sehingga probe membaca diameter meleset +0,40 mm, batas E_{abort} = 0,10 mm menahan sistem agar tidak menabrakkan pahat 0,40 mm terlalu dalam ke benda kerja. Latihan: tentukan nilai ΔO_{max} dan O_{lim} yang masuk akal untuk operasi finishing presisi ±0,02 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem deteksi patah pahat berbasis analisis akustik atau daya spindel frekuensi tinggi hanya disinggung sebagai opsi pelengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip fail-safe Bab 3A pada otomasi pemesinan CNC. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan perangkat lunak memperbarui offset tanpa batas atas sehingga pahat yang sudah tumpul tetap dipaksa memotong sampai patah.</p>
  </details>

  <details>
  <summary><h3>D. Validasi Pengaruh Kompensasi terhadap Indeks Kapabilitas Proses</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi apakah penerapan kompensasi otomatis berhasil menekan variasi dimensi dan meningkatkan yield.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran rata-rata serta indeks Cp/Cpk sederhana sebelum dan sesudah kompensasi diaktifkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan presisi sebaran (σ) terhadap pemusatan rata-rata (μ); perbaikan Cpk terutama dari penghilangan drift μ; pemantauan jumlah koreksi per 100 unit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks Cpk = min((USL - μ)/(3σ), (μ - LSL)/(3σ)). Saat drift μ ditekan mendekati titik tengah (USL+LSL)/2, Cpk naik mendekati Cp.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) ukur 30 komponen berurutan tanpa kompensasi; (2) ukur 30 komponen dengan kompensasi aktif; (3) bandingkan nilai rata-rata, rentang, dan Cpk keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan toleransi 20,000 ± 0,030 mm dan σ = 0,006 mm, saat μ bergeser ke 20,012 mm maka Cpk = (0,030 - 0,012)/0,018 = 1,00. Setelah kompensasi memusatkan μ = 20,002 mm, Cpk naik menjadi 1,56. Latihan: hitung Cp untuk contoh tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam peta kendali statistik CUSUM/EWMA dirujuk ke rumpun Pengendalian Kualitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas hasil mesin CNC ke metrik Quality pada Bab 17. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan kompensasi tool wear memperbaiki sebaran acak σ yang sebenarnya disebabkan getaran spindel atau kelonggaran cekam.</p>
  </details>

  <details>
  <summary><h3>E. Pencatatan Riwayat Offset untuk Evaluasi Umur Pahat</h3></summary>

  <p><strong>Catatan:</strong> Menyimpan setiap pembaruan wear offset beserta stempel waktu guna mendukung perencanaan ganti pahat terjadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang struktur log sederhana yang mencatat tren keausan setiap tipe pahat antar-lot material.</p>
  <h4>Poin bahasan</h4>
  <p>Data kolom log minimal: ID komponen, ID pahat, nilai ukur, galat, koreksi diterapkan, total offset kumulatif, dan status alarm; deteksi cepat lot material lebih keras dari biasanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju aus rata-rata r_w = O_{total} / N_{cut} (mm/unit). Estimasi sisa umur pahat N_{rem} = (O_{lim} - O_{total}) / r_w.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur tinjauan: ekspor log CSV mingguan untuk membandingkan laju aus antar-supplier insert pahat atau batch bahan baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila batas total aus 0,20 mm dan pahat biasanya mencapai 0,10 mm setelah 500 unit (r_w = 0,0002 mm/unit), tetapi pada batch baru sudah mencapai 0,10 mm di 250 unit, hal itu memberi peringatan dini kekerasan bahan baku berlebih. Latihan: hitung N_{rem} saat O_{total} = 0,14 mm pada laju aus normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membangun sistem CMMS/ERP penuh untuk pengelolaan stok insert pahat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 2 dan menyediakan pola pencatatan tren yang serupa dengan Bab 12. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menimpa nilai offset tanpa menyimpan riwayat sehingga teknisi tidak pernah mengetahui seberapa cepat suatu pahat mengalami keausan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Studi Kasus 3 (Bagian I): Sel Pengemasan Adaptif — Integrasi Visi dan Kalibrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah paruh pertama studi kasus sel pengemasan adaptif (kamera visi + robot), berfokus pada akuisisi citra, pencahayaan, kalibrasi tangan-mata, dan estimasi pose.</p>

  <details>
  <summary><h3>A. Arsitektur Sel Pengemasan Adaptif (Konveyor + Visi + Robot)</h3></summary>

  <p><strong>Catatan:</strong> Memetakan alur kerja ketika produk tiba di konveyor dengan orientasi acak lalu diambil dan ditata otomatis ke dalam karton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran kamera 2D, encoder konveyor, pengontrol visi, dan robot pick-and-place dalam satu alur waktu nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Target throughput (mis. 40 unit/menit); variansi posisi/rotasi produk datang; alasan penggunaan sistem visi dibanding pemandu mekanis kaku; pemisahan tugas pemrosesan citra dari kontroler gerak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu siklus rata-rata t_{cyc} = 60 / R_{target} (s/unit). Untuk 40 unit/menit, t_{cyc} = 1,5 s/unit (sudah mencakup gerak ambil, pindah, letak, dan kembali).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Anggaran waktu per item: t_{cam} + t_{proc} + t_{comm} + t_{pick-place} ≤ t_{cyc}. Bila t_{proc} = 120 ms, sistem visi harus memicu saat produk masih jauh di hulu agar tidak menghambat gerak robot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kecepatan konveyor 0,4 m/s, jeda 120 ms dari pengambilan foto hingga pengiriman koordinat setara perpindahan barang 48 mm, yang wajib dilacak oleh encoder konveyor. Latihan: hitung perpindahan barang selama t_{proc} = 80 ms pada kecepatan 0,6 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemrograman algoritma visi komputer mendalam (deep learning/CNN) berada di bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Studi Kasus 3 sebelum masuk ke koordinasi dan keselamatan sel di Bab 10. Sumber: ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan kamera terlalu dekat dengan zona ambil robot sehingga robot harus menunggu diam sampai pengolahan citra selesai.</p>
  </details>

  <details>
  <summary><h3>B. Desain Pencahayaan Industri dan Stabilitas Citra</h3></summary>

  <p><strong>Catatan:</strong> Menekankan bahwa keandalan pengenalan objek 80% ditentukan oleh kestabilan kontras optik, bukan kerumitan algoritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih jenis pencahayaan dan pelindung cahaya sekitar agar citra kamera konsisten sepanjang pergantian shift siang-malam.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh sinar matahari jendela dan kedip lampu pabrik; pencahayaan dome/bar/backlight sesuai sifat permukaan kemasan mengilap vs matte; penggunaan filter bandpass dan lampu strobo terpicu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kontras sederhana C = |I_{obj} - I_{bg}| / (I_{obj} + I_{bg}). Pencahayaan baik menjaga C stabil tinggi tanpa area jenuh (piksel = 255 pada citra 8-bit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur stabilisasi optik: (1) kunci eksposur &amp; gain manual (matikan auto-exposure); (2) pasang tudung penutup cahaya luar; (3) gunakan pencahayaan strobo singkat untuk membekukan gerak konveyor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan konveyor 0,5 m/s (500 mm/s) dan resolusi 0,25 mm/piksel, eksposur 1 ms menghasilkan buram gerak 2 piksel (0,5 mm). Menurunkan eksposur menjadi 0,2 ms dengan strobo menekan buram ke 0,4 piksel. Latihan: hitung panjang buram gerak bila eksposur 2 ms pada kecepatan 0,4 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain lensa optik kustom atau pencitraan hiperspektral tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat kualitas koordinat sebelum dikirim ke proses kalibrasi (Bab 9C) dan robot (Bab 10). Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan pencahayaan ruangan pabrik alami dan mode auto-exposure kamera sehingga pengenalan objek gagal setiap sore saat matahari berubah arah.</p>
  </details>

  <details>
  <summary><h3>C. Kalibrasi Kamera-ke-Robot (Hand-Eye Calibration 2D)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah koordinat piksel (u, v, θ) hasil deteksi kamera menjadi koordinat dunia robot (x, y, rz) yang akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan prosedur kalibrasi 2D menggunakan papan catur atau pola lingkaran untuk memperoleh skala dan matriks transformasi.</p>
  <h4>Poin bahasan</h4>
  <p>Koreksi distorsi lensa; hubungan bidang kamera ke bidang konveyor; kalibrasi multi-titik (minimal 9 titik tersebar); verifikasi galat residu kalibrasi dalam milimeter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala spasial nominal s_x = FOV_x / N_{px,x} (mm/piksel). Untuk lebar pandang 400 mm pada kamera 1.280 px, s_x = 0,3125 mm/piksel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kalibrasi: (1) rekam posisi piksel papan kalibrasi; (2) sentuhkan ujung pin kalibrasi robot ke 4–9 titik yang sama; (3) hitung transformasi affine/homografi dan uji galat maksimum residu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah kalibrasi 9 titik, galat RMS posisi tercatat 0,42 mm dan galat maksimum sudut 0,35° — jauh di dalam kelonggaran cengkeram gripper vakum ±3 mm. Latihan: hitung lebar pandang minimum untuk objek panjang 250 mm dengan margin tepi 25% di kiri-kanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kalibrasi 3D hand-eye kompleks (AX = XB untuk kamera di atas pergelangan 6-DOF) dirujuk ke buku robotika lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keluaran visi dengan koordinat kerja robot di Bab 10. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan skala tunggal mm/piksel tanpa mengoreksi kemiringan kamera atau distorsi tepi lensa sudut lebar.</p>
  </details>

  <details>
  <summary><h3>D. Conveyor Tracking dan Kompensasi Gerak Berjalan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan sinkronisasi posisi produk yang terus bergerak di konveyor memakai pulsa encoder berwaktu nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung posisi prediksi objek di zona ambil robot dari posisi foto awal dan tambahan hitungan encoder.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan pulsa encoder ke milimeter gerak sabuk; keterlambatan komunikasi dari kamera ke robot; pencocokan stempel waktu (latch) antara pemicu kamera dan counter encoder.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi dunia objek pada saat t: x_obj(t) = x_{foto} + (C(t) - C_{foto}) · k_{enc}, dengan k_{enc} jarak gerak konveyor per pulsa (mm/pulsa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: (1) foto dipicu sekaligus mengunci nilai C_{foto}; (2) hasil visi tiba bersama ID objek dan koordinat relatif; (3) robot menginterpolasi target x_obj(t) di dalam jendela ambil (picking window).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila encoder memiliki resolusi 2.000 pulsa/putaran pada rol berdiameter 100 mm (keliling 314,16 mm), maka k_{enc} = 0,157 mm/pulsa. Selisih 1.000 pulsa berarti barang sudah maju 157 mm. Latihan: hitung jumlah pulsa untuk perpindahan 500 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyetelan dinamika PID internal sabuk konveyor berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan logika koordinasi ambil-letak di Bab 10. Sumber: ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kecepatan konveyor konstan 100% tanpa memakai encoder sehingga setiap selip sabuk membuat gripper meleset.</p>
  </details>

  <details>
  <summary><h3>E. Pengelolaan Kasus Anomali: Objek Tumpang Tindih dan Gagal Deteksi</h3></summary>

  <p><strong>Catatan:</strong> Menyiapkan logika penolakan aman agar robot tidak merusak kemasan atau macet ketika dua objek menempel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan ambang skor kepercayaan (confidence score), filter tumpang tindih, dan jalur buang/penanganan ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria kelulusan deteksi (skor ≥ ambang, jarak antar-pusat ≥ jarak aman gripper); penandaan objek tak layak di antrean konveyor; alarm apabila tingkat gagal deteksi melonjak mendadak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang kepercayaan tipikal c_{min} = 0,75–0,85. Bila objek terlalu dekat (d &lt; d_{safe}), kedua objek ditandai dilewatkan agar tidak terjepit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur fallback: (1) buang koordinat tidak valid dari antrean robot; (2) biarkan objek bermasalah lewat ke ujung reject chute; (3) picu peringatan HMI jika gagal deteksi &gt; 5% dalam 100 unit berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat 2 kotak saling menumpuk sehingga skor kecocokan turun ke 0,52 (&lt; 0,80), robot melewatinya tanpa berhenti dan operator mengambilnya di ujung jalur pemilahan. Latihan: jelaskan risiko jika ambang c_{min} diturunkan menjadi 0,30 demi memaksimalkan angka ambil.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain ulang sistem pengumpan getar atau pemisah mekanis berada di ranah perancangan mekanikal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar koordinasi penuh serta keselamatan sel di Bab 10. Sumber: ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim koordinat benda ber-skor rendah ke robot sehingga gripper menghantam dua kotak sekaligus dan memicu trip torsi berulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Studi Kasus 3 (Bagian II): Koordinasi Robot, Konveyor, dan Keselamatan Sel</h2></summary>

<p><strong>Catatan:</strong> Bab ini melanjutkan studi kasus sel pengemasan adaptif dengan membahas manajemen antrean koordinat, sinkronisasi gripper, pengamanan zona, dan uji throughput.</p>

  <details>
  <summary><h3>A. Manajemen Antrean Objek (FIFO Queue) antara Visi dan Robot</h3></summary>

  <p><strong>Catatan:</strong> Mengelola banyak objek sekaligus di antara posisi kamera dan zona ambil robot tanpa kehilangan atau menggandakan target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang logika antrean FIFO yang menyimpan ID, koordinat, dan status tiap produk serta menghapus item yang sudah lewat batas.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas antrean maksimum; penghapusan duplikat saat produk terdeteksi ulang; batas kedaluwarsa di hilir jendela ambil; prioritas pemrosesan ketika konveyor penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah item aktif maksimum di buffer N_{buf} = L_{zona} / p_{item}, dengan L_{zona} jarak kamera ke akhir jendela ambil dan p_{item} jarak antar-produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur perbaruan tiap siklus: (1) tambah objek baru ke ekor antrean bila jarak &gt; ambang duplikat; (2) perbarui x_obj(t) memakai encoder; (3) ambil kepala antrean yang masuk jendela ambil; (4) buang item melewati batas akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L_{zona} = 1.600 mm dan jarak produk rata-rata 200 mm, antrean menampung sekitar 8 objek sekaligus (kapasitas buffer aman 16 slot). Latihan: sebutkan dampak jika kamera mengirim koordinat produk yang sama dua kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penjadwalan multi-robot terdistribusi berbasis server cloud.</p>
  <h4>Keterkaitan</h4>
  <p>Mengolah keluaran encoder tracking dari Bab 9D menjadi target gerak robot. Sumber: ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan hanya satu variabel koordinat terakhir sehingga seluruh objek yang masih antre di konveyor langsung tertimpa.</p>
  </details>

  <details>
  <summary><h3>B. Sinkronisasi Vakum Gripper dan Konfirmasi Keberhasilan Ambil</h3></summary>

  <p><strong>Catatan:</strong> Memastikan robot hanya meletakkan produk apabila sensor tekanan vakum membuktikan objek benar-benar terpegang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan aktivasi katup vakum, waktu tunggu verifikasi, dan prosedur retry atau pembuangan saat grip gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Sakelar vakum digital/analog (ambang mis. -60 kPa); waktu bangun vakum t_{vac}; pelepasan cepat (blow-off pulse); pencatatan jumlah produk jatuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu konfirmasi efektif t_{conf} = t_{valve} + t_{vac} + t_{debounce}. Pada gripper cangkir standar, nilai tipikal t_{conf} ≈ 80–150 ms.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Logika aman: (1) nyalakan vakum saat mendekat; (2) cek sinyal vakum ≥ -60 kPa selama 20 ms sebelum melesat cepat; (3) bila gagal 2 kali, catat alarm micro-stop tanpa membentur karton kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasang ambang vakum -60 kPa mencegah robot mengayunkan kotak 400 g yang hanya menempel tipis di tepi cangkir (-25 kPa) sehingga jatuh di tengah lintasan. Latihan: hitung dampak waktu siklus bila t_{conf} naik dari 100 ms menjadi 250 ms pada target 1.500 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan detail geometri cangkir hisap atau algoritma genggaman jari dirujuk ke Buku 36.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga nilai Quality dan Availability pada KPI sel pengemasan (Bab 17). Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai gerak pindah berkecepatan penuh tepat setelah katup dibuka tanpa memeriksa sinyal vakum tercapai.</p>
  </details>

  <details>
  <summary><h3>C. Integrasi Pengamanan Sel Menurut ISO 10218-2:2025</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pengamanan pintu akses, tirai cahaya, serta area keluar-masuk karton agar operator terlindung tanpa menghambat produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak aman pelindung dan merancang sirkuit interlocking pintu sel pengemasan adaptif.</p>
  <h4>Poin bahasan</h4>
  <p>Pagar keliling tetap; pintu akses ber-interlock (PL_d/e); terowongan pengaman (muting/tunneling) pada konveyor masuk-keluar karton; reset manual di luar zona bahaya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus jarak aman minimum: S = K · (t_r + t_s) + C, dengan K = 1.600 mm/s, t_r waktu reaksi perangkat pengaman, t_s waktu henti robot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain: (1) petakan seluruh bukaan konveyor yang bisa dimasuki tangan; (2) pasang terowongan sepanjang ≥ 850 mm (rujuk batas jangkauan tangan) atau tirai cahaya bermuting; (3) uji fungsi henti pada kecepatan 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika waktu reaksi tirai + PLC safety 0,04 s dan waktu henti robot 0,21 s (total 0,25 s), maka S = 1.600 × 0,25 = 400 mm (di luar margin resolusi). Latihan: hitung jarak aman minimum jika waktu henti robot naik menjadi 0,35 s akibat beban karton lebih berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kepatuhan lokal spesifik negara (mis. regulasi K3 pabrik) wajib mengacu pada otoritas setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan ketentuan keselamatan sel robot Bab 4D ke tata letak nyata sel pengemasan. Sumber: ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan tombol reset pintu di dalam pagar sehingga operator bisa menekan reset sembari berdiri di jalur ayunan robot.</p>
  </details>

  <details>
  <summary><h3>D. Koordinasi Handshake antara PLC Lini, Robot, dan Mesin Karton</h3></summary>

  <p><strong>Catatan:</strong> Menghindari tabrakan waktu atau karton kosong akibat komunikasi tak sinkron antara stasiun penutup karton dan robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang sinyal handshake status siap-isi, penuh, dan jeda darurat antara PLC lini utama dan kontroler robot.</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal wajib: `LINE_RUN`, `CASE_PRESENT`, `CASE_FULL`, `ROBOT_HOME`, `CELL_FAULT`; penanganan situasi karton hilir menumpuk (downstream blocking) dan konveyor hulu kosong (starvation).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan handshake memakai logika dua arah: permintaan (`REQ`) ditahan sampai konfirmasi (`ACK`) diterima, lalu kedua sinyal turun teratur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hentikan sementara pemberian target baru bila `CASE_FULL` menyala; (2) parkir robot aman di atas zona tunggu; (3) lanjutkan sekuens otomatis hanya setelah karton baru terkonfirmasi `CASE_PRESENT`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa sinyal `CASE_FULL` dari stasiun penutup, robot terus menjatuhkan 4 botol tambahan di atas karton yang sudah penuh dan menghancurkan produk. Latihan: sebutkan dua bahaya apabila sinyal `ACK` dilewati dan hanya memakai pulsa 100 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi ERP untuk pencetakan label pengiriman otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan sekuensing yang dibahas secara umum pada Bab 16. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pulsa singkat tanpa handshake untuk menandakan karton siap sehingga pulsa hilang ketika robot sedang sibuk meletakkan barang.</p>
  </details>

  <details>
  <summary><h3>E. Uji Throughput, Bottleneck, dan Analisis Kasus Kegagalan Awal</h3></summary>

  <p><strong>Catatan:</strong> Memvalidasi laju produksi nyata sel pengemasan adaptif selama uji ketahanan kontinu sebelum serah terima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur pencapaian target unit/menit serta memetakan sumber gangguan awal yang menurunkan laju efektif.</p>
  <h4>Poin bahasan</h4>
  <p>Uji lari kontinu 4 jam pada beban penuh; pengukuran distribusi waktu siklus aktual; pelacakan penyebab produk terlewat (missed pick) dan alarm vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi pencapaian target E_{cell} = R_{aktual} / R_{target} × 100%. Target lulus SAT tipikal ≥ 95% dari kapasitas desain (≥ 38 dari 40 unit/menit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: (1) rekam jumlah kotak masuk vs kotak terkemas tiap 15 menit; (2) pisahkan waktu menunggu benda dari waktu gerak robot; (3) perbaiki dua penyebab teratas missed pick.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam uji awal 4 jam, throughput hanya 34 unit/menit (85%) karena 12% kotak tidak terbaca saat melewati sambungan rel konveyor yang bergetar. Penguatan rangka kamera langsung menaikkan angka ke 39 unit/menit (97,5%). Latihan: hitung persen produk terlewat jika dari 1.200 unit masuk hanya 1.152 unit berhasil diambil.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi penjadwalan multi-shift tidak dibahas dalam bab teknis ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 3 dan menyiapkan metrik evaluasi terpadu pada Bab 17. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim sel memenuhi target 40 unit/menit hanya dari pengukuran 10 detik saat produk diatur rapi oleh tangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Studi Kasus 4 (Bagian I): Instrumentasi Dasar Mesin Kompresor</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengawali studi kasus mesin utilitas kontinu (kompresor udara sekrup/torak) dengan merancang titik pengukuran fisik yang dibutuhkan untuk alarm prediktif dasar.</p>

  <details>
  <summary><h3>A. Profil Operasi Kompresor dan Mode Kegagalan Dominan</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi gejala fisik awal sebelum kompresor mengalami trip mendadak atau kerusakan bantalan mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan antara mode kegagalan umum kompresor terhadap variabel terukur seperti getaran, suhu, arus, dan tekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Kegagalan dominan: bantalan aus (naik getaran/suhu), filter oli/udara tersumbat (naik ΔP), kebocoran katup (suhu buang naik, tekanan turun), motor beban lebih (arus naik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus kerja kompresor utilitas: rasio waktu berbeban terhadap total waktu jalan λ_{load} = T_{load} / (T_{load} + T_{unload}) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan FMEA ringkas: buat tabel 4 kolom berisi (Mode Kegagalan, Gejala Awal, Sensor Pendeteksi, Waktu Peringatan Tipikal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kenaikan suhu oli buang dari 82 °C ke 94 °C selama 3 minggu sering muncul jauh sebelum kompresor trip di 105 °C akibat pendingin udara berdebu. Latihan: identifikasi gejala awal yang membedakan filter udara buntu dari kebocoran pipa distribusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis termodinamika siklus kompresi polytropik rinci berada pada rumpun Konversi Energi.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Studi Kasus 4 sebagai input data bagi logika predictive alarm Bab 12. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau sinyal trip darurat pabrikan sehingga tim perawatan selalu bertindak reaktif setelah pabrik kehilangan tekanan udara.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan dan Pemasangan Sensor Getaran RMS Dasar</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan sensor akselerometer industri 4–20 mA keluaran RMS kecepatan getaran agar mudah dibaca langsung oleh PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih rentang ukur, frekuensi respons, dan teknik pemasangan mekanis sensor getaran yang menjaga kualitas sinyal.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan nilai kecepatan getaran RMS (mm/s, 10–1.000 Hz) untuk pemantauan umum; pemasangan baut stud ulir dibanding magnet sementara; arah radial horizontal, vertikal, dan aksial pada rumah bantalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang sensor umum industri 0–25 mm/s RMS (4–20 mA). Pada beban konstan, ambang waspada tipikal mulai 4,5 mm/s dan bahaya di atas 7,1–11,2 mm/s (bergantung kelas mesin dan fondasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemasangan: (1) ratakan permukaan kontak rumah bantalan dari cat tebal; (2) pasang stud M6/M8 dengan torsi sesuai spesifikasi; (3) arahkan sumbu sensor radial pada zona beban bantalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perpindahan dari dudukan perekat lem ke baut stud langsung pada rumah bantalan menurunkan derau pembacaan frekuensi tinggi secara signifikan dan menjaga konsistensi tren harian. Latihan: hitung resolusi mm/s per langkah pada sensor 0–25 mm/s dengan ADC 12-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis spektrum FFT frekuensi bantalan (BPFO/BPFI) dan diagnosa vibrasi penuh milik rumpun Condition Monitoring.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi salah satu variabel utama dalam penggabungan alarm prediktif Bab 12. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan sensor getaran di atas penutup pelat tipis luar kompresor sehingga getaran pelat mengaburkan kondisi bantalan sesungguhnya.</p>
  </details>

  <details>
  <summary><h3>C. Instrumentasi Suhu, Tekanan Diferensial, dan Arus Motor</h3></summary>

  <p><strong>Catatan:</strong> Melengkapi pemantauan getaran dengan besaran proses termal, fluida, dan beban listrik agar konteks operasi selalu jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan lokasi pemasangan RTD, transduser tekanan diferensial, dan trafo arus (CT) pada sistem kompresor.</p>
  <h4>Poin bahasan</h4>
  <p>RTD Pt100 pada bantalan/oli/udara keluar; sensor ΔP pada filter udara dan separator oli; sensor arus RMS motor 3-fasa untuk memisahkan kondisi loaded vs unloaded.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi sederhana kenaikan daya: bila tekanan buang tetap tetapi arus motor naik ΔI%, efisiensi mekanis atau filter mengalami penurunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur integrasi: (1) pasangkan label unik di setiap transduser; (2) samakan laju cuplik PLC (mis. 1 Hz untuk suhu/tekanan/arus/RMS getaran); (3) tandai status `LOADED` sebagai syarat validasi tren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat kompresor berpindah ke mode unload, arus turun dari 78 A ke 26 A dan getaran ikut turun. Tanpa status `LOADED`, data rata-rata harian akan tercampur dan menyamarkan tren aus bantalan. Latihan: sebutkan dua manfaat memantau ΔP filter oli secara kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan kelistrikan harmonik motor berada di luar lingkup studi kasus ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan konteks multivariabel agar alarm Bab 12 tidak menghasilkan peringatan palsu. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat tren suhu atau arus kompresor tanpa merekam apakah mesin sedang berbeban penuh atau berputar tanpa beban.</p>
  </details>

  <details>
  <summary><h3>D. Pengkondisian Sinyal dan Pengecekan Integritas Pembacaan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan pembacaan analog bersih dari lonjakan transien dan langsung terdeteksi jika kabel sensor putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan validasi batas kabel putus (wire-break detection) serta filter rata-rata bergerak pada input analog kompresor.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang valid sinyal 4–20 mA (deteksi fault &lt; 3,6 mA atau &gt; 21,0 mA); filter lolos-rendah orde satu untuk meredam riak arus; perlindungan lonjakan tegangan di terminal panel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi sehat sensor 4–20 mA: 3,8 mA ≤ I_s ≤ 20,5 mA. Nilai 0 mA otomatis memicu status `SENSOR_FAULT`, bukan nilai fisik minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengolahan di PLC: (1) uji batas wire-break terlebih dahulu; (2) konversi linier arus ke satuan rekayasa; (3) terapkan filter rata-rata bergerak 10–30 detik untuk analisis tren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika kabel RTD Pt100 kendor dan menghasilkan bacaan -200 °C atau 0 mA, logika integritas segera menandai `SENSOR_FAULT` kuning agar tidak merusak grafik tren mingguan atau memicu trip keliru. Latihan: hitung nilai suhu terbaca jika sensor 0–150 °C (4–20 mA) menghasilkan arus 12 mA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rangkaian PCB penguat operasional analog.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin kabel dan sinyal yang diuji lebih lanjut di Bab 15. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan nilai mentah 0 mA ikut masuk ke perhitungan rata-rata harian sehingga menutupi kenaikan suhu aktual.</p>
  </details>

  <details>
  <summary><h3>E. Penyimpanan Historis Ringkas dan Persiapan Data Tren</h3></summary>

  <p><strong>Catatan:</strong> Menentukan interval pencatatan data yang cukup padat untuk menangkap gejala awal tanpa memenuhi memori kontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang skema pencatatan berkala (sampling + ring buffer) bagi 6 variabel utama kompresor selama 90 hari.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan data resolusi tinggi (1 s selama 10 menit terakhir saat trip) terhadap data tren jangka panjang (rata-rata 1–5 menit selama berbulan-bulan); penandaan ID status operasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan penyimpanan harian untuk 6 variabel float32 (4 B) + timestamp (8 B) dicatat setiap 60 s: (24+8) B × 1.440 sampel/hari ≈ 46 KB/hari (≈ 4,1 MB untuk 90 hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan retensi: simpan ring buffer lokal 30 hari di kartu memori HMI/edge gateway dan ekspor harian otomatis ke penyimpanan terpusat untuk analisis jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyimpan hanya rata-rata per menit memungkinkan riwayat 3 bulan dimuat dalam memori &lt; 5 MB sementara tetap merekam penuh perubahan suhu dan getaran selama beberapa minggu. Latihan: hitung ukuran data 90 hari jika pencatatan dinaikkan menjadi setiap 10 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Arsitektur basis data deret waktu berskala enterprise (InfluxDB/TimescaleDB) tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menyediakan data historis bersih untuk logika alarm Bab 12. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Merekam semua variabel setiap 100 ms tanpa strategi ring buffer sehingga kartu memori penuh dan berhenti mencatat sebelum 1 minggu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Studi Kasus 4 (Bagian II): Logika Predictive Alarm Tingkat Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan alarm dini berbasis ambang bertingkat, laju perubahan (rate-of-rise), dan konfirmasi kondisi untuk memberi waktu perawatan sebelum mesin berhenti.</p>

  <details>
  <summary><h3>A. Perbedaan Alarm Reaktif, Peringatan Dini, dan Predictive Alarm Dasar</h3></summary>

  <p><strong>Catatan:</strong> Membedakan alarm batas trip darurat dari indikator peringatan tren yang memberi jendela waktu intervensi terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan alarm kompresor ke dalam tiga lapis waktu respons agar tim perawatan tidak kewalahan.</p>
  <h4>Poin bahasan</h4>
  <p>Lapis 1: Trip proteksi (instan, lindungi alat); Lapis 2: Peringatan statis (peringatan dini batas tinggi); Lapis 3: Predictive alarm berbasis tren/laju kenaikan (waktu persiapan berhari-hari).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lead time peringatan T_{lead} = t_{trip,pred} - t_{alarm}. Sasaran predictive alarm dasar adalah T_{lead} minimal 1–7 hari agar perbaikan masuk jadwal pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks 3 tingkat: petakan setiap variabel ke batas (Info/Prediktif, High Warning, High-High Trip) beserta pihak yang wajib bertindak dan tindakan yang diharapkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk suhu oli kompresor, trip proteksi berada di 105 °C, warning statis di 95 °C, sedangkan alarm tren berbunyi bila suhu naik &gt; +1,5 °C/hari selama 3 hari berturut-turut meski baru mencapai 88 °C. Latihan: jelaskan mengapa alarm trip saja tidak cukup untuk pabrik operasi 24 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Model machine learning anomali multivariabel/deep learning berada pada rumpun PdM lanjut dan bidang 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan data sensor Bab 11 menjadi logika keputusan perawatan yang operasional. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang alarm prediktif terlalu dekat dengan nilai operasi normal sehingga memicu puluhan alarm palsu setiap hari.</p>
  </details>

  <details>
  <summary><h3>B. Metode Laju Perubahan (Rate-of-Rise) dan Estimasi Waktu ke Trip</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan kemiringan tren linier sederhana dari data beban penuh untuk memproyeksikan kapan suatu batas kritis tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kemiringan kenaikan harian dan estimasi waktu menuju ambang trip (Time-to-Threshold) secara deterministik.</p>
  <h4>Poin bahasan</h4>
  <p>Regresi linier jendela bergeser (mis. 7 hari); penyaringan hanya pada status `LOADED` dan suhu lingkungan stabil; rumus proyeksi linier sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju kenaikan m = (y_2 - y_1) / (t_2 - t_1). Estimasi waktu menuju batas trip Y_{trip}: T_{to-trip} = (Y_{trip} - y_{sekarang}) / m (hanya valid bila m &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aman: (1) pastikan jumlah data valid mencukupi; (2) periksa R² atau konsistensi kenaikan selama minimal 3 jendela berurutan; (3) tampilkan T_{to-trip} sebagai estimasi kasar, bukan kepastian mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: getaran bantalan naik stabil dari 2,6 mm/s menjadi 4,2 mm/s dalam 8 hari (m = 0,20 mm/s per hari). Dengan batas bahaya 7,1 mm/s, proyeksi linier memberi T_{to-trip} = (7,1 - 4,2)/0,20 = 14,5 hari. Latihan: hitung ulang T_{to-trip} bila laju naik berubah menjadi 0,50 mm/s per hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan degradasi eksponensial tahap akhir kerusakan bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan data tren 90 hari Bab 11E untuk aksi terjadwal yang terukur. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi kenaikan suhu 10 menit saat mesin baru dinyalakan (warm-up) sebagai prediksi kerusakan dalam 2 jam.</p>
  </details>

  <details>
  <summary><h3>C. Histeresis, Delay Konfirmasi, dan Pencegahan Alarm Chattering</h3></summary>

  <p><strong>Catatan:</strong> Menghilangkan bunyi alarm berulang di sekitar nilai ambang yang sering membuat operator mematikan lonceng peringatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang lebar pita histeresis serta pewaktu tunda konfirmasi (on-delay/off-delay) yang tepat bagi variabel lambat.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi histeresis ΔH (deadband reset); tunda pengaktifan t_{on} agar lonjakan sesaat tidak memicu peringatan; penguncian (latching) untuk alarm kritis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alarm aktif bila y &gt; Y_{alarm} selama t ≥ t_{on}, dan baru pulih bila y &lt; (Y_{alarm} - ΔH) selama t ≥ t_{off}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pedoman awal: pilih ΔH sebesar 3–5% dari skala kerja atau 2–3× deviasi derau normal, serta t_{on} = 10–30 s untuk suhu/tekanan dan 3–5 siklus sampel untuk getaran RMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika batas warning suhu 92 °C dengan ΔH = 3 °C dan t_{on} = 30 s, alarm tidak berbunyi saat suhu menyentuh 92,1 °C selama 5 detik, dan baru reset setelah suhu benar-benar turun di bawah 89 °C. Latihan: hitung berapa kali alarm berkedip jika tanpa histeresis saat suhu berayun 91,8–92,2 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar manajemen alarm penuh tingkat kilang (ANSI/ISA-18.2) dirujuk ke Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan kepercayaan operator terhadap HMI hasil retrofit Bab 3D dan Bab 6B. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang ambang peringatan tanpa histeresis sehingga menghasilkan ratusan log alarm identik dalam satu shift.</p>
  </details>

  <details>
  <summary><h3>D. Korelasi Lintas Variabel untuk Menekan Alarm Palsu</h3></summary>

  <p><strong>Catatan:</strong> Memadukan dua atau tiga sinyal fisik sederhana agar kenaikan beban normal atau cuaca panas tidak dianggap kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun aturan logika AND/selisih suhu (ΔT) guna membedakan gangguan nyata dari perubahan kondisi lingkungan.</p>
  <h4>Poin bahasan</h4>
  <p>Koreksi suhu lingkungan (ΔT = T_{oli} - T_{ruang}); validasi kenaikan getaran hanya saat motor `LOADED`; pengecekan arus tinggi bersama tekanan buang rendah sebagai ciri kebocoran katup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan suhu relatif bersih ΔT_{net} = T_{oli} - T_{ruang} (°C). Jika suhu ruang naik 6 °C di siang hari dan oli naik 6 °C, maka ΔT_{net} = tetap (bukan gangguan pendingin).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: tulis alarm sebagai syarat gabungan, misalnya `(Getaran &gt; 4,5 mm/s) AND (Mode == LOADED) AND (Durasi &gt; 60 s)` untuk menekan false positive.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat suhu pabrik naik dari 26 °C ke 34 °C di musim kemarau, alarm suhu oli absolut 90 °C berbunyi terus walau ΔT_{net} masih normal di 56 °C; beralih ke pemantauan ΔT_{net} menghapus alarm palsu tersebut. Latihan: tuliskan syarat gabungan untuk mendeteksi indikasi awal filter udara tersumbat.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem pakar berbasis aturan kompleks dan inferensi Bayesian di luar lingkup pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh sensor dari Bab 11C menjadi logika alarm yang cerdas namun transparan. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ambang statis absolut tanpa memeriksa apakah perubahan disebabkan suhu udara masuk atau perubahan beban produksi.</p>
  </details>

  <details>
  <summary><h3>E. Uji Validasi Alarm dan Integrasi ke Jadwal Pemeliharaan</h3></summary>

  <p><strong>Catatan:</strong> Menguji seluruh logika alarm prediktif menggunakan injeksi data simulasi dan mencatat respons tim perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan uji simulasi kenaikan sinyal bertahap serta mengukur rasio alarm benar terhadap alarm palsu.</p>
  <h4>Poin bahasan</h4>
  <p>Injeksi arus uji 4–20 mA untuk menyimulasikan tren kenaikan; pelacakan waktu respons teknisi; penghitungan Precision = TP / (TP + FP); rasionalisasi ambang tiap kuartal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio alarm berguna U_a = N_{alarm_valid} / N_{alarm_total} × 100%. Target sehat pasca-penyetelan minimal U_a ≥ 80%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur validasi: (1) uji sinyal ramp simulasi; (2) pastikan notifikasi HMI/email tercatat jelas; (3) pantau 30 hari operasi nyata dan revisi ambang bila terlalu sering memicu alarm tak bermakna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 10 peringatan dini pertama dalam 3 bulan, 8 mengonfirmasi filter benar-benar kotor atau kipas pendingin tersumbat (U_a = 80%) sementara 2 disebabkan perubahan musim. Latihan: hitung ulang U_a bila 5 dari 10 peringatan adalah alarm palsu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur organisasi tim maintenance atau perhitungan stok suku cadang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 4 dan menjadi contoh nyata KPI keandalan pada Bab 17. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan notifikasi email/SMS alarm ke manajer pabrik sebelum alarm palsu dibersihkan sehingga notifikasi segera diabaikan semua orang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Analisis Trade-Off Teknis: Retrofit versus Pengadaan Mesin Baru</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan kerangka keputusan rekayasa yang objektif untuk memilih antara memperbarui mesin lama atau menggantinya dengan mesin baru — tanpa memasuki kajian finansial NPV/IRR penuh.</p>

  <details>
  <summary><h3>A. Matriks Kelayakan Teknis Retrofit vs Mesin Baru</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kedua opsi berdasarkan kondisi mekanis, ketersediaan suku cadang, kepatuhan safety, dan target kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan pembobotan kriteria teknis untuk memetakan kecenderungan keputusan retrofit atau ganti baru.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria inti: integritas rangka mekanis, jarak ke batas kinerja maksimum, ketersediaan suku cadang, kemudahan pemenuhan keselamatan standar baru, dan jendela downtime instalasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kelayakan tertimbang S_{opt} = ∑ w_i · s_i, dengan ∑ w_i = 1 dan s_i ∈ [1, 5] (5 = paling menguntungkan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) tetapkan bobot w_i sesuai prioritas pabrik sebelum menilai; (2) beri skor tiap opsi berdasarkan data audit Bab 2; (3) hitung selisih skor dan lakukan uji sensitivitas bobot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mesin press berangka baja sehat namun butuh keselamatan modern dan logging (w_mek = 0,3, w_downtime = 0,25, w_safety = 0,25, w_cap = 0,2), retrofit mencetak skor 4,1 vs mesin baru 3,4 karena waktu henti jauh lebih singkat. Latihan: jelaskan kriteria tunggal yang langsung membatalkan opsi retrofit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan arus kas terdiskonto (NPV/IRR) atau pajak korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil audit mekanis dan listrik dari Bab 2 sebagai dasar perbandingan. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih opsi retrofit semata karena biaya awal tampak rendah tanpa memeriksa apakah rangka mekanis masih mampu mencapai toleransi baru.</p>
  </details>

  <details>
  <summary><h3>B. Batas Kinerja Mekanis dan Risiko Usang Suku Cadang</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan usaha memodernisasi mesin lama justru menemui dinding fisik atau kelangkaan komponen mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali tanda-tanda kelelahan struktur, desain usang (obsolete), dan biaya perbaikan mekanis tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <p>Rangka retak/melengkung permanen; komponen hidrolik/mekanis khusus yang sudah tidak diproduksi (end-of-life); keterbatasan kecepatan motor/transmisi asli terhadap target throughput baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang teknis praktis: jika perkiraan lingkup penggantian komponen mekanis dan kontrol sekaligus melebihi batas praktis (mis. &gt; 70% bagian utama berubah), mesin baru umumnya lebih rendah risiko.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa batas: (1) cek status produksi pabrikan (active vs obsolete) untuk gearbox/silinder/spindel; (2) ukur kelurusan sumbu; (3) periksa batas laju termal/kecepatan asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila target produksi dinaikkan dari 30 ke 60 unit/menit pada mesin pengisi ber-cam mekanis tua, mengganti PLC saja tidak mampu menggandakan kecepatan cam tanpa merombak seluruh penggerak. Latihan: sebutkan 2 bukti teknis yang mendorong pilihan membeli mesin baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses lelang pengadaan vendor mesin baru.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan proyek akibat ekspektasi berlebihan pada mesin tua. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fakta bahwa gearbox utama mesin sudah berhenti diproduksi sehingga satu kerusakan tahun depan melumpuhkan investasi retrofit.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan Risiko Downtime Instalasi dan Kurva Pembelajaran</h3></summary>

  <p><strong>Catatan:</strong> Menilai dampak waktu henti produksi serta kemudahan adaptasi operator antara kedua jalur proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan lama jendela shutdown, kerumitan fondasi/utilitas baru, dan waktu pemulihan laju produksi (ramp-up).</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan retrofit pada tata letak/fondasi tetap dan familiaritas mekanik; risiko kabel tersembunyi dan ketidaksesuaian dokumentasi; kebutuhan pelatihan ulang penuh pada mesin baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu hilang produksi T_{loss} = T_{shutdown} + T_{ramp-up} × (1 - η_{avg}), dengan η_{avg} rata-rata laju produksi selama fase penyesuaian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: bandingkan dua skenario berdasarkan total jam produksi hilang, bukan hanya hari pemasangan di jadwal kontraktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin baru butuh pembongkaran fondasi dan 10 hari instalasi + 15 hari ramp-up (70% kapasitas → setara 14,5 hari hilang), sedangkan retrofit panel pra-rakit cukup 2 hari shutdown + 4 hari ramp-up (85% → setara 2,6 hari hilang). Latihan: hitung selisih jam produksi hilang untuk operasi 16 jam/hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kehilangan pendapatan per jam diserahkan kepada tim manajemen bisnis.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan strategi pra-rakit panel Bab 3E dan komisioning Bab 6C. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jadwal proyek retrofit hanya dari waktu pasang komponen tanpa menyertakan waktu uji keselamatan dan ramp-up operator.</p>
  </details>

  <details>
  <summary><h3>D. Beban Kepatuhan Keselamatan dan Integrasi Digital</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan usaha memenuhi standar ISO 12100/13849-1 dan konektivitas data pada mesin lama versus mesin baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi komponen pengaman tambahan serta gateway data yang diperlukan agar mesin retrofit setara standar modern.</p>
  <h4>Poin bahasan</h4>
  <p>Mesin baru umumnya hadir dengan panel IEC 60204-1 dan sertifikasi siap pakai; mesin retrofit menuntut modifikasi pagar, safety relay, dan pemetaan ulang seluruh gambar as-built.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesenjangan keselamatan ΔS diukur dari jumlah fungsi keselamatan wajib (PL_r) yang belum terpenuhi pada kondisi awal mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit kesenjangan: (1) petakan seluruh persyaratan standar pada kedua opsi; (2) pastikan semua biaya/waktu rekayasa keselamatan dimasukkan sejak awal ke ruang lingkup retrofit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah mesin lama tanpa pagar interlock atau penutup daya membutuhkan penambahan safety PLC, 4 sakelar pintu, dan modifikasi rangka pagar sehingga pekerjaan keselamatan memakan 35% dari total waktu rekayasa retrofit. Latihan: sebutkan dua keuntungan konektivitas bawaan (OPC UA/MQTT) pada mesin baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses perolehan sertifikat impor atau bea cukai mesin baru.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kerangka standar Bab 4 untuk membuat perbandingan yang adil. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan retrofit tanpa fitur keselamatan modern secara langsung terhadap mesin baru yang sudah dilengkapi paket pengaman lengkap.</p>
  </details>

  <details>
  <summary><h3>E. Keputusan Hibrid dan Peta Jalan Pembaruan Bertahap</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan opsi tengah berupa retrofit bertahap per modul guna mengurangi risiko teknis dan membagi beban downtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang rencana pembaruan bertahap (tahap sensor/data → tahap kontrol/safety → tahap adaptasi lanjutan).</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1: akuisisi data tanpa mengubah logika inti; Tahap 2: penggantian panel/PLC dan keselamatan; Tahap 3: penambahan kontrol adaptif atau integrasi visi/robot.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tahap menghasilkan nilai mandiri terukur dan memiliki titik henti aman (stage-gate) sebelum melanjutkan ke tahap berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur stage-gate: pastikan data baseline Tahap 1 membuktikan akar masalah sebelum mengucurkan waktu shutdown besar untuk Tahap 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lini kompresor tua, Tahap 1 memasang sensor getaran/suhu dan alarm dini selama akhir pekan biasa (downtime 4 jam), sementara penggantian panel kontrol daya besar baru dilakukan saat jadwal shutdown tahunan. Latihan: susun dua tahap retrofit untuk mesin pengemasan manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan portofolio belanja modal tahunan pabrik berada di luar cakupan teknis ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka tiga bab pelajaran kegagalan integrasi nyata (Bab 14–16). Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan seluruh perubahan besar (sensor, kontrol, safety, visi, dan jaringan ERP) dalam satu akhir pekan tunggal tanpa tahap pengujian antara.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pelajaran Kegagalan Integrasi: Grounding, Bonding, dan Loop Tanah</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah kasus kegagalan lapangan akibat sistem pentanahan yang buruk pada proyek retrofit serta langkah praktis perbaikannya.</p>

  <details>
  <summary><h3>A. Perbedaan Safety Grounding (PE) dan Referensi Sinyal 0 V</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan kesalahan umum yang menyamakan kabel pengaman sengatan listrik dengan jalur balik referensi elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan fungsi konduktor protective bonding (PE) dari common 0 V kontrol serta cara menghubungkannya dengan aman.</p>
  <h4>Poin bahasan</h4>
  <p>Tujuan PE menurut IEC 60204-1 (mengalirkan arus gangguan ke tanah demi memutus proteksi); jalur balik 0 V DC PSU; risiko lonjakan potensial saat arus balik motor menumpang jalur 0 V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda potensial gangguan ΔV = I_{fault} · R_{PE} (V). Nilai resistansi jalur PE harus serendah mungkin (&lt; 0,1 Ω uji kontinuitas lokal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemasangan: (1) hubungkan PE semua pintu, rangka, dan bodi motor langsung ke busbar PE utama; (2) referensikan terminal 0 V PSU hanya di satu titik terkendali (bila disyaratkan desain), bukan tersebar sembarangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika baut PE panel belakang berkarat (resistansi naik menjadi 2 Ω), arus bocor filter VFD 0,5 A langsung mengangkat potensial rangka panel sebesar 1 V dan mengacaukan pembacaan termokopel. Latihan: jelaskan mengapa jalur PE tidak boleh dipakai sebagai konduktor balik daya 24 V DC.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain penangkal petir gedung dan pentanahan gardu induk berada di rumpun Teknik Tenaga Listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip panel listrik Bab 4C pada studi kegagalan nyata lapangan. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan baut rangka cat tebal sebagai titik grounding tanpa mengerik lapisan cat terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme Terjadinya Ground Loop dan Gejala di Layar HMI</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana dua titik tanah berjarak jauh menciptakan arus liar yang muncul sebagai drift atau riak angka sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola gangguan ground loop pada sinyal analog serta mengisolasi sumber beda potensial tanahnya.</p>
  <h4>Poin bahasan</h4>
  <p>Dua titik sambungan ke bumi dengan beda potensial V_g; arus loop I_g = V_g / R_{loop}; munculnya offset DC atau dengung 50/60 Hz pada bacaan suhu dan tekanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan derau yang ditambahkan ke sinyal analog: V_{noise} = I_g · R_{common} (V). Pada resistansi 1 Ω dan arus 0,05 A, muncul galat 50 mV (setara 0,5% skala 0–10 V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diagnosa: (1) ukur tegangan AC dan DC antara common sensor lokal dan busbar 0 V panel; (2) putus sementara sambungan shield di satu ujung; (3) amati apakah angka HMI kembali tenang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor suhu berjarak 40 m yang dihubungkan ke panel utama dan disambung juga ke rangka pipa lokal menampilkan lompatan ±4 °C setiap kali mesin las terdekat menyala. Latihan: hitung galat arus setara bila tegangan derau 0,5 V muncul pada input 0–10 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain jaringan pentanahan substasiun tegangan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan teknik perisai kabel dan isolasi pada Bab 15. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah filter perangkat lunak berat di PLC untuk menyembunyikan drift sensor yang sebenarnya disebabkan ground loop fisik.</p>
  </details>

  <details>
  <summary><h3>C. Topologi Star Grounding versus Daisy-Chain di Dalam Panel</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa pengkabelan seri antar-terminal tanah memperparah gangguan saat beban arus tinggi menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang tata letak busbar pentanahan dan distribusi 0 V berbentuk bintang (star point) di dalam panel retrofit.</p>
  <h4>Poin bahasan</h4>
  <p>Jalur arus tinggi (VFD, kontaktor, rem dinamis) yang tidak boleh berbagi jalur pendek dengan PSU sensor analog; pemakaian busbar tembaga berlubang baut terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada jalur daisy-chain, perubahan arus beban besar di_1/dt menghasilkan tegangan ganggu ΔV = L (di_1/dt) + R i_1 pada seluruh perangkat di hilirnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tata letak panel: (1) tarik kabel ground VFD dan motor langsung ke busbar utama; (2) pisahkan jalur 0 V daya solenoid dari 0 V PLC/AI; (3) gunakan kabel tembaga pendek dan lebar untuk bonding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan kabel ground PSU 24 V analog dari terminal VFD langsung ke busbar bintang panel menghilangkan kedipan nilai timbangan ±50 gram saat motor konveyor berakselerasi. Latihan: gambarkan skema perbedaan koneksi bintang dan seri untuk 4 perangkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci ukuran penampang kabel pembumian gedung besar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi standar layout panel IEC 60204-1 Bab 4C dan Bab 15. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kabel ground servo drive ke baut terminal PLC hanya karena lokasinya kebetulan paling dekat.</p>
  </details>

  <details>
  <summary><h3>D. Solusi Isolasi Galvanis untuk Sinyal Lapangan Jarak Jauh</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan signal isolator dan optocoupler sebagai pemutus jalur arus loop tanah antar-zona pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih modul isolator analog atau input terisolasi kanal-ke-kanal untuk melindungi kartu I/O PLC.</p>
  <h4>Poin bahasan</h4>
  <p>Kegagalan akibat input PLC non-isolated (berbagi common internal); penerapan isolasi magnetik/optik 1,5–2,5 kV; manfaat sinyal 4–20 mA terisolasi pada jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolator galvanis memutus jalur arus DC/frekuensi rendah antar-sisi (R_{iso} &gt; 10 MΩ) sehingga potensial tanah V_g tidak dapat mengalir ke input ADC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: (1) pasang isolator bila kabel melewati lintas gedung/panel daya berbeda; (2) prioritaskan modul AI terisolasi antar-kanal untuk sensor berharga tinggi atau rawan hubung singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambahkan isolator 4–20 mA pada 2 sensor tekanan kompresor di ruang terpisah langsung menghilangkan reset acak modul AI yang sebelumnya terjadi tiap 2–3 minggu. Latihan: sebutkan dua gejala kerusakan ketika input non-isolated diberi tegangan common-mode berlebih.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain transformator isolasi internal tidak dibahas dalam bab integrasi ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi cepat dan andal saat meretrofit pabrik tua yang sistem tanahnya tak seragam. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai catu daya 24 V DC bersama tanpa isolasi untuk sensor lapangan jauh sekaligus koil kontaktor berat.</p>
  </details>

  <details>
  <summary><h3>E. Protokol Audit Grounding Pra-Komisioning di Lapangan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun checklist pemeriksaan fisik dan pengukuran sederhana sebelum listrik utama mesin hasil retrofit dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan verifikasi kontinuitas PE, kekencangan baut terminal, dan pemisahan jalur tanah dengan alat ukur standar.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan visual (cat dikerik, washer gigi terpasang, kabel hijau-kuning jelas); pengukuran kontinuitas PE (&lt; 0,1 Ω); uji tegangan netral-ke-ground (&lt; 1–2 V AC tipikal sehat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas pemeriksaan cepat lapangan: R_{PE} ≤ 0,1 Ω antar-bagian logam terbuka ke terminal PE utama, dan V_{N-PE} rendah tanpa lonjakan besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: (1) matikan daya (LOTO) lalu ukur kontinuitas tiap pintu panel dan rangka motor; (2) tandai torsi baut terminal busbar dengan spidol inspeksi; (3) catat hasil di laporan komisioning.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit pra-komisioning pada sel pengemasan menemukan pintu panel kontrol belum terhubung kabel fleksibel bonding ke rangka utama, sehingga langsung diperbaiki sebelum uji daya. Latihan: sebutkan 3 titik logam yang wajib diuji kontinuitas PE pada mesin CNC retrofit.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji elektroda tanah eksternal (metode Fall-of-Potential) dilakukan oleh teknisi listrik berlisensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan berlanjut langsung ke masalah kabel, perisai, dan EMC pada Bab 15. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati uji kontinuitas PE dan hanya mengandalkan pengecekan visual sekilas pada kabel hijau-kuning.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pelajaran Kegagalan Integrasi: Derau Sinyal, Kabel, dan EMC</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sumber gangguan elektromagnetik utama di lingkungan mesin retrofit (terutama VFD, servo, dan koil induktif) serta langkah penjinakan praktisnya.</p>

  <details>
  <summary><h3>A. Sumber Derau Utama di Panel Retrofit: VFD, Servo, dan Beban Induktif</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi pelaku gangguan elektromagnetik terbesar ketika penggerak kecepatan variabel dimasukkan ke panel mesin lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme kopling kapasitif dan induktif dari kabel motor PWM serta lonjakan transien koil kontaktor.</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi switching PWM (2–16 kHz) dan harmoniknya; lonjakan dv/dt tinggi pada kabel motor tak berperisai; percikan balik (inductive kickback) saat kontaktor/solenoid DC dimatikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan induksi diri koil saat diputus: V_L = -L (di/dt) dapat mencapai ratusan volt bila tidak ada peredam (flyback diode atau RC snubber).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi sumber: (1) catat apakah gangguan HMI/sensor muncul hanya saat VFD berputar atau saat kontaktor melepas; (2) cek keberadaan diode pada koil DC dan snubber pada koil AC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solenoid katup 24 V DC tanpa flyback diode memancarkan lonjakan kejut &gt; 150 V setiap siklus sehingga mereset pembacaan encoder posisi pada sel pengemasan. Latihan: jelaskan perbedaan peredam yang dipakai pada koil DC versus koil AC.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar uji ruang anekoik EMC produk pabrikan (IEC 61000-6-2/4) dirujuk sebagai acuan desain komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan diagnosis masalah kelistrikan dari Bab 14 ke mitigasi kabel dan penapisan. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus peredam snubber bawaan kontaktor saat merapikan kabel panel lama karena dianggap aksesori tidak penting.</p>
  </details>

  <details>
  <summary><h3>B. Teknik Perisai Kabel (Shielding) dan Terminasi 360 Derajat</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menghubungkan perisai kabel (braided shield) dengan benar agar gangguan frekuensi tinggi dibuang ke tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kinerja terminasi klem 360° dibandingkan metode pilin panjang (pigtail) pada kabel motor dan sinyal cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan perisai anyam untuk frekuensi tinggi dan foil untuk frekuensi rendah; bahaya pigtail panjang bertindak sebagai induktor antena; aturan pembumian shield satu ujung (analog) vs dua ujung (daya motor VFD).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi pigtail tipikal ≈ 10 nH/cm. Pada panjang 10 cm (100 nH) dan frekuensi derau 10 MHz, impedansinya X_L = 2π f L ≈ 6,3 Ω — jauh mengurangi efektivitas perisai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur terminasi: (1) untuk kabel motor VFD, kupas selubung luar dan jepit anyaman shield 360° dengan klem EMC tepat di pelat masuk panel dan di rumah motor; (2) untuk sinyal analog rendah, hindari loop tanah dengan membumikan di sisi panel saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti sambungan pigtail 15 cm menjadi klem 360° pada kabel motor VFD 7,5 kW memangkas lonjakan derau pada sensor tekanan di sampingnya hingga lebih dari 70%. Latihan: hitung impedansi pigtail 15 cm pada frekuensi 5 MHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis teori saluran transmisi frekuensi radio (GHz) berada di luar cakupan otomasi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Diaplikasikan pada kabel encoder, kamera visi (Bab 9), dan motor VFD (Bab 5). Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilin perisai kabel motor VFD sepanjang 20 cm lalu menyambungkannya dengan selotip ke baut cat di sisi pintu panel.</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan Rute Kabel dan Aturan Persilangan Tegak Lurus</h3></summary>

  <p><strong>Catatan:</strong> Menyusun aturan tata letak trunking kabel untuk menekan kopling medan magnet dan medan listrik antar-kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan jarak pemisahan minimum serta teknik persilangan 90° apabila kabel daya dan sinyal terpaksa berpotongan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan 3 kelas kabel (Daya AC/PWM, Kontrol 24 V DC, Sinyal Analog/Komunikasi); jarak minimum ≥ 100–200 mm; hindari sejajar panjang; persilangan tegak lurus 90°.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi timbal balik magnetik M antar-dua kabel sejajar berbanding lurus dengan panjang sejajar L_par dan berkurang seiring bertambahnya jarak d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist jalur kabel: (1) gunakan duct/trunking terpisah atau sekat logam terbumikan; (2) jika harus melintas, silangkan tepat 90°; (3) jangan menggulung sisa kabel sinyal panjang dekat VFD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan kabel komunikasi kamera Ethernet sejauh 200 mm dari bundel kabel daya servo menghilangkan kejadian frame drop acak yang sebelumnya muncul 3 kali per jam. Latihan: sebutkan 3 akibat menggulung sisa kabel sensor analog tepat di bawah heatsink VFD.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan elemen hingga (FEA) medan elektromagnetik kabel tidak dibahas di bab praktis ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan aturan pemisahan kabel Bab 5E dengan landasan fisika EMC. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel sinyal sensor 4–20 mA rapat-rapat memakai cable tie langsung ke kabel daya motor 3-fasa supaya tampak rapi.</p>
  </details>

  <details>
  <summary><h3>D. Filter Saluran EMI, Ferrite Core, dan Catu Daya Bersih</h3></summary>

  <p><strong>Catatan:</strong> Memilih komponen penyaring praktis untuk meredam gangguan frekuensi tinggi yang sudah terlanjur masuk ke jalur suplai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan filter EMI masukan VFD, inti ferit (ferrite choke), dan PSU terpisah guna menstabilkan pembacaan kontroler.</p>
  <h4>Poin bahasan</h4>
  <p>Line reactor/filter EMI di masukan daya VFD; pemasangan clamp-on ferrite core pada kabel sinyal terganggu; pemisahan PSU 24 V DC untuk beban induktif (solenoid/rem) vs logika bersih (PLC/sensor).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Redaman impedansi umum ferrite core efektif pada rentang MHz; gunakan 2–3 lilitan kabel melewati inti ferit bila masih tersedia ruang karena impedansi meningkat sebanding kuadrat jumlah lilitan (∝ N^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penempatan: (1) pasang filter sedekat mungkin dengan sumber derau (VFD); (2) pastikan pelat logam filter terhubung erat tanpa cat ke pelat belakang panel; (3) pisahkan suplai PSU bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memisahkan catu daya 24 V DC untuk 12 katup solenoid dari suplai PLC/HMI ditambah 2 lilitan inti ferit pada kabel sinyal encoder mengakhiri keluhan layar HMI sering berkedip. Latihan: berapa kali lipat impedansi ferit naik ketika kabel dililit 3 kali dibanding 1 kali?</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan filter pasif RLC kustom dari komponen diskret berada di rumpun Elektronika Daya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lapisan pelengkap jika perbaikan jalur kabel fisik Bab 15B–15C masih menyisakan riak kecil. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang filter EMI hanya dengan kabel panjang menggantung tanpa menempelkan bodi logamnya langsung ke pelat panel terbumikan.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus Singkat Pemecahan Masalah Derau Intermiten</h3></summary>

  <p><strong>Catatan:</strong> Merangkum alur pelacakan sistematis ketika mesin retrofit mengalami gangguan aneh yang hanya muncul sesekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode eliminasi biner (mati-nyala subsistem, pencatatan osiloskop) untuk menemukan akar derau.</p>
  <h4>Poin bahasan</h4>
  <p>Pola masalah intermiten (hanya terjadi saat jam sibuk/saat mesin sebelah aktif); pencatatan log stempel waktu kejadian; pemeriksaan kencang kabel dan suhu panel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Teknik eliminasi: matikan satu sumber beban besar dalam satu waktu sambil memantau pita variasi bacaan sensor (min-max dalam 60 s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 langkah: (1) ulangi kondisi pemicu secara konsisten; (2) pantau tegangan suplai 24 V &amp; sinyal dengan osiloskop/meter peak-hold; (3) pisahkan kabel dugaan satu per satu; (4) terapkan perbaikan fisik lalu verifikasi ulang 48 jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal timbangan pabrik berlonjak setiap pukul 10.00 tepat; pemeriksaan log waktu mengungkap kompresor cadangan 55 kW otomatis start di jam itu lewat trafo yang sama dan memicu penurunan tegangan sesaat. Latihan: sebutkan dua data penting yang wajib direkam ketika melacak derau intermiten.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kualitas daya harmonik penuh utilitas pabrik ditangani oleh konsultan tenaga listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menyiapkan transisi ke kegagalan logika sekuensing di Bab 16. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti modul PLC baru berkali-kali padahal sumber masalah sebenarnya adalah lonjakan tegangan dari mesin sebelah atau kabel kendor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pelajaran Kegagalan Integrasi: Sekuensing, Interlock, dan Race Condition</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah cacat logika perangkat lunak dan koordinasi waktu nyata yang sering lolos saat pengujian laboratorium tetapi memicu macet atau tabrakan di lantai produksi.</p>

  <details>
  <summary><h3>A. Race Condition akibat Perbedaan Kecepatan Pindai dan Latensi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana dua peristiwa yang tiba hampir bersamaan menghasilkan urutan eksekusi salah yang sulit diulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola race condition antara sinyal sensor cepat, perintah HMI, dan waktu pindai PLC serta cara menghilangkannya.</p>
  <h4>Poin bahasan</h4>
  <p>Kejadian sinyal berubah di tengah siklus pindai; pembacaan input dua kali yang berbeda nilainya dalam satu scan; solusi salinan input tersinkronisasi (input image table) dan penguncian transisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua kejadian berbeda tiba dalam jendela Δt &lt; T_{scan}, urutan logisnya menjadi tak terduga tanpa mekanisme latch perangkat keras atau state machine tegas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemrograman: (1) baca seluruh input di awal siklus ke memori sementara; (2) hindari menguji kondisi satu sensor pada dua rung berbeda jika bisa berubah cepat; (3) gunakan handshake `REQ/ACK` antar-modul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tombol `START` dari HMI tiba tepat pada siklus yang sama ketika sinyal `PART_OK` baru berubah dari 0 ke 1 selama 1 ms, membuat silinder menjepit kosong satu kali setiap 500 siklus. Latihan: jelaskan mengapa penggunaan input image table mencegah kontradiksi di dalam satu scan.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi formal model-checking perangkat lunak (SPIN/TLA+) tidak dibahas di buku terapan ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin sinkronisasi waktu nyata dari Bab 3C dan Bab 10D. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan sensor rusak karena masalah hanya muncul 1 kali per 1.000 siklus padahal penyebabnya adalah race condition kode.</p>
  </details>

  <details>
  <summary><h3>B. Deadlock dan Starvation pada Antrean Stasiun Berurutan</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kebuntuan total ketika dua stasiun saling menunggu izin gerak tanpa adanya mekanisme pemulihan waktu habis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang timeout pengawas dan kondisi pelepasan aman agar sistem otomatis tidak membeku diam selamanya.</p>
  <h4>Poin bahasan</h4>
  <p>Pola deadlock klasik (Stasiun A menunggu B selesai, B menunggu A mengirim); starvation akibat prioritas tak adil; penambahan watchdog state timeout.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Timeout keadaan t_{to} = 1,5–2,0 × t_{step,max}, dengan t_{step,max} durasi wajar terlama satu langkah gerak mekanis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencegahan: (1) petakan semua syarat tunggu di diagram keadaan; (2) pastikan setiap keadaan tunggu memiliki cabang keluar `TIMEOUT` menuju alarm jelas yang menyebut sinyal mana yang belum hadir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sel CNC dan robot, pintu CNC gagal mengirim status `DOOR_OPEN` karena switch sedikit bergeser; adanya watchdog 10 s menampilkan pesan `WAIT_CNC_DOOR_OPEN` sehingga operator langsung tahu masalahnya dalam detik ke-10. Latihan: tuliskan dua kondisi yang wajib ada agar suatu keadaan tunggu tidak bisa membeku tanpa keterangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori graf Petri net untuk analisis deadlock kompleks dirujuk ke bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat keandalan state machine Bab 6A dan koordinasi Bab 10D. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan mesin berhenti diam tanpa pesan alarm saat satu kondisi interlock tidak terpenuhi selama berjam-jam.</p>
  </details>

  <details>
  <summary><h3>C. Bahaya Latching Tak Sengaja dan Pemulihan Pasca-Daya Padam</h3></summary>

  <p><strong>Catatan:</strong> Menjamin mesin tidak langsung bergerak sendiri ketika listrik kembali menyala setelah pemadaman mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan bit memori retentif (untuk penghitung/resep) dari bit perintah gerak (non-retentif) agar startup selalu aman.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko bit perintah silinder/motor ikut tersimpan di memori retentif; reset paksa ke keadaan `IDLE/INIT` saat boot; verifikasi posisi fisik aktual sebelum mengizinkan Auto kembali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai IEC 60204-1, pemulihan catu daya tidak boleh memicu pengaktifan ulang otomatis berbahaya pada mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist startup: (1) seluruh koil perintah gerak dan bit `AUTO_RUN` wajib bernilai 0 pada scan pertama (`FIRST_SCAN`); (2) tampilkan status `POWER_RECOVERY_REQUIRED` hingga operator menekan tombol reset &amp; home.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah listrik padam sesaat, memori retentif menyimpan status `VALVE_CLOSE = 1` sehingga saat listrik kembali, silinder langsung menutup sebelum tangan operator menjauh. Menghapus sifat retentif pada koil aktuator menutup celah bahaya ini. Latihan: sebutkan 3 data yang BOLEH bersifat retentif dan 3 yang TIDAK BOLEH.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sizing UPS untuk server pabrik besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan keselamatan pemulihan daya Bab 4C dan prosedur komisioning Bab 6C. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh seluruh tag global di blok memori retentif demi kemudahan pemrograman tanpa memisahkan status produksi dari perintah gerak.</p>
  </details>

  <details>
  <summary><h3>D. Interlock Lapis Perangkat Lunak vs Interlock Perangkat Keras</h3></summary>

  <p><strong>Catatan:</strong> Mempertegas mana penguncian yang cukup dijaga logika PLC standar dan mana yang wajib dikunci secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengalokasikan setiap syarat interlock ke lapis perlindungan yang tepat sesuai tingkat keparahan risiko.</p>
  <h4>Poin bahasan</h4>
  <p>Interlock proses (mencegah produk cacat/tumpuk — boleh di PLC standar); interlock keselamatan manusia (mencegah cedera — wajib di safety relay/PLC); pencegahan tabrakan mekanis berat (sebaiknya berlapis ganda).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip pertahanan berlapis: jangan mengandalkan satu bit variabel perangkat lunak sebagai satu-satunya penghalang kerusakan mahal atau cedera fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemisahan: setiap skenario cedera S1/S2 merujuk ke PL_r (ISO 13849-1) dan ditangani di luar logika aplikasi PLC non-safety.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penguncian agar dua meja putar tidak bertabrakan dilengkapi baik oleh izin PLC maupun limit switch fisik pemutus daya gerak (hardware overtravel). Latihan: klasifikasikan 4 interlock mesin press ke dalam kategori proses atau kategori keselamatan manusia.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian desain rangkaian relay pengaman dual-channel merujuk langsung ke manual perangkat safety.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang prinsip isolasi lapisan Bab 3A dan ISO 13849-1 Bab 4B. Sumber: ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus limit switch overtravel keras pada sumbu linier dengan alasan batas posisi sudah ditulis di dalam kode program.</p>
  </details>

  <details>
  <summary><h3>E. Pencatatan Flight Recorder (Sequence Log) untuk Diagnosis Cepat</h3></summary>

  <p><strong>Catatan:</strong> Menyimpan 50–100 transisi kejadian terakhir sebelum alarm muncul agar kegagalan langka dapat direkonstruksi akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang buffer melingkar sederhana berisi stempel waktu milidetik, nomor keadaan, dan perubahan I/O kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah hilangnya bukti saat operator langsung menekan reset; perekaman otomatis saat terjadi fault (post-trigger freeze); penghematan jam kerja pelacakan masalah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu entri log ringkas (timestamp 8 B + ID event 2 B + kode nilai 2 B = 12 B). Menyimpan 1.000 kejadian terakhir hanya memakan memori 12 KB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur implementasi: (1) catat setiap perubahan state dan sinyal interlock utama ke ring buffer; (2) bekukan salinan buffer begitu alarm kritis aktif; (3) tampilkan 20 kejadian terakhir langsung di layar diagnostik HMI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat robot berhenti misterius seminggu sekali, flight recorder membuktikan bahwa sensor pintu bergetar putus selama 80 ms tepat sebelum sinyal `ROBOT_PAUSE` aktif, langsung mengarahkan teknisi ke baut braket pintu yang longgar. Latihan: sebutkan 4 peristiwa wajib dicatat dalam sequence log sel pengemasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem pelacakan log SIEM tingkat perusahaan berada di bidang keamanan siber IT.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup klaster kegagalan integrasi Bab 14–16 dan mendukung pelaporan kasus Bab 18. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus semua riwayat kejadian secara otomatis ketika operator menekan tombol Reset Alarm.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Metrik Evaluasi Keberhasilan Retrofit Berbasis KPI Operasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan kerangka pengukuran kinerja operasi pasca-retrofit menggunakan definisi baku ISO 22400-2 agar hasil empat studi kasus dapat dibandingkan secara obyektif.</p>

  <details>
  <summary><h3>A. Penerapan Rumus OEE Baku Menurut ISO 22400-2:2014</h3></summary>

  <p><strong>Catatan:</strong> Menghindari salah hitung OEE akibat definisi waktu henti terencana yang berbeda-beda antar-bagian pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung Availability, Effectiveness, dan Quality Ratio memakai elemen waktu baku ISO 22400-2.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen waktu baku: POT (Planned Operation Time), PDT (Planned Downtime), PBT = POT - PDT, APT (Actual Production Time), PRI (Planned Run Time per Item), PQ (Produced Quantity), GQ (Good Quantity).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OEE = (APT / PBT) × ((PRI × PQ) / APT) × (GQ / PQ). Perhatikan bahwa komponen pembilang-penyebut saling konsisten dan tanpa unit (rasio).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit perhitungan: (1) tetapkan daftar baku PDT sebelum proyek mulai; (2) pakai PRI spesifikasi desain mesin (bukan rata-rata historis lambat); (3) jangan menghitung ulang produk rework sebagai GQ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika PBT = 420 menit, APT = 370 menit, PRI = 0,05 menit/unit (3 s/unit), PQ = 6.300 unit, GQ = 6.111 unit, maka A = 88,10%, E = (0,05×6.300)/370 = 85,14%, Q = 97,00%, sehingga OEE = 72,75%. Latihan: hitung ulang OEE jika PQ turun ke 5.880 unit dengan APT tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi TEEP (Total Effective Equipment Performance) untuk analisis kapasitas kalender 24/7.</p>
  <h4>Keterkaitan</h4>
  <p>Standarisasi metrik untuk seluruh perbandingan pra- vs pasca-retrofit di Bab 6, 8, 10, dan 12. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah definisi waktu terencana (PDT) sesudah retrofit agar angka Availability tampak melonjak tajam secara artifisial.</p>
  </details>

  <details>
  <summary><h3>B. Metrik Keandalan Pendukung: MTBF, MTTR, dan Setup Ratio</h3></summary>

  <p><strong>Catatan:</strong> Melengkapi OEE dengan indikator keandalan serta kemudahan perbaikan agar dampak HMI dan alarm terlihat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung MTBF, MTTR, dan rasio waktu setel dari catatan log mesin sebelum dan sesudah modernisasi.</p>
  <h4>Poin bahasan</h4>
  <p>MTBF = total waktu jalan / jumlah kegagalan; MTTR = total waktu perbaikan / jumlah kegagalan; Setup Ratio = waktu setel aktual (AUST) / PBT.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketersediaan inheren A_i = MTBF / (MTBF + MTTR). Menurunkan MTTR lewat layar diagnostik HMI sama bernilainya dengan menaikkan MTBF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: hitung rata-rata MTBF dan MTTR dari minimal 1 bulan operasi stabil setelah periode ramp-up selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila dalam 400 jam kerja terdapat 8 kegagalan dengan total waktu perbaikan 4 jam, maka MTBF = 50 jam dan MTTR = 0,5 jam (30 menit), memberi A_i = 99,0%. Latihan: hitung ulang MTTR bila diagnostik HMI memangkas waktu perbaikan total menjadi 1,6 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan distribusi kegagalan Weibull lengkap berada pada rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengukur manfaat nyata layar diagnostik (Bab 6B), log kejadian (Bab 16E), dan alarm dini (Bab 12). Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan gangguan mikro 10 detik dan kerusakan berat 4 jam tanpa memisahkan metrik agar mudah dianalisis.</p>
  </details>

  <details>
  <summary><h3>C. Pengukuran Kualitas Alarm dan Pengurangan Beban Operator</h3></summary>

  <p><strong>Catatan:</strong> Menilai apakah penambahan sistem alarm dan HMI justru membantu operator atau menimbulkan kelelahan alarm (alarm fatigue).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju alarm per jam, rasio alarm duplikat (chattering), dan waktu tanggap rata-rata operator.</p>
  <h4>Poin bahasan</h4>
  <p>Laju alarm per operator per jam; jumlah alarm berdiri terus-menerus (standing alarms); persentase alarm prioritas tinggi terhadap total; waktu dari bunyi hingga tindakan selesai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat beban alarm R_{alm} = N_{alm} / T_{obs} (alarm/jam). Sasaran operasi tenang tipikal ≤ 6 alarm/jam per konsol mesin tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: ekspor log HMI selama 7 hari; urutkan 5 alarm paling sering muncul (top bad actors); perbaiki akar penyebab atau histeresisnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah perbaikan histeresis Bab 12C, jumlah alarm per shift turun dari 84 alarm (10,5/jam) menjadi 16 alarm (2/jam) dengan 0 alarm chattering. Latihan: sebutkan dampak buruk jika alarm prioritas kritis disetel untuk kondisi informasi biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Rancangan ruang kendali terpusat kilang besar merujuk ke Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Menvalidasi kualitas desain HMI Bab 3D dan logika predictive alarm Bab 12. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan alarm sebanyak mungkin dengan anggapan makin banyak alarm berarti mesin makin aman.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan Hasil Lintas Empat Studi Kasus</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan indikator perbaikan utama dari keempat studi kasus untuk melihat pola umum manfaat integrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan karakteristik perbaikan dominan (Availability vs Effectiveness vs Quality) pada tiap tipe proyek retrofit.</p>
  <h4>Poin bahasan</h4>
  <p>Press konvensional → lonjakan A &amp; Q; CNC adaptif → peningkatan Q (Cpk) &amp; penurunan setel; Sel pengemasan → konsistensi E (throughput); Kompresor → penurunan henti mendadak (MTBF naik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbaikan relatif masing-masing dimensi dicatat terpisah agar tidak tertutup dalam satu angka agregat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk tabel ringkas 5 kolom: (Studi Kasus, KPI Utama Awal, KPI Akhir, Akar Perbaikan Teknis, Risiko Sisa).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada CNC presisi, perbaikan paling mencolok adalah kenaikan Cpk dari 1,00 ke 1,56, sedangkan pada mesin press perbaikan terbesar adalah kenaikan OEE sebesar +15,3 poin persen. Latihan: tentukan KPI paling relevan untuk memantau proyek retrofit mesin oven pemanas.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka antar-kasus tidak boleh dirata-ratakan begitu saja karena jenis proses dan beban kerjanya berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis hasil kuantitatif Bab 5–12 menuju pelaporan akhir Bab 18. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan proyek kompresor memakai angka unit/menit seperti sel pengemasan.</p>
  </details>

  <details>
  <summary><h3>E. Validitas Data Pengukuran dan Pencegahan Bias Pelaporan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan data evaluasi diambil secara adil pada kondisi operasi normal sehingga keputusan rekayasa dapat dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi bias pengambilan sampel seperti efek Hawthorne, periode uji terlalu pendek, atau campuran produk berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Pembandingan beban kerja/SKU yang setara; pemisahan periode belajar (ramp-up) dari periode stabil; pengecekan integritas sensor pencatat otomatis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bias seleksi terjadi bila rata-rata periode uji tidak mewakili distribusi jam kerja sesungguhnya (mis. hanya shift siang tanpa shift malam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa validitas: (1) pastikan durasi uji mencakup minimal 2 minggu penuh lintas semua shift; (2) dokumentasikan kondisi bahan baku dan suhu ruang; (3) cantumkan data anomali secara jujur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencampur hasil uji 2 shift produk mudah dengan baseline 20 shift produk sulit akan menggelembungkan klaim Effectiveness hingga +15% secara semu. Latihan: sebutkan dua cara memastikan pencatatan downtime di HMI bebas manipulasi input manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian audit independen finansial berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kejujuran ilmiah pada laporan studi kasus Bab 18. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih hanya minggu terbaik pasca-retrofit sambil menghapus hari gangguan listrik atau masalah awal.</p>
  </details>

  <details>
  <summary><h3>F. Pemeliharaan Kinerja Jangka Panjang (Sustain Phase)</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan rutinitas peninjauan ringan agar manfaat retrofit tidak merosot kembali dalam 6–12 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun jadwal audit berkala sensor, cadangan program PLC/HMI, dan kalibrasi ulang berdasarkan KPI yang mulai turun.</p>
  <h4>Poin bahasan</h4>
  <p>Cadangan berkala (backup) versi kode &amp; parameter HMI; kalibrasi tahunan sensor utama; tinjauan bulanan tren OEE &amp; alarm; pencegahan bypass sensor permanen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang pemicu tinjauan ulang: bila OEE atau Cpk turun ≥ 5% relatif selama 2 minggu berturut-turut dibanding baseline pasca-SAT, buka tiket audit teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ritme sustain: mingguan (cek top alarm), bulanan (tinjau tren OEE/MTBF), semesteran (cek backup kode &amp; kebersihan panel/filter), tahunan (kalibrasi sensor &amp; uji safety).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemeriksaan rutin filter kipas panel setiap 6 bulan menjaga suhu dalam panel tetap di bawah 38 °C sehingga umur PLC dan VFD bertahan jauh lebih lama. Latihan: sebutkan 3 berkas digital wajib disimpan di arsip cadangan mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur sistem manajemen mutu korporat ISO 9001 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan memastikan kesinambungan hasil sebelum masuk ke struktur laporan Bab 18. Sumber: ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kode PLC yang dimodifikasi saat perbaikan malam tidak dicadangkan kembali ke server dokumentasi pabrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Struktur Laporan Studi Kasus Rekayasa dan Sintesis Buku 57</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan templat struktur laporan studi kasus yang lengkap dan dapat diaudit, serta merangkum peta sintesis seluruh Buku 57.</p>

  <details>
  <summary><h3>A. Struktur Baku Laporan Studi Kasus Retrofit &amp; Mesin Adaptif</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan urutan bagian laporan teknis agar pembaca, manajer, dan auditor keselamatan cepat menemukan bukti kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kerangka laporan 8 bagian yang lengkap mulai dari ringkasan eksekutif hingga lampiran as-built.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan wajib: (1) Ringkasan eksekutif &amp; KPI; (2) Kondisi awal &amp; audit; (3) Desain arsitektur &amp; batas cakupan; (4) Keselamatan &amp; PL_r; (5) Implementasi &amp; integrasi; (6) Masalah lapangan &amp; solusi; (7) Hasil uji SAT &amp; evaluasi; (8) Lampiran dokumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip keterlacakan: setiap klaim peningkatan angka wajib merujuk ke tabel data atau grafik di bagian hasil uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: tulis fakta dan data terukur terlebih dahulu, susun diagram arsitektur dan daftar I/O sebagai lampiran, lalu rangkum inti keputusan di halaman pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan retrofit mesin press yang mengikuti 8 bagian ini memudahkan audit internal pabrik memverifikasi jarak aman tirai cahaya 400 mm dan kenaikan OEE 15,3 pp dalam 10 menit baca. Latihan: sebutkan bagian mana yang paling dulu dicari oleh teknisi pemeliharaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Format dokumen akademis skripsi/jurnal ilmiah memiliki kaidah sitasi terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi templat keluaran praktis bagi seluruh proyek yang mengikuti Buku 57. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun laporan berupa tumpukan foto panel tanpa skema arsitektur, tanpa nilai baseline, dan tanpa bukti hasil uji keselamatan.</p>
  </details>

  <details>
  <summary><h3>B. Mendokumentasikan Gambar As-Built, Daftar I/O, dan Revisi Kode</h3></summary>

  <p><strong>Catatan:</strong> Menekankan pentingnya menyinkronkan dokumen akhir dengan kondisi fisik nyata yang terpasang di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan aturan penomoran versi, catatan perubahan selama komisioning, dan kelengkapan arsip gambar listrik.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan gambar desain awal (For Construction) dengan gambar akhir (As-Built); catatan red-line saat kabel berubah di lapangan; daftar versi firmware PLC, HMI, dan konfigurasi sensor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu set arsip lengkap minimal memuat 5 item: skema kelistrikan as-built, daftar I/O final, backup program PLC/HMI, laporan validasi safety, dan panduan reset operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kendali revisi: gunakan penanda versi jelas (mis. `v1.0_SAT_2026-12-24`), larang nama berkas seperti `Final_Banget_Fix2`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat sebuah kabel limit switch harus dipindah ke terminal `DI_15` saat komisioning, pencatatan red-line langsung diperbarui ke PDF as-built dalam 24 jam sehingga teknisi shift berikutnya tidak tersesat. Latihan: tuliskan struktur nama file standar untuk menyimpan backup kode PLC.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan sistem PLM perusahaan berskala besar tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kewajiban dokumentasi IEC 60204-1 pada akhir proyek retrofit. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan komputer bengkel sebagai satu-satunya lokasi penyimpanan berkas kode PLC terbaru.</p>
  </details>

  <details>
  <summary><h3>C. Penulisan Bagian Pelajaran Kegagalan (Lessons Learned) yang Jujur</h3></summary>

  <p><strong>Catatan:</strong> Mendorong pelaporan terbuka mengenai hambatan grounding, derau, dan bug sekuensing agar tim berikutnya tidak mengulangi kesalahan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun catatan lessons learned dalam format fakta-akar masalah-tindakan pencegahan tanpa menyalahkan individu.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi akar penyebab (audit kurang, grounding/EMC, logika perangkat lunak, koordinasi tim); pemisahan gejala dari akar teknis; rekomendasi konkret untuk checklist proyek mendatang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur baku per temuan: (Gejala, Akar Teknis, Dampak Waktu/Risiko, Perbaikan Aktual, Tindakan Pencegahan Baku).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah review: adakan diskusi 60 menit bersama tim desain, panelis, dan operator dalam 1 minggu setelah SAT selagi ingatan lapangan masih segar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencatat bahwa pigtail 15 cm pada VFD sempat memicu error sensor selama 6 jam uji lapangan langsung menghasilkan aturan wajib 'klem 360°' di checklist pra-komisioning pabrik. Latihan: ubah keluhan umum 'operator lambat paham HMI' menjadi pernyataan lessons learned yang objektif dan dapat ditindaklanjuti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur audit investigasi kecelakaan kerja hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum nilai nyata dari Bab 14–16 ke dalam aset pengetahuan tim. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan masalah derau atau tabrakan kecil saat uji coba dari laporan akhir karena takut terlihat gagal.</p>
  </details>

  <details>
  <summary><h3>D. Daftar Periksa Serah Terima (Handover) ke Tim Operasi &amp; Maintenance</h3></summary>

  <p><strong>Catatan:</strong> Menyiapkan gerbang pemeriksaan akhir sebelum proyek resmi ditutup dan mesin dikembalikan ke produksi rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kelengkapan pelatihan operator, suku cadang kritis, kunci panel, serta bukti kelulusan keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Sertifikasi kelulusan pelatihan operator/teknisi; daftar suku cadang kritis (sensor khusus, PSU, fuse, modul I/O); pembersihan area kerja dan penutupan panel rapat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria serah terima tuntas: 100% item kritis (safety, backup, as-built) berstatus Lulus; item kosmetik minor dicatat dalam daftar punch-list berbatas waktu (mis. ≤ 14 hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah handover: lakukan jalan bersama (walkthrough) di depan mesin sambil menguji 1 skenario alarm normal, 1 E-stop, dan 1 reset bersama kepala shift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memastikan 2 unit sensor tekanan cadangan dan 1 kartu analog sudah tersedia di gudang sebelum tanda tangan handover mencegah mesin berhenti 2 minggu bila terjadi lonjakan listrik. Latihan: sebutkan 5 item wajib pada checklist serah terima mesin cerdas.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek pembayaran akhir kontrak vendor tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup operasional yang mengaitkan Bab 4E, Bab 6C, dan Bab 17F. Sumber: IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandatangani berita acara serah terima sementara fungsi E-stop atau dokumen skema as-built masih tertunda.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis Pelajaran Lintas Empat Studi Kasus Buku 57</h3></summary>

  <p><strong>Catatan:</strong> Menarik benang merah rekayasa dari retrofit press, CNC adaptif, sel pengemasan vision-robot, dan kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum lima prinsip emas integrasi sistem mekatronika dan mesin cerdas di lingkungan pabrik nyata.</p>
  <h4>Poin bahasan</h4>
  <p>(1) Perbaiki mekanik sebelum menambah kecerdasan; (2) Pisahkan safety dari kontrol dan data; (3) Ukur baseline sebelum membongkar; (4) Hormati fisika grounding dan EMC; (5) Utamakan kejelasan HMI dan alarm dibanding kerumitan grafis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan integrasi merupakan hasil kali kualitas subsistem — satu kelemahan besar (seperti grounding buruk) dapat melumpuhkan seluruh algoritma canggih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji diri insinyur: sebelum memulai proyek mesin cerdas baru, periksa apakah kelima prinsip emas sudah memiliki langkah verifikasi nyata di jadwal proyek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keempat kasus Buku 57, penghematan waktu paling besar selalu datang dari pra-rakit panel, simulasi I/O di bengkel, dan pemisahan rapi jalur daya/sinyal — bukan dari kecanggihan sintaks kode. Latihan: pilih satu prinsip emas yang paling sering diabaikan di lingkungan kerja Anda dan jelaskan dampaknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga sintesis tetap ringkas dan bertumpu pada bukti keempat studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh Bab 1–17 dalam satu panduan mental yang mudah diingat. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Berfokus 90% waktu proyek pada algoritma tingkat tinggi sementara mengabaikan 10% fisik kabel, braket sensor, dan grounding yang justru menentukan keandalan.</p>
  </details>

  <details>
  <summary><h3>F. Peta Lanjutan ke Rumpun Terkait dan Penutup Seri</h3></summary>

  <p><strong>Catatan:</strong> Mengarahkan pembaca yang ingin memperdalam aspek khusus di luar batas cakupan Buku 57.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih jalur pendalaman yang tepat sesuai peran pekerjaan: spesialis pemesinan, keandalan, kontrol lanjut, atau integrasi IT/OT.</p>
  <h4>Poin bahasan</h4>
  <p>Pendalaman G-code &amp; strategi potong → rumpun Teknologi Pemesinan &amp; CNC; program PdM/vibrasi FFT penuh → rumpun Condition Monitoring; desain gripper detail → Buku 36; kendali cerdas/visi AI → bidang 08 Ilmu Komputer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 57 menutup rumpun Sistem Mekatronika dan Integrasi Mesin Cerdas dengan menjembatani teori buku sebelumnya ke realitas mesin pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pilihan jalur: (1) insinyur otomasi lapangan → fokus pematangan EMC, safety PL_r, dan HMI; (2) insinyur manufaktur → fokus KPI ISO 22400-2 &amp; kapabilitas Cpk; (3) insinyur AI industri → pahami batasan data bersih dan determinisme mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim integrasi yang telah menguasai Buku 57 mampu merancang retrofit lini dengan peningkatan OEE 10–15 poin persen sembari menjaga kepatuhan ISO 12100 dan IEC 60204-1. Latihan: susun satu rencana proyek percontohan 30 hari di satu mesin kritis dengan lingkup terkendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas akhir seri tanpa memperluas ke topik manajemen investasi bisnis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan struktur Buku 57 secara utuh dan terpadu. Sumber: ISO 12100:2010, Safety of machinery — General principles for design — Risk assessment and risk reduction; ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1; IEC 60204-1:2016, Safety of machinery — Electrical equipment of machines — Part 1; ISO 10218-2:2025, Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells; ISO 22400-2:2014, Key performance indicators (KPIs) for manufacturing operations management — Part 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menguasai semua rumpun lanjutan sekaligus tanpa menuntaskan disiplin integrasi dasar dan dokumentasi proyek nyata.</p>
  </details>

</details>

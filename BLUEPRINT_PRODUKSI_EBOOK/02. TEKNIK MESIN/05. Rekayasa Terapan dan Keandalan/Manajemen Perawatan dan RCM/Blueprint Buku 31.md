<h1>Blueprint Buku 31: Studi Kasus RCM: Menyelamatkan Pabrik dari Breakdown</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Buku ini merupakan studi kasus terintegrasi penerapan <em>Reliability-Centered Maintenance</em> (<em>RCM</em>) dari kondisi pabrik yang sering mengalami <em>breakdown</em> hingga stabil: penetapan <em>baseline</em>, pemilihan dan eksekusi <em>pilot</em> pada sistem pompa <em>cooling water</em>, penerjemahan hasil <em>RCM</em> menjadi paket tugas <em>PM/PdM/FFI</em>, implementasi di <em>CMMS</em>, pengukuran <em>MTBF/MTTR/downtime</em>/biaya, <em>lessons learned</em>, perluasan (<em>scaling</em>) ke seluruh pabrik (<em>plant-wide</em>), serta perubahan budaya kerja. Teori umum metodologi <em>RCM</em> dan penurunan matematis keandalan dibahas pada buku-buku fondasi seri <em>Manajemen Perawatan dan RCM</em> (Buku 21–30).</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
  <li>SAE International. (1999). <em>SAE JA1011: Evaluation Criteria for Reliability-Centered Maintenance (RCM) Processes</em>. Warrendale, PA: SAE International.</li>
  <li>ISO. (2024). <em>ISO 55001:2024 - Asset management - Asset management system - Requirements</em>. Geneva: International Organization for Standardization.</li>
  <li>Gulati, R. (2013). <em>Maintenance and Reliability Best Practices</em> (ed. ke-2). New York, NY: Industrial Press. ISBN 978-1-62198-553-2.</li>
</ul>

<ol>
  <li>Bab 1: Peta Studi Kasus: Pabrik dari Mode Pemadam Kebakaran Menuju Andal (6 subbab)</li>
  <li>Bab 2: Penetapan Baseline Kinerja Pabrik Sebelum RCM (5 subbab)</li>
  <li>Bab 3: Pembersihan Data dan Struktur Aset CMMS (5 subbab)</li>
  <li>Bab 4: Seleksi dan Persiapan Pilot: Sistem Pompa Cooling Water (5 subbab)</li>
  <li>Bab 5: Analisis Fungsi dan Kegagalan Fungsional Cooling Water (5 subbab)</li>
  <li>Bab 6: Bedah Failure Mode dan Failure Effect (FMEA Lapangan) (5 subbab)</li>
  <li>Bab 7: Klasifikasi Konsekuensi dan Pohon Keputusan RCM (5 subbab)</li>
  <li>Bab 8: Mengemas Hasil RCM Menjadi Paket Tugas (Task Packaging) (5 subbab)</li>
  <li>Bab 9: Implementasi Paket Tugas ke CMMS dan Gudang (5 subbab)</li>
  <li>Bab 10: Eksekusi Lapangan 90 Hari Pertama (5 subbab)</li>
  <li>Bab 11: Pengukuran Hasil: MTBF, MTTR, Downtime, dan Availability (5 subbab)</li>
  <li>Bab 12: Analisis Biaya, ROI, dan Bisnis Kasus Scaling (5 subbab)</li>
  <li>Bab 13: Audit Efektivitas Tugas dan Kalibrasi Living RCM (5 subbab)</li>
  <li>Bab 14: Lessons Learned dari Pilot Pompa Cooling Water (5 subbab)</li>
  <li>Bab 15: Rencana Scaling Plant-Wide Berbasis Gelombang (5 subbab)</li>
  <li>Bab 16: Eksekusi Gelombang Ekspansi (Kompresor, Konveyor, dan Boiler) (5 subbab)</li>
  <li>Bab 17: Perubahan Budaya Kerja dan Kepemimpinan Keandalan (5 subbab)</li>
  <li>Bab 18: Sintesis Hasil 18 Bulan dan Daftar Periksa Replikasi (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Studi Kasus: Pabrik dari Mode Pemadam Kebakaran Menuju Andal</h2></summary>
<p><strong>Catatan:</strong> Bab 1 membedah peta studi kasus: pabrik dari mode pemadam kebakaran menuju andal dalam 6 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Profil Pabrik Fiktif-Realistis dalam Studi Kasus</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.A memeriksa memperkenalkan konteks operasional pabrik yang menjadi laboratorium pembelajaran dari Bab 2 hingga Bab 18.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan konteks operasional pabrik yang menjadi laboratorium pembelajaran dari Bab 2 hingga Bab 18.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jenis pabrik: industri proses kontinu berkapasitas <code>24 jam/hari</code>, <code>350 hari/tahun</code>.</li>
  <li>Jumlah aset kritis yang dipantau: <code>48</code> sistem utama (pompa, kompresor, <em>heat exchanger</em>, konveyor, panel daya).</li>
  <li>Komposisi tim: <code>42</code> teknisi, <code>4</code> <em>planner</em>, <code>2</code> <em>reliability engineer</em>, dan <code>1</code> manajer pemeliharaan.</li>
  <li>Masalah awal: jadwal produksi sering terhenti oleh <em>trip</em> tak terduga pada sistem pendingin.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jam operasi terjadwal tahunan: $$T_{\text{jadwal}} = 350 \times 24 = 8.400\text{ jam/tahun}$$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tetapkan batas sistem pabrik. (2) Inventarisasi struktur tim dan jam operasi. (3) Gunakan satu konteks yang konsisten di seluruh bab studi kasus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika pabrik beroperasi <code>8.400 jam/tahun</code> dan mengalami <code>672 jam</code> henti tak terencana, tingkat ketersediaan operasional awal adalah <code>(8.400 - 672) / 8.400 = 92,0%</code>. Latihan: Berapa jam operasi efektif pabrik tersebut? Jawaban: <code>8.400 - 672 = 7.728 jam/tahun</code>.</p>

<h4>Batas Cakupan</h4>
<p>Gambaran awal profil studi kasus pabrik (metode hitung rinci <em>baseline</em> dibahas di Bab 2).</p>

<h4>Keterkaitan</h4>
<p>Membuka rangkaian Buku 31 dan mengarah ke Subbab 1.B. Merujuk Gulati (2013) Bab 1 dan ISO 55001 (2024) Klausul 4.1.</p>

<h4>Kesalahan umum</h4>
<p>Menganalisis studi kasus <em>RCM</em> tanpa menetapkan jam operasi dan konteks produksi yang jelas.</p>

</details>

<details>
<summary><h3>B. Mengapa Pendekatan Lama (Reactive & PM Berlebihan) Gagal</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.B memeriksa menunjukkan dua ekstrem kegagalan pemeliharaan yang mendorong manajemen memilih <em>RCM</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan dua ekstrem kegagalan pemeliharaan yang mendorong manajemen memilih <em>RCM</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pekerjaan darurat (<em>reactive</em>) memicu biaya lembur, suku cadang kilat, dan kehilangan produksi.</li>
  <li>Terlalu banyak <em>PM</em> berbasis waktu (<em>time-based</em>) tanpa bukti pola keausan justru meningkatkan <em>infant mortality</em>.</li>
  <li>Teknisi sibuk memperbaiki mesin yang sama berulang kali (<em>bad actors</em>).</li>
  <li>Anggaran pemeliharaan naik tetapi <em>downtime</em> tidak membaik.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Indikator gejala: rasio kerja reaktif <code>&gt; 40%</code> disertai <em>PM compliance</em> tinggi namun <em>breakdown</em> tetap sering terjadi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pisahkan biaya <em>PM</em> dari biaya <em>breakdown</em>. (2) Identifikasi apakah kegagalan terjadi sebelum jadwal <em>PM</em> atau tepat sesudah <em>PM</em>. (3) Jadikan bukti tersebut alasan memulai <em>pilot RCM</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrik menghabiskan <code>Rp3,2 miliar/tahun</code> untuk biaya pemeliharaan, dengan <code>Rp1,92 miliar</code> (<code>60%</code>) terserap pada perbaikan darurat dan hanya <code>Rp1,28 miliar</code> (<code>40%</code>) untuk kerja terencana. Latihan: Jika porsi darurat ditekan menjadi <code>25%</code> dari total biaya yang sama, berapa nilai rupiah kerja darurat? Jawaban: <code>0,25 × 3,2 = Rp0,80 miliar/tahun</code>.</p>

<h4>Batas Cakupan</h4>
<p>Diagnosis makro kegagalan strategi lama sebelum proyek <em>RCM</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.A dan menyiapkan dasar menuju Subbab 1.C. Merujuk Gulati (2013) Bab 2 dan SAE JA1011 (1999) Klausul 1.1.</p>

<h4>Kesalahan umum</h4>
<p>Menambah jadwal bongkar rutin lebih sering setiap kali terjadi kerusakan tanpa memeriksa penyebab utamanya.</p>

</details>

<details>
<summary><h3>C. Tujuh Pertanyaan SAE JA1011 sebagai Jangkar Studi Kasus</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.C memeriksa menghubungkan seluruh tahapan studi kasus pabrik ini dengan kriteria resmi <em>SAE JA1011</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan seluruh tahapan studi kasus pabrik ini dengan kriteria resmi <em>SAE JA1011</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pertanyaan 1–2: fungsi sistem beserta standar kinerja dan kegagalan fungsionalnya.</li>
  <li>Pertanyaan 3–4: <em>failure mode</em> yang wajar terjadi dan efek kegagalan bila tidak ditangani.</li>
  <li>Pertanyaan 5: konsekuensi kegagalan (tersembunyi, keselamatan/lingkungan, operasional, non-operasional).</li>
  <li>Pertanyaan 6–7: tugas proaktif yang layak dan tindakan <em>default</em> bila tugas proaktif tidak tersedia.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Syarat kepatuhan: sebuah studi kasus baru sah disebut <em>RCM</em> bila menjawab ketujuh pertanyaan berurutan sesuai konteks operasi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan daftar cek tujuh pertanyaan sebelum merilis rekomendasi. (2) Pastikan seluruh standar kinerja terkuantifikasi. (3) Dokumentasikan alasan teknis pemilihan atau penolakan setiap tugas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada sistem pompa pendingin, salah satu fungsi ditulis kuantitatif: 'mengalirkan <code>450 m³/jam</code> air pendingin pada tekanan <code>4,5 bar</code> kontinu'. Bukan sekadar 'memompa air'. Latihan: Elemen mana dari kalimat tersebut yang merupakan standar kinerja? Jawaban: <code>450 m³/jam</code>, <code>4,5 bar</code>, dan operasi kontinu.</p>

<h4>Batas Cakupan</h4>
<p>Kerangka acuan <em>SAE JA1011</em> yang mengikat alur analisis (penerapan rinci pada pompa dilakukan di Bab 5–7).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.B dan menyiapkan dasar menuju Subbab 1.D. Merujuk SAE JA1011 (1999) Klausul 5.1–5.7.</p>

<h4>Kesalahan umum</h4>
<p>Menjalankan rapat curah pendapat singkat lalu menempel label '<em>RCM</em>' tanpa menjawab pertanyaan konsekuensi dan tindakan <em>default</em>.</p>

</details>

<details>
<summary><h3>D. Peran Tim Lintas Fungsi dalam Proyek Studi Kasus</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.D memeriksa memetakan siapa saja yang terlibat selama transformasi dari fase <em>pilot</em> hingga <em>plant-wide</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan siapa saja yang terlibat selama transformasi dari fase <em>pilot</em> hingga <em>plant-wide</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sponsor (Manajer Pabrik): membuka akses anggaran, jadwal henti, dan dukungan lintas divisi.</li>
  <li>Fasilitator <em>RCM</em>: menjaga alur analisis <em>SAE JA1011</em> tetap objektif dan tepat waktu.</li>
  <li>Operator senior: memahami perilaku nyata, gejala dini, dan batasan operasi harian.</li>
  <li>Teknisi & <em>Planner</em>: membawa fakta <em>failure mode</em>, suku cadang, dan kelayakan eksekusi tugas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip tim: <em>RCM</em> gagal jika hanya dikerjakan oleh <code>1</code> <em>reliability engineer</em> di ruang tertutup.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bentuk tim inti <code>5–7</code> orang per sistem. (2) Lindungi jadwal rapat <code>3–4 jam/minggu</code> tanpa gangguan panggilan rutin. (3) Beri wewenang <em>planner</em> memasukkan tugas hasil analisis ke <em>CMMS</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sesi <em>pilot</em> pompa pendingin melibatkan <code>6</code> orang: <code>1</code> fasilitator, <code>2</code> operator senior, <code>1</code> mekanik, <code>1</code> teknisi listrik, dan <code>1</code> <em>planner</em>. Selama <code>4</code> minggu diadakan <code>2</code> sesi/minggu (<code>3 jam</code>/sesi), total investasi waktu tim adalah <code>6 × 4 × 2 × 3 = 144 jam-orang</code>. Latihan: Berapa jam per orang selama <code>4</code> minggu tersebut? Jawaban: <code>4 × 2 × 3 = 24 jam/orang</code>.</p>

<h4>Batas Cakupan</h4>
<p>Struktur kolaborasi lintas fungsi untuk proyek studi kasus.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.C dan menyiapkan dasar menuju Subbab 1.E. Merujuk ISO 55001 (2024) Klausul 5.3 dan 7.2 serta Gulati (2013) Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Meninggalkan operator senior dari ruang analisis sehingga kondisi operasi nyata terlewat.</p>

</details>

<details>
<summary><h3>E. Ringkasan Target Bisnis 12 Bulan Proyek Transformasi</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.E memeriksa menetapkan target terukur yang disetujui manajemen sebelum langkah <em>pilot</em> dimulai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan target terukur yang disetujui manajemen sebelum langkah <em>pilot</em> dimulai.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Availability</em> sistem pendingin naik dari <code>92,0%</code> menjadi <code>&gt;= 97,5%</code>.</li>
  <li><em>MTBF</em> pompa utama naik minimal <code>2,5×</code> lipat dibanding <em>baseline</em>.</li>
  <li>Porsi kerja darurat (<em>reactive</em>) turun dari <code>60%</code> menjadi <code>&lt;= 25%</code>.</li>
  <li>Seluruh perubahan diukur secara konsisten melalui data <em>CMMS</em> terverifikasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan target: setiap angka sasaran harus berpasangan dengan nilai <em>baseline</em>, rumus hitung, dan batas waktu pencapaian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Setujui target realistis bertahap (<code>90 hari</code>, <code>6 bulan</code>, <code>12 bulan</code>). (2) Tautkan target ke indikator tinjauan manajemen. (3) Kunci definisi metrik agar tidak berubah di tengah jalan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Target <em>unplanned downtime</em> pabrik turun dari <code>672 jam/tahun</code> (<code>8,0%</code>) menjadi maksimal <code>210 jam/tahun</code> (<code>2,5%</code>). Penurunan absolutnya adalah <code>672 - 210 = 462 jam/tahun</code>. Latihan: Hitung persentase pengurangan <em>unplanned downtime</em>! Jawaban: <code>462 / 672 × 100% = 68,75%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Komitmen sasaran kuantitatif proyek <em>RCM</em> satu tahun.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.D dan menyiapkan dasar menuju Subbab 1.F. Merujuk ISO 55001 (2024) Klausul 6.2 dan 9.1.</p>

<h4>Kesalahan umum</h4>
<p>Menetapkan target abstrak seperti 'pabrik jadi lebih andal' tanpa angka <em>baseline</em> maupun batas waktu.</p>

</details>

<details>
<summary><h3>F. Peta Jalur Baca Buku 31 (Bab 2 hingga Bab 18)</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.F memeriksa menunjukkan alur kronologis studi kasus agar pembaca dapat mengikuti transformasi langkah demi langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan alur kronologis studi kasus agar pembaca dapat mengikuti transformasi langkah demi langkah.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Blok 1 (<code>Bab 2–4</code>): <em>Baseline Pabrik</em>, <em>Pembersihan Data CMMS</em>, serta <em>Seleksi & Persiapan Pilot Cooling Water</em>.</li>
  <li>Blok 2 (<code>Bab 5–8</code>): <em>Fungsi & Kegagalan</em>, <em>FMEA Lapangan</em>, <em>Konsekuensi & Pohon Keputusan</em>, serta <em>Paket Tugas PM/PdM/FFI</em>.</li>
  <li>Blok 3 (<code>Bab 9–12</code>): <em>Implementasi CMMS</em>, <em>Eksekusi Lapangan 90 Hari</em>, <em>Pengukuran MTBF & Downtime</em>, serta <em>Analisis Biaya & ROI</em>.</li>
  <li>Blok 4 (<code>Bab 13–15</code>): <em>Audit Efektivitas Tugas</em>, <em>Lessons Learned Pilot</em>, dan <em>Rencana Scaling Plant-Wide</em>.</li>
  <li>Blok 5 (<code>Bab 16–18</code>): <em>Gelombang Ekspansi Unit 2–4</em>, <em>Perubahan Budaya & Kepemimpinan</em>, serta <em>Sintesis Hasil 18 Bulan</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Struktur buku: <code>18 bab</code> dan <code>91 subbab</code> (<code>6</code> subbab pada Bab 1; <code>5</code> subbab pada Bab 2–18).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ikuti urutan blok untuk meniru transformasi di pabrik sendiri. (2) Gunakan setiap subbab sebagai daftar periksa tahap proyek. (3) Bandingkan hasil tiap fase dengan angka <em>baseline</em> Bab 2.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika tim menyelesaikan <code>Blok 1–2</code> (<code>7 bab</code>) dalam <code>2 bulan</code>, <code>Blok 3</code> (<code>4 bab</code>) dalam <code>3 bulan</code>, dan <code>Blok 4–5</code> (<code>6 bab</code>) dalam <code>7 bulan</code>, total waktu transformasi adalah <code>12 bulan</code>. Latihan: Berapa persen bab studi kasus yang berada pada Blok 4–5 dari total <code>17</code> bab lanjutan (Bab 2–18)? Jawaban: <code>6 / 17 = 35,3%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Peta navigasi struktur aktual Bab 2 hingga Bab 18.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.E dan menyiapkan dasar menuju Subbab 2.A. Merujuk struktur siklus <em>PDCA</em> ISO 55001 (2024).</p>

<h4>Kesalahan umum</h4>
<p>Langsung melompat ke <em>scaling plant-wide</em> (Bab 15) tanpa membuktikan keberhasilan <em>pilot</em> terlebih dahulu.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Penetapan Baseline Kinerja Pabrik Sebelum RCM</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membedah penetapan baseline kinerja pabrik sebelum rcm dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Mengumpulkan Data Historis 24 Bulan dari CMMS dan Log Operasi</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.A memeriksa membangun fondasi data yang cukup panjang untuk menangkap pola kerusakan musiman dan <em>bad actors</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun fondasi data yang cukup panjang untuk menangkap pola kerusakan musiman dan <em>bad actors</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sumber data utama: <em>work order</em> pemeliharaan, log <em>trip</em> operasi, laporan lembur, dan catatan pengeluaran gudang.</li>
  <li>Rentang ideal: <code>24 bulan</code> terakhir agar tren tidak bias oleh <code>1</code> bulan anomali.</li>
  <li>Catat tanggal mulai henti, waktu selesai pulih, komponen rusak, dan kode gejala.</li>
  <li>Rekonsiliasi angka henti antara laporan operasi dan <em>CMMS</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rasio kelengkapan data (<em>DC</em>): $$DC = \frac{N_{\text{lengkap}}}{N_{\text{total}}} \times 100\%$$ dengan $N_{\text{total}} &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ekspor seluruh <em>WO</em> korektif <code>24 bulan</code>. (2) Saring duplikat dan <em>WO</em> tanpa nomor aset. (3) Verifikasi <code>10</code> kejadian henti terbesar bersama operator.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>420</code> <em>WO</em> korektif selama <code>24 bulan</code>, <code>378</code> memiliki kode kerusakan dan waktu henti lengkap. Kelengkapan data awal adalah <code>378 / 420 = 90,0%</code>. Latihan: Berapa <em>WO</em> yang perlu dilengkapi agar <em>DC</em> mencapai <code>95%</code>? Jawaban: <code>0,95 × 420 = 399</code>, jadi lengkapi <code>399 - 378 = 21</code> <em>WO</em>.</p>

<h4>Batas Cakupan</h4>
<p>Pengumpulan data <em>baseline</em> historis sebelum <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.F dan menyiapkan dasar menuju Subbab 2.B. Merujuk Gulati (2013) Bab 9 dan ISO 55001 (2024) Klausul 7.6.</p>

<h4>Kesalahan umum</h4>
<p>Membangun <em>baseline</em> hanya dari data <code>1</code> bulan terakhir yang kebetulan sedang sepi kerusakan.</p>

</details>

<details>
<summary><h3>B. Analisis Pareto untuk Menemukan 20% Aset Penyumbang 80% Downtime</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.B memeriksa memusatkan perhatian pada segelintir aset penyumbang kerugian terbesar (<em>bad actors</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memusatkan perhatian pada segelintir aset penyumbang kerugian terbesar (<em>bad actors</em>).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Urutkan seluruh sistem berdasarkan total jam henti tak terencana atau biaya perbaikan.</li>
  <li>Hitung persentase kumulatif dari peringkat pertama hingga terakhir.</li>
  <li>Tandai <code>3–5</code> sistem teratas sebagai kandidat prioritas <em>pilot</em>.</li>
  <li>Pisahkan <em>bad actors</em> mekanis dari masalah pasokan bahan baku atau listrik eksternal.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Persentase kontribusi sistem ke-$i$: $$P_i = \frac{d_i}{\sum d_j} \times 100\%$$ dengan $\sum d_j &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jumlahkan jam henti per sistem. (2) Buat grafik batang terurut menurun (<em>Pareto</em>). (3) Verifikasi penyebab finansial masing-masing sistem teratas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari total <code>672 jam</code> henti/tahun, sistem pompa <em>cooling water</em> menyumbang <code>215 jam</code>, kompresor udara <code>128 jam</code>, konveyor utama <code>94 jam</code>, dan <code>45</code> sistem lain total <code>235 jam</code>. Kontribusi pompa <em>cooling water</em> adalah <code>215 / 672 = 32,0%</code>. Latihan: Berapa persentase gabungan <code>3</code> sistem teratas? Jawaban: <code>(215 + 128 + 94) / 672 = 437 / 672 = 65,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pemeringkatan <em>Pareto</em> jam henti untuk penentuan prioritas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.A dan menyiapkan dasar menuju Subbab 2.C. Merujuk Gulati (2013) Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Memilih aset berdasarkan keluhan paling keras di rapat tanpa memeriksa data jam henti sebenarnya.</p>

</details>

<details>
<summary><h3>C. Menghitung MTBF, MTTR, dan Availability Baseline</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.C memeriksa menyediakan tolok ukur numerik yang akan dibandingkan sebelum dan sesudah implementasi <em>RCM</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan tolok ukur numerik yang akan dibandingkan sebelum dan sesudah implementasi <em>RCM</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>MTBF</em> (<em>Mean Time Between Failures</em>): rata-rata selang waktu operasi antar kegagalan.</li>
  <li><em>MTTR</em> (<em>Mean Time To Repair</em>): rata-rata durasi pemulihan sejak gagal hingga kembali beroperasi.</li>
  <li><em>Inherent/Operational Availability</em>: rasio waktu siap pakai terhadap total waktu operasi dan perbaikan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dengan jumlah kegagalan $n &gt; 0$ dan total waktu operasi $T_{\text{op}}$: $$MTBF = \frac{T_{\text{op}}}{n}, \quad MTTR = \frac{T_{\text{perbaikan}}}{n}, \quad A = \frac{MTBF}{MTBF + MTTR}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung jumlah kegagalan fungsional (<code>n</code>). (2) Pisahkan waktu tunggu suku cadang bila menghitung <em>MTTR</em> teknis murni. (3) Bekukan rumus agar pembandingan <em>post-RCM</em> adil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem pompa <em>cooling water</em> mengalami <code>24</code> kegagalan dalam setahun dengan <code>8.185 jam</code> operasi dan <code>215 jam</code> total henti. Maka <code>MTBF = 8.185 / 24 = 341,0 jam</code>, <code>MTTR = 215 / 24 = 8,96 jam</code>, dan <code>A = 341,0 / (341,0 + 8,96) = 97,4%</code> (level sistem tunggal sebelum dampak <em>trip</em> pabrik). Latihan: Jika <code>n</code> turun menjadi <code>8</code> kegagalan dengan jam operasi <code>8.328 jam</code>, berapa <em>MTBF</em> baru? Jawaban: <code>8.328 / 8 = 1.041,0 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan <em>MTBF</em>, <em>MTTR</em>, dan <em>availability baseline</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.B dan menyiapkan dasar menuju Subbab 2.D. Merujuk Gulati (2013) Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Membandingkan <em>MTBF</em> sistem tanpa memisahkan kegagalan kecil (<em>reset</em> <code>5 menit</code>) dari kegagalan besar yang menghentikan pabrik.</p>

</details>

<details>
<summary><h3>D. Menghitung Total Biaya Kegagalan: Langsung dan Kehilangan Produksi</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.D memeriksa menunjukkan dampak finansial penuh dari <em>breakdown</em> untuk mendapatkan persetujuan anggaran manajemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan dampak finansial penuh dari <em>breakdown</em> untuk mendapatkan persetujuan anggaran manajemen.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Biaya langsung: suku cadang, jasa kontraktor, lembur teknisi, dan pengiriman darurat.</li>
  <li>Biaya tidak langsung: kehilangan margin produksi (<em>lost opportunity</em>), produk cacat saat <em>restart</em>, dan energi terbuang.</li>
  <li>Rasio biaya tak langsung di industri proses sering mencapai <code>2–5×</code> biaya perbaikan langsung.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Total biaya kegagalan tahunan: $$C_{\text{total}} = C_{\text{langsung}} + C_{\text{produksi}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tarik biaya langsung per aset dari akuntansi. (2) Kalikan jam henti pabrik dengan margin produksi per jam. (3) Validasi angka kerugian bersama bagian keuangan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Henti <em>cooling water</em> sebesar <code>215 jam</code> memaksa pabrik menurunkan kapasitas atau berhenti pada <code>48 jam</code> kritis dengan kerugian margin <code>Rp18 juta/jam</code> (<code>Rp864 juta</code>), ditambah biaya perbaikan langsung <code>Rp410 juta</code>. Total dampak adalah <code>Rp1,274 miliar/tahun</code>. Latihan: Berapa rasio biaya kehilangan produksi terhadap biaya langsung? Jawaban: <code>864 / 410 = 2,11×</code>.</p>

<h4>Batas Cakupan</h4>
<p>Kuantifikasi ekonomi <em>baseline</em> sebelum proyek dimulai.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.C dan menyiapkan dasar menuju Subbab 2.E. Merujuk ISO 55001 (2024) Klausul 4.5 dan Gulati (2013) Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Hanya melaporkan harga <em>bearing</em> yang rusak tanpa memasukkan kerugian produksi akibat pabrik berhenti.</p>

</details>

<details>
<summary><h3>E. Mendokumentasikan Kondisi Awal dalam Baseline Charter</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.E memeriksa mengunci kesepakatan data awal agar seluruh pemangku kepentingan tidak berdebat soal angka di akhir proyek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengunci kesepakatan data awal agar seluruh pemangku kepentingan tidak berdebat soal angka di akhir proyek.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Isi <em>Charter</em>: grafik <em>Pareto</em>, nilai <em>MTBF/MTTR/A</em>, biaya kegagalan, dan daftar batasan data.</li>
  <li>Divalidasi bersama Manajer Operasi, Manajer Pemeliharaan, dan Keuangan.</li>
  <li>Disimpan di sistem kendali dokumen sebagai pembanding resmi <code>6</code> dan <code>12</code> bulan kemudian.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip auditabilitas: angka <em>baseline</em> tidak boleh diubah mundur tanpa alasan koreksi data tertulis.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Rangkum semua angka dalam <code>2</code> halaman visual. (2) Mintakan tanda tangan persetujuan tiga fungsi utama. (3) Jadikan lampiran wajib laporan akhir <em>pilot</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam rapat <em>kick-off</em>, Manajer Keuangan awalnya meragukan estimasi kerugian <code>Rp1,274 miliar</code>. Setelah melihat rincian <code>48 jam</code> henti × <code>Rp18 juta/jam</code> dari log produksi resmi, seluruh pihak menandatangani <em>Baseline Charter</em>. Latihan: Berapa batas minimum jam henti terverifikasi jika target awal adalah memangkas <code>50%</code> kerugian produksi? Jawaban: <code>48 / 2 = 24 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengesahan resmi data awal sebelum analisis dimulai.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.D dan menyiapkan dasar menuju Subbab 3.A. Merujuk ISO 55001 (2024) Klausul 7.5 dan 9.1.</p>

<h4>Kesalahan umum</h4>
<p>Memulai perbaikan tanpa pernah mencatat nilai awal secara tertulis sehingga keberhasilan sulit dibuktikan.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Pembersihan Data dan Struktur Aset CMMS</h2></summary>
<p><strong>Catatan:</strong> Bab 3 membedah pembersihan data dan struktur aset cmms dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Merapikan Hierarki Aset (Asset Taxonomy) Sistem Pendingin</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.A memeriksa memastikan setiap pompa, motor, katup, dan sensor berada pada posisi <em>parent-child</em> yang benar di <em>CMMS</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan setiap pompa, motor, katup, dan sensor berada pada posisi <em>parent-child</em> yang benar di <em>CMMS</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tingkat 1: Pabrik → Tingkat 2: Unit Utilitas → Tingkat 3: Sistem <em>Cooling Water</em>.</li>
  <li>Tingkat 4: Peralatan (<em>P-101A/B/C</em>) → Tingkat 5: Komponen (<em>motor, coupling, seal, bearing</em>).</li>
  <li>Hapus aset ganda atau pompa lama yang sudah dibongkar dari status aktif.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan konsistensi: <code>1</code> tag fisik di lapangan harus tepat berkorespondensi dengan <code>1</code> record aktif di <em>CMMS</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jalan kaki (<em>field walkdown</em>) membawa <em>P&ID</em> terbaru. (2) Cocokkan pelat nama (<em>nameplate</em>) setiap pompa. (3) Perbarui struktur <em>parent-child</em> sebelum mengimpor tugas <em>RCM</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat <em>walkdown</em>, tim menemukan <code>2</code> pompa cadangan memakai tag sama (<code>P-101B</code>) dan <code>3</code> katup <em>check</em> tidak terdaftar sama sekali. Setelah perapihan, <code>18</code> aset utama memiliki tag unik <code>100%</code>. Latihan: Jika ada <code>3</code> pompa dan masing-masing punya <code>5</code> komponen <em>child</em> utama, berapa total <em>node</em> level 4–5? Jawaban: <code>3 × (1 + 5) = 18 node</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penataan taksonomi dan validasi fisik <em>asset register</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.E dan menyiapkan dasar menuju Subbab 3.B. Merujuk ISO 55001 (2024) Klausul 7.6 dan Gulati (2013) Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Memasukkan tugas <em>RCM</em> ke tag pompa induk yang masih tercampur dengan riwayat pompa lain.</p>

</details>

<details>
<summary><h3>B. Standarisasi Failure Codes (Problem, Cause, Remedy)</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.B memeriksa mengganti catatan bebas 'rusak' dengan kode kegagalan baku agar analisis tren berikutnya akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengganti catatan bebas 'rusak' dengan kode kegagalan baku agar analisis tren berikutnya akurat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Struktur 3 lapis: <em>Failure Mode / Problem</em> (mis. bocor), <em>Cause</em> (mis. <em>misalignment</em>), <em>Remedy</em> (mis. ganti <em>seal</em> & <em>align</em>).</li>
  <li>Batasi daftar kode awal pada <code>10–15</code> kode paling umum per jenis peralatan.</li>
  <li>Larang penggunaan kode 'lain-lain' tanpa catatan teks wajib.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Persentase kode valid: $$R_{\text{valid}} = \frac{WO_{\text{kode valid}}}{WO_{\text{total}}} \times 100\%$$ dengan $WO_{\text{total}} &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Buat kamus kode sederhana satu halaman. (2) Latih teknisi memilih kode via menu <em>dropdown</em>. (3) Tinjau <code>10</code> <em>WO</em> pertama setiap minggu selama bulan pertama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebelumnya <code>35%</code> dari <code>200</code> <em>WO</em> pompa memakai deskripsi kosong atau 'lain-lain'. Setelah penyederhanaan menjadi <code>12</code> kode baku, <code>192</code> dari <code>200</code> <em>WO</em> terisi valid (<code>96,0%</code>). Latihan: Berapa <em>WO</em> yang sebelumnya tidak terpetakan jelas? Jawaban: <code>0,35 × 200 = 70 WO</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penerapan kode kegagalan tiga lapis pada <em>CMMS</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.A dan menyiapkan dasar menuju Subbab 3.C. Merujuk Gulati (2013) Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Menyediakan <code>150</code> kode kegagalan yang terlalu rumit sehingga teknisi selalu memilih kode pertama di daftar.</p>

</details>

<details>
<summary><h3>C. Mengaudit Riwayat Work Order Pompa Cooling Water</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.C memeriksa memisahkan kerusakan berulang asli dari salah pengoperasian atau gangguan listrik eksternal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan kerusakan berulang asli dari salah pengoperasian atau gangguan listrik eksternal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kelompokkan <code>24</code> kejadian kegagalan berdasarkan komponen yang rusak.</li>
  <li>Tandai apakah kegagalan terjadi dalam <code>&lt; 30 hari</code> pasca-perbaikan (<em>rework/infant mortality</em>).</li>
  <li>Cek kesamaan pola: musim panas, beban puncak, atau setelah <em>switch-over</em> pompa.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rasio <em>rework</em>: $$R_{\text{rework}} = \frac{n_{\text{ulang}}}{n_{\text{total}}} \times 100\%$$ dengan $n_{\text{total}} &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Baca catatan mekanik asli per kejadian. (2) Kelompokkan menurut <em>seal, bearing, motor, impeller, katup</em>. (3) Verifikasi pola berulang melalui diskusi bersama operator.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>24</code> kegagalan: <code>11</code> pada <em>mechanical seal</em>, <code>6</code> pada <em>bearing</em>, <code>3</code> pada <em>check valve</em>, <code>2</code> pada kopling, dan <code>2</code> pada motor listrik. Sebanyak <code>4</code> kejadian <em>seal</em> terjadi <code>&lt; 30 hari</code> pasca-penggantian (<code>rework = 4/24 = 16,7%</code>). Latihan: Berapa persen total kegagalan yang berasal dari <em>seal</em> dan <em>bearing</em>? Jawaban: <code>(11 + 6) / 24 = 70,8%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Bedah pola kegagalan historis khusus sistem <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.B dan menyiapkan dasar menuju Subbab 3.D. Merujuk Gulati (2013) Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Langsung mengganti merek pompa tanpa menyadari <code>4</code> kegagalan <em>seal</em> terjadi akibat pemasangan yang kurang presisi.</p>

</details>

<details>
<summary><h3>D. Verifikasi Gambar Teknik P&ID dan Kurva Pompa</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.D memeriksa menjamin analisis fungsi didasarkan pada desain asli dan modifikasi lapangan terbaru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjamin analisis fungsi didasarkan pada desain asli dan modifikasi lapangan terbaru.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Periksa apakah ada cabang pipa baru, <em>bypass</em>, atau perubahan <em>impeller</em>.</li>
  <li>Catat <em>BEP</em> (<em>Best Efficiency Point</em>) pompa dari kurva pabrikan.</li>
  <li>Bandingkan debit operasi harian dengan rentang ideal <code>70–120% BEP</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Deviasi dari <em>BEP</em>: operasi jauh di kiri/kanan <em>BEP</em> meningkatkan getaran, kavitasi, dan beban <em>seal</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bawa <em>P&ID</em> cetak ke lapangan (<em>red-line check</em>). (2) Cocokkan spesifikasi motor dan diameter <em>impeller</em>. (3) Catat selisih desain vs aktual sebagai konteks operasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pompa <em>P-101</em> memiliki <em>BEP</em> pada <code>450 m³/jam</code>, tetapi sering beroperasi dengan katup cekik pada <code>260 m³/jam</code> (<code>57,8% BEP</code>). Operasi di bawah <code>70% BEP</code> memicu resirkulasi dan getaran tinggi. Latihan: Berapa debit minimum ideal agar tetap dalam rentang <code>70% BEP</code>? Jawaban: <code>0,70 × 450 = 315 m³/jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Validasi desain hidraulik dan <em>P&ID</em> sebelum <em>FMEA</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.C dan menyiapkan dasar menuju Subbab 3.E. Merujuk SAE JA1011 (1999) Klausul 5.1 dan ISO 55001 (2024) Klausul 7.5.</p>

<h4>Kesalahan umum</h4>
<p>Menganalisis fungsi pompa hanya dari dokumen lama tanpa mengecek posisi bukaan katup harian.</p>

</details>

<details>
<summary><h3>E. Memastikan Kesiapan Data Suku Cadang Kritis di Gudang</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.E memeriksa mengecek apakah waktu perbaikan (<em>MTTR</em>) memanjang karena stok kosong atau salah kode material.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengecek apakah waktu perbaikan (<em>MTTR</em>) memanjang karena stok kosong atau salah kode material.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Daftar suku cadang utama: <em>mechanical seal, bearing, coupling insert, O-ring, check valve kit</em>.</li>
  <li>Periksa selisih stok sistem vs fisik di rak gudang.</li>
  <li>Catat <em>lead time</em> pemasok untuk komponen <em>non-stock</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tingkat ketersediaan suku cadang kritis: target <code>&gt;= 98%</code> untuk <em>insurance/critical spares</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Cocokkan nomor <em>part</em> dengan pompa terpasang. (2) Tandai <code>2</code> kasus <em>downtime</em> terpanjang akibat menunggu barang. (3) Masukkan temuan ke rencana perbaikan <em>pilot</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada <code>2</code> kejadian kerusakan <em>seal</em> terakhir, waktu perbaikan teknis hanya <code>6 jam</code>, tetapi pompa menunggu pengiriman <em>seal</em> khusus selama <code>30 jam</code> (<em>total downtime = 36 jam</em>). Latihan: Berapa persen total waktu henti yang disebabkan waktu tunggu suku cadang? Jawaban: <code>30 / 36 = 83,3%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Audit kesiapan gudang suku cadang khusus sistem <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.D dan menyiapkan dasar menuju Subbab 4.A. Merujuk Gulati (2013) Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Menyalahkan kecepatan kerja mekanik ketika sebagian besar <em>MTTR</em> justru berasal dari stok kosong.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Seleksi dan Persiapan Pilot: Sistem Pompa Cooling Water</h2></summary>
<p><strong>Catatan:</strong> Bab 4 membedah seleksi dan persiapan pilot: sistem pompa cooling water dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Alasan Memilih Sistem Cooling Water sebagai Pilot RCM</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.A memeriksa menjelaskan kriteria objektif pemilihan sistem percontohan agar hasilnya cepat terlihat dan kredibel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kriteria objektif pemilihan sistem percontohan agar hasilnya cepat terlihat dan kredibel.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Dampak bisnis tinggi: kegagalan menghentikan beberapa unit produksi sekaligus.</li>
  <li>Kompleksitas sedang: cukup kaya <em>failure mode</em>, tetapi bisa dianalisis dalam <code>4 minggu</code>.</li>
  <li>Akses aman dan data historis tersedia cukup baik (<code>24</code> kejadian).</li>
  <li>Peluang <em>quick win</em> tinggi untuk meyakinkan manajemen.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Skor kelayakan <em>pilot</em>: bobot dampak (<code>40%</code>), keterukuran data (<code>30%</code>), durasi analisis (<code>30%</code>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bandingkan <code>3</code> kandidat teratas dari <em>Pareto</em>. (2) Hindari memilih unit paling rumit (mis. turbin utama) untuk <em>pilot</em> pertama. (3) Tetapkan batas ruang lingkup ketat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sistem <em>cooling water</em> meraih skor tertimbang <code>4,5/5</code>, mengungguli kompresor utama (<code>3,9/5</code>) dan konveyor (<code>3,6/5</code>) karena dampaknya langsung terasa lintas unit dan ruang lingkupnya mudah diselesaikan dalam <code>1 bulan</code>. Latihan: Hitung skor <em>cooling water</em> jika dampak=<code>5</code>, data=<code>4</code>, durasi=<code>4,33</code>! Jawaban: <code>0,4(5) + 0,3(4) + 0,3(4,33) = 4,50</code>.</p>

<h4>Batas Cakupan</h4>
<p>Kriteria pemilihan sistem percontohan <em>RCM</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.E dan menyiapkan dasar menuju Subbab 4.B. Merujuk Gulati (2013) Bab 2 dan SAE JA1011 (1999).</p>

<h4>Kesalahan umum</h4>
<p>Memilih aset yang terlalu kecil sehingga tidak berdampak, atau terlalu raksasa sehingga analisis mandek <code>6 bulan</code>.</p>

</details>

<details>
<summary><h3>B. Menentukan Batas Sistem (System Boundary In & Out)</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.B memeriksa mencegah pembahasan melebar ke gardu listrik utama atau menara pendingin yang berbeda proyek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah pembahasan melebar ke gardu listrik utama atau menara pendingin yang berbeda proyek.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>In-scope</em>: <code>3</code> pompa sentrifugal (<code>2 running, 1 standby</code>), motor, kopling, <em>seal</em>, <em>strainer</em>, katup isolasi & <em>check</em>, serta sensor tekanan/suhu.</li>
  <li><em>Out-of-scope</em>: struktur <em>cooling tower</em>, <em>basin</em> kimia air, dan trafo utama <code>20 kV</code>.</li>
  <li>Tetapkan titik antarmuka (<em>interface</em>) secara tertulis pada <em>P&ID</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip batas bersih: setiap pipa masuk, pipa keluar, dan kabel suplai daya memiliki garis batas tegas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Warnai <em>P&ID</em> dengan stabilo untuk wilayah <em>in-scope</em>. (2) Catat antarmuka sebagai asumsi konteks operasi. (3) Sepakati bersama seluruh anggota tim sebelum Bab 5 dimulai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Garis batas <em>in-scope</em> dimulai dari flens hisap <em>strainer</em> hingga flens keluar katup <em>discharge</em>, serta dari panel <em>MCC</em> lokal hingga motor. Total komponen aktif terhitung <code>18</code> <em>tag</em>. Latihan: Apakah pompa injeksi bahan kimia <em>cooling tower</em> ikut dianalisis dalam <em>pilot</em> ini? Jawaban: tidak (<em>out-of-scope</em>).</p>

<h4>Batas Cakupan</h4>
<p>Penetapan ruang lingkup fisik sistem <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.A dan menyiapkan dasar menuju Subbab 4.C. Merujuk SAE JA1011 (1999) Klausul 5.1.</p>

<h4>Kesalahan umum</h4>
<p>Menghabiskan dua sesi rapat membahas kualitas air <em>cooling tower</em> di luar batas yang disepakati.</p>

</details>

<details>
<summary><h3>C. Mendefinisikan Konteks Operasi (Operating Context)</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.C memeriksa mendokumentasikan kondisi nyata sistem karena <em>failure mode</em> sangat bergantung pada lingkungan operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendokumentasikan kondisi nyata sistem karena <em>failure mode</em> sangat bergantung pada lingkungan operasi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Konfigurasi: <code>2</code> pompa <em>running</em> + <code>1</code> pompa <em>standby</em> otomatis (<em>duty-duty-standby</em>).</li>
  <li>Lingkungan: suhu ambien <code>28–36 °C</code>, area lembap dekat menara pendingin, operasi <code>24/7</code>.</li>
  <li>Kualitas air: potensi <em>scaling</em> dan korosi ringan jika dosis kimia turun.</li>
  <li>Pola pergantian: <em>auto-switch</em> tiap <code>2 minggu</code>, tetapi katup <em>standby</em> sering macet.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Fakta kunci: pompa identik pada pabrik berbeda bisa memiliki tugas <em>RCM</em> berbeda karena konteks operasi berbeda.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jawab daftar cek konteks (<em>redundancy, iklim, beban, keselamatan, standar lingkungan</em>). (2) Lampirkan foto lokasi. (3) Tinjau ulang konteks bila kapasitas produksi berubah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan konfigurasi <code>2</code> aktif + <code>1</code> cadangan, kegagalan <code>1</code> pompa saat <code>standby</code> sehat hanya menurunkan redundansi, tetapi jika <code>standby</code> gagal <em>start</em> (<em>hidden failure</em>), produksi langsung terancam <em>trip</em>. Latihan: Berapa persen kapasitas terpasang jika <code>1</code> dari <code>2</code> pompa aktif mati dan cadangan gagal? Jawaban: <code>50%</code> kapasitas.</p>

<h4>Batas Cakupan</h4>
<p>Dokumentasi kondisi lingkungan dan konfigurasi <em>duty/standby</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.B dan menyiapkan dasar menuju Subbab 4.D. Merujuk SAE JA1011 (1999) Klausul 3 dan 5.1.</p>

<h4>Kesalahan umum</h4>
<p>Menyalin daftar tugas <em>RCM</em> dari pabrik lain tanpa menyesuaikan konfigurasi <em>standby</em> dan iklim lokal.</p>

</details>

<details>
<summary><h3>D. Menyiapkan Jadwal, Fasilitator, dan Template Kerja RCM</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.D memeriksa memastikan sesi analisis berjalan produktif, terstruktur, dan bebas rapat maraton yang melelahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan sesi analisis berjalan produktif, terstruktur, dan bebas rapat maraton yang melelahkan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Durasi sesi ideal: <code>3 jam</code> per pertemuan (<code>2×/minggu</code>), total <code>8 sesi</code> (<code>24 jam</code>).</li>
  <li>Fasilitator menjaga agar <code>7</code> pertanyaan <em>SAE JA1011</em> terjawab urut tanpa melompat ke solusi prematur.</li>
  <li>Gunakan lembar kerja <em>spreadsheet/software</em> yang langsung menampilkan <em>Function → FF → FM → Effect → Consequence → Task</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Efisiensi rapat: <code>1</code> sesi terfokus <code>3 jam</code> biasanya mampu menuntaskan <code>12–18</code> <em>failure mode</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kirim paket <em>baseline</em> dan <em>P&ID</em> <code>3 hari</code> sebelum sesi pertama. (2) Proyektor menampilkan tabel hidup saat rapat. (3) Bagikan ringkasan keputusan dalam <code>24 jam</code> pasca-sesi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika sistem pompa memiliki sekitar <code>96</code> <em>failure mode</em> wajar, dengan kecepatan <code>12–16</code> <em>FM</em>/sesi, analisis selesai dalam <code>6–8</code> sesi (<code>3–4 minggu</code>). Latihan: Berapa total jam rapat yang dibutuhkan untuk <code>8</code> sesi berdurasi <code>3 jam</code>? Jawaban: <code>24 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Persiapan logistik dan instrumen kerja fasilitasi <em>RCM</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.C dan menyiapkan dasar menuju Subbab 4.E. Merujuk SAE JA1011 (1999) dan Gulati (2013) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Mengadakan rapat <code>8 jam</code> penuh sekaligus yang membuat konsentrasi peserta turun drastis setelah jam ketiga.</p>

</details>

<details>
<summary><h3>E. Kick-Off Pilot dan Komitmen Perlindungan Waktu Tim</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.E memeriksa mendapatkan dukungan terbuka manajemen agar anggota tim tidak ditarik keluar di tengah sesi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendapatkan dukungan terbuka manajemen agar anggota tim tidak ditarik keluar di tengah sesi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Manajer pabrik membuka <em>kick-off</em> selama <code>20 menit</code> menegaskan tujuan dan batas proyek.</li>
  <li>Atur petugas pengganti sementara bagi operator selama jam rapat <code>3 jam</code>.</li>
  <li>Publikasikan rencana <em>pilot</em> di papan komunikasi agar seluruh kru tahu apa yang sedang dikerjakan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tanda dukungan nyata: tingkat kehadiran anggota inti <code>&gt;= 90%</code> sepanjang <code>8 sesi</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tunjuk <em>backup</em> untuk setiap anggota inti. (2) Matikan ponsel non-darurat saat sesi. (3) Rayakan setiap tonggak kecil (mis. selesai <em>FMEA</em>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>48</code> slot kehadiran (<code>6</code> anggota × <code>8</code> sesi), tercatat <code>45</code> kehadiran penuh (<code>93,8%</code>). Tingginya kehadiran membuat keputusan analisis bulat tanpa perlu mengulang penjelasan. Latihan: Berapa jumlah absensi yang terjadi sepanjang <code>8</code> sesi tersebut? Jawaban: <code>48 - 45 = 3</code> slot.</p>

<h4>Batas Cakupan</h4>
<p>Penguncian komitmen pimpinan pada awal <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.D dan menyiapkan dasar menuju Subbab 5.A. Merujuk ISO 55001 (2024) Klausul 5.1 dan 7.3.</p>

<h4>Kesalahan umum</h4>
<p>Memulai sesi tanpa pengaturan <em>backup</em> sehingga operator terus dipanggil keluar ruang rapat.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Analisis Fungsi dan Kegagalan Fungsional Cooling Water</h2></summary>
<p><strong>Catatan:</strong> Bab 5 membedah analisis fungsi dan kegagalan fungsional cooling water dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Merumuskan Fungsi Primer yang Terkuantifikasi</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.A memeriksa menulis apa yang harus dilakukan sistem pompa lengkap dengan kata kerja, objek, dan standar kinerja terukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis apa yang harus dilakukan sistem pompa lengkap dengan kata kerja, objek, dan standar kinerja terukur.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Rumus kalimat fungsi: <code>Kata kerja + Objek + Standar kinerja terukur</code>.</li>
  <li>Contoh pompa <em>cooling water</em>: 'Mengalirkan air pendingin minimal <code>450 m³/jam</code> pada tekanan keluar <code>4,5 ± 0,3 bar</code> dari <em>basin</em> ke unit proses secara kontinu.'</li>
  <li>Gunakan kebutuhan proses aktual, bukan sekadar angka tertinggi pada <em>nameplate</em> pompa.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Uji kualitas: setiap pembaca harus dapat mengukur dengan angka apakah fungsi tercapai atau gagal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tanya operator berapa aliran dan tekanan minimum agar produksi normal. (2) Tulis dengan angka dan satuan baku. (3) Validasi terhadap kurva pompa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <em>nameplate</em> pompa <code>500 m³/jam</code> tetapi proses hanya butuh <code>450 m³/jam</code>, standar kinerja ditulis <code>450 m³/jam</code>. Selisih <code>50 m³/jam</code> (<code>10%</code>) adalah margin keamanan desain yang penting bagi toleransi keausan. Latihan: Berapa persen margin terhadap <em>nameplate</em>? Jawaban: <code>50 / 500 = 10,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perumusan fungsi primer pada sistem <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.E dan menyiapkan dasar menuju Subbab 5.B. Merujuk SAE JA1011 (1999) Klausul 5.1.2–5.1.3.</p>

<h4>Kesalahan umum</h4>
<p>Menulis fungsi kabur seperti 'memompa air pendingin dengan baik' tanpa satuan maupun batas tekanan.</p>

</details>

<details>
<summary><h3>B. Mengidentifikasi Fungsi Sekunder (Penampungan, K3, Kontrol, Integritas)</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.B memeriksa menangkap fungsi tersembunyi di luar pemompaan yang sering terlewat namun berbahaya bila gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangkap fungsi tersembunyi di luar pemompaan yang sering terlewat namun berbahaya bila gagal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Containment</em>: menahan air bertekanan di dalam <em>casing</em>, pipa, dan <em>seal</em> tanpa kebocoran berlebih.</li>
  <li><em>Safety/Protection</em>: melindungi operator dari bagian berputar (<em>coupling guard</em>) dan menghentikan motor saat arus lebih.</li>
  <li><em>Control/Indication</em>: menampilkan tekanan keluar (<code>PI</code>) dan memicu <em>alarm</em> tekanan rendah secara akurat.</li>
  <li><em>Integrity/Standby</em>: memungkinkan pompa cadangan otomatis menyala dalam <code>&lt; 15 detik</code> saat pompa aktif <em>trip</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan <em>SAE JA1011</em>: fungsi sekunder sering melahirkan <em>hidden failure</em> yang paling kritis.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan daftar cek kategori (<em>E-S-C-E-S</em>: <em>Environment, Safety, Containment, Economy, Structural</em>). (2) Jangan abaikan alat ukur lokal (<em>pressure gauge</em>). (3) Tulis tiap fungsi terpisah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada sistem <em>cooling water</em>, tim menemukan <code>1</code> fungsi primer dan <code>7</code> fungsi sekunder (termasuk penahan bocor, pelindung kopling, katup <em>check</em>, dan <em>auto-start standby</em>). Latihan: Berapa persen total fungsi yang merupakan fungsi sekunder (<code>7</code> dari <code>8</code>)? Jawaban: <code>7 / 8 = 87,5%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Identifikasi seluruh fungsi sekunder penting sistem <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.A dan menyiapkan dasar menuju Subbab 5.C. Merujuk SAE JA1011 (1999) Klausul 5.1.</p>

<h4>Kesalahan umum</h4>
<p>Hanya menuliskan fungsi utama memompa air dan melupakan pelindung kopling serta instrumen alarm.</p>

</details>

<details>
<summary><h3>C. Memetakan Kegagalan Fungsional Total dan Parsial</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.C memeriksa merinci semua cara fungsi gagal memenuhi standar kinerja, baik mati total maupun turun kapasitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merinci semua cara fungsi gagal memenuhi standar kinerja, baik mati total maupun turun kapasitas.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kegagalan total: aliran <code>0 m³/jam</code> (pompa berhenti atau <em>coupling</em> putus).</li>
  <li>Kegagalan parsial: aliran turun <code>&lt; 450 m³/jam</code> atau tekanan <code>&lt; 4,2 bar</code>.</li>
  <li>Kegagalan berlebih (<em>over-performance</em>): tekanan <code>&gt; 4,8 bar</code> yang membebani pipa/katup.</li>
  <li>Setiap standar kinerja berpotensi menghasilkan <code>1–3</code> kegagalan fungsional.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pentingnya batas parsial: pabrik sering merugi karena suhu proses naik akibat debit kurang, bukan hanya karena pompa mati total.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Cek batas bawah dan batas atas dari setiap fungsi. (2) Pisahkan 'bocor kecil menetes' dari 'bocor deras memicu <em>slip hazard</em>'. (3) Beri kode unik (<code>1A, 1B, 2A</code>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>1</code> fungsi primer (<code>450 m³/jam; 4,5 ± 0,3 bar</code>), tim merumuskan <code>3</code> kegagalan fungsional: <code>1A</code> tidak mengalir sama sekali; <code>1B</code> mengalir <code>&lt; 450 m³/jam</code>; dan <code>1C</code> tekanan <code>&gt; 4,8 bar</code>. Latihan: Jika debit turun ke <code>410 m³/jam</code>, kode kegagalan mana yang terjadi? Jawaban: <code>1B</code> (kegagalan parsial).</p>

<h4>Batas Cakupan</h4>
<p>Identifikasi kegagalan fungsional total, parsial, dan berlebih.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.B dan menyiapkan dasar menuju Subbab 5.D. Merujuk SAE JA1011 (1999) Klausul 5.2.</p>

<h4>Kesalahan umum</h4>
<p>Hanya mencatat kondisi 'pompa mati' sebagai satu-satunya kegagalan fungsional.</p>

</details>

<details>
<summary><h3>D. Menjaga Ketajaman Fungsi Pelindung (Protective Devices)</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.D memeriksa menjelaskan mengapa fungsi alat pengaman wajib dipisahkan dari peralatan yang dilindunginya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa fungsi alat pengaman wajib dipisahkan dari peralatan yang dilindunginya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Alat pelindung: <em>pressure switch</em>, <em>check valve</em>, <em>overload relay</em>, <em>coupling guard</em>.</li>
  <li>Kegagalan <em>check valve</em> macet terbuka memicu aliran balik (<em>backflow</em>) dan putaran terbalik pompa.</li>
  <li>Alat pelindung memiliki <em>hidden function</em>: kegagalannya tidak terasa selama pompa normal.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan kunci: jika <em>protective device</em> gagal saat dibutuhkan, terjadilah <em>multiple failure</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Daftar seluruh <em>trip, alarm, relief,</em> dan <em>check valve</em> di dalam batas <em>in-scope</em>. (2) Nyatakan standar pemicunya secara eksplisit (mis. <em>trip</em> pada <code>P &lt; 3,2 bar</code>). (3) Tandai sebagai kandidat <em>FFI</em> (<em>Failure-Finding Task</em>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada <em>pilot</em>, <em>pressure switch PSL-101</em> disetel menghidupkan pompa cadangan pada <code>3,2 bar</code> dalam <code>&lt; 15 detik</code>. Sebelum <em>RCM</em>, alat ini tidak pernah diuji selama <code>3 tahun</code>. Latihan: Apa bahaya jika <em>PSL-101</em> macet? Jawaban: pompa cadangan gagal menyala otomatis saat pompa utama <em>trip</em>.</p>

<h4>Batas Cakupan</h4>
<p>Pemodelan fungsi perangkat pengaman dan <em>standby</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.C dan menyiapkan dasar menuju Subbab 5.E. Merujuk SAE JA1011 (1999) Klausul 5.1.2 dan 5.5.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap pompa cadangan pasti langsung menyala tanpa pernah memodelkan kegagalan sakelar otomatisnya.</p>

</details>

<details>
<summary><h3>E. Validasi Daftar Fungsi Bersama Operator Senior</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.E memeriksa memastikan tidak ada kesalahan asumsi rekayasa sebelum tim masuk ke fase <em>FMEA</em> yang lebih panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan tidak ada kesalahan asumsi rekayasa sebelum tim masuk ke fase <em>FMEA</em> yang lebih panjang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bacakan seluruh <code>8</code> pernyataan fungsi dan <code>19</code> kegagalan fungsional di depan tim.</li>
  <li>Pastikan angka tekanan, debit, dan waktu tanggap cocok dengan kondisi ruang kontrol.</li>
  <li>Tandai asumsi yang masih perlu diverifikasi di lapangan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Gerbang mutu tahap 1: tidak boleh lanjut ke <em>FMEA</em> sebelum <code>100%</code> fungsi terverifikasi akurat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa konsistensi satuan. (2) Cek apakah semua komponen <em>in-scope</em> sudah terwakili fungsinya. (3) Bekukan daftar fungsi versi <code>1.0</code>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat validasi, operator mengoreksi waktu <em>auto-start</em> cadangan dari <code>30 detik</code> menjadi maksimal <code>15 detik</code> karena suhu <em>heat exchanger</em> langsung memicu <em>alarm</em> tinggi pada detik ke-20. Latihan: Berapa detik penyangga tersisa antara <em>auto-start</em> (<code>15 dtk</code>) dan <em>alarm</em> (<code>20 dtk</code>)? Jawaban: <code>5 detik</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan akhir kualitas daftar fungsi sebelum <em>FMEA</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.D dan menyiapkan dasar menuju Subbab 6.A. Merujuk SAE JA1011 (1999) Klausul 5.1–5.2.</p>

<h4>Kesalahan umum</h4>
<p>Melewati validasi operator sehingga seluruh baris <em>FMEA</em> memakai batas kinerja yang keliru.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Bedah Failure Mode dan Failure Effect (FMEA Lapangan)</h2></summary>
<p><strong>Catatan:</strong> Bab 6 membedah bedah failure mode dan failure effect (fmea lapangan) dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Menentukan Tingkat Kedalaman Failure Mode yang Tepat</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.A memeriksa menulis <em>failure mode</em> cukup rinci untuk memilih tugas perbaikan, tanpa tenggelam di level atomik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis <em>failure mode</em> cukup rinci untuk memilih tugas perbaikan, tanpa tenggelam di level atomik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Terlalu dangkal: 'pompa rusak' (tidak bisa menentukan tugas <em>PM/PdM</em>).</li>
  <li>Terlalu dalam: 'retak mikro kristal <em>carbide</em> pada baut M12' (memboroskan waktu).</li>
  <li>Tepat: '<em>mechanical seal</em> bocor akibat <em>misalignment</em> poros' atau '<em>bearing</em> aus akibat kurang pelumas'.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan <em>SAE JA1011</em> (<code>5.3.3</code>): rumuskan penyebab hingga tingkat di mana kebijakan pemeliharaan tepat dapat dipilih.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan kata benda + penyebab (<em>apa yang gagal + mengapa</em>). (2) Fokus pada mode yang wajar terjadi (<em>reasonably likely</em>). (3) Masukkan kejadian historis, risiko desain, dan potensi kesalahan manusia.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada pompa <em>cooling water</em>, mode 'kegagalan <em>seal</em>' dipecah menjadi <code>3</code> mode nyata: (a) <em>seal</em> aus karena <em>dry running</em>, (b) <em>seal</em> rusak karena <em>misalignment</em>, dan (c) <em>O-ring</em> getas karena panas/kimia. Ketiganya membutuhkan pencegahan berbeda. Latihan: Tugas apa yang mencegah mode (b)? Jawaban: <em>laser shaft alignment</em> dan inspeksi getaran.</p>

<h4>Batas Cakupan</h4>
<p>Pengaturan granularitas <em>failure mode</em> yang efektif.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.E dan menyiapkan dasar menuju Subbab 6.B. Merujuk SAE JA1011 (1999) Klausul 5.3.</p>

<h4>Kesalahan umum</h4>
<p>Menulis satu baris 'seal rusak' padahal penyebabnya mencakup pemasangan salah, <em>dry run</em>, dan <em>misalignment</em>.</p>

</details>

<details>
<summary><h3>B. Menangkap Human Error dan Kondisi Operasi Abnormal sebagai FM</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.B memeriksa menyadari bahwa tidak semua kerusakan berasal dari usia komponen fisik semata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyadari bahwa tidak semua kerusakan berasal dari usia komponen fisik semata.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Contoh kesalahan manusia: katup <em>venting</em> lupa ditutup, salah jenis oli pelumas, pengencangan baut berlebih.</li>
  <li>Contoh operasi abnormal: <em>strainer</em> mampat memicu kavitasi, pompa menyala dengan katup hisap tertutup.</li>
  <li>Mode ini sering menghasilkan solusi <em>SOP/WI</em>, pelatihan, atau <em>poka-yoke</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Proporsi lapangan: sekitar <code>20–30%</code> kegagalan pompa di industri dipicu kombinasi operasi dan perawatan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tinjau <code>4</code> kasus <em>rework</em> dari Bab 3.C. (2) Tanya: 'bagaimana cara paling mudah manusia merusak ini tanpa sengaja?'. (3) Catat sebagai <em>FM</em> sah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>24</code> kegagalan historis, <code>4</code> kasus <em>seal</em> (<code>16,7%</code>) berawal dari teknisi tidak melakukan <em>venting</em> udara sebelum <em>start-up</em> (<em>dry running</em>). Menambahkan langkah <em>venting</em> bertanda wajib di <em>checklist start-up</em> langsung memotong sumber tersebut. Latihan: Berapa persentase kegagalan yang tetap murni karena faktor teknis lain? Jawaban: <code>100% - 16,7% = 83,3%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penyertaan kesalahan operasional dan pemeliharaan dalam <em>FMEA</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.A dan menyiapkan dasar menuju Subbab 6.C. Merujuk SAE JA1011 (1999) Klausul 5.3 dan Gulati (2013) Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Menghindari mencantumkan kesalahan pemasangan karena takut menyinggung rekan tim.</p>

</details>

<details>
<summary><h3>C. Menulis Failure Effect Tanpa Asumsi Ada Tugas PM Saat Ini</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.C memeriksa menggambarkan apa yang benar-benar terjadi jika <em>failure mode</em> dibiarkan terjadi tanpa pencegahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggambarkan apa yang benar-benar terjadi jika <em>failure mode</em> dibiarkan terjadi tanpa pencegahan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Lima elemen wajib <em>failure effect</em>: bukti kegagalan terlihat operator/tidak, risiko K3/lingkungan, dampak produksi, kerusakan fisik ikutan, dan estimasi waktu perbaikan (<em>downtime</em>).</li>
  <li>Tulis secara objektif dan berurutan dari detik pertama hingga pulih.</li>
  <li>Hindari menulis 'tidak masalah karena biasanya dicek mingguan'.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip <em>unmitigated effect</em>: efek harus dinilai seolah tidak ada tugas pemeliharaan yang sedang berjalan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jelaskan <em>alarm</em>/indikasi apa yang muncul di <em>DCS</em>. (2) Estimasi lama pemulihan menggunakan data <em>MTTR</em> riil. (3) Cantumkan risiko lanjutan (mis. percikan air panas).</p>

<h4>Contoh &amp; latihan</h4>
<p>Efek '<em>bearing</em> aus akibat kurang pelumas': getaran dan suara bising naik; suhu <em>bearing</em> melampaui <code>85 °C</code>; bila dibiarkan, poros macet dan motor <em>trip</em> seketika. Pompa <em>standby</em> mengambil alih; perbaikan butuh <code>10 jam</code> dan penggantian <em>bearing/seal</em> (<code>Rp22 juta</code>). Latihan: Sebutkan <code>2</code> bukti dini yang terlihat sebelum poros macet! Jawaban: naiknya getaran/suara dan suhu <em>bearing</em>.</p>

<h4>Batas Cakupan</h4>
<p>Standar penulisan efek kegagalan yang lengkap dan faktual.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.B dan menyiapkan dasar menuju Subbab 6.D. Merujuk SAE JA1011 (1999) Klausul 5.4.</p>

<h4>Kesalahan umum</h4>
<p>Menulis efek terlalu singkat seperti 'pompa berhenti' tanpa menyebut waktu pulih maupun tanda peringatan.</p>

</details>

<details>
<summary><h3>D. Menghindari Duplikasi FM Antar Pompa Kembar (A, B, C)</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.D memeriksa menjaga efisiensi kerja tim saat menganalisis <code>3</code> pompa identik dalam satu sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga efisiensi kerja tim saat menganalisis <code>3</code> pompa identik dalam satu sistem.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Lakukan analisis lengkap sekali pada <em>template</em> pompa induk (<em>P-101A</em>).</li>
  <li>Salin dan sesuaikan hanya perbedaan konteks pada <em>P-101B</em> (aktif) dan <em>P-101C</em> (<em>standby</em>).</li>
  <li>Perhatikan <em>FM</em> unik pada pompa <em>standby</em>: <em>bearing brinelling</em>, <em>seal</em> lengket, dan gagal <em>start</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Penghematan waktu: metode <em>template</em> menghemat <code>~60%</code> waktu analisis aset identik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tandai apakah konteks operasi antar pompa berbeda. (2) Pisahkan daftar <em>FM</em> spesifik <em>standby</em>. (3) Tinjau ulang bersama operator.</p>

<h4>Contoh &amp; latihan</h4>
<p>Analisis penuh <em>P-101A</em> menghasilkan <code>42</code> <em>failure mode</em>. Karena <em>P-101B</em> identik, penyalinan hanya butuh <code>15 menit</code> verifikasi. Pada <em>P-101C</em> (<em>standby</em>), tim menambahkan <code>6</code> <em>FM</em> khusus kondisi diam. Total <em>FM</em> pompa adalah <code>42 + 6 = 48</code> mode unik. Latihan: Berapa persen tambahan mode khusus <em>standby</em> dibanding pompa aktif? Jawaban: <code>6 / 42 = 14,3%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Efisiensi pemodelan aset identik dalam konfigurasi <em>duty/standby</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.C dan menyiapkan dasar menuju Subbab 6.E. Merujuk SAE JA1011 (1999) Klausul 5.3.</p>

<h4>Kesalahan umum</h4>
<p>Menganalisis ulang <code>3</code> pompa identik dari nol secara berulang hingga peserta kelelahan.</p>

</details>

<details>
<summary><h3>E. Ringkasan Kuantitatif Hasil FMEA Pilot</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.E memeriksa mengemas hasil akhir fase <em>FMEA</em> sistem pompa sebelum melangkah ke pohon keputusan <em>RCM</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengemas hasil akhir fase <em>FMEA</em> sistem pompa sebelum melangkah ke pohon keputusan <em>RCM</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Total yang terpetakan pada sistem <em>cooling water</em>: <code>8</code> fungsi, <code>19</code> kegagalan fungsional, dan <code>84</code> <em>failure mode</em>.</li>
  <li>Distribusi dominan: mekanis berputar (<code>38</code>), perpipaan/katup (<code>22</code>), listrik (<code>12</code>), instrumen (<code>12</code>).</li>
  <li>Seluruh <code>84</code> baris telah dilengkapi <em>failure effect</em> terverifikasi tim lintas fungsi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Cakupan kualitas: <code>100%</code> <em>failure mode</em> memiliki minimal <code>1</code> efek terukur dan terhubung ke bukti nyata.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa tidak ada baris kosong pada kolom <em>Effect</em>. (2) Pastikan nama komponen cocok dengan <em>CMMS</em>. (3) Bekukan <em>worksheet</em> untuk sesi klasifikasi konsekuensi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebanyak <code>38</code> dari <code>84</code> <em>failure mode</em> berada pada komponen mekanis berputar (<em>seal, bearing, coupling, impeller</em>). Persentase dominasinya adalah <code>38 / 84 = 45,2%</code>. Latihan: Berapa persen gabungan listrik dan instrumen (<code>12 + 12</code>)? Jawaban: <code>24 / 84 = 28,6%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Rekapitulasi data <em>FMEA</em> sistem <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.D dan menyiapkan dasar menuju Subbab 7.A. Merujuk SAE JA1011 (1999) Klausul 5.1–5.4.</p>

<h4>Kesalahan umum</h4>
<p>Menutup fase <em>FMEA</em> dengan puluhan baris <em>failure effect</em> yang masih kosong atau tertulis 'TBD'.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Klasifikasi Konsekuensi dan Pohon Keputusan RCM</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membedah klasifikasi konsekuensi dan pohon keputusan rcm dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Menyaring Evident vs Hidden Failures</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.A memeriksa memisahkan kegagalan yang langsung terlihat operator dari kegagalan tersembunyi pada alat pengaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan kegagalan yang langsung terlihat operator dari kegagalan tersembunyi pada alat pengaman.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Evident failure</em>: langsung diketahui kru operasi dalam keadaan normal (mis. pompa aktif <em>trip</em>, kebocoran besar).</li>
  <li><em>Hidden failure</em>: tidak diketahui sampai alat tersebut dibutuhkan (mis. <em>check valve</em> macet, <em>PSL-101</em> mati).</li>
  <li>Klasifikasi ini menjadi gerbang pertama pohon keputusan <em>SAE JA1011</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan kunci: seluruh fungsi <em>standby</em>, <em>alarm</em>, dan <em>trip</em> wajib diperiksa apakah termasuk <em>hidden failure</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tanya: 'apakah operator sadar jika kegagalan ini terjadi sendiri di kondisi normal?'. (2) Jika 'tidak', tandai <code>H</code> (<em>Hidden</em>). (3) Jangan lupa meninjau kegagalan <em>multiple failure</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>84</code> <em>failure mode</em> sistem <em>cooling water</em>, <code>68</code> bersifat <em>evident</em> (<code>81,0%</code>) dan <code>16</code> bersifat <em>hidden</em> (<code>19,0%</code>), termasuk gagal <em>start</em> pompa cadangan dan macetnya <em>check valve</em>. Latihan: Apakah lampu indikator <em>alarm</em> yang putus termasuk <em>evident</em> atau <em>hidden</em>? Jawaban: <em>hidden</em>, kecuali memiliki tombol uji berkala.</p>

<h4>Batas Cakupan</h4>
<p>Penerapan filter pertama pohon keputusan <em>RCM</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.E dan menyiapkan dasar menuju Subbab 7.B. Merujuk SAE JA1011 (1999) Klausul 5.5.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan <em>hidden failure</em> karena selama ini belum pernah terlihat menimbulkan gangguan.</p>

</details>

<details>
<summary><h3>B. Menilai Konsekuensi Keselamatan dan Lingkungan (S/E)</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.B memeriksa menentukan apakah kegagalan berpotensi melukai pekerja atau melanggar baku mutu lingkungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah kegagalan berpotensi melukai pekerja atau melanggar baku mutu lingkungan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Risiko <em>Safety</em>: semburan air panas bertekanan, paparan bagian berputar terbuka, sengatan listrik.</li>
  <li>Risiko <em>Environment</em>: tumpahan air mengandung bahan kimia pengolahan melewati batas <em>drain</em>.</li>
  <li>Toleransi <em>SAE JA1011</em>: tugas proaktif wajib menurunkan risiko ke tingkat yang dapat ditoleransi (<em>tolerable</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Hierarki ketat: keselamatan dan lingkungan selalu diprioritaskan di atas pertimbangan biaya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Evaluasi apakah cedera serius mungkin terjadi jika tak ada tugas pencegahan. (2) Jika tidak ada tugas proaktif yang efektif untuk risiko <em>S/E</em>, wajib dilakukan <em>redesign</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebanyak <code>9</code> dari <code>84</code> <em>failure mode</em> membawa konsekuensi <em>S/E</em> (contoh: pelindung kopling lepas dan <em>grounding</em> motor terputus). Semua <code>9</code> mode mendapat prioritas tertinggi dalam jadwal eksekusi. Latihan: Berapa persen total mode yang berkonsekuensi <em>S/E</em>? Jawaban: <code>9 / 84 = 10,7%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Identifikasi konsekuensi keselamatan dan lingkungan pada <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.A dan menyiapkan dasar menuju Subbab 7.C. Merujuk SAE JA1011 (1999) Klausul 5.5–5.7.</p>

<h4>Kesalahan umum</h4>
<p>Menjadikan alasan 'terlalu mahal' untuk membiarkan kegagalan berisiko cedera tanpa mitigasi.</p>

</details>

<details>
<summary><h3>C. Konsekuensi Operasional vs Non-Operasional</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.C memeriksa membedakan kegagalan yang mengganggu produksi dari kegagalan yang hanya memicu biaya perbaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kegagalan yang mengganggu produksi dari kegagalan yang hanya memicu biaya perbaikan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Operasional (<code>O</code>): menurunkan produksi, mutu produk, atau memicu <em>trip</em> unit lain (contoh: pompa gagal saat <em>standby</em> tidak tersedia).</li>
  <li>Non-operasional (<code>N</code>): hanya menimbulkan biaya perbaikan langsung tanpa gangguan produksi (contoh: lampu panel lokal mati bila ada pembacaan <em>DCS</em>).</li>
  <li>Untuk <code>O</code> dan <code>N</code>, kelayakan ekonomi menjadi syarat mutlak tugas proaktif.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan biaya: biaya tugas proaktif selama setahun harus <code>&lt;</code> biaya kegagalan yang dicegahnya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung estimasi biaya kegagalan tahunan bila <em>run-to-failure</em>. (2) Bandingkan dengan biaya inspeksi/<em>PM</em> tahunan. (3) Pilih opsi biaya total terendah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>59</code> mode <em>evident</em> non-<em>S/E</em>, <code>41</code> berdampak operasional (<code>O</code>) dan <code>18</code> berdampak non-operasional (<code>N</code>). Untuk mode <code>N</code> bernilai perbaikan kecil (<code>Rp500 ribu</code>), manajemen menerima strategi <em>run-to-failure</em> daripada inspeksi mahal. Latihan: Berapa persen mode <em>non-S/E evident</em> yang merupakan operasional? Jawaban: <code>41 / 59 = 69,5%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pemilahan konsekuensi ekonomi pada sistem pompa.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.B dan menyiapkan dasar menuju Subbab 7.D. Merujuk SAE JA1011 (1999) Klausul 5.5 dan 5.7.</p>

<h4>Kesalahan umum</h4>
<p>Membuat jadwal inspeksi harian mahal untuk komponen murah yang kerusakannya tidak memengaruhi produksi.</p>

</details>

<details>
<summary><h3>D. Menentukan Interval P-F dan Pemilihan Tugas On-Condition</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.D memeriksa memilih tugas pemantauan kondisi (<em>PdM</em>) hanya jika gejala kerusakan dini dapat dideteksi jelas sebelum gagal total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih tugas pemantauan kondisi (<em>PdM</em>) hanya jika gejala kerusakan dini dapat dideteksi jelas sebelum gagal total.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>P-F interval</em>: selang waktu antara terdeteksinya potensi gagal (<em>P</em>) hingga kegagalan fungsional (<em>F</em>).</li>
  <li>Contoh <em>bearing</em>: getaran ultrasonik/spektrum (<code>P-F ≈ 1–3 bulan</code>), suhu naik (<code>P-F ≈ 1–4 minggu</code>), suara kasar (<code>P-F ≈ beberapa hari</code>).</li>
  <li>Syarat tugas <em>on-condition</em>: interval inspeksi wajib <code>&lt; P-F</code>, umumnya <code>P-F / 2</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumus interval inspeksi praktis: $$I_{\text{PdM}} \le \frac{P\text{-}F}{2}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Identifikasi gejala fisik dini paling andal. (2) Estimasi <em>P-F</em> paling pendek yang masuk akal. (3) Tetapkan interval <em>PdM</em> setengah atau sepertiga dari <em>P-F</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Analisis getaran pada <em>bearing</em> pompa memiliki interval <em>P-F</em> terpendek <code>6 minggu</code>. Dengan aturan praktis <code>P-F / 2</code>, jadwal pengukuran ditetapkan maksimal setiap <code>3 minggu</code> (atau <code>2 minggu</code> untuk kepastian tinggi). Latihan: Jika dipilih jadwal <code>1×/bulan</code> (<code>4 minggu</code>), apakah memenuhi syarat <code>&lt;= P-F/2</code>? Jawaban: tidak (<code>4 &gt; 3</code>).</p>

<h4>Batas Cakupan</h4>
<p>Penentuan interval inspeksi berbasis <em>P-F</em> pada sistem pompa.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.C dan menyiapkan dasar menuju Subbab 7.E. Merujuk SAE JA1011 (1999) Klausul 5.7.2.</p>

<h4>Kesalahan umum</h4>
<p>Melakukan uji getaran <code>1×/tahun</code> padahal waktu berkembangnya kerusakan <em>bearing</em> hanya <code>6 minggu</code>.</p>

</details>

<details>
<summary><h3>E. Distribusi Hasil Keputusan Tugas untuk 84 Failure Mode</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.E memeriksa merangkum seluruh strategi pemeliharaan hasil pohon keputusan sebelum dikemas menjadi paket kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum seluruh strategi pemeliharaan hasil pohon keputusan sebelum dikemas menjadi paket kerja.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>On-condition / PdM</em>: <code>29</code> mode (getaran, termografi, cek kebocoran/suara).</li>
  <li><em>Scheduled restoration / discard</em>: <code>11</code> mode (ganti <em>O-ring</em>, <em>greasing</em> terjadwal, kuras <em>strainer</em>).</li>
  <li><em>Failure-finding (FFI)</em>: <code>16</code> mode (<em>uji auto-start</em>, uji <em>PSL-101</em>, uji <em>check valve</em>).</li>
  <li><em>Run-to-failure (RTF)</em>: <code>21</code> mode (biaya kecil, <em>non-S/E</em>).</li>
  <li><em>Redesign / SOP</em>: <code>7</code> mode (penambahan katup <em>venting</em>, perbaikan <em>coupling guard</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Total terverifikasi: <code>29 + 11 + 16 + 21 + 7 = 84</code> mode (<code>100%</code> tertutup tanpa sisa).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan setiap mode memiliki tepat <code>1</code> strategi akhir. (2) Tandai tindakan <em>redesign</em> sebagai proyek terpisah. (3) Verifikasi tidak ada kontradiksi antar tugas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Persentase strategi proaktif (<em>PdM + scheduled + FFI</em>) adalah <code>(29 + 11 + 16) / 84 = 56 / 84 = 66,7%</code>, sementara <em>RTF</em> hanya <code>25,0%</code> dan <em>redesign/SOP</em> <code>8,3%</code>. Latihan: Berapa persen total mode yang ditangani dengan <em>PdM</em>? Jawaban: <code>29 / 84 = 34,5%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Rekapitulasi akhir pohon keputusan <em>RCM</em> sistem <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.D dan menyiapkan dasar menuju Subbab 8.A. Merujuk SAE JA1011 (1999) Klausul 5.6–5.7.</p>

<h4>Kesalahan umum</h4>
<p>Menyisakan mode <em>hidden failure</em> pada status <em>RTF</em> padahal konsekuensi <em>multiple failure</em>-nya menghentikan pabrik.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Mengemas Hasil RCM Menjadi Paket Tugas (Task Packaging)</h2></summary>
<p><strong>Catatan:</strong> Bab 8 membedah mengemas hasil rcm menjadi paket tugas (task packaging) dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Menggabungkan Tugas Berdasarkan Disiplin dan Interval Waktu</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.A memeriksa menghindari pemborosan waktu jalan teknisi dengan mengelompokkan tugas sejenis ke satu <em>work order</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghindari pemborosan waktu jalan teknisi dengan mengelompokkan tugas sejenis ke satu <em>work order</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kelompokkan menurut disiplin: mekanik, listrik, instrumen, <em>PdM analyst</em>, dan operator.</li>
  <li>Selaraskan interval ke grid standar: harian, mingguan, bulanan, kuartalan, tahunan.</li>
  <li>Gabungkan tugas <em>off-line</em> agar pompa cukup dihentikan sekali untuk beberapa pekerjaan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Efisiensi <em>packaging</em>: menggabungkan <code>56</code> tugas individual menjadi hanya <code>11</code> rute/<em>PM plan</em> rapi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Urutkan <code>56</code> tugas berdasarkan <code>(disiplin, status running/stopped, interval)</code>. (2) Satukan ke <em>job plan</em> berurutan fisik di area pompa. (3) Estimasi ulang total jam kerja tiap paket.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebelumnya <code>3</code> teknisi datang di hari berbeda untuk memeriksa baut, oli, dan <em>strainer</em>. Setelah dikemas dalam <code>1</code> <em>route PM</em> bulanan mekanik (<code>45 menit/pompa</code>), waktu persiapan izin kerja turun dari <code>90 menit</code> menjadi <code>30 menit</code>. Latihan: Hitung persentase penghematan waktu izin kerja! Jawaban: <code>(90 - 30) / 90 = 66,7%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengelompokan tugas menjadi paket kerja efisien.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.E dan menyiapkan dasar menuju Subbab 8.B. Merujuk Gulati (2013) Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Menerbitkan <code>56</code> <em>work order</em> terpisah setiap bulan sehingga <em>planner</em> dan operator kewalahan.</p>

</details>

<details>
<summary><h3>B. Menyusun Operator Care Rounds (Tugas Harian Sederhana)</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.B memeriksa memberdayakan operator untuk menangkap tanda awal kebocoran, suara aneh, atau suhu tidak normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memberdayakan operator untuk menangkap tanda awal kebocoran, suara aneh, atau suhu tidak normal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tugas ringan tanpa alat rumit: cek level oli di <em>sight glass</em>, kebocoran <em>seal</em>, tekanan keluar, dan getaran sentuh/dengar.</li>
  <li>Durasi ronde maksimal <code>5–10 menit</code> per <em>shift</em>.</li>
  <li>Sediakan ambang batas jelas (<em>merah/kuning/hijau</em>) di lembar cek digital.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan sukses: tugas operator harus singkat dan langsung terhubung ke aksi <em>notification</em> bila abnormal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Rancang rute <code>8</code> titik cek visual. (2) Latih operator membedakan tetesan <em>seal</em> normal vs abnormal. (3) Rekam hasil ke <em>tablet</em> operator.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ronde operator mendeteksi <em>strainer</em> mulai mampat saat selisih tekanan naik dari <code>0,2 bar</code> ke <code>0,6 bar</code> (<code>4</code> hari sebelum kavitasi parah). Pembersihan terjadwal dilakukan tanpa henti darurat. Latihan: Berapa bar kenaikan selisih tekanan dari kondisi bersih? Jawaban: <code>0,6 - 0,2 = 0,4 bar</code>.</p>

<h4>Batas Cakupan</h4>
<p>Integrasi inspeksi ringan harian ke dalam rutinitas operator.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.A dan menyiapkan dasar menuju Subbab 8.C. Merujuk Gulati (2013) Bab 4 dan ISO 55001 (2024) Klausul 8.1.</p>

<h4>Kesalahan umum</h4>
<p>Menumpuk puluhan tugas teknis rumit kepada operator sehingga lembar cek hanya diisi asal centang.</p>

</details>

<details>
<summary><h3>C. Merancang Failure-Finding Task untuk Pompa Standby dan PSL-101</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.C memeriksa mengubah <em>hidden failure</em> yang diam menjadi risiko terkendali melalui uji fungsi berkala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah <em>hidden failure</em> yang diam menjadi risiko terkendali melalui uji fungsi berkala.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Uji <em>rotational run</em> pompa <em>standby</em> setiap <code>2 minggu</code> sekaligus menjaga kelumasan <em>seal/bearing</em>.</li>
  <li>Uji simulasi <em>trip PSL-101</em> setiap <code>6 bulan</code> untuk memastikan sinyal <em>auto-start</em> masuk <code>&lt; 15 detik</code>.</li>
  <li>Uji penutupan rapat <em>check valve</em> setiap kali pergantian pompa.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumus interval <em>FFI</em> sederhana: $$FFI \approx 2 \times MTBF_{\text{hidden}} \times (1 - A_{\text{target}})$$ untuk $MTBF &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan pengujian tidak menghentikan pabrik (<em>safe online test</em>). (2) Catat waktu tanggap <em>start-up</em> aktual. (3) Segera perbaiki bila alat gagal pada saat uji.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <em>PSL-101</em> memiliki <em>MTBF</em> <code>40 tahun</code> (<code>480 bulan</code>) dan target ketersediaan pengaman <code>99%</code> (<code>1 - A = 0,01</code>), maka interval uji perkiraan adalah <code>2 × 480 × 0,01 = 9,6 bulan</code>, sehingga dibulatkan konservatif menjadi <code>6 bulan</code>. Latihan: Berapa kali uji dilakukan per tahun pada interval <code>6 bulan</code>? Jawaban: <code>2</code> kali/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Perancangan pengujian berkala untuk perangkat pengaman tersembunyi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.B dan menyiapkan dasar menuju Subbab 8.D. Merujuk SAE JA1011 (1999) Klausul 5.7.5.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan pompa cadangan diam tak pernah dinyalakan selama berbulan-bulan lalu berharap menyala saat darurat.</p>

</details>

<details>
<summary><h3>D. Menghapus Tugas PM Lama yang Tidak Memberi Nilai Tambah</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.D memeriksa membebaskan jam kerja teknisi dengan membuang jadwal bongkar rutin yang tidak didukung bukti <em>RCM</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membebaskan jam kerja teknisi dengan membuang jadwal bongkar rutin yang tidak didukung bukti <em>RCM</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Evaluasi <code>14</code> tugas <em>PM</em> lama sebelum <em>RCM</em>.</li>
  <li>Hapus tugas <em>overhaul</em> tahunan tanpa bukti keausan karena memicu risiko kesalahan rakit ulang.</li>
  <li>Ganti <em>time-based</em> dengan <em>condition-based</em> (<em>PdM</em>) untuk komponen yang punya gejala dini jelas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip optimasi: <em>RCM</em> bukan menambah beban kerja, melainkan menggeser jam kerja ke tugas yang benar.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bandingkan daftar <em>PM</em> lama vs paket <em>RCM</em> baru. (2) Hitung selisih jam kerja tahunan. (3) Minta persetujuan manajer untuk menonaktifkan <em>PM</em> lama di <em>CMMS</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Penghapusan <code>4</code> jadwal bongkar rutin tahunan yang tak perlu menghemat <code>96 jam-orang/tahun</code>, sementara tambahan <code>PdM</code> dan <code>FFI</code> membutuhkan <code>72 jam-orang/tahun</code>. Hasil bersihnya adalah penghematan <code>24 jam-orang/tahun</code> sekaligus perlindungan risiko lebih tinggi. Latihan: Berapa persen penghematan jam bersih terhadap beban tugas lama (<code>96 jam</code>)? Jawaban: <code>24 / 96 = 25,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pembersihan tugas pemeliharaan lama (<em>PM rationalisation</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.C dan menyiapkan dasar menuju Subbab 8.E. Merujuk Gulati (2013) Bab 2 dan 4.</p>

<h4>Kesalahan umum</h4>
<p>Menambahkan seluruh tugas <em>RCM</em> baru di atas <em>PM</em> lama tanpa pernah menghapus satu pun tugas usang.</p>

</details>

<details>
<summary><h3>E. Menyusun Paket Redesign dan Perbaikan SOP Cepat</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.E memeriksa menangani <code>7</code> mode yang tidak cukup dipecahkan dengan inspeksi semata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani <code>7</code> mode yang tidak cukup dipecahkan dengan inspeksi semata.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pasang tanda panah dan instruksi wajib <em>venting seal</em> sebelum <em>start-up</em> pompa.</li>
  <li>Perbaiki baut dan <em>pin</em> pengunci pelindung kopling agar cepat dilepas dan selalu terpasang kembali.</li>
  <li>Sediakan alat <em>laser alignment</em> internal untuk memotong ketergantungan pada vendor luar.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prioritas <em>redesign</em>: selesaikan perbaikan keselamatan dan pencegah <em>rework</em> terlebih dahulu (<code>&lt;= 30 hari</code>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Estimasi biaya material dan waktu pasang. (2) Jalankan prosedur <em>MOC</em> sederhana. (3) Latih seluruh mekanik dan operator atas perubahan tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Total biaya <code>7</code> perbaikan kecil (<em>venting sign</em>, pelindung kopling, kartu <em>alignment</em>) adalah <code>Rp38 juta</code>, jauh di bawah potensi pencegahan <code>4</code> kali <em>rework seal</em> (<code>Rp120 juta/tahun</code>). Latihan: Hitung masa pengembalian modal sederhana (<em>payback</em>)! Jawaban: <code>(38 / 120) × 12 bulan = 3,8 bulan</code>.</p>

<h4>Batas Cakupan</h4>
<p>Eksekusi tindakan <em>default redesign</em> dan pembaruan <em>SOP</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.D dan menyiapkan dasar menuju Subbab 9.A. Merujuk SAE JA1011 (1999) Klausul 5.7.6.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan daftar rekomendasi <em>redesign</em> menumpuk tanpa anggaran maupun pemilik eksekusi.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Implementasi Paket Tugas ke CMMS dan Gudang</h2></summary>
<p><strong>Catatan:</strong> Bab 9 membedah implementasi paket tugas ke cmms dan gudang dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Memasukkan 11 Job Plan Baru ke CMMS</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.A memeriksa mengubah dokumen hasil rapat <em>RCM</em> menjadi jadwal kerja otomatis yang muncul tepat waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah dokumen hasil rapat <em>RCM</em> menjadi jadwal kerja otomatis yang muncul tepat waktu.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Setiap <em>Job Plan</em> memuat: langkah ringkas, alat ukur, <em>PPE</em>, batas keberterimaan, dan estimasi jam kerja.</li>
  <li>Nonaktifkan <em>4</em> <em>PM</em> lama di <em>CMMS</em> agar tidak muncul tugas ganda.</li>
  <li>Atur tanggal mulai bergilir (<em>level-loading</em>) agar beban tidak menumpuk di minggu pertama bulan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Indikator siap jalan: <code>100%</code> <em>Job Plan</em> memiliki durasi, disiplin, dan <em>checklist</em> numerik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Uji coba penerbitan <code>1</code> <em>WO</em> per <em>Job Plan</em>. (2) Periksa tag aset terhubung benar. (3) Konfirmasi alur notifikasi otomatis ke <em>planner</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>11</code> <em>Job Plan</em>, <code>6</code> dijalankan mingguan/dwimingguan dan <code>5</code> bulanan/semesteran. Pemerataan jadwal membagi <code>48 jam</code> kerja <em>PM/PdM</em> secara merata menjadi <code>12 jam/minggu</code>. Latihan: Jika ada <code>2</code> mekanik dan <code>1</code> analis <em>PdM</em>, berapa beban rata-rata per orang per minggu? Jawaban: <code>12 / 3 = 4 jam/minggu</code>.</p>

<h4>Batas Cakupan</h4>
<p>Konfigurasi <em>Job Plan</em> dan perataan jadwal pada <em>CMMS</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.E dan menyiapkan dasar menuju Subbab 9.B. Merujuk Gulati (2013) Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Menjadwalkan seluruh <em>PM</em> bulanan jatuh tepat pada tanggal <code>1</code> setiap bulan.</p>

</details>

<details>
<summary><h3>B. Menyesuaikan Min/Max Suku Cadang Kritis di Gudang</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.B memeriksa menghilangkan penyebab utama tingginya <em>MTTR</em> akibat menunggu suku cadang khusus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghilangkan penyebab utama tingginya <em>MTTR</em> akibat menunggu suku cadang khusus.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tetapkan stok <em>min/max</em> untuk <em>mechanical seal</em>, <em>bearing</em>, <em>coupling insert</em>, dan <em>check valve kit</em>.</li>
  <li>Gunakan formula titik pesan ulang: <code>ROP = (rata-rata pemakaian × lead time) + safety stock</code>.</li>
  <li>Periksa kondisi penyimpanan <em>bearing</em> dan <em>seal</em> agar tetap kedap debu dan lembap.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Target kesiapan: <code>0</code> kejadian <em>stockout</em> untuk <code>5</code> komponen paling kritis sistem <em>cooling water</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung pemakaian aktual dan <em>lead time</em> pemasok. (2) Tambahkan <code>safety stock</code> minimum <code>1</code> set untuk <em>seal</em> khusus. (3) Lakukan <em>cycle count</em> bulanan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan <em>lead time</em> <em>seal</em> khusus <code>3 minggu</code> dan kebutuhan cadangan darurat <code>1</code> set, titik pesan ulang ditetapkan <code>2</code> set (<em>min=2, max=4</em>). Saat stok turun ke <code>2</code>, <em>PO</em> otomatis terbit. Latihan: Berapa penghematan <em>MTTR</em> bila waktu tunggu <code>30 jam</code> hilang sepenuhnya pada <code>1</code> kerusakan? Jawaban: <code>30 jam</code> lebih cepat pulih.</p>

<h4>Batas Cakupan</h4>
<p>Optimasi <em>min/max</em> suku cadang sistem <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.A dan menyiapkan dasar menuju Subbab 9.C. Merujuk Gulati (2013) Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpan suku cadang mahal tanpa pernah menyetel titik pesan ulang di sistem gudang.</p>

</details>

<details>
<summary><h3>C. Pelatihan Praktis Teknisi dan Operator Atas Tugas Baru</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.C memeriksa memastikan kru lapangan mengerti 'mengapa' tugas diubah, bukan sekadar menerima kertas <em>WO</em> baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan kru lapangan mengerti 'mengapa' tugas diubah, bukan sekadar menerima kertas <em>WO</em> baru.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sesi singkat <code>90 menit</code> di ruang pompa (bukan hanya presentasi kelas).</li>
  <li>Praktik langsung: pembacaan <em>checklist</em> numerik, prosedur <em>venting</em>, dan pengecekan <em>laser alignment</em>.</li>
  <li>Jelaskan hasil <em>FMEA</em> agar teknisi melihat hubungan langsung tugas mereka dengan penurunan <em>breakdown</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Target kesiapan: <code>100%</code> kru yang ditugaskan lulus uji praktik singkat sebelum <em>go-live</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bagi menjadi <code>2</code> gelombang agar pabrik tetap terawasi. (2) Dokumentasikan daftar hadir dan skor praktik. (3) Temani teknisi pada eksekusi perdana (<em>first-run coaching</em>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>12</code> mekanik dan operator inti, <code>12</code> lulus praktik <em>venting</em> dan <em>checklist</em> numerik pada hari pertama (<code>100%</code>). Dua teknisi muda mendapat pendampingan tambahan <em>laser alignment</em> selama <code>1</code> minggu. Latihan: Jika tiap gelombang terdiri dari <code>6</code> orang dan berlangsung <code>1,5 jam</code>, berapa total jam sesi pelatihan? Jawaban: <code>2 × 1,5 = 3 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Sosialisasi dan pelatihan lapangan menjelang <em>go-live</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.B dan menyiapkan dasar menuju Subbab 9.D. Merujuk ISO 55001 (2024) Klausul 7.2–7.3.</p>

<h4>Kesalahan umum</h4>
<p>Merilis jadwal <em>PM</em> baru pada hari Senin pagi tanpa pernah memberi tahu teknisi perubahan langkah kerjanya.</p>

</details>

<details>
<summary><h3>D. Menetapkan Ambang Eskalasi Alarm dan Pemicu Work Order</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.D memeriksa menghubungkan hasil inspeksi <em>PdM</em> dengan tindakan perbaikan sebelum kerusakan mencapai titik <em>F</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan hasil inspeksi <em>PdM</em> dengan tindakan perbaikan sebelum kerusakan mencapai titik <em>F</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Definisikan <code>3</code> zona kondisi: Hijau (normal), Kuning (waspada → rencanakan perbaikan), Merah (bahaya → hentikan/ganti segera).</li>
  <li>Contoh getaran pompa (<em>ISO 10816/20816</em> kelas terkait): <code>&lt; 2,8 mm/s</code> Hijau; <code>2,8–7,1 mm/s</code> Kuning; <code>&gt; 7,1 mm/s</code> Merah.</li>
  <li>Setiap temuan Kuning wajib melahirkan <em>notification</em> perbaikan terjadwal dalam <code>&lt;= 48 jam</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan operasional: data inspeksi tanpa ambang batas dan jalur eskalasi hanya menjadi arsip tak berguna.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Cantumkan batas angka langsung di formulir <em>CMMS</em>. (2) Tunjuk penerima otomatis <em>alert</em> Kuning/Merah. (3) Pantau waktu respons dari deteksi hingga eksekusi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada minggu ke-6, analis <em>PdM</em> mencatat getaran <em>P-101A</em> naik ke <code>5,2 mm/s</code> (zona Kuning). <em>Planner</em> segera menjadwalkan perbaikan <em>alignment</em> pada peralihan <em>standby</em> <code>4 hari</code> kemudian sebelum mencapai zona Merah (<code>&gt; 7,1 mm/s</code>). Latihan: Berapa selisih getaran dari batas bawah zona Merah? Jawaban: <code>7,1 - 5,2 = 1,9 mm/s</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penetapan zona peringatan kondisi dan eskalasi perbaikan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.C dan menyiapkan dasar menuju Subbab 9.E. Merujuk Gulati (2013) Bab 5 dan 9.</p>

<h4>Kesalahan umum</h4>
<p>Mencatat kenaikan getaran di laporan bulanan tanpa pernah membuat <em>work order</em> tindak lanjut.</p>

</details>

<details>
<summary><h3>E. Checklist Go-Live Pilot 90 Hari Pertama</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.E memeriksa memastikan seluruh komponen siap sebelum fase pemantauan lapangan dimulai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan seluruh komponen siap sebelum fase pemantauan lapangan dimulai.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><code>11</code> <em>Job Plan</em> aktif dan <code>4</code> <em>PM</em> lama nonaktif.</li>
  <li>Stok <em>seal</em> dan <em>bearing</em> kritis sudah tersedia di rak.</li>
  <li><code>100%</code> kru telah dilatih dan akses <em>checklist</em> digital berjalan normal.</li>
  <li>Jadwal rapat tinjauan mingguan <code>20 menit</code> telah ditetapkan untuk <code>12</code> minggu ke depan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Syarat <em>go-live</em>: seluruh <code>4</code> butir verifikasi bernilai <code>Ya</code> tanpa pengecualian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tinjau daftar cek bersama manajer pemeliharaan <code>3 hari</code> sebelum mulai. (2) Selesaikan celah kecil seketika. (3) Tandatangani tanggal resmi <em>Go-Live</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Satu hari sebelum <em>go-live</em>, tim memastikan stok <code>2</code> set <em>seal</em> sudah tiba, <code>11</code> <em>Job Plan</em> teruji, dan seluruh <em>kru</em> siap. Proyek resmi meluncur tepat waktu pada awal kuartal ke-2. Latihan: Berapa minggu total masa pemantauan awal <code>90 hari</code>? Jawaban: sekitar <code>12–13 minggu</code>.</p>

<h4>Batas Cakupan</h4>
<p>Gerbang kesiapan akhir sebelum peluncuran lapangan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.D dan menyiapkan dasar menuju Subbab 10.A. Merujuk ISO 55001 (2024) Klausul 8.1.</p>

<h4>Kesalahan umum</h4>
<p>Memaksakan <em>go-live</em> meski <em>checklist</em> digital belum berfungsi dan stok suku cadang masih kosong.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Eksekusi Lapangan 90 Hari Pertama</h2></summary>
<p><strong>Catatan:</strong> Bab 10 membedah eksekusi lapangan 90 hari pertama dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Ritme Pemantauan Mingguan Selama Fase Stabilisasi</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.A memeriksa menjaga disiplin pelaksanaan agar tim tidak kembali ke kebiasaan lama di bulan pertama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga disiplin pelaksanaan agar tim tidak kembali ke kebiasaan lama di bulan pertama.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Rapat singkat <code>20 menit</code> setiap Jumat: cek <em>PM/PdM compliance</em>, temuan Kuning/Merah, dan hambatan suku cadang.</li>
  <li>Audit visual langsung <em>tablet</em>/lembar cek untuk memastikan nilai numerik terisi lengkap.</li>
  <li>Catat setiap saran penyempurnaan <em>WI</em> dari teknisi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Target kepatuhan awal: <code>&gt;= 90%</code> jadwal <em>PM/PdM/FFI</em> selesai tepat waktu selama <code>90 hari</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tampilkan grafik batang mingguan di papan bengkel. (2) Selesaikan hambatan kecil di hari yang sama. (3) Beri apresiasi cepat pada tim yang konsisten.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam <code>12</code> minggu pertama, <code>132</code> dari <code>138</code> tugas terjadwal selesai tepat waktu (<code>95,7%</code>). Enam tugas terlambat hanya <code>1–2 hari</code> karena penyesuaian izin kerja. Latihan: Berapa persen selisih capaian di atas target <code>90%</code>? Jawaban: <code>95,7% - 90,0% = +5,7 poin persen</code>.</p>

<h4>Batas Cakupan</h4>
<p>Manajemen eksekusi mingguan selama fase awal <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.E dan menyiapkan dasar menuju Subbab 10.B. Merujuk Gulati (2013) Bab 4 dan 12.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan pemantauan selama <code>3 bulan</code> penuh lalu kaget saat menemukan jadwal tidak pernah dikerjakan.</p>

</details>

<details>
<summary><h3>B. Kasus Nyata 1: Deteksi Dini Kerusakan Bearing Sebelum Trip</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.B memeriksa mendokumentasikan bukti lapangan pertama nilai ekonomi dari tugas <em>PdM</em> hasil <em>RCM</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendokumentasikan bukti lapangan pertama nilai ekonomi dari tugas <em>PdM</em> hasil <em>RCM</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Minggu ke-5: analis <em>PdM</em> menemukan puncak frekuensi kerusakan <em>bearing</em> luar pada <em>P-101B</em>.</li>
  <li>Pompa dialihkan aman ke <em>P-101C</em> pada jam beban rendah tanpa menghentikan pabrik.</li>
  <li>Pembongkaran membuktikan awal <em>spalling</em> pada <em>race</em> luar <em>bearing</em>.</li>
  <li>Penggantian terencana hanya memakan waktu <code>5 jam</code> (<code>Rp9 juta</code>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Penghematan langsung: hindari kerusakan poros dan <em>trip</em> pabrik (<code>Rp180 juta</code>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Simpan bukti spektrum getaran + foto <em>bearing</em> rusak. (2) Buat poster <em>1 halaman</em> untuk papan komunikasi. (3) Jadikan studi kasus internal dalam rapat manajemen.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan biaya perbaikan terencana <code>Rp9 juta</code> vs estimasi kegagalan mendadak <code>Rp180 juta</code>, rasio manfaat <em>save</em> pertama ini adalah <code>180 / 9 = 20,0×</code>. Latihan: Berapa rupiah bersih kerugian yang berhasil dihindari? Jawaban: <code>180 - 9 = Rp171 juta</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dokumentasi <em>quick win</em> pertama berbasis <em>PdM</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.A dan menyiapkan dasar menuju Subbab 10.C. Merujuk SAE JA1011 (1999) Klausul 5.7.2 dan Gulati (2013) Bab 5.</p>

<h4>Kesalahan umum</h4>
<p>Melewatkan pencatatan <em>cost avoidance</em> saat perbaikan dilakukan lebih awal sehingga kontribusi tim tak terlihat.</p>

</details>

<details>
<summary><h3>C. Kasus Nyata 2: Menemukan Check Valve Macet Saat Uji FFI</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.C memeriksa membuktikan nilai kritis <em>failure-finding task</em> dalam mengungkap risiko tersembunyi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan nilai kritis <em>failure-finding task</em> dalam mengungkap risiko tersembunyi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Minggu ke-8: uji fungsi pergantian pompa menunjukkan <em>check valve</em> <em>P-101C</em> tidak menutup rapat.</li>
  <li>Terjadi aliran balik singkat yang segera terdeteksi operator dari indikator tekanan.</li>
  <li>Katup dibongkar saat jadwal ringan; ditemukan kerak keras menahan engsel.</li>
  <li>Pembersihan dan uji ulang mengembalikan fungsi penuh.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dampak yang dicegah: bila terjadi <em>trip</em> mendadak, putaran balik dapat mematahkan poros <em>impeller</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Catat temuan di <em>CMMS</em> sebagai <em>hidden failure discovered</em>. (2) Evaluasi apakah interval <em>FFI</em> perlu diperketat. (3) Periksa kondisi katup serupa di <em>P-101A/B</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>3</code> <em>check valve</em> yang diuji pada <code>90 hari</code> pertama, <code>1</code> ditemukan bermasalah (<code>33,3%</code>) tanpa memicu <em>trip</em>. Penemuan ini menaikkan keyakinan tim terhadap nilai pengujian rutin. Latihan: Jika katup tidak diuji hingga rusak parah, berapa persen peluang kegagalan tersembunyi saat dibutuhkan? Jawaban: berpotensi gagal <code>100%</code> pada pompa yang macet tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Validasi nilai pengujian <em>FFI</em> pada <em>hidden failure</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.B dan menyiapkan dasar menuju Subbab 10.D. Merujuk SAE JA1011 (1999) Klausul 5.7.5.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap uji <em>FFI</em> gagal bila menemukan alat bermasalah, padahal menemukan masalah lebih awal justru tanda keberhasilan.</p>

</details>

<details>
<summary><h3>D. Menyesuaikan Checklist dan Interval Berdasarkan Umpan Balik Lapangan</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.D memeriksa menunjukkan sifat <em>RCM</em> sebagai dokumen hidup yang terus disempurnakan dari pengalaman nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan sifat <em>RCM</em> sebagai dokumen hidup yang terus disempurnakan dari pengalaman nyata.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Ubah langkah <em>checklist</em> yang membingungkan berdasarkan catatan teknisi.</li>
  <li>Sesuaikan interval pembersihan <em>strainer</em> dari <code>1 bulan</code> ke <code>2 minggu</code> saat musim hujan karena sampah daun meningkat.</li>
  <li>Pastikan seluruh perubahan kecil tercatat dalam <em>log</em> revisi <em>Job Plan</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan perubahan: <em>RCM</em> bersifat adaptif; interval boleh berubah asalkan didukung bukti data lapangan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kumpulkan umpan balik pada akhir bulan ke-1 dan ke-3. (2) Verifikasi dampak perubahan terhadap beban kerja. (3) Perbarui dokumen di <em>CMMS</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Akibat lonjakan daun di <em>basin</em> saat musim hujan, beda tekanan <em>strainer</em> melewati <code>0,6 bar</code> dalam <code>16 hari</code>. Mengubah interval dari <code>30 hari</code> ke <code>14 hari</code> menghilangkan <code>100%</code> kejadian kavitasi musiman. Latihan: Berapa kali pembersihan per bulan pada musim hujan dengan interval baru? Jawaban: <code>2</code> kali/bulan.</p>

<h4>Batas Cakupan</h4>
<p>Kalibrasi adaptif interval tugas selama <code>90 hari</code> pertama.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.C dan menyiapkan dasar menuju Subbab 10.E. Merujuk ISO 55001 (2024) Klausul 10.1–10.3.</p>

<h4>Kesalahan umum</h4>
<p>Mempertahankan interval kaku sepanjang tahun meski kondisi beban atau musim berubah drastis.</p>

</details>

<details>
<summary><h3>E. Evaluasi Penutup 90 Hari Pertama Sebelum Pengukuran Penuh</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.E memeriksa merangkum pencapaian awal dan menyiapkan pengambilan data performa <code>6</code> hingga <code>12</code> bulan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum pencapaian awal dan menyiapkan pengambilan data performa <code>6</code> hingga <code>12</code> bulan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Unplanned breakdown</em> turun dari rata-rata <code>6</code> kejadian/kuartal menjadi hanya <code>1</code> kejadian (<code>-83,3%</code>).</li>
  <li>Terjadi <code>0</code> kejadian <em>rework seal</em> berkat kepatuhan prosedur <em>venting</em> dan <em>laser alignment</em>.</li>
  <li>Dua temuan dini berhasil ditangani aman tanpa menghentikan pabrik.</li>
  <li>Manajemen menyetujui kelanjutan pemantauan menuju bulan ke-6 dan persiapan <em>scaling</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Indikator kelayakan lanjut: <em>compliance</em> <code>&gt;= 90%</code>, <code>0</code> insiden K3, dan penurunan signifikan <em>breakdown</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Sajikan ringkasan <code>1</code> halaman beserta foto bukti. (2) Bandingkan dengan angka <em>Baseline Charter</em>. (3) Minta izin mulai perencanaan gelombang <em>scaling</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Rata-rata kejadian <em>breakdown</em> kuartalan turun dari <code>6</code> menjadi <code>1</code>. Persentase penurunannya adalah <code>(6 - 1) / 6 = 83,3%</code>. Latihan: Jika tren ini bertahan setahun penuh, perkirakan total kejadian kegagalan tahunan! Jawaban: <code>1 × 4 = 4</code> kejadian/tahun (turun dari <code>24</code>).</p>

<h4>Batas Cakupan</h4>
<p>Tinjauan hasil kuartal pertama pasca-<em>go-live</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.D dan menyiapkan dasar menuju Subbab 11.A. Merujuk ISO 55001 (2024) Klausul 9.1 dan Gulati (2013) Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Mengumumkan kesuksesan permanen hanya dari data <code>90 hari</code> tanpa melanjutkan disiplin pemantauan <code>12 bulan</code>.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Pengukuran Hasil: MTBF, MTTR, Downtime, dan Availability</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membedah pengukuran hasil: mtbf, mttr, downtime, dan availability dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Membandingkan MTBF Sebelum vs Sesudah RCM (Data 12 Bulan)</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.A memeriksa menyajikan bukti statistik <em>apples-to-apples</em> atas peningkatan keandalan sistem <em>cooling water</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan bukti statistik <em>apples-to-apples</em> atas peningkatan keandalan sistem <em>cooling water</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gunakan definisi kegagalan dan jam operasi yang sama persis dengan Bab 2.</li>
  <li>Bandingkan <code>24</code> kegagalan/tahun (<em>baseline</em>) dengan <code>5</code> kegagalan/tahun (<em>post-RCM</em> <code>12 bulan</code>).</li>
  <li>Tampilkan tren bulanan untuk membuktikan stabilitas, bukan keberuntungan sesaat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rasio peningkatan <em>MTBF</em>: $$\text{Rasio} = \frac{MTBF_{\text{baru}}}{MTBF_{\text{lama}}}$$ dengan $MTBF_{\text{lama}} &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tarik <code>12 bulan</code> data penuh <em>CMMS</em>. (2) Verifikasi <code>5</code> kegagalan tersisa bersama operasi. (3) Hitung <em>MTBF</em> baru dan rasio kenaikannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan <code>8.365 jam</code> operasi dan <code>5</code> kegagalan, <em>MTBF</em> baru menjadi <code>8.365 / 5 = 1.673,0 jam</code> (dibanding <em>baseline</em> <code>341,0 jam</code>). Rasio peningkatan adalah <code>1.673 / 341 = 4,91×</code> (jauh melampaui target <code>2,5×</code>). Latihan: Berapa jam tambahan waktu operasi rata-rata antar kegagalan? Jawaban: <code>1.673 - 341 = +1.332 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan objektif kenaikan <em>MTBF</em> pasca-<em>RCM</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.E dan menyiapkan dasar menuju Subbab 11.B. Merujuk Gulati (2013) Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Mengubah definisi kegagalan saat menghitung <em>post-RCM</em> agar grafik terlihat lebih bagus.</p>

</details>

<details>
<summary><h3>B. Evaluasi Penurunan MTTR dan Hilangnya Waktu Tunggu Spare Part</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.B memeriksa mengukur dampak perbaikan gudang dan kualitas <em>SOP</em> terhadap kecepatan pemulihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur dampak perbaikan gudang dan kualitas <em>SOP</em> terhadap kecepatan pemulihan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>MTTR</em> total turun dari <code>8,96 jam</code> menjadi <code>7,00 jam</code> karena suku cadang kritis selalu tersedia.</li>
  <li>Tidak ada lagi kasus menunggu <em>seal</em> khusus selama <code>30 jam</code>.</li>
  <li>Paket <em>WI</em> visual membantu mekanik junior menyelesaikan tugas dengan cepat dan presisi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Persentase penurunan <em>MTTR</em>: $$\Delta MTTR = \frac{MTTR_{\text{lama}} - MTTR_{\text{baru}}}{MTTR_{\text{lama}}} \times 100\%$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pisahkan waktu perbaikan aktif (<em>wrench time</em>) dan waktu tunggu barang. (2) Bandingkan rata-rata <code>baseline</code> vs <code>post-RCM</code>. (3) Cari peluang percepatan tambahan bila masih ada hambatan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Total <em>downtime</em> <code>5</code> kegagalan selama setahun adalah <code>35 jam</code>, sehingga <code>MTTR = 35 / 5 = 7,0 jam</code> (turun dari <code>8,96 jam</code>). Persentase penurunannya adalah <code>(8,96 - 7,0) / 8,96 = 21,9%</code>. Latihan: Berapa jam total <em>downtime</em> tahunan yang dihemat (<code>215</code> ke <code>35</code>)? Jawaban: <code>215 - 35 = 180 jam/tahun</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengukuran perbaikan kecepatan pemulihan (<em>MTTR</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.A dan menyiapkan dasar menuju Subbab 11.C. Merujuk Gulati (2013) Bab 10 dan 12.</p>

<h4>Kesalahan umum</h4>
<p>Menyembunyikan jam tunggu izin kerja atau suku cadang dari perhitungan <em>MTTR</em>.</p>

</details>

<details>
<summary><h3>C. Dampak pada Availability Sistem dan Pabrik Keseluruhan</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.C memeriksa menunjukkan bagaimana stabilnya sistem <em>cooling water</em> mengangkat kinerja produksi pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bagaimana stabilnya sistem <em>cooling water</em> mengangkat kinerja produksi pabrik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Operational Availability</em> sistem pompa naik dari <code>97,4%</code> menjadi <code>99,6%</code>.</li>
  <li>Henti kritis pabrik akibat pendingin turun dari <code>48 jam/tahun</code> menjadi <code>4 jam/tahun</code>.</li>
  <li>Ketersediaan pabrik keseluruhan meningkat nyata.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dengan $MTBF &gt; 0$: $$A_{\text{baru}} = \frac{1.673}{1.673 + 7,0} \times 100\% = 99,58\%$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung <em>availability</em> sistem <em>pilot</em> dan pabrik secara terpisah. (2) Catat faktor eksternal (mis. pemadaman PLN) di luar kendali <em>RCM</em>. (3) Laporkan keduanya secara jujur.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jam henti kritis akibat sistem pendingin turun dari <code>48 jam</code> menjadi <code>4 jam</code> (<code>-91,7%</code>). Pada margin <code>Rp18 juta/jam</code>, pemulihan <code>44 jam</code> produksi langsung menyumbang <code>44 × 18 = Rp792 juta/tahun</code>. Latihan: Hitung persentase penurunan henti kritis! Jawaban: <code>(48 - 4) / 48 = 91,7%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Translasi keandalan sistem ke <em>availability</em> produksi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.B dan menyiapkan dasar menuju Subbab 11.D. Merujuk ISO 55001 (2024) Klausul 9.1.</p>

<h4>Kesalahan umum</h4>
<p>Mengklaim seluruh kenaikan <em>availability</em> pabrik berasal dari <code>1</code> <em>pilot</em> tanpa memisahkan perbaikan lain.</p>

</details>

<details>
<summary><h3>D. Perubahan Rasio Kerja Reaktif vs Terencana</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.D memeriksa mengukur pergeseran nyata pola kerja bengkel dari pemadam kebakaran menjadi perencana tenang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur pergeseran nyata pola kerja bengkel dari pemadam kebakaran menjadi perencana tenang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Porsi kerja darurat (<em>reactive</em>) sistem <em>pilot</em> turun dari <code>60%</code> menjadi <code>18%</code>.</li>
  <li>Porsi kerja terencana (<em>PM + PdM + scheduled corrective</em>) naik dari <code>40%</code> menjadi <code>82%</code>.</li>
  <li>Jam lembur mekanik akhir pekan turun drastis.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Target kelas dunia (<em>Gulati</em>): rasio kerja terencana <code>&gt;= 80%</code>, reaktif <code>&lt;= 20%</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ekspor jam kerja <em>CMMS</em> per tipe <em>WO</em>. (2) Hitung proporsi terhadap total jam kerja. (3) Pantau konsistensi tiap kuartal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari total <code>1.000 jam-orang</code> pemeliharaan sistem <em>cooling water</em> setahun, kini <code>820 jam</code> bersifat terencana dan hanya <code>180 jam</code> darurat (dibanding <code>600 jam</code> darurat sebelumnya). Latihan: Berapa jam kerja darurat yang berhasil dialihkan menjadi kerja tenang? Jawaban: <code>600 - 180 = 420 jam-orang/tahun</code>.</p>

<h4>Batas Cakupan</h4>
<p>Evaluasi pergeseran proporsi kerja reaktif ke terencana.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.C dan menyiapkan dasar menuju Subbab 11.E. Merujuk Gulati (2013) Bab 1 dan 12.</p>

<h4>Kesalahan umum</h4>
<p>Mengubah label <em>WO</em> darurat menjadi 'terencana' di sistem untuk memoles rasio.</p>

</details>

<details>
<summary><h3>E. Validasi Silang Angka Bersama Keuangan dan Operasi</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.E memeriksa memastikan seluruh laporan hasil diakui oleh jajaran direksi tanpa keraguan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan seluruh laporan hasil diakui oleh jajaran direksi tanpa keraguan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Operasi memvalidasi penurunan jam henti produksi.</li>
  <li>Keuangan memvalidasi penghematan biaya langsung, lembur, dan suku cadang.</li>
  <li>Pemeliharaan menyajikan tren <em>MTBF/MTTR</em> dari <em>CMMS</em>.</li>
  <li>Laporan akhir bertanda tangan tiga kepala divisi menjadi tiket emas untuk <em>scaling</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan kredibilitas: penghematan yang diakui Keuangan selalu lebih kuat daripada klaim sepihak teknik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kirim draf angka dan sumber datanya <code>5 hari</code> sebelum tinjauan. (2) Jawab setiap pertanyaan verifikasi secara terbuka. (3) Lampirkan bukti foto dan grafik tren.</p>

<h4>Contoh &amp; latihan</h4>
<p>Setelah rekonsiliasi buku besar, Keuangan mengesahkan penurunan biaya perbaikan langsung sistem <em>cooling water</em> sebesar <code>Rp245 juta/tahun</code> dan pemulihan produksi <code>Rp792 juta/tahun</code> (total manfaat <code>Rp1,037 miliar/tahun</code>). Latihan: Berapa rasio pemulihan produksi dibanding penghematan biaya langsung? Jawaban: <code>792 / 245 = 3,23×</code>.</p>

<h4>Batas Cakupan</h4>
<p>Audit dan pengesahan laporan hasil <em>pilot</em> lintas fungsi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.D dan menyiapkan dasar menuju Subbab 12.A. Merujuk ISO 55001 (2024) Klausul 9.3.</p>

<h4>Kesalahan umum</h4>
<p>Mempresentasikan angka penghematan perkiraan sendiri yang berbeda dari catatan bagian Keuangan.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Analisis Biaya, ROI, dan Bisnis Kasus Scaling</h2></summary>
<p><strong>Catatan:</strong> Bab 12 membedah analisis biaya, roi, dan bisnis kasus scaling dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Menghitung Seluruh Biaya Proyek Pilot RCM (Total Cost)</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.A memeriksa menyertakan biaya nyata maupun biaya waktu internal agar perhitungan <em>ROI</em> jujur dan realistis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyertakan biaya nyata maupun biaya waktu internal agar perhitungan <em>ROI</em> jujur dan realistis.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Biaya waktu tim (<code>144 jam-orang</code> analisis + pelatihan + rapat).</li>
  <li>Biaya <em>redesign</em> dan perbaikan awal (<code>Rp38 juta</code>).</li>
  <li>Biaya alat <em>PdM</em> atau <em>alignment</em> (alokasi porsi <em>pilot</em> <code>Rp42 juta</code>).</li>
  <li>Tambahan modal stok <em>min/max</em> suku cadang (<code>Rp55 juta</code>, berupa aset persediaan).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Total biaya beban proyek (<em>non-inventory</em>): $$C_{\text{proyek}} = C_{\text{waktu}} + C_{\text{redesign}} + C_{\text{alat}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pisahkan beban (<em>OpEx</em>) dari persediaan modal kerja (<em>inventory</em>). (2) Hitung biaya jam internal menggunakan tarif penuh (<em>loaded rate</em>). (3) Catat seluruh bukti kuitansi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika tarif waktu internal <code>Rp250 ribu/jam</code> (<code>144 + 36 = 180 jam</code> total = <code>Rp45 juta</code>), ditambah <code>redesign Rp38 juta</code> dan alokasi alat <code>Rp42 juta</code>, total biaya proyek murni adalah <code>Rp125 juta</code>. Latihan: Jika ditambah persediaan suku cadang <code>Rp55 juta</code>, berapa total kas keluar awal? Jawaban: <code>125 + 55 = Rp180 juta</code>.</p>

<h4>Batas Cakupan</h4>
<p>Rincian lengkap biaya pelaksanaan proyek <em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.E dan menyiapkan dasar menuju Subbab 12.B. Merujuk ISO 55001 (2024) Klausul 4.5 dan Gulati (2013) Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan biaya jam kerja tim internal dan biaya <em>redesign</em> agar <em>ROI</em> terlihat mengesankan.</p>

</details>

<details>
<summary><h3>B. Menghitung ROI dan Payback Period Tahun Pertama</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.B memeriksa menyajikan ukuran kelayakan finansial yang paling mudah dipahami manajemen puncak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan ukuran kelayakan finansial yang paling mudah dipahami manajemen puncak.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Manfaat total tahunan yang divalidasi: <code>Rp1.037 juta</code> (<code>Rp245 juta</code> biaya langsung + <code>Rp792 juta</code> margin produksi).</li>
  <li>Biaya proyek murni: <code>Rp125 juta</code>.</li>
  <li>Hitung manfaat bersih (<em>net benefit</em>) dan <em>ROI</em> tahun pertama.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dengan $C_{\text{proyek}} &gt; 0$: $$ROI = \frac{B - C_{\text{proyek}}}{C_{\text{proyek}}} \times 100\%, \quad \text{Payback} = \frac{C_{\text{proyek}}}{B / 12}\text{ bulan}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan manfaat konservatif (termasuk versi hanya biaya langsung bila direksi sangat hati-hati). (2) Sajikan <em>ROI</em> total dan <em>payback period</em> dalam bulan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Versi penuh: <code>ROI = (1.037 - 125) / 125 = 729,6%</code>, <em>payback</em> <code>1,45 bulan</code>. Versi konservatif (hanya biaya langsung <code>Rp245 juta</code>): <code>ROI = (245 - 125) / 125 = 96,0%</code>, <em>payback</em> <code>6,12 bulan</code>. Latihan: Mengapa proyek tetap sangat layak meski hanya menghitung biaya langsung? Jawaban: karena balik modal dalam <code>~6 bulan</code> (<code>ROI 96%</code>).</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan <em>ROI</em> dan masa balik modal versi penuh maupun konservatif.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.A dan menyiapkan dasar menuju Subbab 12.C. Merujuk ISO 55001 (2024) Klausul 4.5.</p>

<h4>Kesalahan umum</h4>
<p>Menyajikan satu angka <em>ROI</em> bombastis tanpa menyertakan uji konservatif tanpa kehilangan produksi.</p>

</details>

<details>
<summary><h3>C. Mengukur Biaya Pemeliharaan per Unit Produksi</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.C memeriksa menghilangkan bias naik-turunnya volume produksi saat membandingkan anggaran tahunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghilangkan bias naik-turunnya volume produksi saat membandingkan anggaran tahunan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Biaya langsung sistem pendingin per <code>1.000 ton</code> produk turun seiring hilangnya lembur dan <em>seal</em> darurat.</li>
  <li>Biaya tetap <em>PdM</em> terbagi merata sepanjang kapasitas tinggi.</li>
  <li>Indikator ini disukai manajemen pabrik manufaktur dan proses.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dengan volume produksi $Q &gt; 0$: $$c_{\text{unit}} = \frac{C_{\text{langsung}}}{Q}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil data volume produksi tahunan aktual. (2) Bagi biaya langsung dengan volume tersebut. (3) Bandingkan tahun <em>baseline</em> vs <em>post-RCM</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Volume produksi pabrik <code>100.000 ton/tahun</code>. Biaya langsung sistem <em>cooling water</em> turun dari <code>Rp410 juta</code> menjadi <code>Rp165 juta/tahun</code>. Biaya per ton turun dari <code>Rp4.100/ton</code> menjadi <code>Rp1.650/ton</code> (<code>-59,8%</code>). Latihan: Berapa penghematan per <code>1.000 ton</code> produk? Jawaban: <code>Rp2,45 juta / 1.000 ton</code>.</p>

<h4>Batas Cakupan</h4>
<p>Normalisasi biaya pemeliharaan terhadap volume produksi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.B dan menyiapkan dasar menuju Subbab 12.D. Merujuk Gulati (2013) Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Menilai anggaran pemeliharaan gagal hanya karena total rupiah naik saat pabrik berproduksi <code>20%</code> lebih banyak.</p>

</details>

<details>
<summary><h3>D. Menyiapkan Proposal Bisnis untuk Ekspansi Plant-Wide</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.D memeriksa mengemas keberhasilan <em>pilot</em> menjadi dokumen permintaan anggaran gelombang berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengemas keberhasilan <em>pilot</em> menjadi dokumen permintaan anggaran gelombang berikutnya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bandingkan investasi <code>10</code> sistem kritis berikutnya terhadap estimasi potensi pemulihan <em>downtime</em>.</li>
  <li>Cantumkan jadwal bertahap (<code>Gelombang 2: 3 sistem; Gelombang 3: 3 sistem; Gelombang 4: 3 sistem</code>).</li>
  <li>Sertakan risiko bila tidak dilakukan (<em>do-nothing scenario</em>).</li>
  <li>Lampiran: <em>Baseline Charter</em> dan tanda tangan validasi <code>3</code> kepala divisi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan persetujuan: selalu tawarkan pendanaan bertahap (<em>stage-gate</em>) agar risiko anggaran rendah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ringkas dalam <code>3</code> slide eksekutif. (2) Ajukan persetujuan anggaran <code>Gelombang 2</code> terlebih dahulu. (3) Janjikan evaluasi ulang sebelum masuk <code>Gelombang 3</code>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Estimasi biaya <code>Gelombang 2</code> (<code>3</code> sistem berikutnya: kompresor, konveyor, <em>chiller</em>) adalah <code>Rp320 juta</code> dengan proyeksi penghematan konservatif <code>Rp640 juta/tahun</code> (<code>payback 6 bulan</code>). Latihan: Berapa total penghematan gabungan jika <em>pilot</em> biaya langsung (<code>Rp245 juta</code>) ditambah <code>Gelombang 2</code>? Jawaban: <code>245 + 640 = Rp885 juta/tahun</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penyusunan <em>business case</em> bertahap untuk <em>scaling</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.C dan menyiapkan dasar menuju Subbab 12.E. Merujuk ISO 55001 (2024) Klausul 4.5 dan 6.2.</p>

<h4>Kesalahan umum</h4>
<p>Meminta anggaran raksasa untuk seluruh <code>48</code> sistem sekaligus pada satu proposal tanpa bukti bertahap.</p>

</details>

<details>
<summary><h3>E. Mengelola Ekspektasi Jangka Panjang dan Diminishing Returns</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.E memeriksa menjelaskan secara jujur bahwa penghematan sistem ke-10 tidak akan sebesar <em>bad actor</em> nomor 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan secara jujur bahwa penghematan sistem ke-10 tidak akan sebesar <em>bad actor</em> nomor 1.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sistem <code>1–5</code> (teratas di <em>Pareto</em>) biasanya menghasilkan <code>60–70%</code> total manfaat program.</li>
  <li>Untuk aset berisiko rendah (<em>bottom 50%</em>), cukup gunakan <em>RCM streamline</em> atau <em>PM</em> standar pabrikan.</li>
  <li>Hindari membuang ratusan jam rapat untuk sistem yang jarang gagal dan murah diperbaiki.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip proporsionalitas: gunakan <em>Full RCM</em> hanya untuk aset kritis; gunakan <em>Simplified PM</em> untuk sisanya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bagi <code>48</code> sistem pabrik menjadi <code>Tier 1</code> (kritis: <code>10</code>), <code>Tier 2</code> (menengah: <code>18</code>), dan <code>Tier 3</code> (standar: <code>20</code>). (2) Terapkan kedalaman analisis sesuai <em>Tier</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <code>5</code> sistem teratas memberi penghematan <code>Rp1,4 miliar/tahun</code>, <code>5</code> sistem berikutnya <code>Rp0,6 miliar/tahun</code>, dan <code>38</code> sistem sisanya hanya <code>Rp0,3 miliar/tahun</code>, maka <code>10</code> sistem pertama sudah menyumbang <code>2,0 / 2,3 = 87,0%</code> nilai ekonomi. Latihan: Berapa rasio penghematan rata-rata per sistem di kelompok atas (<code>5</code> pertama) dibanding kelompok <code>38</code> terbawah? Jawaban: <code>(1.400/5) / (300/38) = 280 / 7,89 ≈ 35,5×</code>.</p>

<h4>Batas Cakupan</h4>
<p>Strategi prioritisasi bertingkat untuk mencegah pemborosan analisis.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.D dan menyiapkan dasar menuju Subbab 13.A. Merujuk Gulati (2013) Bab 2 dan ISO 55001 (2024) Klausul 6.1.</p>

<h4>Kesalahan umum</h4>
<p>Memaksakan <em>Full RCM</em> lengkap <code>24 jam</code> rapat untuk kipas angin ruang istirahat.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Audit Efektivitas Tugas dan Kalibrasi Living RCM</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membedah audit efektivitas tugas dan kalibrasi living rcm dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Mengevaluasi Mengapa 5 Kegagalan Masih Terjadi</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.A memeriksa membedah sisa kegagalan pasca-<em>RCM</em> untuk menutup celah yang belum tertangkap pada analisis awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedah sisa kegagalan pasca-<em>RCM</em> untuk menutup celah yang belum tertangkap pada analisis awal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tinjau <code>5</code> kegagalan tahun pertama: <code>2</code> berasal dari <em>failure mode</em> baru yang belum ada di <em>FMEA</em> (mis. retak flens akibat getaran pipa samping).</li>
  <li><code>2</code> berasal dari keterlambatan pelaksanaan inspeksi karena pergantian personel.</li>
  <li><code>1</code> murni anomali cacat material dari pabrikan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan <em>Living RCM</em>: setiap kegagalan baru yang berdampak operasional wajib memicu pembaruan lembar <em>FMEA</em> dalam <code>&lt;= 30 hari</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jalankan <em>RCA</em> ringkas pada tiap kegagalan tersisa. (2) Tambahkan <em>FM</em> baru bila belum tercatat. (3) Sesuaikan <em>Job Plan</em> dan pelatihan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebanyak <code>2</code> dari <code>5</code> kegagalan (<code>40%</code>) mengungkap <em>failure mode</em> baru berupa resonansi pipa penopang. Penambahan <code>1</code> penyangga pipa (<code>Rp12 juta</code>) menghilangkan sumber getaran tersebut. Latihan: Jika <code>2</code> kegagalan tersebut hilang di tahun kedua, perkirakan jumlah kegagalan tahunan baru! Jawaban: <code>5 - 2 = 3</code> kegagalan/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Investigasi sisa kegagalan sebagai bahan perbaikan berkelanjutan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.E dan menyiapkan dasar menuju Subbab 13.B. Merujuk ISO 55001 (2024) Klausul 10.2 dan SAE JA1011 (1999).</p>

<h4>Kesalahan umum</h4>
<p>Menyimpan dokumen <em>RCM</em> sebagai arsip mati yang tidak pernah diperbarui saat kegagalan baru muncul.</p>

</details>

<details>
<summary><h3>B. Menilai Kelayakan Interval Melalui Uji Data Aktual (PM Optimization)</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.B memeriksa menguji apakah interval <em>PM/PdM/FFI</em> saat ini terlalu sering (boros) atau terlalu jarang (berisiko).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji apakah interval <em>PM/PdM/FFI</em> saat ini terlalu sering (boros) atau terlalu jarang (berisiko).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tinjau <code>12</code> bulan riwayat <em>checklist</em>: bila suatu titik cek selalu hijau <code>100%</code> tanpa tren aus, pertimbangkan perpanjangan bertahap.</li>
  <li>Bila komponen sering masuk zona Kuning sebelum jadwal, perpendek interval.</li>
  <li>Uji batas <em>FFI</em>: jika uji <em>check valve</em> selalu menemukan kerak tiap <code>3 bulan</code>, percepat pembersihan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan keamanan perubahan interval: perpanjangan maksimal <code>25–30%</code> per siklus untuk fungsi kritis.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Rekam persentase temuan positif per <em>Job Plan</em> (<em>hit rate</em>). (2) Identifikasi tugas yang terlalu jarang/sering. (3) Dokumentasikan alasan rekayasa tiap perubahan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Uji <em>PSL-101</em> selalu lulus sempurna <code>100%</code> tanpa penyimpangan selama <code>4</code> siklus. Sementara pembersihan <em>strainer</em> menemukan kerak <code>75%</code> dari waktu kunjungan. Fokus jam kerja digeser untuk memperkuat pengawasan <em>strainer</em>. Latihan: Berapa kali pembersihan menemukan kerak dari <code>12</code> kunjungan setahun (<code>75%</code>)? Jawaban: <code>0,75 × 12 = 9</code> kali.</p>

<h4>Batas Cakupan</h4>
<p>Evaluasi dan penyesuaian interval <em>Job Plan</em> berbasis data nyata.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.A dan menyiapkan dasar menuju Subbab 13.C. Merujuk ISO 55001 (2024) Klausul 9.1 dan Gulati (2013) Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Memotong separuh seluruh jadwal <em>PM</em> semata-mata demi menghemat anggaran tanpa memeriksa data kondisi.</p>

</details>

<details>
<summary><h3>C. Mengukur Kualitas Eksekusi Checklist di Lapangan</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.C memeriksa memastikan <em>compliance</em> tinggi di <em>CMMS</em> benar-benar mencerminkan inspeksi fisik yang jujur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan <em>compliance</em> tinggi di <em>CMMS</em> benar-benar mencerminkan inspeksi fisik yang jujur.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Lakukan audit acak lapangan <code>1×/bulan</code> pada <code>3</code> <em>WO</em> pompa.</li>
  <li>Cocokkan angka getaran dan suhu di <em>CMMS</em> dengan pengukuran ulang langsung.</li>
  <li>Periksa tanda tangan teknisi dan catatan foto bila ditemukan zona Kuning.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Target akurasi lapangan: <code>&gt;= 95%</code> sampel <em>WO</em> sesuai dengan kondisi fisik aktual.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tarik <code>3</code> <em>WO</em> yang baru ditutup <code>&lt; 7 hari</code>. (2) Periksa titik ukur bersama teknisi. (3) Latih ulang segera bila ditemukan pola centang otomatis.</p>

<h4>Contoh &amp; latihan</h4>
<p>Audit bulan ke-9 memeriksa <code>20</code> <em>WO</em> akumulasi dan menemukan <code>19</code> sesuai penuh (<code>95,0%</code>). Satu <em>WO</em> memiliki satuan suhu tertulis <code>F</code> padahal nilai <code>°C</code>. Koreksi satuan dilakukan di <em>template CMMS</em>. Latihan: Berapa <em>WO</em> yang perlu sesuai dari <code>40</code> sampel agar mencapai <code>95%</code>? Jawaban: <code>0,95 × 40 = 38</code> <em>WO</em>.</p>

<h4>Batas Cakupan</h4>
<p>Verifikasi mutu pengisian dan keakuratan <em>checklist</em> lapangan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.B dan menyiapkan dasar menuju Subbab 13.D. Merujuk ISO 55001 (2024) Klausul 9.2.</p>

<h4>Kesalahan umum</h4>
<p>Hanya memantau grafik <em>PM compliance</em> hijau <code>98%</code> dari ruang kantor tanpa pernah turun ke lapangan.</p>

</details>

<details>
<summary><h3>D. Menghitung Beban Kerja Tahunan Bersih Pasca-Kalibrasi</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.D memeriksa memastikan optimasi <em>Living RCM</em> menjaga beban kerja tim tetap seimbang dan berkelanjutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan optimasi <em>Living RCM</em> menjaga beban kerja tim tetap seimbang dan berkelanjutan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Evaluasi total jam <em>PM + PdM + FFI</em> vs jam <em>reactive</em>.</li>
  <li>Periksa apakah <code>1</code> analis <em>PdM</em> masih memiliki kapasitas ruang untuk gelombang <code>scaling</code> berikutnya.</li>
  <li>Tentukan kapan perlu menambah alat atau melatih analis kedua.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rasio utilisasi <em>PdM</em> aman: <code>&lt;= 80%</code> jam kerja tersedia agar tersisa <code>20%</code> untuk analisis mendalam dan <em>re-check</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jumlahkan jam rute semua <em>Job Plan</em> aktif. (2) Tambahkan beban <code>2</code> sistem gelombang berikutnya. (3) Rencanakan pelatihan silang lebih awal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat ini kapasitas <em>PdM</em> terpakai <code>18 jam/minggu</code> dari <code>32 jam</code> efektif (<code>56,3%</code>), menyisakan ruang <code>14 jam/minggu</code> untuk menyerap aset <em>Gelombang 2</em>. Latihan: Berapa persen ruang tersisa sebelum mencapai batas aman <code>80%</code> (<code>25,6 jam</code>)? Jawaban: <code>25,6 - 18 = 7,6 jam/minggu</code> (<code>23,8%</code> dari <code>32 jam</code>).</p>

<h4>Batas Cakupan</h4>
<p>Perencanaan kapasitas tim <em>PdM</em> dan mekanik menjelang ekspansi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.C dan menyiapkan dasar menuju Subbab 13.E. Merujuk Gulati (2013) Bab 4 dan 12.</p>

<h4>Kesalahan umum</h4>
<p>Memasukkan sistem baru ke <em>PdM</em> terus-menerus hingga satu analis kewalahan dan mutu analisis jatuh.</p>

</details>

<details>
<summary><h3>E. Menyimpan Dokumen Living RCM yang Mudah Dicari</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.E memeriksa menjaga agar seluruh keputusan teknis, perubahan interval, dan bukti foto tetap utuh saat tim berganti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga agar seluruh keputusan teknis, perubahan interval, dan bukti foto tetap utuh saat tim berganti.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Arsipkan <em>worksheet</em> <em>RCM</em> final, <em>Baseline Charter</em>, dan riwayat revisi di satu folder <em>EDMS</em>.</li>
  <li>Tautkan kode <em>Job Plan</em> di <em>CMMS</em> langsung ke nomor referensi <em>failure mode</em> di <em>worksheet</em>.</li>
  <li>Simpan <em>case study save</em> (<em>bearing</em> dan <em>check valve</em>) untuk orientasi teknisi baru.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kemudahan telusur: setiap tugas <em>PM</em> di <em>CMMS</em> harus menjawab 'untuk mencegah <em>FM</em> mana tugas ini ada?'.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Buat indeks versi tunggal (<code>R01</code>, <code>R02</code>). (2) Tinjau tautan setahun sekali. (3) Wajibkan serah terima tertulis saat <em>reliability engineer</em> mutasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan tautan kode <em>FM</em>, ketika manajer baru bertanya mengapa <em>PSL-101</em> diuji tiap <code>6 bulan</code>, <em>planner</em> dapat menunjukkan baris <code>FM-074</code> dan bukti perhitungan <em>FFI</em> dalam <code>&lt; 1 menit</code>. Latihan: Apa risiko bila tautan <em>CMMS–RCM</em> ini tidak disimpan? Jawaban: tugas penting rawan dihapus keliru di masa depan karena alasannya terlupakan.</p>

<h4>Batas Cakupan</h4>
<p>Pengelolaan arsip dan keterlacakan keputusan <em>Living RCM</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.D dan menyiapkan dasar menuju Subbab 14.A. Merujuk ISO 55001 (2024) Klausul 7.5 dan 7.7.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpan satu-satunya file <em>RCM</em> di laptop pribadi fasilitator tanpa cadangan di server perusahaan.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Lessons Learned dari Pilot Pompa Cooling Water</h2></summary>
<p><strong>Catatan:</strong> Bab 14 membedah lessons learned dari pilot pompa cooling water dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Lima Hal yang Berjalan Sangat Baik Selama Pilot</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.A memeriksa merekam faktor keberhasilan kunci agar dapat ditiru langsung pada sistem pabrik berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merekam faktor keberhasilan kunci agar dapat ditiru langsung pada sistem pabrik berikutnya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pemilihan <em>pilot</em> berbasis <em>Pareto</em> memberi dampak finansial cepat dan nyata.</li>
  <li>Keterlibatan operator senior dari sesi pertama menangkap risiko <em>dry running</em> dan <em>PSL-101</em>.</li>
  <li>Pembersihan data <em>CMMS</em> dan <em>min/max</em> gudang langsung memangkas <em>MTTR</em>.</li>
  <li>Penghapusan <em>PM</em> lama yang tak perlu menjaga dukungan mekanik.</li>
  <li>Validasi angka bersama Keuangan membungkam keraguan manajemen.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Standar replikasi: jadikan <code>5</code> faktor ini daftar periksa wajib sebelum meluncurkan setiap gelombang <em>scaling</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Diskusikan dalam lokakarya <code>90 menit</code> bersama tim <em>pilot</em>. (2) Dokumentasikan dalam kartu <em>lessons learned</em> <code>1</code> halaman. (3) Bagikan ke pemimpin <em>Gelombang 2</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>5</code> faktor tersebut, validasi lintas fungsi (Operasi–Pemeliharaan–Keuangan) mempercepat persetujuan anggaran <em>Gelombang 2</em> dari biasanya <code>8 minggu</code> menjadi <code>2 minggu</code>. Latihan: Hitung persentase percepatan waktu persetujuan! Jawaban: <code>(8 - 2) / 8 = 75,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Identifikasi faktor sukses untuk replikasi proyek.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.E dan menyiapkan dasar menuju Subbab 14.B. Merujuk ISO 55001 (2024) Klausul 7.7.</p>

<h4>Kesalahan umum</h4>
<p>Langsung berpindah ke proyek baru tanpa meluangkan <code>90 menit</code> mencatat apa yang membuat <em>pilot</em> berhasil.</p>

</details>

<details>
<summary><h3>B. Tiga Hambatan Terbesar dan Cara Tim Mengatasinya</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.B memeriksa menceritakan kendala nyata di lapangan secara jujur agar tim berikutnya tidak mengulangi kesalahan sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menceritakan kendala nyata di lapangan secara jujur agar tim berikutnya tidak mengulangi kesalahan sama.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Hambatan 1: operator sering ditarik keluar rapat → diatasi dengan jadwal <em>backup</em> resmi.</li>
  <li>Hambatan 2: teknisi sempat mencurigai <em>RCM</em> sebagai pengawasan ketat → diatasi dengan melibatkan mereka mendesain <em>WI</em>.</li>
  <li>Hambatan 3: <em>lead time</em> pengiriman <em>seal</em> sempat molor → diatasi dengan <em>ROP</em> dan <em>safety stock</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Nilai kejujuran: dokumentasi hambatan nyata lebih berguna daripada laporan serba sempurna.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tulis <code>Masalah -&gt; Dampak -&gt; Solusi -&gt; Aturan Pencegahan</code>. (2) Masukkan ke <em>SOP</em> proyek internal. (3) Briefing tim baru di hari pertama <em>kick-off</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Keterlambatan pengadaan <em>seal</em> sempat memundurkan uji <em>go-live</em> <code>10 hari</code>, tetapi aturan baru pemesanan awal di <em>Gelombang 2</em> memotong keterlambatan pengadaan menjadi <code>0 hari</code>. Latihan: Berapa hari waktu tunggu yang berhasil diselamatkan? Jawaban: <code>10 hari</code>.</p>

<h4>Batas Cakupan</h4>
<p>Refleksi hambatan operasional dan mitigasi praktis.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.A dan menyiapkan dasar menuju Subbab 14.C. Merujuk ISO 55001 (2024) Klausul 10.1.</p>

<h4>Kesalahan umum</h4>
<p>Menyembunyikan kendala jadwal <em>pilot</em> sehingga tim gelombang berikutnya terjebak masalah yang sama.</p>

</details>

<details>
<summary><h3>C. Mengenali Batas Teknis RCM (Kapan Harus Menggunakan Metode Lain)</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.C memeriksa menjelaskan kapan masalah pabrik membutuhkan <em>RCA</em>, desain ulang mekanik, atau evaluasi kimia, bukan <em>RCM</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kapan masalah pabrik membutuhkan <em>RCA</em>, desain ulang mekanik, atau evaluasi kimia, bukan <em>RCM</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>RCM</em> bukan alat untuk memperbaiki desain pabrik yang sejak awal cacat berat tanpa <em>redesign</em>.</li>
  <li>Masalah kualitas air atau korosi kimia ekstrem butuh insinyur proses/kimia (<em>RBI/IOW</em>).</li>
  <li>Kegagalan tunggal katastropik tanpa pola berulang perlu <em>RCA</em> mendalam terlebih dahulu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kesesuaian alat: gunakan <em>RCM</em> untuk strategi tugas pemeliharaan; padukan dengan <em>RBI</em> untuk peralatan statis.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Petakan setiap isu ke alat terbaik (<em>RCM</em> untuk berputar/listrik, <em>RBI</em> untuk bejana/pipa, <em>RCA</em> untuk insiden besar). (2) Hindari memaksa satu alat untuk semua masalah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat muncul kerak keras berulang di <em>check valve</em>, <em>RCM</em> menentukan jadwal <em>FFI</em>, tetapi solusi permanen penurunan kerak tetap berasal dari penyesuaian dosis kimia <em>cooling tower</em> oleh tim proses. Latihan: Mengapa kedua disiplin harus bekerja sama? Jawaban: <em>RCM</em> mendeteksi gejala, tim kimia menghilangkan sumber keraknya.</p>

<h4>Batas Cakupan</h4>
<p>Pemisahan peran <em>RCM</em> terhadap <em>RBI</em>, <em>RCA</em>, dan teknik proses.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.B dan menyiapkan dasar menuju Subbab 14.D. Merujuk SAE JA1011 (1999) dan ISO 55001 (2024) Klausul 6.1.</p>

<h4>Kesalahan umum</h4>
<p>Mengharapkan lembar kerja <em>RCM</em> otomatis memperbaiki air pendingin yang terlalu kotor.</p>

</details>

<details>
<summary><h3>D. Menyempurnakan Template FMEA dan Fasilitasi untuk Gelombang 2</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.D memeriksa mempercepat durasi analisis dari <code>4 minggu</code> menjadi <code>2,5–3 minggu</code> berkat <em>template</em> yang lebih matang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mempercepat durasi analisis dari <code>4 minggu</code> menjadi <code>2,5–3 minggu</code> berkat <em>template</em> yang lebih matang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Siapkan pustaka <em>failure mode</em> standar (<em>generic FM library</em>) untuk motor listrik, pompa, <em>bearing</em>, dan katup.</li>
  <li>Gunakan kode warna otomatis untuk <code>Hidden</code> dan <code>S/E</code> di <em>spreadsheet</em>.</li>
  <li>Kurangi sesi perkenalan teori karena istilah sudah familiar di kalangan kru.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Efisiensi kurva belajar: proyek kedua dan ketiga biasanya <code>25–35%</code> lebih cepat daripada <em>pilot</em> pertama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Perbaiki rumus dan <em>dropdown</em> pada <em>template</em>. (2) Bekukan <em>FM library</em> versi <code>1.0</code>. (3) Latih fasilitator internal kedua melalui <em>co-facilitation</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Durasi fasilitasi turun dari <code>24 jam</code> (<code>8 sesi</code>) pada <em>pilot</em> menjadi <code>18 jam</code> (<code>6 sesi</code>) pada unit berikutnya tanpa menurunkan ketelitian. Persentase penghematan waktunya adalah <code>(24 - 18) / 24 = 25,0%</code>. Latihan: Jika ada <code>3</code> sistem pada <em>Gelombang 2</em>, berapa total jam rapat fasilitasi yang dihemat? Jawaban: <code>3 × 6 = 18 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Peningkatan efisiensi alat dan <em>template</em> analisis pasca-<em>pilot</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.C dan menyiapkan dasar menuju Subbab 14.E. Merujuk Gulati (2013) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Memulai analisis sistem kedua dari lembar kosong tanpa memanfaatkan pustaka <em>FM</em> yang sudah dibangun.</p>

</details>

<details>
<summary><h3>E. Komunikasi Hasil Pilot ke Seluruh Lantai Pabrik</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.E memeriksa membangun rasa bangga dan dukungan sosial dari departemen lain sebelum <em>scaling</em> dimulai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun rasa bangga dan dukungan sosial dari departemen lain sebelum <em>scaling</em> dimulai.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tampilkan poster perbandingan <code>Sebelum vs Sesudah</code> (<em>breakdown</em> <code>-83%</code>, <em>MTBF 4,9×</em>) di kantin dan ruang rapat.</li>
  <li>Ajak teknisi dan operator <em>pilot</em> menceritakan pengalaman mereka langsung (bukan hanya manajer).</li>
  <li>Undangan terbuka bagi kepala unit lain untuk melihat <em>dashboard</em> dan <em>checklist</em> baru.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dampak budaya: cerita sukses dari rekan sebaya (<code>peer-to-peer</code>) jauh lebih meyakinkan daripada instruksi dari atas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Buat materi <code>1</code> halaman berbahasa sederhana. (2) Presentasikan <code>10 menit</code> pada rapat bulanan pabrik. (3) Buka sesi tanya jawab santai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Setelah presentasi hasil <em>cooling water</em>, <code>2</code> kepala unit lain justru mengajukan diri sendiri menjadi peserta <em>Gelombang 2</em> dan <em>3</em>, menggantikan penolakan awal saat <em>kick-off</em> <code>6 bulan</code> lalu. Latihan: Mengapa sukarela unit lain sangat menguntungkan? Jawaban: karena resistansi perubahan turun drastis sejak hari pertama.</p>

<h4>Batas Cakupan</h4>
<p>Penyebaran cerita sukses internal untuk memuluskan ekspansi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.D dan menyiapkan dasar menuju Subbab 15.A. Merujuk ISO 55001 (2024) Klausul 7.4.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpan laporan hasil sukses <em>pilot</em> hanya di ruang rapat direksi sehingga kru lain tidak tahu manfaatnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Rencana Scaling Plant-Wide Berbasis Gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membedah rencana scaling plant-wide berbasis gelombang dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Segmentasi 48 Sistem Pabrik ke Tier 1, 2, dan 3</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.A memeriksa menentukan urutan ekspansi yang rasional berdasarkan tingkat kekritisan dan jam henti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan urutan ekspansi yang rasional berdasarkan tingkat kekritisan dan jam henti.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Tier 1</em> (<code>10</code> sistem kritis): gunakan <em>Full RCM</em> (<code>SAE JA1011</code>).</li>
  <li><em>Tier 2</em> (<code>18</code> sistem menengah): gunakan <em>RCM Streamlined</em> / <em>FMEA</em> cepat berbasis <em>template</em>.</li>
  <li><em>Tier 3</em> (<code>20</code> sistem pendukung/murah): gunakan <em>PM</em> dasar pabrikan atau <em>RTF</em> terkendali.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keseimbangan usaha: alokasikan <code>~70%</code> energi tim keandalan pada <code>20%</code> aset <em>Tier 1</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Nilai kekritisan tiap sistem berdasarkan <em>S/E</em>, dampak produksi, dan biaya perbaikan. (2) Kelompokkan ke <code>Tier 1–3</code>. (3) Sahkan peta prioritas bersama manajemen.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrik memiliki <code>48</code> sistem: <code>10</code> <em>Tier 1</em> (<code>20,8%</code>), <code>18</code> <em>Tier 2</em> (<code>37,5%</code>), dan <code>20</code> <em>Tier 3</em> (<code>41,7%</code>). Fokus <em>Full RCM</em> hanya pada <code>10</code> sistem <em>Tier 1</em> menekan total waktu analisis seluruh pabrik sekitar <code>65%</code>. Latihan: Berapa sistem <em>Tier 1</em> yang tersisa setelah <em>pilot cooling water</em> tuntas? Jawaban: <code>10 - 1 = 9</code> sistem.</p>

<h4>Batas Cakupan</h4>
<p>Klasifikasi prioritas seluruh aset pabrik untuk ekspansi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.E dan menyiapkan dasar menuju Subbab 15.B. Merujuk ISO 55001 (2024) Klausul 6.1 dan Gulati (2013) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Memperlakukan seluruh <code>48</code> sistem sama pentingnya sehingga sumber daya tim keandalan habis di aset sepele.</p>

</details>

<details>
<summary><h3>B. Menyusun Peta Jalan 4 Gelombang Selama 18 Bulan</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.B memeriksa membagi ekspansi <em>plant-wide</em> ke tahapan realistis agar tidak mengganggu operasi normal pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membagi ekspansi <em>plant-wide</em> ke tahapan realistis agar tidak mengganggu operasi normal pabrik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Gelombang 1</em> (Bulan <code>1–4</code>): <em>Pilot Cooling Water</em> (tuntas).</li>
  <li><em>Gelombang 2</em> (Bulan <code>5–9</code>): <code>3</code> sistem (<em>Kompresor Udara, Konveyor Utama, Chiller</em>).</li>
  <li><em>Gelombang 3</em> (Bulan <code>10–14</code>): <code>3</code> sistem (<em>Pompa Umpan Boiler, Blower Proses, Panel MCC Kritis</em>).</li>
  <li><em>Gelombang 4</em> (Bulan <code>15–18</code>): <code>3</code> sistem (<em>Agitator Reaktor, Pompa Transfer Produk, Sistem Pemadam</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan beban sehat: jalankan maksimal <code>2</code> sesi analisis sistem secara paralel agar <em>planner</em> tidak kewalahan memasukkan <em>Job Plan</em> ke <em>CMMS</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Atur jadwal menghindari bulan puncak produksi dan jadwal <em>shutdown</em>. (2) Tetapkan gerbang evaluasi <em>stage-gate</em> di akhir tiap gelombang. (3) Perbarui progres pada papan visual pabrik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Total <code>1 + 3 + 3 + 3 = 10</code> sistem <em>Tier 1</em> tuntas dalam <code>18 bulan</code>. Rata-rata kecepatan ekspansi pasca-<em>pilot</em> adalah <code>9 sistem / 14 bulan ≈ 0,64 sistem/bulan</code> (sekitar <code>1</code> sistem setiap <code>6–7 minggu</code>). Latihan: Berapa bulan durasi rata-rata tiap gelombang lanjutan? Jawaban: sekitar <code>4,7 bulan</code> (<code>14 / 3</code>).</p>

<h4>Batas Cakupan</h4>
<p>Jadwal bertahap <em>scaling</em> <code>10</code> sistem <em>Tier 1</em> selama <code>18 bulan</code>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.A dan menyiapkan dasar menuju Subbab 15.C. Merujuk ISO 55001 (2024) Klausul 6.2.</p>

<h4>Kesalahan umum</h4>
<p>Mencoba menjalankan <code>10</code> studi <em>RCM</em> sekaligus dalam satu kuartal hingga rapat saling bertabrakan.</p>

</details>

<details>
<summary><h3>C. Membangun Kapasitas Fasilitator Internal (Train-the-Trainer)</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.C memeriksa menghilangkan ketergantungan pada <code>1</code> <em>reliability engineer</em> atau konsultan luar mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghilangkan ketergantungan pada <code>1</code> <em>reliability engineer</em> atau konsultan luar mahal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pilih <code>3</code> kandidat fasilitator baru dari latar belakang berbeda (operasi, mekanik, listrik).</li>
  <li>Skema belajar 3 tahap: mengamati (<code>1</code> sistem) → <em>co-facilitate</em> (<code>1</code> sistem) → memimpin penuh didampingi (<code>1</code> sistem).</li>
  <li>Bentuk komunitas praktik bulanan (<code>1 jam</code>) untuk menyamakan standar <em>SAE JA1011</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Daya tahan program: pabrik tetap mampu menjalankan <em>RCM</em> meski <code>1</code> insinyur inti pindah tugas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Sediakan daftar cek kualitas fasilitasi. (2) Evaluasi kualitas <em>worksheet</em> fasilitator baru. (3) Berikan pengakuan peran resmi dalam penilaian kinerja.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan melatih <code>3</code> fasilitator baru secara internal (biaya kursus <code>Rp30 juta</code>), pabrik menghemat jasa konsultan luar sekitar <code>Rp150 juta</code> untuk <code>9</code> sistem <em>Tier 1</em> berikutnya. Latihan: Berapa rasio penghematan terhadap biaya pelatihan internal? Jawaban: <code>150 / 30 = 5,0×</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengembangan kader fasilitator <em>RCM</em> mandiri di dalam pabrik.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.B dan menyiapkan dasar menuju Subbab 15.D. Merujuk ISO 55001 (2024) Klausul 7.2.</p>

<h4>Kesalahan umum</h4>
<p>Mengandalkan konsultan eksternal penuh yang membawa pergi seluruh keahlian begitu kontrak selesai.</p>

</details>

<details>
<summary><h3>D. Menjaga Kualitas Data CMMS Selama Perluasan Cepat</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.D memeriksa mencegah penurunan disiplin pencatatan ketika jumlah <em>Job Plan</em> melonjak dari <code>11</code> menjadi <code>&gt; 100</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah penurunan disiplin pencatatan ketika jumlah <em>Job Plan</em> melonjak dari <code>11</code> menjadi <code>&gt; 100</code>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gunakan aturan penamaan standar (<code>[UNIT]-[TIPE]-[INTERVAL]</code>) untuk seluruh <em>Job Plan</em> baru.</li>
  <li>Jalankan pemeriksaan otomatis tiap akhir bulan untuk menangkap <em>WO</em> tanpa <em>failure code</em>.</li>
  <li>Tetapkan <em>data steward</em> di antara para <em>planner</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Target berkelanjutan: kualitas data <em>CMMS</em> tetap <code>&gt;= 92%</code> saat populasi aset berlipat ganda.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Buat <em>template import</em> Excel tervalidasi sebelum unggah ke <em>CMMS</em>. (2) Lakukan <em>pilot run</em> <code>1</code> minggu tiap gelombang. (3) Bersihkan duplikasi tag sebelum aktif.</p>

<h4>Contoh &amp; latihan</h4>
<p>Setelah <code>Gelombang 2–4</code> selesai, jumlah <em>Job Plan</em> aktif naik dari <code>11</code> menjadi <code>112</code>. Berkat penamaan baku dan <em>template import</em>, waktu unggah dan verifikasi per sistem turun dari <code>12 jam</code> menjadi <code>4 jam</code>. Latihan: Hitung persentase penghematan waktu unggah! Jawaban: <code>(12 - 4) / 12 = 66,7%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Tata kelola konsistensi data <em>CMMS</em> pada skala pabrik penuh.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.C dan menyiapkan dasar menuju Subbab 15.E. Merujuk ISO 55001 (2024) Klausul 7.6 dan Gulati (2013) Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan tiap unit memakai gaya kode <em>Job Plan</em> sendiri hingga <em>CMMS</em> kembali kacau.</p>

</details>

<details>
<summary><h3>E. Menyelaraskan Program RCM Plant-Wide dengan ISO 55001:2024</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.E memeriksa mengintegrasikan seluruh hasil <em>RCM</em> ke dalam <em>SAMP</em>, <em>risk register</em>, dan program audit internal pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengintegrasikan seluruh hasil <em>RCM</em> ke dalam <em>SAMP</em>, <em>risk register</em>, dan program audit internal pabrik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tautkan hasil <em>Tier 1</em> ke daftar risiko kritis pabrik (Klausul <code>6.1</code>).</li>
  <li>Gunakan proyeksi biaya <em>PM/PdM/redesign</em> sebagai dasar penyusunan anggaran tahunan (Klausul <code>6.2</code>).</li>
  <li>Masukkan kepatuhan <em>Job Plan</em> dan akurasi <em>checklist</em> ke dalam jadwal audit internal (Klausul <code>9.2</code>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keuntungan strategis: pabrik tidak perlu membuat dokumen ganda untuk kepatuhan <em>ISO 55001</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Peta silang folder <em>RCM</em> ke klausul <em>ISO 55001</em>. (2) Laporkan hasil tiap gelombang pada tinjauan manajemen semesteran. (3) Tinjau ulang <em>SAMP</em> tahunan memakai tren <em>MTBF</em> aktual.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat audit pengawasan <em>ISO 55001</em>, auditor memuji keterkaitan langsung dari kebijakan keandalan → <code>risk register</code> → analisis <em>RCM</em> → <em>Job Plan CMMS</em> → bukti penurunan <em>breakdown</em>. Tidak ada <em>Major NC</em>. Latihan: Klausul mana yang langsung terpenuhi oleh pemanfaatan data <em>PdM</em> untuk mencegah kerusakan dini? Jawaban: Klausul <code>10.3</code> (<em>Predictive Action</em>).</p>

<h4>Batas Cakupan</h4>
<p>Integrasi sistemik <em>RCM</em> ke tata kelola <em>ISO 55001:2024</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.D dan menyiapkan dasar menuju Subbab 16.A. Merujuk ISO 55001 (2024) Klausul 6.1–6.2, 9.2, dan 10.3.</p>

<h4>Kesalahan umum</h4>
<p>Menjalankan <em>RCM</em> sebagai program terpisah yang sama sekali tidak terhubung ke tinjauan manajemen.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Eksekusi Gelombang Ekspansi (Kompresor, Konveyor, dan Boiler)</h2></summary>
<p><strong>Catatan:</strong> Bab 16 membedah eksekusi gelombang ekspansi (kompresor, konveyor, dan boiler) dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Hasil Gelombang 2A: Sistem Kompresor Udara Pabrik</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.A memeriksa menunjukkan penyesuaian pendekatan <em>RCM</em> pada mesin berputar bertekanan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan penyesuaian pendekatan <em>RCM</em> pada mesin berputar bertekanan tinggi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Masalah awal: <em>trip</em> suhu tinggi akibat <em>oil cooler</em> kotor dan kebocoran pipa udara tekan.</li>
  <li>Solusi <em>RCM</em>: analisis oli tiap <code>3 bulan</code>, termografi <em>panel/cooler</em> bulanan, dan survei kebocoran ultrasonik kuartalan.</li>
  <li>Dampak <code>6 bulan</code>: henti kompresor turun dari <code>64 jam</code> ke <code>12 jam</code> (<code>-81,3%</code>), beban energi kompresor turun <code>7%</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Manfaat ganda: menjaga keandalan kompresor sekaligus menekan pemborosan listrik udara tekan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Terapkan <em>FM library</em> dari <em>pilot</em>. (2) Fokuskan <em>PdM</em> pada oli, getaran, dan kebocoran udara. (3) Dokumentasikan penghematan energi bersama tim utilitas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Penurunan kebocoran udara tekan sebesar <code>7%</code> dari tagihan listrik kompresor <code>Rp1,2 miliar/tahun</code> menghemat <code>Rp84 juta/tahun</code> di luar penghematan <em>downtime</em>. Latihan: Berapa persen pengurangan jam henti dari <code>64 jam</code> menjadi <code>12 jam</code>? Jawaban: <code>(64 - 12) / 64 = 81,3%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Ringkasan terapan <em>RCM</em> pada sistem kompresor udara.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.E dan menyiapkan dasar menuju Subbab 16.B. Merujuk Gulati (2013) Bab 5 dan SAE JA1011 (1999).</p>

<h4>Kesalahan umum</h4>
<p>Hanya berfokus pada penggantian filter oli terjadwal tanpa pernah mengecek kebocoran udara tekan dengan ultrasonik.</p>

</details>

<details>
<summary><h3>B. Hasil Gelombang 2B: Sistem Konveyor Utama</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.B memeriksa menerapkan <em>RCM</em> pada peralatan penanganan material dengan puluhan <em>roller</em> dan <em>belt</em> panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan <em>RCM</em> pada peralatan penanganan material dengan puluhan <em>roller</em> dan <em>belt</em> panjang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tantangan: ratusan komponen kecil serupa (<em>idler roller</em>). Tidak masuk akal menganalisis satu per satu.</li>
  <li>Solusi <em>RCM</em>: kelompokkan per zona, gunakan termografi dan inspeksi suara <em>idler</em> berjajar, serta cek kelurusan <em>belt</em> (<em>tracking</em>).</li>
  <li>Dampak: robeknya <em>belt</em> mendadak turun dari <code>3</code> kali/tahun menjadi <code>0</code> dalam <code>12 bulan</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Strategi komponen massal: gunakan pemantauan kondisi berbasis rute zona (<em>zone-based route</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bagi jalur konveyor menjadi <code>5</code> zona. (2) Gunakan kamera termal untuk menangkap <em>bearing idler</em> panas saat berjalan. (3) Jadwalkan penggantian kolektif pada jendela henti singkat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Satu <em>idler</em> macet memanaskan <em>belt</em> hingga <code>95 °C</code> (tertangkap termografi <code>3 hari</code> sebelum risiko kebakaran/robek). Penggantian terencana butuh <code>2 jam</code> (<code>Rp2 juta</code>) dibanding robek <em>belt</em> (<code>Rp220 juta</code>). Latihan: Berapa rasio manfaat <em>save</em> tersebut? Jawaban: <code>220 / 2 = 110×</code>.</p>

<h4>Batas Cakupan</h4>
<p>Ringkasan terapan <em>RCM</em> pada sistem konveyor massal.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.A dan menyiapkan dasar menuju Subbab 16.C. Merujuk Gulati (2013) Bab 5.</p>

<h4>Kesalahan umum</h4>
<p>Menjalankan <em>FMEA</em> terpisah untuk masing-masing <code>120</code> buah <em>idler roller</em>.</p>

</details>

<details>
<summary><h3>C. Hasil Gelombang 3: Pompa Umpan Boiler dan Proteksi Kritis</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.C memeriksa menangani sistem berisiko keselamatan tinggi dengan tekanan dan suhu ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani sistem berisiko keselamatan tinggi dengan tekanan dan suhu ekstrem.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Konsekuensi <em>S/E</em> mendominasi hampir <code>40%</code> dari <em>failure mode</em> sistem.</li>
  <li>Prioritas utama: <em>failure-finding</em> pada <em>low-water cutoff</em>, <em>relief valve</em>, dan <em>trip</em> suhu tinggi.</li>
  <li>Dipadukan dengan inspeksi statis <em>API/regulasi</em> untuk perpipaan bertekanan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan ketat keselamatan: tidak ada <em>bypass</em> atau penundaan uji fungsi proteksi <em>boiler</em> tanpa izin manajemen risiko.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Libatkan ahli K3 dan inspektur berlisensi dalam tim <em>RCM</em>. (2) Pastikan seluruh uji <em>FFI</em> sinkron dengan kalender uji riksa resmi. (3) Simpan bukti uji secara terindeks.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada <code>30</code> <em>failure mode</em> proteksi <em>boiler</em>, <code>100%</code> menerima tugas uji <em>FFI</em> terjadwal dan <code>2</code> alat ukur lama diganti sensor ganda (<em>redundant</em>) karena risiko <em>multiple failure</em> tak dapat ditoleransi. Latihan: Jika <code>1</code> sensor gagal dengan peluang <code>1%</code>, berapa peluang kedua sensor independen gagal bersamaan? Jawaban: <code>0,01 × 0,01 = 0,0001</code> (<code>0,01%</code>).</p>

<h4>Batas Cakupan</h4>
<p>Ringkasan terapan <em>RCM</em> pada sistem proteksi berisiko tinggi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.B dan menyiapkan dasar menuju Subbab 16.D. Merujuk SAE JA1011 (1999) Klausul 5.5 dan 5.7.1.</p>

<h4>Kesalahan umum</h4>
<p>Menunda uji <em>low-water cutoff</em> karena khawatir menghentikan operasi produksi selama <code>1 jam</code>.</p>

</details>

<details>
<summary><h3>D. Hasil Gelombang 4 (Tier 1) dan Standarisasi Tier 2–3</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.D memeriksa menyelesaikan cakupan pabrik secara cepat tanpa terjebak analisis berlebihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan cakupan pabrik secara cepat tanpa terjebak analisis berlebihan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tuntaskan <code>3</code> sistem <em>Tier 1</em> terakhir (<em>Agitator Reaktor, Pompa Transfer Produk, Sistem Pemadam</em>), lalu lanjutkan <em>RCM Streamlined</em> untuk <code>18</code> sistem <em>Tier 2</em> (rata-rata <code>4 jam</code> rapat per sistem).</li>
  <li>Terapkan kebijakan <em>PM</em> pabrikan dan <em>RTF</em> terkelola untuk <code>20</code> sistem <em>Tier 3</em>.</li>
  <li>Perbarui seluruh status pada <em>Asset Criticality Register</em> pabrik.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Cakupan akhir: <code>100%</code> dari <code>48</code> sistem pabrik memiliki strategi pemeliharaan terdokumentasi dan proporsional.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan <em>template</em> cepat <code>Tier 2</code> berbasis <em>FM</em> umum. (2) Pastikan komponen <em>Tier 3</em> tetap aman K3. (3) Tinjau ulang <em>Tier</em> bila fungsi pabrik berubah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Menyelesaikan <code>18</code> sistem <em>Tier 2</em> dengan metode cepat (<code>4 jam/sistem</code>) hanya memakan <code>72 jam</code>, dibanding <code>324 jam</code> bila dipaksa <em>Full RCM</em> (<code>18 jam/sistem</code>). Latihan: Berapa persen penghematan waktu? Jawaban: <code>(324 - 72) / 324 = 77,8%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penyelesaian cakupan menyeluruh aset <em>Tier 2</em> dan <em>Tier 3</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.C dan menyiapkan dasar menuju Subbab 16.E. Merujuk Gulati (2013) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Menghabiskan waktu sama lamanya antara pompa umpan boiler dan pompa air taman.</p>

</details>

<details>
<summary><h3>E. Kendala Baru Saat Ekspansi dan Solusi Penyelarasannya</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.E memeriksa mengelola kejenuhan perubahan (<em>change fatigue</em>) saat banyak unit berubah bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengelola kejenuhan perubahan (<em>change fatigue</em>) saat banyak unit berubah bersamaan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gejala: teknisi mulai bosan mengikuti sosialisasi berulang dan <em>planner</em> menumpuk <em>backlog</em>.</li>
  <li>Solusi: beri jeda stabilisasi <code>3 minggu</code> di antara gelombang besar dan fokuskan perayaan hasil tiap unit.</li>
  <li>Rotasi anggota tim agar beban rapat tidak jatuh pada segelintir orang saja.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kesehatan tim: keberlanjutan jangka panjang lebih penting daripada mengejar tenggat kalender semata.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pantau skor beban kerja tim tiap bulan. (2) Atur jeda konsolidasi antar gelombang. (3) Rayakan setiap pencapaian <em>milestone</em> bersama seluruh regu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan memberi jeda <code>3 minggu</code> antara <em>Gelombang 2</em> dan <em>3</em>, tunggakan <em>input CMMS</em> turun dari <code>45</code> paket menjadi <code>0</code> sebelum gelombang berikutnya dimulai. Latihan: Berapa minggu total jeda stabilisasi untuk <code>3</code> transisi antar <code>4</code> gelombang? Jawaban: <code>3 × 3 = 9 minggu</code>.</p>

<h4>Batas Cakupan</h4>
<p>Manajemen beban perubahan selama ekspansi multi-gelombang.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.D dan menyiapkan dasar menuju Subbab 17.A. Merujuk ISO 55001 (2024) Klausul 7.3.</p>

<h4>Kesalahan umum</h4>
<p>Menekan jadwal ekspansi tanpa jeda hingga tim inti kelelahan dan kualitas analisis merosot.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Perubahan Budaya Kerja dan Kepemimpinan Keandalan</h2></summary>
<p><strong>Catatan:</strong> Bab 17 membedah perubahan budaya kerja dan kepemimpinan keandalan dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Dari Pahlawan Pemadam Kebakaran ke Ahli Pencegah Masalah</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.A memeriksa mengubah sistem penghargaan internal yang selama ini tanpa sadar memuja kerja lembur darurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah sistem penghargaan internal yang selama ini tanpa sadar memuja kerja lembur darurat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pola lama: teknisi dipuji dan diberi bonus lembur saat berhasil begadang memperbaiki <em>breakdown</em>.</li>
  <li>Pola baru: tim diberi penghargaan saat berhasil mendeteksi dini anomali (<em>good catch</em>) dan menjaga pabrik tenang tanpa <em>trip</em>.</li>
  <li>Pemisahan tegas antara pujian krisis dan pengakuan pencegahan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip psikologi organisasi: perilaku yang diberi penghargaan dan sorotan pimpinan adalah perilaku yang akan diulang.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Masukkan metrik <em>good catch</em> dan <em>planned work</em> ke evaluasi kinerja bulanan. (2) Soroti keberhasilan <em>PdM</em> di papan pabrik. (3) Kurangi ketergantungan pada lembur darurat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam setahun pasca-perubahan penghargaan, laporan temuan dini <em>good catch</em> naik dari <code>5</code> menjadi <code>62</code> kasus/tahun, sementara jam lembur darurat akhir pekan turun <code>48%</code>. Latihan: Hitung selisih kenaikan jumlah laporan <em>good catch</em>! Jawaban: <code>62 - 5 = +57</code> kasus/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Pergeseran insentif dan pengakuan kerja menuju budaya proaktif.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.E dan menyiapkan dasar menuju Subbab 17.B. Merujuk Gulati (2013) Bab 1 dan ISO 55001 (2024) Klausul 5.1.</p>

<h4>Kesalahan umum</h4>
<p>Menganjurkan kerja terencana di spanduk tetapi hanya memuji tim yang lembur tengah malam saat krisis.</p>

</details>

<details>
<summary><h3>B. Mematahkan Tembok Silo Operasi dan Pemeliharaan</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.B memeriksa membangun rasa kepemilikan bersama terhadap aset (<em>joint asset ownership</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun rasa kepemilikan bersama terhadap aset (<em>joint asset ownership</em>).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gelar <em>morning huddle</em> bersama <code>10 menit</code> tiap pagi antara supervisor operasi dan pemeliharaan.</li>
  <li>Bahas bersama prioritas <em>notification</em>, akses mesin untuk <em>PM</em>, dan tanda awal abnormal.</li>
  <li>Hilangkan bahasa 'mesin kami vs mesin kalian'; keduanya menjaga target pabrik yang sama.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tanda silo runtuh: operator bersedia menyiapkan isolasi <em>LOTO</em> lebih awal demi kelancaran jadwal <em>PM</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan satu papan <em>KPI</em> gabungan Operasi–Pemeliharaan. (2) Rotasi <em>job shadowing</em> singkat <code>1</code> hari antar teknisi dan operator. (3) Rayakan capaian <em>availability</em> bersama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebelum kolaborasi, <code>35%</code> jadwal <em>PM</em> tertunda karena mesin tidak dibebaskan operasi tepat waktu. Setelah <em>morning huddle</em> gabungan, keterlambatan pembebasan mesin turun ke <code>6%</code>. Latihan: Berapa poin persen penurunan hambatan akses mesin? Jawaban: <code>35% - 6% = 29 poin persen</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penguatan kolaborasi harian lintas departemen.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.A dan menyiapkan dasar menuju Subbab 17.C. Merujuk ISO 55001 (2024) Klausul 7.4.</p>

<h4>Kesalahan umum</h4>
<p>Menyalahkan operasi saat mesin rusak dan menyalahkan pemeliharaan saat target produksi meleset.</p>

</details>

<details>
<summary><h3>C. Mengatasi Resistansi Karyawan Senior Melalui Pelibatan</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.C memeriksa mengubah sikap skeptis 'sudah 20 tahun begini aman saja' menjadi kontribusi pengalaman berharga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah sikap skeptis 'sudah 20 tahun begini aman saja' menjadi kontribusi pengalaman berharga.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Dengarkan pengalaman teknis mereka lebih dulu saat <em>FMEA</em> (banyak <em>FM</em> tak tertulis ada di kepala mereka).</li>
  <li>Jadikan mekanik senior sebagai <em>mentor</em> uji praktik bagi teknisi muda.</li>
  <li>Tunjukkan bukti fisik nyata (foto <em>bearing</em> terkelupas sebelum <em>trip</em>), bukan teori <em>slide</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip perubahan: orang jarang menolak perbaikan yang ikut mereka rancang sendiri.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Undang staf senior paling berpengaruh pada sesi awal. (2) Hargai masukan mereka dalam <em>WI</em> resmi. (3) Akui kontribusi mereka secara terbuka.</p>

<h4>Contoh &amp; latihan</h4>
<p>Seorang mekanik senior yang awalnya skeptis terhadap analisis getaran berubah menjadi pendukung utama setelah <em>PdM</em> menangkap tepat kerusakan <em>bearing</em> yang sebelumnya selalu membuatnya dipanggil lembur tiap Minggu. Latihan: Apa faktor pemicu perubahan sikap tersebut? Jawaban: bukti fisik akurat yang langsung mengurangi beban krisis pribadinya.</p>

<h4>Batas Cakupan</h4>
<p>Strategi merangkul dan memanfaatkan kearifan staf senior.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.B dan menyiapkan dasar menuju Subbab 17.D. Merujuk ISO 55001 (2024) Klausul 7.7.</p>

<h4>Kesalahan umum</h4>
<p>Memaksakan aturan baru dengan nada menggurui kepada teknisi berpengalaman.</p>

</details>

<details>
<summary><h3>D. Perilaku Kepemimpinan yang Menjaga Momentum (Leader Standard Work)</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.D memeriksa menetapkan rutinitas sederhana mingguan agar manajer tidak hanya semangat pada bulan pertama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan rutinitas sederhana mingguan agar manajer tidak hanya semangat pada bulan pertama.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Gemba walk</em> <code>30 menit</code>/minggu ke area mesin kritis (tanya kondisi, hambatan, dan <em>good catch</em>).</li>
  <li>Lindungi jadwal <em>PM/PdM</em> dari pembatalan sepihak demi target sesaat.</li>
  <li>Tinjau status <em>CAPA</em> dan tindakan <em>redesign</em> secara konsisten setiap bulan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Konsistensi pimpinan: jika manajer berhenti menanyakan <em>dashboard</em> keandalan, dalam <code>3 bulan</code> disiplin lapangan akan kembali kendor.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jadwalkan <em>Gemba walk</em> tetap di kalender pimpinan. (2) Gunakan <code>3</code> pertanyaan terbuka saat berkunjung. (3) Tindak lanjuti <code>1</code> hambatan nyata yang ditemukan tiap minggu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Manajer pabrik mencatat <code>46</code> dari <code>50</code> <em>Gemba walk</em> terjadwal terlaksana (<code>92%</code>) sepanjang tahun pertama <em>scaling</em>. Tim merasakan perhatian nyata dan keterbukaan laporan meningkat tajam. Latihan: Berapa minggu saja yang terlewat dari jadwal <code>50</code> minggu? Jawaban: <code>50 - 46 = 4</code> minggu.</p>

<h4>Batas Cakupan</h4>
<p>Standar rutinitas kepemimpinan harian/mingguan (<em>Leader Standard Work</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.C dan menyiapkan dasar menuju Subbab 17.E. Merujuk ISO 55001 (2024) Klausul 5.1.</p>

<h4>Kesalahan umum</h4>
<p>Menghilang dari area bengkel setelah <em>kick-off</em> lalu tiba-tiba marah saat terjadi <em>breakdown</em>.</p>

</details>

<details>
<summary><h3>E. Survei Kematangan Budaya: Sebelum vs 18 Bulan Kemudian</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.E memeriksa mengukur secara kuantitatif perubahan pola pikir dan disiplin kerja seluruh pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur secara kuantitatif perubahan pola pikir dan disiplin kerja seluruh pabrik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gunakan survei anonim skala <code>1–5</code> mencakup kepemimpinan, perencanaan, komunikasi, dan keandalan.</li>
  <li>Bandingkan skor <em>baseline</em> (<code>2,3/5</code>, reaktif) dengan bulan ke-18 (<code>3,8/5</code>, kompeten/proaktif).</li>
  <li>Identifikasi <code>1</code> dimensi terlemah untuk menjadi fokus tahun ke-2.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kenaikan skor: $$\Delta S = 3,8 - 2,3 = +1,5\text{ poin}$$ dalam <code>18 bulan</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Sebarkan survei anonim ke <code>100%</code> kru operasi dan pemeliharaan. (2) Pastikan partisipasi <code>&gt;= 80%</code>. (3) Presentasikan hasil terbuka beserta rencana perbaikan berikutnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>60</code> responden (<code>49</code> mengisi = <code>81,7%</code>), skor terendah di bulan ke-18 adalah 'transfer pengetahuan staf pensiun' (<code>3,1/5</code>). Program mentoring dan video singkat <code>5 menit</code> langsung dijadikan target tahun kedua. Latihan: Berapa persen kenaikan skor dari <code>2,3</code> ke <code>3,8</code>? Jawaban: <code>(3,8 - 2,3) / 2,3 = 65,2%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Evaluasi dampak budaya secara objektif pasca-transformasi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.D dan menyiapkan dasar menuju Subbab 18.A. Merujuk Gulati (2013) Bab 1 dan ISO 55001 (2024) Klausul 9.1.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap budaya sudah permanen tanpa pernah mengukurnya kembali secara berkala.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Hasil 18 Bulan dan Daftar Periksa Replikasi</h2></summary>
<p><strong>Catatan:</strong> Bab 18 membedah sintesis hasil 18 bulan dan daftar periksa replikasi dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Papan Skor Transformasi Pabrik: Bulan 0 vs Bulan 18</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.A memeriksa merangkum pencapaian menyeluruh seluruh pabrik dalam satu tabel metrik utama yang mudah dibaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum pencapaian menyeluruh seluruh pabrik dalam satu tabel metrik utama yang mudah dibaca.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Availability</em> pabrik keseluruhan: <code>92,0%</code> → <code>97,8%</code> (<code>+5,8 poin persen</code>).</li>
  <li><em>Unplanned downtime</em>: <code>672 jam/tahun</code> → <code>185 jam/tahun</code> (<code>-72,5%</code>).</li>
  <li>Rasio kerja darurat (<em>reactive</em>): <code>60%</code> → <code>19%</code> (kerja terencana naik ke <code>81%</code>).</li>
  <li>Penghematan biaya langsung bersih: <code>Rp1,18 miliar/tahun</code> (di luar pemulihan margin produksi).</li>
  <li>Insiden keselamatan akibat kegagalan mesin: <code>3</code> → <code>0</code> kejadian.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Verifikasi silang: seluruh angka disahkan bersama Kepala Operasi, Kepala Pemeliharaan, dan Manajer Keuangan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Sandingkan metrik <em>baseline</em> vs <em>bulan 18</em> secara berdampingan. (2) Tampilkan juga investasi total program (<code>Rp545 juta</code>). (3) Hitung rasio manfaat terhadap biaya total pabrik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan penghematan biaya langsung saja <code>Rp1,18 miliar/tahun</code> atas investasi <code>Rp545 juta</code>, program <em>plant-wide</em> mencapai <em>payback</em> kurang dari <code>6 bulan</code> (<code>5,54 bulan</code>). Latihan: Berapa jam <em>unplanned downtime</em> yang berhasil dipulihkan per tahun? Jawaban: <code>672 - 185 = 487 jam/tahun</code>.</p>

<h4>Batas Cakupan</h4>
<p>Ringkasan akhir kinerja kuantitatif transformasi <code>18 bulan</code>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.E dan menyiapkan dasar menuju Subbab 18.B. Merujuk ISO 55001 (2024) Klausul 9.1 & 9.3 dan Gulati (2013) Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan dokumentasi perbandingan akhir sehingga manajemen sulit melihat besarnya nilai program.</p>

</details>

<details>
<summary><h3>B. Menjaga Keberlanjutan Agar Pabrik Tidak Kembali Reaktif</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.B memeriksa merancang pengaman sistemik agar pencapaian <code>18 bulan</code> tidak runtuh saat pimpinan berganti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pengaman sistemik agar pencapaian <code>18 bulan</code> tidak runtuh saat pimpinan berganti.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Integrasikan <em>Living RCM</em> ke dalam <em>SAMP</em> dan audit internal <em>ISO 55001</em>.</li>
  <li>Jalankan tinjauan <em>bad actors</em> kuartalan dan perbarui <em>FMEA</em> setiap ada <em>MOC</em> baru.</li>
  <li>Wajibkan orientasi keandalan bagi setiap manajer, insinyur, dan teknisi baru.</li>
  <li>Pertahankan cadangan <code>3</code> fasilitator internal aktif.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Uji ketahanan sistem: apakah angka <em>availability</em> tetap <code>&gt;= 97%</code> setahun setelah perhatian khusus proyek berakhir?</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Masukkan seluruh indikator ke <em>scorecard</em> tahunan perusahaan. (2) Jadwalkan audit sistem <em>RCM</em> tiap <code>12 bulan</code>. (3) Tetap rayakan temuan <em>good catch</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada tahun ke-3 (saat <em>manajer pemeliharaan</em> berpindah tugas), <em>availability</em> pabrik tetap bertahan pada <code>97,6%</code> karena sistem, <em>CMMS</em>, dan budaya tim sudah berjalan mandiri. Latihan: Berapa selisih terhadap puncak <code>97,8%</code>? Jawaban: hanya <code>0,2 poin persen</code> (sangat stabil).</p>

<h4>Batas Cakupan</h4>
<p>Strategi pelembagaan jangka panjang agar hasil permanen.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.A dan menyiapkan dasar menuju Subbab 18.C. Merujuk ISO 55001 (2024) Klausul 10.1–10.3.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap program selesai total di bulan ke-18 dan membubarkan seluruh pemantauan.</p>

</details>

<details>
<summary><h3>C. Menggunakan Studi Kasus Ini Sebagai Cetak Biru Pabrik Lain</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.C memeriksa memetakan apa yang bisa disalin langsung vs apa yang wajib disesuaikan saat mereplikasi ke fasilitas baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan apa yang bisa disalin langsung vs apa yang wajib disesuaikan saat mereplikasi ke fasilitas baru.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Dapat disalin langsung: alur <em>7 langkah</em>, <em>template FMEA</em>, struktur kode <em>CMMS</em>, dan prinsip <em>stage-gate</em>.</li>
  <li>Wajib disesuaikan: <em>Pareto bad actors</em>, konteks operasi (<em>iklim/beban</em>), batas <em>P-F</em>, dan target keuangan lokal.</li>
  <li>Durasi replikasi fasilitas kedua biasanya terpangkas <code>25–30%</code> karena tim sudah berpengalaman.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan replikasi: salin prosesnya, bukan angka atau daftar tugasnya secara mentah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bagikan paket <em>template</em> dan <em>lessons learned</em>. (2) Kirim fasilitator pabrik pertama untuk mendampingi <em>pilot</em> pabrik kedua. (3) Ukur <em>baseline</em> baru di pabrik tujuan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika pabrik pertama butuh <code>18 bulan</code> untuk transformasi <code>10</code> sistem <em>Tier 1</em>, pabrik saudara dengan kesiapan data setara diperkirakan tuntas dalam <code>12,6–13,5 bulan</code> (hemat <code>25–30%</code>). Latihan: Hitung <code>70%</code> dari <code>18 bulan</code>! Jawaban: <code>0,70 × 18 = 12,6 bulan</code>.</p>

<h4>Batas Cakupan</h4>
<p>Panduan adaptasi studi kasus ke lokasi industri lain.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.B dan menyiapkan dasar menuju Subbab 18.D. Merujuk SAE JA1011 (1999) Klausul 5.1 dan ISO 55001 (2024).</p>

<h4>Kesalahan umum</h4>
<p>Menyalin mentah seluruh <em>Job Plan</em> pompa pabrik A ke pabrik B yang memompa fluida kimia berbeda.</p>

</details>

<details>
<summary><h3>D. Menyatukan Hasil RCM dengan Inovasi Teknologi (IIoT & Analitik)</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.D memeriksa menunjukkan arah masa depan evolusi pabrik dari pemeliharaan proaktif ke prediktif terhubung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan arah masa depan evolusi pabrik dari pemeliharaan proaktif ke prediktif terhubung.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Setelah proses <em>RCM</em> matang, pasang sensor nirkabel kontinu pada <code>5</code> aset <em>Tier 1</em> tersulit diakses.</li>
  <li>Gunakan tren otomatis untuk memperpanjang <em>P-F warning</em> lebih dini.</li>
  <li>Jaga prinsip dasar: teknologi hanya mempercepat deteksi atas <em>failure mode</em> yang sudah dipetakan <em>RCM</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip bijak digital: <em>'Don't digitize chaos'</em>, rapikan proses dan data <em>CMMS</em> dulu sebelum memasang <em>AI/IIoT</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pilih aset dengan risiko keselamatan atau biaya henti tertinggi. (2) Hubungkan <em>alert</em> sensor langsung ke alur kerja <em>notification CMMS</em>. (3) Evaluasi <em>ROI</em> sensor <code>12 bulan</code>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrik memasang <code>10</code> sensor getaran nirkabel kontinu pada kompresor dan pompa terpencil (biaya <code>Rp95 juta</code>), memangkas jam jalan inspeksi manual sekaligus mendeteksi perubahan beban secara <em>real-time</em>. Latihan: Berapa rata-rata biaya terpasang per titik sensor? Jawaban: <code>95 / 10 = Rp9,5 juta/titik</code>.</p>

<h4>Batas Cakupan</h4>
<p>Langkah lanjut modernisasi pemantauan kondisi berbasis <em>IIoT</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.C dan menyiapkan dasar menuju Subbab 18.E. Merujuk Gulati (2013) Bab 5 dan ISO 55001 (2024) Klausul 10.3.</p>

<h4>Kesalahan umum</h4>
<p>Membeli sensor mahal di seluruh mesin tanpa pernah menetapkan ambang batas maupun alur tindak lanjut.</p>

</details>

<details>
<summary><h3>E. Daftar Periksa Akhir: Apakah Pabrik Anda Siap Memulai Pilot RCM?</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.E memeriksa menyediakan alat evaluasi cepat <code>1</code> halaman bagi pembaca yang siap mempraktikkan studi kasus ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan alat evaluasi cepat <code>1</code> halaman bagi pembaca yang siap mempraktikkan studi kasus ini.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sponsor & tim lintas fungsi (<code>5–7</code> orang) dengan perlindungan waktu <code>3 jam/minggu</code> sudah ditunjuk.</li>
  <li><em>Baseline Charter</em> (<code>24 bulan</code> data, <em>Pareto</em>, <em>MTBF/MTTR</em>, kerugian produksi) sudah disahkan.</li>
  <li>Satu sistem <em>pilot</em> berdampak tinggi dengan batas ruang lingkup jelas sudah dipilih.</li>
  <li>Kode aset dan <em>failure code</em> di <em>CMMS</em> untuk sistem <em>pilot</em> sudah dibersihkan.</li>
  <li>Rencana tinjauan <code>90 hari</code> dan <em>KPI</em> keberhasilan sudah disepakati bersama Keuangan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ambang siap mulai: <code>5</code> dari <code>5</code> syarat terpenuhi sebelum rapat <em>FMEA</em> pertama dimulai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Centang jujur setiap syarat (<code>Siap / Belum</code>). (2) Tutup seluruh status <code>Belum</code> dalam <code>2–4 minggu</code>. (3) Mulai <em>pilot</em> dengan penuh keyakinan dan ukur setiap kemajuan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Seorang manajer membaca daftar ini dan melihat <code>4</code> butir sudah <code>Siap</code> (<code>80%</code>), sementara <code>1</code> butir (<em>persetujuan baseline bersama Keuangan</em>) masih <code>Belum</code>. Ia menunda <em>kick-off</em> <code>1 minggu</code> khusus menyelesaikan validasi tersebut sehingga proyek berjalan mulus tanpa sengketa angka. Latihan: Mengapa penundaan <code>1 minggu</code> itu keputusan cerdas? Jawaban: mencegah perdebatan validitas hasil saat meminta anggaran <em>scaling</em> nanti.</p>

<h4>Batas Cakupan</h4>
<p>Daftar periksa penutup kesiapan replikasi studi kasus <em>RCM</em>.</p>

<h4>Keterkaitan</h4>
<p>Menutup rangkaian Buku 31 setelah seluruh bahasan sejak Subbab 18.D. Merujuk SAE JA1011 (1999), ISO 55001 (2024), dan Gulati (2013).</p>

<h4>Kesalahan umum</h4>
<p>Memulai rapat <em>RCM</em> esok pagi tanpa data <em>baseline</em> maupun dukungan manajemen.</p>

</details>

</details>

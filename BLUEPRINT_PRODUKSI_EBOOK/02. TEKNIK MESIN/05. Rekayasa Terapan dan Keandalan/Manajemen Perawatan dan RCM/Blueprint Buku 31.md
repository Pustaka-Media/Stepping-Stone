<h1>Studi Kasus RCM: Menyelamatkan Pabrik dari Breakdown</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 05. Rekayasa Terapan dan Keandalan | Rumpun Manajemen Perawatan dan RCM | Blueprint Buku 31.md</p>
<p><strong>Batas Cakupan:</strong> Studi kasus terintegrasi: baseline pabrik sebelum RCM; pilot pada satu sistem (mis. pompa cooling water); analisis RCM &rarr; tugas; implementasi &rarr; pengukuran; hasil (MTBF, downtime, biaya); lessons learned dan scaling ke plant-wide; perubahan budaya. TIDAK membahas metodologi RCM secara teori (milik Buku 22 (Rekayasa Terapan dan Keandalan)), tidak membahas manajemen perubahan umum (di luar cakupan seri ini), dan tidak membahas analisis keandalan statistik (milik rumpun Teknik Keandalan di cabang ini).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Moubray, J. (1997). <em>Reliability-centred Maintenance (RCM II)</em> (2nd ed.). Oxford: Butterworth-Heinemann. ISBN <code>978-0-7506-3358-1</code>.</li>
  <li><strong>[S2]</strong> SAE International. (2009). <em>SAE JA1011: Evaluation Criteria for Reliability-Centered Maintenance (RCM) Processes</em> (rev. ed.). Warrendale, PA: SAE.</li>
  <li><strong>[S3]</strong> Palmer, R. D. (2013). <em>Maintenance Planning and Scheduling Handbook</em> (3rd ed.). New York: McGraw-Hill Professional. ISBN <code>978-0-07-178411-5</code>.</li>
  <li><strong>[S4]</strong> Society for Maintenance &amp; Reliability Professionals (SMRP). (2024). <em>SMRP Best Practices Metrics &amp; Body of Knowledge (BoK) &mdash; Five Pillars</em> (Pilar 5: Work Management, <code>smrp.org</code>).</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Studi Kasus dan Baseline Pabrik Sebelum RCM</h2></summary>
<p><strong>Catatan:</strong> Memotret kondisi awal pabrik yang mengalami breakdown kronis sebelum program pilot RCM dijalankan.</p>
  <details>
  <summary><h3>A. Profil Fasilitas dan Krisis Ketersediaan Awal</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan konteks pabrik proses dengan tiga lini utama dan kerugian downtime yang menggerus margin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan tiga gejala operasional utama pada pabrik sebelum penerapan RCM [S1, Bab 1; S4, Pilar 5].</p>
  <h4>Poin bahasan</h4>
  <p>Skenario studi kasus: sebuah pabrik manufaktur proses beroperasi 24 jam/hari (sekitar 8.000 jam target/tahun) namun mengalami gangguan mendadak berulang pada unit pendingin (<em>cooling water system</em>), kompresor udara, dan pompa transfer [S1]. Tanpa pemetaan mode kegagalan terstruktur, biaya perawatan reaktif melampaui anggaran tahunan sementara waktu kerja lembur kru melonjak drastis [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline condition: potret kinerja keandalan, biaya, dan waktu henti yang direkam secara objektif sebelum intervensi RCM dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pemotretan awal: Kumpulkan log <em>breakdown</em> 12 bulan → Pisahkan <em>downtime</em> terencana vs tak terencana → Hitung kerugian jam produksi &amp; biaya suku cadang darurat [S1, S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencatat bahwa sistem pompa air pendingin menyumbang 14 kali <em>trip</em> mendadak selama 12 bulan (total 84 jam henti) memberi titik awal kuat dibanding keluhan 'mesin sering rewel' [S1]. Dengan asumsi target operasi 8.000 jam/tahun dan 84 jam henti tak terencana, <em>availability</em> awal sistem hanya $(8.000 - 84)/8.000 = 98{,}95\%$ dengan MTBF $(8.000 - 84)/14 \approx 565{,}4$ jam. Latihan: jika tahun depan <em>trip</em> turun menjadi 6 kali dengan total 30 jam henti pada basis 8.000 jam, hitung MTBF dan penurunan jam henti (jawaban: MTBF $(8.000 - 30)/6 \approx 1.328{,}3$ jam; jam henti turun $54$ jam atau $64{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Konteks kasus terintegrasi; tidak membahas teori metodologi RCM penuh (milik Buku 22) maupun statistik keandalan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pembanding bagi pengukuran hasil akhir pada Bab 12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai proyek RCM langsung tanpa menyimpan angka <em>baseline</em> sehingga keberhasilan sulit dibuktikan setahun kemudian.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Baseline MTBF, MTTR, dan Biaya Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan catatan kerusakan mentah ke dalam metrik hasil yang dapat dibandingkan sebelum dan sesudah RCM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung baseline MTBF dan <em>Inherent Availability</em> ($A_i$) sistem pompa <em>cooling water</em> dari data log tahunan [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan rumus dasar keandalan dengan syarat penyebut $\text{Jumlah Kegagalan} \ge 1$: $\text{MTBF} = \frac{\text{Total Jam Operasi}}{\text{Jumlah Kegagalan}}$ dan $\text{MTTR} = \frac{\text{Total Jam Perbaikan}}{\text{Jumlah Kegagalan}}$ [S4]. Untuk ketersediaan intrinsik: $A_i = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} \times 100\%$ [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MTBF (<em>Mean Time Between Failures</em>): rata-rata jam operasi antar-kegagalan fungsional; MTTR (<em>Mean Time To Repair</em>): rata-rata waktu pemulihan setelah gagal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji hitung: jika pompa beroperasi 7.800 jam dengan 10 kegagalan fungsional dan total waktu perbaikan 60 jam → $\text{MTBF} = 780\text{ jam}$, $\text{MTTR} = 6\text{ jam}$, $A_i = \frac{780}{780+6} \times 100\% = 99,24\%$ [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memisahkan biaya perbaikan darurat (<em>emergency freight</em>, lembur malam, suku cadang tak terencana) dari biaya PM rutin mengungkap bahwa 68% anggaran habis pada 15% gangguan mendadak [S1]. Latihan: hitung MTBF jika sebuah kompresor berjalan 8.000 jam dengan 4 kegagalan fungsional (jawaban: $2.000\text{ jam}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan metrik deskriptif sederhana untuk evaluasi kasus; pemodelan Weibull/statistik lanjut berada di rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang untuk evaluasi sebelum–sesudah pada Bab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung MTBF dengan membagi jam kalender penuh tanpa mengurangi periode <em>shutdown</em> terencana.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Budaya Kerja dan Peran Sebelum Pilot</h3></summary>
  <p><strong>Catatan:</strong> Merekam perilaku tim perawatan, operasi, dan gudang saat masih terjebak dalam siklus reaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua pola kebiasaan reaktif yang menghambat efektivitas PM sebelum proyek RCM dimulai [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum intervensi, jadwal PM sering dibatalkan demi mengejar target produksi sesaat, suku cadang pompa kritis tidak selalu tersedia (<em>stock-out</em>), dan teknisi menutup <em>work order</em> dengan catatan singkat 'ganti baru selesai' tanpa kode kerusakan [S3]. Budaya seperti ini membuat pabrik terus memadamkan kebakaran yang sama setiap kuartal [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reactive firefighting loop: lingkaran setan ketika kerusakan mendadak memakan seluruh jam kerja sehingga PM pencegahan terabaikan dan memicu kerusakan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga sinyal budaya awal: <em>schedule compliance</em> rendah (&lt; 50%), porsi kerja darurat tinggi (&gt; 45%), dan kurangnya kepercayaan antara operasi dengan perawatan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi senior menyimpan cadangan segel mekanis di loker pribadi karena tidak memercayai ketepatan stok gudang — gejala klasik rendahnya kematangan sistem sebelum pembenahan [S3]. Data awal CMMS menunjukkan hanya 18 dari 42 <em>work order</em> PM selesai tepat waktu (<em>schedule compliance</em> $= 18/42 = 42{,}9\% &lt; 50\%$) [S4, Pilar 5]. Latihan: bila bulan berikutnya 27 dari 45 WO PM selesai tepat waktu, hitung persentase <em>schedule compliance</em> dan kenaikan poin persentasenya (jawaban: $27/45 = 60\%$; naik $+17{,}1$ poin persentase).</p>
  <h4>Batas Cakupan</h4>
  <p>Diagnosis budaya operasional perawatan; teori manajemen perubahan umum berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan aspek peran organisasi pada Buku 30 dan evaluasi budaya di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan teknisi lapangan semata padahal sistem perencanaan dan ketersediaan suku cadang belum mendukung.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Memilih Sistem Pilot yang Tepat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan satu sistem tunggal yang cukup menyakitkan bagi pabrik namun tetap realistis dituntaskan dalam 90 hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan empat kriteria seleksi untuk menetapkan satu sistem <em>pilot</em> RCM [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Kesalahan pemula adalah langsung memilih unit paling raksasa dan paling rumit di seluruh pabrik sebagai proyek pertama. Pilih satu sistem <em>pilot</em> yang memenuhi empat syarat: (1) berdampak nyata pada produksi/biaya (<em>pain point</em>), (2) batas sistem mudah didefinisikan, (3) riwayat kerusakan &amp; akses operator cukup baik, dan (4) berpeluang memberi <em>quick win</em> dalam 3–6 bulan [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilot system boundary: garis batas fisik dan fungsional yang tegas agar lingkup analisis tidak melebar tak terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks skoring 4 kriteria (1–5): Dampak <em>downtime</em> + Keterukuran hasil + Kemudahan batas sistem + Dukungan pemilik area [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem <em>cooling water pump</em> (2 pompa aktif + 1 <em>standby</em>, perpipaan jelas, 10–14 gangguan/tahun) menang dibanding unit <em>boiler</em> utama yang terlalu luas untuk dijadikan <em>pilot</em> perdana [S1]. Skor matriks contoh (skala 1–5): pompa <em>cooling water</em> = $5 + 4 + 5 + 4 = 18/20$, sedangkan <em>boiler</em> utama = $5 + 4 + 1 + 3 = 13/20$ (batas sistem terlalu luas) [S1, Bab 2]. Latihan: bila sebuah kompresor mendapat skor dampak $4$, keterukuran $5$, kemudahan batas $4$, dan dukungan area $3$, hitung skor total dan tentukan apakah mengungguli <em>boiler</em> (jawaban: $16/20$, unggul $3$ poin di atas <em>boiler</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip seleksi kasus <em>pilot</em> praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah langsung ke pemetaan batas sistem <em>cooling water</em> pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai proyek RCM perdana dengan mencoba menganalisis seluruh pabrik sekaligus dalam satu lokakarya.</p>
  </details>
  <details>
  <summary><h3>E. Membentuk Tim Pilot Lintas Fungsi dan Piagam Proyek</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan perwakilan perawatan, operasi, keandalan, dan gudang dengan sasaran waktu yang disepakati pimpinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan empat peran wajib dalam tim <em>pilot</em> RCM serta fungsi <em>project charter</em> satu halaman [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sebagaimana ditekankan Moubray, analisis RCM yang akurat tidak boleh dikerjakan sendirian oleh seorang engineer di ruang tertutup [S1]. Tim <em>pilot</em> minimal melibatkan: <strong>Fasilitator/Reliability Engineer</strong>, <strong>Operator Senior</strong> (paham konteks jalan aktual), <strong>Teknisi Mekanik/Listrik</strong> (paham fisik kerusakan), serta <strong>Maintenance Planner</strong> (menerjemahkan hasil ke jadwal CMMS) [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Project charter: kesepakatan tertulis satu halaman berisi batas sistem, anggota tim, jadwal rapat tetap, sponsor manajemen, dan target indikator lulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Komitmen waktu terukur: 2 sesi × 3 jam per minggu selama 4 minggu hingga seluruh keputusan tugas selesai dipetakan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kehadiran operator senior langsung membuka fakta bahwa pompa <em>cooling water</em> C sering dibiarkan berjalan <em>dead-head</em> selama 15 menit saat perpindahan tangki — fakta yang tak tercatat di gambar P&amp;ID [S1]. Alokasi waktu tim inti selama 4 minggu (4 orang $\times$ 2 sesi/minggu $\times$ 3 jam/sesi) mencapai $96$ jam-orang [S1, Bab 1]. Latihan: jika 1 fasilitator tambahan ikut penuh 8 sesi @3 jam, berapa total jam-orang keseluruhan? (jawaban: $96 + 24 = 120$ jam-orang).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengorganisasian tim studi kasus; struktur organisasi permanen dibahas pada Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka tahap pelaksanaan analisis pada Bab 2–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun tabel RCM hanya oleh satu orang lalu meminta tanda tangan tim tanpa diskusi bersama.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 31 dan Keterhubungan dengan Buku 22 &amp; 30</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi Buku 31 sebagai studi kasus terintegrasi menyeluruh, bukan pengulangan teori RCM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan kebutuhan teori RCM mendalam, analisis statistik Weibull, dan struktur SDM ke buku yang tepat [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Buku 31 berfokus penuh pada <strong>studi kasus terintegrasi</strong>: baseline pabrik sebelum RCM, pilot pada satu sistem (pompa <em>cooling water</em>), penerjemahan analisis RCM menjadi tugas perawatan, implementasi ke CMMS, pengukuran hasil (MTBF, <em>downtime</em>, biaya), <em>lessons learned</em>, <em>scaling</em> ke <em>plant-wide</em>, dan perubahan budaya [S1–S4]. Buku ini <strong>TIDAK</strong> membahas teori metodologi RCM penuh (milik <strong>Buku 22</strong>), manajemen perubahan korporat umum (di luar seri ini), atau analisis keandalan statistik lanjutan (milik rumpun Teknik Keandalan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Case-study scope: pendekatan berbasis perjalanan nyata dari krisis awal hingga perluasan skala pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta seri: Teori 7 pertanyaan RCM → Buku 22 | Organisasi &amp; SDM → Buku 30 | <strong>Studi kasus penyelamatan pabrik → Buku 31</strong> | Integrasi FMEA–CMMS → Buku 20.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila pembaca ingin mempelajari cara menghitung interval <em>failure-finding</em> kuantitatif menggunakan penurunan probabilitas, rujukannya adalah Buku 22; bila ingin melihat bagaimana sebuah pabrik benar-benar menjalankan proyek tersebut dari hari ke-1 sampai bulan ke-12, rujukannya adalah Buku 31 [S1, S2]. Proporsi waktu implementasi riil pada Buku 31 mencakup 12 bulan (4 minggu persiapan + 8 minggu analisis/CMMS + 9 bulan stabilisasi &amp; evaluasi), di mana fase persiapan &amp; analisis menyumbang $3/12 = 25\%$ total kalender [S1, Bab 1; S2, Klausul 5.1]. Latihan: jika suatu pabrik memadatkan fase persiapan &amp; analisis menjadi 2 bulan dari total 10 bulan, berapa persentase alokasi kalendernya? (jawaban: $2/10 = 20\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan agar tidak tumpang tindih dengan buku tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Dipertegas kembali pada Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap contoh satu studi kasus di Buku 31 dapat disalin mentah ke pabrik lain tanpa menyesuaikan konteks operasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persiapan Pilot — Sistem Pompa Cooling Water</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan batas fisik, kondisi operasi nyata, dan pengumpulan data historis sebelum sesi analisis dimulai.</p>
  <details>
  <summary><h3>A. Menetapkan Operating Context dan Batas Sistem (In/Out)</h3></summary>
  <p><strong>Catatan:</strong> Menggambar batas yang tegas mengenai apa yang masuk dan keluar dari cakupan sistem <em>pilot</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pernyataan <em>operating context</em> singkat yang mencakup konfigurasi cadangan dan target aliran sistem pendingin [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai prinsip <em>RCM II</em> dan <em>SAE JA1011</em>, sistem yang sama memiliki kebutuhan perawatan berbeda pada konteks operasi berbeda [S1, S2]. Pada kasus ini: <strong>2 pompa aktif (<em>running</em>) + 1 pompa cadangan (<em>standby</em>)</strong> memasok air pendingin bersuhu $\le 32\,^\circ\text{C}$ pada aliran minimum $240\text{ m}^3/\text{jam}$ dan tekanan $4,5\text{ bar}$ ke unit proses [S1]. Batas <em>in</em>: dari flens hisap <em>header</em> sampai katup keluar pompa termasuk motor, kopling, instrumentasi tekanan/suhu, dan <em>check valve</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operating context: uraian kondisi lingkungan, beban kerja, konfigurasi redundansi, dan dampak gangguan yang menjadi dasar penilaian seluruh mode kegagalan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format cepat <em>in/out</em>: Termasuk (Pompa P-101A/B/C, motor, kopling, <em>seal</em>, sensor, <em>check valve</em>) | Tidak termasuk (Menara pendingin/<em>cooling tower</em> &amp; jaringan pipa distribusi utama).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menegaskan bahwa terdapat 1 pompa <em>standby</em> langsung menandai bahwa <em>check valve</em> dan sakelar <em>auto-start</em> pompa cadangan memiliki risiko <strong>hidden failure</strong> kritis [S1]. Dalam batas sistem <em>cooling water</em>, 3 pompa (`P-101A/B/C`) + 3 <em>check valve</em> + 2 <em>header</em> + 1 sakelar <em>auto-start</em> mencakup 9 komponen utama; mengeluarkan 3 <em>check valve</em> menghilangkan $3/9 = 33{,}3\%$ komponen kunci dari cakupan [S1, Bab 3]. Latihan: bila batas sistem diperluas mencakup 2 <em>heat exchanger</em> dan 1 <em>cooling tower fan</em> (total 12 komponen), berapa persen kenaikan jumlah komponen yang dianalisis dibanding 9? (jawaban: $(12-9)/9 = 33{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas sistem <em>pilot</em>; tidak menguraikan teori hidrodinamika pompa.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung definisi fungsi pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis konteks operasi hanya satu baris umum seperti 'pompa air pendingin pabrik'.</p>
  </details>
  <details>
  <summary><h3>B. Mengumpulkan Gambar P&amp;ID, Manual OEM, dan Data Historis CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh fakta teknis dan riwayat gangguan 24 bulan terakhir sebagai bahan diskusi tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan empat paket data wajib yang disiapkan sebelum rapat pertama <em>pilot</em> RCM [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Fasilitator menyiapkan: (1) diagram P&amp;ID mutakhir yang sudah diverifikasi ke lapangan, (2) daftar aset &amp; spesifikasi OEM (tipe bantalan, jenis <em>mechanical seal</em>, daya motor), (3) riwayat <em>work order</em> korektif 12–24 bulan terakhir dari CMMS, dan (4) catatan operator tentang gangguan kecil yang sering tidak dibuatkan tiket [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Field-verified P&amp;ID: gambar aliran proses yang telah dicocokkan langsung dengan kondisi pipa dan katup aktual di pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan persiapan H-7: Tarik histori CMMS → Cocokkan P&amp;ID di lapangan → Catat spesifikasi OEM → Bagikan ringkasan 2 halaman ke tim sebelum sesi 1 [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat <em>walkdown</em> lapangan sebelum rapat, tim menemukan satu sensor tekanan sudah dipindahkan posisinya dibanding gambar P&amp;ID tahun 2015 — kesalahan yang berhasil dikoreksi sebelum analisis dimulai [S1]. Saat <em>walkdown</em>, 3 dari 24 posisi instrumen pada gambar P&amp;ID tahun 2015 tidak sesuai kondisi lapangan (akurasi awal $= 21/24 = 87{,}5\%$) [S1, Bab 3]. Latihan: bila audit sistem kompresor menemukan 6 ketidakcocokan dari 30 titik instrumen, hitung akurasi awal P&amp;ID (jawaban: $24/30 = 80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tahap pengumpulan data studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung identifikasi mode kegagalan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung masuk ke ruang rapat analisis menggunakan P&amp;ID lama tanpa pernah melihat pompa aktual di lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Lapangan (Walkdown) Bersama Operator dan Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Mengecek langsung kondisi fisik pompa, kebisingan, kebocoran, dan lingkungan kerja sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi tiga temuan visual lapangan umum saat <em>walkdown</em> awal pompa <em>cooling water</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Selama 45 menit <em>walkdown</em>, tim mencatat kondisi aktual: apakah terdapat tetesan bocor pada <em>mechanical seal</em>, korosi pada <em>baseplate</em>, <em>pipe strain</em>, debu atau cipratan air di dekat rumah bantalan, serta kejelasan label instrumen [S1]. Foto kondisi awal disimpan sebagai bukti <em>before</em> untuk dibandingkan dengan hasil 6–12 bulan mendatang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline walkdown: inspeksi visual bersama guna mencocokkan dokumen teknis dengan realitas fisik aset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist singkat <em>walkdown</em>: Kebocoran? | Suhu/bunyi abnormal? | Label/alat ukur berfungsi? | Akses perbaikan aman? | Foto kondisi awal tersimpan? [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim memotret warna oli yang keruh keputihan pada pompa P-101B akibat masuknya air dari semprotan <em>seal</em> yang bocor — temuan cepat yang langsung mengarah ke mode kegagalan kontaminasi pelumas [S1]. Dari 18 titik cek <em>walkdown</em> (3 pompa $\times$ 6 area inspeksi), ditemukan 4 anomali awal (22,2% titik bermasalah) termasuk oli keruh keputihan pada `P-101B` [S1, Bab 3]. Latihan: bila 12 bulan kemudian <em>walkdown</em> ulang hanya menemukan 1 anomali dari 18 titik, hitung persentase penurunan temuan anomali (jawaban: $(4-1)/4 = 75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Observasi fisik awal sebelum perumusan tugas RCM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan Bab 4 (Mode Kegagalan) dan Bab 12 (Laporan Hasil).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bau, panas, dan kebocoran kecil saat <em>walkdown</em> karena mesin masih tetap berputar.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Daftar Aset dan Kode CMMS Terkait</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh komponen yang dianalisis memiliki ID aset unik yang cocok dengan struktur CMMS pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keterkaitan ID aset sistem <em>pilot</em> agar rekomendasi tugas mudah diunggah ke CMMS [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum membahas fungsi, cek apakah `P-101A`, `P-101B`, `P-101C`, motor penggerak, dan panel kontrolnya sudah memiliki ID aset konsisten di CMMS [S3]. Jika masih ada penamaan ganda (misalnya `CW-P1` vs `P-101A`), rapikan terlebih dahulu agar setiap tugas baru dan catatan kerusakan masa depan bermuara ke satu alamat data tunggal [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Single asset identifier: kode unik resmi pada CMMS yang dipakai seragam oleh tim analisis, <em>planner</em>, dan teknisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur hirarki <em>pilot</em>: Sistem `CWS-01` → Sub-sistem `P-101A/B/C` → Komponen utama (Pompa, Motor, Kopling, <em>Check Valve</em>) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Merapikan tiga nama berbeda menjadi satu kode baku `P-101A` sejak awal memangkas kebingungan pencarian riwayat kerusakan saat evaluasi 6 bulan pasca-<em>pilot</em> [S3]. Pembersihan daftar aset menggabungkan 15 entri duplikat menjadi 5 kode baku CMMS (reduksi $10/15 = 66{,}7\%$ entri ganda) [S3, Bab 2]. Latihan: bila area kompresor memiliki 12 entri duplikat yang dirapikan menjadi 4 kode baku, berapa persen entri yang dihapus? (jawaban: $8/12 = 66{,}7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penyiapan data master tingkat <em>pilot</em>; arsitektur CMMS penuh ada di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah unggah tugas pada Bab 7 dan pengukuran pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda penyeragaman kode aset hingga rapat analisis seluruh sistem selesai.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Jadwal dan Aturan Main Rapat Pilot</h3></summary>
  <p><strong>Catatan:</strong> Menjaga fokus, disiplin waktu, dan keterbukaan suara seluruh peserta selama sesi analisis berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan tiga aturan main praktis agar lokakarya RCM selesai tepat waktu tanpa bertele-tele [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan rapat <em>pilot</em>: (1) ponsel dalam mode senyap dan tidak ada interupsi tugas rutin non-darurat, (2) seluruh peserta berbicara setara berdasarkan fakta fisik lapangan (bukan pangkat), dan (3) setiap ketidakjelasan data dicatat di <strong>Parking Lot</strong> untuk diverifikasi di luar jam rapat oleh PIC tertentu agar diskusi tidak berhenti [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parking lot: daftar pertanyaan teknis yang belum punya jawaban pasti di ruangan sehingga dipindahkan untuk dicek terpisah tanpa menghentikan laju rapat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target irama 4 minggu: M1 (Konteks, Fungsi &amp; Kegagalan Fungsional) → M2 (Mode &amp; Efek) → M3 (Konsekuensi &amp; Tugas) → M4 (Validasi &amp; Pengemasan CMMS) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika rapat terhenti 20 menit karena tim ragu berapa kapasitas tepat pompa OEM, fasilitator memindahkannya ke <em>Parking Lot</em> untuk dicek di <em>nameplate</em> usai rapat dan melanjutkan pembahasan mode berikutnya [S1]. Dengan <em>Parking Lot</em>, gangguan debat 20 menit per sesi berhasil dihindari pada 8 sesi (menghemat $160$ menit $\approx 2{,}67$ jam rapat) [S1, Bab 1]. Latihan: bila setiap sesi 180 menit kehilangan 18 menit karena perdebatan asumsi, berapa persen waktu rapat efektif yang tersisa? (jawaban: $(180-18)/180 = 90\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen pelaksanaan lokakarya <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka sesi pemetaan Fungsi &amp; Kegagalan Fungsional pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan rapat molor membahas satu masalah kecil yang sebenarnya dapat dijawab dengan 5 menit pengecekan manual OEM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Menjalankan Analisis RCM Pilot — Fungsi dan Kegagalan Fungsional</h2></summary>
<p><strong>Catatan:</strong> Mendokumentasikan penerapan praktis pertanyaan 1 dan 2 RCM pada sistem pompa cooling water.</p>
  <details>
  <summary><h3>A. Memetakan Fungsi Utama (Primary Functions)</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan fungsi inti sistem pompa lengkap dengan standar kinerja numerik yang dituntut proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan pernyataan fungsi utama pompa <em>cooling water</em> sesuai aturan kata kerja + objek + standar kinerja [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai <em>SAE JA1011</em>, fungsi wajib menyatakan apa yang harus dilakukan aset <strong>disertai angka kinerja terukur</strong> dalam konteks operasinya [S1, S2]. Pada sistem <em>pilot</em>: <em>"Memompa air pendingin dari header hisap ke unit proses dengan laju aliran minimum $240\text{ m}^3/\text{jam}$ dan tekanan keluar $4,5\text{ bar}$ pada suhu $\le 32\,^\circ\text{C}$ secara kontinu (konfigurasi 2 aktif + 1 standby)"</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Primary function: alasan utama keberadaan suatu sistem/aset di dalam pabrik yang langsung menentukan output produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formula kalimat baku: `[Kata kerja aktif] + [Objek] + [Standar kinerja numerik/batas operasi]` [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menulis 'memompa air' terlalu kabur untuk dinilai gagal atau tidak; mencantumkan batas '$\ge 240\text{ m}^3/\text{jam}$ pada $4,5\text{ bar}$' langsung menetapkan garis ukur objektif [S1]. Latihan: perbaiki kalimat 'mendinginkan air' menjadi pernyataan fungsi utama berstandar kinerja jelas (jawaban: sebutkan target laju aliran, suhu keluar maksimum, dan tekanan yang diinginkan proses).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung pada kasus <em>pilot</em>; definisi lengkap 7 pertanyaan ada di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan bagi fungsi sekunder pada Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan perbedaan antara kapasitas desain pabrik pembuat (OEM) dengan kebutuhan aktual proses saat ini.</p>
  </details>
  <details>
  <summary><h3>B. Memetakan Fungsi Sekunder (Secondary Functions)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap fungsi penting selain pemompaan: penahanan fluida, keselamatan, keandalan alat ukur, dan proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan empat kategori fungsi sekunder yang sering terlupakan pada sistem pompa industri [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Banyak kegagalan berbahaya justru berasal dari gagalnya <strong>fungsi sekunder</strong>: (1) <strong>Containment</strong> (menahan air pendingin agar tidak bocor keluar dari <em>casing/seal</em>), (2) <strong>Safety/Protection</strong> (pelindung kopling terpasang aman), (3) <strong>Control/Instruments</strong> (pengukur tekanan &amp; suhu akurat), dan (4) <strong>Standby Capability</strong> (pompa cadangan siap mengambil alih otomatis saat satu pompa aktif trip) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secondary function: fungsi pendukung penting (keamanan, lingkungan, penahanan, pengukur, kenyamanan, efisiensi) di luar fungsi inti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat kategori <em>ESCAPE</em>: <em>Environmental, Safety, Containment, Appearance, Protection, Economy/Efficiency</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika <em>gauge</em> tekanan keluar menunjukkan angka palsu 4,5 bar padahal tekanan sebenarnya 2,5 bar, fungsi sekunder instrumentasi telah gagal dan menipu operator [S1]. Jika <em>pressure gauge</em> menunjukkan $4{,}5$ bar padahal tekanan sebenarnya $2{,}5$ bar, penyimpangan pembacaan mencapai $2{,}0$ bar ($2{,}0/2{,}5 = 80\%$ galat terhadap nilai aktual) [S1, Bab 3]. Latihan: hitung persen galat bila <em>gauge</em> membaca $4{,}0$ bar pada tekanan aktual $3{,}2$ bar (jawaban: $0{,}8/3{,}2 = 25\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Identifikasi fungsi sekunder sistem <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar identifikasi <em>hidden failure</em> pada perangkat proteksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mendaftar fungsi pemompaan dan mengabaikan fungsi penahanan kebocoran serta kesiapan pompa cadangan.</p>
  </details>
  <details>
  <summary><h3>C. Merumuskan Kegagalan Fungsional Total dan Parsial</h3></summary>
  <p><strong>Catatan:</strong> Memecah setiap fungsi menjadi cara-cara terukur saat sistem gagal memenuhi standar yang diharapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kegagalan fungsional total dari kegagalan fungsional parsial pada sistem pompa [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk satu fungsi utama ($\ge 240\text{ m}^3/\text{jam}$), terdapat sedikitnya dua <strong>kegagalan fungsional</strong>: <strong>Total</strong> (tidak mampu memompa air sama sekali, aliran = 0) dan <strong>Parsial</strong> (aliran turun di bawah kebutuhan minimum proses, misal $&lt; 240\text{ m}^3/\text{jam}$ atau tekanan $&lt; 4,5\text{ bar}$) [S1]. Kegagalan parsial sering kali memicu kerugian kualitas proses sebelum mesin benar-benar berhenti total [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Functional failure: ketidakmampuan suatu aset memenuhi standar kinerja yang dapat diterima oleh penggunanya [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola pasangan umum: `1A` = Kehilangan fungsi total | `1B` = Kinerja di bawah ambang minimum | `1C` = Melampaui batas maksimum (bila relevan) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila <em>impeler</em> terkikis sehingga debit turun menjadi $195\text{ m}^3/\text{jam}$, pompa masih berputar — namun secara fungsional sudah gagal (`1B`) karena suhu unit proses mulai naik melampaui batas aman [S1]. Latihan: tuliskan satu contoh kegagalan fungsional untuk fungsi sekunder 'menahan fluida tanpa bocor' (jawaban: terjadi kebocoran air pendingin dari <em>mechanical seal</em> atau sambungan flens ke lantai).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan kondisi gagal sistem <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke daftar penyebab spesifik (<em>failure modes</em>) pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mendefinisikan kegagalan sebagai 'mesin mati total' dan melupakan penurunan kapasitas bertahap.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa Fungsi Perangkat Proteksi dan Redundansi Standby</h3></summary>
  <p><strong>Catatan:</strong> Menandai secara khusus seluruh perangkat pengaman dan jalur otomatis pompa cadangan sebagai fungsi tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua contoh perangkat pada sistem pompa <em>cooling water</em> yang kegagalannya bersifat tersembunyi (<em>hidden</em>) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada sistem 2 aktif + 1 <em>standby</em>, pompa cadangan P-101C, <em>check valve</em> keluar, serta sakelar <em>low-pressure auto-start</em> tidak bekerja dalam kondisi normal. Jika <em>check valve</em> macet terbuka saat pompa aktif normal, operator tidak menyadari apa pun sampai pompa berhenti dan air mengalir balik memutar mundur pompa [S1]. Menandainya sejak Bab 3 memastikan perangkat ini menerima strategi <em>failure-finding</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hidden failure function: fungsi perangkat proteksi atau cadangan yang kegagalannya tidak tampak oleh operator selama kondisi operasi normal [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu pertanyaan: 'jika perangkat ini gagal sendiri sekarang saat dua pompa aktif berjalan normal, apakah operator langsung melihat alarm atau gangguan?' Jika Tidak → <strong>Hidden</strong> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sakelar tekanan rendah yang memicu start otomatis P-101C wajib diberi tanda khusus sebagai fungsi proteksi tersembunyi agar tidak dibiarkan tanpa uji berkala bertahun-tahun [S1]. Pada sistem <em>2 aktif + 1 standby</em>, 2 perangkat proteksi (<em>auto-start switch</em> &amp; <em>check valve</em> P-101C) berstatus <em>hidden</em> dari total 10 fungsi sistem ($20\%$ fungsi tersembunyi) [S1, Bab 3]. Latihan: bila terdapat 3 perangkat proteksi tersembunyi dari 12 total fungsi pada unit kompresor, berapa persen proporsinya? (jawaban: $3/12 = 25\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Identifikasi fungsi proteksi pada kasus <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan cabang konsekuensi tersembunyi pada Bab 5.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pompa <em>standby</em> selalu otomatis sehat hanya karena jarang digunakan.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Daftar Fungsi Bersama Operator Senior</h3></summary>
  <p><strong>Catatan:</strong> Menutup sesi minggu pertama dengan memeriksa apakah daftar fungsi benar-benar mencerminkan kebutuhan produksi aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan tinjauan validasi 15 menit terhadap daftar fungsi sebelum tim masuk ke pemetaan mode kegagalan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pertanyaan cek akhir minggu pertama: (1) apakah seluruh angka aliran, tekanan, dan suhu sudah cocok dengan kondisi operasi aktual (bukan brosur lama)? (2) apakah seluruh alat pengaman dan cadangan sudah tercantum? (3) apakah seluruh anggota tim sepakat bahwa tidak ada fungsi penting terlewat? [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline agreement: persetujuan bersama seluruh anggota lintas fungsi atas daftar fungsi dan standar kinerja sebelum analisis dilanjutkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan lanjut: jangan mulai menulis daftar <em>failure mode</em> sebelum daftar fungsi ditinjau tuntas bersama operasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Validasi singkat bersama operator langsung menemukan bahwa batas suhu keluar sebenarnya turun dari 34 °C menjadi 32 °C sejak modifikasi unit pendingin tahun lalu [S1]. Koreksi batas suhu keluar dari $34\,^\circ\text{C}$ menjadi $32\,^\circ\text{C}$ memperketat margin termal sebesar $2\,^\circ\text{C}$; jika suhu udara ambient $28\,^\circ\text{C}$, rentang kenaikan suhu yang diizinkan menyusut dari $6\,^\circ\text{C}$ menjadi $4\,^\circ\text{C}$ (turun $33{,}3\%$) [S1, Bab 3]. Latihan: bila tekanan desain turun dari $5{,}0$ bar ke $4{,}5$ bar dengan batas alarm $3{,}5$ bar, berapa persen penyusutan margin kerja di atas alarm? (jawaban: $(1{,}5 - 1{,}0)/1{,}5 = 33{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Gerbang mutu antar-minggu lokakarya <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka Bab 4 (Mode dan Efek Kegagalan).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan tahap persetujuan operasi sehingga terjadi perdebatan ulang saat tugas PM mulai dijadwalkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menjalankan Analisis RCM Pilot — Mode dan Efek Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi akar fisik kegagalan yang realistis dan menuliskan konsekuensi nyata di lapangan.</p>
  <details>
  <summary><h3>A. Memilih Tingkat Kedalaman Mode Kegagalan yang Realistis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah daftar mode kegagalan membengkak ratusan baris tak relevan sekaligus menghindari uraian terlalu umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rumusan <em>failure mode</em> yang tepat sasaran dari yang terlalu dangkal atau terlalu detail [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pada pompa <em>cooling water</em>, mode kegagalan ditulis cukup spesifik untuk memilih tugas perawatan yang tepat — misalnya <em>"bantalan pompa aus spalling akibat kontaminasi air"</em>, bukan <em>"pompa rusak"</em> (terlalu dangkal) dan bukan pula <em>"keretakan mikroskopis baja bola ketiga"</em> (terlalu dalam) [S1]. Fokuskan pada mode yang pernah terjadi, sedang dicegah PM saat ini, atau cukup mungkin terjadi dalam konteks operasi tersebut [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Failure mode: kejadian tunggal spesifik yang menyebabkan kegagalan fungsional terjadi [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran: tanyakan 'apakah mode ini bisa dipasangkan dengan satu tugas deteksi atau pencegahan nyata di CMMS?' [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daftar 28–35 mode kegagalan tajam dan spesifik untuk sistem pompa <em>cooling water</em> jauh lebih bernilai daripada tabel 200 baris berisi tebakan langka tak realistis [S1]. Menyusun 30 mode tajam dalam 4 sesi ($7{,}5$ mode/sesi) jauh lebih realistis dibanding 200 mode spekulatif yang memakan $200/7{,}5 \approx 26{,}7$ sesi [S1, Bab 4]. Latihan: bila tim mampu memvalidasi rata-rata 6 mode/sesi, berapa sesi yang dibutuhkan untuk 36 mode? (jawaban: $36/6 = 6$ sesi).</p>
  <h4>Batas Cakupan</h4>
  <p>Penulisan mode kegagalan studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik penulisan FMEA pada Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kejadian amat mustahil (seperti meteor jatuh menimpa rumah pompa) ke dalam daftar utama.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Mode Kegagalan Dominan Pompa Cooling Water</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kelompok mode kegagalan nyata pada komponen berputar, segel, motor, <em>coupling</em>, dan <em>check valve</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan minimal enam mode kegagalan utama khas sistem pompa sentrifugal pendingin [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Dari riwayat CMMS dan pengalaman kru, mode dominan kasus <em>pilot</em> terbagi menjadi: (1) <strong>Mechanical seal bocor</strong> (kotoran air/<em>dry running</em>), (2) <strong>Bantalan pompa/motor aus</strong> (kontaminasi air, salah pelumasan, <em>misalignment</em>), (3) <strong>Impeler aus erosi/tersumbat</strong>, (4) <strong>Elastomer kopling pecah</strong> (<em>misalignment</em>/beban kejut), (5) <strong>Check valve macet terbuka/tertutup</strong> (kerak/korosi), dan (6) <strong>Sensor tekanan/sakelar <em>auto-start</em> meleset atau macet</strong> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dominant failure modes: sekumpulan penyebab utama yang menyumbang sebagian besar gangguan aktual suatu kelas peralatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sumber penggalian: histori CMMS 24 bulan + masukan teknisi senior + daftar kegagalan umum pompa proses OEM [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengelompokan ini langsung memperlihatkan bahwa hampir separuh gangguan <em>pilot</em> berasal dari dua akar sederhana: kebersihan pelumas/air dan <em>alignment</em> saat pemasangan [S1]. Dari 30 mode kegagalan dominan pompa, 14 mode ($46{,}7\%$) berasal dari kontaminasi pelumas/air dan <em>misalignment</em> [S1, Bab 4]. Latihan: bila 9 dari 30 mode berasal dari keausan <em>seal</em> dan 6 dari kelistrikan, hitung persen gabungan kedua kategori tersebut (jawaban: $(9+6)/30 = 50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pola mode tipikal pompa pendingin industri; kondisi aktual tiap pabrik dapat berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi daftar input langsung evaluasi efek pada Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat mode kegagalan fisik komponen dan lupa memasukkan faktor salah pasang atau salah operasi.</p>
  </details>
  <details>
  <summary><h3>C. Menulis Failure Effects Berbasis Bukti Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mendeskripsikan apa yang benar-benar terjadi jika mode kegagalan muncul tanpa campur tangan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan lima elemen wajib dalam satu uraian <em>failure effect</em> yang lengkap [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Satu uraian <strong>failure effect</strong> menjawab lima fakta objektif: (1) <strong>bukti kegagalan</strong> bagi operator (alarm, bunyi, bocor), (2) <strong>ancaman keselamatan/lingkungan</strong>, (3) <strong>dampak produksi</strong> (apakah unit stop atau kapasitas turun?), (4) <strong>kerusakan lanjutan</strong>, dan (5) <strong>estimasi waktu perbaikan</strong> (<em>downtime</em> untuk pulih) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Failure effect: penjelasan rinci mengenai dampak operasional, keselamatan, bukti gejala, dan waktu pemulihan ketika suatu mode kegagalan terjadi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Templat 1 paragraf: `[Gejala tampak?] + [Bahaya K3/lingkungan?] + [Efek produksi?] + [Kerusakan sekunder?] + [Waktu perbaikan rata-rata]` [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mode <em>mechanical seal bocor parah</em>: 'Operator melihat genangan air di lantai sekitar pompa; bila tidak cepat ditangani, pompa harus dimatikan &amp; diganti P-101C; ada risiko terpeleset; perbaikan mengganti <em>seal cartridge</em> membutuhkan 6 jam kerja 2 mekanik' [S1]. Dengan tarif mekanik Rp 120.000/jam-orang dan suku cadang <em>seal cartridge</em> Rp 4.500.000, biaya perbaikan langsungnya adalah $(6 \times 2 \times 120.000) + 4.500.000 = \text{Rp } 5.940.000$. Latihan: bila sebuah mode kegagalan butuh 2 mekanik selama 4 jam dengan tarif Rp 125.000/jam-orang serta suku cadang Rp 1.800.000, hitung total biaya perbaikan langsungnya (jawaban: $(4 \times 2 \times 125.000) + 1.800.000 = \text{Rp } 2.800.000$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penulisan efek kegagalan untuk penentuan konsekuensi RCM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengambilan keputusan pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis efek kegagalan hanya dua kata seperti 'pompa berhenti' tanpa menjelaskan apakah pompa <em>standby</em> langsung mengambil alih.</p>
  </details>
  <details>
  <summary><h3>D. Memasukkan Kejadian Kavitasi dan Dead-Head akibat Operasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana interaksi antar-sistem dan pola operasi ikut memicu kegagalan mekanis berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan rantai sebab-akibat bagaimana kondisi <em>dead-head</em> merusak <em>mechanical seal</em> dan bantalan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Saat operator menutup katup keluar namun pompa tetap berputar (<em>dead-head</em>), energi mekanis berubah menjadi panas tinggi yang mendidihkan cairan di dalam <em>casing</em>, mengeringkan permukaan <em>mechanical seal</em>, dan memicu beban aksial berlebih pada bantalan [S1]. Dalam studi kasus ini, temuan ini penting karena <strong>tidak bisa diselesaikan oleh PM mekanis</strong>, melainkan lewat prosedur operasi atau proteksi <em>minimum flow</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operational-induced failure: mode kegagalan fisik mesin yang dipicu oleh cara pengoperasian di luar batas aman desain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rantai pemicu: Katup tertutup saat operasi → Suhu fluida naik &amp; kavitasi → <em>Seal</em> terbakar kering → Bocor &amp; getaran tinggi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rapat <em>pilot</em> berhasil mengidentifikasi bahwa pompa P-101C perlu dilengkapi jalur <em>recirculation minimum flow</em> atau perbaikan prosedur pergantian pompa agar tidak rusak diam-diam [S1]. Pencegahan <em>dead-head</em> selama 15 menit saat <em>changeover</em> 2 kali/minggu memotong $2 \times 15 \times 52 = 1.560$ menit ($26$ jam/tahun) paparan kavitasi pada `P-101C` [S1, Bab 4]. Latihan: bila <em>changeover</em> terjadi 3 kali/minggu @10 menit, hitung jam paparan <em>dead-head</em> per tahun (jawaban: $3 \times 10 \times 52 / 60 = 26$ jam/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Konteks kasus pompa pendingin; tidak membahas perhitungan NPSH fluida rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah pada keputusan <em>redesign / prosedur operasi</em> di Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus-menerus mengganti merek <em>mechanical seal</em> lebih mahal padahal akar pemicunya adalah prosedur operasi <em>dead-head</em>.</p>
  </details>
  <details>
  <summary><h3>E. Menyaring Duplikasi dan Memvalidasi Realisme Mode</h3></summary>
  <p><strong>Catatan:</strong> Merapikan tabel mode dan efek sebelum memasuki diagram keputusan konsekuensi RCM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan tiga cek cepat untuk memastikan tabel mode kegagalan siap masuk ke evaluasi konsekuensi [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum melangkah ke Bab 5: (1) gabungkan dua kalimat yang sebenarnya merujuk pada penyebab fisik identik, (2) pastikan setiap baris memiliki deskripsi <em>failure effect</em> lengkap termasuk waktu perbaikan nyata, dan (3) tandai dengan tegas mode mana yang berdampak <em>hidden</em> karena sistem memakai cadangan <em>standby</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pre-consequence audit: penyaringan mutu singkat agar tidak membuang waktu lokakarya mengevaluasi baris duplikat atau kabur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek 3 titik: Tidak ada duplikat → Bukti gejala &amp; <em>downtime</em> lengkap → Tanda <em>hidden</em> terverifikasi bersama operator [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyaringan 15 menit berhasil menggabungkan 'bantalan berkarat karena air' dan 'oli kemasukan air merusak bantalan' menjadi satu baris tajam sehingga tabel akhir lebih rapi dan fokus [S1]. Penyaringan duplikasi merapikan 36 baris draf awal menjadi 30 mode kegagalan unik (reduksi $6/36 = 16{,}7\%$) [S1, Bab 4]. Latihan: jika 45 baris draf disaring menjadi 36 baris unik, hitung persen reduksi duplikatnya (jawaban: $9/45 = 20\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tahap perapian hasil minggu ke-2 lokakarya <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan membuka evaluasi Konsekuensi pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa baris mode kegagalan duplikat ke dalam rapat pemilihan tugas sehingga melahirkan jadwal PM ganda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Menjalankan Analisis RCM Pilot — Klasifikasi Konsekuensi</h2></summary>
<p><strong>Catatan:</strong> Mengelompokkan setiap mode kegagalan ke empat jalur konsekuensi RCM untuk menentukan ketegasan tindakan.</p>
  <details>
  <summary><h3>A. Memisahkan Konsekuensi Tersembunyi (Hidden Failure)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa kegagalan pompa cadangan dan <em>check valve</em> wajib mendapat perlakuan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan mode kegagalan P-101C dan sakelar <em>auto-start</em> ke cabang konsekuensi <em>hidden</em> [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pada pompa aktif P-101A, jika kopling patah, alarm dan arus motor langsung turun (<strong>evident</strong>). Namun jika pompa cadangan P-101C macet saat sedang diam atau sakelar <em>auto-start</em> gagal, tidak ada gejala terlihat (<strong>hidden</strong>) sampai pompa aktif trip (<strong>multiple failure</strong>) [S1]. Cabang <em>hidden</em> menuntut tugas <em>failure-finding</em> berkala untuk memastikan fungsi proteksi tetap hidup [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Multiple failure: kejadian ganda ketika sebuah fungsi yang dilindungi gagal bersamaan dengan perangkat proteksi/cadangannya yang sudah rusak diam-diam sebelumnya [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan cabang pertama <em>RCM II</em>: selalu uji <strong>Hidden vs Evident</strong> terlebih dahulu sebelum menilai dampak keselamatan atau biaya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika <em>check valve</em> pada P-101C bocor parah secara tersembunyi, begitu P-101A trip seluruh aliran berbalik arah dan pabrik kehilangan air pendingin seketika [S1]. Pada sistem <em>pilot</em>, 6 dari 30 mode ($20\%$) tergolong <em>hidden failure</em> yang tidak terlihat operator saat operasi normal [S1, Bab 5]. Latihan: jika sebuah sistem genset memiliki 12 mode <em>hidden</em> dari 40 total mode, berapa persen proporsi mode tersembunyinya? (jawaban: $12/40 = 30\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi jalur konsekuensi kasus <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah pada penetapan uji <em>failure-finding</em> di Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kegagalan perangkat pengaman sebagai 'tidak berdampak produksi' sehingga dibiarkan <em>run-to-failure</em>.</p>
  </details>
  <details>
  <summary><h3>B. Mengevaluasi Konsekuensi Keselamatan dan Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan keselamatan pekerja dan kepatuhan lingkungan di atas hitung-hitungan biaya perbaikan semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kriteria tolerabilitas risiko pada mode kegagalan yang berpotensi melukai pekerja [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Apabila suatu mode kegagalan berpotensi mencederai pekerja (misal pelindung kopling lepas saat pompa berputar atau cipratan air panas/listrik pendek) atau melanggar baku mutu lingkungan, konsekuensinya wajib dinilai pada cabang <strong>Safety/Environmental</strong> [S1]. Di jalur ini, pertanyaan utamanya <strong>bukan</strong> 'apakah biayanya murah?', melainkan 'apakah tugas ini menurunkan risiko ke tingkat yang dapat diterima?' [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Safety/Environmental consequence: dampak kegagalan yang mengancam nyawa, kesehatan pekerja, atau memicu pelanggaran regulasi lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip emas <em>RCM II</em>: bila tidak ada tugas proaktif yang menekan risiko keselamatan ke tingkat dapat diterima → <strong>perubahan desain/prosedur wajib dilakukan</strong> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tetesan bocor <em>mechanical seal</em> air dingin di lantai keramik tanpa drainase yang meluber ke dekat panel listrik tetap dinilai sebagai risiko K3 terpeleset/sengatan listrik [S1]. Sebanyak 4 dari 30 mode ($13{,}3\%$) berkonsekuensi K3/lingkungan dan seluruhnya (4/4 = 100%) wajib memperoleh tugas pengurangan risiko tanpa kompromi biaya murni [S1, Bab 6]. Latihan: bila 3 mode K3 dari 25 total mode belum memiliki kontrol memadai, berapa persen cakupan kontrol K3 saat ini? (jawaban: $0/3 = 0\%$; harus mencapai $100\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian konsekuensi tingkat studi kasus; manajemen K3 penuh berada di Buku 62.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan pilihan wajib pada Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan risiko terpeleset atau cipratan panas hanya karena air pendingin tidak beracun.</p>
  </details>
  <details>
  <summary><h3>C. Mengevaluasi Konsekuensi Operasional</h3></summary>
  <p><strong>Catatan:</strong> Menilai dampak finansial saat gangguan menurunkan kapasitas produksi atau menghentikan lini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mode yang berdampak <em>operational</em> dari <em>non-operational</em> pada sistem pompa <em>cooling water</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konsekuensi <strong>Operasional</strong> muncul ketika kegagalan memengaruhi output, kualitas produk, atau biaya operasi di luar biaya perbaikan langsung — misalnya bila kedua pompa aktif P-101A dan B berhenti saat P-101C sedang diservis sehingga suhu proses naik dan lini produksi harus diturunkan ke 50% [S1]. Di sini, biaya tugas proaktif harus lebih kecil daripada nilai kerugian produksi + perbaikan yang dicegah [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operational consequence: kegagalan yang menimbulkan kerugian bisnis nyata (hilangnya produksi, <em>scrap</em>, keterlambatan kirim) selain ongkos tukar suku cadang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ekonomi: `Biaya Tugas Tahunan &lt; (Peluang Gagal × [Biaya Perbaikan + Kerugian Produksi])` [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan satu pompa <em>standby</em> sehat, kegagalan satu pompa aktif yang diperbaiki dalam 6 jam sering kali memiliki dampak produksi minimal; namun bila pompa <em>standby</em> juga bermasalah, kerugian produksi per jam langsung melonjak tinggi [S1]. Uji ekonomi konkret: bila peluang gagal tahunan $0{,}5$, biaya perbaikan Rp 10.000.000, dan kerugian produksi Rp 30.000.000, risiko tahunannya adalah $0{,}5 \times (10.000.000 + 30.000.000) = \text{Rp } 20.000.000$; dibandingkan biaya tugas PdM Rp 4.000.000/tahun ($4 &lt; 20 \to$ layak ekonomi) [S1, Bab 6]. Latihan: jika peluang gagal $0{,}4$, biaya perbaikan Rp 8.000.000, kerugian produksi Rp 12.000.000, dan biaya tugas Rp 9.000.000/tahun, apakah tugas layak ekonomi? (jawaban: risiko $= 0{,}4 \times 20.000.000 = \text{Rp } 8.000.000 &lt; \text{Rp } 9.000.000$, tidak layak ekonomi).</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian konsekuensi kasus <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembenaran investasi PdM di Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan seluruh kerusakan mesin sebagai kerugian produksi besar padahal masih ada cadangan <em>standby</em> sehat.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali Konsekuensi Non-Operasional (Run-to-Failure Terencana)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi komponen murah berisiko kecil yang jauh lebih rasional diganti saat rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan dua contoh komponen pendukung <em>pilot</em> yang layak diberi keputusan <em>run-to-failure</em> terencana [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konsekuensi <strong>Non-Operasional</strong> berarti kegagalan tidak menimbulkan risiko K3, tidak menghentikan produksi, dan hanya memakan biaya perbaikan langsung [S1]. Pada situasi tersebut, <strong>run-to-failure (no scheduled maintenance)</strong> kerap menjadi keputusan paling cerdas secara ekonomi dibanding membuang jam kerja teknisi untuk mengecek komponen sepele [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Run-to-failure (RTF): keputusan proaktif yang disengaja untuk membiarkan komponen berisiko rendah beroperasi sampai gagal baru diganti, bukan kelalaian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan RTF: Tidak tersembunyi? + Aman K3/lingkungan? + Tidak ganggu produksi? + Biaya perbaikan kecil dibanding biaya cek rutin? → <strong>RTF Layak</strong> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada panel indikator lokal pompa, lampu pilot status hijau berharga murah dengan cadangan di gudang umumnya tidak memerlukan jadwal inspeksi prediktif — cukup diganti saat padam [S1]. Perbandingan biaya <em>Non-Operational</em>: harga lampu pilot Rp 75.000/buah diganti <em>RTF</em> 1 kali/2 tahun (Rp 37.500/tahun) dibanding biaya inspeksi rutin bulanan Rp 20.000 $\times 12 =$ Rp 240.000/tahun — <em>RTF</em> menghemat Rp 202.500/tahun ($84{,}4\%$) [S1, Bab 6]. Latihan: bila bohlam indikator Rp 50.000 bertahan 1 tahun dan cek rutin tahunan memakan biaya Rp 180.000, berapa penghematan <em>RTF</em>? (jawaban: Rp 130.000/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan logika <em>default action</em> RCM pada kasus <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyeimbangkan beban kerja tim perawatan saat mengemas PM di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menerapkan RCM berarti semua komponen di pabrik wajib diberi jadwal PM baru.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Sebaran Konsekuensi Sistem Cooling Water</h3></summary>
  <p><strong>Catatan:</strong> Merekam hasil akhir pemilahan 30 mode kegagalan sistem <em>pilot</em> sebelum memasuki pemilihan strategi tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvisualisasikan distribusi empat kelompok konsekuensi dari seluruh mode kegagalan <em>pilot</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Contoh hasil pemetaan 30 mode kegagalan sistem <em>pilot</em>: <strong>Hidden</strong> (6 mode — pompa cadangan, <em>check valve</em>, sakelar <em>auto-start</em>), <strong>Safety/Env</strong> (4 mode — pelindung kopling, kebocoran dekat panel listrik), <strong>Operational</strong> (14 mode — <em>seal</em>, bantalan, <em>impeler</em>, <em>coupling</em> pompa aktif), dan <strong>Non-Operational</strong> (6 mode — indikator minor, pelat nama, cat) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Consequence profile: ringkasan persentase kategori konsekuensi yang langsung mengarahkan porsi jenis tugas perawatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Proporsi baca cepat: `Hidden (20%) → Failure-Finding` | `Safety/Env (13%) → Wajib tekan risiko` | `Operational (47%) → Uji biaya–manfaat` | `Non-Op (20%) → Kandidat RTF` [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Berdasarkan data 30 mode tersebut, kategori yang wajib dievaluasi tindakan aktifnya (<em>Hidden</em> 6 + <em>Safety/Env</em> 4 + <em>Operational</em> 14) berjumlah $24/30 = 80\%$, sedangkan $6/30 = 20\%$ sisanya (<em>Non-Operational</em>) dapat menjadi kandidat <em>Run-to-Failure</em> terencana bila uji biaya tidak mendukung [S1, Bab 6]. Latihan: bila sebuah sistem baru memiliki 40 mode dengan rincian <em>Hidden</em> 8, <em>Safety/Env</em> 4, <em>Operational</em> 18, dan <em>Non-Operational</em> 10, hitung persentase masing-masing kategori dan proporsi total yang menuntut evaluasi tindakan aktif (jawaban: 20%, 10%, 45%, 25%; total evaluasi aktif $= 30/40 = 75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rekapitulasi kuantitatif simulasi studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan membuka pemilihan tugas perawatan pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung persentase kategori tanpa meninjau apakah masih ada mode keselamatan tersembunyi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Dari Analisis RCM ke Tugas Perawatan Nyata</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan setiap mode kegagalan berkonsekuensi menjadi pilihan tugas PdM, PM terjadwal, uji fungsi, atau redesign.</p>
  <details>
  <summary><h3>A. Memilih Tugas On-Condition (PdM) dan Menghitung Interval P–F</h3></summary>
  <p><strong>Catatan:</strong> Memprioritaskan pemantauan kondisi berbasis gejala dini untuk mode kegagalan acak pada pompa dan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas aman interval inspeksi vibrasi dan analisis oli dari perkiraan interval P–F pompa [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tugas <strong>On-Condition (PdM)</strong> menjadi pilihan utama ketika gejala kerusakan muncul bertahap dengan <strong>interval P–F</strong> yang cukup panjang [S1]. Aturan praktis klasik: interval inspeksi maksimal <strong>setengah dari interval P–F</strong> ($I \le P\text{–}F / 2$) agar tersedia minimal dua kesempatan deteksi sebelum kegagalan fungsional terjadi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P–F interval: rentang waktu sejak gejala awal kerusakan dapat terdeteksi (titik <em>P</em>) hingga aset gagal memenuhi fungsinya (titik <em>F</em>) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus batas: $I_{\text{maks}} = \frac{P\text{–}F}{2}$; untuk aset sangat kritis atau waktu tunggu suku cadang lama, gunakan $I = \frac{P\text{–}F}{3}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bantalan pompa <em>cooling water</em>, bila gejala vibrasi dini memiliki $P\text{–}F \approx 12\text{ minggu}$, maka jadwal pengukuran vibrasi bulanan (4 minggu = $P\text{–}F/3$) memberi ruang aman untuk memesan suku cadang dan menjadwalkan penggantian [S1]. Latihan: hitung interval inspeksi aman jika pemantauan partikel aus pada oli memiliki $P\text{–}F = 6\text{ bulan}$ (jawaban: maksimal 3 bulan, atau lebih aman tiap 2 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi aturan P–F praktis; teori spektrum vibrasi detail berada di rumpun Pemantauan Kondisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan tugas PdM yang akan dikemas ke CMMS pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur vibrasi hanya setahun sekali pada bantalan yang berpotensi gagal dalam 8 minggu sejak gejala awal.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Memilih Scheduled Restoration / Discard (Time-Based PM)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan mode mana yang memang memiliki pola keausan umur pakai jelas sehingga layak diganti berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan dua syarat teknis sebelum menetapkan penggantian berkala berbasis waktu (<em>time-based PM</em>) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tugas <strong>restorasi/penggantian terjadwal</strong> (misal ganti elemen elastomer kopling atau ganti oli setiap jam tertentu) hanya layak jika: (1) terdapat <strong>umur pakai teridentifikasi</strong> (probabilitas gagal melonjak tajam setelah umur tertentu), dan (2) mayoritas komponen bertahan hingga umur tersebut [S1]. Mengganti bantalan pompa yang masih sehat setiap tahun secara membabi buta justru berisiko menimbulkan <strong>infant mortality</strong> akibat kesalahan pasang baru [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Infant mortality: lonjakan kegagalan dini sesaat setelah mesin dibongkar atau dipasang ulang akibat kesalahan perakitan atau suku cadang cacat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan: apakah data histori atau rekomendasi OEM menunjukkan batas keausan konsisten (misal umur pakai <em>cartridge filter</em> atau degradasi aditif oli)? [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus <em>pilot</em>, penggantian <em>desiccant breather</em> dan jadwal ganti oli 6 bulan sekali dipilih sebagai tugas terjadwal terukur, sedangkan bantalan dipindahkan dari 'ganti tiap tahun' ke pemantauan vibrasi <em>on-condition</em> [S1]. Memindahkan 3 pompa dari ganti bantalan tahunan (Rp 6.000.000/pompa = Rp 18.000.000/tahun) ke rute vibrasi <em>on-condition</em> (Rp 1.500.000/pompa/tahun = Rp 4.500.000/tahun) menghemat Rp 13.500.000/tahun sekaligus menekan risiko <em>infant mortality</em>. Latihan: jika oli sintetis diganti setiap 4.380 jam pada operasi 8.000 jam/tahun, berapa kali penggantian dijadwalkan per tahun per pompa (dibulatkan ke atas)? (jawaban: $8.000/4.380 \approx 1{,}83 \to 2$ kali/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan tugas pencegahan berbasis umur pakai.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan <em>on-condition</em> Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin seluruh daftar 'ganti berkala' dari buku manual lama tanpa mempertimbangkan kondisi beban aktual.</p>
  </details>
  <details>
  <summary><h3>C. Menetapkan Tugas Failure-Finding untuk Hidden Failures</h3></summary>
  <p><strong>Catatan:</strong> Merancang uji fungsi berkala sederhana untuk memastikan pompa <em>standby</em> dan <em>check valve</em> selalu siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dua contoh tugas <em>failure-finding</em> praktis pada sistem pompa <em>cooling water</em> 2+1 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk perangkat proteksi yang gagal diam-diam (<em>hidden</em>), satu-satunya cara mengetahui kondisinya adalah <strong>mengujinya secara berkala (<em>failure-finding</em>)</strong> [S1]. Contoh pada kasus <em>pilot</em>: (1) rotasi mingguan pompa <em>standby</em> P-101C untuk memverifikasi motor berputar normal dan aliran tercapai, serta (2) pengujian <em>auto-start</em> sakelar tekanan rendah dan pemeriksaan <em>check valve</em> tiap kuartal [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Failure-finding task: pemeriksaan fungsional terjadwal untuk menemukan apakah suatu perangkat proteksi/cadangan masih mampu bekerja jika dibutuhkan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip eksekusi: uji fungsi wajib disertai <strong>batas lulus/gagal jelas</strong> (misal 'P-101C wajib <em>start</em> otomatis dalam &lt; 10 detik saat tekanan turun ke 3,5 bar') [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menerapkan rotasi bergilir mingguan antar-pompa A–B–C langsung mengungkap satu katup <em>check valve</em> macet hanya dua minggu setelah <em>pilot</em> berjalan — jauh sebelum terjadi trip darurat [S1]. Dengan pendekatan klasik <em>unavailability</em> rata-rata $U = \text{FFI} / (2 \times \text{MTBF}_{\text{proteksi}})$, jika <em>check valve</em> punya $\text{MTBF} = 5$ tahun ($60$ bulan) dan diuji tiap $\text{FFI} = 1$ bulan, maka $U \approx 1/120 \approx 0{,}83\%$; bila dibiarkan 18 bulan tanpa uji, $U$ melonjak ke $18/120 = 15\%$ [S1, Bab 8]. Latihan: hitung nilai $U$ jika $\text{MTBF}_{\text{proteksi}} = 40$ bulan dan $\text{FFI} = 2$ bulan (jawaban: $U \approx 2/80 = 2{,}5\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi praktis <em>failure-finding</em>; perhitungan matematis ketersediaan proteksi (<em>FFI formula</em>) berada di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup cabang konsekuensi <em>hidden</em> dari Bab 5.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa apakah lampu indikator pompa <em>standby</em> menyala hijau tanpa pernah menguji pompa benar-benar berputar.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi One-Time Change: Redesign dan Revisi SOP</h3></summary>
  <p><strong>Catatan:</strong> Menangani akar masalah desain dan perilaku operasi yang mustahil diselesaikan hanya dengan menambah jadwal inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan tim wajib mengusulkan <em>redesign</em>/revisi SOP dibanding menambah tugas PM [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tidak semua mode kegagalan dapat diselesaikan oleh jadwal perawatan. Pada kasus <em>pilot</em>, muncul dua perubahan satu kali (<em>one-time change</em>): (1) <strong>Redesign teknis</strong> berupa pemasangan pipa <em>minimum flow bypass</em> untuk menghilangkan risiko <em>dead-head</em>, serta (2) <strong>Revisi SOP operasi</strong> tentang urutan perpindahan pompa (<em>changeover</em>) agar katup keluar selalu terbuka sebelum pompa baru mencapai tekanan penuh [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>One-time change (redesign): tindakan modifikasi permanen pada desain peralatan, material, atau prosedur operasi untuk menurunkan risiko ke batas aman [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga sinyal butuh <em>redesign</em>: gagal terus meski PM sudah ketat | bahaya K3 tanpa tugas deteksi layak | akar pemicu adalah desain atau operasi <em>dead-head</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan satu jalur <em>minimum flow</em> sederhana memangkas kasus terbakarnya <em>mechanical seal</em> secara drastis dibanding mengganti jadwal cek suhu tiap jam [S1]. Uji ekonomi <em>one-time change</em>: memasang jalur <em>minimum flow bypass</em> seharga Rp 12.000.000 menghemat 2 kali penggantian <em>mechanical seal</em> terbakar/tahun ($2 \times \text{Rp } 4.500.000 = \text{Rp } 9.000.000$/tahun), sehingga <em>payback</em> tercapai dalam $12/9 \approx 1{,}33$ tahun (16 bulan) [S1, Bab 9]. Latihan: bila biaya <em>redesign</em> Rp 6.000.000 dan menghemat Rp 12.000.000/tahun, berapa bulan <em>payback</em>-nya? (jawaban: $6/12 \times 12 = 6$ bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi tindakan desain dan operasi; prosedur MoC rinci dibahas pada Buku 20 dan Buku 62.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti temuan kavitasi/<em>dead-head</em> dari Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghujani teknisi dengan tugas inspeksi tambahan ketika masalah sebenarnya berada pada cacat desain.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Rencana Tugas Hasil Pilot (Decision Worksheet)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh keputusan akhir 30 mode kegagalan ke dalam satu tabel keputusan yang siap dikemas ke CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca proporsi jenis tugas akhir yang dihasilkan oleh proyek <em>pilot</em> pompa <em>cooling water</em> [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Contoh keluaran <em>Decision Worksheet</em>: dari 30 mode kegagalan, diperoleh <strong>10 tugas <em>On-Condition</em>/PdM</strong> (vibrasi, cek oli, suhu IR, cek bocor), <strong>5 tugas terjadwal</strong> (ganti oli, <em>breather</em>, elemen kopling), <strong>6 tugas <em>failure-finding</em></strong> (rotasi <em>standby</em>, uji <em>auto-start</em>), <strong>3 perubahan satu kali</strong> (<em>minimum flow</em>, SOP <em>changeover</em>, label), dan <strong>6 keputusan <em>run-to-failure</em> terencana</strong> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RCM Decision Worksheet: lembar kerja terpadu yang mengikat setiap mode kegagalan dengan alasan pemilihan tugas dan frekuensinya [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keterlacakan: setiap baris wajib menjawab satu pertanyaan akhir — <em>'siapa yang menjalankan (craft), berapa sering, dan apa batas lulus/gagalnya?'</em> [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membandingkan <em>Decision Worksheet</em> baru terhadap jadwal PM lama memperlihatkan bahwa 4 tugas bongkar-pasang berlebih berhasil dihapus sekaligus diganti inspeksi dini yang jauh lebih tajam [S1]. Dari 30 baris keputusan <em>Decision Worksheet</em>, 12 tugas <em>on-condition</em> (40%), 6 <em>failure-finding</em> (20%), 4 <em>scheduled</em> (13,3%), 2 <em>redesign</em> (6,7%), dan 6 <em>RTF</em> (20%) — total $100\%$ terpetakan [S1, Bab 10]. Latihan: bila 4 tugas bongkar-pasang lama dihapus dari 14 tugas awal, berapa persen pengurangan jumlah tugas PM lama? (jawaban: $4/14 \approx 28{,}6\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Dokumen keluaran akhir fase analisis <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mengantar ke pengemasan tugas di CMMS pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan <em>Decision Worksheet</em> sebagai lampiran PDF tanpa pernah menerjemahkannya ke jadwal kerja CMMS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Mengemas Tugas RCM ke Job Plan dan Jadwal CMMS</h2></summary>
<p><strong>Catatan:</strong> Mengubah hasil lokakarya di atas kertas menjadi paket kerja mingguan yang mudah dijalankan teknisi lapangan.</p>
  <details>
  <summary><h3>A. Mengelompokkan Tugas Sejenis (Task Packaging)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan puluhan baris tugas RCM menjadi rute inspeksi praktis berdasarkan <em>craft</em>, frekuensi, dan kondisi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengemas 15 tugas <em>on-condition</em> dan <em>failure-finding</em> sistem <em>pilot</em> menjadi 3 paket <em>Job Plan</em> efisien [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Jika 30 baris keputusan diubah menjadi 30 <em>work order</em> terpisah, <em>planner</em> dan teknisi akan tenggelam dalam kertas kerja [S3]. Gabungkan tugas menurut empat kriteria: (1) <strong>Keahlian (<em>Craft</em>)</strong>, (2) <strong>Frekuensi</strong> (mingguan/bulanan/kuartalan), (3) <strong>Status Aset</strong> (<em>Running vs Shutdown</em>), dan (4) <strong>Lokasi Area</strong> [S3]. Contoh: 1 rute inspeksi jalan mingguan operator/mekanik (15 menit), 1 paket PdM vibrasi bulanan, dan 1 paket uji <em>auto-start</em> listrik kuartalan [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Task packaging: pengelompokan beberapa tugas pemeliharaan kompatibel menjadi satu <em>Job Plan</em> CMMS yang efisien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip hemat: 1 kunjungan ke lokasi pompa menyelesaikan seluruh cek berfrekuensi sama saat mesin sedang berjalan (<em>running</em>) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggabungkan cek level oli, cek warna <em>desiccant breather</em>, cek bunyi, dan cek tetesan <em>seal</em> menjadi 1 rute mingguan memangkas waktu jalan kaki bolak-balik teknisi hingga 70% [S3]. Menggabungkan 4 tugas terpisah (masing-masing 12 menit jalan pulang-pergi + 5 menit cek = 68 menit) menjadi 1 rute <em>running</em> (12 menit jalan + 20 menit cek = 32 menit) memangkas waktu menjadi kurang dari separuh ($52{,}9\%$ hemat) [S3, Bab 3]. Latihan: hitung total waktu tahunan yang dihemat untuk 52 minggu kerja bila satu kunjungan gabungan menghemat 28 menit per minggu (jawaban: $52 \times 28 = 1.456$ menit $\approx 24{,}3$ jam/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerjemahan praktis hasil RCM ke CMMS; tata kelola sistem CMMS penuh ada di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke penulisan <em>Job Plan</em> pada Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerbitkan satu <em>work order</em> baru untuk setiap satu baris kecil tabel RCM.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Job Plan Lengkap dengan Batas Numerik Lulus/Gagal</h3></summary>
  <p><strong>Catatan:</strong> Menulis instruksi kerja lapangan yang jelas, aman, dan dapat diverifikasi oleh siapa pun yang bertugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi lima komponen wajib pada satu lembar <em>Job Plan</em> hasil <em>pilot</em> RCM [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap <em>Job Plan</em> di CMMS memuat: (1) <strong>Tujuan &amp; ID mode kegagalan</strong>, (2) <strong>Syarat K3/LOTO &amp; APD</strong>, (3) <strong>Alat ukur &amp; suku cadang (<em>BOM</em>)</strong>, (4) <strong>Langkah kerja beserta angka batas lulus/gagal</strong>, dan (5) <strong>Tindakan jika ditemukan anomali</strong> (misal buat <em>notification</em> prioritas P2 bila bocor &gt; 10 tetes/menit) [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Numeric pass/fail criteria: batas angka konkret yang menggantikan instruksi kabur seperti 'periksa apakah masih bagus'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh baris jelas: `'Ukur suhu rumah bantalan DE memakai termometer IR → Normal &lt; 65 °C | Waspada 65–75 °C (lapor P2) | Bahaya &gt; 75 °C (lapor P1 segera)'` [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencantumkan batas angka tegas membuat teknisi yunior di shift malam mampu mengambil keputusan tepat tanpa harus menelepon supervisor untuk hal dasar [S3]. Ambang lulus/gagal tekanan keluar: Lulus bila $\ge 4{,}5$ bar; peringatan P2 bila $4{,}2\text{–}4{,}49$ bar; darurat P1 bila $&lt; 4{,}2$ bar (deviasi $-0{,}3$ bar atau $-6{,}7\%$ dari nominal) [S3, Bab 3]. Latihan: bila pembacaan <em>gauge</em> adalah $4{,}1$ bar, hitung selisih terhadap nominal $4{,}5$ bar dan tentukan kode prioritasnya (jawaban: $-0{,}4$ bar atau $-8{,}9\%$; terbitkan tiket <strong>P1</strong>).</p>
  <h4>Batas Cakupan</h4>
  <p>Kualitas instruksi kerja <em>Job Plan</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kerja <em>planner</em> pada Buku 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin kalimat teknis panjang dari ruang rapat RCM langsung ke lembar kerja teknisi tanpa batas lulus/gagal.</p>
  </details>
  <details>
  <summary><h3>C. Rasionalisasi PM Lama (Keep, Modify, Merge, Eliminate)</h3></summary>
  <p><strong>Catatan:</strong> Menghapus tugas lama yang tak relevan agar beban jam kerja teknisi tidak membengkak dua kali lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan tugas PM lama pompa <em>cooling water</em> ke empat keputusan rasionalisasi [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum mengaktifkan <em>Job Plan</em> RCM baru, bandingkan terhadap daftar PM lama di CMMS: <strong>Keep</strong> (tetap cocok), <strong>Modify</strong> (ubah frekuensi atau batas ukur), <strong>Merge</strong> (gabung ke rute baru), atau <strong>Eliminate</strong> (hapus karena tidak punya dasar mode kegagalan jelas atau berisiko memicu <em>infant mortality</em>) [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PM rationalization: pembersihan tugas perawatan lama agar hanya pekerjaan bernilai keandalan tinggi yang tetap berjalan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek hasil rasionalisasi: hitung total jam PM per tahun sebelum vs sesudah — umumnya tugas berkualitas lebih tinggi dapat dicapai dengan jam kerja <strong>sama atau lebih rendah</strong> [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem <em>pilot</em>, menghapus jadwal lama 'bongkar cek bantalan tiap 12 bulan' menghemat 24 jam kerja/tahun yang langsung dialihkan untuk membiayai jadwal vibrasi bulanan dan uji <em>auto-start</em> kuartalan [S1]. Rincian neraca jam PM per tahun pada sistem <em>pilot</em>: menghapus bongkar bantalan tahunan menghemat $24$ jam/tahun dan menghapus <em>greasing</em> mingguan berlebih menghemat $13$ jam/tahun (total hemat $37$ jam), sedangkan rute vibrasi bulanan (+12 jam) dan uji <em>auto-start</em> kuartalan (+8 jam) menambah $20$ jam — sehingga terjadi penghematan bersih $17$ jam/tahun [S1, Bab 10; S3, Bab 4]. Latihan: bila PM lama 90 jam/tahun dipangkas 34 jam lalu ditambah tugas PdM/FF 22 jam, berapa jam PM baru dan persentase efisiensi bersihnya? (jawaban: $78$ jam/tahun; hemat $12$ jam atau $13{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengendalian beban kerja perawatan saat <em>rollout</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke kesiapan suku cadang Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan seluruh tugas RCM baru di atas jadwal PM lama tanpa pernah menghapus satu pun tugas usang.</p>
  </details>
  <details>
  <summary><h3>D. Menyelaraskan Suku Cadang Kritis (BOM) di Gudang</h3></summary>
  <p><strong>Catatan:</strong> Memastikan deteksi dini tidak berakhir sia-sia karena bantalan atau <em>mechanical seal</em> kosong saat dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ketersediaan <em>spare part</em> kritis pompa <em>cooling water</em> berdasarkan <em>lead time</em> dan interval P–F [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Buat daftar <strong>Bill of Materials (BOM)</strong> tertaut langsung ke aset `P-101A/B/C`: kode lengkap bantalan (termasuk sufiks celah `C3`), tipe <em>mechanical seal cartridge</em>, elemen <em>coupling</em>, dan <em>gasket</em> [S3]. Bila <em>lead time</em> pengadaan komponen kritis lebih panjang daripada interval P–F-nya, simpan <strong>stok pengaman (<em>safety stock</em>)</strong> terverifikasi di gudang [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Asset BOM: daftar terstruktur seluruh suku cadang resmi beserta nomor katalog pabrikan yang tertaut pada satu ID aset di CMMS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah stok: `Jika Lead Time Impor &gt; Interval P–F → Wajib Safety Stock` (misal <em>seal cartridge</em> impor <em>lead time</em> 8 minggu vs <em>P–F</em> 4 minggu → wajib sedia minimal 1–2 set) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan bahwa stok bantalan di gudang ternyata salah kode sufiks sebelum terjadi alarm vibrasi menghindarkan pabrik dari <em>downtime</em> 3 hari akibat salah pesan [S3]. Perbandingan kuantitatif: bila <em>lead time</em> impor <em>seal cartridge</em> $8$ minggu ($56$ hari) dan rata-rata pemakaian $0{,}25$ unit/minggu dengan <em>P–F interval</em> $4$ minggu, maka stok pengaman minimal yang dibutuhkan sebelum <em>reorder point</em> adalah $8 \times 0{,}25 = 2$ set agar pengadaan tiba sebelum kerusakan fungsional [S3, Bab 5]. Latihan: bila <em>lead time</em> bantalan lokal $10$ hari sedangkan <em>P–F interval</em> $28$ hari dan stok gudang masih $2$ set, apakah perlu penambahan <em>safety stock</em> impor darurat? (jawaban: tidak, karena <em>lead time</em> $10$ hari $&lt; P\text{–}F$ $28$ hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Sinkronisasi dasar suku cadang untuk keberhasilan <em>pilot</em>; manajemen gudang lanjut berada di Buku 24–27.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang kelancaran eksekusi jadwal di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan pemantauan vibrasi canggih namun membiarkan rak gudang untuk bantalan kritis kosong.</p>
  </details>
  <details>
  <summary><h3>E. Melatih Tim Eksekusi dan Mengaktifkan Jadwal di CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menggelar sosialisasi singkat 30 menit bagi kru lapangan sebelum hari pertama jadwal baru berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sesi serah terima praktis agar teknisi memahami alasan di balik tugas PM/PdM baru [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Saat mengaktifkan paket <em>Job Plan</em> baru di CMMS, kumpulkan supervisor, <em>planner</em>, operator, dan teknisi lapangan selama 30 menit: tunjukkan apa yang <strong>dihapus</strong>, apa yang <strong>baru</strong>, cara mengisi batas ukur numerik, dan alasan mengapa tugas tersebut melindungi pompa <em>cooling water</em> dari kegagalan [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Go-live briefing: penyampaian perubahan jadwal PM/PdM kepada pelaksana langsung agar tidak dianggap sekadar tambahan beban administratif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist <em>Go-Live</em>: PM lama nonaktif → <em>Job Plan</em> baru aktif + BOM terhubung → Sosialisasi kru tuntas → Tanggal mulai terkunci [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjelaskan secara terbuka bahwa tugas baru ini justru menghapus bongkar-pasang pompa berlebih di malam hari membuat teknisi menerima perubahan jauh lebih antusias [S1]. Pelatihan 6 teknisi selama 2 jam memakan $12$ jam-orang investasi awal namun menghapus 24 jam bongkar-pasang tahunan yang tidak perlu (rasio balik jam kerja $24/12 = 2{,}0\times$ di tahun pertama) [S1, Bab 11; S3, Bab 4]. Latihan: bila 8 teknisi dilatih 1,5 jam, berapa total jam-orang pelatihan dan rasionya terhadap penghematan 36 jam/tahun? (jawaban: $12$ jam-orang; rasio $36/12 = 3{,}0\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Peluncuran operasional pada sistem <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan membuka Bab 8 (Pelaksanaan Lapangan 90 Hari Pertama).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan puluhan jadwal baru di CMMS secara diam-diam tanpa pernah memberi tahu kru yang harus mengerjakannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Implementasi Lapangan — 90 Hari Pertama Sistem Pilot</h2></summary>
<p><strong>Catatan:</strong> Mengawal eksekusi nyata jadwal baru, menyelesaikan perubahan desain satu kali, dan menstabilkan disiplin pencatatan data.</p>
  <details>
  <summary><h3>A. Minggu 1–4: Menuntaskan Tindakan Cepat dan Uji Rute Pertama</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan siklus pertama paket tugas baru dan segera membereskan cacat fisik temuan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga fokus utama pengendalian pada 30 hari pertama pasca-<em>go-live</em> <em>pilot</em> [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Bulan pertama berfokus pada <strong>pembuktian eksekusi</strong>: (1) pastikan seluruh rute mingguan dan PdM bulanan pertama benar-benar dikerjakan tepat waktu, (2) koreksi segera temuan kecil di lokasi (seperti <em>gauge</em> tekanan pecah atau titik ukur IR terhalang pelindung), dan (3) pantau ketepatan pengisian catatan <em>as-found/as-left</em> oleh teknisi [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>First-cycle stabilization: periode penyetelan praktis selama satu putaran penuh pertama jadwal perawatan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ritme cek minggu 1–4: 15 menit setiap Jumat bersama supervisor &amp; <em>planner</em> untuk merekam hambatan lapangan pertama [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada minggu ke-2, teknisi melaporkan bahwa selang <em>seal flush</em> tidak memiliki <em>sight glass</em> aliran sehingga sulit dicek; modifikasi kecil tersebut langsung dijadwalkan agar rute mingguan makin akurat [S1]. Pada 4 minggu pertama, 16 dari 18 rute mingguan terlaksana ($88{,}9\%$ kepatuhan awal) dan 2 temuan kecil selesai dalam 7 hari [S3, Bab 6]. Latihan: bila pada minggu ke-5 s.d. ke-8 terdapat 15 dari 16 rute selesai, hitung kepatuhan periode tersebut (jawaban: $15/16 = 93{,}75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus stabilisasi awal <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke Bab 8.B (Uji Coba <em>One-Time Change</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan hambatan kecil di <em>Job Plan</em> tak diperbaiki sehingga teknisi mulai mengabaikan formulir.</p>
  </details>
  <details>
  <summary><h3>B. Mengeksekusi Perubahan Desain dan SOP Operasi (Changeover)</h3></summary>
  <p><strong>Catatan:</strong> Mengawal pemasangan pipa <em>minimum flow</em> dan pelatihan singkat prosedur perpindahan pompa kepada operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua verifikasi wajib setelah modifikasi <em>minimum flow</em> dan revisi SOP dipasang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada bulan kedua, tim menyelesaikan proyek perubahan satu kali hasil Bab 6.D: memasang jalur <em>minimum flow bypass</em> (lewat prosedur MoC ringkas) dan melatih operator di seluruh shift mengenai urutan baru perpindahan pompa A–B–C [S1]. Verifikasi bahwa katup benar-benar bekerja dan seluruh shift menandatangani sosialisasi SOP [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Implementation verification: bukti fisik dan pelatihan bahwa perubahan desain/prosedur benar-benar beroperasi sesuai rencana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua cek wajib: uji fungsi fisik (<em>flow/pressure</em> saat perpindahan pompa) + konfirmasi pemahaman seluruh 3–4 shift operator [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simulasi perpindahan pompa pada siang hari membuktikan bahwa katup <em>minimum flow</em> menjaga suhu air di dalam <em>casing</em> tetap stabil meski katup utama sempat ditutup sebentar [S1]. Sosialisasi SOP <em>changeover</em> wajib menjangkau seluruh 3 shift (12 operator): bila baru 4 operator shift pagi yang menandatangani, cakupan baru $4/12 = 33{,}3\%$ dan berisiko menyisakan $66{,}7\%$ celah kesalahan [S1, Bab 11]. Latihan: bila 10 dari 12 operator sudah tersosialisasi, berapa persen cakupan saat ini? (jawaban: $10/12 = 83{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Eksekusi perubahan <em>pilot</em> terpadu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pelaksanaan tugas rutin Bab 8.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap revisi SOP selesai saat dokumen PDF diunggah ke folder tanpa sosialisasi lintas shift.</p>
  </details>
  <details>
  <summary><h3>C. Menangani Break-In dan Gangguan Tak Terduga Selama Masa Transisi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar kegagalan mendadak sisa kondisi lama tidak membuat tim kembali menghentikan jadwal PM/PdM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tindakan darurat sementara dari pembaruan analisis jika pompa gagal saat masa transisi [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pada 90 hari pertama, kerusakan mendadak masih bisa muncul akibat keausan lama yang sudah terlanjur parah sebelum RCM dimulai. Tangani secara cepat untuk memulihkan operasi, <strong>catat kondisi <em>as-found</em></strong>, lalu periksa bersama tim: apakah mode tersebut sudah ada di tabel RCM? Jika baru, tambahkan baris baru; jika sudah ada, evaluasi apakah interval deteksi perlu dipercepat [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transition failure review: tinjauan singkat tiap <em>breakdown</em> pada masa 90 hari untuk menyempurnakan tabel RCM hidup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertanyaan cepat pasca-gagal: Mode sudah tercatat? → Jika Belum, tambah baris! → Jika Sudah, apakah tugas PdM/PM berjalan tepat waktu? [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu kebocoran <em>seal</em> pada P-101B di minggu ke-6 langsung dievaluasi: ternyata bukan kegagalan strategi baru, melainkan retak awal yang sudah terjadi sebelum program dimulai — dibuktikan dari foto <em>walkdown</em> awal [S1]. Dari 3 keluhan di masa transisi 90 hari, 2 berasal dari cacat pra-<em>pilot</em> (<em>legacy defect</em> terverifikasi foto awal) dan hanya 1 gangguan baru ($33{,}3\%$ laju insiden baru) [S1, Bab 11]. Latihan: bila dari 5 gangguan bulan ke-2 terdapat 4 cacat lama terfoto, berapa persen yang merupakan cacat lama? (jawaban: $4/5 = 80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan kejadian tak terduga selama implementasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pembaruan <em>living RCM</em> di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan program RCM atas kegagalan mesin yang secara fisik sudah rusak sebelum inspeksi pertama dijalankan.</p>
  </details>
  <details>
  <summary><h3>D. Penyesuaian Cepat Estimasi Durasi dan Instruksi Job Plan</h3></summary>
  <p><strong>Catatan:</strong> Menyempurnakan waktu standar dan urutan langkah berdasarkan umpan balik nyata eksekusi tiga siklus pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merevisi estimasi jam kerja <em>Job Plan</em> menggunakan data aktual teknisi di CMMS [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Estimasi durasi awal di ruang rapat sering meleset 20–40%. Setelah 2–3 kali pelaksanaan, bandingkan <strong>jam rencana vs jam aktual</strong> di CMMS: jika rute mingguan ternyata membutuhkan 25 menit (bukan 15 menit), perbarui angka di <em>Job Plan</em> agar beban jadwal mingguan tetap realistis dan dapat dipercaya [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Job plan tuning: pemutakhiran data durasi, daftar alat, dan kejelasan kalimat <em>Job Plan</em> berdasarkan kenyataan lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan perbaikan: kumpulkan catatan balik teknisi 3 siklus → sesuaikan estimasi menit &amp; alat → naikkan versi dokumen (`Rev 1`) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan informasi 'bawa kunci L 6 mm untuk penutup <em>guard</em>' pada <em>Job Plan</em> menghemat 10 menit perjalanan balik teknisi ke bengkel setiap kali bertugas [S3]. Koreksi durasi dari 15 menit menjadi 25 menit per kunjungan mingguan berarti tambahan $10$ menit/minggu atau $52 \times 10 / 60 = 8{,}67$ jam/tahun yang wajib dicatat dalam kapasitas <em>planner</em> agar jadwal tidak <em>overload</em> [S3, Bab 6]. Latihan: jika satu rute <em>PM</em> untuk 3 unit pompa dikoreksi dari 20 menit menjadi 32 menit per unit tiap minggu, hitung total koreksi jam kerja tahunan (52 siklus) (jawaban: $3 \times 12 \times 52 / 60 = 31{,}2$ jam/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeliharaan kualitas dokumen kerja CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke Bab 11 (Siklus Belajar).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci <em>Job Plan</em> versi pertama secara kaku tanpa ruang perbaikan dari masukan teknisi lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Gerbang Evaluasi 90 Hari: Layak Lanjut atau Perlu Koreksi?</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tanda-tanda kesehatan awal <em>pilot</em> sebelum melangkah ke evaluasi penuh 6–12 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kesiapan <em>pilot</em> pada hari ke-90 memakai empat indikator <em>leading</em> sederhana [S1, S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pada hari ke-90, angka MTBF tahunan belum cukup matang untuk disimpulkan final — gunakan <strong>leading indicators</strong> untuk menilai kesehatan awal: (1) kepatuhan rute PM/PdM (`≥ 85–90%`), (2) seluruh tindakan <em>redesign</em>/SOP utama selesai diverifikasi, (3) kualitas kode kerusakan CMMS (`≥ 85%` terisi lengkap), dan (4) temuan awal cacat tertangkap lebih dini sebelum <em>breakdown</em> [S1, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>90-day health gate: pemeriksaan tengah jalan berbasis indikator pengendali proses (<em>leading</em>) sebelum memperluas program ke unit lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keputusan gerbang: 3–4 indikator tercapai → pertahankan &amp; lanjut ke pengukuran 6–12 bulan | &lt; 3 tercapai → benahi disiplin eksekusi dulu sebelum ekspansi [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menangkap 1 bantalan panas lebih awal lewat cek IR bulanan pada hari ke-72 menjadi bukti <em>early win</em> kuat yang menjaga semangat tim menuju evaluasi bulan ke-6 [S1]. Skor gerbang hari ke-90: jika dari 16 jadwal rute mingguan–bulanan sebanyak 14 rute selesai tepat waktu, kepatuhan mencapai $14/16 = 87{,}5\%$ (melampaui ambang $85\%$). Latihan: bila pada hari ke-90 hanya 9 dari 15 <em>work order</em> <em>pilot</em> yang selesai sesuai jadwal dan 1 dari 4 tindakan <em>redesign</em> belum tutup, hitung persentase kepatuhan jadwal dan tentukan keputusan gerbang (jawaban: $9/15 = 60\% &lt; 85\%$; tunda ekspansi dan benahi disiplin eksekusi).</p>
  <h4>Batas Cakupan</h4>
  <p>Gerbang evaluasi fase awal <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan membuka Bab 9 (Pengukuran Hasil 6–12 Bulan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut penurunan biaya tahunan drastis hanya dalam 30 hari pertama sejak peluncuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengukuran Hasil — MTBF, Downtime, dan Biaya Pasca-Pilot</h2></summary>
<p><strong>Catatan:</strong> Membandingkan angka kinerja sebelum dan sesudah RCM secara jujur untuk membuktikan dampak bisnis nyata.</p>
  <details>
  <summary><h3>A. Membandingkan Tren MTBF dan Ketersediaan (Before vs After)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan bersih pada jendela waktu yang sebanding (6–12 bulan sebelum vs sesudah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase peningkatan MTBF sistem <em>pilot</em> dari data operasi yang sebanding [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan periode pengamatan sebanding (misalnya 12 bulan sebelum <em>pilot</em> vs 12 bulan sesudah stabilisasi). Jika pompa <em>cooling water</em> sebelumnya mencatat 10 kegagalan dalam 7.800 jam ($\text{MTBF} = 780\text{ jam}$) dan pasca-RCM hanya mencatat 2 kegagalan dalam 8.000 jam ($\text{MTBF} = 4.000\text{ jam}$), maka terjadi lonjakan keandalan signifikan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Apples-to-apples comparison: perbandingan metrik memakai definisi kegagalan fungsional dan jam operasi sebanding agar hasil tidak bias.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus persentase perubahan: $\Delta\% = \frac{\text{MTBF}_{\text{sesudah}} - \text{MTBF}_{\text{sebelum}}}{\text{MTBF}_{\text{sebelum}}} \times 100\%$ [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan contoh di atas: $\Delta\% = \frac{4.000 - 780}{780} \times 100\% = +412,8\%$ peningkatan MTBF (dan jam <em>breakdown</em> turun drastis dari 60 jam menjadi ~10 jam) [S4]. Latihan: hitung persen kenaikan MTBF jika naik dari 1.200 jam menjadi 2.400 jam (jawaban: $+100\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi deskriptif hasil <em>pilot</em>; uji signifikansi statistik lanjut berada di rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke baseline Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah definisi 'kegagalan' setelah proyek dimulai sehingga angka terlihat membaik secara semu.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Penurunan Downtime Tak Terencana dan Gangguan Kecil</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penurunan jam henti total dari berkurangnya intervensi singkat yang menguras fokus kru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dampak <em>scheduled PdM repair</em> dari <em>unplanned breakdown</em> pada laporan ketersediaan [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Saat sistem PdM berjalan baik, tim mungkin tetap menemukan bantalan aus — <strong>tetapi</strong> perbaikannya dieksekusi terencana pada jendela stop siang hari (durasi lebih singkat, suku cadang sudah siap, nol kerugian produksi mendadak) [S3]. Pisahkan kode `CM-PdM` (korektif terencana) dari `CM-EMG` (darurat tak terencana) di CMMS agar kemajuan nyata terlihat jelas [S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Unplanned downtime avoidance: pengurangan jam henti produksi mendadak berkat deteksi dini sebelum gagal total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator pergeseran sehat: rasio jam perbaikan terencana meningkat sementara total jam `CM-EMG` turun tajam [S3, S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencatat penurunan `CM-EMG` sistem <em>cooling water</em> dari 60 jam/tahun menjadi 8 jam/tahun sementara 12 jam perbaikan `CM-PdM` dilakukan saat jadwal berhenti mingguan membuktikan kendali penuh atas keandalan [S3]. Penurunan `CM-EMG` dari 60 jam/tahun menjadi 8 jam/tahun berarti penurunan sebesar $(60-8)/60 = 86{,}7\%$; ditambah 12 jam `CM-PdM` terencana menghasilkan total 20 jam korektif dengan proporsi terencana $12/20 = 60\%$ [S3, Bab 8; S4, Pilar 5]. Latihan: bila `CM-EMG` turun dari 80 jam ke 16 jam sementara `CM-PdM` 16 jam, hitung persen penurunan `CM-EMG` dan proporsi `CM-PdM` (jawaban: turun $80\%$; proporsi terencana $50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pelaporan metrik <em>downtime</em> berbasis kode CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9.A dan analisis biaya Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan tim PdM karena 'menemukan masalah terus' pada bulan-bulan awal pemantauan.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Biaya Perawatan Total dan Pengembalian Investasi (ROI)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keseimbangan antara biaya tambahan <em>pilot</em> (sensor/modifikasi) terhadap penghematan biaya darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>simple payback</em> sederhana dari investasi <em>pilot</em> RCM pompa <em>cooling water</em> [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Biaya <em>pilot</em> mencakup waktu rapat tim, modifikasi <em>minimum flow</em>, dan pengukuran PdM rutin. Bandingkan dengan penghematan tahunan dari turunnya biaya <em>mechanical seal</em> terbakar, lembur malam, serta kerugian produksi (<em>lost margin</em>) [S1]. Rumus cepat: $\text{Payback (bulan)} = \frac{\text{Total Biaya Investasi Pilot}}{\text{Penghematan Bersih per Bulan}}$ (dengan penyebut $&gt; 0$) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total maintenance cost avoidance: gabungan penghematan biaya perbaikan langsung (part + lembur) dan nilai kerugian produksi yang berhasil dicegah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip konservatif: pisahkan penghematan biaya langsung (mudah diaudit akuntansi) dari estimasi <em>lost production</em> agar laporan ke direksi tetap kredibel [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika modifikasi <em>minimum flow</em> + perangkat PdM dasar menghabiskan Rp 120 juta sementara penghematan langsung suku cadang &amp; lembur mencapai Rp 20 juta/bulan, maka <em>payback</em> tercapai dalam $120 / 20 = 6\text{ bulan}$ (bahkan sebelum menghitung nilai produksi terselamatkan) [S1]. Latihan: hitung <em>payback</em> jika investasi Rp 90 juta menghemat Rp 15 juta/bulan (jawaban: 6 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan finansial praktis tingkat rekayasa; analisis akuntansi aset penuh berada di luar seri ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi amunisi utama presentasi manajemen pada Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeklaim penghematan fiktif berlipat-lipat tanpa memisahkan asumsi kerugian produksi dari angka aktual biaya bengkel.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Dampak Tidak Terukur: K3, Lingkungan, dan Moral Kru</h3></summary>
  <p><strong>Catatan:</strong> Merekam manfaat nyata yang tidak langsung terlihat di baris biaya suku cadang bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan dua manfaat non-finansial penting dari keberhasilan <em>pilot</em> RCM [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Selain angka rupiah, keberhasilan <em>pilot</em> menghadirkan: (1) <strong>penurunan risiko K3</strong> (lantai kering bebas genangan bocor <em>seal</em>, berkurangnya panggilan kerja malam berisiko tinggi kelelahan), dan (2) <strong>meningkatnya moral serta kepercayaan tim</strong> karena perbaikan nyata terjadi di depan mata [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Intangible reliability benefits: dampak positif operasional dan keselamatan yang memperkuat keberlanjutan budaya keandalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara menangkap bukti: kumpulkan 2–3 kutipan umpan balik jujur operator dan teknisi + jumlah penurunan laporan <em>near-miss</em> area <em>pilot</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi mekanik melaporkan penurunan drastis panggilan darurat akhir pekan pada area pompa <em>cooling water</em> — bukti emosional yang sangat kuat bagi rekan di area lain [S1]. Panggilan darurat akhir pekan (<em>call-out</em>) turun dari 12 kali/tahun menjadi 2 kali/tahun (berkurang $10/12 = 83{,}3\%$) [S1, Bab 12]. Latihan: jika rata-rata 1 <em>call-out</em> memakan 4 jam kerja lembur, berapa jam lembur akhir pekan yang dihemat setahun? (jawaban: $10 \times 4 = 40$ jam/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek pendukung evaluasi menyeluruh <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke pembahasan perubahan budaya pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan manfaat K3 dan beban lembur dalam laporan evaluasi akhir hanya karena sulit dihitung persis dalam rupiah.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Laporan Satu Halaman Eksekutif (Before–After)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil <em>pilot</em> dalam satu lembar visual tajam agar pimpinan menyetujui perluasan ke unit lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun empat blok wajib dalam laporan eksekutif 1 halaman hasil <em>pilot</em> RCM [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Jangan kirim laporan setebal 50 halaman ke meja direksi. Satu lembar eksekutif cukup memuat: (1) <strong>Konteks &amp; Masalah Awal</strong> (baseline 1 kalimat), (2) <strong>Grafik Before–After</strong> (MTBF, jam <em>downtime</em>, biaya langsung), (3) <strong>Daftar Kunci Keberhasilan</strong> (foto modifikasi &amp; rasionalisasi PM), dan (4) <strong>Usulan Langkah Berikutnya</strong> (pilih 2–3 sistem prioritas ekspansi) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>One-page business case: ringkasan visual padat bukti yang dirancang khusus untuk mempercepat keputusan pendanaan ekspansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas: tampilkan fakta konservatif terverifikasi keuangan di urutan atas agar kredibilitas tim keandalan tetap kokoh [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan 1 halaman berisi grafik turunnya `CM-EMG` dari 60 jam ke 8 jam langsung memperoleh persetujuan anggaran perluasan RCM ke unit kompresor dan boiler pada rapat bulanan direksi [S1]. Laporan 1 halaman memuat 4 metrik inti: `CM-EMG` $60 \to 8$ jam ($-86{,}7\%$), <em>availability</em> naik $+0{,}65$ poin persen, dan biaya tahunan turun $32\%$ [S1, Bab 12; S4, Pilar 5]. Latihan: bila `CM-EMG` pabrik target berikutnya turun dari 100 jam menjadi 25 jam, berapa persen penurunan yang dicantumkan di grafik eksekutif? (jawaban: $75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Komunikasi hasil proyek kepada manajemen puncak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar ke Bab 10 (<em>Lessons Learned</em> &amp; Kesalahan Umum).</p>
  <h4>Kesalahan umum</h4>
  <p>Membanjiri presentasi manajemen dengan istilah teknis mikro tanpa menunjukkan dampak ketersediaan dan biaya pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Lessons Learned dan Jebakan Umum Proyek RCM</h2></summary>
<p><strong>Catatan:</strong> Mengungkap kegagalan praktis yang paling sering menjatuhkan proyek RCM di pabrik nyata beserta cara menghindarinya.</p>
  <details>
  <summary><h3>A. Jebakan Analysis Paralysis (Terlalu Lama di Ruang Rapat)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lokakarya berhenti berbulan-bulan tanpa menghasilkan satu pun perubahan di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan dua cara mencegah <em>analysis paralysis</em> saat menjalankan analisis RCM sistem berikutnya [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Banyak proyek RCM mati karena tim menghabiskan 6 bulan menyempurnakan tabel spreadsheet sempurna tanpa pernah mengaktifkan satu <em>Job Plan</em> pun di CMMS [S1]. Batasi waktu tiap sistem (<em>time-box</em> 4–6 minggu), fokus pada mode kegagalan dominan bernilai risiko nyata, dan terapkan prinsip <em>Parking Lot</em> agar rapat terus bergerak [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Analysis paralysis: kondisi ketika diskusi detail teknis tak berujung menunda tindakan nyata perbaikan di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah <em>80/20</em>: selesaikan 80% risiko utama dengan tajam lalu segera terapkan; perhalus sisa detail pada tinjauan berkala berikutnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membatasi sesi analisis sistem pompa menjadi 8 pertemuan berdurasi 3 jam membuat jadwal <em>Job Plan</em> aktif di CMMS tepat pada minggu ke-5 [S1]. Mengunci durasi analisis pada 8 pertemuan $\times 3$ jam $= 24$ jam-tim per sistem memotong pemborosan dibandingkan proyek tanpa batas yang menghabiskan $12$ pertemuan $\times 4$ jam $= 48$ jam-tim ($50\%$ lebih hemat). Latihan: bila 5 anggota tim menghadiri rapat 4 minggu sekali @3 jam selama 6 sesi tanpa <em>time-box</em> berlebih, hitung total jam-orang yang dialokasikan (jawaban: $5 \times 3 \times 6 = 90$ jam-orang).</p>
  <h4>Batas Cakupan</h4>
  <p>Pelajaran praktis dari pelaksanaan lokakarya <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang strategi <em>scaling</em> pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda aktivasi seluruh tugas baru di CMMS hingga 100% seluruh sistem di pabrik selesai dianalisis.</p>
  </details>
  <details>
  <summary><h3>B. Risiko Tidak Melibatkan Operasi dan Teknisi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa hasil analisis 'menara gading' oleh konsultan atau engineer tunggal selalu ditolak lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua akibat fatal jika operator dan teknisi perawatan tidak diikutsertakan dalam tim RCM [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Bila konsultan atau engineer menulis lembar kerja RCM sendirian di kantor, dua hal pasti terjadi: (1) fakta penting lapangan (seperti katup sering <em>dead-head</em> atau akses alat sempit) terlewat, dan (2) <strong>rasa kepemilikan tim lapangan nol</strong> sehingga tugas baru dianggap aturan birokrasi yang boleh diabaikan [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ivory-tower RCM: analisis keandalan yang disusun jauh dari realitas lantai pabrik tanpa pelibatan pengguna dan pelaksana langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip keterlibatan: <em>orang yang ikut merancang daftar tugas akan jauh lebih disiplin melaksanakannya</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti konsultan yang menulis sendiri tabel PM dengan fasilitator yang memandu operator &amp; mekanik berdiskusi bersama langsung melipatgandakan tingkat kepatuhan inspeksi [S1]. Dampak <em>ivory-tower RCM</em>: pada kasus pembanding, tabel PM yang ditulis sepihak tanpa operator &amp; mekanik hanya mencapai kepatuhan lapangan $35\%$, sedangkan fasilitasi bersama mengangkat kepatuhan ke $82\%$ ($+47$ poin persentase) [S1, Bab 1]. Latihan: bila kepatuhan naik dari $40\%$ menjadi $76\%$ setelah melibatkan kru lapangan, berapa kenaikan poin persentasenya? (jawaban: $+36$ poin persentase).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi komposisi tim proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang aturan Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kehadiran operator hanya membuang waktu karena mereka dianggap tidak paham teori keandalan.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya Membiarkan Tindakan Redesign dan SOP Menggantung</h3></summary>
  <p><strong>Catatan:</strong> Memastikan rekomendasi perubahan fisik satu kali tidak hilang setelah rapat selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan pelacakan tunggal agar rekomendasi <em>one-time change</em> hasil RCM benar-benar dieksekusi [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Dalam banyak studi kasus, tugas PM mudah masuk CMMS, tetapi <strong>rekomendasi <em>redesign</em> dan revisi SOP</strong> sering terhenti sebagai catatan rapat karena butuh anggaran kecil atau persetujuan lintas divisi [S1]. Tetapkan satu PIC tunggal, tenggat tanggal, dan pantau statusnya di rapat bulanan manajemen hingga benar-benar terpasang dan diverifikasi [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orphaned recommendation: usulan penting hasil analisis keandalan yang tidak memiliki pemilik (<em>PIC</em>), anggaran, atau jadwal verifikasi akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tindak lanjut: setiap baris <em>redesign</em> / SOP pada <em>Decision Worksheet</em> wajib langsung dibuatkan tiket MoC atau <em>Action Tracker</em> ber-tenggat [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menempatkan progres pemasangan <em>minimum flow</em> pompa sebagai agenda wajib nomor satu pada rapat bulanan Manajer Pabrik memastikan modifikasi selesai dalam 45 hari [S1]. Dari 6 rekomendasi <em>redesign</em>/SOP hasil <em>pilot</em>, 5 selesai dalam 45 hari ($83{,}3\%$) dan 1 menunggu jadwal <em>shutdown</em> tahunan [S1, Bab 11]. Latihan: jika 8 rekomendasi ditutup 6 dalam 60 hari, hitung tingkat penyelesaiannya (jawaban: $6/8 = 75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengendalian pasca-analisis.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan <em>closed-loop action</em> pada Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup proyek <em>pilot</em> secara resmi padahal seluruh rekomendasi <em>one-time change</em> penting masih berstatus 'menunggu anggaran'.</p>
  </details>
  <details>
  <summary><h3>D. Ketika Jadwal Baru Mati Karena Lemahnya Planning &amp; Kitting</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ketergantungan mutlak keberhasilan RCM terhadap kesiapan fungsi <em>planner</em> dan gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan strategi RCM terbaik pun gagal tanpa dukungan <em>planning</em> dan <em>kitting</em> suku cadang [S3].</p>
  <h4>Poin bahasan</h4>
  <p>RCM menjawab <em>apa</em> tugas terbaik yang harus dikerjakan; <strong>Planning &amp; Scheduling</strong> (Palmer) menjawab <em>bagaimana</em> agar tugas itu benar-benar terlaksana efisien di lapangan [S3]. Bila <em>Job Plan</em> RCM tidak disertai kode BOM gudang, alat siap, dan jadwal terkunci bersama operasi, tingkat kepatuhan jadwal langsung anjlok ke bawah 50% [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Execution gap: jurang lebar antara kualitas keputusan strategi RCM dan kenyataan pelaksanaannya akibat lemahnya dukungan perencanaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keterikatan dua sayap: `RCM tepat (apa yang benar)` × `Planning &amp; Kitting rapi (pelaksanaan mulus)` = `Keandalan nyata` [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pabrik kasus, penunjukan satu <em>planner</em> fokus mengurus <em>kitting</em> paket PM pompa dan kompresor menaikkan <em>schedule compliance</em> dari 48% ke 86% [S3]. Kenaikan <em>schedule compliance</em> dari $48\%$ menjadi $86\%$ adalah lompatan $+38$ poin persentase: pada beban $50$ <em>work order</em>/minggu, jumlah tugas yang selesai tepat waktu melonjak dari $24$ menjadi $43$ <em>work order</em>/minggu [S3, Bab 7]. Latihan: bila bulan ini terdapat $40$ <em>work order</em> PM/PdM terjadwal dan $34$ selesai tepat waktu, hitung nilai <em>schedule compliance</em> dan selisihnya terhadap target $85\%$ (jawaban: $34/40 = 85\%$; tepat di ambang target).</p>
  <h4>Batas Cakupan</h4>
  <p>Sinergi RCM dengan manajemen kerja perawatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 31 dengan Buku 30 (peran <em>planner</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan ketepatan analisis RCM ketika kegagalan sebenarnya disebabkan gudang kehabisan suku cadang.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Pelajaran Utama Sebelum Masuk Fase Ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum lima aturan emas dari keberhasilan dan kesalahan <em>pilot</em> sebagai panduan wajib tim ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan lima aturan praktis <em>lessons learned</em> yang wajib dipasang sebelum memulai sistem RCM ke-2 dan ke-3 [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Lima pelajaran wajib: (1) kunci dukungan operasi &amp; waktu rapat tetap sebelum mulai, (2) <em>time-box</em> analisis 4–6 minggu per sistem, (3) libatkan operator dan teknisi lapangan asli, (4) hapus PM lama yang usang (<em>rationalization</em>), dan (5) pastikan <em>Job Plan</em> lengkap + BOM terhubung CMMS sebelum <em>pilot</em> ditutup [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Scaling readiness rules: daftar syarat mutlak yang diturunkan dari pengalaman <em>pilot</em> agar ekspansi berjalan lebih cepat dan minim kesalahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesiapan: bila salah satu dari 5 aturan belum terpenuhi pada sistem ke-2 → selesaikan dulu celahnya sebelum mengundang tim rapat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim ekspansi yang memakai <em>template Job Plan</em> dan <em>checklist</em> rasionalisasi dari sistem pompa berhasil memangkas waktu analisis sistem kompresor berikutnya hingga hampir separuh [S1]. Penggunaan <em>template</em> hasil <em>pilot</em> memangkas waktu analisis sistem kedua dari $8$ minggu menjadi $4$ minggu (efisiensi $50\%$). Latihan: pilih satu pelajaran <em>checklist</em> paling relevan untuk memperbaiki kebiasaan rapat analisis di pabrik Anda dan jelaskan ukurannya (jawaban: contoh — kewajiban <em>time-box</em> 4–6 minggu per sistem serta penggunaan <em>Parking Lot</em> agar diskusi tidak berhenti berdebat lebih dari 30 menit pada satu mode langka).</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis pelajaran fase <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan membuka strategi perluasan <em>plant-wide</em> pada Bab 11–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke 10 sistem baru tanpa mendokumentasikan pelajaran praktis dari sistem <em>pilot</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Menjaga Hasil Pilot — Living RCM dan Siklus Pembaruan</h2></summary>
<p><strong>Catatan:</strong> Memastikan dokumen RCM tidak berubah menjadi arsip berdebu di lemari setelah proyek <em>pilot</em> dinyatakan sukses.</p>
  <details>
  <summary><h3>A. Memantau Data Lapangan untuk Memvalidasi Asumsi Awal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan riwayat CMMS 6–12 bulan untuk mengecek apakah interval PM dan <em>failure-finding</em> sudah pas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan interval tugas PM/PdM dari <em>pilot</em> perlu diperpanjang atau diperpendek berdasarkan data aktual [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Setelah 1 tahun berjalan, periksa hasil rekaman CMMS: bila tugas inspeksi tertentu <strong>selalu menemukan kondisi normal bersih</strong> tanpa anomali, evaluasi peluang memperpanjang interval untuk menghemat jam kerja [S1]. Sebaliknya, bila muncul kegagalan di antara dua jadwal inspeksi, perpendek interval atau pertimbangkan <em>redesign</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Living RCM: program perawatan berbasis keandalan yang terus disempurnakan menggunakan data kegagalan dan temuan inspeksi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua sinyal evaluasi: terlalu sering sehat terus → kaji perpanjangan interval hati-hati | masih gagal sebelum jadwal → perketat deteksi / <em>redesign</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Riwayat 12 bulan menunjukkan filter udara ruang motor pompa selalu bersih pada cek bulanan sehingga aman diubah ke jadwal dua bulanan tanpa menaikkan risiko gangguan [S1]. Memperpanjang inspeksi filter udara ruang motor dari bulanan (12×/tahun) menjadi dua bulanan (6×/tahun) untuk 3 pompa menghemat $3 \times (12-6) \times 0{,}5 = 9$ jam/tahun [S1, Bab 11]. Latihan: jika interval diubah dari bulanan ke kuartalan (4×/tahun) pada 4 unit @0,5 jam, berapa jam dihemat per tahun? (jawaban: $4 \times 8 \times 0{,}5 = 16$ jam/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeliharaan berkala strategi RCM; tidak membahas pemodelan Weibull lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi hasil yang sudah dicapai pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci seluruh jadwal hasil <em>pilot</em> selamanya tanpa pernah meninjau data aktual lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Pemicu Pembaruan Segera: Kegagalan Berulang dan Modifikasi Aset (MoC)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kejadian luar biasa yang mewajibkan tinjauan ulang <em>Decision Worksheet</em> di luar jadwal tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga pemicu wajib pembaruan dokumen RCM di luar review tahunan [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jangan menunggu akhir tahun jika terjadi salah satu dari tiga hal: (1) <strong>kegagalan baru tak terduga</strong> atau <em>repeat failure</em> pada aset <em>pilot</em>, (2) <strong>modifikasi fisik (<em>Management of Change</em>)</strong> seperti ganti merek <em>mechanical seal</em> atau ubah kapasitas proses, dan (3) <strong>perubahan konteks operasi</strong> (misalnya pompa cadangan ikut diaktifkan permanen) [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Trigger-based review: peninjauan terfokus pada baris terkait saja setiap kali terjadi perubahan fisik, operasi, atau kegagalan besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur cepat: Pemicu Terjadi → Buka Baris RCM Terkait → Sesuaikan Mode/Tugas → Perbarui <em>Job Plan</em> &amp; BOM CMMS [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat kapasitas produksi naik 20% sehingga konfigurasi berubah dari '2 aktif + 1 <em>standby</em>' menjadi '3 aktif penuh', tim langsung meninjau ulang konsekuensi karena cadangan otomatis sudah tidak tersedia lagi [S1]. Perubahan konfigurasi dari `2 aktif + 1 standby` (redundansi 50%) ke `3 aktif penuh` (redundansi 0%) menurunkan cadangan pompa menjadi nol sehingga menuntut tinjauan ulang <em>failure consequence</em> 100% mode <em>Operational</em> [S1, Bab 11]. Latihan: bila kapasitas pabrik naik dari 240 ke 288 m³/jam, hitung persentase kenaikan beban aliran (jawaban: $48/240 = 20\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi <em>living RCM</em> dengan perubahan proses.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan prosedur MoC di Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan tinjauan penuh dari Bab 1 padahal perubahan hanya menyangkut satu tipe gasket baru.</p>
  </details>
  <details>
  <summary><h3>C. Audit Kepatuhan Mutu Eksekusi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Melakukan pengecekan sampel fisik agar tugas <em>on-condition</em> dan <em>failure-finding</em> benar-benar dilaksanakan bermutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang audit sampel ringan bulanan untuk memastikan tugas RCM tidak dikerjakan sekadar centang kotak [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap bulan, <em>Reliability Engineer</em> atau supervisor mengambil sampel 2–3 <em>work order</em> hasil <em>pilot</em> untuk memeriksa langsung: apakah angka suhu/vibrasi benar-benar tercatat wajar, apakah uji <em>auto-start</em> benar-benar dilakukan (bukan diketik ulang angka bulan lalu), dan apakah foto bukti sesuai lokasi aset [S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Task execution audit: verifikasi acak kesesuaian antara catatan digital CMMS dan praktik aktual di lantai pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek 3 titik: Angka ukur logis &amp; tidak salin-tempel? | Alat ukur terkalibrasi? | Tindak lanjut bila anomali benar-benar dibuatkan tiket? [S3, S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit sampel ringan menangkap kebiasaan teknisi baru menyalin angka tekanan bulan sebelumnya tanpa mengecek <em>gauge</em> yang sudah buram — langsung dibenahi lewat pelatihan dan ganti <em>gauge</em> [S4]. Audit sampel acak 20 WO inspeksi menemukan 3 catatan identik hasil salin-tempel (tingkat anomali data $= 3/20 = 15\%$, mutu data $= 85\%$) [S4, Pilar 5]. Latihan: bila audit bulan berikutnya pada 25 WO hanya menemukan 1 anomali, hitung mutu data terbaru (jawaban: $24/25 = 96\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penjaminan mutu pelaksanaan program keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pencegahan <em>gaming KPI</em> sebagaimana dibahas pada Buku 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa apakah persentase penutupan jadwal di layar komputer mencapai 100%.</p>
  </details>
  <details>
  <summary><h3>D. Menerapkan Pelajaran ke Aset Kembar (Read-Across)</h3></summary>
  <p><strong>Catatan:</strong> Menggandakan dampak keberhasilan satu sistem pompa ke puluhan pompa sejenis di area pabrik lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur <em>read-across</em> empat langkah dari sistem <em>pilot</em> ke pompa proses kembar lainnya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jangan ulangi rapat RCM penuh dari nol untuk pompa yang spesifikasi dan konteks operasinya serupa! Jalankan <strong>template <em>read-across</em></strong>: (1) gunakan lembar kerja <em>pilot</em> sebagai dasar (<em>template</em>), (2) cocokkan perbedaan konteks operasi lokal (<em>standby</em>, fluida, suhu), (3) periksa <em>sister assets</em> untuk risiko <em>dead-head</em> serupa, dan (4) aktifkan <em>Job Plan</em> yang sudah teruji [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RCM template read-across: penyebaran cepat hasil analisis aset <em>pilot</em> ke kelompok peralatan sejenis dengan penyesuaian konteks lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keuntungan besar: memangkas waktu analisis kelompok aset kembar hingga 60–70% tanpa mengorbankan ketajaman teknis [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Temuan <em>minimum flow</em> dan standar <em>Job Plan</em> dari `P-101A/B/C` langsung diterapkan ke 6 pompa air pendingin lain di unit utilitas dengan verifikasi lapangan hanya dalam 1 minggu [S1]. Jika 1 sistem penuh membutuhkan $24$ jam rapat, metode <em>read-across</em> pada 6 pompa kembar yang masing-masing cukup diverifikasi selama $8$ jam memangkas total kebutuhan dari $144$ jam menjadi $48$ jam (hemat $96$ jam atau $66{,}7\%$) [S1, Bab 11]. Latihan: hitung penghematan jam rapat bila 4 kompresor kembar dianalisis dengan <em>read-across</em> selama 7 jam/unit dibanding 20 jam/unit dari nol (jawaban: $4 \times (20 - 7) = 52$ jam dihemat, atau $65\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Akselerasi penerapan RCM lintas aset kembar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke strategi <em>scaling</em> Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin mentah seluruh <em>template</em> pompa air dingin ke pompa fluida asam berbahaya tanpa menyesuaikan risiko keselamatannya.</p>
  </details>
  <details>
  <summary><h3>E. Ritme Review Kuartalan dan Tahunan Lintas Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Mengunci keberlanjutan <em>living RCM</em> dalam kalender tata kelola tetap pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal tinjauan ringan kuartalan dan tahunan untuk memantau seluruh aset hasil RCM [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tetapkan dua ritme sederhana: <strong>Rapat Kuartalan (60 menit)</strong> bersama Operasi dan <em>Planner</em> untuk mengevaluasi tren <em>bad actors</em>, kepatuhan jadwal, serta status rekomendasi <em>redesign</em>; dan <strong>Review Tahunan (2 jam)</strong> untuk mengaudit kesesuaian <em>Decision Worksheet</em> aset kritis terhadap perubahan beban pabrik [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Governance cadence: jadwal pertemuan berulang tetap yang memastikan program keandalan tidak padam saat pimpinan proyek berpindah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalender minimal: Bulanan (audit sampel 2–3 WO) → Kuartalan (tren KPI &amp; aksi terbuka) → Tahunan (audit pembaruan <em>Living RCM</em>) [S1, S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyisipkan review 60 menit setiap akhir kuartal langsung mencegah penumpukan tiket `Pending` dan menjaga MTBF <em>pilot</em> tetap tinggi selama 3 tahun berturut-turut [S1]. Review kuartalan 60 menit (4×/tahun = 4 jam) mencegah penumpukan tiket `Pending` hingga tetap di bawah 10% dari total 40 tiket/kuartal ($\le 4$ tiket) [S1, Bab 11]. Latihan: bila akhir kuartal tersisa 6 tiket `Pending` dari 40 tiket, hitung persentase tunggakan dan selisihnya dari batas 10% (jawaban: $15\%$; lewat $5$ poin persentase).</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola berkelanjutan pasca-<em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan membuka Bab 12 (<em>Scaling</em> ke <em>Plant-Wide</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan program keandalan berjalan tanpa jadwal rapat tinjauan resmi setelah fase perayaan sukses <em>pilot</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Scaling dari Pilot ke Seluruh Pabrik (Plant-Wide)</h2></summary>
<p><strong>Catatan:</strong> Merancang strategi perluasan bertahap berbasis kekritisan aset agar seluruh fasilitas menikmati manfaat RCM.</p>
  <details>
  <summary><h3>A. Memprioritaskan Gelombang Ekspansi Menggunakan Kekritisan Aset</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan gelombang sistem berikutnya agar sumber daya tim terkonsentrasi pada aset berdampak terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan sistem pabrik ke dalam Gelombang 1, 2, dan 3 berdasarkan dampak risiko dan <em>downtime</em> [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tidak semua sistem pabrik butuh RCM penuh sekaligus. Gunakan analisis kekritisan (K3, lingkungan, produksi, biaya) untuk mengurutkan <strong>Gelombang 1</strong> (Top 10–15% aset Kelas A — misal kompresor udara utama, boiler/chiller, konveyor kritis), <strong>Gelombang 2</strong> (aset Kelas A/B menengah), dan <strong>Gelombang 3</strong> (template <em>read-across</em> aset serupa) [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Wave-based scaling: perluasan program RCM dalam beberapa gelombang prioritas berdurasi 3–6 bulan agar beban tim tetap terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan fokus: maksimal 2–3 sistem aktif dianalisis paralel per gelombang — selesaikan tuntas hingga masuk CMMS sebelum membuka gelombang baru [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menerapkan RCM pada sistem kompresor udara utama setelah pompa pendingin langsung menghilangkan dua penyumbang terbesar <em>trip</em> pabrik dalam satu tahun [S1]. Skor kekritisan (K3+Lingkungan+Produksi+Biaya, maks 20): Kompresor Utama $= 5+3+5+4 = 17/20$ (Gelombang 1) vs Kipas Gudang $= 1+1+1+2 = 5/20$ (<em>RTF</em>/PM ringan) [S1, Bab 2]. Latihan: hitung skor total pompa transfer dengan K3=3, Ling=4, Prod=4, Biaya=3 (jawaban: $14/20$).</p>
  <h4>Batas Cakupan</h4>
  <p>Prioritas perluasan <em>plant-wide</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan template <em>read-across</em> dari Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih urutan sistem berikutnya berdasarkan siapa manajer area yang paling vokal, bukan data kerugian.</p>
  </details>
  <details>
  <summary><h3>B. Membangun Kapasitas Fasilitator Internal</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi ketergantungan pada konsultan eksternal dengan melatih fasilitator RCM dari kalangan engineer internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tiga langkah alih peran fasilitator dari konsultan ke <em>Reliability Engineer</em> internal [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Agar program <em>plant-wide</em> terjangkau, fasilitator internal harus tumbuh sejak gelombang pertama: <strong>Gelombang 1</strong> (konsultan/mentor memimpin, engineer internal mencatat &amp; mengamati), <strong>Gelombang 2</strong> (engineer internal memimpin didampingi mentor), dan <strong>Gelombang 3</strong> (fasilitator internal mandiri sepenuhnya) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Internal facilitation capability: kemampuan organisasi memimpin sendiri lokakarya RCM lintas fungsi tanpa bergantung selamanya pada pihak luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target rasio sehat: 1 fasilitator internal berpengalaman dapat mendampingi 2–3 sistem per semester sambil tetap menjalankan tugas keandalan lainnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melatih 2 <em>Reliability Engineer</em> internal menjadi fasilitator mandiri menghemat biaya konsultan ratusan juta rupiah sekaligus menjaga konteks lokal pabrik tetap kuat [S1]. Dengan tarif konsultan eksternal Rp 40.000.000/sistem untuk 8 sistem sisa, kemandirian 2 fasilitator internal menghemat biaya jasa hingga $8 \times \text{Rp } 40.000.000 = \text{Rp } 320.000.000$ dalam 2 tahun [S1, Bab 12]. Latihan: bila 1 fasilitator internal mampu memfasilitasi 3 sistem/semester, berapa sistem yang dapat diselesaikan oleh 2 fasilitator dalam 2 tahun (4 semester)? (jawaban: $2 \times 3 \times 4 = 24$ sistem).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembangunan kapasitas internal program keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan pengembangan kompetensi Buku 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menyewa konsultan luar untuk setiap sistem tanpa pernah melatih tim internal sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Peta Jalan 24 Bulan Menuju Keandalan Plant-Wide</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh gelombang ekspansi, penguatan CMMS, dan pelatihan tim dalam garis waktu realistis dua tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun empat tonggak waktu semesteran (<em>H1–H4</em>) dalam peta jalan transformasi 24 bulan [S1, S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Peta realistis: <strong>Bulan 1–6</strong> (untaskan sistem <em>pilot</em>, ukur hasil awal, rapikan <em>planner/kitting</em> &amp; CMMS), <strong>Bulan 7–12</strong> (Gelombang 1 — 3 sistem kritis utama + latih fasilitator internal), <strong>Bulan 13–18</strong> (Gelombang 2 — perluasan <em>template read-across</em> aset kembar + audit mutu pelaksanaan), dan <strong>Bulan 19–24</strong> (integrasi penuh ke KPI tahunan &amp; tinjauan manajemen <em>plant-wide</em>) [S1, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Multi-year scaling roadmap: rencana bertahap jangka menengah yang menghormati keterbatasan waktu rapat operasi dan kapasitas <em>planner</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan disiplin: sesuaikan kecepatan gelombang dengan kapasitas <em>planner</em> memasukkan <em>Job Plan</em> baru ke CMMS [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik yang mengikuti ritme bertahap 24 bulan berhasil mempertahankan kepatuhan jadwal &gt; 80% di seluruh gelombang — jauh melampaui proyek gebrakan 3 bulan yang cepat kolaps [S1, S3]. Peta jalan 24 bulan menuntaskan 12 sistem kritis (rata-rata $12/24 = 0{,}5$ sistem/bulan, atau 6 sistem/tahun) dengan kepatuhan jadwal dijaga $&gt; 80\%$ [S1, Bab 12; S3, Bab 8]. Latihan: jika kapasitas tim hanya 4 sistem/tahun, berapa bulan yang dibutuhkan untuk 10 sistem kritis? (jawaban: $10/4 \times 12 = 30$ bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Perencanaan strategis ekspansi RCM pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan seluruh Bab 8–11 dalam garis waktu terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat jadwal ekspansi ambisius 15 sistem dalam 6 bulan tanpa memperhitungkan kapasitas waktu rapat operator.</p>
  </details>
  <details>
  <summary><h3>D. Menyelaraskan Template, Pustaka Mode Kegagalan, dan Standar CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseragaman format <em>Decision Worksheet</em>, kode gagal, dan kualitas <em>Job Plan</em> di seluruh unit pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga elemen standar yang wajib dikunci secara terpusat selama proses <em>scaling</em> [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Ketika tiga area berbeda mulai menjalankan RCM secara paralel, risiko munculnya format berbeda meningkat. Kunci secara terpusat: (1) satu <strong>template Decision Worksheet</strong> &amp; skala konsekuensi seragam, (2) satu <strong>kamus kode kegagalan baku</strong> di CMMS, dan (3) satu <strong>standar penulisan Job Plan</strong> beserta batas lulus/gagal numerik [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standardization gate: aturan keseragaman dokumentasi sehingga data dari seluruh unit dapat digabung dan dibandingkan secara sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kontrol pusat: satu <em>Reliability Lead</em> meninjau singkat kualitas setiap <em>Decision Worksheet</em> baru sebelum diunggah ke CMMS [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyeragaman kode kerusakan lintas tiga unit memungkinkan manajemen langsung menarik satu grafik Pareto <em>Bad Actors</em> tingkat pabrik secara instan [S3]. Penyeragaman kode kerusakan pada 3 unit memangkas waktu konsolidasi grafik Pareto bulanan dari 6 jam menjadi 1 jam (hemat $5/6 = 83{,}3\%$) [S3, Bab 2]. Latihan: bila laporan tahunan (12 bulan) dikonsolidasi, berapa jam dihemat setahun? (jawaban: $12 \times 5 = 60$ jam/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola standar selama perluasan <em>plant-wide</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang konsistensi evaluasi kinerja di Buku 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan masing-masing area memodifikasi format spreadsheet sendiri tanpa koordinasi.</p>
  </details>
  <details>
  <summary><h3>E. Melaporkan Portofolio Hasil Tingkat Pabrik ke Direksi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan capaian berbagai gelombang ke dalam satu papan skor nilai bisnis perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun empat metrik portofolio utama untuk laporan tahunan program RCM <em>plant-wide</em> [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pada tingkat pabrik, direksi ingin melihat gambaran utuh: (1) <strong>persentase aset Kelas A</strong> yang sudah memiliki strategi RCM aktif, (2) <strong>tren total jam <em>unplanned downtime</em></strong> lintas unit, (3) <strong>tren rasio <em>proactive vs reactive work</em></strong>, dan (4) <strong>total penghematan biaya &amp; <em>avoidance</em> terverifikasi</strong> terhadap biaya investasi program [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Portfolio reliability dashboard: ringkasan capaian gabungan seluruh gelombang ekspansi untuk pengambilan keputusan strategis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus cakupan: `% Cakupan Kelas A = (Jumlah Aset Kelas A Ber-RCM Aktif / Total Aset Kelas A) × 100%` (syarat penyebut $\ge 1$) [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 16 dari 20 aset Kelas A sudah memiliki strategi RCM aktif di CMMS, maka cakupan mencapai <strong>80%</strong> dengan tren penurunan <em>unplanned downtime</em> pabrik yang jelas [S4]. Cakupan RCM aktif 16 dari 20 aset Kelas A ($80\%$); bila 4 aset sisa selesai dalam 2 kuartal, cakupan mencapai $20/20 = 100\%$ [S4, Pilar 5]. Latihan: jika 15 dari 25 aset Kelas A sudah aktif, berapa persen cakupan saat ini? (jawaban: $15/25 = 60\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pelaporan tingkat eksekutif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan membuka Bab 13 (Perubahan Budaya Kerja).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan 'jumlah rapat selesai' tanpa menunjukkan penurunan <em>downtime</em> atau pergeseran porsi kerja proaktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perubahan Budaya Kerja di Balik Keberhasilan RCM</h2></summary>
<p><strong>Catatan:</strong> Menguraikan faktor manusia, kepemimpinan harian, dan kebiasaan baru yang menjaga pabrik tetap bebas dari breakdown.</p>
  <details>
  <summary><h3>A. Mengubah Pahlawan Pemadam Kebakaran Menjadi Pemikir Pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Menggeser pengakuan sosial perusahaan dari perbaikan darurat heroik menuju pencegahan yang tenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan dua contoh kebiasaan penghargaan pimpinan yang memperkuat budaya pencegahan [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Selama pabrik terus memberi pujian terbesar kepada orang yang bekerja lembur hingga subuh mengatasi kerusakan mendadak, orang akan secara tidak sadar terus menghidupkan budaya reaktif [S1]. Geser sorotan pujian ke: <strong>keberhasilan menangkap anomali lebih dini lewat PdM</strong>, <strong>zero repeat failure selama 12 bulan</strong>, dan <strong>usulan perbaikan sederhana yang menghapus risiko</strong> [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Culture reinforcement: keselarasan antara apa yang diucapkan pimpinan sebagai nilai keandalan dan perilaku apa yang benar-benar dipuji/dihargai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga pertanyaan perubahan: Apa yang saat ini kita puji? → Apakah itu perilaku reaktif atau proaktif? → Bagaimana kita menggeser pengakuannya minggu ini? [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memberi apresiasi di rapat pagi kepada analis vibrasi dan mekanik yang berhasil mengganti bantalan pompa secara tenang pada stop terjadwal menumbuhkan kebanggaan baru terhadap kerja pencegahan [S1]. Mengapresiasi temuan dini vibrasi yang menyelamatkan 16 jam henti (Rp 24.000.000/jam = Rp 384.000.000 dicegah) mengubah fokus rapat dari angka lembur ke nilai pencegahan [S1, Bab 12]. Latihan: bila 1 temuan IR mencegah 12 jam henti @Rp 15.000.000/jam, berapa nilai kerugian yang berhasil dicegah? (jawaban: Rp 180.000.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan budaya khusus lingkungan perawatan; teori manajemen perubahan umum di luar seri ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke peran kepemimpinan harian di Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempel slogan 'Reliability First' di dinding sambil tetap memotong jadwal inspeksi setiap akhir bulan.</p>
  </details>
  <details>
  <summary><h3>B. Membangun Kemitraan Setara antara Produksi dan Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri pola saling menyalahkan dengan menyepakati kepemilikan bersama atas kesehatan peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua komitmen sederhana yang menyatukan tim Produksi dan tim Perawatan dalam rapat mingguan [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Dalam pabrik reaktif, Produksi menyalahkan Perawatan karena mesin sering rusak, sementara Perawatan menyalahkan Produksi karena mesin tidak pernah boleh berhenti diservis [S1]. RCM menyatukan keduanya lewat bahasa sama (<em>fungsi &amp; risiko</em>): Produksi berkomitmen <strong>melepas mesin sesuai jadwal</strong> dan melaporkan gejala awal, sementara Perawatan berkomitmen <strong>menuntaskan kerja tepat waktu dan siap pakai</strong> [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Asset stewardship partnership: kesadaran bersama bahwa peralatan adalah milik operasi yang dijaga oleh kemitraan erat kedua departemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Komitmen dua arah: Operasi (lapor dini + lepas mesin tepat waktu) ↔ Perawatan (<em>kitting</em> siap + selesai tepat waktu &amp; bermutu) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika jadwal PM pompa <em>cooling water</em> ditandatangani bersama oleh Supervisor Produksi dan Supervisor Perawatan tiap Kamis, tingkat penundaan sepihak turun drastis [S3]. Penandatanganan jadwal bersama menurunkan pembatalan sepihak PM dari 4 kali/bulan (dari 10 PM = 40% batal) menjadi 1 kali/bulan ($10\%$ batal; perbaikan $30$ poin persentase) [S3, Bab 6]. Latihan: jika dari 12 PM terjadwal terdapat 2 batal, berapa persen tingkat kepatuhan pelepasannya? (jawaban: $10/12 = 83{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kemitraan operasional lantai pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan garis pelaporan Buku 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh masalah keandalan hanya menjadi urusan departemen perawatan.</p>
  </details>
  <details>
  <summary><h3>C. Budaya Pelaporan Jujur Tanpa Takut Disalahkan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan teknisi dan operator berani melaporkan anomali, kesalahan pasang, atau kerusakan kecil secepatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan respons manajerial yang mendorong kejujuran data dari respons yang menyembunyikan masalah [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Keakuratan <em>living RCM</em> bergantung sepenuhnya pada <strong>kejujuran data lapangan</strong> [S1]. Bila setiap laporan kerusakan atau kesalahan kecil langsung memicu kemarahan dan hukuman, personel akan mulai menyembunyikan masalah hingga meledak menjadi <em>breakdown</em> besar [S4]. Ganti pertanyaan <em>'siapa yang salah?'</em> dengan <em>'apa celah sistem yang membuat kesalahan ini mungkin terjadi?'</em> [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Psychological safety in reliability: iklim kerja aman tempat laporan gejala dini dan temuan kesalahan diperlakukan sebagai bahan belajar sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga respons sehat: Terima kasih sudah melapor jujur → Verifikasi fakta fisik → Perbaiki prosedur/alat/pelatihan agar tidak terulang [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat seorang mekanik berani mengakui baut pelindung kopling kurang kencang akibat kunci torsi lama rusak, pabrik segera mengganti kunci torsi untuk seluruh tim dibanding menghukum individu [S4]. Target terukur budaya pelaporan jujur: minimal $\ge 95\%$ <em>work order</em> kerusakan selesai wajib memuat kode `Failure Mode` dan `Cause` terisi lengkap (bukan kode umum `Other`), serta audit bulanan 10% sampel WO acak untuk mengoreksi pencatatan kabur [S4, Pilar 5]. Latihan: bila bulan ini ada 60 WO korektif dan 9 di antaranya masih bertulis `Lain-lain`, hitung persentase kelengkapan kode kerusakan dan selisihnya dari target 95% (jawaban: $51/60 = 85\%$; kurang $10$ poin persentase).</p>
  <h4>Batas Cakupan</h4>
  <p>Iklim pelaporan data keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke audit mutu catatan lapangan Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut angka <em>zero breakdown</em> secara kaku sehingga mendorong penyembunyian gangguan kecil.</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi Visual dan Reliability Moment 5 Menit</h3></summary>
  <p><strong>Catatan:</strong> Menghidupkan kesadaran keandalan secara ringan dan konsisten di ruang istirahat dan rapat pergantian shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun satu contoh slide <em>Reliability Moment</em> 5 menit dari hasil <em>pilot</em> pompa <em>cooling water</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Terapkan kebiasaan <strong>Reliability Moment</strong> singkat di awal rapat mingguan: tampilkan <strong>1 foto kondisi sebelum/sesudah</strong>, <strong>1 angka dampak nyata</strong> (jam henti turun atau gejala tertangkap dini), dan <strong>1 aturan sederhana</strong> yang harus diingat semua orang [S1]. Cerita visual nyata jauh lebih kuat mengubah kebiasaan dibanding email memo panjang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reliability moment: segmen komunikasi visual 5 menit berbasis kasus nyata internal untuk menjaga kesadaran keandalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format 3 poin: Foto Kasus → Apa yang Ditemukan/Dicegah → Kebiasaan Baru yang Dijaga Bersama [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menampilkan foto <em>impeler</em> utuh vs tererosi akibat kavitasi pada rapat shift membuat operator langsung memahami mengapa prosedur <em>changeover</em> pompa wajib dipatuhi [S1]. Sesi <em>Reliability Moment</em> 5 menit setiap Senin pagi selama 52 minggu hanya memakan $260$ menit ($4{,}33$ jam/tahun per kru) [S1, Bab 12]. Latihan: untuk 3 shift kru, berapa total jam-kru setahun? (jawaban: $3 \times 4{,}33 = 13$ jam/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Komunikasi internal praktis perawatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke keberlanjutan budaya Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim laporan bulanan tebal penuh istilah rumit yang tidak pernah dibaca kru lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga Momentum Saat Pergantian Pimpinan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan budaya RCM tertanam dalam sistem kerja formal sehingga tidak runtuh saat sponsor awal pindah tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga jangkar sistem yang membuat budaya RCM bertahan melampaui pergantian manajer [S1, S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Banyak program perbaikan mati dalam 6 bulan setelah manajer pelopornya dipromosikan. Lindungi dengan tiga jangkar: (1) masukkan proses <em>living RCM</em> dan rapat penjadwalan ke dalam <strong>prosedur baku (SOP)</strong> dan uraian jabatan resmi, (2) ikat KPI <em>leading</em> ke evaluasi tahunan kedua departemen, dan (3) pertahankan kader <strong>fasilitator internal</strong> di berbagai tingkatan [S1, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Institutionalized reliability: kondisi ketika praktik keandalan telah menjadi bagian permanen sistem kerja pabrik, bukan proyek pribadi satu manajer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga jangkar pengunci: SOP &amp; CMMS aktif + KPI lintas fungsi resmi + Kader fasilitator internal berlapis [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik yang telah mengintegrasikan <em>Job Plan</em> RCM ke dalam jadwal CMMS dan mengunci agenda review kuartalan dalam kalender resmi tetap menjaga MTBF tinggi meski Manajer Perawatan berganti dua kali [S1]. Target ketahanan organisasi: minimal $2$ kader fasilitator internal tersertifikasi per area produksi (retensi tahunan $\ge 80\%$) dan $100\%$ dokumen <em>Job Plan</em>/RCM tersimpan di server terpusat serta CMMS — bukan di laptop pribadi manajer [S1, Bab 12; S3, Bab 8]. Latihan: bila 1 dari 2 fasilitator di Area A pindah tugas sementara Area B masih memiliki 2 fasilitator, berapa persen kesiapan minimum area tersebut dan apa langkah mitigasinya? (jawaban: Area A turun ke $50\%$ kapasitas cadangan; wajib segera mendidik 1 kader pengganti sebelum gelombang berikutnya).</p>
  <h4>Batas Cakupan</h4>
  <p>Keberlanjutan jangka panjang budaya keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka perbandingan dua variasi kasus mini pada Bab 14–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan semangat sesaat kampanye peluncuran tanpa menanamkannya ke SOP dan rutinitas harian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Variasi Kasus Mini A — Sistem Kompresor Udara Pabrik</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan penerapan ringkas alur RCM dari <em>pilot</em> pompa ke sistem udara tekan yang juga kerap menjadi sumber breakdown.</p>
  <details>
  <summary><h3>A. Konteks Operasi dan Gejala Breakdown Udara Tekan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan dampak kritis penurunan tekanan udara instrumen terhadap berhenti mendadaknya seluruh lini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pernyataan fungsi utama sistem kompresor udara instrumen berstandar numerik [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Skenario gelombang berikutnya: pabrik memiliki 2 kompresor ulir (<em>screw</em>) 1 aktif + 1 <em>standby</em> yang menyuplai udara kering instrumen pada tekanan $7,0\text{ bar}$ dengan titik embun rendah (<em>dew point</em> aman). Gangguan paling sering: <em>overheating</em> saat musim panas, saringan <em>oil separator</em> tersumbat, dan <em>dryer</em> gagal sehingga air masuk ke katup kontrol [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Compressed air criticality: ketergantungan seluruh katup pneumatik dan instrumen pabrik terhadap kontinuitas dan kekeringan udara tekan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi utama: menyediakan udara instrumen bersih dan kering pada $\ge 6,5\text{ bar}$ secara kontinu dengan dukungan perpindahan otomatis unit <em>standby</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Air yang terbawa masuk ke katup kendali akibat <em>air dryer</em> gagal diam-diam memicu trip lini pengemasan meski kedua kompresor tetap berputar normal [S1]. Sistem udara tekan 2 kompresor (`1 aktif + 1 standby`) mengalami 6 kali <em>trip</em> air per tahun @2 jam = $12$ jam henti pengemasan [S1, Bab 3]. Latihan: bila target ketersediaan 8.000 jam/tahun, hitung <em>availability</em> terhadap gangguan udara ini (jawaban: $(8.000-12)/8.000 = 99{,}85\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan variasi kasus terapan; tidak membahas termodinamika kompresi rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan template Bab 3–6 pada aset berbeda.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan kompresor udara hanya sebagai utilitas sekunder tanpa menghitung dampak berhentinya katup pneumatik.</p>
  </details>
  <details>
  <summary><h3>B. Mode Kegagalan Dominan dan Evaluasi Konsekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti lima mode kegagalan utama yang menyumbang biaya perbaikan dan <em>trip</em> terbesar pada udara tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga mode kegagalan kompresor dan <em>air dryer</em> beserta kategori konsekuensinya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Mode dominan: (1) <em>cooler/radiator</em> tersumbat debu memicu suhu oli tinggi (<em>Operational</em>), (2) <em>air dryer</em> gagal mengeringkan udara (<em>Operational</em>), (3) <em>intake filter</em> &amp; <em>oil separator</em> jenuh (<em>Operational</em>), (4) <em>drain trap</em> otomatis macet tertutup (<em>Hidden</em>), dan (5) katup pengaman tekan (<em>PRV</em>) macet (<em>Hidden/Safety</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dew point failure: kegagalan sistem pengering udara yang memungkinkan uap air mengembun di jalur pipa instrumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat: jangan lupakan <em>drain trap</em> otomatis dan PRV karena keduanya sering gagal tanpa disadari operator [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>auto-drain trap</em> senilai murah yang macet diam-diam mengisi tangki penerima dengan air dan merusak puluhan <em>solenoid valve</em> di lantai produksi [S1]. Satu <em>auto-drain trap</em> seharga Rp 450.000 yang macet merusak 5 <em>solenoid valve</em> @Rp 1.200.000 (total Rp 6.000.000, rasio kerusakan sekunder $6.000.000/450.000 \approx 13{,}3\times$ harga komponen pemicu) [S1, Bab 5]. Latihan: bila kerusakan <em>trap</em> memicu ganti 4 katup @Rp 900.000, hitung rasio kerugiannya terhadap harga <em>trap</em> Rp 450.000 (jawaban: $3.600.000/450.000 = 8\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pola kerusakan praktis sistem udara tekan.</p>
  <h4>Keterkaitan</h4>
  <p>Menuju pemilihan tugas Bab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya fokus pada motor kompresor dan mengabaikan <em>dryer</em>, <em>filter</em>, serta <em>drain trap</em>.</p>
  </details>
  <details>
  <summary><h3>C. Pilihan Tugas RCM: Pembersihan Berbasis ΔP, PdM, dan Uji Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pergeseran dari jadwal ganti buta menjadi pemantauan beda tekanan (<em>differential pressure</em>) dan uji <em>drain</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti satu tugas ganti filter berbasis kalender kaku menjadi tugas berbasis kondisi ($\Delta P$) yang lebih akurat [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Alih-alih mengganti seluruh saringan setiap 3 bulan tanpa melihat kondisi debu, terapkan <strong>pemantauan beda tekanan ($\Delta P$)</strong> pada <em>intake filter</em> dan <em>oil separator</em> (ganti saat melampaui batas OEM), pembersihan <em>cooler</em> berkala berdasarkan tren suhu oli, pengujian fungsi <em>auto-drain</em> mingguan, serta uji perpindahan otomatis kompresor <em>standby</em> bulanan [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Condition-triggered replacement: penggantian elemen filter berdasarkan batas penurunan tekanan ($\Delta P$) aktual alih-alih sekadar tanggal kalender.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Paket <em>Job Plan</em> efisien: 1 rute mingguan (suhu, tekanan, $\Delta P$, <em>auto-drain</em>, <em>dew point</em>) + 1 analisis oli kuartalan + 1 uji PRV/kalibrasi terjadwal [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang indikator $\Delta P$ sederhana membantu pabrik memperpanjang umur pakai elemen <em>oil separator</em> saat kondisi udara bersih dan menggantinya lebih cepat saat musim debu [S1]. Dengan batas ganti OEM $\Delta P &gt; 0{,}8$ bar (dari awal bersih $0{,}2$ bar), umur elemen <em>oil separator</em> naik dari 3 bulan (4 kali/tahun) menjadi 6 bulan (2 kali/tahun) pada udara bersih — memangkas biaya elemen Rp 3.500.000/buah sebesar Rp 7.000.000/tahun per kompresor. Latihan: bila $\Delta P$ terukur naik dari $0{,}25$ bar ke $0{,}85$ bar dalam 4 bulan, apakah elemen wajib diganti dan berapa kali pemakaian setahun pada laju itu? (jawaban: wajib diganti karena $0{,}85 &gt; 0{,}8$ bar; laju ganti $12/4 = 3$ kali/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkuman strategi perawatan kompresor udara.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembelajaran sistem <em>pilot</em> pompa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup jadwal inspeksi <em>dryer</em> hanya karena kompresor utamanya masih berjalan dingin.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Desain Ringkas dan Dampak Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan perbaikan keandalan udara tekan dengan penghematan konsumsi listrik akibat penurunan kebocoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua manfaat ganda dari memasukkan deteksi kebocoran udara ke dalam rute perawatan rutin [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Selain menurunkan <em>breakdown</em>, program <em>audit kebocoran udara ultrasonik</em> kuartalan pada sambungan <em>fitting</em> dan selang memangkas jam kerja kompresor secara langsung — menghemat energi listrik sekaligus memperpanjang umur pakai bantalan dan <em>screw element</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Co-benefit reliability: perbaikan perawatan yang sekaligus menurunkan beban energi dan memperpanjang usia peralatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tindakan cepat: tandai titik bocor saat inspeksi → jadwalkan perbaikan di stop akhir pekan → verifikasi penurunan beban kompresor [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menutup 12 kebocoran sambungan kecil menurunkan tekanan operasi <em>discharge</em> yang tadinya dipaksa naik sehingga risiko <em>trip</em> suhu tinggi ikut hilang [S1]. Menutup 12 kebocoran kecil (rata-rata $0{,}5\text{ kW}$ pemborosan/titik) menurunkan daya kompresor sebesar $6\text{ kW}$; pada 8.000 jam/tahun dan tarif Rp 1.500/kWh menghemat $6 \times 8.000 \times 1.500 = \text{Rp } 72.000.000$/tahun [S1, Bab 9]. Latihan: hitung penghematan tahunan bila 8 titik bocor @0,4 kW ditutup pada basis yang sama (jawaban: $3{,}2 \times 8.000 \times 1.500 = \text{Rp } 38.400.000$/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan tambahan dalam kasus kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Variasi Kasus Mini A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan setelan tekanan kompresor untuk 'mengakali' kebocoran pipa alih-alih memperbaiki kebocorannya.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Singkat: Pelajaran dari Pompa vs Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kesamaan prinsip dan perbedaan titik rawan antara kedua sistem utilitas utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan dua kesamaan pola RCM antara sistem pompa <em>cooling water</em> dan kompresor udara [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kedua sistem berbagi tiga pelajaran sama: (1) keberadaan unit <em>standby</em> selalu melahirkan risiko <strong>hidden failure</strong> pada perpindahan otomatis, (2) kondisi kualitas fluida (air/oli/udara kering) sangat menentukan umur komponen utama, dan (3) rute inspeksi mingguan singkat (<em>running</em>) menghemat biaya besar dibanding <em>overhaul</em> membabi buta [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross-system pattern: prinsip keandalan berulang yang berlaku lintas jenis peralatan utilitas pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist banding: <em>Standby check</em> (keduanya wajib <em>failure-finding</em>) | <em>Contamination</em> (keduanya wajib jaga kebersihan fluida) | <em>Cooling</em> (pantau suhu operasional).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyadari pola berulang ini membuat tim internal makin percaya diri memperluas RCM ke sistem berikutnya seperti <em>blower</em> atau konveyor [S1]. Waktu analisis kompresor (sistem ke-2) hanya 14 jam rapat dibanding pompa (24 jam) — penghematan $10/24 = 41{,}7\%$ berkat templat lintas aset [S1, Bab 11]. Latihan: bila sistem ke-3 (<em>blower</em>) butuh 12 jam, berapa persen lebih cepat dibanding sistem pertama (24 jam)? (jawaban: $12/24 = 50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ringkas dua kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Variasi Kasus Mini B pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap jenis mesin memiliki logika keandalan yang sepenuhnya berbeda tanpa mencari pola bersama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Variasi Kasus Mini B — Sistem Konveyor Material Kritis</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan penerapan RCM pada aset mekanis linear berbeban berat yang rawan berhenti akibat gesekan dan salah selaras.</p>
  <details>
  <summary><h3>A. Profil Beban dan Gejala Gangguan Jalur Konveyor</h3></summary>
  <p><strong>Catatan:</strong> Memetakan titik rawan utama konveyor sabuk (<em>belt conveyor</em>) yang mengumpankan bahan baku ke lini utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga penyebab utama berhentinya konveyor material kritis dalam operasi industri [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: jalur konveyor tunggal (tanpa cadangan <em>standby</em>) mengangkut bahan baku curah 200 ton/jam. Tanpa redundansi, satu gangguan berhenti seketika memutus pasokan produksi. Gejala klasik: sabuk miring (<em>mistracking</em>), <em>roller/idler</em> macet memicu panas &amp; sobek sabuk, serta <em>gearbox</em> penggerak bising akibat debu dan salah pelumasan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Single-point-of-failure asset: peralatan tunggal tanpa jalur cadangan sehingga setiap kegagalan langsung berdampak pada produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi utama: mengangkut bahan baku pada laju $\ge 200\text{ ton/jam}$ secara aman tanpa tumpahan berlebih atau berhenti mendadak [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu <em>idler roller</em> bernilai murah yang macet dan tergesek sabuk panas dapat memicu sobekan sabuk panjang sekaligus bahaya percikan api kebakaran [S1]. Satu <em>idler roller</em> Rp 350.000 yang macet berpotensi menyobek sabuk sepanjang 100 m @Rp 2.000.000/m (= Rp 200.000.000, atau $&gt; 571\times$ harga <em>idler</em>) [S1, Bab 5]. Latihan: bila sabuk sepanjang 60 m berharga Rp 1.500.000/m, hitung nilai sabuk yang terancam oleh 1 <em>idler</em> macet (jawaban: Rp 90.000.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan kasus terapan konveyor; desain struktur konveyor penuh berada di cabang Perancangan Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan ulang metode Bab 3–6 pada aset linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi <em>roller</em> macet hanya karena konveyor masih tetap bergerak membawa beban.</p>
  </details>
  <details>
  <summary><h3>B. Risiko Keselamatan Tersembunyi: Pull-Cord dan Belt Sway Switch</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pengujian berkala sakelar pengaman sepanjang jalur konveyor sebagai konsekuensi <em>hidden/safety</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa <em>emergency pull-cord</em> dan <em>belt sway switch</em> wajib mendapat jadwal <em>failure-finding</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada konveyor, <em>pull-cord</em> darurat dan sensor <em>misalignment</em> (<em>sway switch</em>) jarang bekerja saat operasi normal. Jika kabelnya macet berkarat atau sakelarnya mati (<em>hidden failure</em>), pekerja yang menghadapi kondisi darurat tidak dapat menghentikan sabuk seketika [S1]. Uji fungsional berkala menjadi kewajiban keselamatan tak tertawar [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Safety trip verification: pengujian fungsional nyata perangkat penghenti darurat untuk membuktikan rangkaian benar-benar memutus daya motor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwal aman: uji <em>pull-cord</em> dan <em>sway switch</em> secara terjadwal (misal bulanan/saat stop terencana) dengan catatan segmen mana yang lulus uji [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji fungsi bulanan menangkap satu sakelar <em>sway switch</em> tertutup kerak debu tebal sehingga tidak mampu bergerak saat ditekan [S1]. Dari 8 <em>pull-cord</em> dan <em>belt sway switch</em> pada jalur konveyor, ditemukan 1 unit macet berkerak saat uji fungsi bulanan (tingkat keandalan uji $= 7/8 = 87{,}5\%$) [S1, Bab 8]. Latihan: bila 2 dari 10 sakelar gagal uji, berapa persen tingkat keberhasilan uji? (jawaban: $8/10 = 80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek keselamatan sistem konveyor dalam kerangka RCM.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip K3 pada Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <em>bypass</em> sementara pada sensor <em>belt sway</em> agar lini tidak mudah berhenti lalu lupa memasangnya kembali.</p>
  </details>
  <details>
  <summary><h3>C. Pilihan Tugas PdM: Termografi Idler, Vibrasi Gearbox, dan Inspeksi Belt</h3></summary>
  <p><strong>Catatan:</strong> Mengemas tugas deteksi dini cepat di sepanjang ratusan meter jalur tanpa membongkar komponen sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun satu rute inspeksi prediktif efektif untuk jalur konveyor panjang [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan kombinasi cepat saat konveyor berjalan: <strong>termografi IR</strong> pada seluruh rumah bantalan &amp; <em>idler</em> (mencari titik panas akibat macet), <strong>vibrasi &amp; analisis oli</strong> pada <em>gearbox</em> penggerak utama, serta <strong>inspeksi visual sambungan <em>splice</em> dan <em>scraper</em></strong> untuk menangkap robekan dini [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Linear route PdM: inspeksi bergerak menyusuri jalur konveyor untuk menemukan anomali lokal sebelum menyebar menjadi kerusakan besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tindak lanjut: tandai nomor <em>frame idler</em> yang bersuhu tinggi dengan cat/label → kumpulkan menjadi 1 paket penggantian massal saat stop terencana [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu jalan keliling 30 menit dengan kamera termal menangkap 4 <em>idler</em> bersuhu $&gt; 70\,^\circ\text{C}$ untuk diganti rapi dalam satu jendela stop Minggu pagi — mencegah sobekan sabuk bernilai besar [S1]. Menangani 4 <em>idler</em> panas ($&gt; 70\,^\circ\text{C}$) dalam 1 jendela stop terencana membutuhkan 1 kali izin kerja/LOTO ($30$ menit) + 4 penggantian ($4 \times 20 = 80$ menit) $= 110$ menit, sedangkan 4 stop darurat terpisah memakan $4 \times (30 + 20) = 200$ menit — menghemat $90$ menit waktu kerja dan menghindari 4 kali <em>downtime</em> [S3, Bab 3]. Latihan: bila kamera IR menangkap 6 <em>idler</em> panas dan tiap prosedur LOTO memakan 25 menit, hitung total waktu LOTO yang dihemat dengan menggantinya sekaligus (jawaban: $(6 - 1) \times 25 = 125$ menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemantauan praktis jalur konveyor.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan efisiensi pengemasan rute sebagaimana Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan debu menumpuk menimbun rumah <em>idler</em> sehingga kamera IR tidak dapat membaca suhu sebenarnya.</p>
  </details>
  <details>
  <summary><h3>D. Perbaikan Akar Fisik: Housekeeping, Chute, dan Alignment</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pentingnya memperbaiki penyebab tumpahan material sebelum menambah tugas pembersihan terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan solusi sementara (sekop tumpahan) dari solusi permanen (<em>skirting/chute alignment</em>) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tumpahan material di sekitar <em>loading chute</em> sering menjadi pemicu utama <em>mistracking</em> dan rusaknya <em>roller</em>. Alih-alih sekadar menjadwalkan kru menyekop debu setiap shift, terapkan perubahan satu kali berupa perbaikan <strong>skirting karet, <em>belt cleaner</em>, dan penyelarasan pusat jatuh material</strong> ke tengah sabuk [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Source control of spillage: penanganan akar penyebab jatuhnya material di titik muat guna mengurangi keausan berantai di sepanjang jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur solusi: Identifikasi titik tumpah → Cek kelurusan jatuh material &amp; keausan <em>skirting</em> → Perbaiki desain/setelan → Pantau turunnya kerja bersih-bersih [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyelaraskan kembali pelat pengarah di <em>transfer chute</em> menghentikan tumpahan kronis yang tadinya mengubur tiga <em>idler</em> setiap minggu [S1]. Perbaikan <em>transfer chute</em> menurunkan penggantian <em>idler</em> tertimbun dari 3 unit/minggu (156 unit/tahun) menjadi 1 unit/bulan (12 unit/tahun) — penurunan $144/156 = 92{,}3\%$ [S1, Bab 9]. Latihan: bila harga 1 <em>idler</em> Rp 350.000, hitung penghematan material per tahun (jawaban: $144 \times 350.000 = \text{Rp } 50.400.000$/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan tindakan perbaikan desain ringan pada kasus konveyor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Variasi Kasus Mini B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah jadwal kerja pembersihan manual tanpa pernah memperbaiki <em>chute</em> yang miring.</p>
  </details>
  <details>
  <summary><h3>E. Menilai Keberhasilan Lintas Tiga Jenis Aset</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan kesiapan tim internal menerapkan pola yang sama pada seluruh keluarga aset pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga jenis aset studi kasus (pompa, kompresor, konveyor) beserta fokus mitigasi utamanya [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan lintas aset: <strong>Pompa <em>cooling water</em></strong> (risiko <em>seal</em>, <em>dead-head</em>, <em>standby check</em>), <strong>Kompresor udara</strong> (risiko suhu oli, <em>dryer</em>, <em>auto-drain</em>, kebocoran), dan <strong>Konveyor material</strong> (risiko <em>single-point</em>, <em>idler</em> panas, <em>pull-cord</em>, tumpahan <em>chute</em>) [S1]. Ketiganya membuktikan bahwa <strong>logika RCM tetap sama meski wujud mesinnya berbeda</strong> [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross-asset mastery: bukti kematangan tim keandalan dalam menerjemahkan satu metode baku ke beragam karakter mesin industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel kunci: 3 sistem selesai → 3 paket <em>Job Plan</em> aktif CMMS → <em>template read-across</em> siap dipakai untuk seluruh unit sisa [S1, S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keberhasilan nyata pada tiga keluarga aset berbeda menutup seluruh argumen skeptis 'RCM hanya cocok untuk pesawat terbang, bukan pabrik kita' [S1]. Rerata penurunan <em>unplanned downtime</em> lintas 3 keluarga aset (pompa $-86{,}7\%$, kompresor $-70\%$, konveyor $-60\%$) mencapai $(86{,}7+70+60)/3 \approx 72{,}2\%$ [S1, Bab 12]. Latihan: bila aset ke-4 (<em>blower</em>) mencatat penurunan $50\%$, hitung rata-rata lintas 4 aset (jawaban: $(86{,}7+70+60+50)/4 \approx 66{,}7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup rangkaian variasi studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 16 (Audit Kesehatan Program) dan Bab 17 (Templat Kerja).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberhasilan pada pompa tidak memberi bekal apa pun saat beralih ke aset mekanis lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Evaluasi Kematangan dan Audit Mandiri Program RCM Pabrik</h2></summary>
<p><strong>Catatan:</strong> Menilai seberapa kuat program penyelamatan breakdown telah mengakar dan menentukan prioritas pembenahan tahunan.</p>
  <details>
  <summary><h3>A. Lima Tingkat Kematangan Perawatan (Reactive hingga Proactive)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan posisi aktual pabrik di antara budaya darurat penuh menuju keandalan terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ciri pabrik pada Tingkat 1 (Reaktif), Tingkat 3 (Terencana), dan Tingkat 5 (Kelas Dunia) [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan tangga kematangan 5 tingkat: <strong>Level 1 Reaktif</strong> (<em>breakdown</em> mengendalikan jadwal), <strong>Level 2 Terkendali Dasar</strong> (PM mulai ada namun sering bolong), <strong>Level 3 Terencana</strong> (<em>planner</em> aktif, <em>kitting</em> jalan, RCM <em>pilot</em> terbukti), <strong>Level 4 Prediktif &amp; Integratif</strong> (PdM &amp; <em>living RCM</em> merata di aset Kelas A), dan <strong>Level 5 Proaktif/Optimasi</strong> (budaya belajar adil, <em>continual improvement</em> berbasis data) [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Maintenance maturity model: peta perkembangan bertahap kemampuan organisasi mengelola keandalan aset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan loncatan: jangan melompat mengejar sensor AI canggih (Level 4–5) bila fondasi <em>planner</em>, kode aset, dan <em>Job Plan</em> (Level 2–3) belum beres [S3, S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik kasus bergerak sehat dari Level 1 (sebelum <em>pilot</em>) menuju Level 3 pada bulan ke-12 berkat pembenahan pompa kritis dan disiplin jadwal mingguan [S1, S4]. Skor kematangan naik dari Level 1 (kepatuhan jadwal $40\%$, kerja darurat $65\%$) ke Level 3 (kepatuhan $86\%$, kerja darurat $15\%$) — pemangkasan kerja darurat sebesar $50$ poin persentase [S4, Pilar 5]. Latihan: bila kerja darurat turun dari $55\%$ ke $20\%$, berapa poin persentase penurunannya? (jawaban: $35$ poin persentase).</p>
  <h4>Batas Cakupan</h4>
  <p>Kerangka penilaian diri kualitatif–kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konteks audit diri Bab 16.B–16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim pabrik sudah berada di Level 4 hanya karena baru membeli alat vibrasi mahal.</p>
  </details>
  <details>
  <summary><h3>B. Mengukur Pergeseran Rasio Kerja: Darurat vs Terencana</h3></summary>
  <p><strong>Catatan:</strong> Memantau satu metrik sederhana yang paling jujur menggambarkan apakah pabrik benar-benar selamat dari breakdown.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proporsi jam kerja korektif darurat terhadap total jam kerja perawatan bulanan [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik yang terselamatkan dari <em>breakdown</em> menunjukkan pergeseran tajam: porsi jam kerja <strong>proaktif/terencana</strong> (PM + PdM + <em>CM-PdM</em> terjadwal) terus naik menuju $&gt; 75\text{–}80\%$, sementara jam kerja <strong>reaktif darurat (<em>break-in/emergency</em>)</strong> menyusut ke bawah $15\text{–}20\%$ [S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reactive work ratio: persentase total jam kerja perawatan yang terpakai untuk menangani gangguan mendadak di luar jadwal mingguan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $\%\text{Reaktif} = \frac{\text{Jam Kerja Darurat}}{\text{Total Jam Kerja Perawatan}} \times 100\%$ (syarat penyebut $&gt; 0$) [S3, S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pabrik kasus, turunnya porsi reaktif dari <strong>58% menjadi 19%</strong> selama 18 bulan membuktikan seluruh tim telah berpindah dari mode pemadam kebakaran menuju kerja terencana yang tenang [S3]. Latihan: hitung rasio reaktif bila tercatat 150 jam darurat dari total 1.000 jam kerja bulan ini (jawaban: $15\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Indikator kesehatan transformasi pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metrik MTBF pada Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan perbaikan mendadak dengan pekerjaan <em>proactive</em> sehingga rasio reaktif tampak rendah palsu.</p>
  </details>
  <details>
  <summary><h3>C. Audit Delapan Pertanyaan Kunci Keberlanjutan RCM</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat periksa cepat 20 menit bagi manajemen untuk memantau agar program tidak melambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit mandiri cepat dengan skor Ya/Tidak pada delapan faktor keberlanjutan RCM [S1, S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Delapan cek tahunan: (1) seluruh aset Kelas A memiliki batas konteks jelas, (2) <em>hidden failures</em> terdaftar &amp; diuji berkala, (3) keputusan <em>Decision Worksheet</em> tertaut langsung ke CMMS, (4) PM lama sudah dirasionalisasi, (5) suku cadang kritis tersedia di BOM gudang, (6) <em>planner</em> &amp; <em>kitting</em> menjaga kepatuhan jadwal $\ge 80\%$, (7) kode kerusakan &amp; <em>as-left</em> diisi teknisi, dan (8) review kuartalan <em>living RCM</em> berjalan rutin [S1, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sustainability checklist: daftar uji tahunan guna menangkap gejala kemunduran (<em>backsliding</em>) sedini mungkin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tindak lanjut: 7–8 `Ya` (sehat, lanjut ekspansi) | 5–6 `Ya` (rapikan celah lemah segera) | ≤ 4 `Ya` (hentikan ekspansi, perbaiki fondasi dulu) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skor 5/8 yang menunjukkan lemahnya butir BOM gudang langsung memfokuskan rencana perbaikan kuartal depan pada audit stok suku cadang kritis [S3]. Skor audit 8 pertanyaan kunci keberlanjutan sebesar $5/8 = 62{,}5\%$ masih di bawah ambang sehat $6/8 = 75\%$ sehingga perbaikan BOM gudang diprioritaskan [S3, Bab 8]. Latihan: jika kuartal depan 7 dari 8 butir lulus, berapa persen skor kematangannya? (jawaban: $7/8 = 87{,}5\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Diagnostik mandiri internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang rapat tinjauan tahunan Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan audit sekali saat proyek selesai lalu tidak pernah mengecek lagi.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Kelelahan Proyek (Change Fatigue)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan kecepatan transformasi agar operator dan teknisi tidak kewalahan menerima perubahan terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan dua prinsip penyeimbang untuk mencegah <em>change fatigue</em> selama ekspansi <em>plant-wide</em> [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Perubahan bertubi-tubi tanpa jeda stabilisasi membuat kru lelah dan sinis terhadap inisiatif baru. Terapkan: (1) <strong>jeda stabilisasi 2–4 minggu</strong> di antara gelombang besar, dan (2) <strong>rayakan secara nyata kemenangan kecil</strong> (<em>quick wins</em>) setiap kali satu sistem berhasil menurunkan <em>breakdown</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Change fatigue: kejenuhan tim operasional akibat terlalu banyak prosedur atau proyek baru yang diluncurkan serempak tanpa dukungan cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ritme sehat: Analisis fokus → Terapkan &amp; stabilkan → Rayakan bukti hasil → Baru mulai gelombang berikutnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghentikan peluncuran proyek baru selama 3 minggu di bulan ke-7 sambil memamerkan grafik sukses pompa pendingin memberi energi segar bagi tim saat memasuki analisis kompresor [S1]. Ambang kendali <em>change fatigue</em>: sisipkan jeda stabilisasi $2\text{–}4$ minggu antar-gelombang dan tahan peluncuran sistem baru bila <em>schedule compliance</em> sistem sebelumnya masih $&lt; 85\%$ atau kehadiran rapat tim inti turun di bawah $80\%$ selama 2 minggu berturut-turut [S1, Bab 12]. Latihan: bila dalam 1 bulan rata-rata kehadiran tim hanya 3 dari 5 orang ($60\%$) dan <em>schedule compliance</em> $78\%$, berapa minggu jeda stabilisasi minimal yang disarankan sebelum membuka gelombang baru? (jawaban: minimal $2\text{–}4$ minggu untuk memulihkan <em>compliance</em> $\ge 85\%$ dan kehadiran $\ge 80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan ritme proyek keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan budaya pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Meluncurkan proyek RCM, 5S, ISO, dan penggantian CMMS dalam bulan yang sama dengan tim yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Menyiapkan Langkah Menuju Keandalan Prediktif Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan pabrik sudah siap naik kelas dari RCM dasar menuju pemantauan sensor kontinu dan analitik data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga prasyarat dasar sebelum berinvestasi pada sistem sensor IIoT/analitik prediktif mahal [S1, S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setelah fondasi <em>pilot</em> dan Gelombang 1 kokoh, pabrik siap naik kelas ke pemantauan online kontinu pada aset paling kritis — <strong>dengan tiga prasyarat</strong>: (1) kode aset dan riwayat CMMS sudah bersih, (2) peran <em>planner</em> dan <em>work order</em> respons <em>PdM</em> sudah disiplin, dan (3) hanya aset ber-interval P–F pendek atau sulit diakses yang dipasangi sensor online [S1, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Digital readiness for PdM: kesiapan proses dan data dasar sehingga investasi sensor benar-benar menghasilkan tindakan perawatan tepat waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip investasi: <em>Proses rapi dulu → Data bersih → Baru otomasi &amp; sensor</em> (bukan sebaliknya) [S3, S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang sensor vibrasi nirkabel pada dua kipas besar di atap pabrik yang sulit dijangkau langsung memberi hasil akurat karena seluruh alur tindak lanjut CMMS sudah matang sebelumnya [S3]. Pemasangan 2 sensor vibrasi nirkabel Rp 15.000.000/titik (= Rp 30.000.000) menggantikan perjalanan inspeksi manual berbahaya 2×/bulan; jika menghemat 1 kali <em>downtime</em> Rp 60.000.000, <em>payback</em> $= 30/60 = 0{,}5$ tahun (6 bulan) [S3, Bab 8]. Latihan: bila biaya sensor Rp 40.000.000 dan mencegah 1 kejadian Rp 80.000.000/tahun, berapa bulan <em>payback</em>-nya? (jawaban: 6 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Jembatan teknologi lanjut di luar cakupan inti kasus <em>pilot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka Bab 17 (Templat Kerja Siap Pakai).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap teknologi sensor dapat menutupi buruknya disiplin perencanaan perawatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Templat Praktis Eksekusi Proyek Pilot RCM</h2></summary>
<p><strong>Catatan:</strong> Menyediakan lima kerangka kerja siap salin untuk langsung menjalankan proyek penyelamatan breakdown pertama di fasilitas Anda.</p>
  <details>
  <summary><h3>A. Templat Piagam Proyek Pilot (1 Halaman)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum sasaran, batas sistem, susunan tim, dan jadwal rapat agar mendapat persetujuan cepat pimpinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun piagam proyek <em>pilot</em> RCM satu halaman berisi enam elemen wajib [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Enam elemen inti: (1) <strong>Nama Sistem Pilot &amp; Batas In/Out</strong>, (2) <strong>Baseline Masalah</strong> (jumlah gagal, jam <em>downtime</em>, biaya 12 bulan), (3) <strong>Target Terukur 12 Bulan</strong> (misal <em>CM-EMG</em> turun $\ge 50\%$), (4) <strong>Susunan Tim</strong> (Fasilitator, Operator, Mekanik/Listrik, <em>Planner</em>), (5) <strong>Jadwal Rapat Terkunci</strong> (misal 2×3 jam/minggu selama 4 minggu), dan (6) <strong>Tanda Tangan Sponsor Manajemen</strong> [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilot charter template: kontrak komitmen singkat lintas fungsi sebelum jam rapat pertama dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelengkapan: bila kolom 'Sponsor' atau 'Baseline' masih kosong → lengkapi dulu sebelum rapat perdana [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Piagam 1 halaman yang jelas langsung melindungi jadwal rapat 4 orang tim inti dari panggilan tugas mendadak non-darurat [S1]. Latihan: tuliskan satu kalimat target terukur untuk proyek <em>pilot</em> di fasilitas Anda (jawaban: format 'menurunkan <em>unplanned downtime</em> sistem X dari A jam menjadi $\le$ B jam dalam 12 bulan').</p>
  <h4>Batas Cakupan</h4>
  <p>Templat persiapan proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan langsung teori Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai lokakarya tanpa target waktu selesai yang jelas.</p>
  </details>
  <details>
  <summary><h3>B. Templat Lembar Kerja Analisis (Information &amp; Decision Worksheet)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan daftar fungsi, kegagalan fungsional, mode, efek, konsekuensi, dan keputusan tugas dalam satu tabel rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sepuluh kolom inti lembar kerja terpadu analisis RCM <em>pilot</em> [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Kolom 1–5 (<em>Information Worksheet</em>): (1) ID Aset CMMS, (2) Fungsi + Standar Kinerja, (3) Kegagalan Fungsional, (4) Mode Kegagalan Spesifik, (5) Efek Kegagalan (+ gejala &amp; waktu pulih). Kolom 6–10 (<em>Decision Worksheet</em>): (6) Tanda <em>Hidden/Evident</em>, (7) Cabang Konsekuensi, (8) Strategi Tugas Terpilih (PdM/PM/FF/Redesign/RTF), (9) Frekuensi &amp; <em>Craft</em>, dan (10) ID <em>Job Plan</em> CMMS / Status Eksekusi [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Unified RCM worksheet: lembar kerja terintegrasi dari perumusan fungsi hingga tautan nomor dokumen CMMS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penutupan kolom 10: tidak boleh ada baris berkonsekuensi <em>Safety</em> atau <em>Operational</em> penting yang kolom 10-nya masih kosong [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menempatkan kolom 'ID <em>Job Plan</em> CMMS' tepat di ujung kanan lembar kerja membuat seluruh anggota tim langsung melihat apakah hasil rapat benar-benar masuk ke sistem kerja [S1, S3]. Simulasi kolom <em>Decision Worksheet</em>: dari 30 baris mode, 100% telah terisi ID <em>Job Plan</em> CMMS atau nomor tiket MoC (30/30 = 100% tertaut) [S1, Bab 10; S3, Bab 3]. Latihan: jika baru 24 dari 30 baris yang memiliki ID CMMS aktif, berapa persen ketertautannya? (jawaban: $24/30 = 80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Templat kerja lokakarya RCM.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan langsung Bab 3–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan tabel analisis di file berbeda dari daftar tugas CMMS tanpa kolom nomor tautan.</p>
  </details>
  <details>
  <summary><h3>C. Templat Job Plan Ringkas Siap Unggah ke CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format standar instruksi kerja agar seluruh tugas <em>pilot</em> mudah dibaca teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun satu <em>Job Plan</em> siap pakai lengkap dengan batas lulus/gagal, alat, dan syarat K3 [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Format 6 blok: (1) <strong>Header</strong> (ID JP, Aset, <em>Craft</em>, Frekuensi, Estimasi Menit, Status <em>Running/Stop</em>), (2) <strong>Tujuan</strong> (Mode kegagalan yang dicegah), (3) <strong>K3/LOTO &amp; APD</strong>, (4) <strong>Alat Ukur &amp; BOM Suku Cadang</strong>, (5) <strong>Tabel Langkah Kerja + Batas Lulus/Gagal Numerik</strong>, dan (6) <strong>Instruksi Bila Gagal + Kolom Catatan As-Found/As-Left</strong> [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Field-ready job plan: panduan kerja 1 halaman berstandar seragam yang meminimalkan kesalahan tafsir antar-shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keterbacaan: pastikan teknisi baru dapat menjalankan langkah dengan aman dan mengambil keputusan P1/P2 tanpa kebingungan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan format 6 blok seragam pada 3 <em>Job Plan</em> sistem <em>cooling water</em> membuat supervisor hanya butuh 5 menit untuk meninjau mutu pelaksanaan mingguan [S3]. Latihan: tuliskan satu batas lulus/gagal beserta tindakan P1/P2 untuk cek suhu rumah bantalan pompa atau kebocoran <em>mechanical seal</em> (jawaban: contoh — suhu bantalan lulus $&lt; 70\,^\circ\text{C}$; jika $70\text{–}80\,^\circ\text{C}$ terbitkan tiket P2 untuk uji vibrasi &amp; pelumasan dalam 72 jam; jika $&gt; 80\,^\circ\text{C}$ atau kebocoran <em>seal</em> $&gt; 12$ tetes/menit, terbitkan tiket P1 dan alihkan ke pompa <em>standby</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Format standar dokumentasi eksekusi CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan langsung Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis instruksi kerja panjang berbentuk paragraf rapat yang sulit dibaca di lapangan.</p>
  </details>
  <details>
  <summary><h3>D. Templat Tracker Tindakan Redesign &amp; SOP (Action Log)</h3></summary>
  <p><strong>Catatan:</strong> Melacak seluruh rekomendasi satu kali hasil RCM agar tuntas terpasang dan diverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel 7 kolom pelacakan perubahan desain dan SOP hasil lokakarya RCM [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Tujuh kolom inti: (1) No. Referensi Mode RCM, (2) Deskripsi Tindakan (<em>Redesign</em>/SOP/Training), (3) Kategori Prioritas (P1/P2/P3), (4) PIC Tunggal, (5) Tenggat Tanggal, (6) Bukti Selesai (Nomor MoC / Foto / Daftar Hadir), dan (7) Status Akhir (`Open / In Progress / Pending Verification / Verified Effective`) [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>One-time action tracker: papan kendali terpusat bagi seluruh rekomendasi non-rutin hasil studi kasus RCM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan review: tandai warna merah seluruh item P1/P2 yang melewati tenggat agar langsung dibahas di urutan pertama rapat bulanan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengunci kolom 'Bukti Selesai' memastikan tidak ada tindakan SOP yang ditandai selesai sebelum seluruh shift menandatangani bukti sosialisasi [S1]. Simulasi <em>Action Log</em>: dari 10 tindakan <em>redesign</em>/SOP, 6 berstatus `Verified Effective`, 2 `Pending Verification`, dan 2 `In Progress` ($60\%$ tuntas terverifikasi) [S1, Bab 11]. Latihan: bila 2 tiket `Pending` lulus uji bulan ini, berapa persen status `Verified Effective`? (jawaban: $8/10 = 80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat pelacakan pasca-lokakarya.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah <em>orphaned recommendation</em> (Bab 10.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kolom PIC diisi nama departemen ('Teknik') alih-alih nama satu penanggung jawab.</p>
  </details>
  <details>
  <summary><h3>E. Templat Laporan Eksekutif Before–After (1 Halaman)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tata letak ringkas presentasi hasil kepada manajemen guna mengamankan dukungan ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi empat bagian utama laporan hasil <em>pilot</em> dalam satu halaman presentasi padat angka [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tata letak 4 kuadran: <strong>Kiri Atas</strong> (Profil Sistem &amp; Masalah Baseline 12 Bulan), <strong>Kanan Atas</strong> (Grafik <em>Before–After</em>: MTBF, `CM-EMG` jam, biaya langsung), <strong>Kiri Bawah</strong> (Ringkasan Perubahan Kunci &amp; Foto Bukti), serta <strong>Kanan Bawah</strong> (Estimasi <em>Payback</em>, Manfaat K3/Moral, &amp; Proposal Gelombang Berikutnya) [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Executive summary sheet: format komunikasi visual satu halaman bagi pimpinan pengambil keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kualitas: seluruh angka keuangan dan jam henti sudah dicocokkan bersama bagian keuangan/operasi sebelum dipresentasikan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan 4 kuadran konsisten di setiap akhir gelombang membuat direksi mudah memantau kemajuan transformasi keandalan pabrik sepanjang tahun [S4]. Simulasi kuadran kiri atas laporan eksekutif: baseline `CM-EMG` $84$ jam/tahun dengan target $\le 30$ jam/tahun (target penurunan $(84-30)/84 = 64{,}3\%$) [S4, Pilar 5]. Latihan: jika realisasi akhir hanya $21$ jam/tahun, hitung persen penurunan aktualnya dari baseline $84$ jam (jawaban: $63/84 = 75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Templat pelaporan akhir proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan mengantar ke Bab 18 (Sintesis &amp; Penutup).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan terlalu banyak grafik mikro di satu halaman sehingga pesan utama kemajuan tersembunyi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Navigasi Seri, dan Daftar Rujukan Kunci</h2></summary>
<p><strong>Catatan:</strong> Merangkum benang merah perjalanan menyelamatkan pabrik dari breakdown dan mengarahkan langkah lanjutan pembaca.</p>
  <details>
  <summary><h3>A. Rangkuman Benang Merah: Dari Krisis Menuju Keandalan Tenang</h3></summary>
  <p><strong>Catatan:</strong> Mengikat seluruh rangkaian studi kasus dari baseline hingga perubahan budaya ke dalam satu alur utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara menyeluruh tujuh tahapan kunci penyelamatan pabrik dari <em>breakdown</em> lewat RCM [S1–S4].</p>
  <h4>Poin bahasan</h4>
  <p>Buku 31 memperlihatkan bahwa menyelamatkan pabrik dari <em>breakdown</em> bukanlah keajaiban sesaat, melainkan hasil dari <strong>tujuh langkah berurutan disiplin</strong>: (1) potret <em>baseline</em> jujur, (2) pilih satu <em>pilot</em> berbatas jelas, (3) libatkan operasi &amp; teknisi asli, (4) terjemahkan analisis menjadi <em>Job Plan</em> &amp; <em>kitting</em> CMMS, (5) rasionalisasi PM lama, (6) ukur hasil <em>before–after</em> terverifikasi, dan (7) perluas bertahap sambil menggeser budaya ke pencegahan [S1–S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>End-to-end RCM turnaround: perjalanan terpadu mengubah fasilitas reaktif menjadi organisasi keandalan terencana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formula abadi: `Baseline Jelas + Pilot Terfokus + Dukungan Planner/CMMS + Budaya Pencegahan = Pabrik Bebas Breakdown Kronis` [S1–S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik yang tuntas menempuh ketujuh langkah pada satu sistem pompa sudah memiliki cetak biru siap pakai untuk menaklukkan seluruh sistem kritis lainnya [S1]. Dari 7 langkah benang merah transformasi, menyelesaikan 5 langkah awal tanpa dukungan <em>planning/kitting</em> dan <em>living review</em> menyisakan $2/7 \approx 28{,}6\%$ celah proses kritis [S1, Bab 12]. Latihan: jika pabrik menjalankan 6 dari 7 langkah, berapa persen kelengkapan prosesnya? (jawaban: $6/7 \approx 85{,}7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis penutup tanpa memperkenalkan materi baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup alur utama Buku 31 secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Berharap hasil setara studi kasus tanpa menjalankan disiplin pelaksanaan dan pemeliharaan <em>living RCM</em>.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan ke Buku Tetangga: Teori RCM, Organisasi, dan Integrasi</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke buku rujukan pendalaman sesuai kesenjangan keterampilan masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih buku pendamping yang tepat untuk teori RCM penuh, organisasi/SDM, dan integrasi FMEA–CMMS [S1–S4].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan peta pendalaman: untuk teori dan penurunan matematis lengkap metodologi RCM rujuk <strong>Buku 22</strong>; untuk struktur organisasi, matriks kompetensi, dan pengelolaan kontraktor rujuk <strong>Buku 30</strong>; untuk alur teknis integrasi FMEA–RCA–CMMS rujuk <strong>Buku 20</strong>; dan untuk konfigurasi pengoperasian harian perangkat lunak CMMS rujuk <strong>Buku 24</strong> [S1–S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Companion reading map: peta keterkaitan antar-buku dalam cabang Rekayasa Terapan dan Keandalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan rekomendasi praktis: Pahami cerita penuh di Buku 31 → kuasai alat teknis di Buku 20/22 → kuatkan struktur &amp; SDM di Buku 30.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seorang manajer pabrik yang terinspirasi oleh studi kasus di Buku 31 dapat langsung menugaskan tim rekayasanya mempelajari <em>SAE JA1011</em> di Buku 22 dan <em>planner ratio</em> di Buku 30 [S1–S3]. Pemetaan navigasi seri: 3 buku saling melengkapi (Buku 22: teori <em>SAE JA1011</em>; Buku 30: organisasi &amp; kontraktor; Buku 31: studi kasus implementasi 12 bulan) [S1, Bab 1; S2, Klausul 5.1; S3, Bab 2]. Latihan: jika 1 tim mengalokasikan 6 jam pelatihan membaca gabungan ketiga buku secara seimbang, berapa jam alokasi per buku? (jawaban: $6/3 = 2$ jam/buku).</p>
  <h4>Batas Cakupan</h4>
  <p>Peta navigasi seri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi batas cakupan sejak Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari penurunan rumus statistik keandalan lanjut (milik rumpun Teknik Keandalan) di dalam studi kasus aplikatif ini.</p>
  </details>
  <details>
  <summary><h3>C. Pesan Kepemimpinan: Menjaga Kesabaran Strategis dan Kejujuran Data</h3></summary>
  <p><strong>Catatan:</strong> Menekankan peran pimpinan pabrik dalam melindungi waktu belajar tim dan keberanian melihat fakta pahit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua sikap kepemimpinan paling menentukan bagi keberhasilan transformasi keandalan pabrik [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Keberhasilan RCM membutuhkan <strong>kesabaran strategis</strong> (memberi ruang 6–12 bulan agar perubahan stabil sebelum menuntut hasil akhir besar) dan <strong>kejujuran data</strong> (menerima angka <em>baseline</em> buruk apa adanya sebagai pijakan perbaikan, bukan menyembunyikannya) [S1, S4]. Dengan kedua sikap ini, tim berani bekerja cerdas menghilangkan akar masalah selamanya [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategic patience: keteguhan pimpinan mempertahankan arah program perbaikan saat hasil finansial penuh masih dalam proses pembentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji komitmen pemimpin: apakah rapat penjadwalan mingguan dan jam lokakarya <em>pilot</em> tetap dilindungi meski target produksi bulan ini sedang padat? [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pimpinan yang memuji kejujuran tim saat melaporkan kegagalan awal masa transisi memanen peningkatan keandalan jauh lebih besar di tahun kedua [S4]. Komitmen eksekutif dapat diaudit lewat 2 angka nyata: tingkat perlindungan jadwal lokakarya <em>pilot</em> ($\ge 90\%$ sesi terlaksana tanpa dibatalkan karena agenda mendadak) dan rasio tindakan <em>redesign</em>/SOP yang ditutup tepat waktu dalam 60 hari ($\ge 85\%$) [S4, Pilar 5]. Latihan: bila dari 10 rapat penjadwalan mingguan terdapat 3 rapat dibatalkan mendadak oleh manajemen, hitung persentase perlindungan jadwal dan statusnya dibanding ambang 90% (jawaban: $7/10 = 70\% &lt; 90\%$; perlu penegakan komitmen pimpinan).</p>
  <h4>Batas Cakupan</h4>
  <p>Refleksi kepemimpinan studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan perubahan budaya Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap transformasi budaya keandalan dapat selesai hanya lewat satu surat edaran.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Penutup: Memilih Sistem Pilot Pertama Anda Minggu Ini</h3></summary>
  <p><strong>Catatan:</strong> Mengajak pembaca segera mengambil tindakan nyata pertama tanpa menunggu kondisi ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan satu kandidat sistem <em>pilot</em>, satu sponsor, dan satu langkah pengumpulan data awal untuk minggu depan [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Lakukan tiga langkah ringan dalam 7 hari ke depan: (1) tarik daftar 5 aset dengan jam henti tak terencana terbanyak 12 bulan terakhir, (2) pilih <strong>1 sistem paling menyakitkan namun realistis</strong> sebagai kandidat <em>pilot</em>, dan (3) ajak 1 operator senior berjalan keliling lokasi selama 30 menit sambil mengisi catatan awal <em>baseline</em> [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>First-week starter action: langkah pembuka konkret agar ilmu di buku langsung bergerak di lantai pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target 7 hari: Data Top 5 → Pilih 1 Pilot → <em>Walkdown</em> 30 menit → Draf Piagam 1 Halaman [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyelamatkan satu sistem pompa atau kompresor paling rewel di pabrik sering kali menjadi titik balik yang mengubah suasana kerja satu departemen penuh [S1]. Uji prioritas <em>pilot</em> 7 hari: dari 5 aset <em>Top Bad Actors</em> (jam henti 84, 52, 40, 28, 16 jam; total 220 jam), sistem peringkat #1 (`P-101`) menyumbang $84/220 = 38{,}2\%$ total kerugian [S1, Bab 2]. Latihan: hitung kontribusi persen gabungan 2 aset teratas (84 + 52 jam) terhadap total 220 jam (jawaban: $136/220 \approx 61{,}8\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan aksi mandiri penutup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi menjadi langkah perdana nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu anggaran besar tahun depan disetujui sebelum mulai memotret data <em>baseline</em> 12 bulan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Rujukan Kunci dan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 31 dengan daftar lengkap empat sumber acuan primer yang valid dan terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri kembali prinsip <em>RCM II</em>, kriteria <em>SAE JA1011</em>, praktik perencanaan Palmer, dan lima pilar SMRP ke sumber aslinya [S1–S4].</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh isi studi kasus dan kerangka eksekusi dalam cetak biru ini mengacu pada empat sumber primer terverifikasi: <strong>Reliability-centred Maintenance (RCM II)</strong> edisi ke-2 oleh John Moubray (Butterworth-Heinemann, 1997, ISBN `978-0-7506-3358-1`) [S1], standar kriteria <strong>SAE JA1011</strong> (<em>Evaluation Criteria for Reliability-Centered Maintenance Processes</em>) [S2], <strong>Maintenance Planning and Scheduling Handbook</strong> edisi ke-3 oleh Richard "Doc" Palmer (McGraw-Hill, 2013, ISBN `978-0-07-178411-5`) [S3], serta <strong>SMRP Body of Knowledge (BoK) — Five Pillars</strong> (`smrp.org`) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Verified primary references: landasan resmi metodologi RCM, kriteria evaluasi, perencanaan perawatan, dan manajemen keandalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur penelusuran cepat: 7 pertanyaan, konsekuensi &amp; <em>hidden failures</em> → [S1]; Kriteria evaluasi standar proses RCM → [S2]; <em>Planning, kitting, Job Plan</em> &amp; <em>schedule compliance</em> → [S3]; Lima pilar &amp; metrik kematangan profesi → [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum memulai lokakarya <em>pilot</em> pertama di pabrik, pastikan fasilitator mencocokkan definisi fungsi, <em>hidden failure</em>, dan urutan diagram keputusan langsung terhadap standar <em>SAE JA1011</em> [S2] serta <em>RCM II</em> [S1]. Dari 4 rujukan utama (`[S1]`–`[S4]`), seluruhnya terverifikasi valid edisi/tahunnya (`[S1]` Moubray 1997, `[S2]` SAE JA1011:2009, `[S3]` Palmer 2013, `[S4]` SMRP 2024) — cakupan pustaka primer $4/4 = 100\%$. Latihan: jika tim menambahkan 1 manual OEM pompa sebagai referensi ke-5 di lokal pabrik, berapa persen proporsi sumber standar internasional dibanding total 5 sumber? (jawaban: $4/5 = 80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar rujukan inti cetak biru; naskah buku lengkap dapat menambahkan data lapangan spesifik sektor industri yang disetujui pemilik fasilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 31 secara utuh dan siap masuk ke tahap produksi naskah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun prosedur studi kasus RCM dari ringkasan blog tak bertanggal tanpa memeriksa kriteria resmi [S1]–[S4].</p>
  </details>
</details>


<h1>Rantai Tindakan: Integrasi FMEA, RCA, dan CMMS</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 05. Rekayasa Terapan dan Keandalan | Rumpun Analisis Kegagalan Mesin dan FMEA | Blueprint Buku 20.md</p>
<p><strong>Batas Cakupan:</strong> Integrasi analisis kegagalan dengan manajemen perawatan: keluaran FMEA menjadi input RCM; keluaran investigasi menjadi input CMMS; siklus belajar organisasi; metrik keandalan (MTBF meningkat sebagai indikator); peran reliability engineer vs planner. Pelaporan tindakan dan verifikasinya ada di Buku 09 (Rekayasa Terapan dan Keandalan); basis pengetahuan kegagalan ada di Buku 18 (Rekayasa Terapan dan Keandalan). TIDAK membahas metodologi RCM penuh (milik Buku 22 (Rekayasa Terapan dan Keandalan)), tidak membahas operasi CMMS (milik Buku 24 (Rekayasa Terapan dan Keandalan)), dan tidak membahas FRACAS di level operasi (milik Buku 09 (Rekayasa Terapan dan Keandalan)).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Moubray, J. (1997). <em>Reliability-centred Maintenance (RCM II)</em> (2nd ed.). Oxford: Butterworth-Heinemann. ISBN <code>978-0-7506-3358-1</code>.</li>
  <li><strong>[S2]</strong> SAE International. <em>SAE JA1011: Evaluation Criteria for Reliability-Centered Maintenance (RCM) Processes</em>. Warrendale, PA: SAE.</li>
  <li><strong>[S3]</strong> AIAG &amp; VDA. (2019). <em>Failure Mode and Effects Analysis: FMEA Handbook</em> (1st ed., Action Priority). Southfield, MI: AIAG.</li>
  <li><strong>[S4]</strong> Miller, B. A., Shipley, R. J., Parrington, R. J., &amp; Dennies, D. P. (Eds.). (2021). <em>ASM Handbook, Volume 11: Failure Analysis and Prevention</em>. ASM International. DOI <code>10.31399/asm.hb.v11.9781627082952</code>.</li>
  <li><strong>[S5]</strong> ISO. (2016). <em>ISO 14224:2016: Petroleum, petrochemical and natural gas industries &mdash; Collection and exchange of reliability and maintenance data for equipment</em>. Geneva: ISO.</li>
  <li><strong>[S6]</strong> Palmer, R. D. (2013). <em>Maintenance Planning and Scheduling Handbook</em> (3rd ed.). New York: McGraw-Hill.</li>
</ul>

<details>
<summary><h2>Bab 1: Mengapa Analisis Kegagalan Harus Terhubung ke Sistem Perawatan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menjelaskan rantai nilai dari FMEA dan RCA menuju RCM serta CMMS, termasuk batas cakupan Buku 20 terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Masalah 'Laporan Mati': Ketika FMEA dan RCA Hanya Berhenti di Arsip</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap pola klasik di pabrik di mana dokumen analisis kegagalan berkualitas tinggi tidak pernah mengubah jadwal kerja teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua akibat operasional utama ketika hasil FMEA dan RCA tidak terhubung ke CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Banyak organisasi menyusun tabel FMEA tebal atau laporan RCA mendalam, tetapi tetap mengalami gangguan berulang karena rekomendasi tidak pernah diterjemahkan menjadi tugas PM/PdM terjadwal di CMMS [S1]. Integrasi menutup celah antara <em>mengetahui risiko</em> dan <em>mengeksekusi pencegahan</em> di lapangan [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Closed-loop maintenance: siklus tertutup yang mengalirkan temuan gagal kembali ke strategi perawatan dan jadwal kerja harian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur integrasi makro: Risiko/Kejadian → Analisis (FMEA/RCA) → Keputusan Strategi (RCM) → Eksekusi Terjadwal (CMMS) → Data Historis → Review Ulang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan RCA tentang macetnya pelumas kipas boiler yang disimpan dalam folder PDF tanpa pembuatan task PM baru di CMMS membuat kipas yang sama kembali macet 8 bulan kemudian [S1, S4]. Latihan: sebutkan satu tanda di pabrik Anda bahwa dokumen FMEA belum terhubung ke operasional harian.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada integrasi antar-alat manajemen keandalan; pelaksanaan studi kasus mekanis tunggal berada pada Buku 19 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemikiran untuk seluruh bab tentang integrasi FMEA–RCM (Bab 4–6) dan RCA–CMMS (Bab 7–10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selesainya rapat FMEA atau penandatanganan PDF RCA sebagai akhir dari tugas keandalan.</p>
  </details>
  <details>
  <summary><h3>B. Peran Masing-Masing Pilar: FMEA, RCA, RCM, dan CMMS</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi proaktif vs reaktif serta strategis vs eksekusional dari keempat sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan FMEA, RCA, RCM, dan CMMS secara tepat pada sumbu Proaktif/Reaktif dan Analisis/Eksekusi [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p><strong>FMEA</strong> mengidentifikasi potensi mode kegagalan sebelum terjadi (proaktif/analisis) [S3]; <strong>RCA</strong> menyelidiki akar masalah kegagalan yang sudah terjadi (reaktif/analisis) [S4]; <strong>RCM</strong> menentukan strategi perawatan paling layak atas setiap mode kegagalan (keputusan strategis) [S1]; dan <strong>CMMS</strong> mengelola jadwal work order, suku cadang, serta riwayat aktual di lapangan (eksekusi &amp; pencatatan) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FMEA: Failure Mode and Effects Analysis; RCA: Root Cause Analysis; RCM: Reliability-Centered Maintenance; CMMS: Computerized Maintenance Management System.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus keterhubungan: FMEA + RCA memasok daftar mode kegagalan &amp; konsekuensi → RCM memilih tindakan layak → CMMS mengeksekusi dan merekam hasil [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pompa air umpan boiler sering mengalami bocor seal, RCA menyelidiki penyebab aktualnya, FMEA memperbarui nilai risiko mode tersebut, RCM mengevaluasi apakah perlu pemantauan vibrasi atau redesign, lalu CMMS menjadwalkan inspeksi mingguannya [S1, S2]. Latihan: kelompokkan keempat pilar tersebut ke kategori Analisis, Keputusan, dan Eksekusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan tingkat integrasi; metodologi RCM penuh ada di Buku 22 dan operasi perangkat lunak CMMS ada di Buku 24 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas istilah yang konsisten dipakai pada Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai CMMS semata sebagai buku log perbaikan rusak tanpa memanfaatkan input terstruktur dari FMEA/RCA.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Konteks Operasi dan Fungsi Aset (Akar RCM II)</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa setiap rantai tindakan selalu berangkat dari fungsi yang diharapkan pada konteks operasi aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa perawatan bertujuan menjaga <em>fungsi</em> aset, bukan sekadar menjaga kondisi fisik tanpa konteks [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai prinsip <em>RCM II</em> (Moubray) dan standar <em>SAE JA1011</em>, langkah pertama sebelum memilih tugas perawatan adalah mendefinisikan fungsi dan standar kinerja aset pada konteks operasi aktualnya [S1, S2]. Pompa yang sama memiliki tingkat kekritisan berbeda bila bekerja di jalur tunggal tanpa cadangan dibanding konfigurasi duplex (standby) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konteks operasi: lingkungan, beban kerja, redundansi, dan dampak kegagalan suatu aset; Functional failure: ketidakmampuan aset memenuhi standar fungsi minimumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga pertanyaan awal: (1) apa fungsi aset &amp; target angkanya? (2) dalam cara apa ia bisa gagal? (3) apakah ada aset cadangan aktif/standby? [S1, S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pompa transfer dengan kapasitas desain 100 m3/jam mengalami functional failure total bila mati, namun mengalami kegagalan parsial bila outputnya turun menjadi 70 m3/jam di bawah kebutuhan minimum proses 85 m3/jam [S1]. Latihan: sebutkan perbedaan dampak bila pompa tersebut memiliki cadangan auto-start.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan konteks sebagai pengantar integrasi; pelaksanaan workshop 7 pertanyaan RCM lengkap ada di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi sebelum membahas struktur keluaran FMEA di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin daftar PM dari manual pabrikan OEM mentah-mentah tanpa menyesuaikan konteks operasi nyata pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Siklus Umpan Balik Dua Arah: Dari Lapangan Kembali ke Desain/FMEA</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana data histori kerusakan di CMMS menyempurnakan kembali akurasi peringkat risiko FMEA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana riwayat kerusakan CMMS dipakai untuk memvalidasi ulang angka <em>Occurrence</em> dan <em>Detection</em> di FMEA [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Rantai tindakan bersifat melingkar, bukan satu arah: setelah CMMS mengumpulkan riwayat aktual selama 6–12 bulan, reliability engineer meninjau kembali apakah perkiraan frekuensi gagal awal pada FMEA akurat atau terlalu optimis [S1, S2]. Mode kegagalan baru yang ditemukan di lapangan wajib ditambahkan ke FMEA agar daftar risiko tetap hidup [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Living document: dokumen FMEA/RCM yang diperbarui secara berkala berdasarkan bukti lapangan aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus tinjau 3 langkah: Ekstrak kegagalan CMMS per kode mode → Bandingkan dengan tabel FMEA aktif → Revisi prioritas tindakan (AP/RPN) dan sesuaikan interval PM [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika FMEA semula menilai peluang gagal kopling rendah (Occurrence 2) tetapi CMMS mencatat tiga kali kerusakan dalam satu tahun, peringkat Occurrence wajib dinaikkan dan strategi inspeksi diperketat [S3]. Latihan: sebutkan satu risiko bila tabel FMEA tidak pernah diperbarui selama 5 tahun setelah komisioning pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Kerangka kerja integrasi; pengelolaan basis pengetahuan kegagalan rinci berada pada Buku 18 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi siklus belajar organisasi pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap FMEA sebagai dokumen proyek satu kali yang dikunci mati setelah pabrik mulai beroperasi.</p>
  </details>
  <details>
  <summary><h3>E. Ukuran Keberhasilan Rantai Tindakan: Bukan Jumlah Dokumen</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pergeseran pola pikir KPI dari sekadar aktivitas (jumlah rapat) menuju hasil keandalan (MTBF naik, repeat failure turun).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan indikator aktivitas (lagging/vanity) dari indikator hasil keandalan nyata pada integrasi FMEA–RCA–CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Keberhasilan integrasi tidak diukur dari tebalnya laporan FMEA atau banyaknya sesi RCA per tahun, melainkan dari meningkatnya <strong>MTBF</strong>, menurunnya kegagalan berulang (<em>repeat failures</em>), tingginya tingkat penyelesaian tindakan korektif tepat waktu, serta naiknya rasio kerja terencana terhadap perbaikan darurat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Repeat failure: terulangnya mode kegagalan sama pada aset sama; Planned work ratio: proporsi jam kerja PM/PdM/terencana dibanding total jam perawatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat indikator kunci: (1) % tindakan RCA tertutup efektif, (2) tren MTBF aset kritis, (3) % repeat failure &lt; 12 bulan, (4) kepatuhan jadwal PM/PdM [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik yang menerbitkan 40 laporan RCA dalam setahun namun hanya menutup 30% rekomendasinya di CMMS tidak mengalami perbaikan MTBF, dibanding pabrik dengan 10 laporan fokus yang 95% tindakannya tuntas diverifikasi [S1]. Latihan: sebutkan satu metrik hasil yang lebih jujur daripada 'jumlah rapat FMEA per kuartal'.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar orientasi hasil; rumus dan interpretasi KPI detail dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi benang merah evaluasi efektivitas sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi bonus tim semata berdasarkan jumlah laporan RCA yang ditulis tanpa mengecek efektivitas penutupan tindakan di lapangan.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 20 terhadap Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi tegas Buku 20 di antara Buku 09, Buku 18, Buku 19, Buku 22, dan Buku 24.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan kebutuhan spesifik ke buku rujukan tepat tanpa tumpang tindih materi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Buku 20 fokus pada <strong>jembatan integrasi</strong>: bagaimana keluaran FMEA menjadi masukan RCM, keluaran RCA menjadi masukan CMMS, siklus belajar organisasi, metrik MTBF, dan peran <em>reliability engineer</em> vs <em>planner</em> [S1]. Pelaporan dan verifikasi tindakan FRACAS level operasi berada di <strong>Buku 09</strong>; basis pengetahuan kegagalan di <strong>Buku 18</strong>; metodologi RCM penuh di <strong>Buku 22</strong>; serta pengoperasian CMMS di <strong>Buku 24</strong>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan: pemisahan fungsi antar-buku dalam cabang Rekayasa Terapan dan Keandalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta rujukan: integrasi &amp; peran → Buku 20; FRACAS operasional → Buku 09; knowledge base → Buku 18; RCM penuh → Buku 22; operasi CMMS → Buku 24.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang praktisi ingin mempelajari cara menyusun daftar hirarki kode aset dan menavigasi menu SAP PM/Maximo sehari-hari, rujukannya adalah Buku 24 — bukan Buku 20 [S1]. Latihan: buku mana yang tepat untuk mempelajari mekanisme penuh 7 langkah RCM II?</p>
  <h4>Batas Cakupan</h4>
  <p>Navigasi ruang lingkup seri; tidak membahas konten rinci buku tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar pembaca ke Bab 2 tentang Struktur Data Standar sebagai Bahasa Bersama.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan panduan klik-demi-klik perangkat lunak CMMS komersial tertentu di dalam buku integrasi konseptual ini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Bahasa Bersama: Struktur Data, Taksonomi Aset, dan Kode Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Membahas syarat teknis agar informasi dapat mengalir otomatis dari FMEA dan RCA ke CMMS tanpa kehilangan makna.</p>
  <details>
  <summary><h3>A. Pentingnya Hirarki Aset yang Konsisten (ISO 14224 Konsep)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa FMEA, RCA, dan CMMS harus memakai nomor induk aset dan tingkat sistem yang seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat pengelompokan hirarki aset (Pabrik → Lini → Unit → Sub-unit → Komponen) bagi integrasi FMEA–CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika tim FMEA menganalisis 'Pompa P-101A', sementara laporan RCA menyebut 'Pompa Transfer Timur', dan CMMS mencatat 'PMP-101-A-UT', maka riwayat kegagalan terpecah dan tidak bisa digabung secara otomatis [S1]. Hirarki baku sesuai prinsip <em>ISO 14224:2016</em> memastikan setiap work order, RCA, dan baris FMEA tertaut ke ID aset tunggal [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Asset hierarchy: struktur pohon lokasi fungsional hingga komponen terkecil yang dapat dirawat (maintainable item).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lima tingkat praktis: L1 Pabrik → L2 Area/Unit → L3 Sistem/Peralatan (Pompa P-101A) → L4 Sub-unit (Bearing Housing) → L5 Komponen (Bantalan 6312) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat semua kegagalan seal mekanis pada seri pompa sejenis tertaut ke sub-unit 'Mechanical Seal', analyst CMMS cukup satu klik untuk melihat apakah pompa P-101A merupakan 'bad actor' terburuk [S1]. Latihan: sebutkan masalah yang muncul jika seluruh suku cadang dicatat di level 'Pabrik' tanpa sub-unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep taksonomi untuk integrasi data; administrasi kode basis data CMMS penuh berada pada Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat data sebelum memetakan FMEA ke RCM (Bab 4) dan RCA ke CMMS (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tiap departemen memakai nama julukan lokal mesin di dalam judul work order dan laporan RCA.</p>
  </details>
  <details>
  <summary><h3>B. Kodifikasi Failure Mode, Mechanism, dan Cause yang Baku</h3></summary>
  <p><strong>Catatan:</strong> Menghapus entri teks bebas kabur seperti 'rusak' atau 'trouble' saat menutup work order CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pasangan kode Problem (gejala), Mechanism (fisika kerusakan), dan Cause (akar pemicu) [S1, S5].</p>
  <h4>Poin bahasan</h4>
  <p>Data histori CMMS hanya bernilai bagi FMEA/RCM bila teknisi memilih kode terstruktur dari menu drop-down terbatas: <strong>Failure Mode</strong> (apa yang gagal: bocor, macet, patah), <strong>Mechanism</strong> (fisika: kelelahan, abrasi, korosi), dan <strong>Cause</strong> (pemicu: misalignment, salah pelumas, kontaminasi air) [S1, S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Drop-down failure code: pilihan kode baku terbatas pada layar penutupan work order CMMS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh rantai kode: Mode = <em>Vibration High</em> → Mechanism = <em>Spalling Fatigue</em> → Cause = <em>Water Contamination in Oil</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mewajibkan teknisi mengisi kode kegagalan baku singkat (3 klik) saat menutup work order mengubah ribuan catatan bebas tak terbaca menjadi statistik Pareto akurat [S1]. Latihan: sebutkan mengapa kolom teks bebas saja tanpa kode baku menyulitkan pembuatan grafik Pareto bulanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain kamus kode tingkat integrasi; detail taksonomi penuh mengikuti standar industri terkait (misal ISO 14224).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke umpan balik FMEA–CMMS pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat daftar kode hingga 200 pilihan terlalu rumit sehingga teknisi akhirnya selalu memilih '99 - Lain-lain'.</p>
  </details>
  <details>
  <summary><h3>C. Menyelaraskan Tingkat Detail (Granularity) Antara FMEA dan Work Order</h3></summary>
  <p><strong>Catatan:</strong> Mencegah ketimpangan ketika FMEA terlalu teoritis di level atom sementara work order CMMS bekerja di level unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat kedalaman analisis (<em>maintainable item</em>) yang pas agar langsung dapat dijadikan work order perawatan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bila FMEA memecah bantalan bola hingga ke baut penutup kecil tanpa alasan risiko tinggi, tabel membengkak dan tak terpakai. Sebaliknya, bila hanya di level 'Pompa', planner tidak tahu apa yang harus diperiksa [S1]. Level ideal integrasi berada pada <em>maintainable item</em> — unit yang diganti atau diperiksa dalam satu paket tugas nyata [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Maintainable item: komponen atau rakitan terendah yang secara praktis dikelola dengan satu paket work order dan suku cadang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian level: tanyakan 'apakah item ini punya kode suku cadang atau tugas inspeksi tersendiri di CMMS?' Jika ya, levelnya pas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada motor listrik 500 kW, level analisis yang sehat adalah bantalan DE/NDE, gulungan stator, kopling, dan kipas pendingin — bukan satu baut pelat nama motor [S1]. Latihan: mengapa analisis terlalu dangkal di level 'Unit Motor' saja menyulitkan planner menyiapkan suku cadang?</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan keseimbangan desain integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dengan pemetaan FMEA ke RCM di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis seluruh aset non-kritis berbiaya murah pada level detail yang sama dengan turbin utama pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Aset Kritis (Asset Criticality) sebagai Penyaring Beban Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memprioritaskan aset mana yang wajib masuk integrasi penuh FMEA–RCM–RCA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan aset menjadi Kelas Kritis (A), Menengah (B), dan Rendah (C) berdasarkan dampak K3, lingkungan, dan produksi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tidak semua aset di pabrik pantas dianalisis penuh memakai FMEA dan RCA mendalam karena sumber daya <em>reliability engineer</em> terbatas [S1]. Penyaringan kekritisan menilai risiko jika aset berhenti (K3, lingkungan, produksi, biaya perbaikan, dan redundansi) agar 80% fokus keandalan diarahkan pada ~20% aset paling kritis [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Asset criticality ranking: pemeringkatan objektif kepentingan relatif setiap aset bagi keselamatan dan produksi pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan alokasi sederhana: Kelas A (kritis) → FMEA/RCM penuh + PdM rutin + RCA wajib tiap gagal; Kelas B → PM standar + RCA bila berulang; Kelas C → run-to-failure terencana bila aman [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pompa pendingin tunggal tanpa cadangan di jalur reaktor berstatus Kelas A, sedangkan kipas ventilasi gudang kertas cadangan berstatus Kelas C [S1]. Latihan: sebutkan dampak jika perusahaan memaksa seluruh aset Kelas C menjalani FMEA penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Kerangka saring prioritas; perhitungan matriks risiko korporat lengkap disesuaikan kebijakan masing-masing pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan strategi alokasi sumber daya dengan peran engineer vs planner (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan hampir 80% peralatan pabrik sebagai 'Prioritas Darurat/Kritis' sehingga tidak ada lagi prioritas nyata.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga Integritas Data Master Saat Pergantian Suku Cadang atau Modifikasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas aturan Management of Change (MoC) sederhana agar daftar aset, FMEA, dan BOM CMMS tidak saling usang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua pemicu pembaruan data master yang wajib melewati persetujuan reliability engineer [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kali komponen dimodifikasi (misal mengganti pompa sentrifugal ke tipe diaphragm atau mengubah merek segel mekanis), dokumen FMEA, daftar kode BOM gudang, dan tugas PM di CMMS wajib diperbarui serempak [S1]. Tanpa MoC, teknisi akan menerima instruksi PM yang tidak cocok lagi dengan mesin terpasang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MoC (Management of Change): prosedur kendali resmi sebelum mengubah desain, spesifikasi suku cadang, atau kondisi operasi aset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist MoC ringkas: Modifikasi aset disetujui → Update BOM suku cadang CMMS → Update baris FMEA/RCM terdampak → Revisi instruksi PM [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pabrik meningkatkan seal pompa lama ke sistem flush eksternal baru, MoC segera menambahkan tugas 'cek tekanan air flush harian' ke CMMS agar seal baru tidak terbakar kering [S1]. Latihan: sebutkan satu risiko jika tim proyek memodifikasi mesin tanpa memberi tahu planner CMMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar sinkronisasi data master lintas fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka Bab 3 tentang Fondasi FMEA Modern (AIAG-VDA).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tim proyek lapangan mengganti spesifikasi mesin tanpa memperbarui basis data perawatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Menyiapkan Keluaran FMEA yang Siap Dikonsumsi RCM</h2></summary>
<p><strong>Catatan:</strong> Menguraikan struktur kolom dan disiplin penulisan FMEA modern (termasuk perbandingan RPN klasik vs Action Priority) agar tidak menyulitkan tahap RCM.</p>
  <details>
  <summary><h3>A. Anatomi Baris FMEA yang Sehat untuk Pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan jelas antara Fungsi, Functional Failure, Failure Mode, Cause, Effect, dan Current Controls.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penulisan <em>failure mode</em> yang benar (spesifik terukur) dari penulisan yang kabur [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Baris FMEA yang baik menuliskan rantai sebab-akibat utuh: <em>Fungsi</em> (menjaga tekanan 5 bar) → <em>Functional Failure</em> (tekanan turun &lt; 4 bar) → <em>Failure Mode</em> (impeler pompa aus erosi) → <em>Effect</em> (lini melambat 30%, butuh 6 jam ganti) → <em>Control</em> (cek vibrasi &amp; arus bulanan) [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Failure mode: cara spesifik yang dapat diamati tentang bagaimana komponen kehilangan fungsi; Failure effect: akibat lokal dan sistem saat mode tersebut terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format kalimat failure mode: [Komponen spesifik] + [Kondisi gagal fisik] (misal: 'bantalan rol sferis macet karena pelumas tercemar air', bukan 'pompa rusak') [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menulis 'motor rusak' membuat tim RCM mustahil memilih tugas deteksi, sedangkan menulis 'isolasi gulungan stator terbakar akibat panas berlebih dari kipas tersumbat' langsung mengarahkan tugas ke pembersihan kisi pendingin dan IR [S1]. Latihan: perbaiki penulisan failure mode 'katup bermasalah' menjadi kalimat spesifik.</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur keluaran FMEA untuk integrasi; bukan buku ajar penuh penyusunan DFMEA manufaktur otomotif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan mentah langsung untuk pemetaan ke RCM pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan beberapa penyebab berbeda ke dalam satu baris FMEA sehingga nilai risiko tercampur kabur.</p>
  </details>
  <details>
  <summary><h3>B. Skala Penilaian Risiko: RPN Klasik vs Action Priority (AIAG-VDA 2019)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelemahan perkalian tunggal RPN ($S \times O \times D$) terhadap tabel Action Priority (High/Medium/Low).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan dua baris dengan skor RPN sama dapat memiliki tingkat bahaya yang sangat berbeda [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pada metode klasik, <strong>RPN</strong> $= S \times O \times D$ (skala 1–10 tiap faktor) sering menyembunyikan risiko keselamatan tinggi: kasus $S=10, O=2, D=2$ menghasilkan RPN 40 (tampak kecil!), padahal dampaknya fatal [S3]. Panduan <em>AIAG &amp; VDA FMEA (2019)</em> menggantinya dengan <strong>Action Priority (AP: High, Medium, Low)</strong> yang mengutamakan Severity terlebih dahulu [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Severity ($S$): tingkat keparahan dampak; Occurrence ($O$): peluang kemunculan; Detection ($D$): kemampuan kontrol saat ini mendeteksi sebelum berdampak; AP: prioritas tindakan berbasis kombinasi logis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji banding contoh: Kasus A ($S=10, O=2, D=2 \rightarrow \text{RPN}=40$) vs Kasus B ($S=4, O=5, D=2 \rightarrow \text{RPN}=40$). Meski RPN identik, Kasus A wajib diprioritaskan tinggi (High AP) karena menyangkut keselamatan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menerapkan prinsip prioritas berbasis Severity menjamin kegagalan berkonsekuensi K3/lingkungan (seperti katup pelepas tekanan macet) tidak pernah tersingkir di bawah gangguan minor bernilai RPN serupa [S1, S3]. Latihan: hitung RPN untuk $S=8, O=3, D=5$ (120) dan jelaskan mengapa kita tetap wajib membaca nilai $S$-nya secara terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan konseptual untuk konteks integrasi ke RCM.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan penyaringan konsekuensi keselamatan pada tahap RCM (Bab 4.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan batas kaku 'hanya tindak lanjuti baris dengan RPN &gt; 100' tanpa melihat kolom Severity.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan Kontrol Pencegahan vs Kontrol Deteksi</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan umum dalam kolom <em>Current Controls</em> FMEA sebelum diserahkan ke tim RCM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan contoh tugas pabrik ke dalam <em>Prevention Control</em> atau <em>Detection Control</em> [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Kontrol pencegahan (seperti desain segel tahan debu, jadwal pelumasan rutin, atau training operator) menurunkan nilai <strong>Occurrence</strong> [S3]. Kontrol deteksi (seperti sensor vibrasi online, inspeksi IR, atau uji oli) menurunkan nilai <strong>Detection</strong> dengan menangkap gejala sebelum kegagalan fungsional meluas [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prevention control: upaya mencegah akar penyebab muncul; Detection control: upaya menemukan mode kegagalan atau gejala awal sedini mungkin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan cepat: ubah interval ganti oli terjadwal → pencegahan; pasang analisis vibrasi BPFO → deteksi; tambahkan uji fungsi katup pengaman → failure-finding [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang termometer inframerah tidak pernah mengurangi terjadinya overheating (itu deteksi), melainkan hanya membantu tim memadamkan risiko lebih cepat sebelum bantalan macet total [S1]. Latihan: klasifikasikan 'penggantian filter oli tiap 500 jam' (pencegahan) dan 'uji ketebalan pipa ultrasonik tahunan' (deteksi).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep pemetaan kontrol tingkat FMEA.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan <em>proactive tasks</em> pada RCM di Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan aktivitas inspeksi visual ke kolom pencegahan lalu menurunkan angka Occurrence secara keliru.</p>
  </details>
  <details>
  <summary><h3>D. Menangkap Kegagalan Tersembunyi (Hidden Failures) di Dalam FMEA</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan peran vital perangkat proteksi (alarm, relief valve, sensor trip) yang tidak langsung terasa saat rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa perangkat pengaman yang macet termasuk <em>hidden failure</em> dan wajib ditandai sejak tahap FMEA [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Menurut <em>RCM II</em> (Moubray), hingga separuh mode kegagalan pada pabrik modern dapat berupa <em>hidden failure</em> — kegagalan perangkat proteksi yang tidak tampak saat operasi normal sampai kejadian darurat terjadi (multiple failure) [S1]. Oleh sebab itu, baris FMEA untuk katup pengaman, sirene gas, atau pompa cadangan wajib diberi tanda khusus [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hidden failure: kegagalan fungsi yang tidak diketahui operator pada kondisi operasi normal; Failure-finding task: pengujian berkala untuk memastikan alat pengaman masih siap bekerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek sederhana: 'apakah operator akan langsung sadar jika alat ini gagal sendiri saat pabrik normal berjalan?' Jika Tidak → tandai <em>Hidden Failure</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor level tinggi tangki bahan bakar macet diam, pabrik berjalan normal sampai suatu malam pompa pengisi terus menyala dan tangki meluap kebakaran [S1]. Latihan: sebutkan satu alat pengaman di mesin industri yang kegagalannya bersifat tersembunyi.</p>
  <h4>Batas Cakupan</h4>
  <p>Penandaan awal pada FMEA; perhitungan interval failure-finding kuantitatif berada di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan sebagai cabang khusus pada diagram keputusan RCM (Bab 4.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan FMEA pada pompa/motor utama dan melupakan instrumen proteksi serta sakelar darurat.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Cek Kesiapan Keluaran FMEA (Hand-off Gate ke RCM)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat mutu minimum agar tabel FMEA layak diserahkan ke sesi RCM tanpa mengulang kerja dari nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kesiapan tabel FMEA menggunakan lima syarat serah terima (<em>hand-off gate</em>) [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum tabel FMEA masuk ke RCM, pastikan: (1) setiap baris terikat ke ID aset CMMS yang valid, (2) failure mode spesifik fisik, (3) konsekuensi K3/lingkungan/produksi tertulis jelas, (4) status hidden failure sudah ditandai, dan (5) kontrol aktif saat ini terpisah antara pencegahan dan deteksi [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hand-off gate: gerbang verifikasi mutu sebelum dokumen berpindah dari satu proses ke proses berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek 5 butir: ID Aset Valid → Failure Mode Spesifik → Efek/Konsekuensi Jelas → Tanda Hidden Failure → Pemisahan Kontrol [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menerapkan hand-off gate singkat 15 menit antara tim FMEA dan fasilitator RCM menghemat berjam-jam waktu rapat RCM yang biasanya habis untuk mendefinisikan ulang istilah dasar [S1]. Latihan: sebutkan satu kekacauan di rapat RCM jika baris FMEA belum mencantumkan ID aset yang cocok dengan CMMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Gerbang integrasi sebelum masuk ke Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka Bab 4 (Jembatan FMEA ke RCM).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan spreadsheet FMEA mentah yang belum diverifikasi hanya karena tenggat proyek sudah dekat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Mengubah Keluaran FMEA Menjadi Masukan RCM</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan secara operasional bagaimana baris mode kegagalan dari FMEA diterjemahkan ke diagram keputusan konsekuensi dan pemilihan strategi RCM.</p>
  <details>
  <summary><h3>A. Memetakan Baris FMEA ke 7 Pertanyaan Inti SAE JA1011 / RCM II</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kecocokan alami antara kolom-kolom FMEA dan empat pertanyaan pertama kerangka RCM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kolom FMEA mana yang langsung mengisi pertanyaan 1–4 standar SAE JA1011 [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Empat pertanyaan pertama <em>RCM II</em> / <em>SAE JA1011</em> (Fungsi, Kegagalan Fungsional, Mode Kegagalan, Efek Kegagalan) secara langsung dipasok dari tabel FMEA yang sudah terverifikasi [S1, S2]. Tugas tim integrasi selanjutnya fokus pada tiga pertanyaan tersisa: Konsekuensi, Tugas Proaktif, dan Tindakan Default [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SAE JA1011: standar internasional kriteria evaluasi apakah suatu proses benar-benar memenuhi syarat RCM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan langsung: FMEA [Fungsi, Fail, Mode, Effect] → RCM [Q1–Q4] → RCM Lanjutan [Q5 Konsekuensi, Q6 Tugas Proaktif, Q7 Default/Redesign] [S1, S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memakai langsung data FMEA berkualitas untuk menjawab Q1–Q4 menghilangkan duplikasi pengetikan ulang hingga ~60% dalam lokakarya strategi perawatan [S1]. Latihan: pertanyaan RCM nomor berapa yang belum terjawab oleh tabel FMEA dasar biasa (Q5–Q7)?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan jembatan FMEA–RCM; bukan pengganti metodologi RCM penuh pada Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil langsung keluaran hand-off gate Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh penulisan fungsi dan mode kegagalan dari kertas kosong di sesi RCM padahal FMEA yang valid sudah tersedia.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Empat Kategori Konsekuensi RCM dari Data Efek FMEA</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan setiap efek kegagalan FMEA ke salah satu cabang: Tersembunyi, K3/Lingkungan, Operasional, atau Non-Operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan efek kegagalan dari tabel FMEA ke empat kelompok konsekuensi RCM [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada RCM, keputusan tidak bertumpu pada skor RPN semata, melainkan pada <em>mengapa</em> kegagalan itu penting: apakah <strong>Tersembunyi (Hidden)</strong>, berdampak <strong>K3/Lingkungan</strong>, mengganggu <strong>Operasional</strong> (produksi/kualitas), atau murni <strong>Non-Operasional</strong> (hanya biaya perbaikan langsung) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Consequence-driven strategy: penetapan prioritas perawatan berdasarkan sifat konsekuensi, bukan sekadar peluang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas biaya vs keselamatan: untuk konsekuensi K3/Lingkungan, tugas wajib menurunkan risiko ke tingkat dapat diterima (tanpa sekadar hitung murah–mahal); untuk Operasional/Non-Operasional, biaya tugas harus lebih kecil daripada kerugian yang dicegah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu motor kipas exhaust gas beracun gagal dan berisiko paparan pekerja (K3), kita tidak boleh memilih 'biarkan rusak baru ganti' (<em>run-to-failure</em>); sebaliknya untuk lampu lorong cadangan murah, <em>run-to-failure</em> sangat masuk akal secara ekonomi [S1]. Latihan: kelompokkan efek 'berhentinya satu dari dua pompa transfer redundan' ke kategori konsekuensi tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan prinsip pemilahan konsekuensi tingkat integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan cabang pemilihan tugas pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh gangguan mesin ke satu kategori tunggal 'biaya produksi' sambil mengabaikan cabang Hidden dan K3.</p>
  </details>
  <details>
  <summary><h3>C. Memilih Jenis Tugas Proaktif: On-Condition, Scheduled Restoration, atau Discard</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan karakter pola kegagalan dengan pilihan tugas proaktif yang paling efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara tugas berbasis kondisi (PdM), rekondisi terjadwal, atau penggantian terjadwal berdasarkan perilaku keausan aset [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tugas <strong>On-Condition (PdM)</strong> (seperti vibrasi, IR, analisis oli) menjadi pilihan pertama untuk mode kegagalan acak yang punya interval P–F terukur [S1]. <strong>Scheduled Restoration/Discard</strong> (overhaul atau ganti terjadwal) hanya efektif bila komponen menunjukkan batas umur pakai jelas (<em>wear-out pattern</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>On-condition task: pemeriksaan gejala potensi gagal agar tindakan diambil tepat sebelum rusak fungsional; Run-to-failure (RTF): keputusan sadar membiarkan aset non-kritis berjalan sampai gagal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan uji kelayakan tugas: (1) apakah ada gejala P–F jelas &amp; interval cukup? → pilih PdM; (2) jika tidak, apakah ada pola umur pakai konsisten? → pilih overhaul/ganti terjadwal; (3) jika K3/Hidden &amp; keduanya gagal → redesign wajib / failure-finding [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti seluruh bantalan rol pompa setiap 12 bulan tanpa peduli kondisi aktual justru berisiko memicu kegagalan bayi (infant mortality) akibat kesalahan pasang baru; pemantauan vibrasi on-condition jauh lebih aman dan hemat [S1]. Latihan: sebutkan satu komponen sederhana yang benar-benar cocok untuk <em>scheduled discard</em> (misal filter oli atau sabuk V murah).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan seleksi dasar; analisis Weibull umur pakai lanjut berada pada rumpun Keandalan Lanjutan / Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan keputusan RCM menjadi paket tugas CMMS pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semakin sering komponen dibongkar-pasang terjadwal (PM berlebih), semakin andal mesin tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Menyelaraskan Frekuensi Inspeksi dengan Interval P–F</h3></summary>
  <p><strong>Catatan:</strong> Memberikan aturan praktis menentukan seberapa sering tugas PdM harus dijadwalkan di CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas aman frekuensi inspeksi PdM dari perkiraan interval P–F suatu mode kegagalan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan praktis klasik keandalan menetapkan bahwa interval pemeriksaan on-condition idealnya <strong>seperdua atau kurang dari interval P–F</strong> (misal $T_{inspeksi} \le P\text{–}F / 2$) agar setidaknya ada dua kali kesempatan mendeteksi gejala sebelum kerusakan fungsional terjadi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval P–F: waktu dari gejala awal P dapat dideteksi hingga fungsi hilang F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus praktis: $I_{maks} = (P\text{–}F) / 2$ (atau $/3$ untuk aset sangat kritis agar memberi ruang pesan suku cadang) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pemantauan partikel aus pada oli gearbox memiliki interval P–F rata-rata ~6 bulan, maka jadwal pengambilan sampel oli tiap 2 bulan ($P\text{–}F/3$) atau maksimal 3 bulan ($P\text{–}F/2$) aman memberi waktu pengadaan suku cadang sebelum rusak [S1]. Latihan: jika interval P–F suatu komponen hanya 10 hari, mengapa inspeksi bulanan gagal menangkapnya (karena $I_{\text{maks}} = 10 / 2 = 5$ hari, sehingga jadwal 30 hari jauh melampaui waktu menuju gagal total)?</p>
  <h4>Batas Cakupan</h4>
  <p>Kaidah praktis penjadwalan awal; dapat disesuaikan kembali berdasarkan data aktual CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Input langsung kolom <em>Frequency</em> pada task list CMMS (Bab 5.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan jadwal inspeksi bulanan untuk semua alat secara seragam tanpa memikirkan cepat–lambatnya interval P–F.</p>
  </details>
  <details>
  <summary><h3>E. Menangani Sisa Risiko: Kapan Harus Redesign, Bukan Menambah PM</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan batas bahwa tidak semua kelemahan desain bisa disembuhkan dengan menambahkan checklist inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kondisi ketika tindakan wajib adalah modifikasi desain (<em>redesign</em>), bukan menambah PM [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Apabila suatu mode kegagalan berdampak K3/lingkungan dan tidak ada tugas PdM, overhaul, maupun failure-finding yang layak secara teknis menurunkan risiko ke batas aman, maka standar RCM mewajibkan <strong>perubahan desain, prosedur operasi, atau penambahan pengaman</strong> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Default action: tindakan cadangan saat tugas proaktif gagal atau tidak layak secara ekonomi/teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran: jika sebuah poros terus patah karena radius fillet terlalu tajam, menambah jadwal cek visual harian tidak pernah menghilangkan pemicu tegangan — redesign adalah satu-satunya solusi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada katup pengaman boiler yang terus bocor akibat erosi kecepatan uap ekstrem, alih-alih menambah jadwal inspeksi visual harian, tindakan tepat adalah memodifikasi material trim katup (<em>redesign</em>) ke paduan tahan erosi [S1]. Latihan: sebutkan satu contoh di pabrik Anda di mana tim perawatan terus menambah jadwal cek padahal masalah aslinya adalah cacat desain.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip keputusan batas PM vs Redesign.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan mengantar pembaca ke Bab 5 (Mengonversi Keputusan RCM ke Paket Kerja CMMS).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kegagalan desain dapat ditutup selamanya hanya dengan memperketat frekuensi inspeksi manual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Mengonversi Keputusan RCM Menjadi Rencana Perawatan di CMMS</h2></summary>
<p><strong>Catatan:</strong> Membahas tata cara menerjemahkan strategi perawatan dari atas kertas menjadi Job Plan, Task List, dan jadwal aktif yang siap dieksekusi teknisi.</p>
  <details>
  <summary><h3>A. Konsolidasi Tugas (Task Packaging) agar Efisien bagi Teknisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana ratusan baris mode kegagalan dikelompokkan kembali menjadi rute inspeksi dan paket servis logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan tugas PM/PdM dari berbagai baris FMEA berdasarkan profesi (mekanik/listrik/PdM), frekuensi, dan status mesin (jalan vs stop) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika 1 aset memiliki 40 baris FMEA dan masing-masing dijadikan 1 work order terpisah, planner dan teknisi akan tenggelam dalam kertas kerja [S1]. <strong>Task packaging</strong> menggabungkan seluruh tugas berfrekuensi dan berkeahlian sama ke dalam satu <em>Job Plan</em> atau <em>PM Route</em> yang bersih (misal 'Rute Inspeksi Mekanik Mingguan Area Pompa') [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Task packaging: pengelompokan beberapa instruksi perawatan terpisah menjadi satu paket work order praktis; Job Plan: templat standar berisi langkah, alat, suku cadang, dan estimasi jam kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat kunci pengelompokan: (1) Keahlian (Craft: Mekanik/Listrik/Instrumen), (2) Frekuensi (Mingguan/Bulanan/Tahunan), (3) Status Aset (Running vs Shutdown), (4) Lokasi Area [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima tugas cek oli, breather, bunyi, baut, dan suhu untuk pompa P-101A yang semuanya dilakukan saat mesin berjalan diringkas menjadi 1 work order rute mingguan berdurasi 10 menit [S1]. Latihan: mengapa tugas yang butuh mesin berhenti (shutdown) tidak boleh digabung dalam satu paket work order inspeksi mesin jalan?</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip perancangan paket kerja integrasi; bukan tutorial menu software ERP/CMMS spesifik (milik Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan praktis dari Bab 4 menuju eksekusi kerja di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunggah ratusan baris FMEA satu per satu langsung sebagai work order mandiri ke CMMS.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Standar Job Plan: Langkah, Batas Ukur, Alat, dan Suku Cadang</h3></summary>
  <p><strong>Catatan:</strong> Merinci komponen wajib agar setiap paket kerja CMMS dapat langsung dieksekusi tanpa tebakan teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun 5 elemen wajib Job Plan CMMS: langkah kerja terukur, batas lulus/gagal, estimasi durasi, daftar suku cadang (BOM), dan syarat K3/LOTO [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Work order hasil integrasi FMEA–RCM kehilangan nilainya jika isinya hanya kalimat 'lakukan PM pompa'. Job Plan yang matang selalu menyertakan batas ukur numerik (misal 'torsi baut 85 Nm', 'air oli &lt; 200 ppm'), kode suku cadang pasti, alat ukur khusus, serta catatan isolasi energi (LOTO) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LOTO (Lockout/Tagout): prosedur pengamanan isolasi energi sebelum perawatan dimulai; Standard time: perkiraan realistis jam kerja teknisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Templat 5 elemen: [1. Tujuan &amp; Mode Kegagalan yang Dicegah] + [2. Syarat K3/LOTO] + [3. Alat &amp; Suku Cadang] + [4. Langkah &amp; Batas Numerik] + [5. Tindakan bila Gagal] [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan tautan langsung nomor mode kegagalan FMEA ke header Job Plan membuat teknisi mengerti <em>mengapa</em> tugas itu penting — bukan sekadar mencentang kotak 'OK' [S1]. Latihan: sebutkan satu dampak bila Job Plan CMMS tidak mencantumkan kode filter atau ukuran kunci yang dibutuhkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar konten paket kerja perawatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan teknis reliability engineer dengan kebutuhan harian planner (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis instruksi terlalu umum sehingga mutu pemeriksaan bergantung penuh pada siapa teknisi yang sedang bertugas.</p>
  </details>
  <details>
  <summary><h3>C. Rasionalisasi PM Lama: Menghapus Tugas Usang dan Duplikat</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan disiplin penting membuang PM lama sebelum mengaktifkan PM baru hasil RCM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan <em>PM rationalization</em> wajib dilakukan agar beban kerja teknisi tidak membengkak dua kali lipat [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ketika PM baru hasil RCM dimasukkan ke CMMS tanpa menghapus atau menggabungkan PM lama bawaan proyek, jam kerja perawatan membengkak dan teknisi kewalahan mengejar kepatuhan jadwal [S1]. Setiap tugas lama dibandingkan satu per satu: pertahankan, revisi frekuensi, gabungkan, atau nonaktifkan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PM rationalization: pembersihan dan penyelarasan tugas PM lama terhadap keputusan baru berbasis risiko RCM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks keputusan 4 opsi: Keep (tetap valid) | Modify (ubah langkah/interval) | Merge (gabung ke rute baru) | Eliminate (hapus karena tak punya dasar mode kegagalan jelas) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam banyak proyek integrasi pabrik, rasionalisasi berhasil memangkas ~20–30% jam kerja PM bernilai rendah (seperti membongkar-pasang motor sehat) untuk dialihkan ke tugas PdM berisiko tinggi [S1]. Latihan: sebutkan satu contoh tugas PM lama yang sering dilakukan terus-menerus tanpa nilai tambah nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen transisi PM; audit teknis rinci dibahas pada Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kapasitas kerja teknisi saat transisi sistem baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh PM baru hasil RCM di atas jadwal PM lama yang tidak pernah ditinjau ulang.</p>
  </details>
  <details>
  <summary><h3>D. Penyelarasan Inventaris Suku Cadang Kritis (BOM) dan Reorder Point</h3></summary>
  <p><strong>Catatan:</strong> Memastikan suku cadang pendukung tugas preventif maupun tindak lanjut temuan PdM tersedia di gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keterkaitan antara interval P–F, waktu tunggu pengadaan (<em>lead time</em>), dan keputusan stok gudang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Deteksi dini vibrasi atau analisis oli menjadi sia-sia bila saat alarm berbunyi, suku cadang bantalan khusus membutuhkan lead time impor 16 minggu sementara stok gudang kosong [S1]. Setiap strategi PdM dan PM hasil RCM harus disinkronkan dengan daftar BOM dan titik pemesanan ulang (<em>reorder point</em>) gudang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lead time: lama waktu sejak pesanan pembelian terbit hingga barang tiba di gudang; Reorder point: batas stok minimum pemicu pemesanan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah cepat: jika <em>lead time</em> suku cadang kritis &gt; interval P–F komponen → wajib simpan stok aman (<em>safety stock</em>) di gudang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bantalan rol sferis C3 impor ber-lead time 12 minggu dengan interval P–F hanya 6 minggu, pabrik wajib menyimpan minimal 1 unit cadangan terverifikasi di gudang [S1]. Latihan: mengapa kode sufiks lengkap wajib dikunci dalam BOM CMMS?</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi teknis suku cadang; model matematis EOQ inventaris di luar ruang lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan hasil RCM dengan kesiapan eksekusi planner (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencabut jadwal stok komponen kritis demi penghematan modal kerja sesaat tanpa mengecek waktu tunggu impornya.</p>
  </details>
  <details>
  <summary><h3>E. Uji Coba (Pilot) dan Umpan Balik Teknisi Sebelum Peluncuran Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menguji Job Plan dan rute inspeksi baru bersama teknisi lapangan agar realistis dan mudah dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan fase uji coba 30–60 hari pada satu area percontohan sebelum memperluas paket PM baru ke seluruh pabrik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jangan pernah meluncurkan ratusan Job Plan baru ke seluruh pabrik dalam satu hari. Pilih satu lini produksi sebagai pilot selama 1–2 siklus jadwal, minta umpan balik jujur teknisi (apakah durasi cukup, alat cocok, kalimat mudah dipahami), lalu perbaiki sebelum <em>go-live</em> penuh [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilot area: unit produksi percontohan untuk memvalidasi kesiapan paket kerja dan penerimaan pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist evaluasi pilot: (1) rasio penyelesaian tepat waktu, (2) akurasi estimasi jam kerja, (3) kualitas input temuan teknisi di CMMS, (4) kejelasan instruksi lapangan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji coba 1 bulan pada area pompa pendingin sering mengungkap temuan praktis sederhana — seperti titik pengukuran IR terhalang pelindung logam yang perlu dilubangi jendela intip [S1]. Latihan: mengapa melibatkan teknisi senior dalam review draft Job Plan menaikkan tingkat kepatuhan?</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen perubahan praktis peluncuran tugas CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai proaktif FMEA → RCM → CMMS dan membuka rantai reaktif RCA → CMMS (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Meluncurkan ratusan jadwal PM baru tanpa pernah menguji waktu tempuh dan akses fisik sebenarnya di lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menyiapkan Keluaran RCA yang Siap Masuk ke CMMS</h2></summary>
<p><strong>Catatan:</strong> Memastikan setiap hasil investigasi kegagalan tidak berhenti sebagai PDF panjang, melainkan terpecah menjadi tindakan terstruktur yang dapat dilacak di CMMS.</p>
  <details>
  <summary><h3>A. Memecah Narasi RCA Menjadi Daftar Tindakan Atomik (Actionable Items)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kalimat rekomendasi luas menjadi baris tugas tunggal yang jelas dapat dijadikan work order terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah rekomendasi RCA majemuk menjadi tindakan atomik dengan satu PIC dan satu bukti selesai [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Satu rekomendasi RCA sering mencampur tiga hal sekaligus ('perbaiki segel, revisi PM, dan latih teknisi'). Sebelum masuk CMMS, pecah menjadi tiga tiket terpisah: (1) WO perbaikan mekanis segel, (2) tiket revisi dokumen Job Plan PM, dan (3) tugas pelatihan tim [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Actionable item: unit tugas terkecil yang dapat ditugaskan ke tepat satu penanggung jawab hingga selesai penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji atomisitas: satu tugas CMMS = 1 aset/dokumen + 1 penanggung jawab (PIC) + 1 tenggat tanggal + 1 bukti selesai terukur [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah rekomendasi 'tingkatkan kebersihan oli gearbox' menjadi 'WO #1: pasang desiccant breather pada GB-201' dan 'WO #2: jadwalkan flush oli &amp; ambil sampel bulan depan' langsung memungkinkan pelacakan persentase penyelesaian di dashboard [S1]. Latihan: pecah kalimat 'perbaiki misalignment dan perbarui SOP alignment' menjadi dua tiket terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengolahan keluaran RCA; teknik analisis fisik akar masalah sendiri ada di Buku 19 dan ASM Vol. 11 [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data masukan langsung untuk pemrosesan tiket CMMS di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan satu work order raksasa berisi sepuluh rekomendasi lintas departemen sehingga statusnya menggantung selamanya.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Jenis Tindakan: Korektif, Preventif, Desain, dan Prosedur</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jalur eksekusi tepat karena tidak semua hasil RCA berbentuk pekerjaan kunci pas di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan empat tipe tindakan RCA ke jalur pelacakan yang sesuai (CMMS WO, PM Master, MoC, atau Dokumen/SOP) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tindakan perbaikan fisik masuk sebagai <strong>Corrective Work Order</strong> di CMMS; tindakan pencegahan rutin masuk sebagai <strong>Revisi PM/PdM Master Data</strong>; perubahan geometri/material masuk sebagai <strong>Engineering MoC</strong>; dan celah tata cara masuk ke <strong>Revisi SOP/Training</strong> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Corrective WO: perintah kerja perbaikan langsung; PM Master update: perubahan pada templat jadwal rutin masa depan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta jalur: Perbaikan fisik → Corrective WO CMMS | Pencegahan rutin → Revisi PM Master | Ubah desain → Tiket MoC | Prosedur → Revisi SOP/LMS [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus konveyor tambang, penggantian baut bypass dengan fusible plug adalah Corrective WO segera, sedangkan perubahan radius fillet poros adalah Engineering MoC [S1]. Latihan: ke jalur mana 'penambahan batas alarm air oli 200 ppm' seharusnya dimasukkan?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilahan jalur tindak lanjut organisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah penumpukan tugas administratif di antrean teknisi mekanik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menugaskan teknisi mekanik mengurus revisi prosedur pengadaan gudang di dalam work order lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Menetapkan Prioritas Tindakan Berdasarkan Risiko, Bukan Siapa yang Paling Keras</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tingkat kekritisan aset dan dampak keselamatan untuk menentukan urutan pengerjaan tiket hasil RCA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan tiga tingkat prioritas (P1 Segera/K3, P2 Tinggi/Terjadwal Cepat, P3 Menengah/Overhaul) pada tindakan RCA [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Semua tindakan RCA tidak mungkin selesai besok pagi. Prioritas wajib mencerminkan risiko aktual: <strong>P1</strong> (bahaya K3/lingkungan aktif atau aset kritis terancam gagal segera), <strong>P2</strong> (penurunan keandalan bermakna, jadwalkan di window stop dekat), dan <strong>P3</strong> (peningkatan jangka panjang/redesign pada turnaround tahunan) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas berbasis risiko: penetapan tenggat kerja sesuai tingkat bahaya dan konsekuensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skala tenggat praktis: P1 (&lt; 24–72 jam / mitigasi sementara segera) | P2 (2–4 minggu) | P3 (1–6 bulan / jadwal turnaround) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan segel bocor uap panas di jalur utama diberi prioritas P1 karena berisiko cedera pekerja langsung, sementara modifikasi material impeller pompa transfer untuk memperpanjang umur pakai dijadwalkan sebagai P2–P3 sebelum overhaul berikutnya [S4]. Latihan: sebutkan dampak jika 100% tindakan RCA sama-sama dilabeli 'DARURAT P1'.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan prioritas integrasi RCA–CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kerja planner saat menyusun jadwal mingguan (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan urutan tiket perbaikan hanya berdasarkan departemen mana yang paling sering menelepon.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Penutupan Ganda: 'Selesai Eksekusi' vs 'Terverifikasi Efektif'</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan secara tegas penyelesaian teknis oleh teknisi dari pembuktian jangka menengah oleh reliability engineer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan status tiket <em>Work Complete</em> (oleh teknisi) dari status <em>Verified Effective</em> (oleh reliability engineer) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk mencegah penutupan prematur di dokumen RCA sebelum dikirim ke CMMS, tetapkan dua kolom status wajib sejak awal: (1) <strong>Closed-Action</strong> (tindakan fisik atau revisi SOP terpasang dengan foto bukti) dan (2) <strong>Verified Effective</strong> (kriteria lulus terukur yang baru boleh dicentang setelah periode uji yang ditentukan) [S4, S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Effectiveness verification: audit lanjutan pasca-perbaikan untuk membuktikan akar masalah benar-benar hilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Status alur 4 tahap: Open → In Progress → Pending Verification (bukti fisik sudah ada) → Closed-Effective (lulus uji tren 3–12 bulan) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah spring hanger kompresor pupuk diperbaiki (Done), status RCA tetap berada di <em>Pending Verification</em> hingga tren getaran $2\times\text{RPM}$ terbukti stabil rendah melewati masa operasi 6 bulan [S1]. Latihan: sebutkan alasan mengapa KPI 'penutupan efektif' jauh lebih penting daripada sekadar 'tiket ditutup'.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip verifikasi ganda; mekanisme pencatatan detail FRACAS ada di Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali tahap verifikasi Buku 19 ke dalam sistem manajemen Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membolehkan teknisi menutup permanen tiket RCA sendiri tanpa review bukti efektivitas.</p>
  </details>
  <details>
  <summary><h3>E. Menghubungkan Tautan Referensi Silang RCA ↔ Work Order CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keterlacakan (traceability) dua arah antara nomor laporan RCA dan seluruh nomor tiket CMMS turunannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat pencantuman ID laporan RCA di seluruh tiket CMMS terkait (dan sebaliknya) saat audit eksternal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap tiket perbaikan yang lahir dari RCA wajib mencantumkan nomor referensi laporan RCA (misal `RCA-2026-014`), dan dokumen RCA wajib mencantumkan daftar nomor WO CMMS-nya [S1]. Saat auditor ISO atau manajemen bertanya 'apakah masalah tahun lalu sudah tuntas?', seluruh rantai bukti dapat dibuka dalam hitungan detik [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Traceability link: tautan ID timbal balik antara kejadian gagal, dokumen investigasi, dan tiket tindakan di CMMS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format penandaan sederhana: awali deskripsi pendek WO dengan `[RCA-2026-014]` agar mudah difilter dalam laporan CMMS [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam audit keandalan tahunan, keterlacakan dua arah langsung memisahkan biaya perbaikan rutin harian dari biaya proyek penghapusan bad-actor [S1]. Latihan: sebutkan kesulitan yang dialami auditor jika nomor WO tidak pernah ditautkan ke nomor RCA.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik keterlacakan integrasi data.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan membuka Bab 7 (Alur Operasional RCA ke CMMS).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan daftar tindak lanjut RCA di spreadsheet Excel terpisah yang terputus dari sistem CMMS resmi pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Alur Integrasi Operasional: Dari Laporan RCA ke Work Order CMMS</h2></summary>
<p><strong>Catatan:</strong> Menguraikan langkah harian memproses, menjadwalkan, mengeksekusi, dan memverifikasi tiket hasil RCA di dalam CMMS.</p>
  <details>
  <summary><h3>A. Gerbang Persetujuan (Screening &amp; Approval) Sebelum Masuk Backlog</h3></summary>
  <p><strong>Catatan:</strong> Mencegah duplikasi tiket dan memastikan setiap tindakan RCA layak secara teknis maupun anggaran sebelum masuk antrean kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan tiga cek cepat sebelum tiket RCA diterima menjadi backlog aktif CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Saat rekomendasi RCA diajukan ke CMMS, <em>planner</em> bersama <em>reliability engineer</em> memeriksa: (1) apakah tiket serupa sudah ada di backlog (cegah duplikasi), (2) apakah lingkup kerja dan suku cadang sudah jelas, dan (3) apakah prioritas P1/P2/P3 serta anggaran sudah disetujui manajemen [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Backlog CMMS: daftar seluruh pekerjaan perbaikan/peningkatan yang sudah disetujui dan siap direncanakan atau dijadwalkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga status saring: Approved to Plan (siap direncanakan) | Need More Info (kembalikan ke pengusul) | Duplicate/Merged (gabungkan dengan tiket lama) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyaringan rutin mingguan sering mendeteksi 2–3 tiket RCA yang ternyata sama-sama meminta perbaikan segel debu di jalur konveyor yang identik sehingga dapat disatukan menjadi satu paket shutdown efisien [S1]. Latihan: mengapa tiket tanpa informasi ruang lingkup jelas dilarang langsung masuk antrean jadwal mingguan?</p>
  <h4>Batas Cakupan</h4>
  <p>Alur kendali mutu backlog; bukan tutorial perangkat lunak CMMS (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Langkah pertama alur operasional pasca-Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan siapa saja memasukkan permintaan kerja kabur tanpa penyaringan ke dalam backlog utama.</p>
  </details>
  <details>
  <summary><h3>B. Perencanaan (Planning) Tiket RCA: Ketersediaan Suku Cadang, Alat, dan Izin Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menjamin saat tiket dijadwalkan, teknisi tidak membuang waktu menunggu barang atau dokumen keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan empat syarat status <em>Ready-to-Schedule</em> bagi sebuah work order hasil RCA [S1, S6].</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah work order baru boleh masuk jadwal minggu depan (<em>Ready-to-Schedule</em>) bila: (1) instruksi kerja jelas, (2) seluruh suku cadang sudah tersedia secara fisik di gudang (<em>kitted</em>), (3) alat khusus/crane siap, dan (4) kebutuhan izin kerja panas/LOTO/ruang terbatas sudah diidentifikasi [S1, S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kitting: pengumpulan dan pengemasan terlebih dahulu seluruh suku cadang satu work order di kotak khusus sebelum hari eksekusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist Ready-to-Schedule: Lingkup Jelas + Part Tersedia (Kitted) + Alat Siap + Izin Kerja/LOTO Jelas [S1, S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim perawatan yang menerapkan disiplin kitting sebelum menjadwalkan tiket RCA secara signifikan meningkatkan <em>wrench time</em> (waktu kerja produktif teknisi di aset) dibanding tim yang baru mencari baut saat mesin sudah dibongkar [S1, S6]. Latihan: sebutkan dampak jadwal jika tiket penggantian bantalan dipaksa jalan padahal segel barunya masih di jalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar perencanaan kerja perawatan terpadu.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan tugas inti seorang <em>planner</em> yang diuraikan lebih dalam pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan pekerjaan kritis tanpa memverifikasi stok fisik suku cadang di rak gudang.</p>
  </details>
  <details>
  <summary><h3>C. Eksekusi Lapangan, Pencatatan As-Found, dan As-Left</h3></summary>
  <p><strong>Catatan:</strong> Memastikan teknisi merekam kondisi nyata sebelum dan sesudah perbaikan kembali ke dalam CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pentingnya mencatat data <em>as-found</em> (kondisi ditemukan) dan <em>as-left</em> (kondisi ditinggalkan) pada penutupan tiket RCA [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Selain menyelesaikan perbaikan, teknisi wajib merekam dua angka penting ke tiket CMMS: kondisi <strong>as-found</strong> (misal 'selisih alignment 0,65 mm, baut longgar 2 buah') dan kondisi <strong>as-left</strong> (misal 'selisih akhir 0,03 mm, torsi 120 Nm') beserta foto ringkas [S1]. Data inilah yang kelak menjadi emas bagi evaluasi reliability engineer [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>As-found / As-left: perbandingan kondisi teknis komponen saat dibuka vs setelah dipasang kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format wajib catatan tutup WO: Temuan As-Found + Tindakan Aktual + Angka As-Left + Kode Mode/Cause + Foto Bukti [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Catatan as-found 'torsi baut kendor dan fretting di 4 lubang' menjadi bukti paling kuat untuk merevisi nilai Occurrence pada tabel FMEA — bukan sekadar kalimat 'ganti baru selesai' [S1, S3]. Latihan: sebutkan satu data as-left yang wajib dicatat setelah memasang kopling baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar pelaporan eksekusi teknisi lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan data umpan balik berkualitas tinggi untuk Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'done OK' saja pada kolom komentar penutupan work order kritis.</p>
  </details>
  <details>
  <summary><h3>D. Pelacakan Otomatis Tindakan Lewat Jatuh Tempo (Overdue Actions)</h3></summary>
  <p><strong>Catatan:</strong> Membangun visibilitas sederhana agar tiket tindakan RCA prioritas tinggi tidak terlupakan berbulan-bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun mekanisme eskalasi mingguan sederhana untuk tiket tindakan RCA yang melewati tenggat waktu [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi gagal bila tiket tindakan RCA tenggelam di antara ratusan tiket rutin. Beri label/kode khusus (misal `ACT-RCA`) agar CMMS dapat menarik satu laporan ringkas mingguan berisi daftar tiket overdue berdasarkan prioritas P1/P2/P3 [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Overdue escalation: mekanisme pelaporan otomatis kepada manajer bila tindakan risiko tinggi melewati tenggat waktu tanpa pembaruan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan eskalasi 3 lapis: mendekati tenggat (-7 hari) → pengingat ke PIC | lewat tenggat (+1 hari) → masuk rapat mingguan | lewat &gt; 30 hari (P1/P2) → eskalasi ke Manajer Pabrik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menampilkan grafik sederhana 'Jumlah Tindakan RCA Overdue' tepat di agenda pertama rapat mingguan manajemen menjaga tingkat ketepatan waktu penyelesaian tetap di atas 85–90% [S1]. Latihan: sebutkan alasan mengapa tenggat tiket hanya boleh diubah melalui persetujuan tertulis (bukan digeser diam-diam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola tindak lanjut berbasis CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelacakan lapangan dengan siklus belajar organisasi Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan PIC menggeser mundur tanggal jatuh tempo tiket RCA terus-menerus tanpa catatan hambatan.</p>
  </details>
  <details>
  <summary><h3>E. Tinjauan Audit Pasca-Eksekusi dan Penutupan Akhir Tiket</h3></summary>
  <p><strong>Catatan:</strong> Menutup putaran alur operasional dengan memverifikasi apakah gejala awal di aset benar-benar hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci bukti minimum yang dibutuhkan sebelum tiket perbaikan RCA berpindah dari <em>Pending Verification</em> ke <em>Closed-Effective</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Saat tanggal tinjauan akhir tiba di CMMS, <em>reliability engineer</em> mengaudit kesesuaian bukti tren aktual terhadap kriteria lulus yang telah ditetapkan; bila kegagalan berulang (<em>repeat failure</em>) terjadi, tiket <strong>wajib dibuka ulang (re-open)</strong> dan dikembalikan ke investigasi RCA lanjutan — bukan ditutup sebagai kasus baru terpisah [S4, S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Closed-effective: penutupan sah berdasar bukti data kinerja pasca-perbaikan, bukan sekadar bukti pembelian suku cadang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga cek penutupan: (1) seluruh tindakan anak selesai? (2) tren kondisi aset kembali sehat? (3) tidak ada repeat failure dalam periode uji? [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila 4 bulan setelah perbaikan bantalan kipas tidak ada kenaikan puncak BPFO dan kadar air oli stabil rendah, reliability engineer mengklik <em>Verified Effective</em> dan menyimpan ringkasan singkatnya sebagai kasus sukses [S1]. Latihan: apa yang harus dilakukan bila pada bulan ke-3 masalah yang sama muncul kembali (buka kembali RCA karena akar sejati belum tertangkap!)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tahap akhir integrasi RCA–CMMS sebelum membahas siklus umpan balik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan membuka Bab 8 (Umpan Balik CMMS ke FMEA &amp; RCM).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan penutupan administratif tiket pengadaan dengan keberhasilan pemecahan masalah teknik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Siklus Balik: Memakai Data CMMS untuk Memperbarui FMEA dan RCM</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana data histori kerusakan aktual dan biaya perbaikan di CMMS diolah untuk menyempurnakan kembali tabel FMEA dan interval PM/RCM.</p>
  <details>
  <summary><h3>A. Analisis Pareto 'Bad Actors' dari Data CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menyaring 10–20% aset yang menyedot 80% downtime dan biaya perbaikan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan prioritas <em>Bad Actors</em> berdasarkan kombinasi frekuensi gagal, total jam downtime, dan biaya perbaikan dari CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kuartal, ekstrak data work order korektif darurat dari CMMS untuk membuat dua grafik Pareto: (1) berdasarkan total <strong>jam downtime produksi</strong> dan (2) berdasarkan total <strong>biaya perbaikan/suku cadang</strong> [S1]. Lima sampai sepuluh aset teratas (<em>Bad Actors</em>) langsung masuk prioritas tinjauan ulang FMEA/RCM [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bad actor: aset atau mode kegagalan yang secara berulang menyumbang porsi kerugian terbesar bagi keandalan pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan seleksi: ekstrak WO darurat 6–12 bulan → kelompokkan per ID Aset &amp; Kode Failure Mode → urutkan dari kerugian terbesar → pilih Top 5 untuk tinjauan mendalam [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Analisis Pareto sering mengungkap bahwa satu lini pompa transfer murah ternyata menguras biaya perbaikan tahunan lebih besar dibanding satu kompresor besar yang dirawat disiplin [S1]. Latihan: sebutkan mengapa menyusun Pareto <em>berdasarkan jumlah kerusakan saja</em> bisa menipu (10 kali ganti sekring 5 menit kalah merugikan dibanding 1 kali gagal gearbox 4 hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengolahan data histori CMMS tingkat integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah data pasif CMMS menjadi pemicu aktif perbaikan FMEA/RCM.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat grafik Pareto hanya dari satu bulan data sehingga terpengaruh oleh satu kejadian acak tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Memperbarui Nilai Occurrence dan Detection di FMEA Berdasarkan Bukti</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengkalibrasi ulang skor risiko FMEA dari estimasi awal menjadi angka berbasis fakta lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan skor <em>Occurrence</em> pada FMEA berdasarkan frekuensi kegagalan aktual tercatat di CMMS [S3, S5].</p>
  <h4>Poin bahasan</h4>
  <p>Pada proyek baru, angka Occurrence di FMEA bersifat tebakan berbasis literatur. Setelah 1 tahun operasi, data CMMS menyediakan laju kegagalan nyata ($\lambda$ = gagal per tahun) [S1, S5]. Mode kegagalan yang lebih sering muncul dari dugaan wajib dinaikkan skor Occurrence-nya agar mendapat strategi kontrol lebih kuat [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Failure rate ($\lambda$): jumlah kegagalan dibagi total jam/tahun operasi aktual; Rekalibrasi FMEA: pembaruan skor berbasis data lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pembaruan: hitung gagal aktual per aset per tahun → cocokkan dengan tabel skala Occurrence pabrik → bila AP naik ke High/Medium, jadwalkan review RCM [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mode 'bocor segel pompa' yang awalnya dinilai $O = 2$ (jarang), ternyata muncul 5 kali dalam 12 bulan di CMMS sehingga dinaikkan ke $O = 7$ dan langsung memicu perubahan rencana desain flush seal [S1, S3]. Latihan: kapan skor <em>Detection</em> boleh diturunkan (saat alat PdM efektif baru benar-benar terpasang dan terbukti menangkap gejala dini)?</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelarasan dinamis FMEA hidup (<em>living FMEA</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup putaran umpan balik yang dijelaskan pada Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan skor estimasi desain tahun pertama tidak pernah disentuh meski data pabrik sudah berjalan lima tahun.</p>
  </details>
  <details>
  <summary><h3>C. Menambahkan Mode Kegagalan Baru yang Tak Terduga (Emerging Modes)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kejutan kegagalan baru akibat perubahan bahan baku, cuaca ekstrem, atau penuaan aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prosedur cepat menyisipkan mode kegagalan baru hasil RCA lapangan ke dalam baris FMEA aktif [S3].</p>
  <h4>Poin bahasan</h4>
  <p>FMEA awal tidak mungkin meramal seluruh cara mesin akan rusak di masa depan — misalnya perubahan kualitas bahan baku batubara memicu erosi jenis baru pada fan IDF [S1]. Setiap kali muncul mode kegagalan yang belum ada di tabel FMEA, tambahkan sebagai baris baru lengkap dengan kode RCM dan kontrolnya [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Emerging failure mode: mode kegagalan yang baru muncul pasca-perubahan kondisi operasi atau penuaan jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tambah baris baru: temuan RCA menunjukkan mode belum tercatat → buat baris baru di FMEA aset tersebut → periksa apakah aset sejenis lain (<em>sister assets</em>) turut rentan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan keretakan korosi pipa akibat berubahnya pH air pendingin segera memicu penambahan baris mode korosi baru pada seluruh FMEA penukar panas di unit yang sama [S1]. Latihan: mengapa pemeriksaan <em>sister assets</em> penting setiap kali satu mode baru ditemukan?</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur pemeliharaan basis data risiko hidup.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan utama siklus belajar lintas aset pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memperbaiki satu mesin yang rusak tanpa menyalin pembaruan baris FMEA ke mesin kembar di sebelahnya.</p>
  </details>
  <details>
  <summary><h3>D. Menyetel Ulang Interval PM/PdM dari Temuan 'No Fault Found' vs Gagal Sebelum Jadwal</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan frekuensi tugas perawatan agar tidak terlalu sering (boros) maupun terlalu jarang (kecolongan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan data temuan CMMS untuk menilai kapan suatu interval PM perlu diperpanjang atau diperpendek [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika 98% dari tugas inspeksi/ganti komponen tertentu selalu berstatus 'normal/sehat' tanpa temuan selama 2–3 tahun, intervalnya berpeluang <strong>diperpanjang</strong> secara aman untuk menghemat jam kerja [S1]. Sebaliknya, bila kerusakan kerap muncul <em>sebelum</em> tanggal PM tiba, intervalnya terlalu panjang atau metodenya salah (pertimbangkan beralih ke PdM) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PM optimization (PMO): penyempurnaan jadwal perawatan aktif menggunakan bukti historis temuan CMMS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua sinyal penyesuaian: terlalu sering 'tidak ada masalah' (evaluasi perpanjangan interval secara hati-hati) vs sering gagal di antara jadwal (perpendek interval / tambah PdM / redesign) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Analisis 3 tahun riwayat CMMS membuktikan filter udara ruang panel bersih yang diganti bulanan masih sangat bersih sehingga intervalnya aman diperpanjang menjadi kuartalan — menghemat puluhan jam kerja tanpa menaikkan risiko [S1]. Latihan: mengapa interval PM komponen K3 tidak boleh diperpanjang sembarangan hanya berdasarkan satu tahun tanpa masalah?</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip optimasi jadwal berbasis bukti; kehati-hatian ekstra pada aset K3/lingkungan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke penguatan peran planner dan reliability engineer (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong frekuensi seluruh PM secara rata-rata 30% hanya untuk mengejar target efisiensi anggaran jangka pendek.</p>
  </details>
  <details>
  <summary><h3>E. Ritme Review Tahunan Integrasi FMEA–RCM–CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jadwal tinjauan teratur agar sistem tidak kembali mati setelah beberapa bulan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kalender tata kelola tahunan untuk menjaga sinkronisasi FMEA, RCA, RCM, dan CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa jadwal tinjauan resmi, dokumen akan kembali usang. Tetapkan tiga ritme sederhana: <strong>Mingguan</strong> (screening backlog &amp; overdue tiket RCA), <strong>Kuartalan</strong> (Pareto Bad Actors &amp; evaluasi KPI), dan <strong>Tahunan</strong> (review pembaruan FMEA aset kritis Kelas A bersama operasi dan K3) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Governance cadence: ritme rapat tetap lintas fungsi untuk menjaga sistem integrasi terus hidup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalender 3 lapis: Mingguan (Planner + Ops + Supervisor) → Kuartalan (Reliability Engineer + Manajer) → Tahunan (Audit Living FMEA Kelas A) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu rapat review kuartalan selama 90 menit yang hanya membahas Top 5 Bad Actors dari CMMS jauh lebih berdampak dibanding rapat seremonial panjang tanpa data angka [S1]. Latihan: siapa yang paling tepat memimpin rapat review pembaruan FMEA tahunan (Reliability Engineer bersama perwakilan Operasi)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola siklus hidup sistem integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mengantar pembaca ke Bab 9 tentang Siklus Belajar Organisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu sampai terjadi kecelakaan atau downtime besar baru membuka kembali folder FMEA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Siklus Belajar Organisasi: Menjaga Pengetahuan Tetap Hidup</h2></summary>
<p><strong>Catatan:</strong> Membahas bagaimana pabrik menangkap pelajaran dari setiap kejadian gagal sehingga kesalahan yang sama tidak berulang saat pergantian personel.</p>
  <details>
  <summary><h3>A. Mengubah Pengalaman Individu Menjadi Memori Organisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi risiko hilangnya keahlian ketika teknisi atau engineer senior pensiun atau mutasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua cara sederhana mengubah pengetahuan diam (<em>tacit knowledge</em>) teknisi senior menjadi aset sistem [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Banyak pabrik sangat bergantung pada segelintir teknisi senior yang 'hafal suara mesin'. Ketika mereka pensiun, kegagalan lama kembali berulang [S1]. Mengabadikan trik deteksi dan solusi akar masalah ke dalam Job Plan CMMS, kartu pelajaran satu halaman (<em>One-Point Lesson</em>), dan tautan kasus mengubah pengalaman pribadi menjadi memori permanen perusahaan [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tacit knowledge: pengalaman tak tertulis di kepala individu; One-Point Lesson (OPL): lembar ringkas 1 halaman berisi 1 foto/diagram pelajaran kunci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah cerita lisan menjadi dokumen kerja: cerita teknisi saat kopi pagi → verifikasi reliability engineer → tuangkan ke Job Plan / OPL bergambar → simpan terhubung ke ID aset [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah satu teknisi senior membagikan cara mengenali bunyi awal celah kendor hub pulley lewat OPL bergambar, seluruh teknisi muda di tiga shift berbeda mampu mengenalinya lebih dini [S1]. Latihan: sebutkan satu risiko utama bila sejarah perawatan hanya ada di catatan pribadi buku saku seorang supervisor.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar siklus belajar organisasi; arsitektur basis pengetahuan lengkap berada pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil lapangan Bab 7–8 ke budaya belajar jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh pelajaran penting dari kegagalan mahal hanya diceritakan lisan sekali saat briefing pagi.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme 'Read-Across' ke Aset Sejenis (Sister Assets)</h3></summary>
  <p><strong>Catatan:</strong> Melipatgandakan nilai satu investigasi RCA dengan menerapkan perbaikannya ke seluruh unit serupa di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur <em>read-across</em> empat langkah dari satu kasus gagal ke kelompok aset kembar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Saat satu pompa air pendingin rusak akibat segel bocor masuk air, jangan hanya perbaiki pompa tersebut. Jalankan <strong>read-across</strong>: daftar seluruh pompa sejenis di area pabrik, periksa apakah mereka memakai jenis segel dan prosedur sama, terapkan mitigasi serentak, dan perbarui seluruh PM terkait di CMMS [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Read-across / Horizontal deployment: penyebaran otomatis pelajaran dan perbaikan dari satu aset ke seluruh aset serupa lintas lini atau lintas pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat langkah cepat: (1) identifikasi ciri risiko utama, (2) cari seluruh aset kembar via CMMS, (3) jadwalkan cek/verifikasi serempak, (4) perluas revisi PM/BOM ke seluruh unit terdampak [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan read-across dari satu kasus macetnya koil pendingin bantalan fan IDF ke enam fan boiler lain di satu pembangkit langsung mencegah potensi enam kali trip serupa di masa depan [S1]. Latihan: sebutkan satu manfaat besar memiliki hirarki &amp; tipe aset seragam di CMMS untuk mempercepat read-across.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik penyebaran perbaikan lintas unit.</p>
  <h4>Keterkaitan</h4>
  <p>Memaksimalkan ROI setiap jam investigasi RCA.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memperbaiki tepat satu unit yang baru saja rusak sambil menunggu unit kembar di sebelahnya ikut gagal.</p>
  </details>
  <details>
  <summary><h3>C. Budaya Pelaporan Tanpa Menyalahkan (Just Culture)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat psikologis agar teknisi jujur melaporkan gejala awal, kesalahan pemasangan, dan near-miss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kesalahan jujur berbasis celah sistem dari pelanggaran sengaja dalam investigasi keandalan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika setiap laporan kegagalan berujung pada hukuman kepada teknisi, orang akan segera menyembunyikan masalah kecil dan menghapus jejak bukti [S1]. Budaya adil (<strong>Just Culture</strong>) fokus bertanya <em>'sistem apa yang membuat kesalahan ini mudah terjadi?'</em> sambil tetap tegas terhadap tindakan sengaja mengabaikan aturan keselamatan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Just culture: budaya organisasi yang adil, transparan, dan berfokus pada perbaikan sistem daripada mencari kambing hitam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip tanya cepat: ganti pertanyaan 'siapa yang salah?' dengan 'apakah prosedur, suku cadang, dan alat kerja saat itu cukup mendukung teknisi bekerja benar?' [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika seorang teknisi berani mengaku bahwa ia memasang bantalan tanpa mengecek sufiks C3 karena kotak rak gudang tidak berlabel jelas, pabrik langsung menemukan celah sistemik gudang — alih-alih menghukum dan membiarkan jebakan sama menunggu korban berikutnya [S1]. Latihan: sebutkan satu akibat buruk bagi keandalan CMMS bila teknisi takut melaporkan near-miss.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada budaya keandalan dan keterbukaan data.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan lingkungan sehat bagi rapat review Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari satu nama teknisi untuk disalahkan di akhir laporan RCA sebagai jalan pintas manajemen.</p>
  </details>
  <details>
  <summary><h3>D. Berbagi Pelajaran dalam Safety/Reliability Share 10 Menit</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan pembelajaran dari FMEA dan RCA sebagai kebiasaan ringan rutin, bukan acara langka setahun sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun format <em>Reliability Moment</em> 10 menit berisi masalah, akar masalah, dan tindakan pencegahan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sama seperti kebiasaan <em>Safety Moment</em> di awal rapat, sisipkan <em>Reliability Moment</em> singkat (1 slide foto as-found + 1 akar masalah + 1 tindakan baru) di rapat mingguan atau pergantian shift agar kesadaran keandalan selalu segar [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reliability moment: sesi berbagi pelajaran teknis singkat di awal rapat rutin operasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format 1 slide: Judul Kasus → Foto Kerusakan → Akar Masalah Inti → Apa yang Berubah Sekarang (PM/Cek Baru) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membagikan 1 slide foto perbandingan poros patah akibat fillet tajam vs poros baru ber-radius besar jauh lebih membekas di ingatan tim mekanik daripada membaca email memo panjang 3 halaman [S1]. Latihan: susun satu topik Reliability Moment 5 menit dari pengalaman gangguan terakhir di unit kerja Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Komunikasi internal praktis pembelajaran organisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung adopsi berkelanjutan prosedur baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengadakan sosialisasi hasil RCA lewat email massal panjang tanpa pernah dibahas singkat secara visual bersama tim lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Menutup Celah Pelatihan: Mengubah Temuan Berulang Menjadi Kurikulum Praktis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tren akar masalah keterampilan di CMMS langsung ke pelatihan teknisi tepat sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kapan akar masalah berulang menuntut pelatihan praktik langsung (<em>hands-on</em>) dibanding sekadar menerbitkan memo tertulis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bila data RCA CMMS menunjukkan tiga kali kegagalan berulang akibat kesalahan torsi baut atau penyelarasan dingin, memo peringatan saja tidak akan menyelesaikan masalah [S1]. Rancang pelatihan praktik singkat 2 jam di bengkel memakai kunci torsi/alat laser nyata disertai uji kemampuan sederhana [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Targeted hands-on training: pelatihan keterampilan fisik terarah yang langsung menjawab kesenjangan bukti dari data kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur tepat sasaran: Tren Cause di CMMS → Cek apakah alat/prosedur sudah baik → Jika kurang keterampilan, gelar sesi praktik 2 jam → Verifikasi penurunan angka kejadian dalam 6 bulan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelatihan praktik pemasangan bantalan pemanas induksi selama setengah hari di bengkel langsung menurunkan kasus kerusakan dini pasca-overhaul secara nyata di musim berikutnya [S1]. Latihan: mengapa uji praktik langsung lebih baik daripada sekadar menandatangani daftar hadir seminar?</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi data keandalan ke pengembangan kompetensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar pembaca ke Bab 10 (Metrik Keandalan dan MTBF).</p>
  <h4>Kesalahan umum</h4>
  <p>Mewajibkan seluruh teknisi mengikuti pelatihan umum berulang tanpa merujuk pada data penyebab kegagalan aktual di CMMS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Metrik Keandalan dan MTBF sebagai Indikator Hasil</h2></summary>
<p><strong>Catatan:</strong> Menguraikan cara menghitung dan menafsirkan MTBF, MTTR, ketersediaan, repeat failure, dan kepatuhan tindakan RCA secara jujur.</p>
  <details>
  <summary><h3>A. Menghitung dan Menafsirkan MTBF dengan Benar</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan perhitungan Mean Time Between Failures dari data CMMS dan jebakan membandingkan aset berbeda konteks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MTBF dan laju kegagalan ($\lambda$) dari log jam operasi dan jumlah kegagalan fungsional CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p><strong>MTBF</strong> (Mean Time Between Failures) dihitung dengan membagi total waktu operasi aktual (<em>uptime</em>) terhadap jumlah kegagalan fungsional [S1]. Kenaikan tren MTBF pada aset kritis menunjukkan bahwa rantai integrasi FMEA–RCA–CMMS benar-benar menekan akar masalah, bukan sekadar mempercepat perbaikan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MTBF: rata-rata waktu operasi antar-kegagalan (jam/hari); $\lambda = 1 / \text{MTBF}$: laju kegagalan rata-rata (kegagalan per jam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{MTBF} = \frac{\text{Total Jam Operasi (Uptime)}}{\text{Jumlah Kegagalan Fungsional}}$ dengan syarat $\text{Jumlah Kegagalan Fungsional} \ge 1$; bila nol kegagalan selama periode pengamatan, nyatakan sebagai waktu bebas-gagal tersensor kanan (misal $&gt; 8.000$ jam) dan jangan membagi dengan nol [S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pompa kritis beroperasi 7.200 jam dalam satu tahun dengan 3 kali gagal fungsional sebelum integrasi ($\text{MTBF} = 7.200 / 3 = 2.400\text{ jam}$). Tahun berikutnya pasca-perbaikan akar masalah, pompa berjalan 8.000 jam dengan 1 kali gagal ($\text{MTBF} = 8.000\text{ jam}$, naik lebih dari 3× lipat!) [S1]. Latihan: hitung MTBF jika 4 kipas sejenis berjalan total 24.000 jam dengan 6 kegagalan (hasil 4.000 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sebagai indikator tren makro; analisis Weibull rinci untuk data tersensor dibahas terpisah pada rekayasa keandalan statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengukur secara kuantitatif hasil integrasi dari Bab 4–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung MTBF dengan memasukkan seluruh jam henti perbaikan terencana (scheduled overhaul) sebagai 'jam gagal'.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan MTBF (Keandalan) vs MTTR (Kecepatan Perbaikan) vs Availability</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa perbaikan MTTR saja tidak pernah menyelesaikan kegagalan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Inherent Availability</em> sederhana dari MTBF dan MTTR serta memilih fokus peningkatan tepat [S1].</p>
  <h4>Poin bahasan</h4>
  <p><strong>MTTR</strong> (Mean Time To Repair) mengukur rata-rata waktu memulihkan mesin setelah rusak (kecepatan bengkel &amp; ketersediaan suku cadang), sedangkan <strong>MTBF</strong> mengukur seberapa jarang mesin rusak [S1]. Keduanya bertemu di metrik <strong>Availability</strong> ($A_i$) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MTTR: rata-rata waktu perbaikan per kejadian gagal (jam); Inherent Availability ($A_i$): peluang aset siap beroperasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$A_i = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} \times 100\%$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu motor kritis memiliki $\text{MTBF} = 990\text{ jam}$ dan $\text{MTTR} = 10\text{ jam}$, maka ketersediaannya $A_i = 990 / (990 + 10) = 99,0\%$. Bila MTBF naik ke $1.980\text{ jam}$ berkat integrasi FMEA–CMMS, ketersediaan naik ke $99,5\%$ (memangkas setengah waktu henti!) [S1]. Latihan: hitung $A_i$ jika $\text{MTBF} = 480\text{ jam}$ dan $\text{MTTR} = 20\text{ jam}$ (hasil 96,0%).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus sederhana tanpa waktu tunggu administratif/logistik eksternal (MTBF + MTTR murni).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kinerja planner (yang menekan MTTR lewat kitting) dan reliability engineer (yang menaikkan MTBF lewat RCA).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tim perawatan yang selalu cepat memadamkan kebakaran (MTTR rendah) sudah membuktikan pabriknya andal.</p>
  </details>
  <details>
  <summary><h3>C. Leading vs Lagging Indicators pada Rantai Tindakan</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan indikator hasil masa lalu (lagging) dengan indikator pencegahan masa kini (leading).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan enam KPI perawatan ke dalam kategori <em>Leading Indicator</em> atau <em>Lagging Indicator</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>MTBF, biaya perbaikan darurat, dan jumlah downtime adalah <strong>lagging indicators</strong> — mereka baru terlihat setelah masalah terjadi [S1]. Untuk mengendalikan arah ke depan, pantau <strong>leading indicators</strong> seperti kepatuhan jadwal PM/PdM tepat waktu (<em>PM compliance</em>), persentase tindakan RCA selesai tepat waktu, dan persentase work order terencana (<em>planned work</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Leading indicator: metrik pengendali aktivitas pencegahan; Lagging indicator: metrik hasil akhir keandalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan dashboard seimbang: tampilkan minimal 3 leading indicators (misal PM Compliance, PdM Route Completion, % RCA Actions On-Time) berdampingan dengan 2–3 lagging indicators (MTBF, Repeat Failures, Unplanned Downtime) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kepatuhan jadwal rute vibrasi PdM turun drastis dari 95% ke 55% bulan ini, manajer sudah dapat menduga bahwa angka downtime tak terencana (lagging) berisiko melonjak 3–6 bulan mendatang [S1]. Latihan: kelompokkan 'persentase kitting suku cadang H-1 sebelum jadwal' (leading) dan 'biaya lembur darurat bulanan' (lagging).</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan dashboard keandalan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bahan rapat tinjauan kuartalan Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan metrik lagging di rapat bulanan sehingga manajemen selalu terlambat mengambil tindakan.</p>
  </details>
  <details>
  <summary><h3>D. Melacak 'Repeat Failures' dan Waktu Tutup Tindakan RCA</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dua indikator tajam untuk menguji apakah siklus belajar RCA–CMMS benar-benar efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio <em>Repeat Failure</em> dan tingkat penutupan tepat waktu tindakan korektif RCA [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Indikator paling jujur bagi efektivitas integrasi RCA–CMMS adalah <strong>jumlah kegagalan berulang</strong> (<em>repeat failure</em> — mode sama pada aset sama dalam &lt; 12 bulan) [S1]. Semakin tinggi persentase tindakan RCA yang <em>Verified Effective</em>, semakin cepat angka repeat failure turun mendekati nol [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>On-time action closure (%): jumlah tindakan RCA yang tuntas sebelum tenggat dibagi total tindakan jatuh tempo.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target bertahap sehat: tutup tindakan RCA P1/P2 tepat waktu $\ge 90\%$ dan turunkan kejadian repeat failure kuartalan secara konsisten [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila dalam satu tahun tercatat 20 gangguan pada lini konveyor namun 9 di antaranya adalah mode yang sama persis berulang 3 kali, maka pabrik kehilangan hampir separuh waktu perbaikannya karena akar masalah belum benar-benar ditutup [S1]. Latihan: sebutkan mengapa satu kegagalan berulang P1 harus otomatis memicu eskalasi ke manajemen puncak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran kinerja penutupan RCA.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan konsep penutupan ganda Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan 'tingkat penutupan tiket 100%' saat 40% tiket tersebut kembali muncul lagi beberapa bulan kemudian.</p>
  </details>
  <details>
  <summary><h3>E. Jebakan Manipulasi KPI (Goodhart's Law) dan Validasi Data</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebiasaan mempercantik angka laporan CMMS dengan mengorbankan kebenaran lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua contoh penyimpangan pelaporan KPI perawatan (menggabung tiket atau menunda penutupan) serta cara mencegahnya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bila KPI dipakai untuk menghukum alih-alih memperbaiki sistem (<em>Goodhart's Law</em>), data CMMS akan cepat rusak: teknisi menghapus label 'emergency' agar KPI reaktif tampak kecil, atau PM ditandai 'selesai' di layar meski hanya diperiksa sekilas [S6]. Audit sampel acak lapangan menjaga kejujuran data [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Data hygiene: ketepatan, kelengkapan, dan kejujuran data yang dimasukkan ke CMMS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua kontrol sederhana: (1) audit fisik acak 5–10% work order PM selesai tiap bulan, (2) pisahkan penilaian kinerja individu dari angka kejujuran pelaporan kegagalan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika manajemen menyalahkan supervisor setiap kali muncul angka kegagalan di CMMS, tim mulai mencatat perbaikan darurat sebagai 'pekerjaan peningkatan' — membuat MTBF tampak tinggi palsu padahal pabrik sering berhenti [S1]. Latihan: sebutkan satu tanda bahwa angka kepatuhan PM 100% di sebuah pabrik perlu diaudit ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola integritas data KPI.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan membuka Bab 11 (Peran Reliability Engineer vs Planner).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap angka dashboard CMMS selalu 100% benar tanpa pernah melakukan verifikasi acak di lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Peran Reliability Engineer vs Maintenance Planner</h2></summary>
<p><strong>Catatan:</strong> Menguraikan pemisahan tegas tanggung jawab, batas wewenang, dan titik kolaborasi harian antara Reliability Engineer, Planner, dan Supervisor.</p>
  <details>
  <summary><h3>A. Mengapa Peran Reliability Engineer dan Planner Wajib Dipisahkan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konflik fokus waktu bila satu orang dipaksa merencanakan kerja harian sekaligus mencegah kegagalan jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fokus waktu (<em>time horizon</em>) dan ukuran sukses utama antara <em>Reliability Engineer</em> dan <em>Maintenance Planner</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Planner</strong> fokus pada <strong>efisiensi eksekusi jangka pendek</strong> (menyiapkan kerja minggu depan: lingkup, alat, suku cadang, estimasi jam kerja, kitting) [S1, S6]. <strong>Reliability Engineer</strong> fokus pada <strong>penghapusan sumber masalah jangka menengah–panjang</strong> (menganalisis FMEA, memimpin RCA, membaca tren Bad Actors, merancang perubahan desain, memverifikasi MTBF) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reliability Engineer (RE): peran strategis fokus <em>'pekerjaan apa yang paling tepat mencegah gagal?'</em>; Maintenance Planner: peran taktis fokus <em>'bagaimana pekerjaan tersebut dieksekusi mulus?'</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembeda cepat: RE menjawab <strong>APA &amp; MENGAPA</strong> (aset kritis, mode gagal, strategi RCM, RCA); Planner menjawab <strong>BAGAIMANA &amp; KAPAN SIAP</strong> (langkah kerja, suku cadang, alat, izin, jadwal) [S1, S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat satu orang merangkap kedua peran sekaligus, pekerjaan darurat 'menyiapkan suku cadang besok pagi' selalu mengalahkan tugas 'memimpin RCA minggu ini' — sehingga pabrik terjebak dalam lingkaran pemadaman kebakaran selamanya [S1]. Latihan: sebutkan satu risiko utama jika Planner terus disuruh menggantikan tugas harian RE.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagian peran organisasi perawatan; struktur manajemen SDM pabrik disesuaikan skala perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan siapa yang menggerakkan setiap gerbang pada Bab 3–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh tugas analisis FMEA, RCA, kitting gudang, dan penjadwalan harian pada satu jabatan tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Matriks RACI pada Rantai FMEA → RCM → RCA → CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan secara eksplisit siapa Responsible, Accountable, Consulted, dan Informed pada setiap tahap kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan peran <em>RE, Planner, Supervisor, dan Operator</em> ke dalam matriks RACI lima aktivitas inti integrasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa batas RACI, rekomendasi RCA kerap jatuh di antara dua kursi ('saya kira Planner yang buat PM baru', 'saya kira RE yang pesan suku cadang'). Matriks RACI mengunci akuntabilitas tunggal di setiap langkah [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RACI: Responsible (pelaksana), Accountable (penanggung jawab akhir tunggal), Consulted (dimintai masukan), Informed (diberi kabar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh inti: Susun FMEA/RCM → RE (R/A), Planner/Ops (C); Buat Job Plan &amp; Kitting CMMS → Planner (R), RE (C); Eksekusi Lapangan → Supervisor/Teknisi (R); Verifikasi Efektivitas RCA → RE (R/A) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat satu pompa mengalami kegagalan berulang, kejelasan RACI memastikan RE segera memimpin RCA sementara Planner langsung menyiapkan work order perbaikan fisik di lini paralel tanpa saling menunggu [S1]. Latihan: siapa yang sebaiknya menjadi pihak <em>Consulted</em> wajib saat RE menyusun ulang frekuensi inspeksi harian (Operator &amp; Supervisor lapangan)?</p>
  <h4>Batas Cakupan</h4>
  <p>Kerangka kerja kolaborasi tim lintas fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh prosedur Bab 4–8 ke aktor nyata organisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan dua atau lebih jabatan sekaligus sebagai <em>Accountable</em> (A) pada satu aktivitas yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Titik Serah Terima Harian: Antara Analisis (RE) dan Perencanaan (Planner)</h3></summary>
  <p><strong>Catatan:</strong> Merinci format masukan bersih agar Planner dapat langsung mengemas tugas RE menjadi jadwal CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua pertemuan sinkronisasi singkat (mingguan &amp; bulanan) yang menjaga RE dan Planner tetap selaras [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kolaborasi RE dan Planner tidak butuh rapat panjang. Cukup sediakan: (1) <strong>Screening backlog mingguan</strong> (30–45 menit: memeriksa prioritas tiket baru &amp; tindakan RCA jatuh tempo), serta (2) <strong>Review keandalan bulanan</strong> (60 menit: membahas Top 5 Bad Actors, temuan PdM, dan usulan perubahan PM Master) [S1, S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Weekly scheduling meeting: penyusunan komitmen jadwal kerja minggu depan bersama Operasi dan Supervisor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan serah terima RE → Planner: RE mengirim kebutuhan <em>apa yang harus dilakukan &amp; mengapa (ID FMEA/RCA)</em> → Planner mengonversinya menjadi <em>Job Plan siap eksekusi dengan suku cadang lengkap</em> [S1, S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika RE langsung menyerahkan spesifikasi lengkap (misal nomor katalog bantalan `22220 E/C3 W33` dan syarat uji celah) saat mengajukan tiket RCA, Planner dapat menyelesaikan proses kitting dalam hitungan jam tanpa bolak-balik bertanya [S1]. Latihan: sebutkan satu kerugian waktu bila RE hanya menulis 'ganti bantalan fan sesuai standar'.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik komunikasi operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah gesekan antar-departemen pada pabrik industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan RE langsung memerintahkan teknisi di lapangan tanpa melewati jadwal resmi Planner dan Supervisor.</p>
  </details>
  <details>
  <summary><h3>D. Peran Vital Operator Produksi dan Supervisor Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengingat bahwa pemantauan lini terdepan dan keberhasilan implementasi PM bergantung penuh pada keterlibatan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua kontribusi tak tergantikan dari Operator produksi dalam rantai FMEA–RCA–CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Operator berada di dekat mesin 24 jam sehari sehingga merekalah saksi pertama perubahan bunyi, bau, kebocoran kecil, atau lonjakan suhu [S1]. Dalam rapat FMEA/RCA, Operator memberi konteks nyata kondisi operasi yang jarang tertulis di manual OEM — serta menjadi kunci persetujuan jadwal stop mesin saat eksekusi PM [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Autonomous care / Basic care: inspeksi indrawi sederhana (lihat, dengar, raba aman, cium) oleh operator untuk menangkap gejala awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga kontribusi Operator: (1) input konteks operasi aktual di FMEA/RCA, (2) pelaporan dini gejala kecil sebelum rusak parah, (3) pelepasan aset tepat waktu sesuai jadwal Planner [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melibatkan operator senior dalam rapat FMEA pompa transfer segera mengungkap bahwa pompa sering dibiarkan berjalan <em>dead-head</em> (katup tutup) saat pergantian tangki — fakta lapangan yang tak pernah terdeteksi hanya dari catatan perbaikan bengkel [S1]. Latihan: mengapa jadwal PM bulanan selalu gagal bila departemen Operasi tidak pernah dilibatkan saat menyusun jadwal mingguan?</p>
  <h4>Batas Cakupan</h4>
  <p>Keterlibatan lintas fungsi operasi–perawatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai organisasi pendukung integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan seluruh proyek FMEA dan RCM secara eksklusif oleh staf perawatan di ruang tertutup tanpa menghadirkan satu pun perwakilan Operasi.</p>
  </details>
  <details>
  <summary><h3>E. Menangani Organisasi Skala Kecil (Tanpa Jabatan RE Terpisah)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan realistis bagi pabrik kecil–menengah yang belum memiliki tim reliability engineer penuh waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang mekanisme <em>time-boxing</em> sederhana agar peran RE tetap berjalan meski dirangkap di pabrik kecil [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika perusahaan belum memiliki posisi RE khusus, lindungi <strong>alokasi waktu tetap</strong> (misal 20–25% waktu engineer pabrik atau setiap Kamis pagi khusus bebas urusan rutin) untuk menganalisis Top 3 Bad Actors, meninjau RCA, dan memperbarui jadwal PM di CMMS [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Time-boxing: pemisahan blok waktu kalender yang dilindungi agar tugas pencegahan tidak tergerus urusan darurat harian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi minimal pabrik kecil: fokus hanya pada Top 5 aset paling kritis → pakai templat FMEA/RCA 1 halaman → adakan review bulanan 45 menit bersama kepala produksi &amp; mekanik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik pengolahan makanan skala menengah dengan 1 engineer dan 1 planner berhasil menurunkan downtime pengemas 35% hanya dengan melindungi 4 jam setiap Kamis pagi untuk meninjau kegagalan berulang di CMMS [S1]. Latihan: sebutkan satu cara mencegah blok waktu analisis tersebut terus diganggu urusan darurat kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Adaptasi praktis untuk UKM/pabrik menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan membuka Bab 12 (Peta Jalan Implementasi 90–360 Hari).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda seluruh upaya integrasi FMEA–RCA–CMMS dengan alasan 'kami terlalu kecil untuk punya Reliability Engineer'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Peta Jalan Implementasi Bertahap (90–360 Hari)</h2></summary>
<p><strong>Catatan:</strong> Menyajikan panduan eksekusi praktis dari nol hingga integrasi berjalan stabil tanpa membuat tim perawatan kewalahan.</p>
  <details>
  <summary><h3>A. Fase 1 (Hari 1–90): Fondasi Data, Criticality, dan Quick Wins</h3></summary>
  <p><strong>Catatan:</strong> Memulai dari langkah kecil berdampak cepat untuk membangun kepercayaan manajemen dan tim lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun empat capaian konkret Fase 1 (90 hari pertama) tanpa langsung membanjiri tim dengan proyek FMEA seluruh pabrik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fokus 90 hari pertama: (1) bersihkan hirarki aset dan tetapkan Top 10–20% Aset Kritis Kelas A, (2) aktifkan 3-level kode kegagalan baku (<em>drop-down</em>) di CMMS, (3) terapkan gerbang verifikasi penutupan tiket RCA sederhana, dan (4) pilih 1 lini produksi sebagai proyek percontohan (<em>pilot</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Quick win: perbaikan awal berbiaya rendah dan berkecepatan tinggi yang membuktikan manfaat nyata bagi manajemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target Fase 1: 100% aset Kelas A teridentifikasi + kode gagal aktif di CMMS + 1 kasus RCA pilot tertutup hingga masuk CMMS [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menyelesaikan satu area pilot pompa kritis selama 90 hari pertama hingga KPI membaik nyata, dukungan manajemen untuk perluasan ke seluruh pabrik mengalir jauh lebih mudah [S1]. Latihan: sebutkan alasan mengapa langsung mencoba menyusun FMEA untuk 1.000 aset sekaligus di bulan pertama hampir selalu gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan bertahap implementasi proyek keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan fondasi data Bab 2 dan tata kelola Bab 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli perangkat lunak keandalan mahal sebelum merapikan hirarki aset dan kode kegagalan dasar di CMMS.</p>
  </details>
  <details>
  <summary><h3>B. Fase 2 (Hari 91–180): FMEA Pilot ke RCM dan Peluncuran Paket PM Baru</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan jembatan FMEA → RCM → CMMS secara penuh pada area percontohan dan merasionalisasi PM lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci urutan empat langkah Fase 2 pada area pilot yang dipilih [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Di kuartal kedua: (1) susun FMEA ringkas untuk 5–10 aset Kelas A di area pilot, (2) lakukan hand-off gate ke evaluasi konsekuensi &amp; tugas RCM, (3) rasionalisasi PM lama (buang tugas duplikat/tak relevan), dan (4) luncurkan <em>Job Plan</em> baru lengkap dengan batas ukur dan kitting suku cadang di CMMS [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PM load balancing: pemerataan beban jam kerja PM mingguan agar teknisi mampu mencapai kepatuhan &gt; 90%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi akhir Fase 2: bandingkan jumlah jam PM lama vs baru, kepatuhan rute PdM pilot, dan umpan balik kejelasan Job Plan dari teknisi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Merasionalisasi PM lama bersamaan dengan mengaktifkan PdM baru sering kali menjaga total jam kerja teknisi tetap sama namun menggeser fokus ke risiko yang benar-benar penting [S1]. Latihan: siapa yang wajib diundang saat menguji coba draft Job Plan baru di area pilot?</p>
  <h4>Batas Cakupan</h4>
  <p>Pelaksanaan fase tengah implementasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3–5 secara nyata pada satu lini produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan tahap rasionalisasi PM lama sehingga beban kerja minggu teknisi langsung melonjak.</p>
  </details>
  <details>
  <summary><h3>C. Fase 3 (Hari 181–360): Umpan Balik Tertutup, Read-Across, dan Perluasan</h3></summary>
  <p><strong>Catatan:</strong> Mengaktifkan siklus perbaikan kontinu berbasis data nyata CMMS dan memperluas praktik ke area lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua indikator kedewasaan sistem yang menandakan pabrik siap memperluas integrasi ke seluruh unit [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada semester kedua, mulai lakukan analisis Pareto Bad Actors berbasis 6 bulan data bersih CMMS, kalibrasi ulang skor Occurrence di tabel FMEA pilot, jalankan verifikasi efektivitas 6 bulan pada tindakan RCA awal, dan terapkan <em>read-across</em> ke lini produksi berikutnya [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Maturity gate: syarat kesiapan sebelum skala proyek digandakan ke seluruh area pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kesiapan perluasan: (1) kepatuhan input kode gagal teknisi &gt; 85–90%, (2) penutupan tiket RCA tepat waktu &gt; 80%, (3) ada minimal 1 bukti tren perbaikan MTBF/downtime di area pilot [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perluasan bertahap per unit produksi berdasarkan kesiapan data mencegah penyebaran kebiasaan pelaporan buruk ke seluruh pabrik [S1]. Latihan: mengapa minimal 6 bulan data histori bersih sangat penting sebelum merekalibrasi skor Occurrence FMEA?</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi penskalaan program keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus penuh menuju budaya belajar organisasi Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap proyek selesai setelah hari ke-180 saat seluruh Job Plan baru selesai diunggah ke CMMS.</p>
  </details>
  <details>
  <summary><h3>D. Risiko Gagal Implementasi dan Strategi Mitigasinya</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi lima hambatan manusia dan sistem paling umum saat menyatukan FMEA, RCA, dan CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan setiap hambatan implementasi umum dengan satu langkah mitigasi praktis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Lima penyebab umum kegagalan proyek integrasi: (1) dukungan manajemen kendur di tengah jalan, (2) kode gagal CMMS terlalu rumit, (3) peran RE dan Planner tercampur, (4) tidak ada waktu terlindungi untuk tinjauan kuartalan, dan (5) budaya menyalahkan saat RCA [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Change resistance: keengganan alami tim lapangan menerima sistem baru bila manfaat praktisnya belum terlihat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan mitigasi ringkas: sederhanakan input teknisi → tunjukkan quick win nyata → lindungi jadwal rapat singkat → beri pengakuan terbuka atas laporan jujur [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika teknisi melihat bahwa catatan 'getaran naik' yang mereka ketik di CMMS benar-benar ditindaklanjuti menjadi perbaikan pipa minggu depan (bukan diabaikan), antusiasme pengisian data langsung melesat [S1]. Latihan: pilih satu hambatan terbesar di organisasi Anda dan tuliskan satu mitigasi konkret.</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen perubahan terapan pada sistem perawatan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman peran Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keberhasilan integrasi ditentukan 90% oleh kecanggihan fitur aplikasi CMMS.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Kesiapan Audit Integrasi Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat evaluasi diri singkat untuk memeriksa apakah rantai tindakan pabrik masih hidup dan sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kesehatan sistem integrasi FMEA–RCA–CMMS memakai delapan pertanyaan audit cepat (Skor Ya/Tidak) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Audit mandiri tahunan memeriksa delapan titik: (1) ID aset seragam, (2) kode gagal aktif dipakai, (3) aset Kelas A punya FMEA hidup, (4) keputusan RCM terhubung ke Job Plan CMMS, (5) tindakan RCA terpecah atomik dan ber-PIC, (6) ada status <em>Verified Effective</em>, (7) Pareto Bad Actors dikaji kuartalan, dan (8) peran RE vs Planner jelas [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Health check audit: tinjauan cepat tahunan untuk mencegah kemunduran sistem (<em>backsliding</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tindak lanjut skor: bila skor 7–8 → pertahankan &amp; perluas; bila 5–6 → rapikan celah utama di kuartal depan; bila &lt; 5 → perbaiki ulang fondasi data &amp; tata kelola [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik yang rutin menjalankan audit mandiri 30 menit setiap akhir tahun mampu menjaga momentum integrasi bertahan bertahun-tahun meski pimpinan proyek berganti [S1]. Latihan: nilai secara jujur kondisi saat ini di tempat kerja Anda memakai 8 butir di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Alat audit diri internal tingkat integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke integrasi khusus PdM dan K3 (Bab 13–14) sebelum simulasi terpadu dan templat praktis (Bab 15–17).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sistem perawatan berjalan otomatis tanpa pernah diaudit apakah tautan datanya masih tersambung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Integrasi dengan Predictive Maintenance (PdM) dan Data Sensor</h2></summary>
<p><strong>Catatan:</strong> Membahas cara menyambungkan keluaran pemantauan kondisi (vibrasi, termografi, analisis oli) sebagai pemicu otomatis work order di CMMS.</p>
  <details>
  <summary><h3>A. Alur Dari Alarm Sensor / PdM ke Tiket CMMS Terencana</h3></summary>
  <p><strong>Catatan:</strong> Mengubah temuan inspeksi prediktif menjadi jadwal perbaikan terkendali sebelum terjadi kerusakan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 4 langkah alur kerja otomatis dari terdeteksinya anomali PdM hingga penjadwalan perbaikan di CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ketika teknisi PdM atau sensor online mendeteksi lonjakan puncak vibrasi BPFO atau kadar air oli tinggi, temuan tersebut wajib langsung melahirkan <strong>Notification/Request Work Order</strong> di CMMS lengkap dengan tingkat keparahan dan perkiraan sisa waktu aman (<em>remaining time to failure</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Condition-based trigger: pemicu pembuatan tiket perawatan berdasarkan hasil pengukuran aktual kondisi mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur 4 tahap: Deteksi Anomali PdM (Alert/Alarm) → Buat Tiket CMMS Bertaut ID Mode FMEA → Verifikasi &amp; Kitting oleh Planner → Eksekusi pada Window Stop Terencana [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih mengirim laporan Excel tebal via email yang mudah terlewat, mengonversi langsung setiap status 'Kuning/Merah' vibrasi menjadi tiket CMMS berprioritas memastikan Planner tidak pernah melewatkan bantalan yang mulai rusak [S1]. Latihan: sebutkan satu risiko bila laporan analisis oli bulanan hanya disimpan di kotak masuk email.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi alur kerja PdM–CMMS; teori pengolahan sinyal getaran berada di rumpun Vibrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat eksekusi strategi <em>on-condition</em> hasil RCM (Bab 4.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan ribuan grafik sensor IoT/PdM tanpa satu pun prosedur konversi otomatis ke tiket kerja CMMS.</p>
  </details>
  <details>
  <summary><h3>B. Mencegah 'Alarm Fatigue': Menyetel Batas Berdasar Konteks FMEA</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi membanjirnya alarm palsu yang membuat tim kehilangan kepekaan terhadap bahaya nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua cara sederhana mengurangi alarm palsu dari sistem pemantauan kondisi online [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Alarm sensor yang terlalu sensitif atau tidak disesuaikan dengan mode operasi (misal saat start-up/idle) menghasilkan ratusan peringatan palsu (<em>alarm fatigue</em>) [S1]. Hubungkan batas alarm hanya dengan mode kegagalan kritis FMEA dan gunakan aturan tunda waktu/rata-rata (<em>persistence filter</em>) sebelum tiket CMMS otomatis dibuat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alarm fatigue: penurunan kewaspadaan akibat terlalu banyak peringatan palsu atau tak relevan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penyaringan: abaikan lonjakan sesaat saat transisi start-up → picu tiket otomatis hanya bila nilai melampaui batas Alarm selama periode tahan tertentu (misal &gt; 10 menit stabil) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan syarat konfirmasi silang sederhana (getaran naik saat beban stabil &gt; 70%) langsung memangkas hingga separuh tiket palsu pada kompresor proses [S1]. Latihan: mengapa ambang alarm sensor suhu untuk bantalan fan panas berbeda dari pompa air dingin?</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep penyetelan alarm operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kepercayaan Planner dan Supervisor pada tiket hasil PdM.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai batas alarm bawaan pabrik sensor secara seragam di seluruh mesin tanpa melihat kondisi operasi.</p>
  </details>
  <details>
  <summary><h3>C. Umpan Balik Hasil Pembongkaran Kembali ke Analis PdM</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keakuratan diagnosis analis getaran/oli terus membaik seiring waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa teknisi mekanik wajib melaporkan kondisi nyata (<em>as-found</em>) bantalan/oli kepada analis PdM [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Apabila analis vibrasi memprediksi 'kerusakan lintasan luar bantalan' dan membuat tiket CMMS, namun setelah dibongkar teknisi tidak pernah memberi kabar apakah tebakan itu benar atau meleset, keakuratan sistem PdM tidak akan pernah berkembang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Detection validation: pembandingan prediksi PdM dengan temuan fisik nyata saat komponen dibuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Umpan balik 3 opsi: True Positive (prediksi tepat) | False Positive (komponen ternyata sehat — cek batas alarm) | False Negative (rusak tanpa terdeteksi — evaluasi metode/interval) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Catatan balik singkat dari bengkel ('ditemukan spalling 15 mm di lintasan luar cincin — prediksi akurat!') menguatkan kepercayaan diri tim sekaligus memvalidasi efektivitas interval P–F di FMEA [S1]. Latihan: apa tindakan tepat bila ditemukan kejadian <em>False Negative</em> pada aset kritis?</p>
  <h4>Batas Cakupan</h4>
  <p>Loop verifikasi kualitas PdM.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data as-found Bab 7.C ke penyempurnaan kontrol deteksi FMEA (Bab 8.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan ruang kerja tim PdM dari tim mekanik tanpa pertukaran foto hasil pembongkaran.</p>
  </details>
  <details>
  <summary><h3>D. Peran IoT/IIoT Sederhana vs Inspeksi Rute Manusia</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan teknologi sensor online secara rasional hanya pada aset yang benar-benar membutuhkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan harus memilih sensor online kontinu vs rute pengukuran portabel bulanan berdasarkan kekritisan dan interval P–F [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sensor IIoT kontinu modern sangat bernilai bagi aset Kelas A ber-interval P–F sangat pendek atau berada di lokasi berbahaya/sulit dijangkau (misal fan panas di lantai tinggi atau motor di area gas) [S6]. Untuk aset ber-interval P–F panjang (bulanan) yang mudah diakses, rute inspeksi portabel tetap jauh lebih ekonomis [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IIoT (Industrial Internet of Things): pemantauan nirkabel otomatis parameter mesin secara kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pilih sederhana: Aset Kritis + P–F pendek / lokasi bahaya → sensor online; Aset Menengah + P–F panjang &amp; mudah dijangkau → rute portabel [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan sensor vibrasi nirkabel murah pada kipas atap pabrik yang sulit diakses menghemat biaya sewa perancah bulanan sekaligus menangkap getaran dini 24/7 [S1]. Latihan: sebutkan satu alasan mengapa tidak semua pompa kecil cadangan Kelas C perlu dipasangi sensor online mahal.</p>
  <h4>Batas Cakupan</h4>
  <p>Seleksi tingkat investasi teknologi pemantauan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan matriks kekritisan Bab 2.D dengan strategi CMMS.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli ratusan sensor nirkabel untuk aset non-kritis tanpa rencana bagaimana data tersebut masuk ke alur kerja CMMS.</p>
  </details>
  <details>
  <summary><h3>E. Menilai Kualitas Data CMMS Pasca-Integrasi PdM</h3></summary>
  <p><strong>Catatan:</strong> Memastikan riwayat temuan sensor ikut memperkaya statistik MTBF dan evaluasi efektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tiket perbaikan <em>terencana hasil deteksi PdM</em> dari tiket <em>kerusakan mendadak tak terencana</em> dalam pelaporan CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika temuan PdM yang diperbaiki dengan rapi di jadwal stop tetap dicatat sebagai 'kegagalan darurat', angka keandalan pabrik akan tampak buruk palsu — sebaliknya keberhasilan PdM justru gagal terlihat [S1]. Tandai jelas jenis tiket (`CM-PdM` vs `EM-Breakdown`) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Planned Corrective (CM-PdM): perbaikan terjadwal akibat tangkapan dini kondisi sebelum gagal fungsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pelaporan terpisah: hitung rasio perbaikan proaktif (`CM-PdM` / total korektif) untuk mengukur seberapa sukses PdM menggantikan perbaikan darurat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan rasio perbaikan terencana hasil PdM dari 20% menjadi 75% dalam setahun menunjukkan pabrik beralih sehat dari mode reaktif menuju prediktif [S1]. Latihan: mengapa perbaikan <em>CM-PdM</em> yang menghentikan mesin di jadwal terencana tetap layak dicatat mode kegagalannya untuk analisis FMEA?</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi jenis work order CMMS untuk pelaporan KPI bersih.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan akurasi MTBF Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan seluruh pekerjaan korektif ke dalam satu kode tunggal sehingga keberhasilan deteksi dini PdM tidak terlihat di laporan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Integrasi Keselamatan Kerja (K3) dan Perubahan Desain (MoC)</h2></summary>
<p><strong>Catatan:</strong> Menjamin bahwa setiap rantai tindakan FMEA–RCA–CMMS selalu melindungi keselamatan pekerja dan mengendalikan modifikasi teknis secara resmi.</p>
  <details>
  <summary><h3>A. Memasukkan Kontrol K3 dan LOTO ke Dalam Rantai FMEA–CMMS</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan kesadaran bahaya energi sejak tahap analisis risiko hingga instruksi kerja harian teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua titik wajib penyisipan aspek K3 pada alur integrasi (saat evaluasi konsekuensi RCM dan saat menyusun Job Plan CMMS) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Analisis kegagalan tidak boleh hanya bicara kerugian produksi. Pada tahap RCM, setiap mode berkonsekuensi K3/lingkungan wajib diprioritaskan di atas pertimbangan biaya semata [S1]; lalu di CMMS, setiap Job Plan terkait wajib mencantumkan syarat <strong>LOTO</strong>, APD khusus, dan izin kerja sebelum langkah teknis pertama dimulai [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Risk-to-Safety link: pengikatan eksplisit bahaya kegagalan teknis terhadap prosedur kerja aman di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist K3 CMMS: cek energi berbahaya (listrik, hidrolik, uap, gas, gravitasi) → cantumkan titik isolasi LOTO → tulis APD wajib di bagian atas Job Plan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus bocornya gas bertekanan dari seal kompresor proses akibat air flush mati menjadi pengingat nyata bahwa kegagalan pemeliharaan mekanis selalu membawa dampak langsung pada keselamatan pekerja [S4]. Latihan: sebutkan satu manfaat mencantumkan daftar izin kerja langsung di dalam templat CMMS sebelum hari eksekusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi dasar K3 dalam sistem perawatan; regulasi penuh SMK3/ISO 45001 berada pada Buku 62 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cabang K3 RCM (Bab 4.B) dengan Job Plan (Bab 5.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan peringatan K3 sebagai catatan kaki kecil di halaman terakhir instruksi kerja teknisi.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Tindakan RCA Wajib Masuk Jalur Management of Change (MoC)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah modifikasi mesin 'improvisasi bengkel' yang diam-diam menciptakan bahaya atau mode kegagalan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penggantian <em>like-for-like</em> (sama persis spesifikasi) dari modifikasi yang wajib melalui persetujuan MoC [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Mengganti bantalan `6312 C3` dengan merek setara ber-spesifikasi identik adalah <em>like-for-like</em> (tidak butuh MoC penuh). Namun mengganti material poros, mengubah jenis segel, atau mem-bypass sensor trip adalah <strong>perubahan desain</strong> yang wajib melalui kajian risiko MoC sebelum diterapkan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Like-for-like replacement: penggantian suku cadang dengan spesifikasi fungsi, dimensi, dan material persis sama; MoC: kajian formal lintas disiplin sebelum modifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat perlu MoC: apakah ini mengubah material, dimensi/kekuatan, titik setel pengaman, pelumas, atau kapasitas operasi? Jika Ya → wajib MoC [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pabrik kimia, mengganti bahan gasket dari PTFE ke karet biasa karena stok habis dapat menyebabkan kebocoran gas berbahaya dalam hitungan hari — itulah alasan MoC wajib menyaring setiap substitusi material kritis [S1]. Latihan: apakah memperbesar radius fillet poros head pulley dari 2 mm ke 8 mm perlu dicatat dalam MoC (Ya, wajib diperbarui di gambar kerja &amp; BOM)?</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip batas penggantian vs modifikasi resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan jalur MoC Bab 6.B dengan integritas data master Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan modifikasi darurat 'sementara' tanpa tenggat pembongkaran dan tanpa tinjauan risiko MoC.</p>
  </details>
  <details>
  <summary><h3>C. Menilai Efek Samping dari Perubahan Desain atau Interval PM</h3></summary>
  <p><strong>Catatan:</strong> Melatih tim untuk selalu memeriksa apakah satu solusi perbaikan justru menciptakan masalah baru di tempat lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan dua pertanyaan cek efek samping sebelum menyetujui rekomendasi redesign hasil RCA [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap perbaikan punya potensi konsekuensi tak terduga: menambah ketebalan pelat las pada impeler dapat merusak balancing; mengubah jenis gemuk dapat bereaksi buruk dengan sisa gemuk lama; memperpanjang interval PM terlalu jauh dapat menyembunyikan korosi dini [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Unintended consequence: mode kegagalan baru yang tidak sengaja lahir dari suatu tindakan korektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua pertanyaan wajib sebelum eksekusi redesign: (1) apakah perubahan ini menambah mode kegagalan baru di komponen tetangga? (2) apakah FMEA dan SOP operator perlu ikut diperbarui? [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambah daya motor listrik pompa agar tidak mudah trip ternyata membebani kopling dan poros di luar torsi desainnya — contoh klasik perlunya tinjauan FMEA mini sebelum perubahan disetujui [S1]. Latihan: sebutkan satu risiko efek samping saat mengganti bantalan terbuka dengan bantalan bertutup karet (sealed) pada area panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengendalian risiko modifikasi tingkat integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan perubahan permanen terhubung kembali ke FMEA hidup (Bab 8.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui rekomendasi redesign hanya dari satu sudut pandang mekanik tanpa berkonsultasi dengan listrik/proses/K3.</p>
  </details>
  <details>
  <summary><h3>D. Audit Sistemik: Mengintegrasikan Temuan K3 dan Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan rapat tinjauan keselamatan kerja dengan tinjauan keandalan peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keuntungan menggabungkan daftar temuan <em>near-miss</em> K3 terkait mesin ke dalam prioritas FMEA/RCM [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Banyak insiden keselamatan bermula dari kegagalan peralatan yang sebenarnya pernah dilaporkan sebagai kebocoran kecil atau getaran tak normal [S1]. Menyinkronkan catatan <em>near-miss</em> K3 dengan backlog keandalan memastikan masalah kecil berbahaya segera mendapat prioritas P1 di CMMS [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Process safety link: keterkaitan erat antara keandalan mekanis peralatan (<em>asset integrity</em>) dan pencegahan kecelakaan kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rapat gabungan bulanan: bagikan Top 5 temuan near-miss mekanis dari tim K3 → periksa apakah sudah punya tiket prioritas P1/P2 di CMMS → perbarui tingkat Severity FMEA bila relevan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan near-miss 'bau panas dari rumah bantalan motor konveyor' yang masuk ke CMMS memungkinkan penggantian dini sebelum percikan panas memicu kebakaran debu batubara [S1]. Latihan: sebutkan satu alasan mengapa pabrik yang andal secara mekanis hampir selalu memiliki statistik K3 yang jauh lebih baik.</p>
  <h4>Batas Cakupan</h4>
  <p>Persinggungan strategis keandalan–K3; detail SMK3 Indonesia ada di Buku 62.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 20 dengan rumpun K3 di cabang yang sama.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan insiden keandalan mesin dan near-miss K3 sebagai dua database terpisah yang tak pernah saling bicara.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Pengendalian Dokumen dan Versi FMEA/Job Plan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar teknisi di lapangan selalu memakai versi instruksi kerja dan tabel FMEA terbaru yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan penomoran versi sederhana dan penarikan dokumen cetak lama saat terjadi revisi pasca-RCA [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tidak ada gunanya merevisi Job Plan di CMMS jika teknisi masih menyimpan fotokopi panduan versi 2021 di lemari bengkel [S1]. Terapkan nomor versi + tanggal berlaku di header dokumen serta proses penarikan salinan cetak usang setiap kali revisi resmi terbit [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Document control: jaminan bahwa versi dokumen aktif terbaru adalah satu-satunya yang dipakai di tempat kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan sederhana: satu sumber kebenaran digital di CMMS → cetak hanya untuk satu work order aktif → hancurkan fotokopi usang di lemari bengkel [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pencantuman tanggal revisi dan ringkasan perubahan ('Rev 2 — tambah cek warna gel silika breather') memudahkan supervisor dan auditor langsung memverifikasi kepatuhan perubahan [S1]. Latihan: sebutkan risiko jika teknisi memakai panduan torsi baut lama dari berkas cetak pribadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol dokumen dasar sistem mutu keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka studi simulasi terpadu (Bab 15–17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan tiga versi berbeda spreadsheet FMEA ('Final', 'Final_v2', 'Final_Beneran') di folder bersama tanpa kode versi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Simulasi Terpadu 1 — Dari FMEA Pompa Kritis ke Jadwal CMMS</h2></summary>
<p><strong>Catatan:</strong> Latihan menyeluruh ujung-ke-ujung pada satu unit pompa proses tanpa cadangan: dari definisi fungsi hingga rancangan Job Plan dan KPI.</p>
  <details>
  <summary><h3>A. Konteks Operasi dan Data FMEA Awal Pompa Proses P-101</h3></summary>
  <p><strong>Catatan:</strong> Menyusun konteks operasi nyata sebuah pompa sentrifugal kritis tunggal untuk menjadi bahan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi fungsi utama, standar kinerja, dan tiga mode kegagalan kritis pompa P-101 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: Pompa P-101 memindahkan fluida proses bersuhu 90 °C pada kapasitas 120 m3/jam dan tekanan 6 bar tanpa pompa cadangan (Kelas A). Tiga mode kegagalan utama yang diangkat: (1) bocor mechanical seal akibat air flush mati, (2) spalling bantalan rol akibat kontaminasi, dan (3) misalignment kopling pasca-servis [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skenario terpadu: latihan nyata menyambungkan seluruh konsep Bab 1–14 pada satu aset tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek awal hand-off gate: ID Aset = `P-101`, Status = Kelas A, Efek berhenti = lini produksi stop 100% (kerugian tinggi), tiga mode terpisah per komponen spesifik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memisahkan 'bocor mechanical seal' dari 'spalling bantalan' memungkinkan tim memilih strategi pencegahan yang berbeda untuk tiap mode alih-alih satu paket overhaul buta [S1]. Latihan: tentukan apakah kegagalan 'sakelar aliran air flush macet' termasuk <em>hidden failure</em> (Ya, bila tak ada alarm di ruang kontrol).</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi konseptual integrasi; tidak membahas perhitungan hidraulika pompa.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji aplikasi langsung Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis pompa P-101 seolah memiliki cadangan duplex padahal aslinya unit tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Keputusan RCM dan Penetapan Interval P–F untuk Ketiga Mode</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan tiga baris FMEA pompa P-101 menjadi keputusan strategi perawatan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kategori konsekuensi RCM, jenis tugas proaktif, dan interval inspeksi untuk tiap mode kegagalan pompa P-101 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi konsekuensi menunjukkan ketiga mode berdampak Operasional berat (dan potensi K3 bila fluida panas tumpah): (1) Seal flush → cek tekanan harian + alarm aliran (failure-finding/PdM), (2) Bantalan → vibrasi BPFO bulanan + analisis oli kuartalan (interval P–F ~12 minggu → cek tiap 4 minggu aman), (3) Kopling → laser alignment pasca-servis + cek vibrasi $2\times$/IR bulanan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan RCM ringkas: Mode → Konsekuensi → Tugas Proaktif → Interval Aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi aturan $P\text{–}F/2$: bantalan ($P\text{–}F=12\text{ minggu}$, cek 4 minggu = $P\text{–}F/3$, lulus!); seal flush (alarm kontinu + cek visual harian, lulus!) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan logika RCM menjaga seluruh perhatian pada gejala dini yang murah diukur dibanding membongkar pompa setiap 6 bulan secara buta [S1]. Latihan: sebutkan tindakan default jika salah satu mode gagal terus menerus meski jadwal cek bulanan sudah dipatuhi (revisi desain/material).</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi keputusan strategi Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk paket kerja CMMS di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih jadwal ganti bantalan rutin setiap 6 bulan padahal mode kegagalannya acak akibat kontaminasi.</p>
  </details>
  <details>
  <summary><h3>C. Mengemas Tugas Menjadi Dua Job Plan Aktif di CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip <em>task packaging</em> agar tim lapangan tidak menerima tumpukan work order terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan tugas pompa P-101 menjadi 1 rute inspeksi jalan (harian/mingguan) dan 1 paket PdM bulanan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hasil konsolidasi: <strong>Job Plan 1 (`JP-P101-W` — Mingguan, Running, Operator/Mekanik, 10 menit):</strong> cek tekanan air flush (2–3 bar), cek level/kejernihan oli, cek bunyi &amp; bocor visual. <strong>Job Plan 2 (`JP-P101-M` — Bulanan, Running, Tim PdM, 20 menit):</strong> ukur spektrum vibrasi (1×, 2×, BPFO) dan scan IR bantalan/kopling [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengemasan bersih: 1 status mesin + 1 keahlian + 1 frekuensi = 1 Job Plan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur batas lulus/gagal: tekanan flush &lt; 2 bar → terbitkan WO korektif segera; vibrasi BPFO masuk zona kuning → jadwalkan pengadaan &amp; kitting bantalan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua paket ringkas ini menggantikan enam tugas terpisah tanpa kehilangan satu pun cakupan deteksi mode kegagalan kritis FMEA [S1]. Latihan: tambahkan satu syarat kode suku cadang BOM yang wajib tertera untuk mengantisipasi alarm bantalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi pengemasan CMMS Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Siap dihubungkan dengan alur RCA pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan langkah yang butuh pompa berhenti ke dalam rute mingguan mesin sedang berjalan.</p>
  </details>
  <details>
  <summary><h3>D. Alur Jika Terjadi Kegagalan: Memproses RCA Kembali ke CMMS</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan kejadian bocor seal mendadak dan cara mengalirkan perbaikannya kembali ke seluruh sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci 4 tiket/aksi turunan yang muncul bila investigasi RCA menemukan kavitasi/flush tersumbat sebagai akar masalah [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika 3 bulan kemudian seal P-101 tetap bocor dan RCA mengungkap saringan pipa flush tersumbat kerak, keluaran RCA langsung dipecah menjadi: (1) WO korektif bersihkan strainer &amp; ganti seal, (2) update `JP-P101-W` (tambah cek beda tekan strainer), (3) read-across ke pompa kembar P-102, dan (4) naikkan skor Occurrence sementara di FMEA hingga verifikasi 6 bulan lulus [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi penuh dua arah: kejadian lapangan langsung memperbarui prosedur PM dan tabel risiko.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penutupan: Eksekusi WO (Done) → Pantau tren tekanan flush &amp; kebocoran selama 6 bulan → Tutup RCA sebagai <em>Verified Effective</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan alur tersebut, satu insiden bocor seal tidak pernah berulang menjadi 'tradisi ganti seal tiap triwulan' [S1]. Latihan: sebutkan kode penanda silang agar keempat tiket tersebut mudah dilacak saat audit.</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi loop tertutup RCA–CMMS Bab 6–8.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup simulasi dengan rancangan KPI subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengganti seal yang rusak tanpa memasukkan pengecekan strainer ke dalam `JP-P101-W`.</p>
  </details>
  <details>
  <summary><h3>E. Dashboard KPI Sederhana untuk Mengawal Keberhasilan P-101</h3></summary>
  <p><strong>Catatan:</strong> Merancang panel metrik mini berisi leading dan lagging indicators guna membuktikan dampak integrasi pada P-101.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih empat indikator kunci yang memantau kesehatan berkelanjutan pompa P-101 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pantau dua leading indicators (<strong>kepatuhan `JP-P101-W/M` $\ge 95\%$</strong>, <strong>% tindakan RCA tepat waktu = 100%</strong>) dan dua lagging indicators (<strong>MTBF pompa P-101 naik</strong> dibanding baseline tahun lalu, <strong>repeat failure kebocoran seal = 0</strong> dalam 12 bulan) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mini-dashboard: pantauan terfokus untuk 1 aset kritis percontohan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format review bulanan: Baseline Sebelum Integrasi vs Nilai Bulan Ini vs Target [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kepatuhan rute mingguan tetap 98% dan tidak ada kebocoran seal selama 12 bulan berturut-turut, bukti sukses pilot P-101 siap dipresentasikan ke manajemen untuk perluasan ke seluruh unit [S1]. Latihan: hitung kenaikan MTBF jika sebelumnya gagal 4× dalam 8.000 jam lalu menjadi 1× dalam 8.000 jam (2.000 jam → 8.000 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Simulasi 1.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Simulasi 2 (Bab 16) yang menyoroti tata kelola lintas fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memantau belasan grafik rumit untuk satu pompa hingga tidak ada satu pun yang sempat ditinjau saat rapat bulanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Simulasi Terpadu 2 — Menuntaskan 'Bad Actor' Lini Produksi</h2></summary>
<p><strong>Catatan:</strong> Latihan mengurai tumpukan masalah pada satu unit mesin yang selalu menjadi penyumbang downtime terbesar pabrik.</p>
  <details>
  <summary><h3>A. Memilih Bad Actor Teratas dari Data Kotor CMMS</h3></summary>
  <p><strong>Catatan:</strong> Melatih langkah membersihkan dan mengelompokkan data mentah CMMS untuk menemukan prioritas sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel Pareto sederhana untuk menentukan satu unit mesin paling mendesak dibenahi dari log 12 bulan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: satu pabrik mencatat 180 gangguan dalam setahun di 15 mesin. Dengan mengelompokkan berdasarkan jam henti produksi (bukan sekadar jumlah klik laporan), ditemukan satu unit <strong>Conveyor/Crusher</strong> menyumbang 42% total jam henti pabrik meski jumlah kejadiannya hanya 12 kali [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Data cleansing: perapihan nama aset duplikat dan teks bebas sebelum membuat grafik Pareto.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan analisis: satukan ejaan ID aset → jumlahkan total jam downtime per aset → urutkan dari terbesar → fokus pada Top 1–3 saja terlebih dahulu [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggabungkan entri 'CNV-1', 'Conveyor Utama', dan 'Belt 01' ke satu ID baku sering kali mengubah urutan Bad Actor secara mengejutkan [S1]. Latihan: mengapa fokus pada 1 unit teratas sampai tuntas lebih baik daripada membagi waktu ke 15 unit sekaligus?</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi analisis Pareto Bab 8.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan target sesi tim lintas fungsi pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai perbaikan Bad Actor berdasarkan 'keluhan terakhir di rapat pagi' tanpa mengecek data 12 bulan CMMS.</p>
  </details>
  <details>
  <summary><h3>B. Rapat Lintas Fungsi: RE, Planner, Supervisor, dan Operator</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan pembagian peran nyata saat membedah Bad Actor agar rapat produktif dan cepat menghasilkan keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan rapat bedah Bad Actor 60 menit dengan pembagian peran RACI yang jelas [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Agenda 60 menit: (1) Planner menyajikan histori biaya, waktu henti, dan kelengkapan suku cadang (10 mnt); (2) Operator membagikan konteks beban puncak dan gejala awal (10 mnt); (3) RE memandu pemetaan mode gagal utama &amp; hipotesis akar masalah (25 mnt); (4) Tim menetapkan tindakan atomik, PIC, dan prioritas P1/P2/P3 (15 mnt) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross-functional alignment: penyatuan fakta bengkel, operasi, dan analisis teknik dalam satu meja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil wajib akhir rapat: daftar maksimal 3–5 tindakan kunci ber-PIC &amp; tenggat jelas — siap masuk gerbang backlog CMMS [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rapat singkat beragenda jelas menghasilkan keputusan lebih tajam dibanding rapat 3 jam penuh perdebatan saling menyalahkan antar-bagian [S1]. Latihan: siapa yang bertanggung jawab menjaga agar tindakan hasil rapat benar-benar mendapat jadwal dan suku cadang (Planner)?</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi tata kelola tim Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mengalir langsung ke eksekusi dan penjadwalan di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengadakan rapat bedah masalah tanpa membawa data histori aktual dari CMMS.</p>
  </details>
  <details>
  <summary><h3>C. Menyatukan Tindakan Korektif, Redesign, dan PM Baru dalam Satu Rencana</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sinergi tindakan cepat (P1), jadwal stop dekat (P2), dan perubahan jangka panjang (P3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga lapis jadwal eksekusi untuk menuntaskan satu Bad Actor tanpa melumpuhkan target produksi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada Bad Actor terpilih: tindakan <strong>P1</strong> (perbaiki segel bocor &amp; lepas bypass pengaman — minggu ini), <strong>P2</strong> (pasang desiccant breather, flush oli, dan jalankan Job Plan cek mingguan baru — stop terencana bulan ini), dan <strong>P3</strong> (redesign komponen aus via MoC — overhaul tahunan) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Layered action plan: pemecahan proyek pemulihan ke beberapa jendela waktu realistis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinergi RE–Planner: Planner mengamankan suku cadang untuk P1/P2 segera sambil mengunci jadwal pengadaan jangka panjang untuk P3 [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pendekatan bertahap ini langsung memangkas risiko bencana sejak minggu pertama sambil tetap menghormati keterbatasan waktu henti produksi [S1]. Latihan: sebutkan dampak jika tim menunggu 8 bulan sampai overhaul tahunan untuk menyelesaikan seluruh tindakan termasuk P1.</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi penjadwalan bertahap Bab 6–7.</p>
  <h4>Keterkaitan</h4>
  <p>Diukur keberhasilannya melalui verifikasi subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda tindakan murah berdampak besar hanya karena menunggu proyek redesign besar.</p>
  </details>
  <details>
  <summary><h3>D. Pelacakan Kemajuan dan Pembuktian Penurunan Downtime</h3></summary>
  <p><strong>Catatan:</strong> Memantau perubahan tren sebelum–sesudah selama dua kuartal untuk mengonfirmasi Bad Actor benar-benar keluar dari daftar merah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan satu halaman sebelum–sesudah (downtime, MTBF, biaya, status verifikasi) bagi manajemen [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan angka 6 bulan sebelum program vs 6 bulan sesudah tindakan P1/P2 selesai: tampilkan penurunan jam downtime, naiknya MTBF, serta status seluruh tindakan di CMMS [S1]. Setelah terbukti stabil, Bad Actor tersebut 'lulus' dan tim berpindah ke nomor urut #2 di grafik Pareto [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bad actor graduation: pengangkatan resmi aset keluar dari daftar prioritas kritis setelah KPI terbukti pulih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format laporan 1 halaman: Grafik Downtime Sebelum/Sesudah + Nilai MTBF + Daftar Tindakan Tertutup Efektif + Rekomendasi Bad Actor Berikutnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengeluarkan satu aset besar dari daftar Bad Actor dalam 6 bulan memberi bukti finansial konkret yang menjaga kepercayaan direksi pada seluruh program keandalan [S1]. Latihan: berapa bulan pemantauan minimum yang sehat sebelum menyimpulkan Bad Actor musiman (misal pompa hujan) benar-benar sembuh?</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi dampak program Bad Actor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Simulasi 2 dan membuka Bab 17 (Templat Operasional Ringkas).</p>
  <h4>Kesalahan umum</h4>
  <p>Berpindah ke proyek mesin baru sebelum perbaikan pada Bad Actor #1 selesai diverifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Umum dalam Program Eliminasi Bad Actor</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jebakan klasik yang membuat tim gagal menaklukkan mesin bermasalah kronis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari tiga jebakan utama: lingkup terlalu luas, ketiadaan bukti verifikasi, dan mengabaikan suara operator [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Program Bad Actor gagal ketika tim memilih terlalu banyak aset sekaligus (fokus terpecah), berhenti saat suku cadang baru terpasang tanpa verifikasi 6 bulan, atau lupa memeriksa kondisi operasi aktual di ruang kontrol [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Anti-pattern: pola kebiasaan gagal yang wajib dikenali dan dihindari lebih awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga pengingat cepat: sedikit tapi tuntas (Top 3) → libatkan operasi &amp; bengkel → wajib verifikasi data tren sebelum ditutup [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membatasi fokus aktif maksimal 3 Bad Actor secara serempak meningkatkan rasio keberhasilan penutupan efektif jauh lebih tinggi daripada membuka 20 kasus sekaligus [S1]. Latihan: sebutkan satu aset di fasilitas Anda yang paling layak menjadi target pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Peringatan praktis lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur keberhasilan tim dari jumlah rapat Bad Actor, bukan dari turunnya jam henti produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Templat Praktis, Standar Formulir, dan Integrasi Digital Ringkas</h2></summary>
<p><strong>Catatan:</strong> Menyediakan struktur templat siap adaptasi bagi organisasi yang ingin menerapkan rantai FMEA–RCA–CMMS mulai besok pagi.</p>
  <details>
  <summary><h3>A. Templat Jembatan FMEA-ke-RCM (Kolom Minimum Wajib)</h3></summary>
  <p><strong>Catatan:</strong> Merampingkan tabel raksasa puluhan kolom menjadi struktur padat yang tetap memenuhi standar SAE JA1011.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun 10 kolom inti minimum tabel terintegrasi FMEA–RCM agar langsung siap dikonsumsi CMMS [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Kolom minimum wajib: (1) ID Aset CMMS, (2) Fungsi, (3) Kegagalan Fungsional, (4) Failure Mode Spesifik, (5) Penyebab Fisik, (6) Efek/Konsekuensi + Tanda Hidden, (7) Skor S/O/D atau AP, (8) Strategi RCM (PdM/PM/FF/Redesign/RTF), (9) Interval P–F &amp; Frekuensi Tugas, dan (10) ID Job Plan CMMS tujuan [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Minimum viable template: format teramping yang menjaga keterlacakan penuh tanpa birokrasi kolom kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kolom terakhir: bila kolom (10) <em>ID Job Plan CMMS</em> masih kosong pada baris berisiko tinggi (High/Medium AP), rantai tindakan belum terhubung! [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan kolom ke-10 (ID Job Plan CMMS) langsung di samping tabel FMEA memastikan tidak ada satu pun mode kegagalan kritis yang terlupa dijadwalkan [S1]. Latihan: tandai kolom mana yang diisi pertama kali oleh tim RE dan mana yang dikonfirmasi Planner.</p>
  <h4>Batas Cakupan</h4>
  <p>Templat konseptual netral-perangkat-lunak (bisa dibuat di Excel/CMMS apa pun).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3–5 ke satu format kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah 35 kolom administratif opsional sehingga rapat FMEA kehabisan waktu hanya untuk mengisi sel.</p>
  </details>
  <details>
  <summary><h3>B. Templat Pemecah Rekomendasi RCA Menjadi Tiket CMMS</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada kalimat laporan RCA yang gagal masuk antrean kerja resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tabel 8 kolom pemetaan tindakan RCA ke nomor tiket CMMS dan status verifikasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kolom inti: (1) ID Laporan RCA, (2) No. Urut Tindakan Atomik, (3) Jenis (WO/PM/MoC/SOP), (4) Deskripsi Spesifik &amp; Kriteria Lulus, (5) Prioritas (P1/P2/P3), (6) PIC Tunggal &amp; Tenggat, (7) No. Tiket CMMS, dan (8) Status Verifikasi (Open/Pending Verification/Closed-Effective) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Action tracking register: jembatan kendali tunggal antara laporan investigasi dan sistem kerja pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kewajiban audit: setiap baris yang sudah berstatus <em>Pending Verification</em> wajib mencantumkan tanggal jadwal cek ulang (misal +90 atau +180 hari) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu lembar tracker terpusat yang merujuk langsung ke nomor WO CMMS menghapus kebutuhan mengirim puluhan email pengingat terpisah tiap minggu [S1]. Latihan: tambahkan satu kolom singkat untuk menyimpan catatan bukti penutupan (misal tautan foto atau nomor revisi PM).</p>
  <h4>Batas Cakupan</h4>
  <p>Templat pelacakan integrasi RCA–CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 6–7 ke format siap pakai.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat tindakan RCA hanya di bagian teks penutup paragraf PDF tanpa tabel ber-ID unik.</p>
  </details>
  <details>
  <summary><h3>C. Templat Kartu 'One-Point Lesson' (OPL) untuk Berbagi Pengetahuan</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan hasil teknis kompleks menjadi panduan visual satu halaman di papan bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun isi satu lembar OPL visual dari temuan kegagalan mekanis atau prosedur PM baru [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah OPL efektif [S6] cukup memuat: judul singkat, nomor referensi aset/RCA, satu pasang foto <strong>Salah vs Benar</strong> (atau Kondisi Gagal vs Normal), 3–5 butir aturan inti bahasa lugas, serta tanda tangan pembuat &amp; supervisor [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OPL (One-Point Lesson): media ajar mikro satu halaman untuk mempercepat transfer pelajaran ke seluruh shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur visual 1 halaman: [Header Kasus] → [Foto Perbandingan Beranotasi] → [3 Poin Wajib Ingat] → [Tanggal Sosialisasi Shift] [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menempelkan OPL bergambar 'Ciri Desiccant Breather Jenuh Air' tepat di dekat ruang simpan oli membuat seluruh teknisi tahu kapan harus mengganti cartridge tanpa membuka manual tebal [S1]. Latihan: buat kerangka 1 OPL dari pelajaran utama perawatan aset di sekitar Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Templat pembelajaran visual ringan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung siklus belajar organisasi Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat OPL penuh paragraf teks kecil tanpa satu pun foto atau diagram jelas.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Integrasi Spreadsheet vs CMMS Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan realistis kapan organisasi cukup mulai dari spreadsheet rapi dan kapan wajib beralih ke modul CMMS penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kelebihan dan keterbatasan mengelola FMEA/RCA di spreadsheet terpisah vs terintegrasi penuh di dalam CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Organisasi tahap awal dapat memulai FMEA dan tracker RCA memakai spreadsheet terkontrol versi asalkan ID Aset dan nomor WO tetap merujuk CMMS resmi (<em>single source of truth</em> untuk eksekusi) [S1]. Ketika jumlah aset kritis &gt; 100 atau lintas beberapa pabrik, integrasi modul digital khusus memangkas risiko versi ganda dan salah ketik [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Single source of truth: satu sistem resmi tempat seluruh status akhir work order dan jadwal PM berada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan transisi: mulai dengan disiplin data di alat sederhana → begitu proses rapi &amp; matang, otomatiskan ke platform digital/ERP — bukan sebaliknya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memaksa tim membeli modul software FMEA mahal di hari pertama padahal hirarki aset CMMS masih berantakan hanya mempercepat kebingungan data [S1]. Latihan: sebutkan satu risiko utama menyimpan jadwal eksekusi PM di spreadsheet pribadi di luar CMMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan alat netral-vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip Buku 20 dengan pengoperasian software di Buku 24.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap migrasi ke aplikasi baru akan otomatis memperbaiki disiplin kerja tim yang berantakan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Harian RE dan Planner (Quick Card)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rutinitas praktis 10 menit harian untuk menjaga rantai integrasi tetap bergerak tanpa macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga cek harian utama <em>Planner</em> dan tiga fokus mingguan <em>Reliability Engineer</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Planner (harian):</strong> (1) saring notifikasi/tiket RCA baru, (2) verifikasi ketersediaan suku cadang/kitting tiket minggu depan, (3) pastikan catatan as-found/kode gagal terisi saat WO ditutup. <strong>Reliability Engineer (mingguan):</strong> (1) pantau eskalasi temuan PdM &amp; tiket RCA overdue, (2) tinjau satu mode gagal/Bad Actor, (3) verifikasi hasil 1 tindakan yang jatuh tempo uji efektivitas [S1, S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Quick card: panduan saku pengingat kebiasaan kunci harian/mingguan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ritme ringan konsisten jauh lebih unggul dibanding proyek gebrakan besar setahun sekali yang segera dilupakan [S1, S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meluangkan tepat 10 menit setiap pagi untuk memeriksa kualitas kode gagal pada WO yang ditutup kemarin langsung menjaga akurasi grafik Pareto kuartalan [S1]. Latihan: pilih satu kebiasaan harian dari daftar di atas untuk langsung diterapkan minggu ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan praktik harian sebelum bab penutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan mengantar ke Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh verifikasi penutupan tiket CMMS hingga menumpuk ratusan item di akhir tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir dan Peta Jalan Menuju Keunggulan Keandalan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh rantai tindakan FMEA–RCM–RCA–CMMS dan mengarahkan langkah belajar ke Buku 22 dan Buku 24.</p>
  <details>
  <summary><h3>A. Rangkuman Benang Merah: Dari Analisis ke Keandalan Terukur</h3></summary>
  <p><strong>Catatan:</strong> Mengikat seluruh 17 bab sebelumnya dalam satu gambaran menyeluruh tentang rantai tindakan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara utuh alur dua arah antara FMEA/RCA, RCM, CMMS, peran organisasi, dan metrik MTBF [S1–S6].</p>
  <h4>Poin bahasan</h4>
  <p>Buku 20 membuktikan bahwa nilai sejati FMEA dan RCA baru lahir ketika keduanya mengalir rapi ke dalam strategi RCM dan jadwal eksekusi CMMS, dijaga oleh pemisahan peran <em>Reliability Engineer</em> vs <em>Planner</em>, diukur memakai MTBF dan repeat failure, serta disempurnakan lewat siklus belajar organisasi tanpa henti [S1–S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai tindakan tertutup: sistem terpadu tempat setiap risiko dan kegagalan nyata berubah menjadi peningkatan daya tahan aset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lima kunci abadi: (1) Bahasa &amp; ID aset seragam, (2) FMEA/RCA siap dikonsumsi, (3) Pengemasan Job Plan bersih di CMMS, (4) Verifikasi efektivitas ganda, (5) Budaya belajar adil &amp; terukur [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik yang menguasai rantai tertutup ini tidak lagi menghabiskan hari-harinya memadamkan kebakaran berulang, melainkan menjalankan jadwal perawatan terencana yang tenang dan dapat diprediksi [S1]. Latihan: sebutkan satu mata rantai yang saat ini paling lemah di fasilitas Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis penutup tanpa memperkenalkan teori baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup alur utama Buku 20 secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar keunggulan keandalan hanya dengan mempertebal buku panduan tanpa membangun jembatan eksekusi di CMMS.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan ke Buku 22: Mendalami Metodologi RCM Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas kelanjutan belajar bagi pembaca yang ingin menguasai fasilitasi lokakarya RCM secara komprehensif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga topik lanjutan yang secara khusus dipelajari di Buku 22 (Rekayasa Terapan dan Keandalan) [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Setelah memahami cara mengalirkan keluaran FMEA ke strategi RCM di Buku 20, <strong>Buku 22 (Rekayasa Terapan dan Keandalan)</strong> mendalami pelaksanaan penuh metodologi RCM: fasilitasi 7 pertanyaan <em>SAE JA1011</em>, pemodelan interval <em>failure-finding</em> kuantitatif untuk <em>hidden failures</em>, analisis biaya–risiko penuh, serta pengelolaan tim workshop lintas fungsi [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas lanjutan RCM: pendalaman teknis di luar tingkat jembatan integrasi Buku 20.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan belajar: kuasai struktur data &amp; pemetaan di Buku 20 → dalami fasilitasi &amp; kuantifikasi RCM penuh di Buku 22.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keahlian menulis <em>failure mode</em> spesifik dan memisahkan konsekuensi K3 dari ekonomi (Bab 3–4 buku ini) langsung membuat peserta siap mengikuti lokakarya RCM penuh di Buku 22 [S1]. Latihan: sebutkan satu pertanyaan SAE JA1011 yang ingin Anda dalami lebih lanjut di Buku 22.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta navigasi ke buku tetangga; tidak menguraikan isi lengkap Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi batas cakupan sejak Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ringkasan integrasi di Buku 20 sudah menggantikan panduan fasilitasi workshop RCM lengkap.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan ke Buku 24: Mendalami Pengoperasian CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas peralihan bagi pembaca yang ingin menguasai tata kelola teknis perangkat lunak CMMS sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan topik operasional CMMS lanjutan yang secara khusus berada di Buku 24 (Rekayasa Terapan dan Keandalan) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk penguasaan penuh operasional harian sistem CMMS — termasuk konfigurasi alur persetujuan software, manajemen katalog gudang terperinci, penjadwalan sumber daya (<em>resource leveling</em>), pengarsipan otomatis, serta pelaporan eksekutif di dalam aplikasi — rujuk <strong>Buku 24 (Rekayasa Terapan dan Keandalan)</strong> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas lanjutan CMMS: pengelolaan teknis platform perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemisahan peran buku: prinsip integrasi data &amp; aliran tiket → Buku 20; konfigurasi &amp; operasi platform harian → Buku 24.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan memahami terlebih dahulu <em>mengapa</em> kode gagal dan penutupan ganda wajib ada (Buku 20), implementasi modul software di Buku 24 akan berjalan tepat sasaran tanpa fitur mubazir [S1]. Latihan: sebutkan satu fungsi operasional CMMS harian yang ingin Anda pelajari lebih dalam.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta navigasi ke Buku 24 dan rujukan kembali ke Buku 09 (FRACAS) serta Buku 18 (Knowledge Base).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan cabang Rekayasa Terapan dan Keandalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memahami menu software CMMS saja sudah cukup tanpa memahami strategi keandalan di baliknya.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Penutup: Rencana Aksi 30 Hari Pertama di Tempat Kerja</h3></summary>
  <p><strong>Catatan:</strong> Mengajak pembaca segera menerjemahkan konsep buku menjadi tiga langkah kecil terukur dalam satu bulan ke depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan rencana aksi 30 hari berisi tepat tiga langkah sederhana yang dapat dieksekusi tanpa anggaran besar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pilih tiga langkah awal: (1) identifikasi Top 3 Bad Actors berdasarkan jam henti 6–12 bulan terakhir, (2) audit apakah satu laporan RCA terbaru sudah benar-benar masuk sebagai tiket terukur di CMMS lengkap dengan PIC dan jadwal verifikasi, dan (3) jadwalkan satu pertemuan sinkronisasi singkat RE–Planner–Operasi berdurasi 30 menit [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Micro-action plan: langkah kecil awal untuk memicu momentum perbaikan nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format 3 baris: Minggu 1 (Data Top 3 Bad Actors) → Minggu 2 (Tautkan 1 RCA ke CMMS) → Minggu 3–4 (Jalankan rapat review 30 menit + 1 OPL) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Momentum besar keandalan jarang dimulai dari proyek transformasi 2 tahun; ia sering berawal dari satu aset kritis yang berhasil dinaikkan MTBF-nya dalam hitungan bulan [S1]. Latihan: tuliskan nama 1 aset kritis dan 1 rekan lintas fungsi untuk memulai langkah pertama minggu depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan aksi mandiri penutup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teori menjadi langkah nyata pasca-membaca.</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha menerapkan seluruh 18 bab sekaligus dalam satu minggu hingga tim kelelahan dan mundur.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Rujukan Kunci dan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 20 dengan daftar rujukan sumber akademik dan standar industri resmi yang dapat ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri kembali prinsip RCM, SAE JA1011, FMEA modern, dan investigasi kegagalan ke dokumen rujukan aslinya [S1–S6].</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh kerangka integrasi dalam cetak biru ini bersandar pada enam sumber utama terverifikasi: <em>Reliability-centred Maintenance (RCM II)</em> edisi ke-2 oleh John Moubray (1997) [S1], standar kriteria RCM <em>SAE JA1011</em> [S2], pedoman <em>AIAG &amp; VDA FMEA Handbook</em> (2019) [S3], <em>ASM Handbook, Volume 11: Failure Analysis and Prevention</em> (2021) [S4], standar taksonomi data keandalan <em>ISO 14224:2016</em> [S5], serta <em>Maintenance Planning and Scheduling Handbook</em> edisi ke-3 oleh Doc Palmer (2013) [S6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pustaka terverifikasi: standar profesi dan buku referensi otoritatif keandalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur penelusuran cepat: prinsip RCM II/konsekuensi/hidden failures → [S1]; kriteria proses RCM → [S2]; Action Priority FMEA → [S3]; metode investigasi &amp; RCA → [S4]; taksonomi kode data CMMS → [S5]; perencanaan &amp; penjadwalan <em>planner</em> → [S6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengusulkan pembaruan tata kelola FMEA dan RCM kepada pimpinan pabrik, selalu lampirkan rujukan kriteria resmi <em>SAE JA1011</em> [S2] agar standar mutu proses dapat diuji secara objektif. Latihan: pastikan skala Severity/Occurrence/Detection di template FMEA perusahaan Anda sudah selaras dengan panduan [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar rujukan inti cetak biru; naskah buku lengkap dapat menambahkan contoh studi implementasi industri terbaru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 20 secara utuh dan siap masuk ke tahap penulisan naskah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun prosedur perawatan berbasis keandalan dari template internet tanpa mencocokkan definisi resminya terhadap [S1]–[S3].</p>
  </details>
</details>


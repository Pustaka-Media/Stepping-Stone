<h1>Kegagalan yang Berulang: Basis Pengetahuan dan Lessons Learned</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Manajemen pengetahuan kegagalan: basis data kegagalan (template failure modes), coding system, trending antarplant; lessons learned yang efektif; berbagi lintas departemen. Mekanisme pelaporan dan verifikasi tindakan ada di Buku 09 (Rekayasa Terapan dan Keandalan); integrasi proses ada di Buku 20 (Rekayasa Terapan dan Keandalan). TIDAK membahas knowledge management umum dan sistem TI penuh (di luar cakupan seri ini), tidak membahas CMMS (milik Buku 24 (Rekayasa Terapan dan Keandalan)), dan tidak membahas audit K3 (audit SMK3 dan sertifikasi ada di Buku 62 (Rekayasa Terapan dan Keandalan); budaya kerja dan observasi perilaku ada di Buku 72 (Rekayasa Terapan dan Keandalan)).</p>

<p><strong>Sumber Rujukan Utama:</strong></p>
<ul>
  <li>ISO. <em>ISO 14224:2016 — Petroleum, petrochemical and natural gas industries — Collection and exchange of reliability and maintenance data for equipment</em>.</li>
  <li>ISO. <em>ISO 30401:2018 (Amd 1:2022, Amd 2:2024) — Knowledge management systems — Requirements</em>.</li>
  <li>ISO. <em>ISO 55001:2024 — Asset management — Asset management system — Requirements</em> (Klausul 7.6 Data and Information Management, Klausul 7.7 Knowledge Management, Klausul 10.3 Predictive Action).</li>
  <li>ISO. <em>ISO 9001:2015 — Quality management systems — Requirements</em> (Klausul 7.1.6 Organizational Knowledge).</li>
  <li>U.S. Department of Defense. <em>MIL-STD-2155 — Failure Reporting, Analysis, and Corrective Action System (FRACAS)</em>.</li>
  <li>OREDA Project / DNV &amp; SINTEF. <em>OREDA Handbook (6th ed., 2015) — Offshore Reliability Data Handbook</em>.</li>
  <li>NASA. <em>Lessons Learned Information System (LLIS) &amp; NASA Procedural Requirements (NPR 7120.5)</em>.</li>
</ul>

<details>
<summary><h2>Bab 1: Mengapa Kegagalan Berulang Terjadi dan Posisi Basis Pengetahuan</h2></summary>
<p><strong>Catatan:</strong> Membedakan kegagalan acak sesekali dari pola kekambuhan sistemik, serta menempatkan basis pengetahuan kegagalan sebagai memori teknis organisasi.</p>
  <details>
  <summary><h3>A. Anatomi Kegagalan Berulang (<em>Chronic</em>) vs Kegagalan Akut</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan perbedaan karakteristik biaya, frekuensi, dan daya rusak antara gangguan tunggal besar dan kegagalan kecil yang terus berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan daftar gangguan peralatan pabrik ke dalam kategori akut (sporadis) dan kronis (berulang).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri kegagalan kronis: frekuensi tinggi, tampak kecil, dan sering dianggap normal oleh operator</li>
    <li>Mengapa akumulasi kerugian kegagalan berulang kerap melampaui satu kejadian besar</li>
    <li>Peran ingatan kolektif tertulis versus ketergantungan pada ingatan pribadi teknisi</li>
    <li>Batas kajian buku ini terhadap pelaporan tindakan korektif (Buku 09) dan integrasi proses (Buku 20)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan kronis (<em>chronic failure</em>); kegagalan sporadis/akut (<em>sporadic failure</em>); biaya kehilangan produksi (<em>downtime cost</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tarik riwayat 12 bulan terakhir seluruh kejadian gangguan. 2) Hitung frekuensi dan total jam henti per jenis kejadian. 3) Tandai kejadian berulang lebih dari dua kali per tahun pada kelas aset sejenis sebagai kandidat kronis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran <em>mechanical seal</em> pompa pendingin yang terjadi 6 kali setahun dengan downtime 4 jam per kejadian menghabiskan 24 jam dan biaya suku cadang berulang, namun tidak pernah memicu investigasi mendalam karena dianggap wajar. Latihan: klasifikasikan tiga kejadian gangguan terakhir di lini kerja Anda ke akut atau kronis. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Prosedur penugasan dan verifikasi penyelesaian tindakan korektif berada di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan urgensi pembangunan sistem pengkodean di Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyelidiki kegagalan yang menyebabkan kecelakaan besar atau henti pabrik total sembari membiarkan kebocoran rutin terus berulang.</p>
  </details>
  <details>
  <summary><h3>B. Fenomena Amnesia Organisasi dan Pergantian Personel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hilangnya pengetahuan penyebab kegagalan saat teknisi senior pensiun, mutasi, atau berganti kontraktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga titik kebocoran memori teknis paling kritis di departemen pemeliharaan dan rekayasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko pengetahuan yang hanya tersimpan di catatan pribadi atau kepala satu orang ahli</li>
    <li>Efek <em>contractor turnover</em> terhadap berulangnya kesalahan pemasangan yang sama</li>
    <li>Perbedaan informasi insiden mentah versus pengetahuan tervalidasi siap pakai</li>
    <li>Pemanfaatan arsip terstruktur untuk mempercepat orientasi insinyur baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Amnesia organisasi (<em>corporate amnesia</em>); pengetahuan tasit (<em>tacit knowledge</em>); pengetahuan eksplisit (<em>explicit knowledge</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftar aset kritis yang hanya dipahami oleh satu personel senior. 2) Tinjau apakah sejarah kegagalan 5 tahun terakhir tersimpan dalam format mudah dicari. 3) Prioritaskan pendokumentasian aset berisiko kehilangan ahli tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lima tahun setelah seorang kepala teknisi pensiun, tim baru mengganti bantalan turbin menggunakan metode pemanasan berlebih yang pernah memicu keretakan serupa tujuh tahun sebelumnya. Latihan: sebutkan dua aset di fasilitas Anda yang paling rentan mengalami amnesia organisasi. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Strategi SDM umum dan rencana suksesi korporasi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Diteruskan dengan teknik penangkapan pengetahuan tasit pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan folder email pribadi karyawan sebagai satu-satunya arsip laporan analisis kegagalan.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Laporan PDF Tersimpan Tidak Sama dengan Basis Pengetahuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ratusan laporan investigasi yang hanya disimpan di folder bersama tanpa struktur meta gagal mencegah kekambuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tingkat keterlacakan dan keterpakaian arsip laporan kegagalan yang sudah ada di organisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga penyakit arsip pasif: tidak terindeks, tidak terhubung ke aset, dan sulit dicari saat darurat</li>
    <li>Perbedaan dokumen naratif statis vs rekaman pengetahuan terstruktur dengan kata kunci terkendali</li>
    <li>Konsep <em>findability</em> (kemudahan ditemukan kurang dari 2 menit saat insinyur membutuhkannya)</li>
    <li>Dampak kegagalan penelusuran terhadap pengulangan eksperimen perbaikan yang pernah gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Keterpakaian pengetahuan (<em>actionability</em>); metadata terkendali (<em>controlled metadata</em>); arsip pasif (<em>data graveyard</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih satu kasus kegagalan lama dari 2 tahun lalu. 2) Minta seorang insinyur lain menemukannya hanya lewat sistem pencarian yang ada. 3) Catat waktu tempuh dan kesulitan kata kunci sebagai dasar perbaikan struktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan kegagalan kompresor disimpan dengan nama file "Revisi_Final_Laporan_2.pdf" di folder "Proyek 2024" sehingga tidak muncul ketika tim mencari "getaran bantalan kompresor sentrifugal". Latihan: rancang satu konvensi penamaan dan 4 tag wajib untuk arsip laporan kegagalan. (Sumber: ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan infrastruktur perangkat lunak pencarian korporat penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan template basis data terstruktur pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penyimpanan seribu dokumen PDF di layanan awan otomatis memenuhi persyaratan manajemen pengetahuan.</p>
  </details>
  <details>
  <summary><h3>D. Posisi Basis Pengetahuan Kegagalan terhadap CMMS dan Sistem Lain</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas batas fungsional antara basis data pengetahuan kegagalan (fokus analisis &amp; pembelajaran) dan sistem CMMS (fokus perintah kerja &amp; jadwal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan aliran data satu arah dan dua arah antara catatan lapangan, CMMS, dan basis pengetahuan kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CMMS mencatat transaksi perintah kerja (<em>work order</em>), biaya, dan jam orang (dibahas pada Buku 24)</li>
    <li>Basis pengetahuan kegagalan mengolah pola <em>failure mode</em>, akar masalah, dan <em>lessons learned</em></li>
    <li>Kebutuhan jembatan ID aset tunggal agar kedua sistem dapat saling dirujuk tanpa duplikasi ketik</li>
    <li>Batas dengan sistem audit SMK3 (Buku 62) dan observasi perilaku kerja (Buku 72)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>CMMS (<em>Computerized Maintenance Management System</em>); ID aset unik (<em>unique asset tag</em>); <em>single source of truth</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan kode <em>tag</em> peralatan yang sama di seluruh sistem. 2) Ekstrak ringkasan penutupan <em>work order</em> ke basis pengetahuan untuk ditinjau dan diberi kode standar. 3) Umpankan balik hasil <em>lessons learned</em> sebagai catatan standar kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>work order</em> di CMMS hanya menulis "ganti bearing pompa P-102A", sedangkan basis pengetahuan kegagalan menautkannya ke kelas aset pompa sentrifugal API 610, mekanisme kelelahan kontak rol, dan rekomendasi penyelarasan laser. Latihan: sebutkan dua data dari CMMS yang wajib ditarik ke basis pengetahuan kegagalan. (Sumber: ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi teknis dan implementasi penuh perangkat lunak CMMS dibahas di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Melengkapi integrasi proses lintas fungsi pada Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan tiket perbaikan harian lampu pabrik dengan basis data pengetahuan kegagalan mesin kritis.</p>
  </details>
  <details>
  <summary><h3>E. Alur Nilai: Dari Kejadian Kegagalan Menjadi Pencegahan Kekambuhan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rantai lima langkah yang mengubah data mentah lapangan menjadi keputusan desain dan pemeliharaan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan di tahap mana rantai belajar kegagalan di pabrik paling sering terputus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Penangkapan kejadian terstruktur (<em>structured capture</em>)</li>
    <li>Tahap 2: Pengkodean baku (<em>mode, mechanism, cause</em>)</li>
    <li>Tahap 3: Analisis tren dan pengelompokan lintas unit/pabrik</li>
    <li>Tahap 4 &amp; 5: Distribusi <em>lessons learned</em> dan pembaruan standar kerja/FMEA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai nilai pengetahuan (<em>knowledge value chain</em>); penutupan siklus belajar (<em>closed-loop learning</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nilai kematangan masing-masing dari 5 tahap pada skala 1–3. 2) Temukan tahap terlemah (sering kali Tahap 2 pengkodean atau Tahap 5 penerapan). 3) Fokuskan sumber daya perbaikan pertama pada titik sumbat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik sudah rajin melakukan investigasi akar masalah (Tahap 1–2 baik), tetapi tidak pernah memperbarui <em>checklist</em> inspeksi atau spesifikasi pengadaan suku cadang (Tahap 5 putus), sehingga masalah sama terulang 18 bulan kemudian. Latihan: identifikasi satu titik putus terbesar pada alur belajar kegagalan di tempat kerja Anda. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS)).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme pengesahan perubahan dokumen (<em>Management of Change</em>) penuh berada pada sistem mutu terkait.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan keseluruhan isi Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengukur keberhasilan program hanya dari jumlah laporan yang ditulis, bukan dari penurunan angka kekambuhan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fondasi Standar Manajemen Pengetahuan dan Data Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Merangkum empat standar internasional utama yang memayungi taksonomi data keandalan, manajemen pengetahuan organisasi, dan manajemen aset modern.</p>
  <details>
  <summary><h3>A. ISO 14224:2016 sebagai Bahasa Bersama Data Kegagalan Industri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cakupan, asal industri migas/petrokimia, dan fleksibilitas penerapan ISO 14224 di sektor manufaktur umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tiga kategori utama data yang wajib dikumpulkan menurut kerangka ISO 14224:2016.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kategori 1: Data peralatan (taksonomi, batas, dan atribut operasi)</li>
    <li>Kategori 2: Data kegagalan (kejadian, <em>mode</em>, <em>mechanism</em>, <em>cause</em>, dan konsekuensi)</li>
    <li>Kategori 3: Data pemeliharaan (tindakan, sumber daya, dan waktu henti)</li>
    <li>Alasan penggunaan ISO 14224 melampaui sektor migas ke pembangkit, kimia, dan manufaktur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Standar taksonomi keandalan; tesaurus keandalan (<em>reliability thesaurus</em>); tiga lapis data utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan struktur tiga kategori ISO 14224:2016 sebagai kerangka kolom formulir. 2) Sesuaikan daftar kelas peralatan dengan aset yang benar-benar dimiliki pabrik. 3) Hindari menggabungkan data peralatan dan data kegagalan dalam satu teks bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik makanan mengadopsi daftar kode <em>failure mode</em> ISO 14224:2016 seperti FTS (<em>fail to start</em>), ELP (<em>external leakage</em>), dan VIB (<em>high vibration</em>) agar seluruh 4 cabangnya memakai istilah seragam saat membandingkan pompa proses. Latihan: sebutkan satu manfaat langsung pemisahan kategori data peralatan dan data kegagalan. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin seluruh daftar ratusan halaman kode migas mentah; fokus pada adaptasi taksonomi praktis.</p>
  <h4>Keterkaitan</h4><p>Diterapkan secara rinci pada Bab 3, 4, dan 5.</p>
  <h4>Kesalahan umum</h4><p>Menyalin seluruh kode bawah laut (<em>subsea</em>) ke pabrik manufaktur kering tanpa penyederhanaan relevan.</p>
  </details>
  <details>
  <summary><h3>B. ISO 30401:2018 (Amd 2022 &amp; 2024): Sistem Manajemen Pengetahuan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prinsip siklus hidup pengetahuan, keseimbangan budaya-proses-teknologi, dan dukungan manajemen menurut ISO 30401.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan empat <em>enabler</em> utama keberhasilan sistem pengetahuan menurut ISO 30401:2018.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Modal manusia &amp; kompetensi berbagi pengetahuan</li>
    <li>Proses kerja baku penangkapan, validasi, dan pemanfaatan pengetahuan</li>
    <li>Teknologi pendukung (katalog, pencarian, kontrol akses) yang proporsional</li>
    <li>Tata kelola (<em>governance</em>) serta budaya belajar tanpa menyalahkan (<em>no-blame learning</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Siklus hidup pengetahuan; <em>enablers</em>; amandemen 2022 dan 2024 pada ISO 30401:2018.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Audit keempat <em>enabler</em> secara berimbang sebelum membeli perangkat lunak baru. 2) Pastikan peran pemilik pengetahuan (<em>knowledge owner</em>) tertulis resmi. 3) Integrasikan pembaruan pengetahuan ke tinjauan manajemen tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah perusahaan membeli portal wiki mahal, tetapi dalam 6 bulan kosong karena tidak ada waktu khusus yang dialokasikan pimpinan bagi insinyur untuk menulis <em>lessons learned</em> (<em>governance</em> dan budaya lemah). Latihan: tentukan satu <em>enabler</em> terlemah di organisasi Anda berdasarkan pengalaman sebelumnya. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi sistem manajemen pengetahuan penuh untuk seluruh korporasi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar tata kelola pengetahuan dan retensi ahli pada Bab 13 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap proyek manajemen pengetahuan sama dengan proyek instalasi aplikasi IT semata.</p>
  </details>
  <details>
  <summary><h3>C. ISO 55001:2024: Klausul 7.6 (Data) dan 7.7 (Pengetahuan Aset)</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti pembaruan edisi 2024 yang memisahkan persyaratan mutu data aset dan manajemen pengetahuan untuk tindakan prediktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan klausul baru ISO 55001:2024 (7.6, 7.7, dan 10.3) dengan program basis data kegagalan pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klausul 7.6 (<em>Data and Information Management</em>): atribut, mutu, sumber, dan keterlacakan data</li>
    <li>Klausul 7.7 (<em>Knowledge Management</em>): identifikasi, retensi, pembaruan, dan penghapusan pengetahuan usang</li>
    <li>Klausul 10.3 (<em>Predictive Action</em>): pergeseran dari sekadar tindakan reaktif ke keputusan berbasis tren</li>
    <li>Penyelarasan data teknis kegagalan dengan prioritas risiko dan anggaran siklus hidup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kualitas data aset; <em>knowledge obsolescence</em> (pengetahuan usang); <em>predictive action</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan atribut mutu data minimal (lengkap, akurat, tepat waktu). 2) Buat jadwal peninjauan berkala untuk memensiunkan <em>lessons learned</em> yang sudah tidak berlaku. 3) Hubungkan tren kegagalan berulang ke usulan investasi peremajaan aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panduan pelumasan lama tahun 2005 tetap terpasang di basis pengetahuan meski jenis gemuk sintetis bantalan telah diganti tahun 2023—prosedur Klausul 7.7 mewajibkan peninjauan dan pengarsipan dokumen usang. Latihan: sebutkan dua konsekuensi menyimpan prosedur usang berdampingan dengan dokumen aktif. (Sumber: ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Strategi <em>Strategic Asset Management Plan</em> (SAMP) menyeluruh dibahas pada rumpun Manajemen Aset (Buku 42+).</p>
  <h4>Keterkaitan</h4><p>Menguatkan tata kelola audit data pada Bab 7 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah menandai dokumen <em>lessons learned</em> lama sebagai usang saat desain mesin sudah dimodifikasi.</p>
  </details>
  <details>
  <summary><h3>D. ISO 9001:2015 Klausul 7.1.6: Pengetahuan Organisasi dari Ketidaksesuaian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kewajiban menangkap pelajaran dari ketidaksesuaian, <em>near miss</em>, dan keberhasilan guna menjamin kesesuaian mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bukti audit Klausul 7.1.6 ISO 9001:2015 yang dapat dipenuhi langsung oleh basis pengetahuan kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban menentukan, memelihara, dan menyediakan pengetahuan yang diperlukan proses</li>
    <li>Sumber internal: pelajaran dari kegagalan, <em>near miss</em>, dan proyek perbaikan sukses</li>
    <li>Sumber eksternal: buletin pabrikan (<em>OEM bulletin</em>), standar baru, dan umpan balik pelanggan</li>
    <li>Pembaruan pengetahuan saat menghadapi perubahan kebutuhan atau teknologi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pengetahuan organisasi (<em>organizational knowledge</em>); <em>near miss</em>; buletin layanan OEM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hubungkan setiap temuan ketidaksesuaian berulang dengan pembaruan basis pengetahuan. 2) Sisipkan ringkasan <em>service bulletin</em> OEM ke kategori kelas peralatan yang relevan. 3) Sajikan bukti pemakaian ulang pengetahuan saat audit mutu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasok katup menerbitkan buletin teknis tentang keausan dini <em>seat ring</em> di fluida bersuhu tinggi; memasukkan buletin ini ke basis pengetahuan langsung mencegah kesalahan pemasangan katup serupa di pabrik cabang. Latihan: sebutkan dua sumber eksternal pengetahuan kegagalan yang relevan bagi tim Anda. (Sumber: ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Audit sistem manajemen mutu ISO 9001 menyeluruh di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Mendukung berbagi pengetahuan lintas departemen di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya memelihara manual prosedur resmi tanpa pernah mencatat pelajaran dari kejadian <em>near miss</em>.</p>
  </details>
  <details>
  <summary><h3>E. OREDA dan Peran Data Referensi Eksternal sebagai Pembanding</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan posisi buku data industri seperti OREDA (<em>Offshore Reliability Data</em>) sebagai pembanding awal (<em>benchmark</em>) dan cara mengkalibrasinya dengan data lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju kegagalan internal pabrik secara kritis terhadap data referensi eksternal seperti OREDA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa data industri umum (OREDA) sangat berguna untuk aset baru tanpa histori lokal</li>
    <li>Keterbatasan menyalin mentah angka eksternal tanpa menyamakan batas peralatan dan kondisi operasi</li>
    <li>Peran <em>peer review</em> dalam validasi data keandalan sebelum dipublikasikan</li>
    <li>Integrasi bertahap antara prior data eksternal dan histori kegagalan pabrik sendiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju kegagalan referensi λ_ref [per 10^6 jam operasi]; kondisi operasi (<em>operating environment</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa definisi batas peralatan di OREDA sebelum membandingkan dengan data lokal. 2) Sesuaikan konteks lingkungan (korosif, debu, beban siklik). 3) Ganti bertahap estimasi eksternal seiring terkumpulnya minimal 10–20 tahun-unit eksposur lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa sentrifugal di pabrik kimia berfluida abrasif menunjukkan laju kegagalan seal 3 kali lipat dibanding rata-rata OREDA air bersih—perbandingan ini justru menjadi bukti kuantitatif untuk meng-upgrade material <em>seal face</em>. Latihan: sebutkan satu risiko besar apabila insinyur menganggap angka OREDA sebagai target mati tanpa menyesuaikan kondisi operasi. (Sumber: OREDA Handbook (6th ed., 2015), Offshore Reliability Data Handbook, DNV/SINTEF; ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan pembaruan statistik Bayesian mendalam tidak menjadi fokus utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis tren dan <em>benchmarking</em> antar-pabrik pada Bab 10–11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka laju kegagalan industri migas lepas pantai untuk komponen yang bekerja ringan di ruang ber-AC tanpa catatan penyesuaian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Taksonomi Aset dan Batas Peralatan (Equipment Boundaries)</h2></summary>
<p><strong>Catatan:</strong> Menetapkan hierarki lokasi hingga komponen terawat (<em>maintainable item</em>) dan aturan batas peralatan agar penghitungan kegagalan antar-pabrik adil dan konsisten.</p>
  <details>
  <summary><h3>A. Hierarki Aset 9 Level Menurut ISO 14224:2016</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan pengelompokan sistematis dari level industri, pabrik, sistem, kelas peralatan, hingga <em>subunit</em> dan <em>maintainable item</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur pohon taksonomi 6–9 level yang ringkas namun konsisten untuk satu pabrik proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Level atas (penggunaan/konteks): industri, kategori bisnis, instalasi/pabrik, unit proses</li>
    <li>Level inti keandalan: kelas/unit peralatan, <em>subunit</em>, dan <em>maintainable item</em> (MI)</li>
    <li>Mengapa pencatatan kegagalan hanya sampai level "pompa" terlalu kasar untuk analisis akar masalah</li>
    <li>Penyelarasan kode hierarki dengan kebutuhan <em>trending</em> antar-pabrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hierarki taksonomi; <em>equipment unit</em>; <em>subunit</em>; <em>maintainable item</em> (MI).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat peta level 1–5 mengikuti struktur organisasi dan unit proses. 2) Pecah setiap kelas peralatan kritis ke <em>subunit</em> (misal <em>driver</em>, <em>power transmission</em>, <em>pump housing</em>). 3) Petakan suku cadang utama sebagai <em>maintainable item</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan pada pompa pendingin dikodekan secara berjenjang hingga <em>subunit</em> "sistem penyegelan" dan <em>maintainable item</em> "<em>mechanical seal</em>", bukan hanya dicatat di level "Unit Utilitas Air". Latihan: pecahkan satu motor listrik industri menjadi 3 <em>subunit</em> dan 4 <em>maintainable item</em>. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Struktur kode akuntansi dan <em>cost center</em> keuangan tetap mengikuti ERP perusahaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung sebelum menetapkan batas peralatan di Subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Membuat hierarki terlalu dangkal (hanya nama area) atau terlalu dalam (sampai setiap baut kecil) sehingga teknisi malas mengisi.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Batas Peralatan (<em>Equipment Boundary</em>) yang Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen mana yang masuk dan tidak masuk dalam suatu kelas peralatan agar perbandingan laju kegagalan lintas pabrik sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan menuliskan batas peralatan yang konsisten untuk pompa sentrifugal dan katup kontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pabrik A memasukkan <em>coupling</em> dan motor ke dalam batas "pompa" sementara pabrik B tidak</li>
    <li>Komponen batas standar: <em>flange</em> isap/keluar, <em>coupling</em>, sistem pelumasan lokal, dan instrumentasi pelindung</li>
    <li>Cara memisahkan kegagalan utilitas eksternal (listrik padam, udara instrumen mati) dari kegagalan aset</li>
    <li>Pentingnya menyertakan diagram batas satu halaman pada pedoman taksonomi internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas peralatan (<em>equipment boundary</em>); antarmuka eksternal (<em>external interface</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambarkan kotak batas sederhana yang melingkupi komponen utama. 2) Tandai titik potong fisik (misal <em>flange</em>, terminal kabel). 3) Catat komponen yang secara tegas dikecualikan agar semua perekam data seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pabrik A menghitung trip akibat pemutus arus (<em>circuit breaker</em>) di panel MCC sebagai kegagalan pompa, maka angka kegagalan pompa pabrik A tampak dua kali lebih buruk dibanding pabrik B yang mengecualikan panel listrik. Latihan: tentukan apakah kabel daya di panel MCC masuk dalam batas peralatan motor listrik. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Peta kelistrikan satu garis (<em>single-line diagram</em>) penuh dikelola di bidang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menjamin keadilan perbandingan <em>antarplant</em> di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengubah aturan batas peralatan di tengah tahun tanpa menandai perubahan pada grafik tren historis.</p>
  </details>
  <details>
  <summary><h3>C. Kelas Peralatan Kritis dan Prioritas Cakupan Basis Data</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prinsip <em>80/20</em> dalam memilih kelas peralatan pertama yang dimasukkan ke dalam basis pengetahuan agar beban kerja realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih 10–15 kelas peralatan prioritas untuk gelombang pertama pembangunan basis data kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peralatan berputar (<em>rotating</em>): pompa, kompresor, turbin, kipas, <em>gearbox</em>, motor listrik</li>
    <li>Peralatan statis: bejana tekan, penukar kalor, perpipaan, tangki penyimpanan</li>
    <li>Instrumentasi &amp; pengaman: katup kontrol, katup pengaman (<em>PSV</em>), sensor kritis</li>
    <li>Penilaian kekritisan berdasarkan keselamatan, lingkungan, dan dampak produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks kekritisan aset (<em>asset criticality matrix</em>); cakupan gelombang 1 (<em>pilot scope</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Urutkan aset berdasarkan konsekuensi kegagalan dan riwayat henti 2 tahun terakhir. 2) Pilih 20% kelas aset yang menyumbang ~80% risiko/downtime sebagai target gelombang awal. 3) Perluas bertahap setelah tata kelola stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kemasan memulai basis pengetahuan hanya pada 8 kelas mesin utama (<em>filler</em>, <em>capper</em>, <em>labeler</em>, pompa produk, kompresor udara, konveyor, motor, dan <em>chiller</em>), lalu mencapai 85% penurunan <em>downtime</em> kronis dalam satu tahun. Latihan: sebutkan 5 kelas peralatan paling kritis untuk gelombang awal di fasilitas Anda. (Sumber: ISO 55001:2024, Asset management system — Requirements; ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi analisis risiko kuantitatif penuh (RBI/SIL) dikerjakan pada studi keselamatan khusus.</p>
  <h4>Keterkaitan</h4><p>Menentukan lingkup penyusunan daftar kode di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengodekan seluruh ribuan jenis aset gedung dan perkantoran sekaligus pada bulan pertama.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Sistem Modular, Paket Skid, dan Peralatan Redundan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara mencatat kegagalan pada unit paket (<em>skid</em>) yang berisi banyak sub-aset serta sistem paralel 1-out-of-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kode unik yang tidak rancu untuk dua pompa identik dalam konfigurasi <em>duty/standby</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan antara unit induk paket (<em>skid</em>) dan peralatan fungsional di dalamnya</li>
    <li>Identifikasi posisi fungsional (<em>functional location</em>) versus nomor seri fisik (<em>serial number</em>)</li>
    <li>Mengapa catatan kegagalan wajib melacak <strong>posisi kerja</strong> sekaligus <strong>unit fisik</strong> yang berpindah saat <em>overhaul</em></li>
    <li>Pencatatan kejadian saat pompa <em>standby</em> gagal mulai (<em>fail to start on demand</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lokasi fungsional (<em>functional location</em>); nomor seri aset (<em>equipment serial number</em>); konfigurasi <em>duty/standby</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Berikan ID tetap untuk lokasi fungsional (misal P-101A, P-101B). 2) Simpan nomor seri unit fisik secara terpisah di kolom atribut. 3) Jika unit fisik dipindahkan antar-lokasi, riwayat kegagalan pabrik maupun riwayat komponen tetap dapat dilacak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pompa cadangan yang berulang kali rusak di posisi P-101B namun normal saat dipindah ke P-101A membuktikan bahwa akar masalahnya berada di <strong>kondisi perpipaan/lokasi</strong> P-101B, bukan pada kualitas pompa! Latihan: jelaskan mengapa menukar unit fisik tanpa mencatat nomor seri dapat menipu analisis akar masalah. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan diagram blok keandalan (<em>RBD</em>) kompleks berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan identifikasi <em>common cause failure</em> pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Hanya melacak nama umum "Pompa Transfer" tanpa membedakan apakah yang gagal adalah unit A atau unit B.</p>
  </details>
  <details>
  <summary><h3>E. Tata Kelola Perubahan Taksonomi (<em>Taxonomy Governance</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur pengajuan kode aset baru, pencegahan duplikasi nama lokal, dan tinjauan tahunan kamus taksonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan persetujuan sederhana sebelum teknisi atau insinyur menambahkan kelas/kode baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan bagi pengguna umum menambah kategori bebas (<em>ad-hoc</em>) di sistem</li>
    <li>Peran <em>taxonomy steward</em> (penjaga kamus kode) di tingkat pusat atau korporasi</li>
    <li>Catatan riwayat pemetaan (<em>mapping table</em>) saat kode lama digabung atau dipecah</li>
    <li>Tinjauan tahunan terhadap kode bertanda "Lain-lain / <em>Other</em>" yang melebihi 10%</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penjaga taksonomi (<em>taxonomy steward</em>); kamus terkendali (<em>controlled dictionary</em>); kode sampah <em>Others</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Setiap usulan kode baru wajib diajukan lewat formulir singkat ke <em>steward</em>. 2) Periksa dulu apakah kode yang ada sudah mencakup makna yang sama. 3) Periksa tiap kuartal: jika kategori <em>Lain-lain</em> membengkak, pecahkan menjadi kode spesifik baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa <em>steward</em>, tiga pabrik membuat tiga nama berbeda untuk komponen yang sama: "Mech Seal", "Seal Pompa", dan "MS-Face", sehingga pencarian <em>trending</em> gagal menggabungkannya. Latihan: sebutkan batas ambang persentase penggunaan kode "Lain-lain" yang memicu revisi kamus. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Integrasi MDM (<em>Master Data Management</em>) lintas sistem ERP berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjaga keawetan kualitas data jangka panjang pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan setiap kepala regu membuat singkatan kode peralatan sendiri-sendiri tanpa registrasi pusat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Memisahkan Failure Mode, Failure Mechanism, dan Failure Cause</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan kesalahan paling fatal dalam pencatatan kegagalan—yakni mencampur gejala, proses fisik, dan akar penyebab—serta cara memisahkannya secara tegas.</p>
  <details>
  <summary><h3>A. Tiga Pertanyaan Berbeda: Apa, Bagaimana Secara Fisik, dan Mengapa</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan tajam antara Failure Mode, Failure Mechanism, dan Failure Cause dalam setiap rekaman kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan satu narasi kerusakan lapangan bebas menjadi tiga kolom baku (Mode, Mechanism, Cause).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Failure Mode</em> (<strong>Apa</strong> yang tampak/gejala fungsi hilang): misal FTS, ELP, VIB, OHE</li>
    <li><em>Failure Mechanism</em> (<strong>Bagaimana</strong> kerusakan terjadi secara fisik/kimia): misal korosi, kelelahan, aus, kavitasi</li>
    <li><em>Failure Cause</em> (<strong>Mengapa</strong> mekanisme itu terjadi): misal salah pelumasan, desain tidak sesuai, kesalahan pasang</li>
    <li>Alasan dua kegagalan dengan <em>mode</em> sama sering membutuhkan tindakan pencegahan yang bertolak belakang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Mode kegagalan (<em>failure mode</em>); mekanisme kegagalan (<em>failure mechanism</em>); penyebab kegagalan (<em>failure cause</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca laporan teknisi. 2) Identifikasi kehilangan fungsi yang teramati → isi kolom Mode. 3) Identifikasi proses fisik pada komponen rusak → isi kolom Mechanism. 4) Identifikasi kondisi pemicu yang dapat dikendalikan → isi kolom Cause.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa air pendingin berhenti mendadak dengan genangan air di bawah rumah segel. Menurut ISO 14224:2016: <strong>Mode</strong> = ELP (<em>external leakage, process medium</em>); <strong>Mechanism</strong> = aus (<em>wear</em>) pada permukaan segel; <strong>Cause</strong> = pelumasan/aliran <em>seal flush</em> tidak memadai. Latihan: pisahkan kalimat "bantalan panas karena salah pasang" ke tiga lapisan tersebut. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Teknik pengujian laboratorium metalografi penentu mekanisme retak dibahas di Bidang 02 Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti utama struktur kode pada Bab 5 dan template Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan kata "bocor karena korosi karena salah pilih material" semuanya ke dalam satu kolom teks bebas.</p>
  </details>
  <details>
  <summary><h3>B. Katalog <em>Failure Mode</em> Standar (Gejala Teramati di Lapangan)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh <em>failure mode</em> lintas peralatan utama (pompa, motor, katup, kompresor) agar perekam memilih dari daftar tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kode <em>failure mode</em> yang tepat untuk lima skenario gangguan mesin umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode kegagalan kritis umum: FTS (gagal start), UST (berhenti tak terduga), ELP (bocor luar), INL (bocor dalam)</li>
    <li>Kode penurunan fungsi (<em>degraded</em>): LOW (keluaran rendah), VIB (getaran tinggi), OHE (terlalu panas), NOI (suara abnormal)</li>
    <li>Perbedaan status kegagalan kritis (<em>critical</em>), terdegradasi (<em>degraded</em>), dan insipien (<em>incipient</em>)</li>
    <li>Mengapa daftar <em>mode</em> harus spesifik terhadap kelas peralatan (misal katup vs motor)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat keparahan kegagalan (critical, degraded, incipient); daftar kode tertutup (<em>picklist</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Amati fungsi mana yang gagal atau menurun sebelum unit dibuka. 2) Pilih satu <em>mode</em> primer paling dominan. 3) Tambahkan kategori keparahan (<em>critical/degraded/incipient</em>) agar pemisahan waktu henti akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup pengaman yang merembes sedikit saat tekanan normal dicatat sebagai <strong>INL</strong> (bocor dalam) berstatus <em>degraded</em>, bukan UST (berhenti tak terduga) karena unit masih beroperasi. Latihan: tentukan kode <em>failure mode</em> paling tepat untuk (a) motor listrik gagal menyala saat tombol ditekan dan (b) kompresor trip otomatis akibat suhu oli tinggi. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun daftar ratusan kode lengkap semua sub-industri; fokus pada prinsip dan kode inti.</p>
  <h4>Keterkaitan</h4><p>Mendorong analisis <em>Pareto</em> frekuensi yang bersih di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kata samar seperti "rusak", "error", atau "bermasalah" sebagai <em>failure mode</em>.</p>
  </details>
  <details>
  <summary><h3>C. Katalog <em>Failure Mechanism</em> Fisik, Kimia, dan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan proses kerusakan dasar material/komponen agar insinyur dapat mengarahkan strategi deteksi dan pencegahan yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mekanisme kegagalan relevan dan mengaitkannya dengan metode pemantauan kondisi yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme mekanik: aus (<em>wear</em>), kelelahan (<em>fatigue</em>), deformasi, patah, kelonggaran, macet (<em>seizure</em>)</li>
    <li>Mekanisme kimia/material: korosi umum/sumuran, erosi, kavitasi, degradasi elastomer</li>
    <li>Mekanisme listrik/termal: hubung singkat, degradasi isolasi, panas berlebih (<em>overheating</em>), busur listrik</li>
    <li>Aturan pengisian "Belum Diketahui" (<em>Unknown</em>) jika bukti fisik belum diperiksa—jangan menebak!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme kerusakan (<em>damage mechanism</em>); pemantauan berbasis kondisi (<em>condition monitoring</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa foto atau komponen bekas yang gagal. 2) Cocokkan tanda visual dengan kategori mekanisme baku. 3) Bila komponen dibuang sebelum diperiksa, tandai UNK (<em>unknown</em>) agar statistik tidak tercemar tebakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kelelahan (<em>fatigue</em>) yang berawal di sudut tajam poros menghasilkan laju kerusakan bertambah seiring umur dan layak dipantau getaran/inspeksi retak, berbeda dari lonjakan beban mendadak (<em>overload</em>). Latihan: cocokkan mekanisme korosi, kavitasi, dan degradasi isolasi dengan masing-masing 1 gejala awalnya. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Penjelasan metalurgi mendalam tiap mekanisme korosi dan patah dibahas pada Buku 17 dan Buku 56.</p>
  <h4>Keterkaitan</h4><p>Menentukan pemilihan jenis tindakan pencegahan saat pembaruan FMEA di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memaksa teknisi memilih satu mekanisme tebakan demi menghindari kolom kosong sehingga statistik melenceng.</p>
  </details>
  <details>
  <summary><h3>D. Kategori <em>Failure Cause</em>: Desain, Fabrikasi, Operasi, dan Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pengelompokan akar penyebab ISO 14224:2016 agar organisasi melihat apakah masalah berasal dari desain, pemasangan, atau tata kelola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan penyebab kegagalan ke dalam kategori desain, fabrikasi/instalasi, operasi/pemeliharaan, atau manajemen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kategori Desain: salah spesifikasi material, kapasitas kurang, atau geometri rawan konsentrasi tegangan</li>
    <li>Kategori Fabrikasi/Instalasi: cacat las, salah pemasangan (<em>misalignment</em>), pengencangan kurang</li>
    <li>Kategori Operasi/Pemeliharaan: operasi di luar batas desain, pelumasan keliru, salah prosedur</li>
    <li>Kategori Manajemen: pelatihan kurang, jadwal PM tidak memadai, suku cadang substandar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kategori penyebab (<em>cause category</em>); kesalahan laten organisasi (<em>latent cause</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jangan berhenti di penyebab langsung "operator salah". 2) Telusuri apakah ada kesenjangan desain, pengadaan, atau prosedur kerja. 3) Tetapkan satu kategori penyebab utama dan (opsional) penyebab kontributor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua katup patah dalam sebulan karena baut <em>grade</em> rendah terpasang di fluida korosif; penyebab langsungnya adalah baut patah (mekanisme korosi tegangan), sedangkan penyebab <strong>manajemen/pengadaan</strong> adalah ketiadaan verifikasi material (<em>PMI</em>) pada barang masuk. Latihan: sebutkan perbedaan antara kategori <em>instalasi</em> dan <em>operasi</em>. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Teknik investigasi <em>5-Why</em> atau <em>Fault Tree</em> terinci dipelajari pada buku investigasi akar masalah terkait.</p>
  <h4>Keterkaitan</h4><p>Menopang analisis akar masalah lintas pabrik pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 80% rekaman penyebab pada label "<em>Human Error</em>" tanpa menelusuri celah prosedur atau desain.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Studi Kasus: Membedah Lima Insiden Nyata ke Tiga Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Memberikan contoh pemetaan konsisten lintas disiplin (mekanik, listrik, instrumen) untuk melatih keseragaman pengkodean tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkodekan tiga skenario gangguan pompa, kompresor, dan katup kontrol secara tepat tanpa mencampur lapisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh pompa: <em>ELP</em> → aus <em>seal face</em> → aliran <em>seal flush</em> tersumbat kerak</li>
    <li>Contoh motor: <em>UST</em> → hubung singkat belitan → masuknya uap air karena <em>gasket</em> kotak terminal rusak</li>
    <li>Contoh katup kontrol: <em>LOW</em> → erosi <em>trim</em> katup → operasi bukaan sangat kecil (<em>throttling</em> berat)</li>
    <li>Panduan diskusi singkat 15 menit mingguan untuk menyamakan persepsi antar-teknisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kalibrasi pengkodean (<em>coding calibration</em>); kesepakatan antar-penilai (<em>inter-rater agreement</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil 5 kasus acak bulan lalu. 2) Minta 3 insinyur mengkodekan Mode, Mechanism, dan Cause secara terpisah. 3) Bandingkan hasilnya dan sepakati definisi batas bila terjadi perbedaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam sesi kalibrasi, dua insinyur sepakat pada Mode = VIB, namun satu menulis <em>Cause = bearing wear</em> (padahal itu <em>Mechanism</em>) sementara satunya menulis <em>Cause = misalignment</em>. Diskusi singkat langsung memperbaiki konsistensi tim. Latihan: bedah kasus "<em>gearbox</em> macet karena oli bercampur air pendingin" ke 3 lapisan ISO 14224:2016. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan proses investigasi lapangan RCFA untuk kejadian kritikal.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan latihan langsung menuju perancangan <em>coding system</em> di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah melakukan sesi penyamaan persepsi kode antar-shift sehingga masing-masing grup punya kebiasaan berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perancangan Sistem Pengkodean (Coding System) Berstandar Terkendali</h2></summary>
<p><strong>Catatan:</strong> Merancang struktur kode pendek, mudah diingat, konsisten secara mesin, dan tahan uji untuk diadopsi di seluruh unit dan pabrik.</p>
  <details>
  <summary><h3>A. Prinsip Desain Kode yang Ramah Teknisi dan Ramah Analitik</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan ketelitian taksonomi dengan kecepatan pengisian agar teknisi lapangan benar-benar menggunakannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang aturan kode 3–4 huruf atau alfanumerik yang ringkas, bermakna, dan bebas karakter ambigu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari kode angka acak panjang seperti FM-88412 yang memaksa teknisi membuka buku manual terus</li>
    <li>Gunakan kode mnemonik ringkas seperti FTS (<em>Fail To Start</em>), ELP (<em>External Leakage</em>), VIB (<em>Vibration</em>)</li>
    <li>Batasi pilihan <em>dropdown</em> per kelas aset (ideal 8–15 kode paling umum, bukan 150 kode!)</li>
    <li>Selalu sediakan deskripsi bahasa Indonesia singkat tepat di sebelah kode pada layar input</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kode mnemonik (<em>mnemonic code</em>); panjang daftar pilihan (<em>picklist size</em>); kegunaan lapangan (<em>usability</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari kode baku ISO 14224:2016 yang paling sering muncul. 2) Susun dalam daftar pendek terurut berdasarkan frekuensi pemakaian. 3) Uji coba pengisian oleh 2–3 teknisi lapangan dan pangkas kode membingungkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti daftar 60 kode numerik tak bermakna menjadi 12 kode mnemonik dilengkapi deskripsi pendek meningkatkan tingkat kelengkapan pengisian data dari 42% menjadi 89% dalam 3 bulan. Latihan: susun 6 kode mnemonik ringkas untuk kerusakan paling sering pada kipas industri (<em>industrial fan</em>). (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Skema pengkodean akuntansi material ERP di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada template basis data Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membuat daftar ratusan kode terlalu mirip (misal "bocor kecil", "bocor tipis", "bocor ringan") yang memecah data.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Kode Gabungan: Kelas Aset, Sub-Unit, dan Kejadian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara merangkai identitas terpisah namun terhubung agar analisis <em>query</em> dapat dijalankan pada level mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun contoh skema tabel kode relasional sederhana antara tabel aset, <em>mode</em>, <em>mechanism</em>, dan <em>cause</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan menggabungkan seluruh informasi menjadi satu kode super panjang yang sulit difilter</li>
    <li>Simpan tiap dimensi pada kolom terpisah: Equipment_Class, Maintainable_Item, Mode_Code, Mech_Code, Cause_Code</li>
    <li>Kemudahan melakukan irisan data (<em>slice and dice</em>) seperti "semua ELP pada semua <em>seal</em> lintas pabrik"</li>
    <li>Kompatibilitas ekspor langsung ke Excel, Power BI, maupun skrip analitik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Skema terpisah (<em>normalized fields</em>); kunci asing (<em>foreign key</em>); analisis multidimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan kode menjadi minimal 5 kolom terstruktur. 2) Validasi setiap kolom hanya menerima nilai dari tabel kamus resmi. 3) Uji coba dengan 3 pertanyaan tren nyata (misal top 3 mekanisme pada pompa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan kolom terpisah, insinyur dapat langsung menghitung "berapa persen kegagalan ELP disebabkan oleh wear versus corrosion" hanya dengan satu <em>PivotTable</em> dalam 10 detik. Latihan: sebutkan kerugian utama jika Anda menggabungkan semua kode menjadi satu teks PUMP-SEAL-ELP-WEAR-ALIGN. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Optimasi basis data SQL skala besar di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menopang analitik tren pada Bab 10 dan <em>trending</em> antar-pabrik pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan beberapa kode dengan tanda hubung di satu sel spreadsheet sehingga sulit dihitung otomatis.</p>
  </details>
  <details>
  <summary><h3>C. Kode Gejala vs Kode Deteksi dan Metode Penemuan (<em>Detection Method</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kolom bagaimana kegagalan ditemukan agar organisasi dapat mengukur efektivitas inspeksi dan pemantauan kondisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan daftar kode metode deteksi untuk membedakan temuan inspeksi rutin dari kerusakan mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kode deteksi: PM (inspeksi preventif), CBM (getaran/termografi/oli), OP (keluhan operator), ALM (alarm otomatis), BD (rusak mendadak)</li>
    <li>Manfaat analitik: mengukur seberapa besar proporsi kegagalan tertangkap <strong>sebelum</strong> menjadi <em>breakdown</em></li>
    <li>Hubungan metode deteksi dengan biaya perbaikan dan keselamatan</li>
    <li>Penggabungan data deteksi dengan status keparahan (<em>critical/degraded/incipient</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Metode deteksi (<em>detection method</em>); rasio tangkapan proaktif (<em>proactive catch rate</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tambahkan satu kolom <em>dropdown</em> wajib berisi 5–8 metode deteksi baku. 2) Pastikan operator memilih BD jika alat sudah berhenti total tanpa peringatan. 3) Pantau tren kenaikan rasio CBM+PM tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah pabrik memasang sensor getaran nirkabel pada motor kipas, proporsi kegagalan bantalan yang ditemukan via CBM naik dari 15% ke 68% sementara BD mendadak anjlok. Latihan: sebutkan satu alasan mengapa memisahkan kode OP dan CBM penting untuk mengevaluasi investasi alat prediktif. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Prosedur teknis analisis spektrum getaran atau termografi berada di rumpun Pemeliharaan Prediktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan KPI kinerja pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menandai perbaikan korektif darurat sebagai PM hanya demi mempercantik persentase kepatuhan jadwal preventif.</p>
  </details>
  <details>
  <summary><h3>D. Kode Konsekuensi: Keselamatan, Lingkungan, dan Dampak Operasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan skala pengkodean dampak kejadian agar kegagalan kecil berfrekuensi tinggi dapat dibedakan dari kegagalan berisiko tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun skala konsekuensi 1–4 ringkas untuk kolom dampak pada basis data kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak produksi: tidak berhenti, penurunan laju, henti satu lini, henti seluruh pabrik</li>
    <li>Dampak keselamatan &amp; lingkungan: tidak ada, <em>near miss</em>, cedera/tumpahan kecil, insiden besar</li>
    <li>Menghindari percampuran estimasi biaya rupiah/dolar di kolom kategori risiko</li>
    <li>Kegunaan pengkodean konsekuensi dalam pemeringkatan prioritas <em>lessons learned</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat konsekuensi (<em>consequence class</em>); dampak K3L; dampak operasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Definisikan kriteria jelas untuk setiap tingkat 1–4 (misal durasi henti jam atau kehilangan volume produksi). 2) Isi dampak <strong>aktual</strong> dan opsional dampak <strong>potensi terburuk</strong> (<em>potential severity</em>). 3) Gunakan untuk memprioritaskan kasus yang wajib dibuat <em>lessons learned</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran minyak pelumas kecil di lantai bersih masuk konsekuensi aktual level 1, tetapi kebocoran uap panas bertekanan tinggi di dekat jalur jalan masuk potensi bahaya level 4 meski kebetulan tidak ada orang lewat. Latihan: sebutkan dua manfaat mencatat dampak <em>aktual</em> sekaligus <em>potensi</em>. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS)).</p>
  <h4>Batas Cakupan</h4><p>Matriks penilaian risiko keselamatan korporasi (SMK3) dikelola di Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menopang prioritas investigasi pada Bab 10 (<em>Jack-Knife Diagram</em>) dan Bab 16 (<em>FRB</em>).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kejadian berulang berpotensi bahaya tinggi hanya karena selama ini belum menimbulkan cedera.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan Kode Versi, Pemetaan Historis, dan Larangan Menghapus Kode</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan protokol pemeliharaan kamus kode jangka panjang agar data 5–10 tahun lalu tetap valid dan dapat dihitung bersama data baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan <em>soft-deprecate</em> (penonaktifan halus) saat sebuah kode lama perlu diganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan keras menghapus atau menimpa arti kode yang sudah pernah dipakai pada rekaman historis</li>
    <li>Prosedur penonaktifan: tandai INACTIVE agar tidak muncul di <em>dropdown</em> baru namun tetap terbaca di laporan lama</li>
    <li>Pencatatan tabel pemetaan (old_code → new_code) beserta tanggal efektif perubahan</li>
    <li>Pencadangan berkala salinan kamus kode (<em>version control</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penonaktifan halus (<em>soft deprecation</em>); tabel pemetaan historis (<em>crosswalk table</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Saat mengubah nama/arti kode, kunci kode lama sebagai nonaktif. 2) Buat kode baru terpisah dan catat relasinya di tabel pemetaan. 3) Tambahkan catatan kaki tanggal perubahan pada grafik tren jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengubah arti kode LK dari "bocor eksternal cairan" menjadi "bocor semua jenis termasuk gas" akan merusak konsistensi tren 4 tahun sebelumnya—seharusnya dibuat kode baru ELG untuk gas. Latihan: jelaskan langkah yang benar jika suatu kode lama dianggap terlalu umum dan perlu dipecah menjadi dua. (Sumber: ISO 55001:2024, Asset management system — Requirements; ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Manajemen skema basis data migrasi TI lanjutan berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola taksonomi Subbab 3E dan audit data Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris kode lama dari tabel referensi sehingga laporan lama berubah menjadi #N/A atau kosong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Template Basis Data Kegagalan dan Struktur Atribut Wajib</h2></summary>
<p><strong>Catatan:</strong> Menjabarkan desain tabel rekaman kegagalan yang operasional, membedakan kolom wajib versus opsional, dan menyiapkan template lintas kelas aset.</p>
  <details>
  <summary><h3>A. Anatomi Minimum Satu Rekaman Kejadian Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan 12–15 kolom inti yang wajib ada pada setiap entri basis data agar cukup lengkap untuk analisis namun tetap cepat diisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur lembar isian kejadian kegagalan lengkap yang siap dipakai oleh tim rekayasa keandalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok Identitas: ID rekaman, tanggal/jam kejadian, ID lokasi fungsional, nomor seri, kelas aset</li>
    <li>Kelompok Klasifikasi: <em>maintainable item</em>, kode Mode, kode Mechanism, kode Cause, metode deteksi</li>
    <li>Kelompok Dampak: status keparahan, durasi henti (<em>downtime</em>), konsekuensi K3L/produksi</li>
    <li>Kelompok Pembelajaran: ringkasan faktual singkat, tautan bukti foto/laporan, status verifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Atribut wajib (<em>mandatory fields</em>); tautan bukti (<em>evidence link</em>); durasi henti aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat tabel datar (<em>flat table</em>) tanpa penggabungan sel (<em>merge cells</em>). 2) Tandai kolom wajib dengan validasi daftar pilihan tertutup. 3) Tambahkan kolom tautan URL ke folder foto/dokumen investigasi agar ukuran tabel tetap ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu baris rekaman lengkap memuat tanggal 2026-10-12, P-204A, Mechanical Seal, ELP, Wear, Improper Lubrication, CBM, Degraded, 6 jam, dan tautan foto <em>seal face</em> aus. Latihan: sebutkan dua kolom yang paling sering dilupakan tim namun krusial untuk analisis tren. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan perangkat lunak basis data atau platform BI perusahaan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi penyusunan template kelas aset spesifik pada Subbab 6B–C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sel gabungan (<em>merged cells</em>) di spreadsheet sehingga fitur filter dan grafik otomatis rusak.</p>
  </details>
  <details>
  <summary><h3>B. Template Khusus Peralatan Berputar (<em>Rotating Equipment</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan atribut kontekstual tambahan untuk pompa, kompresor, turbin, kipas, dan motor listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan 5 atribut operasi spesifik yang krusial pada template kegagalan pompa sentrifugal dan motor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Atribut operasi saat kejadian: putaran (rpm), laju alir terhadap BEP, tekanan isap/keluar, suhu bantalan</li>
    <li>Atribut pelumasan: jenis oli/gemuk, interval penggantian terakhir, hasil analisis oli terbaru</li>
    <li>Atribut penyegelan: rencana aliran <em>seal flush</em> (misal API Plan 11/53), tipe material <em>seal face</em></li>
    <li>Tautan tren getaran terakhir (nilai mm/s RMS) sebelum kegagalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Titik efisiensi terbaik BEP (<em>Best Efficiency Point</em>); nilai getaran RMS [mm/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih subset atribut yang benar-benar membedakan akar masalah peralatan berputar. 2) Catat kondisi operasi <strong>sesaat sebelum</strong> gagal (bukan hanya angka <em>nameplate</em> desain). 3) Tautkan hasil analisis oli atau spektrum getaran bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa sentrifugal yang berulang kali rusak bantalan ternyata beroperasi terus-menerus pada 35% laju alir BEP—informasi ini tidak terlihat jika template hanya mencatat rpm desain di <em>nameplate</em>. Latihan: sebutkan tiga atribut tambahan yang relevan khusus untuk motor listrik tegangan menengah. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; OREDA Handbook (6th ed., 2015), Offshore Reliability Data Handbook, DNV/SINTEF).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hidrolika pompa dan desain <em>mechanical seal</em> dibahas di cabang Konversi Energi/Konstruksi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan fleksibel ISO 14224 pada aset paling umum pabrik.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyimpan angka desain <em>nameplate</em> tanpa mencatat kondisi operasi aktual ketika kerusakan terjadi.</p>
  </details>
  <details>
  <summary><h3>C. Template Khusus Peralatan Statis dan Perpipaan</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan atribut kontekstual bagi bejana tekan, penukar kalor, tangki, dan pipa proses yang dominan oleh mekanisme degradasi lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kolom tambahan untuk mencatat riwayat ketebalan dinding dan lingkungan kimia pada peralatan statis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Atribut fluida &amp; lingkungan: komposisi media, suhu operasi, tekanan, pH, ada/tidaknya air atau klorida</li>
    <li>Atribut inspeksi ketebalan: laju korosi terukur (mm/tahun), sisa umur (<em>remaining life</em>), lokasi <em>dead leg</em></li>
    <li>Tipe perlindungan: pelapisan (<em>coating</em>), proteksi katodik, inhibitor korosi, atau isolasi termal (CUI)</li>
    <li>Identitas material (grade baja/paduan) dan riwayat pengelasan atau perbaikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju korosi CR [mm/tahun]; korosi bawah isolasi CUI (<em>Corrosion Under Insulation</em>); <em>dead leg</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat parameter kimia dan suhu aktual di zona kerusakan. 2) Lampirkan sketsa lokasi titik korosi (misal pukul 6 bawah pipa atau sambungan las). 3) Catat hasil inspeksi NDT terakhir sebagai pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua insiden kebocoran pipa baja karbon sama-sama terjadi di bawah isolasi basah pada rentang suhu 60–120 °C; mencatat atribut isolasi dan suhu langsung mengungkap pola CUI lintas unit. Latihan: sebutkan dua atribut paling penting untuk template kegagalan tabung <em>heat exchanger</em>. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Metode uji NDT radiografi/ultrasonik dibahas terpisah pada Bidang 02 (Buku 49).</p>
  <h4>Keterkaitan</h4><p>Melengkapi cakupan peralatan proses statis di samping aset berputar.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencatat posisi orientasi kebocoran pada pipa (misal dasar pipa vs atas pipa) sehingga mekanisme sulit dipastikan.</p>
  </details>
  <details>
  <summary><h3>D. Template Khusus Katup, Instrumentasi, dan Peralatan Pengaman</h3></summary>
  <p><strong>Catatan:</strong> Menangani sifat operasi <em>on-demand</em> pada katup pengaman (PSV), <em>shutdown valve</em>, dan sensor kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan atribut kegagalan yang ditemukan saat pengujian berkala (<em>proof test</em>) dibanding saat tuntutan darurat nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenis kejadian: <em>fail on demand</em>, <em>spurious trip</em> (salah picu), atau gagal saat <em>proof test</em></li>
    <li>Atribut kalibrasi: tanggal kalibrasi terakhir, nilai <em>set pressure</em> vs <em>actual lift pressure</em></li>
    <li>Atribut lingkungan: fouling, pembekuan, korosi pegas, atau kebocoran udara instrumen</li>
    <li>Pencatatan interval pengujian pembuktian (<em>proof test interval</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan saat tuntutan (<em>fail on demand</em>); <em>spurious trip</em>; <em>proof test</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat apakah katup/sensor diuji secara rutin (<em>demand</em>) atau dipicu proses nyata. 2) Dokumentasikan nilai aktual sebelum disetel ulang (<em>as-found</em>). 3) Hitung rasio keberhasilan terhadap jumlah total pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga dari sepuluh katup pengaman (PSV) gagal membuka pada batas toleransi saat uji tahunan (<em>as-found</em> macet akibat kerak proses)—mencatat data <em>proof test</em> memungkinkan penyesuaian interval inspeksi berbasis bukti. Latihan: mengapa data <em>as-found</em> wajib disimpan sebelum katup dibersihkan dan diuji ulang? (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; OREDA Handbook (6th ed., 2015), Offshore Reliability Data Handbook, DNV/SINTEF).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tingkat integritas keselamatan (SIL/PFDavg) penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum seluruh aset mekanikal dan instrumen kritis.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat bahwa katup sudah lulus uji <em>as-left</em> setelah dibersihkan, sehingga kegagalan awal <em>as-found</em> hilang dari riwayat.</p>
  </details>
  <details>
  <summary><h3>E. Menyimpan Konteks Operasi dan Bukti Visual (Foto &amp; Sketsa)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar melampirkan foto bertanda skala dan sketsa posisi agar pengetahuan tetap jelas terbaca lima tahun kemudian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun standar minimum 3 foto dokumentasi kegagalan untuk diunggah ke tautan basis data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Foto 1 (<em>wide shot</em>): konteks lokasi keseluruhan aset dan lingkungan sekitar</li>
    <li>Foto 2 (<em>medium shot</em>): komponen gagal di posisinya sebelum dibersihkan/dibongkar</li>
    <li>Foto 3 (<em>close-up</em> dengan skala penggaris): detail permukaan patah, aus, korosi, atau cacat</li>
    <li>Larangan menaruh file gambar ukuran raksasa langsung di dalam file spreadsheet (gunakan tautan folder terindeks)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konteks visual (<em>visual context</em>); <em>as-failed condition</em>; resolusi dokumentasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Foto komponen sesaat setelah dibuka <strong>sebelum</strong> dicuci atau diamplas. 2) Sertakan penggaris atau objek skala dikenal. 3) Simpan dengan nama file sesuai ID_Rekaman_Foto1.jpg dan tautkan ke baris tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: foto jarak dekat bantalan tanpa konteks lokasi gagal menunjukkan apakah gemuk pelumas sudah bocor keluar ke lantai atau berubah warna hitam terbakar akibat panas berlebih. Latihan: sebutkan dua alasan mengapa foto sebelum pembersihan jauh lebih bernilai daripada foto setelah komponen dicuci solar. (Sumber: MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS); ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Teknik makrofotografi laboratorium dan mikroskop elektron dibahas di Buku 50 dan Buku 51.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterlacakan bukti bagi penulisan <em>lessons learned</em> di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 50 foto tanpa keterangan maupun penunjuk arah di satu folder generik bernama "Foto Rusak".</p>
  </details>
  <details>
  <summary><h3>F. Pemisahan Data Mentah Terverifikasi vs Hipotesis Sementara</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kebersihan analisis dengan menandai status validitas setiap rekaman (Draft, Verified, Closed).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang alur status verifikasi dua langkah agar data yang belum pasti tidak mencemari grafik tren manajemen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Status Draft / Open: laporan awal lapangan, penyebab mungkin masih berupa dugaan sementara</li>
    <li>Status Verified: kode telah diperiksa oleh insinyur keandalan dan didukung bukti fisik/data</li>
    <li>Status Closed / Approved: seluruh pelajaran kunci telah divalidasi dan disetujui untuk dibagikan</li>
    <li>Penyaringan otomatis dasbor agar tren <em>cause</em> hanya menghitung rekaman berstatus Verified/Closed</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Status validitas rekaman; tahap tinjauan insinyur keandalan (<em>engineering gatekeeping</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Wajibkan pengisi lapangan memberi status awal Draft. 2) Jadwalkan tinjauan mingguan insinyur keandalan (5–10 menit per kasus) untuk memvalidasi kode dan mengubah ke Verified. 3) Kunci rekaman Closed agar tidak berubah tanpa riwayat revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan awal menduga motor trip karena "beban berlebih", namun setelah diuji <em>megger</em> dua hari kemudian ternyata isolasi stator retak akibat kelembapan; pemisahan status Draft mencegah statistik salah catat. Latihan: jelaskan risiko jika dasbor bulanan langsung menghitung semua entri Draft tanpa verifikasi. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme otorisasi tanda tangan persetujuan tindakan perbaikan dijelaskan di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menjadi mekanisme pengaman utama pada audit mutu data Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua pengguna mengedit ulang rekaman tahun lalu tanpa pencatatan siapa yang mengubah dan alasannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tata Kelola Kualitas Data, Audit Masukan, dan Pemberantasan Free Text</h2></summary>
<p><strong>Catatan:</strong> Menjaga agar basis pengetahuan tidak berubah menjadi tempat sampah teks bebas yang tidak bisa dihitung, melalui validasi otomatis dan audit sampel berkala.</p>
  <details>
  <summary><h3>A. Bahaya <em>Free Text</em> dan Strategi Kolom Terstruktur Plus Narasi Pendek</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana variasi ejaan dan kalimat bebas menghancurkan akurasi <em>counting</em> statistik kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah formulir berbasis paragraf bebas menjadi kombinasi <em>dropdown</em> wajib dan satu kotak narasi kontekstual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh nyata kehancuran <em>free text</em>: "seal bcor", "bocor ms", "rembes seal", "ganti seal" tidak terbaca sebagai satu kelas</li>
    <li>Pola hibrida terbaik: kolom terkendali (Mode, Mech, Cause) untuk dihitung + satu kolom narasi untuk konteks unik</li>
    <li>Kewajiban membatasi panjang narasi (misal 2–4 kalimat fakta singkat)</li>
    <li>Pemanfaatan <em>smart lookup</em> untuk membantu teknisi mencari istilah yang benar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Data terstruktur (<em>structured data</em>); data teks bebas (<em>free text</em>); anomali ejaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi kolom mana yang ingin dihitung dalam grafik tren—ubah seluruhnya menjadi daftar pilihan tertutup. 2) Sisakan satu kolom Ringkasan Faktual untuk rincian yang tidak tertangkap kode. 3) Hapus duplikasi narasi panjang di kolom kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 120 tiket perbaikan pompa, ditemukan 19 variasi penulisan berbeda untuk gejala kebocoran segel; setelah dikunci dengan daftar tertutup ELP, penghitungan frekuensi menjadi instan dan 100% konsisten. Latihan: ubah tiga kalimat teks bebas di log harian Anda menjadi kode + satu ringkasan 15 kata. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Teknik pemrosesan bahasa alami (<em>NLP/AI</em>) untuk menambang arsip teks lama hanya disinggung sebagai opsi transisi.</p>
  <h4>Keterkaitan</h4><p>Menjamin reliabilitas <em>trending</em> pada Bab 10–11.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kolom narasi sama sekali sehingga nuansa teknis penting di balik kejadian unik ikut hilang.</p>
  </details>
  <details>
  <summary><h3>B. Lima Dimensi Kualitas Data Keandalan (ISO 55001:2024 Klausul 7.6)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur mutu basis data kegagalan menggunakan indikator objektif: kelengkapan, akurasi, konsistensi, ketepatan waktu, dan keunikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung skor kualitas data bulanan untuk 100 rekaman kejadian kegagalan terakhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan (<em>completeness</em>): persentase kolom wajib terisi tanpa tanda N/A malas</li>
    <li>Akurasi (<em>accuracy</em>): kesesuaian kode yang dipilih terhadap bukti lapangan/foto</li>
    <li>Konsistensi (<em>consistency</em>): keselarasan tanggal, durasi henti, dan aturan batas aset</li>
    <li>Ketepatan waktu (<em>timeliness</em>) dan keunikan (<em>uniqueness</em> / bebas tiket ganda)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Skor kualitas data DQ [%]; duplikasi rekaman (<em>duplicate entry</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa 100% kelengkapan dan keunikan secara otomatis lewat rumus spreadsheet. 2) Ambil sampel acak 10–15% rekaman per bulan untuk diperiksa akurasinya terhadap bukti. 3) Hitung skor gabungan dan laporkan saat rapat keandalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 40 rekaman bulan ini, 36 memiliki kolom wajib lengkap (90%), 2 merupakan duplikasi insiden yang sama (95% unik), dan 3 memiliki kode mekanisme keliru saat dicek ulang foto (92% akurat). Latihan: sebutkan satu cara otomatis mendeteksi duplikasi kejadian kegagalan di tabel. (Sumber: ISO 55001:2024, Asset management system — Requirements; ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Standar kualitas data korporasi menyeluruh (ISO 8000) berada di luar fokus praktis buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi metrik kesehatan sistem pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap basis data sudah sehat hanya karena jumlah barisnya terus bertambah setiap bulan.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Otomatis Saat Pengisian (<em>Input Validation Rules</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan pagar pengaman logika sederhana agar kesalahan ketik tanggal, durasi negatif, atau kode tak cocok dicegah sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang 5 aturan validasi logika dasar untuk diterapkan pada formulir atau spreadsheet basis data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanggal perbaikan selesai tidak boleh lebih awal dari tanggal kejadian mulai</li>
    <li>Durasi <em>downtime</em> tidak boleh bernilai negatif atau melebihi selisih waktu kejadian tanpa penjelasan</li>
    <li>Aturan <em>conditional</em>: jika Mode = ELP dan Status = Critical, kolom foto &amp; <em>Cause</em> wajib diisi</li>
    <li>Pencegahan kode yatim (<em>orphan code</em>) dengan membatasi input hanya dari daftar referensi aktif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan validasi masukan (<em>validation rules</em>); pengecekan logika (<em>sanity check</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan <em>Data Validation</em> daftar tertutup pada semua kolom kode. 2) Pasang peringatan batas wajar angka jam henti (misal di atas 720 jam otomatis diberi tanda kuning). 3) Uji coba formulir dengan memasukkan data salah sengaja untuk memastikan peringatan aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu kesalahan ketik tahun (2025 alih-alih 2026) menghasilkan <em>downtime</em> tercatat 8.760 jam yang langsung menghancurkan grafik rata-rata <em>MTBF</em> seluruh pabrik—aturan validasi batas jam langsung menangkapnya. Latihan: tuliskan satu aturan <em>conditional validation</em> yang relevan untuk kasus insiden berstatus Critical. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka aplikasi web kustom berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menurunkan beban koreksi manual pada audit bulanan Subbab 7D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pengguna menyalin-tempel teks bebas (<em>copy-paste override</em>) sehingga mematikan aturan validasi.</p>
  </details>
  <details>
  <summary><h3>D. Audit Sampel Bulanan dan Siklus Umpan Balik ke Pengisi Data</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara melakukan peninjauan kualitas data 30 menit per bulan secara konstruktif agar mutu masukan terus meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan audit sampel 10 rekaman acak dan menyusun umpan balik korektif tanpa menyalahkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil sampel acak proporsional lintas departemen dan shift kerja</li>
    <li>Periksa keselarasan Mode / Mechanism / Cause terhadap ringkasan faktual dan foto</li>
    <li>Berikan contoh konkret perbaikan (<em>before-after</em>) saat <em>briefing</em> pagi mingguan</li>
    <li>Apresiasi regu atau teknisi yang konsisten menghasilkan rekaman berkualitas tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Audit sampel acak (<em>random sampling audit</em>); umpan balik positif konstruktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tarik 10 baris acak dari bulan berjalan. 2) Tandai kesalahan paling umum (maksimal 2–3 pola). 3) Bahas singkat contoh anonim (<em>before-after</em>) dalam rapat tim selama 10 menit dan perbaiki baris sumbernya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam audit sampel, 4 dari 10 entri menulis <em>Cause = wear</em> padahal <em>wear</em> adalah <em>Mechanism</em>; menampilkan satu tabel <em>before-after</em> sederhana langsung memangkas kesalahan tersebut pada bulan berikutnya. Latihan: sebutkan dua cara menjaga agar audit data tidak terasa seperti pencarian kesalahan pribadi oleh teknisi. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Audit kepatuhan sistem manajemen formal K3 dibahas di Buku 62.</p>
  <h4>Keterkaitan</h4><p>Mendukung budaya belajar yang sehat pada Bab 13 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki kode salah secara diam-diam di kantor tanpa pernah memberi tahu teknisi agar tidak mengulanginya.</p>
  </details>
  <details>
  <summary><h3>E. Membersihkan Arsip Data Lama (<em>Legacy Data Migration</em>) Secara Realistis</h3></summary>
  <p><strong>Catatan:</strong> Memberikan strategi pragmatis saat organisasi memiliki tumpukan data lama berantakan 3–5 tahun yang ingin dimanfaatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan data lama layak dibersihkan (<em>clean-up</em>), diarsipkan sebagai referensi pasif, atau cukup dikodekan ulang untuk aset kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis: jangan buang waktu berbulan-bulan mengodekan ulang 10.000 baris gangguan kecil lama</li>
    <li>Strategi 3 lapis: (1) kunci data baru mulai tanggal <em>go-live</em> 100% baku; (2) bersihkan hanya histori 2–3 tahun terakhir untuk 20% aset kritis; (3) biarkan sisanya sebagai arsip pencarian teks</li>
    <li>Penandaan bendera Legacy_Flag agar data lama dibedakan dengan jelas dari data bersih tervalidasi</li>
    <li>Validasi hasil migrasi menggunakan cek total hitungan baris dan total jam henti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Data warisan (<em>legacy data</em>); tanggal pemotongan standar (<em>cut-over date</em>); pemetaan ulang (<em>re-coding</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan tanggal <em>cut-over</em> mulai berlaku standar baru. 2) Prioritaskan pembersihan manual hanya pada kejadian berdampak besar (Critical atau <em>downtime</em> di atas 4 jam) di aset utama. 3) Simpan salinan utuh arsip asli sebagai cadangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim memilih tidak membersihkan 8.000 tiket ringan tahun 2021–2023, melainkan hanya mengodekan ulang 180 kegagalan besar aset kritis—menghemat 80% waktu persiapan sambil tetap memperoleh riwayat tren awal yang tajam. Latihan: sebutkan satu kriteria objektif memilih baris data lama mana yang wajib dikodekan ulang. (Sumber: ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Teknologi migrasi <em>ETL</em> berskala besar dikelola tim TI perusahaan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi implementasi bertahap pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menunda peluncuran sistem pengkodean baru selama satu tahun hanya karena menunggu data masa lalu bersih 100%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Data Populasi, Eksposur Operasi, dan Penyebut Perhitungan Laju Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan kesalahan paling sering dalam perbandingan keandalan—yakni menghitung jumlah kegagalan tanpa membagi terhadap jumlah aset dan jam operasi.</p>
  <details>
  <summary><h3>A. Mengapa Jumlah Kegagalan Saja Menyesatkan Tanpa Data Eksposur</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan besar antara hitungan mentah (<em>raw count</em>) dan laju kegagalan terstandar (<em>failure rate</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan laju kegagalan dua pabrik dengan jumlah pompa berbeda secara adil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep pembilang (jumlah kegagalan) versus penyebut (jumlah unit × jam operasi/kalender)</li>
    <li>Rumus dasar laju kegagalan: λ = n / T_exp (umumnya dinyatakan per 10^6 jam atau per unit-tahun)</li>
    <li>Mengapa pabrik besar dengan 50 pompa pasti tampak memiliki lebih banyak kejadian rusak dibanding pabrik kecil dengan 5 pompa</li>
    <li>Perbedaan <strong>jam kalender</strong> vs <strong>jam operasi aktif</strong> (<em>operating hours</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Eksposur operasi T_exp [jam atau unit-tahun]; laju kegagalan λ [kegagalan / 10^6 jam]; <em>normalized metric</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah kegagalan n dalam periode pengamatan. 2) Hitung total waktu eksposur T_exp = Σ (jam aktif tiap unit). 3) Bagi λ = n / T_exp dan kalikan faktor skala (10^6 atau 8.760 jam/tahun) agar mudah dibandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik A mencatat <strong>8 kegagalan</strong> dari <strong>40 pompa</strong> (masing-masing 8.000 jam operasi → T_exp = 320.000 jam), sedangkan Pabrik B mencatat <strong>3 kegagalan</strong> dari <strong>5 pompa</strong> (T_exp = 40.000 jam). Maka λ_A = 8/320.000 = 25,0 per 10^6 jam, sedangkan λ_B = 3/40.000 = 75,0 per 10^6 jam—Pabrik B ternyata <strong>3 kali lebih buruk</strong>! Latihan: hitung laju kegagalan per unit-tahun bila 20 kompresor mencatat 6 kegagalan dalam 1 tahun penuh. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; OREDA Handbook (6th ed., 2015), Offshore Reliability Data Handbook, DNV/SINTEF).</p>
  <h4>Batas Cakupan</h4><p>Estimasi interval kepercayaan statistik Poisson/Chi-kuadrat mendalam dibahas di rekayasa keandalan kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Fondasi utama <em>benchmarking</em> antar-pabrik yang adil pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memarahi manajer Pabrik A karena memiliki 8 kegagalan sementara memuji Pabrik B dengan 3 kegagalan tanpa mengecek jumlah populasinya.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Kegagalan Berbasis Waktu Operasi vs Berbasis Tuntutan (<em>Demand</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan penyebut harus berupa jam operasi, jam siaga (<em>standby</em>), atau jumlah siklus mulai/tuntutan (<em>demands</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis penyebut eksposur yang tepat untuk pompa kontinu, katup pengaman, dan pemutus arus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aset beroperasi kontinu (pompa proses, kompresor): penyebut = <strong>jam operasi aktual</strong></li>
    <li>Aset siaga pasif (pompa pemadam, katup pengaman PSV): penyebut = <strong>jam siaga</strong> atau <strong>jumlah uji/tuntutan (demands)</strong></li>
    <li>Aset beroperasi siklik (katup blok sering buka-tutup, <em>press</em> cetak): penyebut = <strong>jumlah siklus</strong></li>
    <li>Risiko mencampur jam <em>standby</em> pompa cadangan ke dalam perhitungan pompa kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas gagal saat tuntutan PFD = n_gagal / N_tuntutan; jumlah siklus (<em>cycles</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi profil pemakaian utama kelas peralatan (kontinu, siaga, atau siklik). 2) Catat jenis penyebut yang sesuai pada metadata kelas aset. 3) Gunakan satu satuan konsisten saat membandingkan unit sejenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 50 <em>shut-off valve</em> masing-masing diuji 2 kali setahun (100 demands) dan gagal menutup 3 kali → tingkat gagal saat tuntutan adalah 3 / 100 = 0,03 (3%), bukan dihitung terhadap jam kalender. Latihan: pilih jenis penyebut terbaik untuk (a) kipas <em>cooling tower</em> jalan 24/7 dan (b) generator cadangan darurat. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; OREDA Handbook (6th ed., 2015), Offshore Reliability Data Handbook, DNV/SINTEF).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan lanjutan <em>PFDavg</em> dengan koreksi <em>common cause</em> berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi data pengamatan peralatan <em>on-demand</em> pada Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung <em>MTBF</em> generator darurat memakai 8.760 jam/tahun padahal mesin hanya menyala 40 jam/tahun.</p>
  </details>
  <details>
  <summary><h3>C. Mengumpulkan Daftar Populasi Aset (<em>Asset Register Snapshot</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga akurasi jumlah populasi aktif dari tahun ke tahun akibat penambahan aset baru, modifikasi, atau pembongkaran (<em>decommissioning</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun <em>snapshot</em> populasi aset per kuartal untuk memastikan penyebut perhitungan tidak usang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa jumlah pompa di lapangan kerap berbeda dari daftar inventaris akuntansi</li>
    <li>Pencatatan tanggal mulai operasi (<em>commissioning</em>) dan tanggal pensiun (<em>decommissioning</em>)</li>
    <li>Memasukkan unit yang mengalami nol kegagalan (<strong>surviving population</strong>) ke dalam perhitungan penyebut!</li>
    <li>Mengatasi bias <em>survivorship</em> bila hanya mencatat unit yang pernah rusak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Populasi bertahan (<em>surviving population</em>); bias hanya mencatat unit rusak (<em>zero-failure bias</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil <em>snapshot</em> populasi aktif setiap akhir kuartal (termasuk unit yang <strong>tidak pernah rusak</strong>). 2) Cocokkan jumlah unit per kelas aset dengan tim operasi lapangan. 3) Hitung eksposur proporsional untuk unit yang baru masuk di tengah tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pabrik memiliki 30 motor listrik sejenis namun hanya 4 yang pernah masuk daftar kegagalan, menghitung rata-rata laju kegagalan hanya dari 4 motor tersebut akan melebih-lebihkan tingkat kerusakan sebesar <strong>7,5 kali lipat</strong>! Latihan: jelaskan mengapa aset tanpa riwayat kegagalan justru sangat penting bagi keakuratan basis data. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Rekonsiliasi nilai buku depresiasi aset finansial dikelola bagian akuntansi.</p>
  <h4>Keterkaitan</h4><p>Menopang validitas angka <em>MTBF</em> pada Bab 10 dan KPI Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya mendaftarkan peralatan yang sedang rusak ke dalam basis data tanpa mencatat total populasi aset sejenis yang sehat.</p>
  </details>
  <details>
  <summary><h3>D. Menangani <em>Zero-Failure</em> dan Sampel Kecil (<em>Small Sample Size</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kehati-hatian menarik kesimpulan dari satu atau nol kejadian kegagalan pada populasi sedikit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan suatu tren perbedaan antar-pabrik bermakna nyata versus sekadar kebetulan statistik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 1 kegagalan di Pabrik A vs 0 kegagalan di Pabrik B pada 3 unit saja belum membuktikan Pabrik B lebih unggul</li>
    <li>Penggabungan data (<em>pooling</em>) lintas pabrik untuk menaikkan total eksposur bagi aset langka</li>
    <li>Transparansi pelaporan: selalu tampilkan <strong>n / T_exp</strong> di samping rasio persentase atau MTBF</li>
    <li>Peringatan terhadap perubahan grafik tajam akibat sampel penyebut sangat kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ukuran sampel kecil; penggabungan populasi (<em>data pooling</em>); tampilan konteks n / T_exp.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tampilkan selalu nilai n (jumlah kejadian) tepat di sebelah grafik laju kegagalan. 2) Beri label catatan peringatan bila n kurang dari 5. 3) Gabungkan populasi aset sejenis lintas pabrik bila ingin menilai keandalan suatu desain langka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyatakan "tingkat gagal naik 100%" padahal hanya berubah dari <strong>1 menjadi 2 kejadian</strong> dalam satu tahun menimbulkan kepanikan tak berdasar. Menyajikan angka aktual 1 → 2 kejadian pada 50 unit memberi gambaran jauh lebih jujur. Latihan: sebutkan satu alasan kuat mengapa <em>data pooling</em> lintas pabrik sangat bermanfaat bagi komponen berkeandalan tinggi. (Sumber: OREDA Handbook (6th ed., 2015), Offshore Reliability Data Handbook, DNV/SINTEF; ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Uji hipotesis statistik parametrik (<em>Weibull</em> dua sampel) berada pada buku analisis keandalan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah tafsir grafik pada rapat tinjauan <em>antarplant</em> Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan persentase perubahan laju kegagalan tanpa menyertakan jumlah kejadian aktual dan ukuran populasi.</p>
  </details>
  <details>
  <summary><h3>E. Data Censored (<em>Right-Censored</em>) pada Analisis Umur Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep data tersensor kanan bagi komponen yang masih hidup hingga akhir periode amatan atau diganti preventif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan status Failure versus Suspension / Censored saat merekam penggantian komponen di basis data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti penggantian preventif sebelum rusak: komponen <strong>disuspensi</strong> (<em>right-censored</em>), bukan <em>failed</em></li>
    <li>Mengapa membuang data unit yang belum rusak meremehkan umur pakai sebenarnya</li>
    <li>Penandaan sederhana kolom End_Reason: FAIL (rusak aktual), PM_REPLACE (diganti preventif), ACTIVE (masih beroperasi)</li>
    <li>Kegunaan penandaan dini bila kelak insinyur ingin menjalankan analisis <em>Weibull</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Data tersensor kanan (<em>right-censored data</em>); penghentian preventif (<em>suspension</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jika komponen diganti sesuai jadwal preventif dalam kondisi masih baik, beri label PM_REPLACE, bukan FAIL. 2) Catat jam operasi tercapai saat penggantian. 3) Simpan status ACTIVE bagi unit yang berjalan normal di akhir periode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan diganti rutin setiap 8.000 jam meski belum rusak—jika dicatat sebagai FAIL, analisis umur akan salah menyimpulkan bahwa seluruh bantalan berumur 8.000 jam! Latihan: sebutkan satu kolom sederhana tambahan yang sangat membantu agar data hari ini siap untuk analisis <em>Weibull</em> di masa depan. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan matematis <em>maximum likelihood estimation</em> Weibull di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data masa kini agar bernilai jangka panjang untuk studi keandalan lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Mencatat semua penggantian suku cadang pada kolom yang sama tanpa membedakan ganti karena rusak vs ganti karena jadwal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Identifikasi Common Cause Failure (CCF) dan Common Mode Failure (CMF)</h2></summary>
<p><strong>Catatan:</strong> Membedakan kegagalan sebab bersama dari mode bersama, mengenali ancaman tersembunyi terhadap sistem redundan, serta menandainya di basis pengetahuan.</p>
  <details>
  <summary><h3>A. Definisi Tegas <em>CCF</em> vs <em>CMF</em> Menurut ISO 14224:2016</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana satu penyebab tunggal dapat melumpuhkan dua atau lebih peralatan cadangan secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan satu kejadian CCF (sebab bersama) dari CMF (mode bersama beda penyebab) pada skenario pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Common Cause Failure</em> (CCF): banyak unit gagal karena <strong>satu penyebab tunggal yang sama</strong> dalam waktu berdekatan</li>
    <li><em>Common Mode Failure</em> (CMF): banyak unit gagal dengan <strong>gejala/<em>mode</em> sama</strong> tetapi bisa berasal dari penyebab berbeda</li>
    <li>Dampak fatal CCF: menghapus manfaat redundansi (1+1 bertingkah seperti sistem tunggal!)</li>
    <li>Contoh klasik CCF: satu <em>batch</em> pelumas terkontaminasi air dimasukkan ke kedua pompa <em>duty</em> dan <em>standby</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan sebab bersama CCF; kegagalan mode bersama CMF; hilangnya redundansi (<em>redundancy defeat</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Saat melihat dua aset sejenis gagal dalam jendela waktu pendek (misal ≤ 30 hari), periksa apakah keduanya berbagi pemasok, pelumas, teknisi, atau prosedur yang sama. 2) Bila ya, beri tanda CCF_Flag = YES dan tautkan ID kedua kejadian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua kompresor paralel sama-sama mati mendadak (Mode = UST). Setelah dicek, keduanya memakai sakelar tekanan dari satu <em>batch</em> pabrik cacat—ini adalah <strong>CCF sekaligus CMF</strong>. Namun jika satu mati karena <em>seal</em> bocor dan satunya karena kabel longgar, itu bukan CCF. Latihan: berikan satu contoh CCF akibat prosedur pemeliharaan. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Kuantifikasi model faktor beta (β-factor) penuh untuk studi PSA/QRA berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi struktur pencatatan sistem redundan pada Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menyelidiki dua kejadian pompa paralel gagal secara terpisah di dua laporan berbeda tanpa menghubungkannya sebagai CCF.</p>
  </details>
  <details>
  <summary><h3>B. Lima Sumber Tersembunyi <em>Common Cause</em> di Lingkungan Industri</h3></summary>
  <p><strong>Catatan:</strong> Memetakan faktor pemicu bersama yang sering luput: desain identik, lingkungan bersama, pemeliharaan bersama, <em>batch</em> suku cadang, dan prosedur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan penapisan cepat terhadap lima faktor CCF saat meninjau laporan kegagalan sistem paralel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Desain/spesifikasi sama: kesalahan ukuran berlaku seragam pada seluruh unit kembar</li>
    <li>Lingkungan operasi sama: debu konduktif, banjir ruang pompa, suhu ruang terlalu panas</li>
    <li>Pemeliharaan &amp; operator sama: alat kunci torsi tidak terkalibrasi atau prosedur <em>flush</em> keliru</li>
    <li>Rantai pasok sama: satu lot <em>O-ring</em>, oli, atau bantalan palsu/cacat terpasang serentak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor penghubung (<em>coupling factor</em>); cacat lot (<em>batch defect</em>); kerentanan sistemik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa daftar 5 faktor penghubung setiap kali ada kegagalan unit kembar. 2) Jika ditemukan faktor bersama (misal lot <em>O-ring</em> sama), segera periksa seluruh unit lain yang memakai lot tersebut (<strong>extent of condition</strong>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggunaan satu botol gemuk salah tipe oleh tim pelumas malam merusak empat motor konveyor sekaligus dalam dua minggu—faktor penghubungnya adalah pemeliharaan/prosedur bersama. Latihan: sebutkan satu faktor penghubung yang berasal dari rantai pengadaan suku cadang. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS)).</p>
  <h4>Batas Cakupan</h4><p>Audit keamanan rantai pasok pemasok penuh dikelola departemen pengadaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemicu peringatan lintas pabrik (<em>fleet alert</em>) pada Bab 11 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya memperbaiki satu unit yang rusak tanpa memeriksa unit kembar lain yang memakai komponen dari <em>batch</em> yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Menandai Tautan Kelompok Kejadian (<em>Event Linking</em>) di Basis Data</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme sederhana Parent_Event_ID atau CCF_Group_ID untuk mengikat beberapa kegagalan terkait dalam satu catatan pengetahuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tiga rekaman kegagalan terkait menjadi satu klaster CCF tanpa menghilangkan data individual tiap aset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa setiap unit gagal tetap wajib punya barisnya sendiri (menjaga akurasi laju kegagalan)</li>
    <li>Penambahan kolom Cluster_ID / CCF_Group_ID untuk mengikat baris-baris terkait</li>
    <li>Penandaan jangka waktu keterkaitan (misal rentang kejadian berdekatan dalam hitungan hari/minggu)</li>
    <li>Pembuatan satu dokumen <em>lessons learned</em> payung untuk seluruh klaster tersebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pengikatan kejadian (<em>event linking</em>); ID klaster (Cluster_ID); tinjauan <em>extent of condition</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat satu kode CCF-YYYY-NN saat dua atau lebih kejadian terindikasi memiliki sebab tunggal. 2) Tempel kode tersebut pada seluruh baris aset yang terdampak. 3) Tautkan ke satu halaman analisis gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat <em>valve</em> di tiga area berbeda mengalami pengerasan <em>O-ring</em> akibat lot penyimpanan terlalu panas; semuanya tetap tercatat di baris aset masing-masing namun diikat dengan CCF-2026-04 agar tim pengadaan dapat menuntut penggantian lot penuh. Latihan: mengapa menggabungkan empat kegagalan itu menjadi satu baris tunggal saja akan merusak statistik laju kegagalan? (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Visualisasi graf jaringan (<em>knowledge graph</em>) kompleks berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pencarian pola lintas pabrik di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris kejadian kedua dan ketiga karena menganggapnya "sudah diwakili laporan pertama".</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Tinjauan <em>Extent of Condition</em> (Cakupan Terdampak)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah satu kejadian CCF menjadi pemindaian proaktif terhadap seluruh aset kembar sebelum kerusakan merambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa <em>extent of condition</em> empat langkah pasca-kegagalan kritis atau cacat lot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Identifikasi spesifikasi komponen/prosedur yang gagal</li>
    <li>Langkah 2: Cari seluruh lokasi aset lain di pabrik (atau pabrik cabang) yang memakai komponen/prosedur serupa</li>
    <li>Langkah 3: Urutkan prioritas inspeksi berdasarkan kekritisan aset dan lama pemakaian</li>
    <li>Langkah 4: Dokumentasikan hasil pemeriksaan ("ditemukan sama" vs "dinyatakan aman")</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cakupan kondisi (<em>extent of condition</em>); populasi berisiko (<em>suspect population</em>); inspeksi proaktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan basis data aset untuk menyaring semua unit dengan merek/model/lot/prosedur yang sama. 2) Kirim instruksi cek singkat ke unit lain. 3) Catat penutupan pemeriksaan tiap unit di lembar <em>lessons learned</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut kopling pada pompa P-101 patah karena kesalahan pengencangan torsi oleh kontraktor yang sama; pemindaian <em>extent of condition</em> menemukan 3 pompa lain yang dikerjakan di minggu yang sama juga memiliki torsi jauh di bawah spesifikasi. Latihan: sebutkan dua pertanyaan kunci untuk membatasi ruang lingkup pencarian <em>extent of condition</em>. (Sumber: MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS); NASA Lessons Learned Information System (LLIS), NASA Procedural Requirements).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme surat perintah penarikan (<em>recall</em>) resmi pabrikan OEM mengikuti hukum dagang.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami ke distribusi peringatan cepat lintas pabrik di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menunggu hingga unit kedua dan ketiga ikut rusak sebelum memeriksa populasi aset kembar lainnya.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan CCF Lewat Diversifikasi &amp; Dokumentasi Pelajaran</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan langkah desain dan operasi praktis untuk memutus faktor penghubung CCF (seperti <em>staggered maintenance</em> dan pemisahan jalur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengusulkan minimal dua tindakan pemutus CCF ketika meninjau kasus kegagalan ganda di sistem redundan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeliharaan bertahap (<em>staggered maintenance</em>): jangan menyervis unit <em>duty</em> dan <em>standby</em> oleh orang &amp; hari yang sama</li>
    <li>Uji fungsi segera sesudah perawatan sebelum unit pasangannya dibuka</li>
    <li>Diversifikasi lot suku cadang atau merek bila risiko sangat tinggi</li>
    <li>Pencatatan panduan <em>anti-CCF</em> langsung di halaman <em>lessons learned</em> peralatan kritis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pemeliharaan bertahap (<em>staggered maintenance</em>); pemutusan ketergantungan (<em>decoupling</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi faktor penghubung dominan dari Subbab 9B. 2) Pilih minimal satu kontrol teknis/prosedural untuk memutus hubungan tersebut. 3) Masukkan aturan baru ke <em>lessons learned</em> dan usulkan ke pembaruan FMEA/PM (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mencegah kesalahan pengisian oli serupa pada dua pompa <em>duty/standby</em>, pabrik menjadwalkan penggantian oli kedua pompa berselang 1 bulan dan memakai nomor <em>batch</em> drum yang berbeda bila tersedia. Latihan: jelaskan mengapa mengganti kedua <em>seal</em> pompa paralel di hari yang sama oleh satu kontraktor menaikkan risiko CCF. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Rancang bangun arsitektur sistem keselamatan redundan nuklir/aviasi di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian identifikasi CCF sebelum memasuki analitik tren kuantitatif pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Merayakan selesainya servis kedua pompa paralel di hari yang sama tanpa menguji pompa pertama secara terpisah terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Analisis Tren Kegagalan Berulang (Pareto, MTBF, dan Jack-Knife)</h2></summary>
<p><strong>Catatan:</strong> Mengolah data kegagalan terstandar menjadi peta prioritas tindakan menggunakan analisis Pareto, tren MTBF, dan diagram Jack-Knife.</p>
  <details>
  <summary><h3>A. Analisis Pareto Berlapis (<em>Multi-Level Pareto</em>): Dari Aset ke Penyebab</h3></summary>
  <p><strong>Catatan:</strong> Memandu penyusunan diagram Pareto bertingkat agar tim tidak berhenti pada nama mesin yang paling sering rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun analisis Pareto 3 tingkat (Kelas Aset → <em>Failure Mode</em> → <em>Failure Cause</em>) dari tabel data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Level 1: Pareto berdasarkan <strong>total jam henti</strong> dan <strong>frekuensi</strong> per kelas peralatan</li>
    <li>Level 2: Pecah penyumbang terbesar Level 1 berdasarkan kombinasi <em>maintainable item</em> + <em>failure mode</em></li>
    <li>Level 3: Pecah kontributor Level 2 berdasarkan <em>mechanism</em> dan <em>cause</em></li>
    <li>Mengapa Pareto biaya/downtime sering memilih aset berbeda dibanding Pareto frekuensi saja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip 80/20 Pareto; <em>bad actor</em> (<em>top downtime contributor</em>); Pareto berlapis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Urutkan total <em>downtime</em> menurun dan hitung persentase kumulatif. 2) Ambil 2–3 penyumbang teratas (area ≤ 80%). 3) Filter ulang data hanya untuk penyumbang tersebut dan buat Pareto <em>mode/cause</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 60% waktu henti pompa sentrifugal berasal dari <em>ELP</em> (bocor segel), lalu Pareto Level 3 mengungkap 70% dari kebocoran segel itu disebabkan <em>flush line</em> tersumbat (bukan kualitas <em>seal</em>). Latihan: jelaskan perbedaan keputusan jika Anda hanya melihat Pareto frekuensi dibanding Pareto <em>downtime</em>. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan optimasi anggaran modal multi-objektif dibahas di cabang Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data terkodekan Bab 5–7 ke keputusan prioritas FRB Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Pareto di atas data teks bebas mentah sehingga masalah yang sama terpecah di lima batang kecil.</p>
  </details>
  <details>
  <summary><h3>B. Diagram <em>Jack-Knife</em>: Memisahkan Masalah Kronis dari Akut</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh kelas aset pada grafik log-log antara frekuensi kegagalan (sumbu X) dan rata-rata waktu perbaikan MTTR (sumbu Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan empat kuadran aset pabrik menggunakan diagram <em>Jack-Knife</em> untuk menentukan strategi perawatan berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadran Kiri Bawah: frekuensi rendah, <em>MTTR</em> rendah (dampak kecil)</li>
    <li>Kuadran Kanan Bawah (<strong>Kronis</strong>): frekuensi tinggi, <em>MTTR</em> rendah — butuh eliminasi akar masalah/PM</li>
    <li>Kuadran Kiri Atas (<strong>Akut</strong>): frekuensi rendah, <em>MTTR</em> tinggi — butuh suku cadang kritis &amp; rencana tanggap cepat</li>
    <li>Kuadran Kanan Atas (<strong>Gawat</strong>): frekuensi tinggi &amp; <em>MTTR</em> tinggi — prioritas investigasi segera!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata waktu perbaikan MTTR = total jam henti / n [jam]; <em>Jack-Knife diagram</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung n (jumlah kejadian) dan MTTR (rata-rata jam henti) per aset. 2) Plot titik pada sumbu X (n) dan Y (MTTR). 3) Garis batas kuadran umumnya ditarik pada nilai median atau target keandalan pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konveyor pengepakan yang macet 25 kali/tahun dengan rata-rata perbaikan 30 menit masuk kuadran <strong>Kronis</strong> (total 12,5 jam tapi mengganggu ritme kerja terus-menerus), sedangkan trafo utama yang rusak 1 kali selama 48 jam masuk kuadran <strong>Akut</strong>. Latihan: sebutkan tindakan perbaikan utama untuk aset di kuadran <em>Akut</em> versus <em>Kronis</em>. (Sumber: ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan simulasi <em>Monte Carlo</em> waktu henti pabrik di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memperdalam pemisahan akut vs kronis yang dikenalkan pada Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah kuadran <em>Akut</em> dengan menambah frekuensi inspeksi padahal waktu pemulihan lama akibat ketiadaan suku cadang.</p>
  </details>
  <details>
  <summary><h3>C. Tren <em>MTBF</em> dan <em>MTTR</em> Berjalan (<em>Rolling 12-Month Window</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jendela gerak 12 bulan untuk meredam efek musiman dan fluktuasi acak bulanan pada grafik keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai <strong>MTBF</strong> berjalan 12 bulan untuk sekumpulan pompa proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus praktis MTBF = T_exp / n (total jam operasi populasi dibagi jumlah kegagalan)</li>
    <li>Keunggulan <em>rolling 12-month</em> dibanding grafik bulanan yang melompat-lompat liar</li>
    <li>Tampilan bersamaan MTBF (seberapa jarang rusak) dan MTTR (seberapa cepat pulih)</li>
    <li>Menandai peristiwa perubahan (<em>interventions</em>) langsung pada garis waktu grafik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MTBF (<em>Mean Time Between Failures</em>) [jam]; jendela gerak (<em>rolling window</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jumlahkan jam operasi dan jumlah kegagalan 12 bulan terakhir hingga bulan berjalan. 2) Bagi MTBF = Σ T_exp / Σ n. 3) Geser satu bulan ke depan dan ulangi. 4) Beri panah penanda saat modifikasi teknis diterapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: total eksposur 10 pompa selama 12 bulan adalah 80.000 jam dan terjadi 8 kegagalan → <strong>MTBF = 10.000 jam</strong>. Bila modifikasi <em>seal flush</em> memangkas kegagalan menjadi 4, <em>MTBF</em> melonjak ke <strong>20.000 jam</strong>. Latihan: hitung MTBF dan MTTR jika 5 motor berjalan masing-masing 4.000 jam dan mengalami 4 kegagalan dengan total henti 16 jam. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; OREDA Handbook (6th ed., 2015), Offshore Reliability Data Handbook, DNV/SINTEF).</p>
  <h4>Batas Cakupan</h4><p>Koreksi laju kegagalan meningkat (<em>NHPP/Crow-AMSAA</em>) berada di buku rekayasa keandalan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengukuran efektivitas perbaikan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membagi jam kalender satu pompa tunggal saja alih-alih menjumlahkan jam operasi seluruh populasi aktif.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Dini Pola <em>Clustering</em> Waktu dan Kekambuhan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi tanda <em>infant mortality</em> (kegagalan ulang cepat pasca-perbaikan dalam ≤ 30 hari) sebagai indikator mutu pengerjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring rekaman basis data untuk menemukan persentase <em>repeat failure</em> dalam 30 hari pasca-perbaikan (<em>rework</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>repeat failure</em> / <em>rework</em>: kerusakan sama pada unit sama dalam waktu singkat (misal ≤ 30 hari)</li>
    <li>Mengapa <em>rework</em> menandakan akar masalah tidak terpecahkan atau pemasangan baru cacat</li>
    <li>Pemanfaatan <em>timeline strip</em> sederhana untuk melihat jarak antar-kegagalan (TBF)</li>
    <li>Indikasi perlunya tinjauan prosedur perakitan kontraktor atau kualitas suku cadang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu antar-kegagalan TBF (<em>Time Between Failures</em>) [hari/jam]; <em>infant mortality</em>; <em>rework</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Urutkan rekaman berdasarkan ID aset dan tanggal kejadian. 2) Hitung selisih hari TBF ke kejadian sebelumnya pada unit yang sama. 3) Tandai kejadian berjarak ≤ 30 hari untuk ditinjau khusus oleh penyelia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga kali penggantian bantalan pompa P-301 dengan jarak hanya 14 hari dan 21 hari membuktikan bahwa masalahnya bukan umur pakai alami, melainkan salah pasang atau poros bengkok. Latihan: sebutkan dua penyebab paling umum terjadinya <em>infant mortality</em> tepat setelah <em>overhaul</em>. (Sumber: MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS); ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Analisis kurva bak mandi (<em>bathtub curve</em>) teoretis dasar berada di pengantar teknik keandalan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemicu kuat audit kualitas perawatan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menutup tiket berulang dengan catatan "ganti komponen baru lagi" tanpa membandingkan tanggal perbaikan sebelumnya.</p>
  </details>
  <details>
  <summary><h3>E. Menyajikan Visualisasi Tren yang Jujur dan Mendorong Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari grafik penuh hiasan yang membingungkan manajemen; memfokuskan satu halaman dasbor ke 3 pertanyaan aksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tata letak ringkasan tren satu halaman (<em>one-page reliability digest</em>) bulanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu pesan kunci per grafik (misal "3 penyumbang 70% downtime bulan ini")</li>
    <li>Wajib menampilkan penyebut n / T_exp dan garis target pembanding</li>
    <li>Memisahkan metrik lagging (<em>downtime/MTBF</em>) dan leading (<em>data quality/closure</em>)</li>
    <li>Sertakan kotak "Tindakan yang Diperlukan" berisi nama penanggung jawab dan tenggat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dasbor ringkasan eksekutif; indikator hasil (<em>lagging</em>) vs proses (<em>leading</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih maksimal 4 grafik utama per halaman. 2) Gunakan warna netral dan sorot merah hanya untuk anomali di luar batas. 3) Tutup halaman dengan 3 poin keputusan konkret untuk rapat bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alih-alih menampilkan 20 grafik pai warna-warni, laporan satu halaman memuat (1) Pareto <em>downtime</em>, (2) tren MTBF 12 bulan, (3) daftar <em>repeat failure</em> ≤ 30 hari, dan (4) 2 <em>lessons learned</em> terbaru. Latihan: sebutkan satu kerugian menggunakan diagram pai (<em>pie chart</em>) untuk menampilkan 12 <em>failure mode</em> berbeda. (Sumber: ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan teknis skrip visualisasi dashboard otomatis berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk pelaporan lintas pabrik pada Bab 11 dan tinjauan manajemen Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan berkas spreadsheet mentah berisi 2.000 baris ke rapat manajemen tanpa ringkasan visual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Benchmarking dan Trending Kegagalan Antar-Pabrik (Antarplant)</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan skala banyak fasilitas/pabrik untuk menemukan pola tersembunyi lebih cepat, menyetarakan kinerja, dan menyebarkan praktik terbaik.</p>
  <details>
  <summary><h3>A. Syarat Mutlak Perbandingan <em>Antarplant</em> yang Adil</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa perbandingan antar-pabrik hanya sah bila taksonomi, batas peralatan, definisi kegagalan, dan eksposur sudah diseragamkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa daftar periksa kesiapan 4 syarat sebelum membandingkan angka MTBF Pabrik A dan Pabrik B.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: Batas peralatan (<em>equipment boundary</em>) seragam (Bab 3B)</li>
    <li>Syarat 2: Definisi <em>failure</em> sama (apakah gangguan kecil 10 menit ikut dihitung atau hanya ≥ 1 jam?)</li>
    <li>Syarat 3: Kode Mode/Mechanism/Cause diambil dari satu kamus induk pusat</li>
    <li>Syarat 4: Pembagi eksposur sama-sama memakai jam operasi aktif (bukan campuran jam kalender)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Keterbandingan (<em>comparability</em>); normalisasi definisi (<em>definition alignment</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cocokkan empat syarat pada kedua pabrik. 2) Bila terdapat perbedaan batas (misal Pabrik A menghitung <em>coupling</em>, Pabrik B tidak), keluarkan komponen tersebut sementara sebelum membandingkan. 3) Catat asumsi penyetaraan di bawah grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik B tampak memiliki <em>MTBF</em> pompa 40% lebih tinggi dari Pabrik A, namun setelah diaudit ternyata Pabrik B tidak pernah mencatat kebocoran <em>degraded</em> yang belum mematikan pompa. Latihan: sebutkan dua pertanyaan kunci yang harus Anda ajukan saat menerima laporan kinerja dari pabrik cabang lain. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan biaya tenaga kerja dan finansial antar-negara dikelola manajemen korporasi.</p>
  <h4>Keterkaitan</h4><p>Memperluas penggunaan aturan batas peralatan dari Bab 3B ke level korporat.</p>
  <h4>Kesalahan umum</h4><p>Membuat papan peringkat (<em>ranking</em>) pabrik terbaik vs terburuk tanpa memverifikasi keseragaman cara pencatatan.</p>
  </details>
  <details>
  <summary><h3>B. Menyesuaikan Faktor Konteks Lingkungan &amp; Beban Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca perbedaan laju kegagalan secara objektif dengan memperhitungkan kondisi korosif, suhu, bahan baku, dan umur aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat klasifikasi kelompok pembanding (<em>peer grouping</em>) yang adil bagi unit operasi serupa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan berdasarkan <em>duty</em> (berat/korosif/abrasif vs ringan/bersih)</li>
    <li>Pengaruh umur aset (<em>asset vintage</em>) dan frekuensi <em>start-stop</em></li>
    <li>Pemisahan antara selisih yang disebabkan <strong>lingkungan tak terhindarkan</strong> vs <strong>praktik perawatan yang dapat ditiru</strong></li>
    <li>Penggunaan rentang kuartil (P25–P75) dibanding hanya satu angka rata-rata kaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kelompok pembanding setara (<em>peer group</em>); <em>operating severity</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kelompokkan aset lintas pabrik berdasarkan kelas layanan (misal pompa air bersih terpisah dari pompa <em>slurry</em>). 2) Bandingkan kinerja pabrik di dalam <em>peer group</em> yang sama. 3) Catat outlier positif untuk dipelajari praktiknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa transfer <em>slurry</em> batu bara tidak boleh disandingkan dalam satu tabel rata-rata bersama pompa air tawar gedung; pemisahan <em>peer group</em> langsung menunjukkan pabrik mana yang paling tahan aus pada layanan berat. Latihan: sebutkan dua faktor operasi yang paling memengaruhi perbedaan umur <em>mechanical seal</em> antar-pabrik. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; OREDA Handbook (6th ed., 2015), Offshore Reliability Data Handbook, DNV/SINTEF).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan regresi multivariat penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melindungi integritas sesi <em>benchmarking</em> agar tidak memicu penolakan dari manajer pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menuntut seluruh pabrik mencapai angka MTBF identik tanpa melihat perbedaan sifat bahan baku proses.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan Data (<em>Pooling</em>) untuk Mendeteksi Cacat Desain Armada</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kekuatan menggabungkan riwayat seluruh pabrik dalam menemukan kelemahan komponen merek/model tertentu lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi cacat seri (<em>fleet defect</em>) dari pola kemunculan kecil di tiga pabrik berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 1 kegagalan di Pabrik A, 1 di B, dan 1 di C tampak sepele secara lokal namun <strong>sangat penting</strong> secara armada</li>
    <li>Pencarian gabungan berdasarkan Manufacturer + Model_Number + Part_Number</li>
    <li>Pemanfaatan bukti gabungan sebagai daya tawar teknis saat bernegosiasi garansi dengan OEM</li>
    <li>Deteksi lebih dini sebelum komponen terpasang luas di proyek pembangunan pabrik baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan data armada (<em>fleet data pooling</em>); cacat seri (<em>fleet defect</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tarik data gabungan seluruh pabrik berdasarkan merek dan tipe aset. 2) Cari konsentrasi <em>failure mechanism</em> yang sama pada nomor model tertentu. 3) Terbitkan buletin peringatan teknis armada bila pola berulang terkonfirmasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat pabrik masing-masing hanya mengalami 1 keretakan <em>impeller</em> pompa merek X dalam setahun—secara lokal terlihat seperti kejadian tunggal, tetapi secara gabungan <strong>4 kasus retak kelelahan pada 12 unit (33%!)</strong> memicu klaim desain ulang resmi ke pabrikan. Latihan: sebutkan satu kolom atribut penting yang wajib ada agar <em>fleet data pooling</em> dapat dijalankan. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; OREDA Handbook (6th ed., 2015), Offshore Reliability Data Handbook, DNV/SINTEF).</p>
  <h4>Batas Cakupan</h4><p>Proses hukum klaim garansi komersial berada di luar cakupan buku teknis ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan sistem peringatan cepat <em>fleet alert</em> di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data setiap pabrik dalam file terpisah tanpa ID merek/model yang seragam.</p>
  </details>
  <details>
  <summary><h3>D. Menyalin Praktik Terbaik (<em>Best-Practice Replication</em>) dari <em>Positive Outlier</em></h3></summary>
  <p><strong>Catatan:</strong> Membalik pendekatan: bukan hanya menyelidiki pabrik berkinerja buruk, melainkan meneliti mengapa satu pabrik memiliki kegagalan jauh lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol wawancara singkat 30 menit untuk menangkap faktor sukses dari tim pabrik berkinerja terbaik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi <em>positive outlier</em> (misal pabrik dengan MTBF dua kali lipat kelompok pembandingnya)</li>
    <li>Periksa apakah selisihnya nyata (data jujur) atau sekadar masalah <em>under-reporting</em></li>
    <li>Gali perbedaan kecil praktis: prosedur <em>alignment</em>, jenis pelumas, interval <em>flush</em>, atau pemasok</li>
    <li>Uji coba adopsi praktik tersebut di satu unit pabrik lain sebelum disebarkan penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Positive outlier</em>; replikasi praktik terbaik (<em>best-practice transfer</em>); verifikasi <em>under-reporting</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih satu pabrik dengan kinerja terbaik pada Mode tertentu. 2) Verifikasi kualitas datanya dulu (Bab 7). 3) Dokumentasikan 3–5 perbedaan praktik konkret mereka sebagai kartu <em>lessons learned</em> positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik C hanya mengganti <em>seal</em> pompa setengah kali lebih jarang daripada Pabrik A dan B; setelah dikunjungi, rahasianya ternyata pemasangan <em>strainer</em> murah di jalur <em>seal flush</em> dan pengecekan torsi bertahap. Latihan: mengapa verifikasi <em>under-reporting</em> wajib dilakukan sebelum meniru angka <em>outlier</em> positif? (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Manajemen proyek perubahan (<em>change management</em>) lintas negara berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi format <em>lessons learned</em> positif pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memuji pabrik berkinerja terbaik di rapat tahunan tanpa pernah membedah dan mendokumentasikan apa yang mereka lakukan berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Forum Tinjauan Keandalan Antar-Pabrik (<em>Community of Practice</em>)</h3></summary>
  <p><strong>Catatan:</strong> Merancang ritme pertemuan bulanan/kuartalan antar insinyur pabrik agar data benar-benar menghasilkan diskusi hidup dan saling membantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun agenda rapat <em>inter-plant reliability call</em> berdurasi 60 menit yang padat dan berorientasi tindakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Agenda baku 60 menit: 10 mnt sorotan metrik armada, 20 mnt 1 studi kasus gagal kritis, 15 mnt 1 praktik terbaik, 15 mnt tinjauan <em>fleet alert</em></li>
    <li>Rotasi tuan rumah (<em>presenter</em>) antar-pabrik agar seluruh tim aktif berpartisipasi</li>
    <li>Aturan rapat psikologis aman: fokus pada sistem dan fakta teknis, bukan menghakimi pabrik</li>
    <li>Pencatatan ringkas keputusan di basis pengetahuan yang dapat diakses semua pabrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Komunitas praktik (<em>Community of Practice</em>, CoP); tinjauan sejawat lintas pabrik (<em>peer exchange</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan jadwal tetap (misal Kamis minggu pertama tiap bulan). 2) Kirim 1 halaman bahan bacaan dua hari sebelumnya. 3) Akhiri tiap rapat dengan maksimal 3 aksi tindak lanjut bertenggat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sesi 15 menit berbagi kegagalan <em>gearbox</em> di Pabrik A menyelamatkan Pabrik D yang kebetulan baru membeli pelumas dari lot yang sama minggu sebelumnya. Latihan: tuliskan 3 aturan dasar agar insinyur pabrik bersedia berbagi kegagalannya secara terbuka di forum antar-pabrik. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan konferensi internal tahunan berskala besar di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Menopang saluran distribusi lintas departemen dan lokasi pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengubah forum antar-pabrik menjadi sesi laporan slide satu arah yang membosankan tanpa ruang tanya-jawab kasus.</p>
  </details>
  <details>
  <summary><h3>F. Mengatasi Hambatan Kompetisi Tidak Sehat Antar-Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Membahas risiko tersembunyi <em>under-reporting</em> ketika insentif manajemen menghukum pabrik yang jujur melaporkan kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prinsip pelaporan dan insentif yang mendorong keterbukaan data antar-pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paradoks pengukuran: pabrik dengan laporan paling banyak sering kali justru paling jujur dan teliti</li>
    <li>Hindari mengaitkan bonus langsung hanya pada <em>jumlah kegagalan mentah rendah</em></li>
    <li>Beri penghargaan pada <strong>kecepatan berbagi <em>lessons learned</em><strong> dan </strong>penurunan kegagalan berulang</strong></li>
    <li>Keterlibatan pimpinan puncak menunjukkan contoh membuka kesalahan untuk belajar bersama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Bahaya <em>under-reporting</em>; insentif keliru (<em>perverse incentive</em>); keterbukaan data.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan evaluasi KPI kinerja individu dari <em>raw event count</em>. 2) Rayakan di forum perusahaan ketika sebuah pabrik membagikan <em>lessons learned</em> yang berhasil mencegah kerusakan di pabrik lain. 3) Pantau konsistensi rasio temuan incipient/degraded tiap pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat sebuah perusahaan memberi penalti pada pabrik yang mencatat lebih dari 5 insiden/bulan, pabrik mulai menyembunyikan gangguan 2 jam sebagai "penyesuaian operasi rutin"—menghancurkan visibilitas risiko sebenarnya. Latihan: sebutkan satu metrik <em>leading</em> yang lebih aman dijadikan penghargaan dibanding jumlah kegagalan terendah. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Sistem remunerasi dan struktur bonus SDM dikelola departemen HRD.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tata kelola budaya organisasi ke KPI kinerja Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menilai pabrik dengan nol laporan gangguan kecil sebagai pabrik "terbaik" tanpa mengecek kejujuran pelaporannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kerangka Lessons Learned yang Efektif dan Terukur</h2></summary>
<p><strong>Catatan:</strong> Merancang struktur satu halaman <em>lessons learned</em> yang tajam, berbasis bukti, mudah dipindai dalam 2 menit, dan memuat pemicu tindakan nyata.</p>
  <details>
  <summary><h3>A. Anatomi Kartu <em>Lessons Learned</em> Satu Halaman (Model <em>NASA LLIS</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi prinsip dokumentasi teruji NASA LLIS ke lingkungan pabrik agar setiap kartu siap pakai oleh insinyur lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu kartu <em>lessons learned</em> lengkap berisi 6 komponen wajib dalam maksimal satu halaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Judul berorientasi aksi &amp; kata kunci peralatan (bukan kode misterius)</li>
    <li>2) Ringkasan fakta kejadian (<em>driving event</em>): apa yang gagal dan kondisi operasi</li>
    <li>3) Akar masalah terkonfirmasi (bukti fisik, <em>Mode/Mechanism/Cause</em>)</li>
    <li>4) Pelajaran inti &amp; rekomendasi tindakan spesifik (<strong>apa yang harus diubah</strong>)</li>
    <li>5) Cakupan penerapan (<em>applicability</em> / kelas aset terdampak) &amp; 6) Kontak ahli/tautan bukti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kejadian pemicu (<em>driving event</em>); cakupan penerapan (<em>applicability</em>); rekomendasi operasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan satu template tetap satu halaman (A4). 2) Batasi deskripsi fakta maksimal 1 paragraf pendek. 3) Tulis rekomendasi dengan kata kerja tegas ("Periksa torsi...", "Tambahkan filter..."), bukan imbauan kabur ("Lebih berhati-hati").</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: judul buruk "Laporan Insiden P-102" diubah menjadi <strong>"Pencegahan Kebocoran Mechanical Seal Pompa Proses Akibat Sumbatan Seal Flush Plan 11"</strong>—langsung terbaca dan muncul saat dicari. Latihan: tulis ulang kalimat rekomendasi kabur "operator harus lebih teliti" menjadi tindakan spesifik terukur. (Sumber: NASA Lessons Learned Information System (LLIS), NASA Procedural Requirements; ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan arsip investigasi lengkap puluhan halaman tetap tersimpan di folder bukti terpisah.</p>
  <h4>Keterkaitan</h4><p>Mengubah data terstruktur Bab 6 menjadi bahan berbagi siap baca di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis <em>lessons learned</em> setebal 12 halaman penuh jargon sehingga tidak ada seorang pun di lapangan yang sempat membacanya.</p>
  </details>
  <details>
  <summary><h3>B. Menilai Kelayakan Kasus: Kapan Perlu Kartu <em>Lessons Learned</em>?</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria pemicu jelas agar tim tidak membanjiri repositori dengan catatan sepele namun tidak melewatkan kejadian bernilai tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring daftar 20 insiden bulanan untuk menentukan 2–3 kasus terbaik yang wajib dijadikan kartu <em>lessons learned</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicu 1: Kegagalan kritis berdampak keselamatan, lingkungan, atau henti pabrik besar</li>
    <li>Pemicu 2: Kegagalan berulang (repeat failure ≥ 2 kali) atau klaster CCF</li>
    <li>Pemicu 3: Temuan cacat desain/lot suku cadang berpotensi menular ke pabrik lain</li>
    <li>Pemicu 4: <strong>Pelajaran positif</strong> — perbaikan atau praktik baru yang berhasil memangkas <em>downtime</em> signifikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pemicu (<em>trigger criteria</em>); nilai pembelajaran (<em>learning value</em>); rasio sinyal-terhadap-derau.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan keempat kriteria saring pada rapat tinjauan mingguan. 2) Utamakan kualitas tinggi (2–4 kartu tajam per bulan lebih baik dari 30 kartu dangkal). 3) Pastikan kejadian berpotensi bahaya tinggi (<em>high-potential near miss</em>) tetap masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kasus baut patah yang belum menyebabkan cedera namun nyaris melempar pelindung kopling wajib dibuatkan kartu <em>lessons learned</em> karena potensi bahaya tinggi dan dapat dicegah di seluruh pabrik. Latihan: sebutkan dua kriteria pemicu untuk membuat <em>lessons learned</em> <strong>positif</strong>. (Sumber: NASA Lessons Learned Information System (LLIS), NASA Procedural Requirements; ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Aturan wajib pelaporan hukum insiden keselamatan mengikuti regulasi pemerintah/SMK3 (Buku 62).</p>
  <h4>Keterkaitan</h4><p>Menjaga agar perpustakaan pengetahuan tetap bersih dan bernilai tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mewajibkan kartu <em>lessons learned</em> untuk setiap penggantian bohlam atau kerusakan ringan rutin sehingga pembaca jenuh.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Teknis dan Penghapusan Bahasa Menyalahkan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tinjauan singkat insinyur senior sebelum publikasi untuk menjamin kebenaran teknis serta menjaga nada objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyunting draf <em>lessons learned</em> agar bebas opini spekulatif dan fokus pada fakta teknis sistemik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa kelengkapan bukti: apakah akar masalah didukung foto/uji atau hanya dugaan?</li>
    <li>Ubah kalimat menyalahkan personal ("teknisi lalai") menjadi perbaikan sistem ("prosedur belum mencantumkan nilai torsi")</li>
    <li>Pastikan tidak ada informasi rahasia dagang/pribadi yang tidak perlu disebar lintas lokasi</li>
    <li>Cantumkan nama <em>reviewer</em> teknis dan tanggal persetujuan pada bagian bawah kartu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tinjauan sejawat teknis (<em>technical peer review</em>); bahasa objektif bebas menyalahkan (<em>non-punitive tone</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kirim draf ke 1 insinyur senior atau pemilik kelas aset. 2) Periksa akurasi angka, standar, dan kejelasan rekomendasi. 3) Setelah disetujui, ubah status menjadi Published dan distribusikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kalimat "Regu malam salah pasang <em>gasket</em>" diganti menjadi "<em>Gasket</em> terpasang tanpa pengencangan silang bertahap karena panduan lapangan belum memuat urutan torsi". Latihan: sunting kalimat "Operator lalai memantau suhu oli" menjadi rumusan berbasis sistem. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; NASA Lessons Learned Information System (LLIS), NASA Procedural Requirements).</p>
  <h4>Batas Cakupan</h4><p>Kajian hukum investigasi kecelakaan fatal dikelola departemen legal dan K3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan tata kelola mutu dokumen pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan kartu <em>lessons learned</em> terburu-buru sebelum penyebab fisik sebenarnya terkonfirmasi laboratorium.</p>
  </details>
  <details>
  <summary><h3>D. Memberi Tag Pencarian dan Mengaitkannya ke <em>Checklist</em> Pekerjaan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap kartu <em>lessons learned</em> tidak berhenti di portal arsip, melainkan mudah ditemukan kembali tepat saat pekerjaan serupa dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan 5 metadata pencarian wajib serta tautan ke <em>work instruction</em> pada satu kartu <em>lessons learned</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metadata wajib: kelas aset, <em>maintainable item</em>, <em>Mode</em>, <em>Mechanism</em>, <em>Cause</em>, dan tanggal terbit</li>
    <li>Tautkan kartu <em>lessons learned</em> ke kartu <em>job plan</em> atau daftar periksa PM terkait</li>
    <li>Pemisahan status Active vs Superseded (bila sudah ada pembaruan teknis baru)</li>
    <li>Penyisipan kode QR sederhana di kabinet alat/panel mesin untuk membuka kartu relevan di lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penandaan metadata (<em>tagging</em>); pengiriman tepat waktu (<em>point-of-work delivery</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih 4–6 tag baku dari kamus taksonomi Bab 5 (dilarang tag bebas semaunya). 2) Tulis satu baris rujukan ID kartu di lembar kerja inspeksi/PM relevan. 3) Tinjau ulang tiap 2 tahun untuk memastikan tautan masih aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyisipkan satu tautan kartu "Peringatan Orientasi Pemasangan <em>Seal</em> Pompa API" langsung di dalam <em>checklist</em> pemasangan <em>overhaul</em> memastikan teknisi membacanya <strong>tepat sebelum</strong> memasang segel. Latihan: sebutkan satu cara menghadirkan <em>lessons learned</em> langsung di titik kerja teknisi tanpa mewajibkan mereka membuka portal kantor. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan sistem manajemen dokumen berbasis <em>barcode/QR</em> IT berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mengubah arsip pasif (Bab 1C) menjadi pengetahuan aktif di Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan kartu tanpa tag standar sehingga tidak muncul saat insinyur mencari nama peralatan serupa.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Efektivitas &amp; Pembaruan Masa Berlaku Kartu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan siklus peninjauan agar kartu lama yang sudah menyatu ke dalam prosedur resmi atau sudah tidak relevan diarsipkan dengan rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai status satu koleksi 50 kartu <em>lessons learned</em> lama ke dalam kategori Tetap Aktif, Integrasikan &amp; Arsipkan, atau Usang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Status Tetap Aktif: masih relevan untuk pelatihan dan referensi cepat</li>
    <li>Status Terintegrasi: pelajaran sudah resmi masuk ke SOP/desain sehingga tidak perlu lagi disebarkan sebagai <em>alert</em></li>
    <li>Status Usang: mesin atau proses terkait sudah dibongkar/dimodifikasi penuh</li>
    <li>Bukti efektivitas tertinggi: apakah kegagalan serupa masih muncul setelah kartu diterapkan?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Siklus pensiun pengetahuan (<em>knowledge retirement</em>); integrasi permanen (<em>institutionalization</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jadwalkan tinjauan tahunan seluruh kartu berusia lebih dari 24 bulan. 2) Cek apakah rekomendasi telah masuk SOP/FMEA. 3) Pindahkan kartu usang ke arsip historis agar pencarian tetap bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah kartu peringatan kesalahan sambung kabel motor lama telah resmi diselesaikan dengan mengganti tipe konektor anti-terbalik (<em>poka-yoke</em>) dan memperbarui SOP—kartu ditandai Terintegrasi agar perhatian tim fokus pada risiko aktif baru. Latihan: sebutkan satu tanda bahwa suatu pelajaran sudah benar-benar menjadi bagian permanen dari sistem kerja. (Sumber: ISO 55001:2024, Asset management system — Requirements; ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan arsip permanen sesuai regulasi retensi hukum korporasi di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus hidup <em>lessons learned</em> menuju retensi pengetahuan tasit Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ratusan kartu peringatan usang menumpuk hingga tidak ada lagi yang membedakan mana risiko aktif dan mana yang sudah tuntas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Menangkap Pengetahuan Tasit Teknisi dan Ahli Senior</h2></summary>
<p><strong>Catatan:</strong> Menghimpun trik lapangan, kepekaan gejala awal, dan konteks historis yang tidak tertulis di manual pabrikan sebelum personel senior berpindah atau pensiun.</p>
  <details>
  <summary><h3>A. Membedakan Pengetahuan Eksplisit vs Tasit dalam Pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan nilai praktis pengetahuan tasit (<em>tacit knowledge</em>)—seperti mengenali suara bantalan atau keanehan getaran spesifik mesin tua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga contoh pengetahuan tasit kritis milik teknisi senior di area pemeliharaan Anda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksplisit: manual OEM, SOP, diagram P&amp;ID, spesifikasi torsi tertulis</li>
    <li>Tasit: tanda awal tidak tertulis, urutan pembongkaran rumit, kebiasaan unit tertentu (<em>asset quirks</em>)</li>
    <li>Mengapa survei kuesioner kaku gagal menangkap pengetahuan tasit secara utuh</li>
    <li>Peran wawancara terarah dan pengamatan langsung di samping mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pengetahuan tasit (<em>tacit knowledge</em>); keunikan karakter mesin (<em>asset quirks</em>); eksternalisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Petakan 5–10 mesin tua/kritis yang minim dokumentasi. 2) Identifikasi siapa teknisi yang paling dipercaya menangani mesin tersebut. 3) Jadwalkan sesi dokumentasi lapangan sebelum terjadi mutasi/pensiun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang mekanik senior tahu bahwa baut penyangga <em>pump casing</em> unit B selalu mengikat setelah 6 bulan dan hanya bisa dibuka mulus bila direndam penetran 1 jam sebelum diputar—pengetahuan sederhana ini menghemat 3 jam <em>overhaul</em> dan mencegah baut patah. Latihan: tuliskan dua "trik lapangan" tidak tertulis yang Anda ketahui pada peralatan kerja Anda. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Teori filsafat manajemen pengetahuan umum (Nonaka-Takeuchi lengkap) berada di luar lingkup praktis buku.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti risiko amnesia organisasi pada Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menunggu hingga minggu terakhir sebelum teknisi senior pensiun lalu memintanya menulis rangkuman pengalaman sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Protokol <em>Critical Knowledge Interview</em> (Wawancara 45 Menit)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar pertanyaan terstruktur untuk menggali pengalaman kegagalan berulang dan keputusan perbaikan dari seorang ahli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan satu wawancara terstruktur 45 menit menggunakan lima pertanyaan pemantik utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: "Kegagalan apa yang paling sering berulang selama 5 tahun terakhir dan bagaimana awalnya?"</li>
    <li>Pertanyaan 2: "Gejala halus apa yang biasanya mendahului kerusakan besar sebelum alarm berbunyi?"</li>
    <li>Pertanyaan 3: "Perbaikan sementara apa yang pernah dicoba namun terbukti gagal?"</li>
    <li>Pertanyaan 4: "Kesalahan apa yang paling sering dilakukan orang baru saat merakit atau mengoperasikan unit ini?"</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Wawancara pengetahuan kritis (<em>structured elicitation</em>); catatan pengalaman teruji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih 1 kelas aset per sesi wawancara (maksimal 45–60 menit). 2) Rekam catatan poin kunci sambil menunjukkan foto/diagram mesin sebagai pemantik ingatan. 3) Rangkum dalam 1 halaman lalu minta ahli memverifikasi hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam wawancara 45 menit tentang <em>boiler feed pump</em>, insinyur senior mengungkap bahwa setiap kali tekanan <em>flush</em> turun sedikit saja saat pergantian beban malam, <em>seal</em> selalu mulai rembes dua minggu kemudian. Latihan: susun satu pertanyaan pemantik tambahan untuk menggali "kegagalan yang hampir terjadi" (<em>near miss</em>). (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Teknik wawancara investigasi insiden keselamatan khusus di luar fokus bab ini.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan masukan langsung bagi kartu <em>lessons learned</em> Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memulai wawancara dengan pertanyaan terlalu luas seperti "ceritakan semua pengetahuan Anda tentang pabrik ini".</p>
  </details>
  <details>
  <summary><h3>C. Merekam Panduan Praktis Video Pendek (<em>Point-of-Work Micro-Video</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan rekaman ponsel 2–3 menit di samping mesin untuk mendemonstrasikan tanda kerusakan, urutan bongkar pasang, dan pemeriksaan kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun naskah ringkas video mikro 2 menit mengenai satu teknik inspeksi atau pemasangan kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa video 2–3 menit jauh lebih efektif dibanding paragraf deskripsi panjang untuk keterampilan tangan</li>
    <li>Aturan konten: satu topik sempit per video (misal cara mengecek <em>soft foot</em> motor atau tanda <em>seal</em> aus)</li>
    <li>Standar kualitas sederhana: pencahayaan cukup, suara jelas, tunjuk langsung dengan jari/pena</li>
    <li>Pemberian tag aset &amp; tautan ke basis pengetahuan agar mudah ditemukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Video mikro (<em>micro-video</em>); transfer keterampilan prosedural (<em>procedural knowledge</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Siapkan objek/komponen asli di area aman. 2) Rekam berurutan: (a) masalah yang sering terjadi, (b) cara cek yang benar, (c) tanda lulus/gagal. 3) Beri nama file bertag standar dan simpan di repositori bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: video 90 detik yang memperlihatkan bunyi dan posisi longgar kopling elastomer yang benar menghemat waktu pelatihan 12 teknisi baru serta menurunkan kesalahan <em>alignment</em>. Latihan: pilih satu tugas perawatan rumit yang lebih cocok dijelaskan dengan video 2 menit daripada teks. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Produksi video pelatihan korporasi profesional dan penyuntingan studio di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi format dokumentasi teks dan foto Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Merekam satu jam kegiatan <em>overhaul</em> tanpa henti sehingga tidak ada teknisi yang sanggup menonton ulang.</p>
  </details>
  <details>
  <summary><h3>D. Program <em>After-Action Review</em> (AAR) 20 Menit Pasca-Perbaikan Besar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan evaluasi cepat segera setelah gangguan besar selesai selagi seluruh fakta masih segar di ingatan tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfasilitasi sesi <em>AAR</em> 20 menit menggunakan empat pertanyaan baku tanpa mencari kambing hitam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Apa yang sebenarnya direncanakan terjadi?</li>
    <li>2) Apa yang benar-benar terjadi di lapangan (fakta, kejutan, kendala suku cadang)?</li>
    <li>3) Mengapa ada perbedaan antara rencana dan kenyataan?</li>
    <li>4) Apa yang harus <strong>dipertahankan</strong> dan apa yang harus <strong>diubah</strong> pada perbaikan berikutnya?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>After-Action Review</em> (AAR); refleksi cepat pasca-aksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Adakan sesi dalam waktu ≤ 48 jam setelah unit kembali beroperasi. 2) Libatkan perwakilan operasi, mekanik, listrik, dan perencana. 3) Catat maksimal 3 pelajaran konkret langsung ke log basis pengetahuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam <em>AAR</em> 20 menit pasca-<em>shutdown</em> pompa utama, terungkap bahwa <em>gasket</em> cadangan di gudang ternyata salah dimensi sehingga menunda perbaikan 5 jam—temuan ini langsung memicu koreksi katalog suku cadang. Latihan: sebutkan satu alasan mengapa <em>AAR</em> tidak boleh ditunda sampai satu bulan setelah perbaikan selesai. (Sumber: NASA Lessons Learned Information System (LLIS), NASA Procedural Requirements; ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Investigasi RCFA formal untuk kejadian mayor tetap mengikuti prosedur tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengalaman lapangan langsung ke forum <em>FRACAS</em> pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengubah sesi <em>AAR</em> menjadi rapat saling menyalahkan antara tim operasi dan tim pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>E. Sesi <em>Shadowing</em> &amp; Pengalihan Pengetahuan Terjadwal (90 Hari Pra-Pensiun)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rencana transfer pengetahuan terstruktur 3 bulan sebelum kepergian ahli kunci agar pengetahuan tasit berpindah ke penerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jadwal transfer 90 hari sederhana berisi aktivitas <em>shadowing</em>, dokumentasi, dan uji mandiri penerus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bulan 1 (<em>I Do, You Watch</em>): penerus mendampingi ahli dan mencatat poin kritis</li>
    <li>Bulan 2 (<em>We Do Together</em>): pengerjaan bersama disertai pembuatan panduan/video mikro</li>
    <li>Bulan 3 (<em>You Do, I Watch</em>): penerus memimpin tugas dan ahli memberi umpan balik korektif</li>
    <li>Penyimpanan seluruh hasil catatan ke basis pengetahuan resmi agar dapat dipakai generasi berikutnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rencana pengalihan pengetahuan (<em>handover roadmap</em>); pendampingan langsung (<em>shadowing</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai minimal 90 hari sebelum tanggal pensiun/mutasi. 2) Daftar 5 tugas/aset paling kritis yang harus dikuasai penerus. 3) Evaluasi kesiapan penerus di akhir bulan ke-3 beserta arsip dokumen tertulis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum pensiun, teknisi instrumentasi senior mendampingi penggantinya mengkalibrasi 4 pemancar aliran kritis sambil mendokumentasikan catatan <em>dead-time</em> lokal di basis pengetahuan. Latihan: sebutkan satu risiko bila perusahaan baru menunjuk pengganti 1 minggu sebelum ahli senior pergi. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Kebijakan administrasi pensiun dan rekrutmen dikelola departemen SDM.</p>
  <h4>Keterkaitan</h4><p>Menutup bab penangkapan pengetahuan tasit menuju distribusi lintas departemen di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menyerahkan kunci lemari kerja dan folder komputer pribadi sudah cukup sebagai serah terima pengetahuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Distribusi dan Berbagi Lintas Departemen</h2></summary>
<p><strong>Catatan:</strong> Menghilangkan sekat silo antara operasi, pemeliharaan, rekayasa desain, pengadaan, dan K3L melalui format distribusi yang disesuaikan dengan kebutuhan tiap pembaca.</p>
  <details>
  <summary><h3>A. Memecah Silo Informasi: Operasi, Pemeliharaan, Desain, dan Pengadaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa satu kegagalan pompa membutuhkan sudut pandang pesan berbeda bagi operator, mekanik, perancang, dan pembeli suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pesan inti satu kartu <em>lessons learned</em> agar relevan bagi empat departemen berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator butuh: tanda peringatan dini &amp; batas operasi aman agar tidak memicu kerusakan</li>
    <li>Pemeliharaan butuh: prosedur perakitan, torsi, penyelarasan, dan <em>checklist</em> inspeksi</li>
    <li>Rekayasa/Desain butuh: kelemahan geometri, material, atau kapasitas yang harus direvisi di proyek baru</li>
    <li>Pengadaan butuh: spesifikasi suku cadang kritis, verifikasi <em>batch</em>, dan evaluasi pemasok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Silo departemen (<em>functional silos</em>); penyesuaian pesan (<em>audience tailoring</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil satu kasus kegagalan terkonfirmasi. 2) Tulis masing-masing 1 kalimat tindakan spesifik untuk keempat fungsi. 3) Distribusikan ke pemimpin masing-masing fungsi agar tidak hanya dibaca oleh tim pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan <em>O-ring</em> akibat suhu tinggi memberi pesan ke Operasi (jaga batas suhu), ke Pemeliharaan (ganti jenis elastomer saat <em>overhaul</em>), ke Desain (perbarui <em>datasheet</em>), dan ke Pengadaan (tolak <em>O-ring</em> nitril pengganti murah). Latihan: sebutkan dampak jika temuan kegagalan <em>seal</em> hanya dibagikan ke internal mekanik tanpa diketahui bagian pengadaan. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Struktur organisasi korporasi penuh di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi format kartu satu halaman Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan laporan metalurgi teknis penuh 20 halaman ke semua departemen tanpa ringkasan aksi yang sesuai peran mereka.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme <em>Push</em> (Peringatan Aktif) vs <em>Pull</em> (Pencarian Mandiri)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan dorongan informasi mendesak (<em>fleet alert</em>) dengan kemudahan pencarian arsip saat merencanakan proyek atau perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan sebuah pelajaran cukup diunggah ke repositori (<em>pull</em>) dan kapan wajib dikirim aktif (<em>push</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran <em>push</em>: <em>Toolbox talk</em>, buletin bulanan 1 halaman, <em>Safety/Reliability Flash Alert</em> untuk risiko tinggi</li>
    <li>Saluran <em>pull</em>: portal terindeks, pencarian berdasarkan kelas aset/kode Mode, tautan QR di lokasi kerja</li>
    <li>Risiko kelelahan peringatan (<em>alert fatigue</em>) jika semua gangguan kecil dikirim via email massal</li>
    <li>Penentuan batas penerima relevan agar email <em>push</em> selalu tepat sasaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Distribusi dorong (<em>push</em>); distribusi tarik (<em>pull</em>); kelelahan informasi (<em>alert fatigue</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Wajibkan <em>push</em> hanya untuk kejadian berdampak K3L tinggi, CCF, cacat lot, atau potensi rugi besar. 2) Pastikan seluruh kartu lainnya tersimpan rapi di jalur <em>pull</em> terindeks. 3) Tinjau rasio pembukaan email buletin tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: temuan retak poros pada merek pompa tertentu dikirim via <em>Reliability Flash</em> satu halaman (<em>push</em>) ke seluruh pabrik dalam 48 jam, sedangkan trik perbaikan konveyor ringan disimpan di wiki (<em>pull</em>). Latihan: sebutkan dua bahaya apabila organisasi hanya mengandalkan mekanisme <em>pull</em> pasif. (Sumber: NASA Lessons Learned Information System (LLIS), NASA Procedural Requirements; ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi teknis sistem pengiriman email otomatis dikelola departemen TI.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsip terstruktur Bab 6 ke tindakan nyata di lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan email pengumuman "baca laporan terlampir" setiap hari sehingga karyawan otomatis mengabaikannya.</p>
  </details>
  <details>
  <summary><h3>C. Format <em>Reliability Flash Alert</em> dan <em>Toolbox Talk</em> 5 Menit</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format komunikasi cepat visual bagi teknisi lapangan yang tidak duduk di depan komputer sepanjang hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu lembar <em>Reliability Flash</em> visual yang dapat dibacakan dalam briefing pagi 5 menit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan komposisi 1 foto komponen gagal + 1 foto kondisi benar (<em>do vs don't</em>)</li>
    <li>Batasi teks menjadi 3 blok pendek: <em>Apa yang terjadi</em>, <em>Mengapa terjadi</em>, dan <em>Apa yang harus dicek hari ini</em></li>
    <li>Berikan tanda cek konfirmasi baca/paham pada papan briefing regu</li>
    <li>Hindari jargon bahasa asing rumit pada materi <em>toolbox talk</em> teknisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Reliability Flash</em>; <em>Toolbox Talk</em> 5 menit; perbandingan visual <em>do vs don't</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pasang foto jelas kondisi cacat berdampingan dengan kondisi sehat. 2) Tulis 3 butir periksa konkret yang bisa langsung dikerjakan operator di giliran kerjanya. 3) Bahas selama 5 menit saat serah terima shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selembar <em>Flash Alert</em> bergambar cara pemasangan <em>bearing seal</em> terbalik vs benar berhasil menghentikan pola kebocoran pompa berulang di 3 shift dalam waktu satu minggu. Latihan: sebutkan satu keunggulan format <em>do vs don't</em> dibanding teks paragraf panjang saat <em>toolbox talk</em>. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Materi <em>safety talk</em> SMK3 khusus bahaya kecelakaan kerja dibahas di Buku 62 dan Buku 72.</p>
  <h4>Keterkaitan</h4><p>Mendukung budaya belajar tanpa sekat di lantai pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan lembar <em>Flash Alert</em> lama berbulan-bulan di papan pengumuman hingga tertutup debu dan kehilangan daya tarik.</p>
  </details>
  <details>
  <summary><h3>D. Berbagi dengan Kontraktor, Pemasok, dan Rekan <em>Turnaround</em></h3></summary>
  <p><strong>Catatan:</strong> Memastikan pihak eksternal yang mengerjakan perbaikan atau memasok suku cadang tidak mengulangi kesalahan historis pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyisipkan ringkasan 5 <em>lessons learned</em> kritis ke dalam paket <em>pre-job briefing</em> kontraktor <em>turnaround</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa tingkat <em>rework</em> sering melonjak selama masa <em>turnaround</em> oleh tenaga kontraktor luar</li>
    <li>Penyaringan informasi teknis aman (tanpa membocorkan data komersial/rahasia perusahaan)</li>
    <li>Kewajiban sesi <em>briefing</em> pra-kerja mengenai kesalahan masa lalu pada peralatan yang akan dibongkar</li>
    <li>Mengundang kontraktor ikut melapor ke sesi <em>AAR</em> pasca-pekerjaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pengarahan pra-kerja (<em>pre-job briefing</em>); pengetahuan pihak ketiga; pencegahan <em>rework</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tarik daftar kegagalan berulang terkait peralatan dalam jadwal <em>turnaround</em> 60 hari sebelumnya. 2) Masukkan 3–5 poin peringatan ke paket kerja (<em>work pack</em>) kontraktor. 3) Konfirmasi pemahaman sebelum izin kerja dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasukkan foto kesalahan pengencangan baut penukar kalor dari <em>turnaround</em> tahun lalu ke dalam paket kerja kontraktor berhasil menurunkan tingkat kebocoran saat <em>hydrotest</em> dari 4 unit menjadi 0 unit. Latihan: sebutkan dua jenis data yang tidak perlu dibagikan ke pemasok saat menyampaikan peringatan teknis. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Klausul kontrak hukum dan kerahasiaan (<em>NDA</em>) disusun departemen legal.</p>
  <h4>Keterkaitan</h4><p>Menangani kebocoran memori akibat <em>contractor turnover</em> yang dijelaskan pada Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kontraktor berpengalaman sudah pasti mengetahui keunikan mesin (<em>asset quirks</em>) di pabrik Anda.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur Apakah Pengetahuan Benar-Benar Diterapkan (<em>Adoption Check</em>)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sekadar "sudah didistribusikan" dari "sudah dibaca, dipahami, dan diterapkan dalam pekerjaan".</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pengecekan adopsi lapangan sederhana (<em>verification check</em>) 30 hari setelah kartu <em>lessons learned</em> dirilis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran pasif (jumlah unduhan/tampilan) sering menipu efektivitas sebenarnya</li>
    <li>Pengecekan aktif: apakah <em>checklist</em> PM sudah diperbarui? Apakah teknisi di lapangan menerapkan langkah baru?</li>
    <li>Tanya jawab cepat 2 pertanyaan kepada 3 teknisi acak saat kunjungan lapangan (<em>gemba</em>)</li>
    <li>Tautan balik ke penutupan efektivitas di Buku 09</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat adopsi (<em>adoption rate</em>); pengecekan lapangan (<em>gemba verification</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih 1 <em>lessons learned</em> penting yang dirilis 30–60 hari lalu. 2) Verifikasi secara fisik di mesin apakah perubahan atau pemeriksaan sudah dijalankan. 3) Jika belum, cari hambatan nyatanya (alat tidak ada, waktu kurang, atau tidak tahu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah <em>alert</em> pengecekan torsi dikirim ke 120 karyawan, kunjungan lapangan 1 bulan kemudian menemukan teknisi masih memakai kunci pas biasa karena kunci torsi hanya tersedia 1 buah untuk 4 regu—hambatan alat terdeteksi dan langsung diatasi. Latihan: sebutkan perbedaan antara <em>jumlah pembaca PDF</em> dan <em>adoption check</em>. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Observasi perilaku keselamatan menyeluruh dibahas di Buku 72.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting menuju pembaruan sistem FMEA dan pengadaan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menandai penyebaran pengetahuan sudah "selesai 100%" tepat saat email dikirim tanpa pernah memeriksa pelaksanaannya di lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Umpan Balik Basis Pengetahuan ke FMEA, RCM, dan Pengadaan</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan data historis kegagalan nyata ke dokumen hidup FMEA, strategi pemeliharaan RCM, tinjauan desain proyek baru, dan spesifikasi pengadaan.</p>
  <details>
  <summary><h3>A. Memperbarui Skor <em>Occurrence</em> dan <em>Detection</em> pada FMEA Hidup</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan basis data kegagalan sebagai sumber bukti kuantitatif untuk mengoreksi tebakan awal dalam tabel FMEA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengusulkan pembaruan nilai <em>Occurrence</em> (O) pada satu baris FMEA berdasarkan laju kegagalan aktual 2 tahun terakhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa FMEA awal proyek sering meleset karena hanya memakai estimasi subjektif perancang</li>
    <li>Penggunaan Mode/Mechanism/Cause terstandar agar langsung cocok dengan baris FMEA</li>
    <li>Aturan pemicu revisi FMEA: munculnya <em>failure mode</em> baru yang belum tercatat atau laju gagal aktual jauh melampaui asumsi</li>
    <li>Penyelarasan siklus tinjauan FMEA tahunan dengan laporan Pareto tahunan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>FMEA hidup (<em>living FMEA</em>); peringkat kejadian <em>Occurrence</em> (O); peringkat deteksi <em>Detection</em> (D).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil 3 <em>bad actor</em> teratas dari Pareto Bab 10A. 2) Cek apakah <em>failure mode</em> dan <em>cause</em>-nya sudah ada di FMEA aset terkait. 3) Bila belum ada, tambahkan; bila skor O terlalu rendah dibanding kejadian nyata, perbarui beserta bukti n / T_exp.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FMEA pompa awalnya memberi skor O = 2 (sangat jarang) untuk penyumbatan <em>seal flush</em>, namun data aktual mencatat 6 kejadian per tahun—skor dinaikkan ke O = 7 sehingga otomatis mendorong tindakan desain ulang <em>strainer</em>. Latihan: sebutkan dua keuntungan memelihara <em>living FMEA</em> dibanding dokumen FMEA statis pasca-proyek. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Metodologi lengkap penyusunan FMEA/RPN dari nol dipelajari di buku-buku awal rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran umpan balik dari data lapangan kembali ke analisis risiko.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dokumen FMEA yang dibuat saat pabrik berdiri tidak perlu diubah lagi seumur hidup aset.</p>
  </details>
  <details>
  <summary><h3>B. Menyempurnakan Rencana Pemeliharaan (PM / PdM / RCM)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan riwayat mekanisme kerusakan untuk menghapus tugas PM tidak efektif dan mengarahkan interval inspeksi ke pola keausan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi satu jadwal PM rutin berdasarkan bukti kegagalan aktual dari basis data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme acak (misal kegagalan elektronik): jangan ditambah PM bongkar pasang (<em>overhaul</em>), alihkan ke deteksi CBM</li>
    <li>Mekanisme aus bertahap (<em>wear-out</em>): sesuaikan interval PM berbasis umur/jam operasi aktual dari data</li>
    <li>Pengurangan tugas PM yang justru memicu <em>infant mortality</em> (<em>maintenance-induced failure</em>)</li>
    <li>Integrasi temuan <em>lessons learned</em> sebagai langkah cek spesifik pada daftar periksa PM</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan akibat pemeliharaan (<em>maintenance-induced failure</em>); optimalisasi tugas PM/CBM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tarik riwayat kegagalan aset selama 24 bulan beserta kode deteksi dan <em>TBF</em>. 2) Cek apakah kegagalan terjadi tepat sebelum jadwal PM (interval terlalu panjang) atau tepat sesudah PM (kualitas pengerjaan bermasalah). 3) Sesuaikan interval atau ubah metode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: analisis <em>TBF</em> menunjukkan 70% kerusakan pompa terjadi dalam 20 hari sesudah <em>overhaul</em> tahunan akibat salah <em>alignment</em>—tindakan terbaik bukan mempercepat jadwal <em>overhaul</em>, melainkan memperpanjang interval dan memperbaiki prosedur <em>alignment</em>. Latihan: sebutkan tanda di basis data bahwa suatu tugas PM perlu dihentikan atau diubah menjadi CBM. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Rancang bangun strategi RCM penuh lintas seluruh pabrik berada pada rumpun Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan penanda <em>infant mortality</em> Bab 10D dan metode deteksi Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menambah frekuensi bongkar pasang preventif setiap kali terjadi kerusakan tanpa memeriksa apakah akar masalahnya bersifat acak.</p>
  </details>
  <details>
  <summary><h3>C. Umpan Balik ke Desain Proyek Baru (<em>Design Review Gate</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan pelajaran kegagalan berulang ke dalam daftar periksa tinjauan desain (<em>Design Review</em>) sebelum pabrik baru atau modifikasi dibangun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar 5 butir pemeriksaan wajib (<em>lessons-learned design gate</em>) bagi insinyur proyek sebelum membeli mesin baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa biaya memperbaiki kesalahan desain di kertas jauh lebih murah dibanding sesudah mesin beroperasi</li>
    <li>Kewajiban tim proyek berkonsultasi ke basis pengetahuan kelas aset sebelum menyetujui <em>datasheet</em> teknis</li>
    <li>Contoh koreksi desain klasik: akses ruang <em>lifting</em>, posisi <em>drain point</em>, <em>flush plan</em>, pemilihan material anti-korosi</li>
    <li>Pencatatan bukti bahwa <em>lessons learned</em> telah ditinjau pada <em>project gate approval</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gerbang tinjauan desain (<em>design review gate</em>); keandalan sejak desain (<em>design for reliability</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat langkah wajib "Cek Top 5 Lessons Learned Armada" pada formulir <em>design review</em>. 2) Tarik data kegagalan 5 tahun terakhir untuk kelas mesin yang akan dibeli. 3) Cantumkan perbaikan wajib langsung ke spesifikasi tender.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek perluasan pabrik belajar dari riwayat korosi bawah isolasi (CUI) di pabrik lama dengan langsung mewajibkan lapisan <em>coating</em> khusus dan penutup <em>jacketing</em> kedap air di kontrak spesifikasi konstruksi. Latihan: sebutkan dua keuntungan memasukkan tim pemeliharaan dan basis data kegagalan sejak tahap <em>design review</em>. (Sumber: NASA Lessons Learned Information System (LLIS), NASA Procedural Requirements; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Manajemen proyek konstruksi EPC penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengubah histori pabrik lama menjadi keunggulan keandalan pabrik masa depan.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan aset baru dari tim proyek ke operasi tanpa memeriksa riwayat masalah aset sejenis sebelumnya.</p>
  </details>
  <details>
  <summary><h3>D. Umpan Balik ke Pengadaan &amp; Daftar Pemasok Disetujui (<em>AVL</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan bukti kegagalan terkodekan untuk memperketat spesifikasi suku cadang, mencegah komponen palsu, dan mengevaluasi pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan bukti teknis berbasis data saat mengusulkan penghapusan suatu merek suku cadang bermasalah dari <em>AVL</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan merek/nomor <em>part</em> komponen yang gagal di template basis data (Bab 6)</li>
    <li>Membedakan harga beli awal murah vs <em>Total Cost of Ownership</em> (biaya henti berulang)</li>
    <li>Pemanfaatan <em>cluster CCF</em> cacat lot sebagai dasar evaluasi kinerja pemasok (<em>vendor scorecard</em>)</li>
    <li>Pembaruan kriteria inspeksi barang masuk (<em>receiving inspection</em>) untuk komponen rawan palsu/cacat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar pemasok disetujui (<em>Approved Vendor List</em>, AVL); <em>Total Cost of Ownership</em> (TCO).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Filter basis data berdasarkan Manufacturer / Part_Number untuk menghitung laju gagal tiap merek. 2) Bandingkan terhadap jam operasi dan biaya <em>downtime</em>. 3) Kirim laporan faktual ke pengadaan untuk memperbarui spesifikasi atau daftar AVL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan generik yang harganya 30% lebih murah terbukti gagal 3 kali lebih cepat dari merek standar—menimbulkan kerugian <em>downtime</em> 12 kali lipat selisih harga belinya; data ini meyakinkan pengadaan mengunci merek berkualitas di <em>AVL</em>. Latihan: sebutkan dua data wajib yang harus Anda bawa saat bernegosiasi dengan tim pengadaan soal suku cadang bermutu rendah. (Sumber: ISO 55001:2024, Asset management system — Requirements; ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Prosedur tender pengadaan komersial dan negosiasi harga kontrak berada di luar lingkup teknis buku.</p>
  <h4>Keterkaitan</h4><p>Menutup umpan balik ke faktor penyebab rantai pasok di Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pemasok suku cadang kritis hanya berdasarkan harga terendah tanpa pernah memeriksa data riwayat keandalan.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah Pelajaran Menjadi Standar Kerja Permanen (<em>Poka-Yoke</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hierarki kekuatan perbaikan: dari pengingat tertulis (paling lemah) menuju desain fisik anti-salah (paling kuat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan usulan rekomendasi dari 3 kartu <em>lessons learned</em> menurut hierarki keandalan pencegahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Level 1 (paling kuat): eliminasi/rekayasa ulang fisik (<em>poka-yoke</em>, anti-salah pasang, ganti material)</li>
    <li>Level 2 (sedang): pembaruan daftar periksa PM, <em>sensor alarm</em>, atau prosedur baku terukur</li>
    <li>Level 3 (paling lemah): sekadar peringatan email, memo, atau "pelatihan ulang agar lebih teliti"</li>
    <li>Mengapa rekomendasi Level 3 hampir selalu memicu terulangnya kegagalan yang sama dalam 1–2 tahun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hierarki pengendalian perbaikan; desain anti-salah (<em>poka-yoke</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi setiap usulan tindakan di kartu <em>lessons learned</em>. 2) Dorong tim selalu mencari minimal opsi Level 1 atau Level 2. 3) Bila hanya Level 3 yang memungkinkan sementara waktu, beri tenggat peninjauan ulang berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mencegah kesalahan sambung selang <em>seal flush</em>, memasang kopling berbeda ukuran/warna (Level 1 <em>poka-yoke</em>) jauh lebih permanen daripada menempelkan stiker peringatan bertuliskan "Hati-hati jangan tertukar" (Level 3). Latihan: ubah rekomendasi Level 3 "harap periksa level oli lebih teliti" menjadi perbaikan Level 2 atau Level 1. (Sumber: MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS); ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Selaras dengan prinsip hierarki pengendalian risiko K3L namun fokus pada keandalan aset mekanis.</p>
  <h4>Keterkaitan</h4><p>Menopang pengambilan keputusan di forum <em>FRB</em> Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengisi 90% kolom rekomendasi dengan kalimat "beri sosialisasi ulang ke teknisi" tanpa menyentuh penyebab sistemik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Alur FRACAS dan Peran Failure Review Board (FRB)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan disiplin siklus tertutup MIL-STD-2155 (<em>FRACAS</em>) dan mekanisme tata kelola <em>Failure Review Board</em> dalam mengawal kasus berulang hingga tuntas.</p>
  <details>
  <summary><h3>A. Arsitektur Siklus Tertutup <em>FRACAS</em> (MIL-STD-2155)</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan empat pilar disiplin <em>FRACAS</em>—pelaporan, analisis, tindakan korektif, dan verifikasi efektivitas—yang menjaga basis data tetap hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi basis pengetahuan kegagalan di dalam alur lima langkah <em>FRACAS</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1) <em>Failure Reporting</em>: penangkapan kejadian terstruktur di basis data</li>
    <li>2) <em>Failure Analysis</em>: investigasi akar masalah &amp; pengkodean tervalidasi</li>
    <li>3) <em>Corrective Action</em>: penetapan perbaikan teknis/sistem (detail eksekusi di Buku 09)</li>
    <li>4) <em>Effectivity &amp; Verification</em>: pencatatan tanggal/nomor seri penerapan perbaikan serta pembuktian hilangnya kekambuhan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>FRACAS</em> (<em>Failure Reporting, Analysis, and Corrective Action System</em>); efektivitas tindakan (<em>effectivity</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat diagram alur 1 halaman yang menunjukkan siapa melakukan apa di tiap langkah. 2) Tetapkan SLA waktu respons untuk kasus kritis (misal ≤ 48 jam laporan awal). 3) Wajibkan bukti efektivitas sebelum status ditutup permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencatat tanggal tepat perubahan tipe <em>gasket</em> (Effectivity: 2026-06-15) di tabel <em>FRACAS</em> memungkinkan grafik tren langsung membuktikan apakah kegagalan turun sesudah tanggal tersebut. Latihan: sebutkan mengapa kolom <em>effectivity date</em> sangat penting bagi evaluasi <em>lessons learned</em>. (Sumber: MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS)).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme penugasan dan eskalasi keterlambatan tindakan harian dirinci di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin tata kelola yang menggerakkan basis pengetahuan setiap minggu.</p>
  <h4>Kesalahan umum</h4><p>Menutup tiket <em>FRACAS</em> hanya karena instruksi perbaikan sudah ditulis di atas kertas, sebelum terbukti di lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Peran dan Komposisi <em>Failure Review Board</em> (FRB)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kewenangan dewan lintas fungsi <em>FRB</em> dalam memprioritaskan kasus, memutuskan analisis mendalam, dan menyetujui penutupan <em>lessons learned</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur anggota dan kewenangan dasar satu forum <em>FRB</em> tingkat pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anggota inti: pimpinan keandalan (ketua), wakil operasi, pemeliharaan, rekayasa proses/desain, dan mutu/K3L</li>
    <li>Wewenang FRB: menetapkan kasus mana yang wajib diinvestigasi, mengalokasikan sumber daya uji, dan menyetujui penutupan kasus</li>
    <li>Irama rapat stabil: mingguan (triage cepat 30 mnt) dan bulanan (tinjauan tren 60–90 mnt)</li>
    <li>Fokus pembahasan tetap berbasis bukti dan dampak risiko, bukan politik departemen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Failure Review Board</em> (FRB); <em>triage</em> kegagalan; wewenang penutupan (<em>closure authority</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan piagam (<em>charter</em>) 1 halaman berisi daftar anggota, jadwal, dan wewenang FRB. 2) Sediakan daftar ringkas kasus terbuka sebelum rapat dimulai. 3) Rekam keputusan dan pemilik aksi langsung di layar saat rapat berlangsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat terjadi perdebatan apakah pompa rusak karena cacat produksi vendor atau cara operasi salah, FRB memutuskan mengirim sampel ke uji laboratorium dan menunda penutupan hingga fakta fisik kembali. Latihan: sebutkan tiga departemen minimum yang wajib hadir agar keputusan FRB efektif. (Sumber: MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS)).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan komite keselamatan eksekutif korporasi dikelola di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi forum antar-pabrik pada Bab 11E dengan mekanisme keputusan tingkat pabrik.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan FRB berjalan tanpa pejabat berwenang sehingga keputusan perubahan desain selalu macet menunggu persetujuan.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria <em>Triage</em> dan Eskalasi Kasus ke Investigasi Mendalam</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan objektif untuk memisahkan kasus ringan (cukup kode &amp; log) dari kasus kritis yang wajib dibawa ke rapat FRB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks <em>triage</em> 3 tingkat (Rendah, Sedang, Tinggi) berdasarkan frekuensi dan konsekuensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat Rendah: kejadian tunggal berdampak kecil → cukup catat kode standar &amp; verifikasi mingguan</li>
    <li>Tingkat Sedang: berulang ≥ 2× dalam 12 bulan atau <em>downtime</em> signifikan → tinjau <em>AAR</em> + kartu <em>lessons learned</em></li>
    <li>Tingkat Tinggi: dampak K3L besar, CCF, <em>downtime</em> kritis, atau ulangan cepat → wajib eskalasi penuh FRB &amp; RCFA</li>
    <li>Keuntungan <em>triage</em>: menjaga agar tim ahli tidak kehabisan energi mengurus kasus kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Triage</em> kegagalan; batas eskalasi (<em>escalation threshold</em>); beban kerja tim ahli.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Definisikan ambang angka jelas untuk <em>downtime</em> dan jumlah ulangan (<em>repeat count</em>). 2) Terapkan saringan otomatis pada tabel basis data untuk menandai kasus yang melewati ambang. 3) Bawa hanya kasus Tingkat Sedang &amp; Tinggi ke agenda utama FRB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aturan eskalasi pabrik menetapkan "setiap pompa kritis yang gagal 2 kali dalam 6 bulan otomatis naik ke agenda FRB bulan ini"—sehingga kegagalan kronis tertangkap sebelum berubah menjadi kerusakan katastropik. Latihan: tentukan ambang eskalasi praktis untuk aset <em>cooling tower</em> di fasilitas Anda. (Sumber: MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS); ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Metode investigasi akar masalah terinci (5-Why, <em>Logic Tree</em>, <em>TapRooT</em>) berada di buku investigasi khusus.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan pemeringkatan risiko Bab 5D dan diagram <em>Jack-Knife</em> Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Membawa semua 100 gangguan kecil dalam satu rapat FRB sehingga tidak ada kasus serius yang sempat dibahas mendalam.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi <em>Zero Recurrence</em> Sebelum Menutup Kasus Kronis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan periode pemantauan (<em>watch period</em>) pasca-perbaikan guna membuktikan bahwa kegagalan berulang benar-benar telah berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan durasi <em>watch period</em> realistis sesuai rata-rata interval kegagalan sebelumnya (TBF).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip <em>watch period</em>: pantau minimal <strong>2–3 ×</strong> jarak waktu antar-kegagalan historis sebelumnya</li>
    <li>Jika kasus sebelumnya rusak tiap 2 bulan, jangan ditutup permanen baru 1 minggu setelah perbaikan!</li>
    <li>Status antara: Implemented — Monitoring sebelum diubah menjadi Closed — Verified Effective</li>
    <li>Jika kerusakan kembali muncul dalam <em>watch period</em>, buka ulang kasus sebagai <em>ineffective corrective action</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Periode pemantauan (<em>watch period</em>); status Monitoring; bukti nihil kekambuhan (<em>zero recurrence</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rata-rata TBF sebelum perbaikan diterapkan. 2) Tetapkan tenggat tinjauan efektivitas pada minimal 2 × TBF (atau minimal 6 bulan bila sangat jarang). 3) Periksa basis data tepat pada tanggal tinjauan untuk memastikan nol kekambuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>seal</em> pompa yang tadinya gagal tiap 3 bulan dimodifikasi pada Januari; statusnya disetel Monitoring hingga Juli–Oktober (6–9 bulan) sebelum dinyatakan efektif dan kartu <em>lessons learned</em>-nya diresmikan sebagai praktik berhasil. Latihan: hitung <em>watch period</em> minimum jika sebuah katup biasanya macet setiap 4 bulan. (Sumber: MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS)).</p>
  <h4>Batas Cakupan</h4><p>Uji statistik perubahan laju kegagalan formal (<em>Crow-AMSAA</em>) berada di buku rekayasa keandalan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas metrik keberhasilan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menutup kasus kronis pada hari yang sama saat suku cadang baru selesai dipasang.</p>
  </details>
  <details>
  <summary><h3>E. Menghubungkan <em>FRACAS</em> dengan Integrasi Proses Buku 20</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas transisi antara disiplin basis pengetahuan/pembelajaran (buku ini) dan integrasi sistem menyeluruh lintas pabrik (Buku 20).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar 4 antarmuka utama yang harus diserahkan dari tim basis pengetahuan ke tim integrasi proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antarmuka 1: kamus kode terkendali Mode/Mechanism/Cause</li>
    <li>Antarmuka 2: repositori kartu <em>lessons learned</em> bertag aktif</li>
    <li>Antarmuka 3: rekap tren <em>bad actor</em> dan peringatan CCF armada</li>
    <li>Antarmuka 4: hasil verifikasi <em>watch period</em> dan efektivitas perubahan standar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka proses (<em>process interface</em>); tata kelola terpadu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Petakan keempat keluaran utama buku ini sebagai input proses tinjauan manajemen dan proyek. 2) Pastikan pemilik proses (<em>process owner</em>) saling menyepakati format dan jadwal serah terima bulanan. 3) Hindari duplikasi pencatatan antar tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap tanggal 5, tim basis pengetahuan menyerahkan satu halaman ringkasan tren dan daftar <em>lessons learned</em> terbaru ke rapat integrasi proses pabrik (Buku 20) agar langsung menjadi agenda penyesuaian SOP dan rencana kerja. Latihan: sebutkan dua masalah bila proses <em>FRACAS</em> berjalan terpisah total dari perencanaan pemeliharaan rutin. (Sumber: MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS); ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Arsitektur integrasi proses menyeluruh dibahas secara utuh pada Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menutup alur tata kelola menuju pengukuran kinerja pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membangun basis data kegagalan yang rapi namun tidak pernah terhubung dengan rapat pengambilan keputusan rutin manajemen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Indikator Kinerja (KPI) Basis Pengetahuan dan Pencegahan Kekambuhan</h2></summary>
<p><strong>Catatan:</strong> Menyusun keseimbangan antara indikator proses (<em>leading</em>) dan indikator hasil (<em>lagging</em>) untuk membuktikan nilai nyata basis pengetahuan bagi perusahaan.</p>
  <details>
  <summary><h3>A. Memisahkan KPI <em>Leading</em> (Kesehatan Proses) vs <em>Lagging</em> (Hasil Bisnis)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa manajemen harus memantau indikator kualitas proses harian di samping angka penurunan <em>downtime</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih 3 KPI <em>leading</em> dan 3 KPI <em>lagging</em> paling relevan untuk memantau kinerja basis pengetahuan kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Leading KPI</em>: skor kelengkapan &amp; akurasi kode (DQ %), % kasus AAR selesai ≤ 48 jam, % kartu <em>lessons learned</em> ditinjau tepat waktu</li>
    <li><em>Lagging KPI</em>: jumlah/persentase <em>repeat failure</em> (≤ 30 hari &amp; tahunan), total <em>downtime</em> <em>bad actor</em>, nilai MTBF populasi kritis</li>
    <li>Mengapa terlalu banyak KPI (misal 25 indikator) membuat tim kehilangan fokus aksi</li>
    <li>Aturan penyajian: pasangkan 1 indikator aktivitas dengan 1 indikator dampak nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indikator proses (<em>leading indicator</em>); indikator hasil (<em>lagging indicator</em>); keseimbangan metrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih maksimal 5–6 KPI inti untuk dasbor bulanan. 2) Tetapkan definisi rumus, sumber data, frekuensi ukur, dan target jelas untuk tiap KPI. 3) Tinjau tren tiap kuartal bersama FRB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menargetkan "20 kartu <em>lessons learned</em> per bulan" (aktivitas mentah) justru memicu kartu berkualitas rendah; jauh lebih sehat menargetkan <strong>skor akurasi kode ≥ 90%</strong> (<em>leading</em>) dan <strong>penurunan <em>repeat failure</em> ≥ 30%</strong> (<em>lagging</em>). Latihan: kelompokkan "rasio deteksi via CBM" dan "total jam henti pompa" ke dalam <em>leading</em> atau <em>lagging</em>. (Sumber: ISO 55001:2024, Asset management system — Requirements; ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Sistem <em>Balanced Scorecard</em> korporasi secara penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasbor satu halaman Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau KPI <em>lagging</em> tahunan sehingga terlambat menyadari bahwa disiplin pengkodean data sudah runtuh sejak enam bulan lalu.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Rasio Kekambuhan (<em>Repeat Failure Rate</em>)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan metrik paling langsung untuk mengukur keberhasilan buku ini: seberapa besar proporsi kegagalan yang sebenarnya pengulangan masalah lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase <em>repeat failure</em> tahunan dari daftar kejadian terkodekan di basis data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi operasional: kegagalan dengan kombinasi Asset_ID + Maintainable_Item + Failure_Mode yang sama berulang dalam periode evaluasi (misal 12 bulan)</li>
    <li>Rumus: Repeat Failure Rate = (Jumlah kejadian berulang / Total kegagalan) × 100%</li>
    <li>Pemisahan <em>rework</em> cepat (≤ 30 hari) dari kekambuhan kronis (31–365 hari)</li>
    <li>Target penurunan bertahap per tahun sebagai bukti nyata pembelajaran organisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio kegagalan berulang (RFR) [%]; <em>chronic repeat</em> vs <em>short-term rework</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Urutkan data berdasarkan Asset_ID, Maintainable_Item, Mode, dan tanggal. 2) Tandai setiap kejadian kedua dan seterusnya dalam jendela 12 bulan sebagai Repeat = YES. 3) Bagi jumlah Repeat dengan total kejadian dan pantau trennya tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 60 kegagalan pompa selama setahun, 18 di antaranya merupakan kejadian ulangan dari <em>mode</em> dan unit yang sama (RFR = 30%). Setelah perbaikan <em>seal flush</em> dan pembaruan SOP, tahun berikutnya turun menjadi 8 dari 45 kejadian (RFR = 17,8%). Latihan: sebutkan mengapa <em>RFR</em> lebih mudah dipahami operator dibanding angka eksponensial λ. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS)).</p>
  <h4>Batas Cakupan</h4><p>Analisis survival lanjutan untuk peristiwa berulang (<em>recurrence rate / MCF</em>) berada di luar fokus pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi metrik bintang utara (<em>north-star metric</em>) seluruh program pencegahan kegagalan berulang.</p>
  <h4>Kesalahan umum</h4><p>Menghitung <em>repeat failure</em> hanya untuk aset sama persis tanpa memantau pengulangan <em>cause</em> sama pada aset sejenis lainnya.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Waktu Siklus Belajar (<em>Time-to-Learn / Time-to-Share</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memantau kecepatan organisasi mengubah satu kegagalan kritis menjadi kartu <em>lessons learned</em> yang terbit dan terbaca lintas pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata hari kerja dari tanggal kejadian gagal hingga tanggal publikasi peringatan <em>fleet alert</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik 1: Waktu dari kejadian → <em>draft</em> laporan tervalidasi (T_analyze)</li>
    <li>Metrik 2: Waktu dari <em>cause</em> terkonfirmasi → distribusi kartu <em>lessons learned</em> (T_share)</li>
    <li>Target tipikal: peringatan darurat CCF/K3L ≤ <strong>48–72 jam</strong>, kartu standar ≤ <strong>30 hari</strong></li>
    <li>Identifikasi titik hambatan persetujuan (<em>approval bottleneck</em>) yang memperlambat distribusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu siklus belajar (<em>time-to-share</em>); <em>approval bottleneck</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat dua cap waktu wajib: Event_Date dan Alert_Published_Date. 2) Hitung selisih hari untuk setiap kasus <em>alert</em>. 3) Evaluasi kasus yang memakan waktu lebih dari 30 hari untuk memangkas birokrasi persetujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah pompa mengalami cacat desain lalu membutuhkan <strong>5 bulan</strong> untuk melewati 6 lapis tanda tangan sebelum diperingatkan ke pabrik lain, dua pabrik cabang mungkin sudah mengalami kerusakan serupa di bulan ke-2 dan ke-3. Latihan: sebutkan satu cara mempercepat publikasi peringatan dini tanpa mengorbankan kebenaran fakta. (Sumber: NASA Lessons Learned Information System (LLIS), NASA Procedural Requirements; ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran SLA layanan tiket TI berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Mendukung efektivitas peringatan <em>push</em> pada Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menahan peringatan risiko tinggi berbulan-bulan semata-mata menunggu laporan forensik akhir lengkap 100%.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Nilai Finansial Pencegahan (<em>Cost Avoidance</em>) Secara Jujur</h3></summary>
  <p><strong>Catatan:</strong> Memberikan pendekatan konservatif untuk memperkirakan penghematan biaya dari kegagalan yang berhasil dicegah tanpa melebih-lebihkan angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu estimasi konservatif <em>cost avoidance</em> ketika sebuah <em>lessons learned</em> berhasil mencegah kerusakan serupa di pabrik lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen biaya langsung: suku cadang, jam lembur perbaikan, biaya kontraktor</li>
    <li>Komponen biaya tak langsung (bila terukur jelas): kehilangan margin produksi selama <em>downtime</em></li>
    <li>Prinsip konservatif: hitung hanya biaya langsung + kehilangan produksi terverifikasi dan minta paraf keuangan</li>
    <li>Manfaat estimasi nilai: menjaga dukungan anggaran pimpinan puncak bagi program keandalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penghindaran biaya (<em>cost avoidance</em>); kredibilitas angka finansial.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat biaya aktual dari 1 kejadian gagal asli di Pabrik A. 2) Saat Pabrik B menemukan gejala serupa lebih awal berkat <em>alert</em> (sebelum pecah total), hitung selisih biaya perbaikan dini vs gagal total. 3) Verifikasi asumsi bersama bagian keuangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peringatan retak <em>impeller</em> dari Pabrik A membuat Pabrik B mengganti <em>impeller</em> saat jadwal <em>planned shutdown</em> (biaya Rp 15 juta) alih-alih mengalami <em>breakdown</em> darurat 3 hari (estimasi Rp 120 juta); penghematan konservatifnya dicatat Rp 105 juta dengan catatan verifikasi keuangan. Latihan: mengapa melebih-lebihkan angka <em>cost avoidance</em> justru membahayakan kepercayaan manajemen? (Sumber: ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Akuntansi biaya modal dan perhitungan <em>ROI/NPV</em> penuh ditangani departemen keuangan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat posisi program saat tinjauan manajemen tahunan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim penghematan jutaan dolar dari "risiko imajiner" tanpa bukti fisik aset terdampak yang benar-benar diperiksa.</p>
  </details>
  <details>
  <summary><h3>E. Mencegah Manipulasi Metrik (<em>Goodhart's Law</em>) pada Evaluasi Tim</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan risiko ketika indikator berubah menjadi target kaku sehingga memicu penyembunyian data atau penulisan laporan kosmetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dua gejala manipulasi metrik pelaporan kegagalan dan merancang penyeimbang alaminya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip <em>Goodhart's Law</em>: begitu sebuah metrik menjadi target hukuman, ia berhenti menjadi ukuran yang baik</li>
    <li>Gejala klasik: menyembunyikan gangguan 3 jam sebagai "inspeksi rutin", atau menunda penutupan tiket</li>
    <li>Penyeimbang: gunakan audit sampel independen (Bab 7D) dan tinjau <strong>tren lintas beberapa metrik sekaligus</strong></li>
    <li>Selalu komunikasikan bahwa tujuan metrik adalah belajar dan mencegah kerusakan, bukan menghukum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hukum Goodhart; penyimpangan pelaporan; indikator penyeimbang (<em>counter-metric</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pasangkan setiap metrik efisiensi (misal <em>jumlah kegagalan turun</em>) dengan metrik mutu (misal <em>audit kelengkapan &amp; akurasi sampel</em>). 2) Cek apakah ada lonjakan mencurigakan pada kategori "lain-lain/penyesuaian". 3) Lindungi pelapor yang jujur mengungkap masalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat target MTBF dinaikkan terlalu agresif tanpa audit sampel, kejadian macet kecil tiba-tiba berhenti dicatat sementara total kehilangan waktu produksi pabrik justru tidak membaik—bukti nyata terjadinya distorsi pelaporan. Latihan: sebutkan satu indikator penyebut yang dapat membongkar bila suatu pabrik sengaja menyembunyikan kejadian rusak kecil. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Melengkapi diskusi insentif antar-pabrik pada Bab 11F.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan etika pengukuran menjelang penutupan buku di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan mutasi atau sanksi hanya berdasarkan satu angka KPI mentah tanpa memeriksa konteks dan kualitas data.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Jalan Implementasi, Retensi Pengetahuan, dan Keberlanjutan</h2></summary>
<p><strong>Catatan:</strong> Menyusun rencana praktis penerapan bertahap 90 hari hingga 1 tahun agar program basis pengetahuan kegagalan berjalan langgeng tanpa bergantung pada satu tokoh.</p>
  <details>
  <summary><h3>A. Strategi <em>Pilot Project</em> 90 Hari pada Satu Unit atau Kelas Aset</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan memulai dari lingkup kecil bernilai tinggi daripada meluncurkan sistem raksasa serentak di seluruh pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana <em>pilot</em> 90 hari dengan sasaran, tim kecil, dan metrik keberhasilan yang jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bulan 1 (Pondasi): pilih 3–5 kelas aset kritis, kunci kamus Mode/Mechanism/Cause, siapkan template (Bab 6)</li>
    <li>Bulan 2 (Eksekusi): mulai pencatatan baku, latih teknisi 30 menit, jalankan tinjauan verifikasi mingguan</li>
    <li>Bulan 3 (Nilai Nyata): sajikan Pareto pertama, terbitkan 2–3 kartu <em>lessons learned</em>, dan ukur skor DQ</li>
    <li>Gunakan keberhasilan <em>pilot</em> untuk mendapatkan dukungan perluasan ke unit lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Proyek percontohan (<em>pilot project</em>); kemenangan cepat (<em>quick win</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih satu area yang punya masalah berulang jelas namun pimpinannya terbuka terhadap perbaikan. 2) Gunakan alat sederhana dulu (spreadsheet tervalidasi atau formulir internal). 3) Presentasikan hasil konkret pengurangan gangguan pada hari ke-90.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek <em>pilot</em> 90 hari hanya pada 20 pompa proses utama berhasil menemukan 1 akar masalah penyumbatan <em>flush line</em> yang langsung menghemat 18 jam <em>downtime</em>—membuat seluruh area pabrik lain antre meminta diikutsertakan. Latihan: pilih satu area atau kelas aset paling cocok untuk proyek <em>pilot</em> 90 hari di fasilitas Anda. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Pengadaan proyek ERP/IT berskala korporasi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 1–17 ke dalam langkah pertama yang dapat dijalankan besok.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan 12 bulan merancang arsitektur perangkat lunak sempurna tanpa pernah mencatat satu pun kegagalan nyata.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Peran Sederhana: <em>Champion</em>, <em>Steward</em>, dan Kontributor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kejelasan tanggung jawab tanpa perlu membuat departemen baru yang membengkakkan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pembagian tugas ringkas untuk 4 peran inti pengelola basis pengetahuan kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Executive Sponsor</em>: memberi ruang waktu, melindungi budaya jujur, dan meninjau tren kuartalan</li>
    <li><em>Knowledge / Taxonomy Steward</em>: menjaga kamus kode, audit sampel bulanan, dan validasi kartu <em>lessons learned</em></li>
    <li><em>Reliability Engineer / Analyst</em>: mengolah tren Pareto, MTBF, CCF, dan memfasilitasi FRB</li>
    <li><em>Field Contributors</em> (teknisi &amp; operator): melaporkan fakta awal, mengambil foto <em>as-failed</em>, dan mengikuti <em>AAR</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pembagian peran (RACI sederhana); penjaga pengetahuan (<em>knowledge steward</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tunjuk satu <em>Steward</em> utama (umumnya insinyur keandalan senior) dengan alokasi waktu nyata (misal 2–4 jam/minggu). 2) Pastikan peran ditulis dalam uraian tugas atau sasaran kerja tahunan. 3) Siapkan cadangan (<em>backup steward</em>) agar sistem tidak mati saat ia cuti/mutasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan paling umum di tahun kedua terjadi ketika satu-satunya pengelola basis data dipromosikan ke departemen lain tanpa pernah melatih <em>backup steward</em>. Latihan: sebutkan satu risiko utama jika program tidak memiliki <em>Executive Sponsor</em> yang mendukung waktu kerja teknisi. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 55001:2024, Asset management system — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Struktur organisasi HR korporat menyeluruh berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menopang keberlanjutan tata kelola pada Subbab 18D.</p>
  <h4>Kesalahan umum</h4><p>Membebankan seluruh pengumpulan data, audit, investigasi, dan pelatihan pada satu orang insinyur baru tanpa dukungan manajemen.</p>
  </details>
  <details>
  <summary><h3>C. Peta Perluasan Tahun Pertama (Dari Satu Unit ke <em>Antarplant</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tahapan ekspansi realistis dari kuartal ke kuartal agar mutu data tetap terjaga saat jumlah pengguna membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tahapan pertumbuhan program dari Kuartal 1 hingga Kuartal 4 tahun pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Q1: <em>Pilot</em> sukses pada kelas aset kritis utama (Bab 18A)</li>
    <li>Q2: Perluasan ke seluruh aset produksi inti pabrik pertama &amp; aktifkan <em>living FMEA</em></li>
    <li>Q3: Standarisasi kamus kode dengan pabrik kedua &amp; mulai sesi <em>inter-plant reliability call</em></li>
    <li>Q4: Audit tinjauan tahunan ISO 55001/ISO 9001, pensiunkan kartu usang, dan rancang target tahun kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi bertahap (<em>phased rollout</em>); kematangan sistem (<em>maturity roadmap</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jangan berpindah ke fase berikutnya sebelum skor kualitas data (DQ) fase sebelumnya stabil ≥ 85%. 2) Dokumentasikan <em>lessons learned</em> dari proses implementasi itu sendiri. 3) Sesuaikan kecepatan perluasan dengan kesiapan tim lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik menunda ekspansi ke pabrik kedua selama 1 bulan untuk menyempurnakan daftar pilihan kode <em>failure cause</em> yang awalnya masih membingungkan—hasilnya proses adopsi pabrik kedua berjalan dua kali lebih mulus. Latihan: sebutkan satu syarat lulus (<em>exit criteria</em>) sebelum memperluas program ke departemen baru. (Sumber: ISO 55001:2024, Asset management system — Requirements; ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements).</p>
  <h4>Batas Cakupan</h4><p>Rencana investasi IT multi-tahun dikelola departemen teknologi informasi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan dimensi <em>antarplant</em> Bab 11 ke jadwal pertumbuhan.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan perluasan ke 5 pabrik sekaligus padahal di pabrik pertama saja pengkodean masih acak.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Keberlanjutan Saat Pimpinan atau Sistem TI Berganti</h3></summary>
  <p><strong>Catatan:</strong> Menyusun mekanisme ketahanan (<em>institutional resilience</em>) agar pengetahuan tidak hilang bila aplikasi diganti atau manajer baru masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun 3 aturan pencadangan dan portabilitas data agar arsip kegagalan bertahan melintasi generasi perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan kamus kode dan master tabel dalam format terbuka yang mudah diekspor (CSV/XLSX/PDF)</li>
    <li>Pisahkan <em>kepemilikan aturan proses</em> (SOP tertulis) dari <em>merek perangkat lunak</em></li>
    <li>Lakukan tinjauan manajemen tahunan (Management Review) untuk meninjau KPI dan anggaran pemeliharaan arsip</li>
    <li>Jaga <em>onboarding</em> insinyur baru selalu mencakup pengenalan cara mencari <em>lessons learned</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Portabilitas data (<em>data portability</em>); ketahanan institusional (<em>institutional resilience</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan seluruh data historis dapat diekspor utuh kapan saja dalam format terbuka tanpa terkunci vendor. 2) Simpan salinan kamus kode dan panduan taksonomi dalam sistem pengendalian dokumen resmi. 3) Masukkan topik basis pengetahuan ke kurikulum orientasi karyawan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika perusahaan bermigrasi dari spreadsheet lokal ke sistem ERP/CMMS baru, seluruh histori 5 tahun berhasil diimpor dalam 2 hari karena sudah berstruktur bersih dan tersimpan dalam format CSV terstandar. Latihan: sebutkan dua langkah sederhana agar pengetahuan tetap aman bila aplikasi wiki internal dihentikan tahun depan. (Sumber: ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 55001:2024, Asset management system — Requirements; ISO 9001:2015, Klausul 7.1.6 Organizational Knowledge).</p>
  <h4>Batas Cakupan</h4><p>Prosedur keamanan siber dan <em>disaster recovery</em> server TI berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup ancaman amnesia organisasi dari sisi teknologi dan kepemimpinan.</p>
  <h4>Kesalahan umum</h4><p>Mengunci seluruh riwayat kegagalan di dalam satu aplikasi berformat tertutup tanpa pernah mengekspor cadangan tahunan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Akhir &amp; Jembatan ke Seri Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan checklist satu halaman kesiapan menyeluruh program basis pengetahuan kegagalan beserta rujukan tegas ke buku terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit kesiapan keseluruhan sistem pengetahuan kegagalan di fasilitas Anda menggunakan 8 butir verifikasi akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1–2: Kamus ISO 14224 &amp; batas aset terdokumentasi + kolom Mode/Mechanism/Cause terpisah wajib</li>
    <li>Cek 3–4: Data populasi/eksposur (T_exp) tersedia + penandaan CCF &amp; tautan bukti visual berjalan</li>
    <li>Cek 5–6: Audit kualitas data bulanan aktif + kartu <em>lessons learned</em> 1 halaman siap pakai di titik kerja</li>
    <li>Cek 7–8: Umpan balik ke FMEA/PM/Pengadaan berjalan + peran <em>Steward</em> dan forum FRB resmi aktif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan operasional penuh; transisi antar-buku seri Rekayasa Terapan dan Keandalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nilai setiap butir cek dengan status Belum / Sebagian / Mantap. 2) Fokuskan rencana kuartal depan pada 2 butir dengan skor terendah. 3) Integrasikan keluaran akhir dengan mekanisme verifikasi tindakan (Buku 09), integrasi proses (Buku 20), dan CMMS (Buku 24).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah tim keandalan menemukan 6 butir sudah mantap, tetapi butir penyebut eksposur (T_exp) dan penutupan <em>watch period</em> masih lemah—dua area tersebut langsung dijadikan prioritas perbaikan kuartal berikutnya. Latihan: pilih satu butir terpenting dari kedelapan cek di atas yang akan Anda perbaiki minggu ini. (Sumber: ISO 14224:2016, Collection and exchange of reliability and maintenance data for equipment; ISO 30401:2018 (Amd 1:2022, Amd 2:2024), Knowledge management systems — Requirements; ISO 55001:2024, Asset management system — Requirements; MIL-STD-2155, Failure Reporting, Analysis, and Corrective Action System (FRACAS)).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh ruang lingkup Buku 18; tidak mencakup CMMS penuh (Buku 24), mekanisme tindakan (Buku 09), integrasi proses (Buku 20), audit K3 (Buku 62), atau budaya kerja (Buku 72).</p>
  <h4>Keterkaitan</h4><p>Mengikat keseluruhan 18 bab menjadi satu panduan operasional pencegahan kegagalan berulang siap terapkan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap buku/panduan selesai bila hanya diletakkan di rak tanpa pernah menjalani evaluasi 8 butir kesiapan bersama tim.</p>
  </details>
</details>

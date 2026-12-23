<h1>Mesin yang Terhubung: Integrasi Mesin–MES, OEE, dan Monitoring Energi</h1>

<h2>Daftar Bab Buku 55</h2>

<p><strong>Batas Cakupan:</strong> Integrasi mesin ke level pabrik mencakup koneksi PLC/data hub ke MES tingkat pengantar, pengumpulan OEE (Availability, Performance, Quality) di sisi mesin sesuai ISO 22400-2:2014, downtime tracking dan klasifikasi, monitoring energi per unit produksi (EnPI) mengacu ISO 50001:2018, dashboard sederhana untuk manajer shift, infrastruktur data (tag, historian ringan), studi kasus penghematan terukur, dan batasan keamanan data (peran IT/OT). Arsitektur tingkatan otomasi dan ISA-95 rinci berada di Buku 13; protokol IIoT dan digital twin berada di Buku 24. Tidak membahas implementasi MES/ERP penuh serta tidak membahas audit energi dan manajemen utilitas seluruh pabrik (rumpun Manajemen Energi dan Utilitas Pabrik).</p>

<details>
<summary><h2>Bab 1: Peran Mesin yang Terhubung di Lantai Produksi</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan nilai bisnis dan teknis menghubungkan mesin mandiri ke pelaporan OEE, waktu henti, dan energi tingkat pabrik tanpa mengulang teori ISA-95 penuh (Buku 13).</p>

  <details>
  <summary><h3>A. Dari mesin terisolasi (island of automation) ke visibilitas shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1A menguraikan keterlambatan keputusan, salah catat, dan hilangnya kejadian berhenti singkat (micro-stop) (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mengidentifikasi celah informasi ketika data produksi masih dicatat manual di kertas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterlambatan keputusan, salah catat, dan hilangnya kejadian berhenti singkat (micro-stop)</li>
    <li>Amati alur pencatatan jumlah hasil dan berhenti mesin saat ini</li>
    <li>Hitung jeda waktu sejak mesin berhenti hingga supervisor mengetahuinya (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencatatan manual vs akuisisi otomatis sisi mesin, latensi laporan shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati alur pencatatan jumlah hasil dan berhenti mesin saat ini. 2. Hitung jeda waktu sejak mesin berhenti hingga supervisor mengetahuinya. 3. Prioritaskan otomasi pengambilan 3 data inti: status, hitungan produk, dan kode henti. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Catatan kertas di akhir shift sering menyamarkan 14 micro-stop berdurasi 2 menit menjadi 'mesin jalan normal dengan output kurang'. Latihan: data dasar apa yang paling mendesak diambil otomatis dari mesin? Jawab: status jalan/berhenti, jumlah hasil baik/cacat, dan kode penyebab berhenti.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 1A terbatas pada motivasi penghubungan sisi mesin ke sistem laporan shift tanpa arsitektur ISA-95 rinci (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Berangkat dari Buku 54 (HMI Mesin) menuju 1B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 1A adalah langsung membeli perangkat lunak ERP besar sebelum sumber data di mesin siap.</p>
  </details>
  <details>
  <summary><h3>B. Empat pilar data utama dari mesin ke MES tingkat pengantar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1B menguraikan kontrak data minimum agar laporan antar-mesin seragam dan dapat dibandingkan (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 1B: mengelompokkan data menjadi status operasi, produksi, kualitas, dan energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontrak data minimum agar laporan antar-mesin seragam dan dapat dibandingkan</li>
    <li>Tetapkan daftar tag standar untuk keempat pilar data</li>
    <li>Pastikan setiap mesin memakai definisi 'Running' dan 'Idle' yang sama (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Availability, Performance, Quality (APQ), dan energi aktif kWh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan daftar tag standar untuk keempat pilar data. 2. Pastikan setiap mesin memakai definisi 'Running' dan 'Idle' yang sama. 3. Dokumentasikan satuan SI dan sumber sensor tiap angka. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengisi dan mesin pelabel memakai definisi 'Planned Stop' seragam sehingga perbandingan efisiensi lintas lini menjadi adil. Latihan: sebutkan empat pilar data utama sisi mesin yang dikirim ke MES tingkat pengantar! Jawab: status/downtime, kecepatan/produksi, kualitas (baik/cacat), dan energi.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 1B berhenti pada cakupan data minimum sisi mesin menuju MES.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1A ke 1C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 1B: mengirim ratusan tag mentah tak bermakna tanpa definisi baku.</p>
  </details>
  <details>
  <summary><h3>C. Peta batas terhadap Buku 13 (ISA-95) dan Buku 24 (IIoT)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1C menguraikan fokus pada koneksi data hub/PLC ke MES ringan, OEE, dan energi per unit (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1C, pembaca dapat memahami posisi Buku 55 di antara teori piramida otomasi dan protokol IIoT lanjut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus pada koneksi data hub/PLC ke MES ringan, OEE, dan energi per unit</li>
    <li>Rujuk struktur level 0–4 ISA-95 pada Buku 13</li>
    <li>Rujuk detail protokol MQTT/OPC UA lanjutan serta digital twin pada Buku 24 (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Work unit/work center (IEC 62264), data hub lokal, dan batas ruang lingkup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rujuk struktur level 0–4 ISA-95 pada Buku 13. 2. Rujuk detail protokol MQTT/OPC UA lanjutan serta digital twin pada Buku 24. 3. Gunakan Buku 55 khusus untuk pengumpulan data OEE, downtime, dan energi di sisi mesin. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam Buku 55, satu work unit (mesin pengemas) mengirimkan ringkasan produksi dan kWh tiap siklus/menit ke data hub lokal untuk laporan shift. Latihan: buku mana yang membahas detail protokol IIoT dan digital twin? Jawab: Buku 24.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 1C khusus membedah penegasan batas cakupan terhadap Buku 13 dan Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 1B ke 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 1C berupa mengulang penjelasan teori panjang hierarki ISA-95 yang sudah ada di Buku 13.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan data akurat dari sisi sumber (single source of truth)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1D menguraikan penggunaan stempel waktu (timestamp) seragam dan penghitung tak mudah ter-reset (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 1D adalah mencegah selisih angka antara penghitung HMI mesin dan laporan manajer shift.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan stempel waktu (timestamp) seragam dan penghitung tak mudah ter-reset</li>
    <li>Ambil angka produksi dari penghitung kumulatif PLC, bukan reset lokal bebas</li>
    <li>Sinkronkan jam seluruh PLC/gateway memakai server NTP lokal (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Monotonically increasing counter, sinkronisasi waktu NTP, dan audit data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil angka produksi dari penghitung kumulatif PLC, bukan reset lokal bebas. 2. Sinkronkan jam seluruh PLC/gateway memakai server NTP lokal. 3. Hitung selisih (delta) per interval di sisi penerima laporan. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika operator menekan Reset Counter di HMI saat jaringan putus sesaat, sistem laporan bisa kehilangan catatan 300 botol; penghitung kumulatif mencegah masalah ini. Latihan: mengapa NTP penting pada integrasi banyak mesin? Jawab: menyamakan stempel waktu kejadian lintas lini agar analisis urutan akurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 1D: integritas dasar akuisisi data dari sumber mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1C ke 1E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 1D yaitu menghitung jumlah produksi shift memakai input ketik manual padahal sensor tersedia.</p>
  </details>
  <details>
  <summary><h3>E. Tahapan kesiapan mesin (brownfield vs greenfield)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1E menguraikan pendekatan non-invasif memakai gateway baca-saja untuk mesin lama (brownfield) (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 1E: memilih strategi penghubungan sesuai usia dan kemampuan PLC yang sudah terpasang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan non-invasif memakai gateway baca-saja untuk mesin lama (brownfield)</li>
    <li>Periksa apakah mesin lama memiliki port komunikasi terbuka</li>
    <li>Jika tertutup/tua, pasang sensor paralel (CT arus, sensor foto) ke data hub eksternal (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Brownfield retrofit, sensor tambahan non-kontak, dan integrasi native.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah mesin lama memiliki port komunikasi terbuka. 2. Jika tertutup/tua, pasang sensor paralel (CT arus, sensor foto) ke data hub eksternal. 3. Pastikan modifikasi tidak mengubah logika keselamatan mesin asli. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Matriks penilaian pada 10 mesin pabrik menunjukkan 6 unit greenfield (siap koneksi native) dan 4 unit brownfield tanpa port Ethernet (diarahkan ke jalur retrofit eksternal yang dibahas rinci di subbab 11D). Latihan: kriteria utama memisahkan mesin ke jalur native atau retrofit? Jawab: ketersediaan port/protokol komunikasi terbuka dan status dukungan firmware PLC.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 1E tidak melampaui strategi kesiapan fisik penghubungan mesin lama dan baru.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1D ke 1F.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 1E berupa memodifikasi program PLC mesin lama tanpa backup dan tanpa uji ulang keselamatan.</p>
  </details>
  <details>
  <summary><h3>F. Glosarium istilah inti OEE, downtime, historian, dan IT/OT</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1F menguraikan kesepahaman bahasa antara tim produksi, pemeliharaan, energi, dan IT (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menyamakan pengertian istilah PBT, APT, OEE, kWh/unit, tag, dan demilitarized zone.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesepahaman bahasa antara tim produksi, pemeliharaan, energi, dan IT</li>
    <li>Definisikan tiap singkatan standar ISO 22400-2 dan ISO 50001 dalam satu lembar</li>
    <li>Pastikan formula OEE yang dipakai di Excel dan dashboard sama persis (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OEE, PBT, APT, downtime terencana/tak terencana, EnPI, tag, historian, dan DMZ (Demilitarized Zone).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan tiap singkatan standar ISO 22400-2 dan ISO 50001 dalam satu lembar. 2. Pastikan formula OEE yang dipakai di Excel dan dashboard sama persis. 3. Gunakan nama metrik yang sama di rapat harian shift. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyebut 'Planned Busy Time (PBT)' secara baku menghindari perdebatan apakah jam makan siang harus mengurangi angka Availability atau tidak. Latihan: apa arti istilah EnPI dalam manajemen energi? Jawab: Energy Performance Indicator (indikator kinerja energi, misalnya kWh per unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 1F terbatas pada penyeragaman istilah pengantar Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 menuju Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 1F adalah mencampuradukkan istilah utilisasi aset (TEEP) dengan OEE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Infrastruktur Data Sisi Mesin: Tag, Data Hub, dan Historian Singkat</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan penataan tag terstruktur, fungsi penyangga data hub lokal, dan pencatatan deret waktu ringan (historian) tanpa masuk ke implementasi ERP/MES penuh.</p>

  <details>
  <summary><h3>A. Arsitektur jalur data satu arah: PLC → Data Hub → MES ringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2A menguraikan penggunaan perangkat perantara (data hub/edge collector) sebagai penyangga baca-saja (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memisahkan beban komunikasi analitik dari siklus kendali real-time PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan perangkat perantara (data hub/edge collector) sebagai penyangga baca-saja</li>
    <li>Hubungkan PLC mesin ke data hub lokal melalui koneksi baca-saja (read-only)</li>
    <li>Lakukan penataan satuan dan stempel waktu di data hub (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data hub, read-only polling, store-and-forward, dan beban siklus PLC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan PLC mesin ke data hub lokal melalui koneksi baca-saja (read-only). 2. Lakukan penataan satuan dan stempel waktu di data hub. 3. Kirim data ringkas ke historian/dashboard MES ringan. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 5 dasbor berbeda langsung membaca PLC sekaligus, CPU kontroler dapat terbebani; satu data hub mengumpulkan data 1 kali lalu mendistribusikannya ke semua pembaca. Latihan: manfaat utama fitur store-and-forward pada data hub? Jawab: menyimpan data sementara saat jaringan pabrik putus agar tidak hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 2A terbatas pada arsitektur pengumpul data tingkat mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 1 menuju 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 2A adalah mengizinkan dashboard dan skrip analitik melakukan polling agresif langsung ke CPU PLC.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi penamaan tag dan hierarki folder data</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2B menguraikan skema `[Area]/[Lini]/[Mesin]/[Subsistem]/[Variabel]_[Satuan]` (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 2B: merancang struktur nama tag konsisten agar mudah dicari dan diperluas ke mesin baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema `[Area]/[Lini]/[Mesin]/[Subsistem]/[Variabel]_[Satuan]`</li>
    <li>Tetapkan pola penamaan seragam sebelum membuat tag pertama</li>
    <li>Hindari nama generik seperti `Tag1` atau `DB10_DW4` (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Namespace tag, metadata satuan, tipe data, dan deskripsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan pola penamaan seragam sebelum membuat tag pertama. 2. Hindari nama generik seperti `Tag1` atau `DB10_DW4`. 3. Sertakan satuan (`_C`, `_kWh`, `_pcs`, `_rpm`) di ujung nama atau kolom metadata. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tag `Pabrik1/LiniB/Kemas03/Energi/Total_kWh` langsung menjelaskan lokasi fisik dan satuan tanpa perlu membuka kamus alamat PLC. Latihan: mengapa nama tag berbasis lokasi fisik lebih baik daripada alamat memori? Jawab: tetap bermakna meski perangkat keras atau alamat register PLC diganti.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 2B berhenti pada standarisasi penamaan tag sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2A ke 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 2B: memakai spasi dan karakter khusus acak di dalam nama tag mesin.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan strategi pencuplikan: polling siklik versus deadband/on-change</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2C menguraikan perbedaan data diskret (on-change), data lambat (10–60 s), dan data energi (1–5 mnt) (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2C, pembaca dapat menghemat kapasitas penyimpanan historian dengan mencuplik data sesuai sifat sinyal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan data diskret (on-change), data lambat (10–60 s), dan data energi (1–5 mnt)</li>
    <li>Catat status mesin dan alarm setiap kali nilainya berubah (on-change)</li>
    <li>Catat daya listrik rata-rata tiap 1 menit atau per akhir batch (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Scan rate, deadband kompresi, dan exception reporting.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat status mesin dan alarm setiap kali nilainya berubah (on-change). 2. Catat daya listrik rata-rata tiap 1 menit atau per akhir batch. 3. Terapkan deadband kecil (mis. ±0,5%) agar sinyal diam tidak memenuhi ruang disk. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencatat status pintu yang berubah 4 kali per hari secara on-change hanya butuh 4 baris, dibanding 86.400 baris jika dipaksa polling 1 detik. Latihan: strategi pencatatan terbaik untuk status mesin Running/Stopped? Jawab: on-change (saat berubah status) dengan stempel waktu presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 2C khusus membedah optimasi akuisisi data historian ringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 2B ke 2D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 2C berupa menyimpan seluruh variabel suhu ruangan pada frekuensi 100 ms selama bertahun-tahun.</p>
  </details>
  <details>
  <summary><h3>D. Konsep dasar basis data historian (deret waktu) dan retensi data</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2D menguraikan kebijakan retensi (retention policy) dan agregasi otomatis (rollup) (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 2D adalah merencanakan masa simpan data mentah resolusi tinggi dibanding data ringkasan per shift.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebijakan retensi (retention policy) dan agregasi otomatis (rollup)</li>
    <li>Simpan data mentah beresolusi detik selama 30–90 hari untuk diagnosis rinci</li>
    <li>Lakukan agregasi otomatis menjadi ringkasan jam/shift/hari untuk perbandingan tahunan (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Time-series data, raw retention (30–90 hari), rollup per shift/hari (2–5 tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan data mentah beresolusi detik selama 30–90 hari untuk diagnosis rinci. 2. Lakukan agregasi otomatis menjadi ringkasan jam/shift/hari untuk perbandingan tahunan. 3. Jadwalkan pencadangan rutin basis data historian. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan rollup per shift (3 baris/hari × 1.095 hari = 3.285 baris untuk 3 tahun) hanya memakai <1% ruang dibanding data mentah beresolusi detik 30 hari. Latihan: berapa kali lipat penghematan jumlah baris jika 60 catatan per menit diringkas menjadi 1 catatan per shift 8 jam? Jawab: 28.800 : 1 (60 catatan/menit × 60 menit/jam × 8 jam = 28.800 baris).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 2D: konsep historian ringan tingkat pengantar tanpa administrasi basis data lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2C ke 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 2D yaitu menyimpan data mentah tanpa batas waktu hingga disk server penuh dan berhenti mencatat.</p>
  </details>
  <details>
  <summary><h3>E. Validasi kualitas data: nilai null, lonjakan palsu, dan data basi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2E menguraikan deteksi dini counter melompat mundur atau sensor macet di satu angka konstan (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 2E: menandai status kualitas setiap titik data (Good, Bad, Uncertain) sebelum dihitung ke OEE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi dini counter melompat mundur atau sensor macet di satu angka konstan</li>
    <li>Periksa bendera kualitas komunikasi di setiap siklus baca</li>
    <li>Tolak nilai negatif tidak wajar atau lompatan di luar kapasitas maksimum fisik mesin (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data quality flag, sanity check min/max, dan deteksi flatline.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa bendera kualitas komunikasi di setiap siklus baca. 2. Tolak nilai negatif tidak wajar atau lompatan di luar kapasitas maksimum fisik mesin. 3. Tampilkan peringatan 'Data Tidak Valid' pada dashboard alih-alih angka OEE palsu. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor foto yang tertutup debu dapat melapor 0 produk selama 1 jam padahal konveyor penuh; cross-check dengan arus motor aktif menandai anomali data tersebut. Latihan: apa akibatnya jika nilai energi `null` dianggap angka `0`? Jawab: menurunkan rata-rata konsumsi energi palsu dan menyesatkan keputusan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 2E tidak melampaui pengendalian kualitas data dasar sebelum kalkulasi KPI.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 menuju Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 2E berupa memasukkan seluruh data komunikasi terputus langsung ke rumus rata-rata OEE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Model Waktu Produksi Mengacu ISO 22400-2:2014</h2></summary>
<p><strong>Catatan:</strong> Memetakan seluruh blok waktu mesin dari waktu kalender hingga waktu kerja efektif untuk menjadi fondasi objektif perhitungan OEE.</p>

  <details>
  <summary><h3>A. Hierarki blok waktu: Waktu Kalender hingga Waktu Produksi Terencana</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3A menguraikan pengurangan Planned Downtime dari Planned Operation Time (POT) menjadi Planned Busy Time (PBT) (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memisahkan waktu non-jadwal (libur, tidak ada pesanan) dari waktu operasi terencana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan Planned Downtime dari Planned Operation Time (POT) menjadi Planned Busy Time (PBT)</li>
    <li>Tentukan total waktu shift terjadwal (mis. 8 jam = 480 menit)</li>
    <li>Kurangkan jeda terencana resmi (istirahat, perawatan terjadwal, tanpa order) (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>POT (Planned Operation Time), Planned Downtime, dan PBT (Planned Busy Time).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan total waktu shift terjadwal (mis. 8 jam = 480 menit). 2. Kurangkan jeda terencana resmi (istirahat, perawatan terjadwal, tanpa order). 3. Hasilnya adalah Planned Busy Time (PBT) sebagai penyebut ketersediaan. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Shift 480 menit dengan istirahat makan 30 menit dan pembersihan terjadwal 30 menit memiliki waktu produksi terencana (PBT) = 420 menit. Latihan: jika mesin libur akhir pekan tanpa jadwal produksi, masuk kategori mana? Jawab: di luar waktu operasi terencana (tidak menurunkan OEE).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 3A terbatas pada model waktu dasar sesuai ISO 22400-2:2014.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 2 menuju 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 3A adalah memasukkan hari libur pabrik ke dalam pembagi ketersediaan sehingga OEE anjlok semu.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Produksi Aktual (APT) versus Waktu Henti Tak Terencana</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3B menguraikan pemisahan jelas antara mesin mati karena jadwal resmi melawan gangguan mendadak (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 3B: menghitung durasi kehilangan waktu akibat kerusakan, tunggu bahan, atau penyetelan lama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jelas antara mesin mati karena jadwal resmi melawan gangguan mendadak</li>
    <li>Mulai dari PBT (waktu produksi terencana)</li>
    <li>Catat seluruh durasi gangguan tak terencana (kerusakan, tunggu bahan, ganti pisau mendadak) (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>APT (Actual Production Time), ADET (Actual Unit Delay Time), dan unplanned downtime.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari PBT (waktu produksi terencana). 2. Catat seluruh durasi gangguan tak terencana (kerusakan, tunggu bahan, ganti pisau mendadak). 3. Kurangkan gangguan tersebut untuk mendapatkan Actual Production Time (APT). (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari PBT 420 menit, terjadi kerusakan sensor 25 menit dan tunggu karton 15 menit (total henti 40 menit), sehingga waktu jalan aktual APT = 380 menit. Latihan: berapa Availability rasio dari contoh tersebut? Jawab: 380 / 420 ≈ 90,48%.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 3B berhenti pada perhitungan waktu jalan aktual sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3A ke 3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 3B: menyamakan istirahat terencana dengan waktu kerusakan mesin.</p>
  </details>
  <details>
  <summary><h3>C. Planned Run Time per Item (PRI) dan Waktu Siklus Ideal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3C menguraikan peran PRI (Planned Run Time per Item) untuk menghitung rugi kecepatan (speed loss) (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3C, pembaca dapat menetapkan kecepatan ideal berbasis kemampuan desain mesin, bukan rata-rata histori buruk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran PRI (Planned Run Time per Item) untuk menghitung rugi kecepatan (speed loss)</li>
    <li>Verifikasi waktu siklus desain terbaik yang terbukti aman dan memenuhi mutu (mis. 0,5 detik/unit)</li>
    <li>Pastikan PRI didefinisikan per jenis produk (SKU) karena ukuran berbeda memiliki laju berbeda (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PRI (menit/unit atau detik/unit) dan Ideal Run Rate = 1 / PRI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi waktu siklus desain terbaik yang terbukti aman dan memenuhi mutu (mis. 0,5 detik/unit). 2. Pastikan PRI didefinisikan per jenis produk (SKU) karena ukuran berbeda memiliki laju berbeda. 3. Kunci nilai PRI dalam tabel resep agar tidak diubah sepihak. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengisi memiliki siklus ideal 0,6 s/botol (100 botol/menit). Untuk 30.000 botol, waktu idealnya adalah 300 menit. Latihan: berapa unit/menit kapasitas ideal bila PRI = 1,2 detik/unit? Jawab: 60 / 1,2 = 50 unit/menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 3C khusus membedah penentuan acuan waktu siklus ideal ISO 22400-2:2014.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 3B ke 3D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 3C berupa menurunkan target kecepatan ideal setiap bulan agar angka Performance terlihat tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi otomatis mikro-berhenti (micro-stop) versus downtime panjang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3D menguraikan aturan ambang batas konsisten agar tidak terjadi pencatatan ganda antara A dan P (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 3D adalah memisahkan berhenti singkat (<5 menit) ke dalam rugi performa dibanding breakdown panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan ambang batas konsisten agar tidak terjadi pencatatan ganda antara A dan P</li>
    <li>Tetapkan ambang waktu resmi pabrik (mis. henti <3 menit = micro-stop, ≥3 menit = downtime)</li>
    <li>Rekam frekuensi kejadian micro-stop secara otomatis dari PLC (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang batas micro-stop (mis. 2–5 menit), pencacahan frekuensi stop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang waktu resmi pabrik (mis. henti <3 menit = micro-stop, ≥3 menit = downtime). 2. Rekam frekuensi kejadian micro-stop secara otomatis dari PLC. 3. Pastikan tidak ada durasi waktu yang dihitung ganda pada dua kategori. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sepuluh henti singkat masing-masing 1,5 menit memangkas 15 menit waktu efektif; meskipun kecil per kejadian, totalnya terasa sebagai penurunan output. Latihan: mengapa ambang batas waktu henti harus dibakukan di seluruh lini? Jawab: agar klasifikasi Availability dan Performance konsisten saat dibandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 3D: klasifikasi waktu henti mikro dan makro di sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3C ke 3E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 3D yaitu menghitung berhenti 1 menit baik sebagai pengurang Availability maupun Performance sekaligus.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan enam kerugian besar (Six Big Losses) di tingkat mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3E menguraikan breakdown, setup/adjustment, micro-stop, reduced speed, startup reject, dan production reject (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 3E: memetakan kerugian fisik mesin langsung ke tiga komponen OEE (A, P, dan Q).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Breakdown, setup/adjustment, micro-stop, reduced speed, startup reject, dan production reject</li>
    <li>Kelompokkan seluruh kehilangan waktu ke 6 kategori klasik TPM</li>
    <li>Hubungkan kategori 1–2 ke Availability, 3–4 ke Performance, 5–6 ke Quality (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A (kerusakan & setup), P (micro-stop & kecepatan turun), Q (reject awal & rutin).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan seluruh kehilangan waktu ke 6 kategori klasik TPM. 2. Hubungkan kategori 1–2 ke Availability, 3–4 ke Performance, 5–6 ke Quality. 3. Fokuskan perbaikan pada satu kategori penyumbang kerugian terbesar tiap bulan. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengemas dengan OEE rendah ternyata paling banyak kehilangan waktu di kategori 'Setup/Adjustment' saat pergantian ukuran botol (45 menit/shift). Latihan: dua kerugian besar mana yang memengaruhi komponen Quality (Q)? Jawab: cacat awal startup (startup rejects) dan cacat produksi berjalan (production rejects).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 3E tidak melampaui pemetaan enam kerugian besar pada satu unit mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 menuju Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 3E berupa berusaha memperbaiki kecepatan maksimum sebelum menangani breakdown dan setup yang lebih besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Perhitungan OEE di Sisi Mesin: Availability, Performance, dan Quality</h2></summary>
<p><strong>Catatan:</strong> Membahas rumus tepat perhitungan OEE beserta contoh numerik lengkap, syarat validitas angka, dan jebakan interpretasi di lantai produksi.</p>

  <details>
  <summary><h3>A. Rumus Availability (Ketersediaan) dan verifikasi penyebut</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4A menguraikan pencegahan manipulasi dengan memindahkan downtime tak terencana ke kategori terencana (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menghitung rasio waktu jalan aktual terhadap waktu produksi terencana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan manipulasi dengan memindahkan downtime tak terencana ke kategori terencana</li>
    <li>Ambil total waktu produksi terencana PBT (tidak termasuk libur/tanpa pesanan)</li>
    <li>Kurangkan seluruh downtime tak terencana untuk memperoleh APT (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A = APT / PBT × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil total waktu produksi terencana PBT (tidak termasuk libur/tanpa pesanan). 2. Kurangkan seluruh downtime tak terencana untuk memperoleh APT. 3. Bagi APT dengan PBT lalu ubah ke persen. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PBT = 420 menit, downtime tak terencana = 42 menit → APT = 378 menit → A = 378 / 420 = 90,0%. Latihan: hitung Availability bila PBT = 450 menit dan downtime tak terencana = 45 menit. Jawab: 405 / 450 = 90,0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 4A terbatas pada perhitungan komponen Availability tingkat mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 3 menuju 4B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 4A adalah mengeluarkan waktu tunggu bahan baku dari hitungan downtime agar A terlihat sempurna.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Performance (Kinerja) dan penanganan multi-SKU</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4B menguraikan penggunaan PRI × jumlah total produk (baik + cacat) dibagi APT (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 4B: menghitung seberapa dekat kecepatan aktual mesin terhadap laju ideal desainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan PRI × jumlah total produk (baik + cacat) dibagi APT</li>
    <li>Kalikan jumlah total produk dihasilkan PQ (termasuk reject) dengan waktu siklus ideal PRI</li>
    <li>Bagi hasil tersebut dengan waktu jalan aktual APT (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P = (PRI × PQ) / APT × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan jumlah total produk dihasilkan PQ (termasuk reject) dengan waktu siklus ideal PRI. 2. Bagi hasil tersebut dengan waktu jalan aktual APT. 3. Jika satu shift memproduksi >1 SKU, jumlahkan (PRI_i × PQ_i) tiap SKU. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama APT = 378 menit, mesin menghasilkan 34.020 botol dengan PRI = 0,01 menit/botol (100 btl/mnt). Maka waktu ideal = 340,2 menit → P = 340,2 / 378 = 90,0%. Latihan: apa artinya bila hasil hitung P melebihi 100%? Jawab: nilai PRI disetel terlalu lambat atau ada kesalahan hitungan sensor.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 4B berhenti pada perhitungan komponen Performance dengan multi-SKU.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4A ke 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 4B: memakai jumlah produk baik saja (bukan total produksi) pada pembilang Performance.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Quality (Kualitas) dan First Pass Yield</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4C menguraikan pemisahan produk baik (GQ), produk reject/buang (SQ), dan rework (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4C, pembaca dapat menghitung proporsi produk yang lulus standar mutu sejak proses pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan produk baik (GQ), produk reject/buang (SQ), dan rework</li>
    <li>Catat total produk yang diproses mesin (PQ)</li>
    <li>Catat jumlah produk cacat/ditolak termasuk yang dikerjakan ulang (SQ) (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q = GQ / PQ × 100% (dengan PQ = GQ + SQ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat total produk yang diproses mesin (PQ). 2. Catat jumlah produk cacat/ditolak termasuk yang dikerjakan ulang (SQ). 3. Hitung rasio produk baik langsung jadi (GQ) dibagi total PQ. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 34.020 botol diproduksi, 680 botol cacat segel sehingga GQ = 33.340 botol → Q = 33.340 / 34.020 ≈ 98,0%. Latihan: mengapa produk yang harus diperbaiki ulang (rework) tetap dihitung menurunkan Quality OEE? Jawab: karena proses pertama tidak menghasilkan mutu sempurna dan membuang kapasitas mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 4C khusus membedah perhitungan komponen Quality sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 4B ke 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 4C berupa menghapus hitungan botol cacat saat pemanasan awal (startup) dari nilai reject.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan OEE gabungan dan cek silang rumus cepat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4D menguraikan pembuktian matematis mengapa faktor APT dan PQ saling meniadakan (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 4D adalah menggabungkan A × P × Q sekaligus memverifikasi hasil memakai rumus langsung (PRI × GQ) / PBT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian matematis mengapa faktor APT dan PQ saling meniadakan</li>
    <li>Hitung A, P, dan Q masing-masing (dalam desimal)</li>
    <li>Kalikan ketiga angka tersebut untuk memperoleh OEE (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OEE = A × P × Q = (PRI × GQ) / PBT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung A, P, dan Q masing-masing (dalam desimal). 2. Kalikan ketiga angka tersebut untuk memperoleh OEE. 3. Cek silang dengan membagi (PRI × jumlah produk baik) oleh PBT. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan A = 0,900, P = 0,900, dan Q = 0,980 → OEE = 0,900 × 0,900 × 0,980 = 0,7938 (79,38%). Cek silang: (0,01 × 33.340) / 420 = 333,4 / 420 = 79,38%. Latihan: hitung OEE bila A = 85%, P = 90%, Q = 95%. Jawab: 0,85 × 0,90 × 0,95 = 72,68%.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 4D: validasi matematis OEE sesuai ISO 22400-2:2014.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4C ke 4E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 4D yaitu menjumlahkan lalu merata-rata (A+P+Q)/3 alih-alih mengalikan ketiga rasio.</p>
  </details>
  <details>
  <summary><h3>E. Jebakan mengadu angka OEE antar-mesin berbeda proses</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4E menguraikan tidak membandingkan mesin pengemas berkecepatan tinggi dengan oven batch tanpa konteks (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 4E: menjelaskan mengapa OEE lebih kuat dipakai melacak tren perbaikan satu mesin dari waktu ke waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak membandingkan mesin pengemas berkecepatan tinggi dengan oven batch tanpa konteks</li>
    <li>Tetapkan baseline OEE tiap mesin selama 2–4 minggu pengamatan jujur</li>
    <li>Ukur kemajuan berdasarkan kenaikan terhadap baseline mesin itu sendiri (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OEE baseline internal, perbaikan tren mingguan, dan pembedaan TEEP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan baseline OEE tiap mesin selama 2–4 minggu pengamatan jujur. 2. Ukur kemajuan berdasarkan kenaikan terhadap baseline mesin itu sendiri. 3. Gunakan tiga komponen terpisah (A, P, Q) untuk memilih prioritas tindakan. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua mesin sama-sama ber-OEE 72%: Mesin A lemah di Availability (76%), Mesin B lemah di Quality (80%); solusi keduanya sangat berbeda meskipun angka OEE kembar. Latihan: mengapa dua mesin dengan OEE identik tetap harus dilihat rincian A, P, dan Q-nya? Jawab: karena akar masalah perbaikannya sangat berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 4E tidak melampaui interpretasi sehat angka OEE di lantai pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 menuju Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 4E berupa menjadikan angka OEE 85% 'standar buku' sebagai target buta dan alat hukuman operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Downtime Tracking dan Klasifikasi Penyebab Berhenti</h2></summary>
<p><strong>Catatan:</strong> Membangun sistem pelacakan berhenti mesin otomatis yang menggabungkan deteksi PLC dengan kode alasan operator yang ringkas dan dapat ditindaklanjuti.</p>

  <details>
  <summary><h3>A. Pohon klasifikasi (reason tree) 2 tingkat yang ringkas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5A menguraikan struktur 2 level: Kategori Utama (Mekanik, Elektrik, Material, Kualitas, Setup) → Sub-alasan (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu merancang kategori penyebab henti yang spesifik namun tetap mudah dipilih operator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur 2 level: Kategori Utama (Mekanik, Elektrik, Material, Kualitas, Setup) → Sub-alasan</li>
    <li>Buat maksimal 6 kategori besar di tingkat 1</li>
    <li>Rinci 3–5 penyebab paling sering muncul di tingkat 2 (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reason code, level 1 (5–6 kategori), dan level 2 (3–5 sub-alasan per kategori).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat maksimal 6 kategori besar di tingkat 1. 2. Rinci 3–5 penyebab paling sering muncul di tingkat 2. 3. Hindari menumpuk lebih dari 20% kejadian di kotak 'Lain-lain'. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mesin berhenti karena film robek, operator menekan 'Material' → 'Film Robek' hanya dalam 2 sentuhan layar. Latihan: tanda bahwa pohon alasan berhenti terlalu rumit atau tidak relevan? Jawab: operator sering memilih kategori generik 'Lain-lain' (>20%).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 5A terbatas pada perancangan taksonomi alasan waktu henti.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 4 menuju 5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 5A adalah menyusun 120 kode alasan berhenti kecil dalam satu daftar gulir panjang.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi otomatis kejadian berhenti dari PLC versus tag alasan manual</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5B menguraikan pencegahan celah waktu tak tercatat saat operator lupa mengisi kode alasan (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 5B: memisahkan waktu berhenti objektif (otomatis PLC) dari penjelasan penyebab (input operator).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan celah waktu tak tercatat saat operator lupa mengisi kode alasan</li>
    <li>Biarkan PLC yang selalu mengunci detik mulai dan selesai mesin berhenti</li>
    <li>Bila alasan sudah diketahui otomatis (mis. trip motor overload), isi otomatis tanpa bertanya operator (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Auto-start/stop timestamp, status 'Unclassified Downtime', dan prompt HMI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Biarkan PLC yang selalu mengunci detik mulai dan selesai mesin berhenti. 2. Bila alasan sudah diketahui otomatis (mis. trip motor overload), isi otomatis tanpa bertanya operator. 3. Bila belum diketahui, tandai 'Belum Diklasifikasi' hingga operator memilih alasan. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pintu terbuka dan motor overload langsung terekam otomatis oleh kode fault PLC; hanya henti non-sensor seperti 'Tunggu Forklift' yang perlu konfirmasi operator. Latihan: mengapa durasi henti sebaiknya diukur otomatis oleh PLC? Jawab: agar durasi akurat sampai detik tanpa bergantung ingatan operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 5B berhenti pada integrasi deteksi otomatis dan pelabelan manusia.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 5A ke 5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 5B: membiarkan waktu berhenti tanpa sensor hilang begitu saja dari laporan.</p>
  </details>
  <details>
  <summary><h3>C. Pemecahan waktu henti gabungan (split downtime)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5C menguraikan contoh: 20 menit perbaikan mekanik diikuti 10 menit menunggu bahan baku (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5C, pembaca dapat menangani kejadian saat satu periode berhenti disebabkan oleh dua hal berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: 20 menit perbaikan mekanik diikuti 10 menit menunggu bahan baku</li>
    <li>Sediakan tombol 'Pecah Kejadian' pada layar riwayat henti bagi supervisor shift</li>
    <li>Bagi satu blok 30 menit menjadi 20 menit 'Mekanik' + 10 menit 'Material' (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Event splitting, durasi total tetap konsisten, dan atribusi departemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sediakan tombol 'Pecah Kejadian' pada layar riwayat henti bagi supervisor shift. 2. Bagi satu blok 30 menit menjadi 20 menit 'Mekanik' + 10 menit 'Material'. 3. Pastikan jumlah durasi hasil pecahan tetap sama dengan total asli. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memisahkan 20 menit perbaikan bantalan dari 10 menit menunggu karton membuat laporan tim pemeliharaan dan logistik sama-sama akurat. Latihan: syarat wajib saat memecah satu blok downtime? Jawab: total waktu pecahan harus persis sama dengan durasi berhenti asli.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 5C khusus membedah mekanisme pencatatan akurat multi-penyebab.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 5B ke 5D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 5C berupa menghapus atau memodifikasi total durasi berhenti asli agar target tercapai.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Pareto 80/20 untuk menentukan prioritas perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5D menguraikan perbedaan masalah berdurasi panjang jarang vs berhenti singkat sangat sering (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 5D adalah mengurutkan penyebab henti berdasarkan total menit hilang maupun frekuensi kejadian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan masalah berdurasi panjang jarang vs berhenti singkat sangat sering</li>
    <li>Jumlahkan total menit hilang per kode alasan selama 1 minggu/bulan</li>
    <li>Urutkan dari terbesar ke terkecil dan hitung persen kumulatif (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Pareto, persen kumulatif, dan metrik MTBF / MTTR dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan total menit hilang per kode alasan selama 1 minggu/bulan. 2. Urutkan dari terbesar ke terkecil dan hitung persen kumulatif. 3. Pilih 2–3 penyumbang teratas (~70–80% masalah) sebagai fokus proyek perbaikan tim. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diagram Pareto mengungkap bahwa 2 kode alasan ('Film Macet' dan 'Ganti Gulungan') menyumbang 68% dari seluruh waktu henti bulan ini. Latihan: mengapa analisis frekuensi saja kadang berbeda dari analisis total durasi? Jawab: 1 kerusakan besar 3 jam berdampak besar di durasi namun kecil di hitungan frekuensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 5D: analisis Pareto dasar downtime sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 5C ke 5E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 5D yaitu mengejar banyak masalah kecil bernilai 2% sambil mengabaikan penyumbang utama 50%.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi mingguan dan penghapusan alasan 'Tidak Diklasifikasi'</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5E menguraikan menjaga kelengkapan klasifikasi ≥95% agar keputusan teknis berbasis fakta (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 5E: menetapkan kebiasaan singkat tinjauan data sebelum rapat koordinasi pemeliharaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjaga kelengkapan klasifikasi ≥95% agar keputusan teknis berbasis fakta</li>
    <li>Cek persentase waktu henti yang berstatus 'Belum Diklasifikasi' tiap akhir shift</li>
    <li>Lengkapi alasan yang tertinggal bersama operator yang bertugas (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kelengkapan klasifikasi (%), tinjauan 10 menit pergantian shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek persentase waktu henti yang berstatus 'Belum Diklasifikasi' tiap akhir shift. 2. Lengkapi alasan yang tertinggal bersama operator yang bertugas. 3. Revisi daftar kode alasan tiap 6 bulan bila muncul pola gangguan baru. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah kebiasaan tinjauan 5 menit di pergantian shift dijalankan, data 'Unclassified' turun dari 35% menjadi di bawah 3%. Latihan: target sehat persentase downtime terklasifikasi dalam pengumpulan data OEE? Jawab: minimal 95%.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 5E tidak melampaui disiplin operasional menjaga mutu data waktu henti.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 menuju Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 5E berupa membangun sistem downtime otomatis namun tidak pernah menggunakannya dalam rapat shift.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Monitoring Energi per Unit Produksi Mengacu ISO 50001:2018</h2></summary>
<p><strong>Catatan:</strong> Membahas pengukuran konsumsi listrik sisi mesin, pemisahan beban dasar (baseload) dari beban produksi, dan perhitungan indikator intensitas energi (kWh/unit).</p>

  <details>
  <summary><h3>A. Pengukuran daya aktif (kW) dan energi kumulatif (kWh) di panel mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6A menguraikan pembacaan kWh kumulatif, daya aktif kW, faktor daya (PF), dan arus per fasa (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memilih titik ukur dan parameter minimum dari power meter digital pada mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan kWh kumulatif, daya aktif kW, faktor daya (PF), dan arus per fasa</li>
    <li>Pasang sub-meter listrik pada panel utama mesin berdaya besar atau boros energi</li>
    <li>Baca register kumulatif kWh (bukan hanya arus sesaat) tiap interval 1–5 menit (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi aktif E (kWh), daya aktif P (kW), power factor (cos φ), dan CT arus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang sub-meter listrik pada panel utama mesin berdaya besar atau boros energi. 2. Baca register kumulatif kWh (bukan hanya arus sesaat) tiap interval 1–5 menit. 3. Catat faktor daya (cos φ) untuk mendeteksi beban reaktif. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengukur kWh kumulatif secara langsung memberi angka presisi berapa energi yang dipakai mesin selama 1 shift 8 jam meskipun beban motor naik-turun tiap detik. Latihan: mengapa energi (kWh) lebih akurat dihitung dari register meter dibanding mengali daya sesaat dengan waktu? Jawab: karena daya sesaat terus berfluktuasi mengikuti siklus beban mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 6A terbatas pada pengukuran energi sisi mesin (bukan audit energi utilitas pabrik penuh).</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 5 menuju 6B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 6A adalah menghitung konsumsi energi mesin 3-fasa semata dari perkalian arus sesaat × tegangan.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Indikator Kinerja Energi: kWh per unit produksi (EnPI)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6B menguraikan mengapa kWh/unit jauh lebih adil dibanding membandingkan kWh total bulanan (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 6B: menggabungkan data energi meter dengan data output baik dari PLC untuk memperoleh intensitas energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kWh/unit jauh lebih adil dibanding membandingkan kWh total bulanan</li>
    <li>Ambil total energi terpakai selama satu batch/shift (E_total = E_akhir − E_awal)</li>
    <li>Bagi dengan jumlah produk baik (GQ) pada jendela waktu yang persis sama (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>EnPI = E_total (kWh) / GQ (unit baik), satuan kWh/unit atau kWh/ton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil total energi terpakai selama satu batch/shift (E_total = E_akhir − E_awal). 2. Bagi dengan jumlah produk baik (GQ) pada jendela waktu yang persis sama. 3. Bandingkan nilai EnPI per jenis SKU karena produk berbeda butuh energi berbeda. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Shift A memakai 420 kWh menghasilkan 10.500 unit (0,040 kWh/unit), sedangkan Shift B memakai 360 kWh menghasilkan 6.000 unit (0,060 kWh/unit — 50% lebih boros per unit). Latihan: mengapa kWh total lebih kecil belum tentu lebih efisien? Jawab: karena output produksinya mungkin jauh lebih sedikit.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 6B berhenti pada perhitungan indikator intensitas energi per unit sesuai ISO 50001:2018.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 6A ke 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 6B: membagi energi satu bulan penuh dengan total produksi dari setengah bulan yang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Memisahkan beban dasar (baseload) dari beban variabel produksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6C menguraikan identifikasi pemborosan dari pemanas, kipas, atau udara tekan saat status Idle (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6C, pembaca dapat mengukur berapa besar kW yang terus terpakai meski mesin sedang diam menunggu bahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi pemborosan dari pemanas, kipas, atau udara tekan saat status Idle</li>
    <li>Catat daya rata-rata (kW) ketika mesin menyala namun tidak menghasilkan produk (Idle)</li>
    <li>Plot hubungan kWh (sumbu Y) terhadap jumlah unit (sumbu X) untuk banyak shift (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseload E_base (kWh saat diam) dan beban spesifik produksi (kWh/unit bersih).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat daya rata-rata (kW) ketika mesin menyala namun tidak menghasilkan produk (Idle). 2. Plot hubungan kWh (sumbu Y) terhadap jumlah unit (sumbu X) untuk banyak shift. 3. Perpotongan sumbu Y mengungkap besarnya baseload harian. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Regresi sederhana menunjukkan mesin pemanas tetap menyerap 8 kW saat Idle; membiarkannya menyala 2 jam saat istirahat membuang 16 kWh tanpa menghasilkan satu produk pun. Latihan: arti perpotongan sumbu Y (saat produksi = 0) pada grafik energi vs output? Jawab: beban dasar (baseload) mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 6C khusus membedah analisis sederhana baseload energi sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 6B ke 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 6C berupa menganggap konsumsi listrik otomatis turun menjadi nol saat konveyor berhenti produksi.</p>
  </details>
  <details>
  <summary><h3>D. Korelasi pemborosan energi dengan status OEE dan waktu henti</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6D menguraikan menautkan stempel waktu energi ke status Running, Idle, Fault, dan Setup (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 6D adalah menghitung berapa banyak energi terbuang selama kejadian downtime dan pergantian resep.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menautkan stempel waktu energi ke status Running, Idle, Fault, dan Setup</li>
    <li>Beri label setiap interval energi 1–5 menit dengan status dominan mesin</li>
    <li>Jumlahkan kWh yang terpakai selama mesin berstatus Idle/Fault (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>KWh saat Running, kWh saat Idle/Fault, dan rasio pemborosan energi (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri label setiap interval energi 1–5 menit dengan status dominan mesin. 2. Jumlahkan kWh yang terpakai selama mesin berstatus Idle/Fault. 3. Jadikan angka kWh terbuang tersebut dasar bisnis untuk perbaikan changeover cepat. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama 1 minggu, mesin menyedot 280 kWh saat berstatus 'Tunggu Bahan' (22% dari total energinya); mengurangi waktu tunggu langsung menurunkan biaya listrik per unit. Latihan: manfaat menggabungkan tag energi dengan status mesin? Jawab: mengungkap berapa kWh benar-benar menjadi produk dibanding hilang saat menunggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 6D: integrasi pemantauan energi dan status mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 6C ke 6E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 6D yaitu memantau grafik energi terpisah sama sekali dari jadwal produksi mesin.</p>
  </details>
  <details>
  <summary><h3>E. Penetapan target efisiensi dan deteksi dini anomali energi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6E menguraikan penggunaan batas peringatan +10% di atas EnPI baseline untuk satu SKU (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 6E: mengenali kenaikan bertahap kWh/unit sebagai tanda keausan mekanis atau kebocoran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan batas peringatan +10% di atas EnPI baseline untuk satu SKU</li>
    <li>Tetapkan baseline kWh/unit untuk tiap SKU utama dari operasi stabil</li>
    <li>Pasang peringatan dashboard bila kWh/unit naik >10% dari baseline (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energy baseline (EnB), batas peringatan +10%, dan investigasi mekanis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan baseline kWh/unit untuk tiap SKU utama dari operasi stabil. 2. Pasang peringatan dashboard bila kWh/unit naik >10% dari baseline. 3. Periksa gesekan bantalan, pemanas kotor, atau kebocoran udara tekan saat peringatan muncul. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan konsumsi energi mesin injeksi dari 0,42 ke 0,48 kWh/unit (+14%) selama 3 hari ternyata disebabkan oleh selubung isolasi barrel pemanas yang terlepas. Latihan: mengapa lonjakan kWh/unit bisa menjadi indikator awal perawatan prediktif? Jawab: keausan mekanis atau kebocoran biasanya meningkatkan beban kerja motor/pemanas sebelum mesin benar-benar rusak.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 6E tidak melampaui pemanfaatan indikator energi untuk operasi harian sesuai ISO 50001:2018.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 6E berupa hanya membaca tagihan listrik total pabrik satu bulan sekali setelah terlambat bertindak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Dashboard Sederhana untuk Manajer Shift</h2></summary>
<p><strong>Catatan:</strong> Merancang tampilan ringkas satu layar bagi pengawas shift yang menggabungkan status banyak mesin, OEE, Pareto downtime, dan energi.</p>

  <details>
  <summary><h3>A. Hierarki informasi dashboard: status sekarang → tren → akar masalah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7A menguraikan tiga lapis: kartu KPI ringkas (atas), daftar mesin (tengah), Pareto & energi (bawah) (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menata urutan pandang dari atas ke bawah agar keputusan dapat diambil dalam 10 detik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga lapis: kartu KPI ringkas (atas), daftar mesin (tengah), Pareto & energi (bawah)</li>
    <li>Taruh 4 angka kunci lini di bagian paling atas (OEE, Output/Target, Total Downtime, kWh/unit)</li>
    <li>Tampilkan kotak status setiap mesin agar mesin merah langsung terlihat (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Refresh 30–60 detik, lampu status per mesin, dan filter shift/lini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Taruh 4 angka kunci lini di bagian paling atas (OEE, Output/Target, Total Downtime, kWh/unit). 2. Tampilkan kotak status setiap mesin agar mesin merah langsung terlihat. 3. Letakkan grafik Pareto 5 alasan henti teratas di bagian bawah. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Manajer shift cukup menatap dashboard 10 detik sebelum berkeliling untuk langsung menuju Mesin 3 yang sedang berhenti menunggu material. Latihan: berapa banyak angka utama yang ideal di baris teratas dashboard manajer shift? Jawab: sekitar 3 hingga 5 indikator paling penting.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 7A terbatas pada desain dashboard operasional shift tingkat pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 6 menuju 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 7A adalah memasukkan 30 grafik warna-warni berukuran kecil dalam satu layar penuh sesak.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan tampilan Andon lantai produksi dan laporan akhir shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7B menguraikan kebutuhan kontras tinggi untuk layar TV 43–55 inci di lorong lini (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 7B: memisahkan layar TV jarak jauh (sedikit teks, angka besar) dari layar analisis meja pengawas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan kontras tinggi untuk layar TV 43–55 inci di lorong lini</li>
    <li>Batasi papan Andon TV hanya menampilkan Status, Output vs Target, dan Mesin Henti</li>
    <li>Simpan grafik Pareto, histori energi, dan rincian kode henti pada laporan meja/halaman kedua (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Andon board (jarak 5–10 m) versus laporan ringkas PDF/web per shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Batasi papan Andon TV hanya menampilkan Status, Output vs Target, dan Mesin Henti. 2. Simpan grafik Pareto, histori energi, dan rincian kode henti pada laporan meja/halaman kedua. 3. Gunakan font sangat besar agar terbaca dari koridor. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Papan TV di atas lini pengemasan hanya memuat 3 kolom besar (Lini 1–3, Target vs Aktual, Status Warna) sehingga operator dan teknisi cepat menangkap ritme produksi. Latihan: mengapa grafik batang detail tidak cocok dipasang di papan TV lorong produksi? Jawab: teks dan sumbunya terlalu kecil untuk dibaca dari jarak 5–10 meter.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 7B berhenti pada pemisahan media tampilan lintas jarak pandang.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7A ke 7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 7B: menampilkan spreadsheet Excel penuh angka kecil di layar TV pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Otomasi ringkasan serah terima antar-shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7C menguraikan meniadakan waktu 20–30 menit menyalin ulang angka produksi ke formulir laporan (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7C, pembaca dapat menghasilkan satu halaman ringkasan otomatis tepat saat pergantian shift (Pagi → Siang → Malam).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Meniadakan waktu 20–30 menit menyalin ulang angka produksi ke formulir laporan</li>
    <li>Jadwalkan pembuatan ringkasan otomatis pada jam pergantian shift (mis. 07:00, 15:00, 23:00)</li>
    <li>Sertakan OEE, total output, 3 downtime terbesar, kWh/unit, dan alarm yang belum tuntas (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Snapshot akhir shift, daftar open issue, dan tren perbandingan 3 shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jadwalkan pembuatan ringkasan otomatis pada jam pergantian shift (mis. 07:00, 15:00, 23:00). 2. Sertakan OEE, total output, 3 downtime terbesar, kWh/unit, dan alarm yang belum tuntas. 3. Gunakan satu lembar ini sebagai bahan rapat singkat 5 menit. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengawas shift siang langsung membaca 3 kejadian berhenti terbesar dari shift pagi dan melanjutkan pemantauan satu mesin yang masih dalam perbaikan. Latihan: manfaat utama snapshot otomatis pada jam pergantian shift? Jawab: menghemat waktu administrasi dan menjamin angka seragam antar-shift.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 7C khusus membedah otomasi pelaporan serah terima shift.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 7B ke 7D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 7C berupa membuat setiap kepala shift menghitung OEE memakai rumus Excel berbeda versi.</p>
  </details>
  <details>
  <summary><h3>D. Indikator peringatan dini pada dashboard (pacing dan energi)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7D menguraikan pendekatan manajemen berbasis pengecualian (management by exception) (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 7D adalah memberi sinyal kuning lebih awal saat ritme output tertinggal atau energi per unit melonjak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan manajemen berbasis pengecualian (management by exception)</li>
    <li>Hitung target berjalan linear berdasarkan menit shift yang sudah berlalu</li>
    <li>Beri tanda kuning bila aktual tertinggal >5% atau energi naik >10% (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target pacing kumulatif, ambang kuning (−5% / +10% energi), dan ambang merah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung target berjalan linear berdasarkan menit shift yang sudah berlalu. 2. Beri tanda kuning bila aktual tertinggal >5% atau energi naik >10%. 3. Biarkan angka normal tampil netral agar mata fokus ke penyimpangan. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada jam ke-3 shift, peringatan kuning 'Lini 2 tertinggal 12%' memberi cukup waktu bagi pengawas untuk menggeser suplai bahan sebelum target shift gagal tercapai. Latihan: apa makna prinsip management by exception pada dashboard? Jawab: menonjolkan hanya kondisi yang menyimpang dari rencana normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 7D: fitur peringatan dini operasional shift.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7C ke 7E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 7D yaitu membuat semua angka tampil dengan latar hijau-merah terang sepanjang waktu.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi adopsi pengguna dan penyederhanaan berkala</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7E menguraikan menghapus metrik hiasan yang tidak pernah memicu tindakan nyata (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 7E: menilai apakah setiap grafik di dashboard benar-benar dipakai mengambil keputusan harian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghapus metrik hiasan yang tidak pernah memicu tindakan nyata</li>
    <li>Tanyakan kepada manajer shift grafik mana yang paling membantu minggu ini</li>
    <li>Hapus atau arsipkan grafik yang tidak pernah dilihat selama 30 hari (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinjauan bulanan manfaat dashboard, penghapusan grafik usang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanyakan kepada manajer shift grafik mana yang paling membantu minggu ini. 2. Hapus atau arsipkan grafik yang tidak pernah dilihat selama 30 hari. 3. Sesuaikan tata letak berdasarkan masukan pengguna lapangan. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghapus 4 grafik rasio sekunder yang jarang disentuh membuat halaman utama terbuka 2 kali lebih cepat dan lebih mudah dibaca. Latihan: indikator terbaik bahwa sebuah dashboard berhasil? Jawab: dipakai rutin dalam rapat harian untuk memicu tindakan perbaikan nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 7E tidak melampaui pemeliharaan relevansi dashboard shift.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 7E berupa terus menambah puluhan grafik baru tanpa pernah menyederhanakan yang lama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Batasan Keamanan Data dan Pemisahan Peran IT/OT</h2></summary>
<p><strong>Catatan:</strong> Membahas perlindungan praktis pada batas penghubung mesin ke jaringan pabrik (OT ke IT) agar aliran data pelaporan tidak membuka celah gangguan operasi.</p>

  <details>
  <summary><h3>A. Perbedaan prioritas antara dunia OT (mesin) dan IT (jaringan kantor)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8A menguraikan mengapa pemindaian atau restart mendadak jaringan kantor dapat menghentikan produksi (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memahami urutan prioritas CIA (Availability-Integrity-Confidentiality pada OT vs kebalikannya di IT).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pemindaian atau restart mendadak jaringan kantor dapat menghentikan produksi</li>
    <li>Sepakati peran sejak awal: OT menjaga keamanan/kontinuitas mesin, IT menjaga jaringan kantor dan server</li>
    <li>Jadwalkan pembaruan patch atau restart switch di luar jam produksi (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OT (Operational Technology), IT (Information Technology), dan prioritas ketersediaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sepakati peran sejak awal: OT menjaga keamanan/kontinuitas mesin, IT menjaga jaringan kantor dan server. 2. Jadwalkan pembaruan patch atau restart switch di luar jam produksi. 3. Dokumentasikan batas tanggung jawab koneksi fisik di panel. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembaruan paksa antivirus di PC operator menyebabkan HMI ter-restart dan memutus pemantauan saat batch kritis berjalan; koordinasi jendela perawatan mencegah kejadian ini. Latihan: aspek keamanan mana yang paling diutamakan di lantai produksi OT? Jawab: ketersediaan dan keselamatan operasi mesin (Availability & Safety).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 8A terbatas pada prinsip pemisahan peran IT/OT di batas mesin tanpa keamanan siber mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 7 menuju 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 8A adalah menganggap PLC produksi dapat di-restart sewaktu-waktu seperti komputer kantor.</p>
  </details>
  <details>
  <summary><h3>B. Segmentasi jaringan sederhana dan zona penyangga (DMZ)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8B menguraikan mencegah perangkat tidak dikenal terhubung langsung ke subnet kontroler PLC (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 8B: memisahkan VLAN jaringan mesin dari jaringan Wi-Fi kantor dan internet publik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencegah perangkat tidak dikenal terhubung langsung ke subnet kontroler PLC</li>
    <li>Tempatkan seluruh PLC dan HMI di VLAN OT tertutup</li>
    <li>Letakkan server historian/data hub perantara di zona penyangga (DMZ) (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>VLAN terpisah, firewall batas, DMZ (Industrial DMZ), dan arah koneksi keluar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan seluruh PLC dan HMI di VLAN OT tertutup. 2. Letakkan server historian/data hub perantara di zona penyangga (DMZ). 3. Izinkan dashboard kantor membaca hanya dari DMZ, bukan langsung dari PLC. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika laptop kantor terinfeksi ransomware, segmentasi firewall menahan penyebaran agar tidak melompat ke jaringan PLC lini produksi. Latihan: di mana lokasi paling aman menempatkan server pengumpul data laporan yang dibaca manajemen? Jawab: di zona penyangga (DMZ) di antara jaringan OT dan IT.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 8B berhenti pada konsep segmentasi jaringan praktis IT/OT.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8A ke 8C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 8B: menancapkan kabel LAN PLC langsung ke router Wi-Fi tamu pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip akses baca-saja (read-only) dan hak istimewa minimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8C menguraikan pencegahan perubahan setpoint atau penulisan register berbahaya dari server atas (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8C, pembaca dapat memastikan akun integrasi MES/dashboard hanya memiliki izin baca data produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan perubahan setpoint atau penulisan register berbahaya dari server atas</li>
    <li>Buat akun khusus integrasi laporan dengan hak baca saja (tanpa izin tulis/download program)</li>
    <li>Ganti kata sandi bawaan pabrik (default password) pada gateway dan switch (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akun read-only, least privilege, dan kata sandi unik tiap perangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat akun khusus integrasi laporan dengan hak baca saja (tanpa izin tulis/download program). 2. Ganti kata sandi bawaan pabrik (default password) pada gateway dan switch. 3. Cabut akun lama bila ada personel yang berpindah tugas. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kredensial baca-saja memastikan kesalahan skrip pelaporan pada server analitik tidak akan pernah bisa menulis nilai 0 ke setpoint suhu pemanas. Latihan: mengapa hak tulis wajib ditutup bagi akun pengumpul data OEE? Jawab: OEE dan energi hanya membutuhkan pembacaan data, sehingga izin tulis hanya menambah risiko.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 8C khusus membedah kebijakan akses minimum batas integrasi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 8B ke 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 8C berupa menggunakan akun Administrator bawaan pabrik pada semua gateway tanpa mengubah kata sandi.</p>
  </details>
  <details>
  <summary><h3>D. Pencatatan perubahan (audit log) dan backup konfigurasi offline</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8D menguraikan aturan menyimpan minimal satu salinan konfigurasi terpisah (offline) di lemari aman (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 8D adalah menjamin pemulihan cepat jika terjadi kegagalan perangkat lunak gateway atau serangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan menyimpan minimal satu salinan konfigurasi terpisah (offline) di lemari aman</li>
    <li>Simpan backup program PLC, proyek HMI, dan konfigurasi data hub setiap ada revisi</li>
    <li>Simpan salinan terpisah (tidak selalu terhubung ke jaringan) di media aman (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit log, backup offline 3-2-1 ringan, dan uji pemulihan berkala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan backup program PLC, proyek HMI, dan konfigurasi data hub setiap ada revisi. 2. Simpan salinan terpisah (tidak selalu terhubung ke jaringan) di media aman. 3. Lakukan uji pemulihan sederhana minimal setahun sekali. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Salinan konfigurasi offline memungkinkan tim mengembalikan operasional data hub yang rusak dalam waktu kurang dari 1 jam tanpa harus mengulang pemetaan ratusan tag. Latihan: mengapa seluruh backup sebaiknya tidak hanya disimpan di server jaringan aktif yang sama? Jawab: agar tetap aman bila server utama rusak atau terserang.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 8D: kebijakan ketahanan pemulihan data integrasi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8C ke 8E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 8D yaitu tidak memiliki salinan cadangan konfigurasi data hub sama sekali.</p>
  </details>
  <details>
  <summary><h3>E. Kepatuhan akses jarak jauh (remote support) yang terkendali</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8E menguraikan pencatatan siapa, kapan, dan mengapa vendor mengakses mesin dari luar pabrik (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 8E: menggantikan modem terbuka dengan akses VPN berbasis persetujuan operator/tim IT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan siapa, kapan, dan mengapa vendor mengakses mesin dari luar pabrik</li>
    <li>Matikan jalur akses jarak jauh secara bawaan saat mesin beroperasi normal</li>
    <li>Aktifkan VPN sementara hanya saat dukungan teknis resmi dibutuhkan dan disetujui kepala produksi/IT (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Remote VPN sementara, persetujuan lokal (on-demand), dan batas waktu sesi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Matikan jalur akses jarak jauh secara bawaan saat mesin beroperasi normal. 2. Aktifkan VPN sementara hanya saat dukungan teknis resmi dibutuhkan dan disetujui kepala produksi/IT. 3. Putus sesi segera sesudah perbaikan selesai dan rekam dalam log. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sakelar fisik 'Enable Remote Support' di kabinet memberi kendali penuh kepada tim pabrik sebelum teknisi vendor dapat masuk melalui VPN terenkripsi. Latihan: risiko terbesar membiarkan akses remote ke PLC terbuka 24 jam penuh tanpa pengawasan? Jawab: memperluas celah masuk akses tidak sah dan perubahan tak terkendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 8E tidak melampaui praktik akses jarak jauh aman untuk mesin terhubung.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 8E berupa memasang port forwarding langsung dari internet publik ke alamat IP PLC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kualitas Data Lapangan dan Validasi Angka OEE</h2></summary>
<p><strong>Catatan:</strong> Membahas teknik rekonsiliasi angka otomatis terhadap hasil gudang, pemeriksaan kalibrasi sensor hitung, dan pembersihan data duplikat.</p>

  <details>
  <summary><h3>A. Rekonsiliasi hitungan sensor PLC terhadap laporan timbang/gudang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9A menguraikan toleransi selisih kecil (≤1–2%) serta penelusuran bila muncul selisih besar (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menguji keakuratan penghitung produksi otomatis dengan membandingkannya ke data fisik akhir shift.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi selisih kecil (≤1–2%) serta penelusuran bila muncul selisih besar</li>
    <li>Bandingkan total unit dari sistem OEE dengan jumlah palet/karton yang diterima gudang</li>
    <li>Jika selisih >2%, periksa gejala sensor foto double-counting atau unit jatuh sebelum terhitung (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta count (PLC vs gudang), error hitung sensor, dan kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan total unit dari sistem OEE dengan jumlah palet/karton yang diterima gudang. 2. Jika selisih >2%, periksa gejala sensor foto double-counting atau unit jatuh sebelum terhitung. 3. Catat koreksi dan bersihkan posisi sensor. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor foto yang memantul dari plastik bening menghitung 1 botol menjadi 2 sehingga Performance sempat terlihat 115%; rekonsiliasi gudang langsung mengungkap galat tersebut. Latihan: langkah pertama bila hitungan PLC selalu lebih tinggi 10% dari hasil gudang? Jawab: periksa pantulan atau getaran yang menyebabkan double-counting pada sensor.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 9A terbatas pada verifikasi akurasi penghitung produksi di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 8 menuju 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 9A adalah mempercayai penuh angka dashboard tanpa pernah membandingkannya dengan hasil fisik.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan duplikasi paket data dan urutan waktu terbalik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9B menguraikan penggunaan kombinasi kunci unik (`machine_id + timestamp`) saat menulis ke basis data (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 9B: mencegah gangguan jaringan sesaat menggandakan pencatatan output atau downtime.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan kombinasi kunci unik (`machine_id + timestamp`) saat menulis ke basis data</li>
    <li>Beri stempel waktu asal di sisi data hub/PLC (bukan waktu saat diterima server)</li>
    <li>Gunakan kunci unik agar pengiriman ulang paket yang sama menimpa atau diabaikan, bukan digandakan (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Idempotency, primary key unik, dan penanganan late-arriving data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri stempel waktu asal di sisi data hub/PLC (bukan waktu saat diterima server). 2. Gunakan kunci unik agar pengiriman ulang paket yang sama menimpa atau diabaikan, bukan digandakan. 3. Tandai data yang datang terlambat untuk hitung ulang OEE otomatis. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika kabel jaringan terlepas 10 menit lalu tersambung kembali, mekanisme idempotency memastikan 60 catatan store-and-forward masuk persis 1 kali tanpa dobel. Latihan: mengapa timestamp sebaiknya diberikan di sisi pengumpul lokal (edge), bukan server pusat? Jawab: agar waktu kejadian tetap akurat meski pengiriman sempat tertunda.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 9B berhenti pada ketahanan integrasi terhadap gangguan jaringan sementara.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 9A ke 9C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 9B: menjumlahkan paket kiriman ulang tanpa pemeriksaan kunci unik sehingga angka produksi menggelembung.</p>
  </details>
  <details>
  <summary><h3>C. Uji keakuratan pembagian waktu ketika terjadi pergantian SKU di tengah shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9C menguraikan pencegahan pencampuran target kecepatan SKU lama dengan jumlah unit SKU baru (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9C, pembaca dapat memastikan angka PRI dan perhitungan energi langsung berpindah tepat saat order baru mulai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan pencampuran target kecepatan SKU lama dengan jumlah unit SKU baru</li>
    <li>Kaitkan setiap batch dengan kode SKU/Order yang aktif di HMI/MES</li>
    <li>Saat changeover dimulai, tutup catatan waktu batch lama lalu buka waktu batch baru (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Order_id, waktu mulai/selesai batch, dan perubahan PRI dinamis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kaitkan setiap batch dengan kode SKU/Order yang aktif di HMI/MES. 2. Saat changeover dimulai, tutup catatan waktu batch lama lalu buka waktu batch baru. 3. Hitung Performance masing-masing SKU memakai PRI resminya. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada shift yang memproduksi botol 250 ml (120 btl/mnt) lalu botol 1 L (60 btl/mnt), memisahkan PRI menjaga angka Performance tetap jujur di kedua paruh shift. Latihan: apa yang terjadi bila seluruh shift dipaksa memakai 1 angka PRI saja saat berganti ukuran botol? Jawab: nilai Performance satu paruh menjadi terlalu tinggi dan paruh lain anjlok palsu.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 9C khusus membedah validasi perhitungan multi-produk dalam satu shift.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 9B ke 9D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 9C berupa tidak mencatat kapan tepatnya pergantian order berlangsung.</p>
  </details>
  <details>
  <summary><h3>D. Kalibrasi berkala sensor hitung, suhu, dan CT meter listrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9D menguraikan verifikasi arah pemasangan CT arus, rasio transformator, dan kebersihan lensa foto (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 9D adalah menyusun jadwal pengecekan fisik sensor pengumpul data agar tidak mengalami drift.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi arah pemasangan CT arus, rasio transformator, dan kebersihan lensa foto</li>
    <li>Pastikan rasio CT yang diatur di power meter sama persis dengan label fisik CT</li>
    <li>Periksa arah panah CT menghadap beban agar angka kWh tidak terbaca negatif (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio CT (mis. 100/5 A), verifikasi beban referensi, dan drift sensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan rasio CT yang diatur di power meter sama persis dengan label fisik CT. 2. Periksa arah panah CT menghadap beban agar angka kWh tidak terbaca negatif. 3. Bersihkan lensa sensor foto hitung saat jadwal perawatan rutin. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan pengaturan rasio CT (setting 50/5 A pada CT 100/5 A) membuat laporan konsumsi energi hanya tercatat separuh dari tagihan PLN sebenarnya. Latihan: dampak jika CT arus terpasang terbalik arah panahnya? Jawab: pembacaan daya aktif/energi menjadi negatif atau keliru total.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 9D: verifikasi fisik sensor pengumpul data KPI.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 9C ke 9E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 9D yaitu memperbaiki rumus di software untuk menutupi kesalahan rasio CT fisik.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa audit mutu data bulanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9E menguraikan uji silang downtime, output, energi, kelengkapan kode alasan, dan sinkronisasi jam (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 9E: melakukan pemeriksaan cepat 5 poin untuk menjaga kepercayaan seluruh tim terhadap laporan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji silang downtime, output, energi, kelengkapan kode alasan, dan sinkronisasi jam</li>
    <li>Uji selisih output sistem vs gudang (target ≤2%)</li>
    <li>Uji kelengkapan alasan berhenti (target ≥95%) (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kualitas data, toleransi selisih output ≤2%, dan klasifikasi ≥95%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji selisih output sistem vs gudang (target ≤2%). 2. Uji kelengkapan alasan berhenti (target ≥95%). 3. Cek selisih jam seluruh mesin (<5 detik) serta cocokkan total kWh sub-meter terhadap tagihan area. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit bulanan 30 menit menjaga keandalan laporan sehingga rapat direksi tidak lagi habis waktu memperdebatkan 'angka mana yang benar'. Latihan: sebutkan dua indikator numerik bahwa kualitas data OEE berada di level sehat! Jawab: selisih hitungan terhadap gudang ≤2% dan alasan henti terklasifikasi ≥95%.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 9E tidak melampaui audit mutu data rutin sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 menuju Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 9E berupa menganggap sistem otomatis tidak mungkin salah ukur setelah selesai dipasang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kajian Kasus Penghematan Nyata dari Monitoring OEE dan Energi</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan contoh kuantitatif terukur bagaimana visibilitas data downtime dan energi per unit memicu penghematan operasional konkret.</p>

  <details>
  <summary><h3>A. Profil lini pengemasan sebelum integrasi monitoring</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10A menguraikan data awal 4 minggu: OEE 61,5%, downtime tak terencana 88 mnt/shift, EnPI 0,058 kWh/unit (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mendokumentasikan kondisi awal (baseline) sebagai acuan objektif perhitungan manfaat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data awal 4 minggu: OEE 61,5%, downtime tak terencana 88 mnt/shift, EnPI 0,058 kWh/unit</li>
    <li>Kumpulkan data jujur selama minimal 4 minggu sebelum melakukan perubahan besar</li>
    <li>Hitung rata-rata OEE, komposisi A/P/Q, dan kWh/unit (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline 4 minggu, biaya listrik Rp/kWh, dan margin output lini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan data jujur selama minimal 4 minggu sebelum melakukan perubahan besar. 2. Hitung rata-rata OEE, komposisi A/P/Q, dan kWh/unit. 3. Hitung biaya pemborosan energi selama waktu diam dan ganti produk. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baseline, mesin pengemas beroperasi 2 shift/hari (PBT = 840 mnt/hari) menghasilkan 11.200 unit/hari dengan konsumsi 649,6 kWh/hari (0,058 kWh/unit). Latihan: mengapa pengambilan data baseline selama beberapa minggu lebih aman dibanding 1 hari saja? Jawab: agar mencerminkan variasi normal lintas shift dan jenis produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 10A terbatas pada penetapan baseline kuantitatif studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 9 menuju 10B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 10A adalah mengklaim besarnya penghematan proyek tanpa data baseline pembanding yang terukur.</p>
  </details>
  <details>
  <summary><h3>B. Temuan utama data: micro-stop rel pengumpan dan beban Idle pemanas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10B menguraikan 42% downtime berasal dari selip film/macet infeed; 18% kWh terpakai saat mesin Idle (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 10B: menemukan dua sumber kerugian terbesar dari analisis Pareto dan profil beban energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>42% downtime berasal dari selip film/macet infeed; 18% kWh terpakai saat mesin Idle</li>
    <li>Urutkan waktu henti pada grafik Pareto mingguan</li>
    <li>Bandingkan pemakaian kWh saat mesin Running vs Idle (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pareto 42%, pemborosan Idle 18%, dan potensi penghematan terukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan waktu henti pada grafik Pareto mingguan. 2. Bandingkan pemakaian kWh saat mesin Running vs Idle. 3. Hitung estimasi kenaikan output dan penurunan kWh/unit bila kedua masalah diatasi. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data memperlihatkan pemanas tetap menyala pada setpoint penuh 190 °C selama jeda makan 30 menit dan saat perbaikan 40 menit setiap shift, menyerap energi besar tanpa hasil. Latihan: tindakan paling sederhana untuk menekan energi pemanas saat istirahat terencana? Jawab: mengaktifkan mode setback otomatis (mis. turun ke 130 °C) saat Idle >15 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 10B berhenti pada analisis temuan lapangan studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10A ke 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 10B: langsung membeli mesin baru berharga mahal tanpa menuntaskan kehilangan pada mesin lama.</p>
  </details>
  <details>
  <summary><h3>C. Intervensi teknis terukur: panduan rel dan mode setback pemanas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10C menguraikan penyetelan ulang panduan rel, penggantian rol penarik aus, dan mode hemat energi otomatis (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10C, pembaca dapat menerapkan perbaikan berbiaya rendah berbasis bukti data Pareto.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyetelan ulang panduan rel, penggantian rol penarik aus, dan mode hemat energi otomatis</li>
    <li>Perbaiki komponen mekanis penyebab henti terbesar sesuai data Pareto</li>
    <li>Tambahkan logika HMI/PLC yang menurunkan setpoint pemanas saat mesin Idle >15 menit (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setback temperature, jadwal pemanasan awal, dan waktu pulih 5 menit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perbaiki komponen mekanis penyebab henti terbesar sesuai data Pareto. 2. Tambahkan logika HMI/PLC yang menurunkan setpoint pemanas saat mesin Idle >15 menit. 3. Uji waktu kembali ke suhu kerja agar tidak menunda restart. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan waktu pemulihan suhu dari 130 °C ke 190 °C hanya 4 menit, mode setback menghemat energi signifikan selama jam istirahat tanpa mengorbankan jadwal mulai shift. Latihan: mengapa waktu pemulihan suhu wajib diuji sebelum mengaktifkan mode setback? Jawab: agar tidak justru menimbulkan waktu tunggu baru saat produksi hendak dimulai.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 10C khusus membedah perbaikan operasional berbiaya rendah berbasis data.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 10B ke 10D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 10C berupa mematikan total pemanas saat istirahat singkat jika waktu pemanasan ulang butuh 45 menit.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi hasil pasca-perbaikan dan perbandingan KPI</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10D menguraikan kenaikan OEE dari 61,5% ke 72,4% dan penurunan EnPI dari 0,058 ke 0,049 kWh/unit (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 10D adalah membandingkan angka KPI selama 4 minggu sesudah perbaikan terhadap baseline awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan OEE dari 61,5% ke 72,4% dan penurunan EnPI dari 0,058 ke 0,049 kWh/unit</li>
    <li>Ukur ulang seluruh KPI memakai definisi dan rumus persis sama dengan baseline</li>
    <li>Hitung selisih kWh/unit dikalikan volume produksi bulanan (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔOEE (+10,9 poin persen), ΔEnPI (−15,5%), dan perhitungan penghematan energi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur ulang seluruh KPI memakai definisi dan rumus persis sama dengan baseline. 2. Hitung selisih kWh/unit dikalikan volume produksi bulanan. 3. Dokumentasikan perubahan menjadi standar kerja (SOP) baru. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan 0,009 kWh/unit pada produksi 300.000 unit/bulan menghemat 2.700 kWh setiap bulan (32.400 kWh/tahun) sekaligus menaikkan output harian lini tanpa lembur tambahan. Latihan: berapa persen penurunan intensitas energi dari 0,058 menjadi 0,049 kWh/unit? Jawab: (0,009 / 0,058) × 100% ≈ 15,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 10D: evaluasi dampak finansial dan teknis berbasis data terukur.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10C ke 10E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 10D yaitu mengubah rumus perhitungan KPI sesudah perbaikan sehingga perbandingan tidak setara.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran penting: mengubah data menjadi kebiasaan perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10E menguraikan integrasi angka dashboard ke dalam rapat singkat harian 5–10 menit (Tier 1 meeting) (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 10E: memahami bahwa nilai dashboard muncul dari disiplin menindaklanjuti penyimpangan tiap hari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi angka dashboard ke dalam rapat singkat harian 5–10 menit (Tier 1 meeting)</li>
    <li>Tunjuk satu pemilik aksi untuk setiap penyebab utama di Pareto mingguan</li>
    <li>Cek status perbaikan secara singkat pada rapat pergantian shift (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat Tier 1 harian, pemilik aksi, dan tenggat penyelesaian masalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjuk satu pemilik aksi untuk setiap penyebab utama di Pareto mingguan. 2. Cek status perbaikan secara singkat pada rapat pergantian shift. 3. Bagikan hasil penghematan terukur kepada operator agar motivasi tetap tinggi. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika operator melihat sendiri bahwa saran perbaikan rel pengumpan menurunkan berhenti harian lebih dari separuh, kualitas pencatatan alasan henti langsung meningkat pesat. Latihan: mengapa menampilkan dampak keberhasilan perbaikan penting bagi operator? Jawab: menumbuhkan rasa kepemilikan dan konsistensi pemakaian sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 10E tidak melampaui pembelajaran organisasi tingkat praktis lantai produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 10E berupa menganggap pemasangan layar dashboard otomatis menyelesaikan masalah tanpa tindakan mekanis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengumpulan Data dari Mesin Multi-Vendor dan Heterogen</h2></summary>
<p><strong>Catatan:</strong> Membahas strategi menyeragamkan data dari berbagai merek PLC dan usia mesin agar dapat tampil utuh pada satu dashboard terpadu.</p>

  <details>
  <summary><h3>A. Tantangan perbedaan format data dan satuan antar merek mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11A menguraikan normalisasi di lapisan data hub agar basis data selalu menyimpan satuan SI baku (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memetakan perbedaan satuan (mm vs inci, bar vs psi, °C vs °F) dan skala integer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi di lapisan data hub agar basis data selalu menyimpan satuan SI baku</li>
    <li>Catat format data mentah tiap mesin (mis. suhu dikali 10 pada register integer)</li>
    <li>Terapkan konversi skala dan satuan SI tepat di lapisan pengumpul data (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mapping sheet, faktor pengali skala, dan normalisasi satuan SI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat format data mentah tiap mesin (mis. suhu dikali 10 pada register integer). 2. Terapkan konversi skala dan satuan SI tepat di lapisan pengumpul data. 3. Pastikan semua catatan masuk ke historian memakai satu satuan seragam. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin A mengirim suhu `1805` (berarti 180,5 °C), sementara Mesin B mengirim float `180.5`; data hub menyamakan keduanya menjadi `180.5` °C. Latihan: di lapisan mana normalisasi satuan paling tepat dilakukan? Jawab: di lapisan data hub/collector sebelum disimpan ke historian.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 11A terbatas pada normalisasi data mesin multi-vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 10 menuju 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 11A adalah menyimpan campuran unit psi dan bar di kolom tabel database yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Standarisasi kode status mesin (Running, Idle, Fault, Setup, Offline)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11B menguraikan kemudahan membaca status seluruh lini dalam satu pandangan warna (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 11B: menyatukan puluhan kode internal merek berbeda ke dalam 5–6 status standar pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemudahan membaca status seluruh lini dalam satu pandangan warna</li>
    <li>Definisikan 5–6 status baku pabrik untuk seluruh lini</li>
    <li>Petakan kombinasi bit internal tiap PLC ke salah satu status baku tersebut (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>State mapping table (5 status baku) dan prioritas status bila bertumpuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan 5–6 status baku pabrik untuk seluruh lini. 2. Petakan kombinasi bit internal tiap PLC ke salah satu status baku tersebut. 3. Tetapkan prioritas (mis. Offline > Fault > E-stop > Setup > Running > Idle). (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di PLC Jepang kondisi menunggu bahan disebut 'WAIT_MAT', di PLC Eropa disebut 'STARVED'; keduanya dipetakan ke status baku 'Idle — Tunggu Bahan'. Latihan: apa manfaat menetapkan aturan prioritas saat dua bit status aktif bersamaan? Jawab: memastikan mesin selalu memiliki tepat satu status utama yang konsisten.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 11B berhenti pada standardisasi status operasi lintas merek PLC.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 11A ke 11C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 11B: membiarkan setiap mesin menampilkan kode status uniknya sendiri pada dashboard gabungan.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan adapter protokol di lapisan data hub (tanpa rincian IIoT lanjut)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11C menguraikan kemudahan mengganti satu merek mesin tanpa merombak dashboard shift (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11C, pembaca dapat memisahkan pengambilan data driver spesifik vendor dari aplikasi laporan di atasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemudahan mengganti satu merek mesin tanpa merombak dashboard shift</li>
    <li>Gunakan modul driver sesuai kemampuan PLC di sisi bawah data hub</li>
    <li>Terjemahkan semua data ke model tag standar internal di atasnya (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Decoupling layer, tag abstrak standar, dan antarmuka seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan modul driver sesuai kemampuan PLC di sisi bawah data hub. 2. Terjemahkan semua data ke model tag standar internal di atasnya. 3. Rujuk detail protokol MQTT/OPC UA lanjutan ke Buku 24. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika satu mesin tua diganti mesin baru beda merek, tim cukup memperbarui pemetaan di data hub sementara seluruh grafik OEE dan laporan shift tetap berjalan tanpa diubah. Latihan: keuntungan utama memisahkan driver PLC dari lapisan dashboard? Jawab: mencegah ketergantungan kaku antara perangkat keras mesin dan aplikasi pelaporan.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 11C khusus membedah pola arsitektur abstraksi data multi-vendor (bukan detail protokol Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 11B ke 11D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 11C berupa menghubungkan kueri dashboard langsung ke alamat register vendor spesifik.</p>
  </details>
  <details>
  <summary><h3>D. Strategi pemetaan untuk mesin tanpa dukungan antarmuka jaringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11D menguraikan pengukuran efisien mesin mekanis/hidrolik tua berbiaya terjangkau (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 11D adalah menambahkan kit pengumpul sinyal paralel sederhana (status, pulse hitung, CT arus).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran efisien mesin mekanis/hidrolik tua berbiaya terjangkau</li>
    <li>Ambil sinyal 'Jalan' dari kontak bantu kontaktor utama (melalui isolasi relay)</li>
    <li>Pasang sensor foto di jalur keluar untuk menghitung unit selesai (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relay status kering, sensor foto output, CT arus split-core, dan edge I/O.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sinyal 'Jalan' dari kontak bantu kontaktor utama (melalui isolasi relay). 2. Pasang sensor foto di jalur keluar untuk menghitung unit selesai. 3. Pasang CT split-core di kabel daya utama untuk estimasi kWh/jam. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu kotak Retrofit Mini (biaya rendah) berhasil memasukkan 3 mesin potong lama ke dalam laporan OEE otomatis tanpa menyentuh kabel kendali dalam. Latihan: keunggulan memakai CT arus tipe split-core untuk mesin lama? Jawab: dapat dijepit di sekeliling kabel tanpa harus memutus kabel daya utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 11D: solusi pengumpulan sinyal eksternal mesin tua.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 11C ke 11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 11D yaitu menyambung kabel sensor paralel langsung tanpa isolasi ke sirkuit 220 VAC mesin.</p>
  </details>
  <details>
  <summary><h3>E. Validasi silang format laporan lintas mesin baru dan lama</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11E menguraikan uji coba perbandingan 1 shift paralel untuk setiap mesin yang baru diintegrasikan (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 11E: memastikan seluruh mesin menghasilkan skema tabel log yang identik sebelum tampil di dashboard.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji coba perbandingan 1 shift paralel untuk setiap mesin yang baru diintegrasikan</li>
    <li>Uji aliran tag mesin baru menggunakan satu template standar</li>
    <li>Bandingkan angka laporan digital dengan pengamatan manual selama 1 shift penuh (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist onboarding mesin baru, skema log baku, dan verifikasi 1 shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji aliran tag mesin baru menggunakan satu template standar. 2. Bandingkan angka laporan digital dengan pengamatan manual selama 1 shift penuh. 3. Baru masukkan ke dashboard produksi utama setelah lolos akurasi. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengujian 1 shift pada mesin baru langsung menemukan kesalahan arah hitung reject yang terbalik sebelum sempat merusak laporan bulanan lini. Latihan: kapan mesin baru layak ditambahkan ke tampilan gabungan OEE pabrik? Jawab: sesudah terverifikasi cocok dengan pengamatan manual minimal selama 1 shift.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 11E tidak melampaui prosedur onboarding mesin ke dalam sistem pemantauan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 11E berupa langsung menggabungkan mesin belum tervalidasi ke angka rata-rata OEE lini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Mengelola Beban Jaringan, Gangguan Koneksi, dan Buffer Lokal</h2></summary>
<p><strong>Catatan:</strong> Menjamin keandalan pengumpulan data saat jaringan Ethernet pabrik sibuk atau terputus sementara melalui penyangga store-and-forward.</p>

  <details>
  <summary><h3>A. Estimasi volume data harian per mesin dan perencanaan kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12A menguraikan menghindari kejutan disk penuh setelah 6 bulan operasi (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menghitung perkiraan konsumsi bandwidth dan ruang penyimpanan data per 100 tag.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari kejutan disk penuh setelah 6 bulan operasi</li>
    <li>Hitung jumlah tag × frekuensi kirim/detik × ukuran per titik</li>
    <li>Kalikan 86.400 detik untuk memperoleh kebutuhan harian (kurangi bila on-change) (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran titik data (~16–32 byte terkompresi), laju tulis/detik, dan kapasitas disk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah tag × frekuensi kirim/detik × ukuran per titik. 2. Kalikan 86.400 detik untuk memperoleh kebutuhan harian (kurangi bila on-change). 3. Sediakan cadangan kapasitas minimal 3× lipat untuk pertumbuhan dan buffer gangguan. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>100 tag tercatat rata-rata tiap 10 detik = 864.000 titik/hari; pada ~30 byte/titik dibutuhkan sekitar 26 MB/hari (~0,78 GB/bulan per mesin sebelum kompresi). Latihan: berapa perkiraan ruang mentah per bulan untuk 10 mesin serupa? Jawab: sekitar 7,8 GB/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 12A terbatas pada perhitungan dasar kapasitas data sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 11 menuju 12B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 12A adalah menganggap penyimpanan histori tidak akan pernah habis selama server menyala.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Store-and-Forward pada data hub lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12B menguraikan pengiriman otomatis berurutan ketika jaringan pulih tanpa menimpa data baru (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 12B: memastikan data produksi dan energi tetap tercatat di memori lokal saat server pusat mati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengiriman otomatis berurutan ketika jaringan pulih tanpa menimpa data baru</li>
    <li>Ukuran buffer lokal harus sanggup menampung minimal 24–72 jam data offline</li>
    <li>Kirim kembali data tertunda secara bertahap (rate-limited) saat tautan pulih agar tidak membanjiri jaringan (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Local ring buffer, kapasitas jam/hari offline, dan bandwidth throttling saat sync.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukuran buffer lokal harus sanggup menampung minimal 24–72 jam data offline. 2. Kirim kembali data tertunda secara bertahap (rate-limited) saat tautan pulih agar tidak membanjiri jaringan. 3. Beri alarm pemeliharaan jika buffer lokal >80% penuh. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pemeliharaan switch IT selama 2 jam, data hub menyimpan seluruh hitungan botol secara lokal lalu mengunggahnya kembali dalam 30 detik setelah koneksi normal. Latihan: mengapa pengiriman ulang data tertunda perlu dibatasi lajunya (throttled)? Jawab: mencegah lonjakan trafik mendadak yang mengganggu jaringan pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 12B berhenti pada ketahanan akuisisi data terhadap gangguan jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12A ke 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 12B: membiarkan buffer lokal meluap diam-diam tanpa notifikasi ke teknisi.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan kesehatan data hub dan alarm koneksi terputus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12C menguraikan pembedaan tegas antara 'Mesin Mati (0 output)' dan 'Komunikasi Mesin Terputus' (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12C, pembaca dapat mendeteksi dini mesin yang berhenti melapor sebelum angka laporan shift dianggap nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan tegas antara 'Mesin Mati (0 output)' dan 'Komunikasi Mesin Terputus'</li>
    <li>Atur pemeriksaan heartbeat tiap 60 detik dari setiap data hub</li>
    <li>Jika tidak ada pembaruan >3 menit, ubah warna kotak mesin menjadi abu-abu bertanda 'OFFLINE' (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Heartbeat mesin, dead-man alert, dan status abu-abu 'Offline'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur pemeriksaan heartbeat tiap 60 detik dari setiap data hub. 2. Jika tidak ada pembaruan >3 menit, ubah warna kotak mesin menjadi abu-abu bertanda 'OFFLINE'. 3. Kirim pemberitahuan ringan ke tim pemeliharaan jaringan. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menandai mesin yang putus kabel sebagai 'OFFLINE' alih-alih 'STOP' mencegah pengawas menyalahkan operator atas gangguan jaringan. Latihan: risiko jika status putus komunikasi dicatat sebagai output nol? Jawab: menurunkan palsu angka Availability dan memicu analisis downtime keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 12C khusus membedah pengawasan konektivitas sistem pengumpul data.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 12B ke 12D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 12C berupa mengabaikan mesin yang 'diam' tanpa pembaruan data selama beberapa jam.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga ketahanan daya data hub dengan UPS mini</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12D menguraikan penggunaan UPS 24 VDC berkapasitas kecil untuk shutdown rapi atau tetap hidup singkat (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 12D adalah mencegah korupsi basis data lokal ketika terjadi kedip listrik (power dip) di panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan UPS 24 VDC berkapasitas kecil untuk shutdown rapi atau tetap hidup singkat</li>
    <li>Evaluasi apakah data hub memakai penyimpanan SSD/SD yang rentan korup bila daya putus tiba-tiba</li>
    <li>Tambahkan UPS mini 24 VDC atau kapasitor penahan agar penulisan file terakhir selalu tuntas (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mini-UPS 24 VDC, graceful shutdown, dan proteksi sistem berkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah data hub memakai penyimpanan SSD/SD yang rentan korup bila daya putus tiba-tiba. 2. Tambahkan UPS mini 24 VDC atau kapasitor penahan agar penulisan file terakhir selalu tuntas. 3. Uji skenario mati daya mendadak saat komisioning. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah memasang UPS 24 VDC kecil di panel gateway, tidak ada lagi kejadian kartu memori rusak akibat pemadaman listrik singkat bulanan. Latihan: manfaat utama UPS mini bagi perangkat pencatat data lokal? Jawab: mencegah kerusakan file database saat listrik padam mendadak.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 12D: keandalan daya perangkat pengumpul data lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12C ke 12E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 12D yaitu mematikan sakelar utama data hub berulang kali tanpa prosedur shutdown aman.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan rencana pemulihan bencana (disaster recovery) ringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12E menguraikan prosedur fallback singkat menggunakan buffer HMI/kertas cadangan terstruktur (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 12E: memastikan pencatatan produksi darurat tetap siap saat server MES pusat tidak dapat diakses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur fallback singkat menggunakan buffer HMI/kertas cadangan terstruktur</li>
    <li>Tetapkan prosedur tertulis jika server laporan mati >2 jam</li>
    <li>Andalkan data buffer HMI/data hub sebagai sumber rekonsiliasi utama setelah server pulih (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur fallback, backup eksternal, dan uji pulih tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan prosedur tertulis jika server laporan mati >2 jam. 2. Andalkan data buffer HMI/data hub sebagai sumber rekonsiliasi utama setelah server pulih. 3. Lakukan simulasi pemulihan singkat sekali setahun. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan prosedur tertulis 1 halaman, operator tetap tenang menjalankan produksi meski server dashboard pusat sedang dalam perbaikan. Latihan: apakah matinya server dashboard OEE boleh langsung menghentikan produksi fisik mesin? Jawab: tidak, sistem kontrol lokal mesin harus tetap independen.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 12E tidak melampaui kemandirian operasi mesin terhadap sistem pelaporan atas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 12E berupa mengunci syarat izin jalan mesin agar selalu bergantung pada respons server laporan MES.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Integrasi Data Kualitas Dasar dan Keterlacakan Batch</h2></summary>
<p><strong>Catatan:</strong> Menautkan angka produk ditolak (reject), penyebab cacat, dan nomor batch produksi langsung dari sisi mesin ke laporan OEE.</p>

  <details>
  <summary><h3>A. Pengumpulan jumlah produk baik (GQ) dan cacat (SQ) otomatis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13A menguraikan verifikasi keseimbangan hitungan Masuk = Keluar Baik + Reject (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memasang titik sensor hitung terpisah antara jalur masuk, jalur reject, dan jalur keluar baik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi keseimbangan hitungan Masuk = Keluar Baik + Reject</li>
    <li>Tempatkan sensor reject tepat pada saluran buang pendorong (ejector)</li>
    <li>Cek secara berkala bahwa jumlah masuk mendekati jumlah baik + cacat (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Good Quantity (GQ), Scrap Quantity (SQ), dan neraca jumlah unit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan sensor reject tepat pada saluran buang pendorong (ejector). 2. Cek secara berkala bahwa jumlah masuk mendekati jumlah baik + cacat. 3. Catat penyimpangan apabila selisih menandakan adanya produk tersangkut atau diambil manual. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan sensor pada corong buang unit gagal segel menghilangkan kebutuhan menghitung tumpukan botol cacat secara manual di akhir shift. Latihan: rumus keseimbangan sederhana antara input, output baik, dan reject? Jawab: Input ≈ Output Baik + Reject (+ sampel uji bila ada).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 13A terbatas pada akuisisi otomatis komponen kualitas OEE sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 12 menuju 13B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 13A adalah menganggap seluruh produk yang hilang tanpa catatan otomatis sebagai produk baik.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi singkat alasan cacat (defect code) di titik reject</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13B menguraikan penggunaan grafik Pareto cacat sejajar dengan Pareto waktu henti (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 13B: memetakan jenis cacat produk utama (segel bocor, label miring, berat kurang) untuk analisis mutu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan grafik Pareto cacat sejajar dengan Pareto waktu henti</li>
    <li>Jika ada alat ukur otomatis (checkweigher/kamera), ambil jenis reject langsung darinya</li>
    <li>Untuk inspeksi visual manual, cukup gunakan 4–5 tombol kategori cacat di HMI (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Defect code, sumber otomatis (checkweigher/kamera) vs manual sampling.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika ada alat ukur otomatis (checkweigher/kamera), ambil jenis reject langsung darinya. 2. Untuk inspeksi visual manual, cukup gunakan 4–5 tombol kategori cacat di HMI. 3. Tampilkan rasio cacat per kode pada laporan akhir shift. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memisahkan reject 'Berat Kurang' dari 'Segel Bocor' memungkinkan tim langsung menyetel ulang nozzle pengisi tanpa menyentuh pemanas seal. Latihan: mengapa kode alasan reject tidak perlu terlalu rinci di sisi mesin? Jawab: agar pencatatan tetap cepat dan konsisten di setiap shift.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 13B berhenti pada klasifikasi cacat dasar terhubung ke laporan Quality OEE.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13A ke 13C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 13B: menumpuk seluruh jenis cacat dalam satu ember tanpa pencatatan penyebab.</p>
  </details>
  <details>
  <summary><h3>C. Pengaitan nomor batch/order ke catatan OEE dan energi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13C menguraikan kemudahan menelusuri biaya energi dan efisiensi per pesanan pelanggan (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13C, pembaca dapat menandai setiap interval produksi, reject, dan kWh dengan kode batch yang sedang berjalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemudahan menelusuri biaya energi dan efisiensi per pesanan pelanggan</li>
    <li>Masukkan nomor order/batch saat memulai produksi di HMI atau tarik dari MES ringan</li>
    <li>Simpan nomor batch tersebut bersama setiap baris log output, reject, dan energi (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batch_id / work_order_id, waktu mulai/selesai batch, dan laporan per batch.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan nomor order/batch saat memulai produksi di HMI atau tarik dari MES ringan. 2. Simpan nomor batch tersebut bersama setiap baris log output, reject, dan energi. 3. Buat ringkasan efisiensi otomatis saat batch dinyatakan selesai. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tag batch, pabrik dapat langsung membandingkan konsumsi energi per unit untuk Batch #1042 dibanding batch sejenis bulan sebelumnya. Latihan: manfaat mengaitkan kode batch pada data reject dan energi? Jawab: memungkinkan evaluasi biaya dan mutu spesifik per pesanan atau per bahan baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 13C khusus membedah keterlacakan tingkat batch dasar sisi mesin (bukan sistem ERP penuh).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 13B ke 13D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 13C berupa menggabungkan seluruh data harian tanpa memisahkan nomor batch.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung kerugian biaya akibat produk cacat dan energi terbuang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13D menguraikan menggabungkan biaya bahan baku terbuang ditambah energi yang sudah habis untuk membuat produk cacat (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 13D adalah menerjemahkan angka SQ dan kWh/unit menjadi perkiraan nilai kerugian finansial yang mudah dipahami.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggabungkan biaya bahan baku terbuang ditambah energi yang sudah habis untuk membuat produk cacat</li>
    <li>Hitung jumlah unit cacat (SQ) selama satu bulan</li>
    <li>Kalikan dengan estimasi biaya bahan dan energi per unit (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cost of poor quality (CoPQ) sederhana = SQ × (biaya bahan + biaya energi/unit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah unit cacat (SQ) selama satu bulan. 2. Kalikan dengan estimasi biaya bahan dan energi per unit. 3. Sajikan angka ini saat mengusulkan investasi perbaikan sensor atau pemeliharaan. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengurangi 1.500 unit cacat/bulan tidak hanya menyelamatkan bahan baku, melainkan juga menghemat energi yang sebelumnya terbuang untuk memproses unit gagal. Latihan: mengapa produk cacat selalu menaikkan angka kWh per unit baik? Jawab: energi tetap terpakai untuk membuatnya tetapi pembagi produk baik (GQ) berkurang.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 13D: estimasi sederhana dampak biaya mutu dan energi.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13C ke 13E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 13D yaitu hanya menghitung kerugian cacat dari harga jual tanpa melihat energi terbuang.</p>
  </details>
  <details>
  <summary><h3>E. Penghubungan peringatan kualitas beruntun ke pengawasan shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13E menguraikan mencegah produksi berjalan lama menghasilkan ribuan unit rusak tanpa disadari (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 13E: memicu peringatan dini jika tingkat cacat melonjak melampaui batas (mis. >3% dalam 15 menit).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencegah produksi berjalan lama menghasilkan ribuan unit rusak tanpa disadari</li>
    <li>Hitung persentase reject dalam 15 menit terakhir secara bergulir</li>
    <li>Beri tanda kuning bila melewati ambang normal (mis. 2%) dan peringatan merah bila >5% (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jendela evaluasi bergerak (rolling window 15 menit), ambang reject %.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung persentase reject dalam 15 menit terakhir secara bergulir. 2. Beri tanda kuning bila melewati ambang normal (mis. 2%) dan peringatan merah bila >5%. 3. Hentikan/periksa segera untuk menghemat bahan baku. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika label mulai bergeser akibat rol kotor, peringatan rolling reject 15 menit membunyikan notifikasi jauh sebelum akhir shift tiba. Latihan: keunggulan ambang reject bergulir 15 menit dibanding cek akhir shift? Jawab: menghentikan pemborosan bahan baku lebih dini.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 13E tidak melampaui peringatan kualitas waktu dekat di sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 menuju Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 13E berupa baru menyadari cacat massal saat pengecekan gudang di akhir hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Tarif Listrik, Beban Puncak (Peak Demand), dan Penjadwalan Mesin</h2></summary>
<p><strong>Catatan:</strong> Membantu manajer operasi melihat bagaimana pola nyala mesin berdaya besar memengaruhi biaya beban puncak (kW) dan tarif waktu pemakaian.</p>

  <details>
  <summary><h3>A. Perbedaan biaya energi (kWh) dan biaya beban puncak (kW)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14A menguraikan pengaruh menyalakan beberapa mesin berdaya besar secara serentak (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memahami bahwa tagihan listrik industri tidak hanya bergantung pada total kWh tetapi juga puncak daya (kW).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh menyalakan beberapa mesin berdaya besar secara serentak</li>
    <li>Ambil data profil daya total (kW) lini setiap 15 menit</li>
    <li>Tandai jendela waktu dengan lonjakan kW tertinggi selama 1 bulan (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi (kWh), daya puncak/peak demand (kW dalam jendela 15/30 menit), dan tarif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil data profil daya total (kW) lini setiap 15 menit. 2. Tandai jendela waktu dengan lonjakan kW tertinggi selama 1 bulan. 3. Identifikasi mesin mana saja yang beroperasi bersamaan pada jendela puncak tersebut. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghidupkan 3 oven pemanas dan 2 kompresor besar pada menit yang sama menciptakan lonjakan beban puncak yang dapat menaikkan biaya tetap bulanan. Latihan: apa perbedaan satuan energi dan satuan beban puncak? Jawab: energi memakai kWh, sedangkan beban puncak memakai kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 14A terbatas pada pengantar profil beban puncak listrik tingkat lini (bukan kontrak utilitas penuh).</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 13 menuju 14B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 14A adalah hanya fokus menurunkan total kWh sambil membiarkan lonjakan daya puncak serentak.</p>
  </details>
  <details>
  <summary><h3>B. Penjadwalan tunda (staggered startup) saat awal shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14B menguraikan pengaturan urutan pemanasan/startup sederhana pada SOP shift pagi (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 14B: memangkas lonjakan puncak awal shift dengan menyalakan mesin besar berurutan tiap 5–10 menit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan urutan pemanasan/startup sederhana pada SOP shift pagi</li>
    <li>Daftarkan mesin berdaya paling besar saat fase startup (pemanas, motor berat)</li>
    <li>Susun jadwal nyala berurutan dengan jeda 5–10 menit (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Staggered start interval, daya rata-rata per 15 menit, dan pengurangan puncak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan mesin berdaya paling besar saat fase startup (pemanas, motor berat). 2. Susun jadwal nyala berurutan dengan jeda 5–10 menit. 3. Pantau grafik daya 15 menit sesudah jadwal diterapkan. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menyalakan pemanas Lini 1 pada 06:30, Lini 2 pada 06:40, dan Lini 3 pada 06:50, beban puncak startup turun sekitar 18%. Latihan: apakah staggered startup menurunkan total produksi bila dijadwalkan tepat sebelum jam shift? Jawab: tidak, seluruh lini tetap siap tepat waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 14B berhenti pada strategi penjadwalan beban puncak sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 14A ke 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 14B: menyalakan semua mesin berat sekaligus pada detik yang sama setiap pagi.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali efek tarif waktu pemakaian (WBP versus LWBP)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14C menguraikan evaluasi kWh yang terpakai pada jam tarif mahal dibandingkan tarif normal (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14C, pembaca dapat memetakan jam beban puncak (Waktu Beban Puncak / WBP) agar proses boros dapat digeser bila memungkinkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi kWh yang terpakai pada jam tarif mahal dibandingkan tarif normal</li>
    <li>Beri tanda batas jam tarif WBP (mis. 17:00–22:00 atau sesuai regulasi setempat) pada grafik daya harian</li>
    <li>Hitung persentase energi produksi yang jatuh di jam WBP (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>WBP (tarif tinggi), LWBP (tarif normal), dan rasio biaya per jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri tanda batas jam tarif WBP (mis. 17:00–22:00 atau sesuai regulasi setempat) pada grafik daya harian. 2. Hitung persentase energi produksi yang jatuh di jam WBP. 3. Evaluasi peluang menggeser batch energi tinggi atau pemeliharaan ke luar jam WBP. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggeser jadwal pengeringan bahan baku yang fleksibel dari pukul 18:00 ke pukul 23:00 langsung memangkas biaya listrik tanpa mengurangi output harian. Latihan: mengapa memberi penanda jam WBP pada dashboard energi sangat bermanfaat? Jawab: membantu pengawas menyadari dampak waktu pemakaian terhadap biaya produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 14C khusus membedah kesadaran biaya waktu pemakaian pada monitoring energi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 14B ke 14D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 14C berupa menganggap 1 kWh listrik selalu berharga sama di setiap jam sepanjang hari.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi peralatan lupa dimatikan saat akhir shift dan akhir pekan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14D menguraikan peringatan sederhana bila daya mesin tetap tinggi >1 jam setelah shift berakhir (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 14D adalah menggunakan grafik beban dasar akhir pekan untuk menemukan pemborosan energi tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peringatan sederhana bila daya mesin tetap tinggi >1 jam setelah shift berakhir</li>
    <li>Periksa grafik daya total pada malam hari atau hari libur saat pabrik tutup</li>
    <li>Bandingkan dengan beban minimum wajar (mis. lampu jaga, server) (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Off-shift power alert, baseline libur akhir pekan, dan checklist mati daya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa grafik daya total pada malam hari atau hari libur saat pabrik tutup. 2. Bandingkan dengan beban minimum wajar (mis. lampu jaga, server). 3. Pasang notifikasi otomatis bila ada mesin masih menyedot daya tinggi di luar jadwal. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Grafik Minggu pagi mengungkap kompresor dan pemanas Lini 4 lupa dimatikan sejak Sabtu malam, membuang ratusan kWh sia-sia. Latihan: waktu terbaik menemukan peralatan yang lupa dimatikan? Jawab: memantau kurva daya pada malam pergantian hari atau akhir pekan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 14D: deteksi pemborosan di luar jam produksi aktif.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 14C ke 14E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 14D yaitu tidak pernah memeriksa grafik konsumsi energi pada hari libur produksi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan laporan energi mingguan untuk rapat manajemen</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14E menguraikan menghubungkan bukti penghematan data energi langsung ke keputusan investasi teknis (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 14E: menyajikan tren kWh/unit, puncak kW, dan pemborosan Idle dalam satu ringkasan eksekutif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghubungkan bukti penghematan data energi langsung ke keputusan investasi teknis</li>
    <li>Rangkum total kWh, kWh/unit per SKU, puncak kW, dan estimasi biaya energi saat Idle</li>
    <li>Sorot perbaikan yang berhasil maupun anomali yang perlu diselidiki (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan 1 halaman, tren 4 minggu, dan daftar peluang penghematan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rangkum total kWh, kWh/unit per SKU, puncak kW, dan estimasi biaya energi saat Idle. 2. Sorot perbaikan yang berhasil maupun anomali yang perlu diselidiki. 3. Rujuk audit energi pabrik lengkap ke rumpun Manajemen Energi dan Utilitas Pabrik. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan mingguan ringkas membantu manajemen menyetujui anggaran penggantian isolasi pemanas karena estimasi waktu balik modalnya (payback) jelas. Latihan: metrik utama apa yang paling adil melaporkan efisiensi energi mingguan ke manajemen? Jawab: kWh per unit produksi (EnPI) per jenis produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 14E tidak melampaui pelaporan energi terpadu sisi mesin mengacu ISO 50001:2018.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 menuju Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 14E berupa mengirim tumpukan file CSV mentah tanpa ringkasan tren atau interpretasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemetaan Aliran Data dari Mesin Menuju Lapisan MES Ringan</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan format payload ringkas, mekanisme transaksi event produksi, dan koordinasi sederhana antara sisi mesin dan MES ringan tanpa membahas ERP penuh.</p>

  <details>
  <summary><h3>A. Merancang paket pesan JSON/tabel standar untuk status dan produksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15A menguraikan menjaga ukuran pesan kecil dan mudah dibaca lintas platform analitik (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menyusun skema pesan ringkas berisi identitas mesin, status, jumlah unit, dan stempel waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjaga ukuran pesan kecil dan mudah dibaca lintas platform analitik</li>
    <li>Kunci nama field seragam dan format waktu ISO-8601 (UTC atau offset zona waktu jelas)</li>
    <li>Sertakan tipe data tegas (integer untuk counter, float untuk energi) (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema: `machine_id`, `ts_iso`, `state`, `good_qty`, `scrap_qty`, `kwh_total`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kunci nama field seragam dan format waktu ISO-8601 (UTC atau offset zona waktu jelas). 2. Sertakan tipe data tegas (integer untuk counter, float untuk energi). 3. Hindari mengubah nama field tanpa penomoran versi skema. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu objek ringkas `{ "machine_id": "KMS-03", "ts": "2026-12-24T08:00:00Z", "state": "RUN", "good": 14520, "scrap": 12, "kwh": 412.6 }` sudah cukup menjadi fondasi OEE dan energi. Latihan: mengapa format waktu ISO-8601 dianjurkan? Jawab: tidak ambigu antara format tanggal MM/DD dan DD/MM.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 15A terbatas pada desain skema pertukaran data sederhana menuju MES ringan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 14 menuju 15B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 15A adalah memakai format tanggal lokal ambigu tanpa zona waktu dalam log pertukaran data.</p>
  </details>
  <details>
  <summary><h3>B. Model pengiriman: Snapshot Periodik versus Event Kejadian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15B menguraikan keseimbangan akurasi waktu henti dan keringanan beban jaringan (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 15B: memilih pengiriman event untuk perubahan status/alarm dan periodik untuk angka kumulatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan akurasi waktu henti dan keringanan beban jaringan</li>
    <li>Kirim pesan event seketika setiap mesin berubah status, berganti batch, atau muncul alarm</li>
    <li>Kirim snapshot periodik (tiap 1–5 menit) berisi counter kumulatif dan kWh (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Event-driven (Start/Stop/Fault/Batch) dan periodic telemetry (1–5 menit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kirim pesan event seketika setiap mesin berubah status, berganti batch, atau muncul alarm. 2. Kirim snapshot periodik (tiap 1–5 menit) berisi counter kumulatif dan kWh. 3. Pastikan kedua aliran memakai `machine_id` dan waktu sumber yang sama. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pendekatan hibrida menangkap detik tepat mesin berhenti (event) sekaligus menjaga grafik tren energi tetap mulus tanpa celah (periodik). Latihan: informasi mana yang lebih tepat dikirim secara event-driven: status berhenti mesin atau kWh kumulatif? Jawab: status berhenti mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 15B berhenti pada kombinasi pola kirim event dan periodik.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 15A ke 15C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 15B: mengirim status yang sama berulang setiap detik saat tidak ada perubahan.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola informasi perintah produksi (Work Order) masuk ke mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15C menguraikan menghindari salah ketik nomor order manual oleh operator di lantai produksi (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15C, pembaca dapat menyederhanakan pemilihan resep dan nomor batch di HMI agar sinkron dengan jadwal shift.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari salah ketik nomor order manual oleh operator di lantai produksi</li>
    <li>Tampilkan daftar singkat 3–5 order aktif shift ini untuk dipilih operator di HMI</li>
    <li>Ketika operator menekan 'Mulai Order', otomatis tautkan SKU dan PRI yang sesuai (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Work_order_id, sku_code, target_qty, dan konfirmasi aktif di HMI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan daftar singkat 3–5 order aktif shift ini untuk dipilih operator di HMI. 2. Ketika operator menekan 'Mulai Order', otomatis tautkan SKU dan PRI yang sesuai. 3. Kunci perubahan order di tengah produksi tanpa alasan jelas. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memilih `WO-2026-884` dari daftar singkat menggantikan pengetikan manual yang sering salah huruf dan memecah laporan OEE. Latihan: keuntungan utama memilih Work Order dari daftar dibanding mengetik bebas? Jawab: mengurangi salah ketik kode batch/SKU yang merusak keterlacakan laporan.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 15C khusus membedah koordinasi ringan Work Order di sisi mesin (bukan implementasi MES/ERP penuh).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 15B ke 15D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 15C berupa mengizinkan pengetikan bebas nomor order tanpa validasi format.</p>
  </details>
  <details>
  <summary><h3>D. Mengatasi penundaan atau konflik data saat mesin berganti shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15D menguraikan memastikan 1 siklus/produk tidak tercatat ganda pada shift pagi dan shift siang (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 15D adalah menetapkan aturan potong waktu (cutoff) yang tegas di batas pergantian shift.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan 1 siklus/produk tidak tercatat ganda pada shift pagi dan shift siang</li>
    <li>Buat snapshot wajib tepat pada detik pergantian shift (07:00, 15:00, 23:00)</li>
    <li>Hitung output shift dari selisih counter snapshot akhir dikurangi snapshot awal (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Shift boundary cutoff (mis. 07:00:00), delta perhitungan antar-snapshot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat snapshot wajib tepat pada detik pergantian shift (07:00, 15:00, 23:00). 2. Hitung output shift dari selisih counter snapshot akhir dikurangi snapshot awal. 3. Masukkan kejadian berhenti yang melintasi batas shift secara terpotong di masing-masing shift. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin yang berhenti dari 14:50 sampai 15:15 menyumbang 10 menit downtime di shift pagi dan 15 menit downtime di shift siang. Latihan: mengapa snapshot wajib tepat di batas shift diperlukan? Jawab: menjamin pembagian produksi dan energi antar-shift presisi tanpa tumpang tindih.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 15D: aturan pemotongan waktu lintas shift.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 15C ke 15E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 15D yaitu membebankan seluruh 25 menit henti lintas shift ke shift berikutnya secara sembarang.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kontrak data (Data Contract) antara mesin dan sistem atas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15E menguraikan mencegah perubahan diam-diam pada program PLC merusak dashboard pabrik (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 15E: menyepakati satu dokumen singkat berisi daftar tag, tipe data, satuan, dan pemilik tanggung jawab.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencegah perubahan diam-diam pada program PLC merusak dashboard pabrik</li>
    <li>Daftarkan seluruh tag yang diekspos keluar mesin beserta rentang valid dan satuannya</li>
    <li>Sepakati siapa yang harus diberi tahu sebelum ada perubahan alamat/skala tag (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data Contract 1–2 halaman, pemilik tag OT/IT, dan notifikasi perubahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh tag yang diekspos keluar mesin beserta rentang valid dan satuannya. 2. Sepakati siapa yang harus diberi tahu sebelum ada perubahan alamat/skala tag. 3. Simpan kontrak data di repositori proyek mesin. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat insinyur PLC harus mengganti tipe data counter, keberadaan kontrak data membuatnya berkoordinasi lebih dulu dengan tim dashboard sebelum mengunggah revisi. Latihan: apa akibatnya jika tim OT mengubah skala register tanpa pemberitahuan? Jawab: angka OEE atau energi di dashboard langsung meleset drastis tanpa error koneksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 15E tidak melampaui tata kelola kontrak data ringan antara OT dan IT.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 menuju Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 15E berupa mengubah alamat register PLC yang sedang terhubung ke laporan produksi tanpa koordinasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Implementasi Bertahap: Pilot 1 Mesin hingga Lini Penuh</h2></summary>
<p><strong>Catatan:</strong> Memberikan peta jalan realistis mulai dari uji coba satu mesin berisiko rendah (pilot) sebelum menggandakan sistem ke seluruh lantai pabrik.</p>

  <details>
  <summary><h3>A. Kriteria memilih 1 mesin terbaik untuk proyek percontohan (pilot)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16A menguraikan menghindari mesin paling tua/rumit maupun mesin yang tidak pernah bermasalah (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memilih mesin yang representatif, berdampak nyata, dan mudah diakses datanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari mesin paling tua/rumit maupun mesin yang tidak pernah bermasalah</li>
    <li>Pilih mesin bottleneck yang sedang mengalami downtime sedang hingga tinggi</li>
    <li>Pastikan pengumpulan sinyalnya relatif sederhana (risiko kecil) (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pilot: bottleneck lini, PLC modern, dukungan operator terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih mesin bottleneck yang sedang mengalami downtime sedang hingga tinggi. 2. Pastikan pengumpulan sinyalnya relatif sederhana (risiko kecil). 3. Libatkan 1–2 operator antusias sebagai penguji awal. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memilih 1 mesin pengemas botol sebagai pilot membuahkan bukti penghematan dalam 8 minggu sehingga mempermudah persetujuan ekspansi ke 5 mesin berikutnya. Latihan: mengapa mesin yang paling rumit sebaiknya tidak dijadikan pilot pertama? Jawab: berisiko menunda pembuktian manfaat dan menguras kepercayaan tim.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 16A terbatas pada strategi pemilihan proyek pilot integrasi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 15 menuju 16B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 16A adalah langsung menghubungkan 30 mesin sekaligus pada fase pertama tanpa uji coba.</p>
  </details>
  <details>
  <summary><h3>B. Rencana 4 minggu: Pasang → Validasi → Pakai → Perbaiki</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16B menguraikan fokus mendapatkan data bersih sebelum menambah fitur kosmetik dashboard (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 16B: membagi proyek pilot ke dalam tonggak mingguan yang jelas dan terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus mendapatkan data bersih sebelum menambah fitur kosmetik dashboard</li>
    <li>Minggu 1: pasang koneksi baca-saja dan konfirmasi tag masuk ke data hub</li>
    <li>Minggu 2: rekonsiliasi angka sensor dengan hitungan fisik shift (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Minggu 1 koneksi/tag, Minggu 2 validasi akurasi, Minggu 3 uji pakai shift, Minggu 4 evaluasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Minggu 1: pasang koneksi baca-saja dan konfirmasi tag masuk ke data hub. 2. Minggu 2: rekonsiliasi angka sensor dengan hitungan fisik shift. 3. Minggu 3–4: jalankan rapat shift memakai dashboard dan catat penyesuaian kode alasan henti. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jadwal bertahap 4 minggu menjaga fokus tim sehingga di akhir bulan pertama pabrik sudah memiliki satu mesin ber-OEE dan EnPI terverifikasi. Latihan: fokus utama pada minggu ke-2 proyek pilot? Jawab: memvalidasi keakuratan angka digital terhadap kondisi fisik di lantai produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 16B berhenti pada manajemen tahap proyek pilot ringan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16A ke 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 16B: melewatkan tahap validasi fisik dan langsung mempresentasikan angka mentah ke manajemen.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur keberhasilan pilot secara objektif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16C menguraikan akurasi data ≥98%, alasan henti terisi ≥95%, dan pemakaian aktif dalam rapat harian (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16C, pembaca dapat menetapkan 3 kriteria lulus sebelum proyek diperluas ke seluruh lini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akurasi data ≥98%, alasan henti terisi ≥95%, dan pemakaian aktif dalam rapat harian</li>
    <li>Pastikan selisih output PLC vs gudang ≤2% selama 2 minggu berturut-turut</li>
    <li>Pastikan downtime terklasifikasi ≥95% (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gate criteria: akurasi, kelengkapan, dan adopsi operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan selisih output PLC vs gudang ≤2% selama 2 minggu berturut-turut. 2. Pastikan downtime terklasifikasi ≥95%. 3. Pastikan pengawas shift rutin membuka dashboard tiap pergantian shift. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek pilot dinyatakan lulus bukan semata karena kabel sudah terpasang, melainkan karena angka di layar benar-benar dipercaya dan dipakai rapat harian. Latihan: sebutkan minimal dua kriteria lulus pilot sebelum digandakan ke mesin lain! Jawab: akurasi hitung ≥98% dan kelengkapan alasan henti ≥95%.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 16C khusus membedah kriteria keberhasilan proyek percontohan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 16B ke 16D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 16C berupa memperluas sistem ke seluruh pabrik padahal pilot pertama masih penuh selisih angka.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun template standar untuk replikasi cepat ke mesin lain</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16D menguraikan memangkas waktu integrasi mesin ke-2 hingga ke-10 secara drastis (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 16D adalah membungkus konvensi tag, skema status, dan halaman dashboard ke dalam satu template.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memangkas waktu integrasi mesin ke-2 hingga ke-10 secara drastis</li>
    <li>Rapikan daftar tag, definisi status, dan pohon alasan hasil pembelajaran pilot</li>
    <li>Buat template dashboard yang tinggal mengganti parameter `machine_id` (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Template tag, checklist instalasi 1 halaman, dan pustaka dashboard seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rapikan daftar tag, definisi status, dan pohon alasan hasil pembelajaran pilot. 2. Buat template dashboard yang tinggal mengganti parameter `machine_id`. 3. Latih teknisi lokal memasang konfigurasi sesuai checklist standar. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah pilot butuh 4 minggu, replikasi mesin pengemas ke-2 dan ke-3 masing-masing hanya memerlukan 3–4 hari kerja memakai template baku. Latihan: manfaat utama membuat template standar pasca-pilot? Jawab: mempercepat replikasi dan menjaga konsistensi definisi KPI lintas mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 16D: standardisasi replikasi lintas lini produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16C ke 16E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 16D yaitu membangun ulang desain dashboard dan nama tag berbeda untuk setiap mesin baru.</p>
  </details>
  <details>
  <summary><h3>E. Mengelola ekspektasi waktu dan biaya operasional jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16E menguraikan menghindari mentalitas 'pasang lalu lupakan' yang membuat sistem mati dalam 1 tahun (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 16E: menganggarkan perawatan sensor, kalibrasi CT meter, serta pembaruan software ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari mentalitas 'pasang lalu lupakan' yang membuat sistem mati dalam 1 tahun</li>
    <li>Tetapkan penanggung jawab harian sistem di internal pabrik (bukan vendor terus-menerus)</li>
    <li>Masukkan inspeksi sensor hitung dan power meter ke jadwal PM tahunan (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya pemeliharaan tahunan, jadwal kalibrasi, dan pemilik sistem lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan penanggung jawab harian sistem di internal pabrik (bukan vendor terus-menerus). 2. Masukkan inspeksi sensor hitung dan power meter ke jadwal PM tahunan. 3. Tinjau ulang relevansi alasan downtime setiap 6 bulan. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menunjuk satu teknisi listrik sebagai pemilik lokal menjaga konektivitas dan akurasi data tetap di atas 98% bertahun-tahun sesudah vendor selesai. Latihan: mengapa sistem monitoring yang tidak punya pemilik lokal sering berhenti terpakai? Jawab: tidak ada yang menangani sensor kotor, perubahan tag, atau kabel putus kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 16E tidak melampaui keberlanjutan operasional proyek integrasi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 16E berupa tidak mengalokasikan penanggung jawab internal setelah proyek diserahkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pelaporan, Visualisasi Perbandingan, dan Tata Kelola KPI</h2></summary>
<p><strong>Catatan:</strong> Membahas cara menyajikan perbandingan tren mingguan/bulanan yang jujur serta menjaga konsistensi definisi KPI lintas departemen.</p>

  <details>
  <summary><h3>A. Menyusun tata kelola definisi KPI tunggal (KPI Dictionary)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17A menguraikan mencegah perbedaan versi laporan antara bagian Produksi, Pemeliharaan, dan Keuangan (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mengunci satu rumus resmi untuk OEE, A, P, Q, MTBF, MTTR, dan kWh/unit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencegah perbedaan versi laporan antara bagian Produksi, Pemeliharaan, dan Keuangan</li>
    <li>Tulis definisi resmi setiap KPI dalam satu tabel rujukan disetujui semua kepala bagian</li>
    <li>Cantumkan batas mana saja yang masuk 'Planned' vs 'Unplanned' (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>KPI Dictionary (nama, rumus, satuan, sumber data, pemilik, frekuensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis definisi resmi setiap KPI dalam satu tabel rujukan disetujui semua kepala bagian. 2. Cantumkan batas mana saja yang masuk 'Planned' vs 'Unplanned'. 3. Revisi dokumen hanya melalui persetujuan bersama dengan tanggal berlaku jelas. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu KPI Dictionary menghentikan perdebatan bulanan ketika laporan Produksi menampilkan OEE 76% sementara laporan Teknik menampilkan 69% akibat beda pembagi waktu istirahat. Latihan: mengapa setiap KPI wajib memiliki pemilik data jelas? Jawab: agar jelas siapa yang bertanggung jawab menjaga kualitas dan validasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 17A terbatas pada tata kelola definisi KPI mengacu ISO 22400-2:2014.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 16 menuju 17B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 17A adalah membiarkan setiap departemen membuat rumus OEE versinya sendiri di spreadsheet terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Visualisasi tren garis 12 minggu dibandingkan target</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17B menguraikan penggunaan rata-rata bergerak (moving average) untuk menyaring variasi harian (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 17B: menampilkan arah kemajuan jangka menengah alih-alih bereaksi berlebihan pada 1 shift buruk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan rata-rata bergerak (moving average) untuk menyaring variasi harian</li>
    <li>Plot nilai OEE atau kWh/unit rata-rata tiap minggu selama 12 minggu terakhir</li>
    <li>Tambahkan garis tipis target yang realistis (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Run chart mingguan, garis target, dan moving average 4 minggu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot nilai OEE atau kWh/unit rata-rata tiap minggu selama 12 minggu terakhir. 2. Tambahkan garis tipis target yang realistis. 3. Tandai di grafik kapan perbaikan mekanis tertentu dilakukan untuk melihat dampaknya. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menandai titik 'Minggu 6: Ganti Rol Infeed' di atas grafik tren membuktikan secara visual lonjakan OEE yang bertahan hingga Minggu 12. Latihan: kegunaan memberi anotasi perubahan teknis pada grafik tren KPI? Jawab: menghubungkan sebab (tindakan perbaikan) dan akibat (perubahan kinerja) secara jelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 17B berhenti pada penyajian tren kinerja menengah sisi mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 17A ke 17C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 17B: mengambil keputusan strategis besar hanya dari satu shift yang kebetulan berkinerja ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Pembandingan sehat antar-shift (cross-shift benchmarking)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17C menguraikan fokus pada pembelajaran proses (setup lebih cepat, cek awal rapi), bukan saling menyalahkan (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17C, pembaca dapat menggunakan perbedaan angka antar-shift untuk berbagi praktik kerja terbaik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus pada pembelajaran proses (setup lebih cepat, cek awal rapi), bukan saling menyalahkan</li>
    <li>Pastikan perbandingan antar-shift dilakukan pada produk (SKU) yang sama</li>
    <li>Cari shift dengan waktu setup tersingkat atau reject terendah (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan A/P/Q dan EnPI per shift pada SKU setara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan perbandingan antar-shift dilakukan pada produk (SKU) yang sama. 2. Cari shift dengan waktu setup tersingkat atau reject terendah. 3. Amati dan dokumentasikan cara kerja mereka sebagai standar bersama. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbandingan menunjukkan Shift C selalu 8 menit lebih cepat saat ganti ukuran botol karena menyiapkan kunci dan rol sebelum mesin berhenti; praktik ini lalu dibakukan ke Shift A dan B. Latihan: syarat adil saat membandingkan efisiensi energi antar-shift? Jawab: jenis produk (SKU) dan beban jadwalnya harus setara.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 17C khusus membedah benchmarking operasional internal antar-shift.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 17B ke 17D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 17C berupa mengadu kinerja shift yang memproduksi SKU sulit melawan shift yang memproduksi SKU paling mudah.</p>
  </details>
  <details>
  <summary><h3>D. Indikator keandalan sederhana: MTBF dan MTTR di sisi mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17D menguraikan perbedaan masalah 'sering berhenti pendek' vs 'jarang berhenti tetapi lama' (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 17D adalah melengkapi angka Availability dengan ukuran seberapa sering rusak dan seberapa cepat pulih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan masalah 'sering berhenti pendek' vs 'jarang berhenti tetapi lama'</li>
    <li>Ambil data jumlah kejadian breakdown tak terencana (N) dan total durasi perbaikan (T_rep) dari log downtime</li>
    <li>Hitung MTBF = APT / N dan MTTR = T_rep / N (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MTBF = total waktu jalan / jumlah kerusakan; MTTR = total waktu perbaikan / jumlah kerusakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil data jumlah kejadian breakdown tak terencana (N) dan total durasi perbaikan (T_rep) dari log downtime. 2. Hitung MTBF = APT / N dan MTTR = T_rep / N. 3. Gunakan MTBF tinggi untuk menilai keandalan dan MTTR rendah untuk kecepatan servis. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin dengan APT 380 menit mengalami 4 kali breakdown berdurasi total 40 menit → MTBF = 95 menit dan MTTR = 10 menit. Latihan: jika jumlah kerusakan turun dari 4 menjadi 2 kali (durasi total sama 40 menit), berapa MTBF dan MTTR barunya? Jawab: MTBF = 190 menit, MTTR = 20 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 17D: perhitungan indikator keandalan dasar tingkat mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 17C ke 17E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 17D yaitu mencampur waktu tunggu bahan baku ke dalam hitungan MTTR tim pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari manipulasi angka KPI (Goodhart's Law) di lantai produksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17E menguraikan memahami risiko ketika satu angka dijadikan satu-satunya ukuran bonus atau sanksi (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 17E: merancang keseimbangan metrik (Output + Kualitas + Energi + Keselamatan) agar tidak disalahgunakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memahami risiko ketika satu angka dijadikan satu-satunya ukuran bonus atau sanksi</li>
    <li>Jangan pernah menilai kinerja hanya dari satu angka OEE mentah</li>
    <li>Pasangkan target kecepatan dengan mutu (Q), efisiensi energi (kWh/unit), dan keselamatan (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Balanced metrics, budaya pelaporan jujur, dan tinjauan lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan pernah menilai kinerja hanya dari satu angka OEE mentah. 2. Pasangkan target kecepatan dengan mutu (Q), efisiensi energi (kWh/unit), dan keselamatan. 3. Kunjungi lantai produksi secara berkala untuk memverifikasi konteks angka. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tim hanya dikejar target output cepat, operator cenderung menaikkan reject atau mem-bypass sensor; menyeimbangkannya dengan Quality dan keselamatan menjaga perilaku kerja sehat. Latihan: apa risiko menerapkan target OEE kaku sebagai sanksi langsung bagi operator? Jawab: memicu pencatatan downtime atau reject yang tidak jujur.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 17E tidak melampaui tata kelola etis dan realistis penggunaan KPI produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 17E berupa memberi penghargaan hanya dari angka tertinggi tanpa memverifikasi keaslian data.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir: Checklist Integrasi Mesin–MES, OEE, dan Energi</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh Buku 55 dalam satu daftar periksa kesiapan komisioning dan penegasan batas cakupan terhadap seluruh seri Otomasi dan Rekayasa.</p>

  <details>
  <summary><h3>A. Checklist arsitektur dan akuisisi tag sisi mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18A menguraikan audit akhir sebelum mesin masuk operasi pelaporan penuh (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memverifikasi pemenuhan syarat koneksi baca-saja, penamaan tag, dan normalisasi satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit akhir sebelum mesin masuk operasi pelaporan penuh</li>
    <li>Pastikan koneksi PLC → data hub bersifat baca-saja dan memakai store-and-forward</li>
    <li>Verifikasi seluruh tag sudah dinormalisasi ke satuan SI dan punya bendera kualitas (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Read-only link, konvensi tag baku, NTP sinkron, dan satuan SI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan koneksi PLC → data hub bersifat baca-saja dan memakai store-and-forward. 2. Verifikasi seluruh tag sudah dinormalisasi ke satuan SI dan punya bendera kualitas. 3. Pastikan jam seluruh perangkat sinkron via NTP. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan cepat ini memastikan tidak ada lagi data `null`, lonjakan palsu, atau perbedaan zona waktu saat sistem dibuka ke manajemen. Latihan: komponen apa yang wajib ada agar data tetap aman ketika jaringan putus 1 jam? Jawab: buffer store-and-forward lokal pada data hub.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 18A terbatas pada checklist kesiapan teknis lapisan akuisisi data.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 17 menuju 18B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 18A adalah mengabaikan sinkronisasi jam NTP karena menganggap selisih 5 menit tidak berpengaruh.</p>
  </details>
  <details>
  <summary><h3>B. Checklist keakuratan OEE, downtime, dan kualitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18B menguraikan persetujuan silang antara bagian Produksi, Teknik, dan Mutu (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 18B: memastikan rumus OEE, kode alasan henti, dan hitungan fisik telah divalidasi penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persetujuan silang antara bagian Produksi, Teknik, dan Mutu</li>
    <li>Rekonsiliasi output sistem terhadap penerimaan gudang selama minimal 2 minggu</li>
    <li>Pastikan pohon alasan berhenti mudah dipakai dan menghasilkan 'Unclassified' <5% (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi hitung ≤2%, klasifikasi downtime ≥95%, dan PRI per SKU terkunci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekonsiliasi output sistem terhadap penerimaan gudang selama minimal 2 minggu. 2. Pastikan pohon alasan berhenti mudah dipakai dan menghasilkan 'Unclassified' <5%. 3. Kunci nilai siklus ideal PRI untuk setiap SKU dalam tabel resmi. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penandatanganan bersama (mengacu standar ISO 22400-2, 2014) memastikan seluruh kepala bagian menyepakati kebenaran definisi angka sebelum dipakai pada rapat tinjauan pabrik. Latihan: batas toleransi selisih yang wajar antara penghitung PLC dan laporan gudang? Jawab: umumnya ≤1–2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 18B berhenti pada checklist validasi KPI OEE sesuai ISO 22400-2:2014.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 18A ke 18C.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 18B: menjalankan rapat manajemen memakai angka yang belum pernah direkonsiliasi fisik.</p>
  </details>
  <details>
  <summary><h3>C. Checklist monitoring energi dan keamanan IT/OT</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18C menguraikan pemeriksaan gabungan kesiapan efisiensi energi dan perlindungan batas mesin (rujukan ISO 50001:2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18C, pembaca dapat memastikan sub-meter listrik, rasio CT, segmentasi VLAN, dan backup offline terpasang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan gabungan kesiapan efisiensi energi dan perlindungan batas mesin</li>
    <li>Verifikasi arah panah dan rasio CT meter terhadap beban referensi</li>
    <li>Pastikan indikator kWh/unit dan peringatan daya Idle di luar jam shift aktif (ISO 50001:2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio CT terverifikasi, EnPI kWh/unit, VLAN/DMZ aktif, dan backup offline.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi arah panah dan rasio CT meter terhadap beban referensi. 2. Pastikan indikator kWh/unit dan peringatan daya Idle di luar jam shift aktif. 3. Pastikan akses integrasi hanya read-only melalui DMZ dan backup konfigurasi tersimpan offline. (ISO 50001:2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu putaran checklist gabungan menutup dua risiko besar sekaligus: kesalahan hitung tagihan energi dan celah akses jaringan terbuka ke PLC. Latihan: mengapa hak akses akun integrasi laporan wajib dibatasi read-only? Jawab: mencegah gangguan operasi atau penulisan nilai berbahaya dari jaringan atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 18C khusus membedah checklist akhir energi dan keamanan batas IT/OT.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 18B ke 18D.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 18C berupa menganggap konfigurasi awal vendor sudah pasti aman tanpa mengganti kata sandi bawaan.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan paling umum dalam proyek integrasi mesin–MES</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18D menguraikan anti-pola: mulai dari software mahal, tanpa baseline, terlalu banyak tag/alasan, abaikan operator, tanpa pemilik lokal (rujukan ISO, 2014 (ISO 22400-2:2014)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 18D adalah merangkum 5 kegagalan paling sering agar dapat dicegah pada proyek pabrik berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anti-pola: mulai dari software mahal, tanpa baseline, terlalu banyak tag/alasan, abaikan operator, tanpa pemilik lokal</li>
    <li>Tinjau rencana proyek terhadap 5 anti-pola utama sebelum pembelian perangkat keras</li>
    <li>Mulai dari 1 mesin pilot dan fokus pada kualitas data serta aksi perbaikan mekanis (ISO, 2014 (ISO 22400-2:2014))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima anti-pola integrasi dan langkah pencegahannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau rencana proyek terhadap 5 anti-pola utama sebelum pembelian perangkat keras. 2. Mulai dari 1 mesin pilot dan fokus pada kualitas data serta aksi perbaikan mekanis. 3. Libatkan operator dan pengawas sejak minggu pertama. (ISO, 2014 (ISO 22400-2:2014)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik yang memulai dari 1 mesin pilot berbiaya rendah dan rapat harian 5 menit sering meraih hasil lebih cepat daripada proyek besar tanpa pendampingan lapangan. Latihan: sebutkan dua anti-pola terbesar saat membangun dashboard OEE! Jawab: terlalu banyak grafik/kode alasan yang membingungkan dan tidak adanya tindak lanjut rapat harian.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 18D: pembelajaran strategis penutup proyek integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 18C ke 18E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 18D yaitu membeli perangkat lunak analitik mahal untuk menutupi sensor yang tidak akurat.</p>
  </details>
  <details>
  <summary><h3>E. Penegasan batas akhir Buku 55 dan peta menuju topik lanjutan seri</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18E menguraikan penyerahan arsitektur pabrik (Buku 13), protokol IIoT/Digital Twin (Buku 24), dan audit energi pabrik (Manajemen Energi) (rujukan IEC 62264:2016 (ISA-95)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 18E: menutup Buku 55 dengan menyambungkan pembaca ke buku tetangga sesuai kebutuhan lanjutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyerahan arsitektur pabrik (Buku 13), protokol IIoT/Digital Twin (Buku 24), dan audit energi pabrik (Manajemen Energi)</li>
    <li>Jika butuh pendalaman hierarki otomasi pabrik dan ISA-95 lengkap, rujuk Buku 13</li>
    <li>Jika butuh protokol MQTT/OPC UA lanjutan dan digital twin, rujuk Buku 24 (IEC 62264:2016 (ISA-95))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tautan ke Buku 13 (ISA-95), Buku 24 (IIoT & Digital Twin), dan Buku 56.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika butuh pendalaman hierarki otomasi pabrik dan ISA-95 lengkap, rujuk Buku 13. 2. Jika butuh protokol MQTT/OPC UA lanjutan dan digital twin, rujuk Buku 24. 3. Jika butuh audit utilitas seluruh pabrik (boiler, kompresor, HVAC), rujuk rumpun Manajemen Energi dan Utilitas Pabrik. (IEC 62264:2016 (ISA-95)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan selesainya integrasi data OEE, downtime, dan energi di Buku 55, pembaca siap melanjutkan ke topik keandalan, pemeliharaan prediktif, atau integrasi mesin cerdas berikutnya (Buku 56). Latihan: rumpun mana yang membahas audit energi dan manajemen utilitas seluruh pabrik secara penuh? Jawab: rumpun Manajemen Energi dan Utilitas Pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 18E tidak melampaui penutup sintesis Buku 55 dan pengarah ke rumpun/buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh Buku 55.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 18E berupa memperluas cakupan buku mesin terhubung menjadi panduan implementasi ERP korporat penuh.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>ISO. (2014). <em>ISO 22400-2:2014 — Automation systems and integration: Key performance indicators (KPIs) for manufacturing operations management — Part 2: Definitions and descriptions</em>. International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/54497/10e33d2a34c144558b5e3024ee5e1cb0/ISO-22400-2-2014.pdf">https://cdn.standards.iteh.ai/samples/54497/10e33d2a34c144558b5e3024ee5e1cb0/ISO-22400-2-2014.pdf</a></li>
  <li>ISO. (2018). <em>ISO 50001:2018 — Energy management systems: Requirements with guidance for use</em>. International Organization for Standardization. <a href="https://policy.iso.org/home/examples-by-sector/environmental-management/MAIN%20highlight%20related/standards/standard-reference-2@/69426.html">https://policy.iso.org/home/examples-by-sector/environmental-management/MAIN%20highlight%20related/standards/standard-reference-2@/69426.html</a></li>
  <li>IEC / ISA. (2016). <em>IEC 62264 (ANSI/ISA-95) — Enterprise-control system integration</em> (Part 1–6). International Electrotechnical Commission &amp; International Society of Automation. <a href="https://webstore.iec.ch/en/publication/25465">https://webstore.iec.ch/en/publication/25465</a></li>
</ul>

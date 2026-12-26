<h1>Perencanaan dan Penjadwalan: Dari Antrian ke Terlaksana</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 05. Rekayasa Terapan dan Keandalan<br>
<strong>Rumpun:</strong> Manajemen Perawatan dan RCM<br>
<strong>Buku:</strong> 26</p>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Perencanaan dan penjadwalan perawatan: job plan (langkah, waktu, alat, K3, suku cadang); kitting; weekly look-ahead; penugasan tim; backlog management; koordinasi maintenance, operasi, dan produksi; shutdown mingguan/bulanan; pengelolaan backlog dan eksekusi jadwal (KPI jadwal dan pelaporannya ada di Buku 25 Rekayasa Terapan dan Keandalan). <strong>TIDAK</strong> membahas shutdown dan turnaround plant besar (milik Buku 28 Rekayasa Terapan dan Keandalan), tidak membahas manajemen proyek kapital (milik Buku 50 Rekayasa Terapan dan Keandalan), dan tidak membahas permit to work K3 detail (milik rumpun K3 dan Ergonomi Industri di cabang ini).</p>

<p><strong>Rujukan Utama:</strong><br>
1. Palmer, R. D. (Doc). (2019). <em>Maintenance Planning and Scheduling Handbook</em> (ed. ke-4). McGraw-Hill Education. ISBN 978-1-260-13528-2.<br>
2. Gulati, R. (2020). <em>Maintenance and Reliability Best Practices</em> (ed. ke-3). Industrial Press. ISBN 978-0-8311-3647-5.</p>
<details>
<summary><h2>Bab 1: Fondasi Planning dan Scheduling Perawatan</h2></summary>
<p><strong>Catatan:</strong> Pemisahan peran perencanaan dan penjadwalan untuk menaikkan Wrench Time.</p>
  <details>
  <summary><h3>A. Wrench Time dan Efisiensi Teknisi</h3></summary>
  <p><strong>Catatan:</strong> Porsi waktu aktif kerja langsung teknisi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dampak kenaikan Wrench Time pada kapasitas kru.</p>
  <h4>Poin bahasan</h4><p>Wrench Time reaktif 25-35% vs terencana 55%; sumber waktu terbuang.</p>
  <h4>Definisi &amp; notasi</h4><p>WT = (jam aktif / total jam shift) x 100%; N_eff = N_kru x WT.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur waktu tunggu alat dan izin. (2) Alihkan persiapan ke planner. (3) Bandingkan kapasitas efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim 20 teknisi WT 35% setara 7 teknisi; di WT 55% setara 11 teknisi (+57%). Latihan: kapasitas efektif 10 teknisi WT 50% (kunci: 5 teknisi penuh).</p>
  <h4>Batas Cakupan</h4><p>KPI pelaporan jadwal penuh di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Membuka Buku 26. Sumber: Palmer (2019), Bab 1.</p>
  </details>
  <details>
  <summary><h3>B. Enam Prinsip Planning Doc Palmer</h3></summary>
  <p><strong>Catatan:</strong> Planner terpisah dari kru, fokus depan, file riwayat, estimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemisahan tugas planner dan supervisor.</p>
  <h4>Poin bahasan</h4><p>Departemen terpisah; fokus masa depan; file aset; estimasi pengalaman; data objektif; ukur kinerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tipikal planner : teknisi = 1 : 20 sampai 1 : 30.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bentuk peran planner di luar darurat. (2) Fokus 1-2 minggu ke depan. (3) Pakai file aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 25 teknisi mekanik dibutuhkan 1 planner penuh waktu. Latihan: jumlah planner untuk 60 teknisi (kunci: 2-3 planner).</p>
  <h4>Batas Cakupan</h4><p>Organisasi perusahaan di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Fondasi Bab 2-12. Sumber: Palmer (2019), Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Enam Prinsip Scheduling Doc Palmer</h3></summary>
  <p><strong>Catatan:</strong> Menjadwalkan 100% jam tersedia dari pekerjaan siap eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah jadwal gagal akibat memaksakan WO belum siap.</p>
  <h4>Poin bahasan</h4><p>Jadwal dari job plan siap; alokasi 100%; prioritas tegas; mingguan lalu harian.</p>
  <h4>Definisi &amp; notasi</h4><p>J_tersedia = n_kru x jam_shift x hari - cuti/training.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jam tersedia aktual. (2) Pilih WO RTS. (3) Isi 100% jam tanpa overload.</p>
  <h4>Contoh &amp; latihan</h4><p>Kru 8 teknisi x 5 hari x 7 jam = 280 MH tersedia. Latihan: J_tersedia 6 teknisi x 5 hari x 8 jam dikurangi 16 jam (kunci: 224 MH).</p>
  <h4>Batas Cakupan</h4><p>KPI jadwal ada di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Dasar penjadwalan Bab 6-8. Sumber: Palmer (2019), Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Siklus Hidup Work Order CMMS</h3></summary>
  <p><strong>Catatan:</strong> REQ -> PLAN -> WAIT-MAT -> RTS -> SCH -> COMP -> CLOSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan permintaan kerja agar tak tercecer.</p>
  <h4>Poin bahasan</h4><p>Status baku CMMS; penyaringan duplikat; gerbang RTS.</p>
  <h4>Definisi &amp; notasi</h4><p>Lead time WO = t_eksekusi - t_permintaan (hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Saring duplikat. (2) Rencanakan alat/part. (3) Ubah ke RTS jika lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 85 WO direncanakan, 68 siap material memberi RTS 80%. Latihan: persen menunggu material (kunci: 20%).</p>
  <h4>Batas Cakupan</h4><p>Implementasi IT CMMS di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Peta alur kerja Bab 2-10. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Memisahkan Reaktif dari Terencana</h3></summary>
  <p><strong>Catatan:</strong> Menjaga planner tidak menjadi pemadam kebakaran harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi jadwal mingguan dari gangguan mendadak.</p>
  <h4>Poin bahasan</h4><p>Jalur darurat (kru siaga kecil) vs jalur terencana mingguan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_plan = (jam_terencana / total_jam) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan kriteria darurat sejati. (2) Tugaskan kru kecil siaga. (3) Lindungi sisa kru.</p>
  <h4>Contoh &amp; latihan</h4><p>1 dari 10 teknisi siaga menjaga 90% kapasitas fokus pada jadwal. Latihan: persen terjaga jika 2 teknisi siaga (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tanggap darurat K3 di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Menjamin Bab 7 sukses. Sumber: Palmer (2019), Bab 4.</p>
  </details>
  <details>
  <summary><h3>F. Batas ke Buku 25, 28, dan 50</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan planning rutin, KPI, TA besar, dan proyek kapital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih buku rujukan tepat sesuai skala kerja.</p>
  <h4>Poin bahasan</h4><p>Buku 26: rutin & outage <=48 jam; Buku 25: KPI; Buku 28: TA besar; Buku 50: kapital.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang praktis: outage pendek <=48 jam vs TA multi-minggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nilai durasi dan kontraktor. (2) Rutin di Buku 26. (3) Multi-minggu di Buku 28.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembersihan HE 16 jam masuk Buku 26; TA 21 hari masuk Buku 28. Latihan: buku pembahas KPI jadwal (kunci: Buku 25).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Kerapian cabang Rekayasa Terapan. Sumber: Palmer (2019), Bab 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menyusun Job Plan Siap Eksekusi</h2></summary>
<p><strong>Catatan:</strong> Paket kerja lengkap: lingkup, langkah, durasi, alat, part, dan K3.</p>
  <details>
  <summary><h3>A. Anatomi Enam Elemen Job Plan</h3></summary>
  <p><strong>Catatan:</strong> Elemen wajib agar teknisi bekerja tanpa bertanya ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis job plan ringkas dan akurat.</p>
  <h4>Poin bahasan</h4><p>Lingkup, keahlian/kru, durasi MH, alat, part, catatan K3.</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis apa dan target tanpa mengajari dasar mekanik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Survei lapangan. (2) Catat bahaya K3. (3) Lengkapi 6 elemen di CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Ganti seal pompa: 1 mekanik, 4 MH, 1 set seal, kunci 19-24 mm, LOTO katup. Latihan: 3 elemen wajib selain langkah (kunci: alat, part, K3/durasi).</p>
  <h4>Batas Cakupan</h4><p>Permit to work detail di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Inti kerja planner. Sumber: Palmer (2019), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Field Scoping (Survei Lapangan)</h3></summary>
  <p><strong>Catatan:</strong> Melihat langsung aset sebelum menetapkan alat dan durasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kejutan akses sempit atau baut berkarat.</p>
  <h4>Poin bahasan</h4><p>Foto aset, jarak angkat, katup isolasi, kebutuhan perancah.</p>
  <h4>Definisi &amp; notasi</h4><p>Target 100% WO korektif non-rutin disurvei sebelum RTS.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bawa lembar cek ke aset. (2) Ukur baut/pipa. (3) Tentukan alat angkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Survei 10 menit mendeteksi pompa di tinggi 4 m sehingga perancah disiapkan lebih awal. Latihan: risiko merencanakan dari meja saja (kunci: kurang alat/akses memicu tunda).</p>
  <h4>Batas Cakupan</h4><p>Foto bukti gagal di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Pangkas waktu tunggu. Sumber: Palmer (2019), Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Jam Kerja (Man-Hours)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung durasi wajar dari riwayat dan ukuran kru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan durasi kalender dari jam-orang.</p>
  <h4>Poin bahasan</h4><p>Langkah kerja utama, kondisi normal, perbandingan riwayat.</p>
  <h4>Definisi &amp; notasi</h4><p>MH = n_teknisi x durasi_jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pecah tugas jadi 3-5 langkah. (2) Estimasi tiap langkah. (3) Cocokkan riwayat aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua mekanik x 3,5 jam = 7,0 MH (kalender 3,5 jam). Latihan: MH untuk 3 teknisi x 4 jam (kunci: 12 MH).</p>
  <h4>Batas Cakupan</h4><p>Kurva-S kapital di Buku 50.</p>
  <h4>Keterkaitan</h4><p>Dasar beban jadwal Bab 7. Sumber: Palmer (2019), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Alat Khusus dan Kapasitas Angkat</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kunci torsi, puller, dan chain block sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari bolak-balik gudang alat saat bongkar.</p>
  <h4>Poin bahasan</h4><p>Alat standar vs khusus terkalibrasi dan alat angkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas angkat >= 1,25 x beban komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek berat komponen. (2) Hitung 1,25 x berat. (3) Reservasi alat sebelum hari H.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 320 kg butuh chain block min 400 kg (pilih 500 kg). Latihan: kapasitas min beban 800 kg (kunci: 1.000 kg).</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi crane di K3 Industri.</p>
  <h4>Keterkaitan</h4><p>Menaikkan Wrench Time. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Pustaka Standard Job Plan (SJP)</h3></summary>
  <p><strong>Catatan:</strong> Daur ulang template untuk tugas rutin berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memangkas waktu kerja planner secara drastis.</p>
  <h4>Poin bahasan</h4><p>Template SJP per jenis aset (pompa, motor, katup).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio reuse = (WO pakai SJP / total WO) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih 20 tugas tersering. (2) Perbarui dari umpan balik. (3) Simpan di kode aset.</p>
  <h4>Contoh &amp; latihan</h4><p>40 dari 50 WO pakai SJP = rasio reuse 80%. Latihan: hemat waktu 20 WO jika turun 45 ke 10 menit (kunci: 700 menit / 11,7 jam).</p>
  <h4>Batas Cakupan</h4><p>Strategi RCM di buku awal rumpun.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2. Sumber: Palmer (2019), Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Suku Cadang dan Kitting</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan seluruh material dalam satu kotak siap ambil.</p>
  <details>
  <summary><h3>A. Reservasi Material vs Pembelian</h3></summary>
  <p><strong>Catatan:</strong> Mengunci stok gudang untuk WO tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah stok hilang diambil kru lain.</p>
  <h4>Poin bahasan</h4><p>Stok on-hand, terreservasi, dan stok bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Stok bebas = on-hand - terreservasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kode part CMMS. (2) Reservasi WO. (3) Terbitkan PR bila kurang.</p>
  <h4>Contoh &amp; latihan</h4><p>On-hand 6, terreservasi 5 -> bebas 1 unit. Latihan: kurangnya jika WO baru butuh 3 unit (kunci: kurang 2 unit).</p>
  <h4>Batas Cakupan</h4><p>Optimasi EOQ di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Syarat wajib RTS. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Kitting dan Staging Area</h3></summary>
  <p><strong>Catatan:</strong> Mengemas suku cadang WO di wadah berlabel rak tunggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus antre teknisi di loket gudang pagi hari.</p>
  <h4>Poin bahasan</h4><p>Kit = 1 wadah 1 WO; Staging = rak zona tunggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Target kesiapan kit >= 95% minimal H-2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cetak pick-list WO RTS. (2) Kumpulkan item di kotak. (3) Verifikasi fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>19 dari 20 WO siap H-2 memberi kesiapan 95%. Latihan: persen jika 4 WO kurang gasket (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tata letak gudang di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Pendongkrak WT tercepat. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Kekurangan Part Menit Akhir</h3></summary>
  <p><strong>Catatan:</strong> Langkah cepat saat item kit cacat atau kurang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan dampak gagal kit pada jadwal.</p>
  <h4>Poin bahasan</h4><p>Substitusi, beli kilat, atau tukar WO fill-in.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat selisih stok untuk audit gudang.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek part setara. (2) Alihkan ke WO fill-in. (3) Kembalikan WO asal ke WAIT-MAT.</p>
  <h4>Contoh &amp; latihan</h4><p>Menukar WO pompa ke WO fill-in 4 jam menyelamatkan jam kru. Latihan: fungsi WO fill-in (kunci: isi celah jadwal tertunda).</p>
  <h4>Batas Cakupan</h4><p>Biaya ekspres di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Ketangguhan jadwal. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Pengembalian Part Sisa Pasca-Eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan part baru tak terpakai <= 24 jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah selisih buku stok CMMS.</p>
  <h4>Poin bahasan</h4><p>Pisahkan part bekas rusak vs baru sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi stok = (cocok fisik / total dicek) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kembalikan sisa berlabel WO. (2) Perbarui jumlah aktual CMMS. (3) Arsipkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengembalikan 2 gasket mencegah status habis palsu minggu depan. Latihan: risiko lupa retur sisa (kunci: selisih stok dan beli ganda).</p>
  <h4>Batas Cakupan</h4><p>Retur vendor di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus material. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Audit Kesiapan Kit Sebelum Jadwal Beku</h3></summary>
  <p><strong>Catatan:</strong> Cek 15 menit memastikan seluruh item lengkap dan layak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah gagal eksekusi karena 1 O-ring hilang.</p>
  <h4>Poin bahasan</h4><p>Nomor part, jumlah, kemasan kering, masa simpan karet.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda hijau READY pada kotak staging lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cocokkan label dengan WO. (2) Cek jumlah fisik. (3) Beri tanda READY.</p>
  <h4>Contoh &amp; latihan</h4><p>Kurang 1 O-ring Rp 10 rb bisa membuang 3 jam dua teknisi. Latihan: pelaksana utama staging (kunci: petugas gudang + planner).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat backlog Bab 4. Sumber: Palmer (2019), Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengelolaan Backlog Perawatan</h2></summary>
<p><strong>Catatan:</strong> Mengendalikan antrian pekerjaan siap eksekusi.</p>
  <details>
  <summary><h3>A. Backlog Sehat (Crew-Weeks)</h3></summary>
  <p><strong>Catatan:</strong> Ukuran antrian siap kerja dalam minggu kru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kecukupan kapasitas tenaga kerja.</p>
  <h4>Poin bahasan</h4><p>Rentang sehat tipikal 2-4 minggu kerja kru.</p>
  <h4>Definisi &amp; notasi</h4><p>Backlog (mgg) = total MH RTS / kapasitas mingguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan MH WO RTS. (2) Bagi kapasitas mingguan. (3) Amati tren bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>840 MH RTS / 280 MH per minggu = 3,0 minggu (sehat). Latihan: hitung bila RTS 1.680 MH (kunci: 6,0 mgg).</p>
  <h4>Batas Cakupan</h4><p>Rekrutmen di HRD.</p>
  <h4>Keterkaitan</h4><p>Indikator kesehatan planning. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Backlog Total vs Ready Backlog</h3></summary>
  <p><strong>Catatan:</strong> Hanya WO RTS yang boleh masuk jadwal mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan antrian mentah dari antrian siap.</p>
  <h4>Poin bahasan</h4><p>Total = PLAN+WAIT-MAT+RTS; Ready = RTS saja.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio siap = (MH RTS / MH Total) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kelompokkan WO per status. (2) Laporkan terpisah. (3) Pangkas WAIT-MAT.</p>
  <h4>Contoh &amp; latihan</h4><p>Total 1.200 MH, RTS 720 MH -> rasio siap 60%. Latihan: basis penyusunan jadwal (kunci: Ready Backlog/RTS).</p>
  <h4>Batas Cakupan</h4><p>KPI pelaporan di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Kredibilitas jadwal. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Backlog Scrubbing</h3></summary>
  <p><strong>Catatan:</strong> Menyingkirkan WO ganda atau aset pensiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga daftar antrian akurat.</p>
  <h4>Poin bahasan</h4><p>WO umur >90-180 hari wajib ditinjau ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat bersih = (batal/tutup / ditinjau) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ekspor WO tua. (2) Tinjau bersama operasi. (3) Tutup duplikat.</p>
  <h4>Contoh &amp; latihan</h4><p>24 dari 80 WO tua ditutup karena ganda (30%). Latihan: frekuensi wajar scrubbing (kunci: bulanan/kuartalan).</p>
  <h4>Batas Cakupan</h4><p>Audit IT penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mencegah antrian semu. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas Backlog Berbasis Risiko</h3></summary>
  <p><strong>Catatan:</strong> Urutan kerja adil menurut kekritisan aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari prioritas subjektif.</p>
  <h4>Poin bahasan</h4><p>Prioritas = Kekritisan Aset x Urgensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala: P1 Darurat, P2 Tinggi, P3 Normal, P4 Fill-in.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kekritisan aset. (2) Nilai urgensi. (3) Urutkan daftar RTS.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa bottleneck skor 20 masuk P2; pompa standby skor 6 masuk P3. Latihan: pemberi izin naik prioritas darurat (kunci: manajer produksi/perawatan).</p>
  <h4>Batas Cakupan</h4><p>Risiko rupiah di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Objektivitas antrian. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Mengatasi Backlog Kelebihan Beban</h3></summary>
  <p><strong>Catatan:</strong> Opsi saat RTS melampaui 6 minggu kerja kru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih lembur, kontraktor, atau eliminasi.</p>
  <h4>Poin bahasan</h4><p>Lembur terbatas, kontrak non-inti, tunda kosmetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan biaya/jam lembur vs kontraktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan prioritas rendah. (2) Kontrakkan puncak beban. (3) Cek kapasitas bila >3 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembur 70 MH/mgg selama 4 minggu memangkas 280 MH kelebihan. Latihan: batas bawah backlog sehat (kunci: 2 minggu).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4.</p>
  <h4>Keterkaitan</h4><p>Jembatan look-ahead Bab 5. Sumber: Palmer (2019), Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Weekly Look-Ahead dan Koordinasi</h2></summary>
<p><strong>Catatan:</strong> Menyelaraskan perawatan dengan rencana produksi 1-2 minggu ke depan.</p>
  <details>
  <summary><h3>A. Rolling 2-Week Look-Ahead</h3></summary>
  <p><strong>Catatan:</strong> Melihat kebutuhan pembebasan mesin sebelum kunci jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi waktu cukup bagi operasi.</p>
  <h4>Poin bahasan</h4><p>W+1 (frozen) dan W+2 (tentatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Schedule freeze umumnya Kamis siang untuk W+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kirim draf Selasa. (2) Bahas konflik Rabu. (3) Bekukan Kamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembekuan Kamis memberi Jumat penuh untuk persiapan isolasi. Latihan: hari ideal schedule freeze W+1 (kunci: Kamis).</p>
  <h4>Batas Cakupan</h4><p>Perencanaan produksi di Teknik Industri.</p>
  <h4>Keterkaitan</h4><p>Hindari bentrok mendadak. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Rapat Penjadwalan Mingguan</h3></summary>
  <p><strong>Catatan:</strong> Rapat fokus 30-45 menit menyetujui jadwal W+1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Komitmen bersama perawatan, operasi, produksi.</p>
  <h4>Poin bahasan</h4><p>Draf siap dibaca sebelum masuk ruang rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi target <= 45 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kepatuhan lalu (5 mnt). (2) Cek kit (10 mnt). (3) Sepakati window (20 mnt). (4) Komitmen (5 mnt).</p>
  <h4>Contoh &amp; latihan</h4><p>Agenda ketat memangkas rapat 2 jam jadi 35 menit. Latihan: syarat WO masuk rapat (kunci: sudah direncanakan & RTS).</p>
  <h4>Batas Cakupan</h4><p>Pelaporan KPI rinci di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Jantung koordinasi pabrik. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Jendela Operasi (Production Windows)</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan WO ke changeover atau akhir pekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan gangguan target produksi.</p>
  <h4>Poin bahasan</h4><p>Window changeover, ganti shift, atau libur.</p>
  <h4>Definisi &amp; notasi</h4><p>t_window >= durasi_WO + t_isolasi + t_startup.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil jadwal changeover. (2) Cocokkan durasi total. (3) Tambah margin 15%.</p>
  <h4>Contoh &amp; latihan</h4><p>WO 5 j + isolasi 0,5 j + startup 0,5 j -> 6,0 j (6,9 j dengan 15%). Latihan: tanpa margin untuk 3+0,5+0,5 j (kunci: 4,0 jam).</p>
  <h4>Batas Cakupan</h4><p>TA besar ada di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Optimalisasi henti terencana. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Break-In Pascabeku</h3></summary>
  <p><strong>Catatan:</strong> Menyaring tambahan kerja yang mencoba masuk W+1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi jadwal mingguan dari runtuh.</p>
  <h4>Poin bahasan</h4><p>Hanya darurat K3, lingkungan, atau henti lini kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Otorisasi butuh izin manajer perawatan dan produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji kriteria darurat. (2) Geser WO bawah keluar jadwal. (3) Catat alasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tukar 1 WO 6 j dengan break-in 6 j menjaga beban tetap seimbang. Latihan: risiko break-in tanpa geser WO lain (kunci: overload dan gagal jadwal).</p>
  <h4>Batas Cakupan</h4><p>Persentase break-in di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Wibawa jadwal mingguan. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi Jadwal Final W+1</h3></summary>
  <p><strong>Catatan:</strong> Satu lembar jadwal mudah dibaca kru dan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Semua pihak tahu mesin, waktu, dan kru.</p>
  <h4>Poin bahasan</h4><p>Nomor WO, aset, hari/jam, durasi, kru, tanda kit.</p>
  <h4>Definisi &amp; notasi</h4><p>Tempel di ruang perawatan dan kontrol operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terbitkan status APPROVED. (2) Tandai butuh isolasi. (3) Cantumkan WO fill-in.</p>
  <h4>Contoh &amp; latihan</h4><p>Papan visual berwarna mencegah operator menyalakan mesin yang dirawat. Latihan: isi utama lembar jadwal (kunci: WO, aset, waktu/durasi, kru).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5.</p>
  <h4>Keterkaitan</h4><p>Transisi penugasan tim Bab 6. Sumber: Palmer (2019), Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penugasan Tim dan Jadwal Harian</h2></summary>
<p><strong>Catatan:</strong> Memecah jadwal mingguan jadi penugasan teknisi harian.</p>
  <details>
  <summary><h3>A. Tugas Supervisor Harian</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan jadwal ke kehadiran aktual hari itu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Satu shift penuh tugas siap untuk tiap teknisi.</p>
  <h4>Poin bahasan</h4><p>Planner: mingguan; Supervisor: nama teknisi harian.</p>
  <h4>Definisi &amp; notasi</h4><p>Target alokasi 100% jam tersedia hadir.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kehadiran pagi. (2) Pasangkan keahlian dan WO. (3) Bagikan paket + kit.</p>
  <h4>Contoh &amp; latihan</h4><p>8 teknisi x 7 jam = 56 MH dibagi penuh termasuk fill-in. Latihan: penentu nama teknisi per WO (kunci: supervisor eksekusi).</p>
  <h4>Batas Cakupan</h4><p>Penilaian SDM di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Pemisahan peran inti. Sumber: Palmer (2019), Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Multi-Disiplin</h3></summary>
  <p><strong>Catatan:</strong> Urutan serah terima mekanik, listrik, dan instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kru saling menunggu lama.</p>
  <h4>Poin bahasan</h4><p>Listrik isolasi -> Mekanik kerja -> Listrik uji -> Operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tunda start disiplin kedua sesuai estimasi pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai ketergantungan job plan. (2) Tetapkan jam handoff. (3) Pantau tengah shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Listrik 08.00-08.45, mekanik mulai 08.45 menghemat tunggu. Latihan: akibat mulai serentak 08.00 (kunci: mekanik menganggur).</p>
  <h4>Batas Cakupan</h4><p>Koordinasi TA besar di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Hemat waktu antar disiplin. Sumber: Palmer (2019), Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Briefing Pagi Lima Menit</h3></summary>
  <p><strong>Catatan:</strong> Memulai shift fokus, aman, dan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Komunikasi prioritas, K3, dan lokasi kit.</p>
  <h4>Poin bahasan</h4><p>Jadwal, bahaya LOTO, paket WO, tanya singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi <= 10 menit sebelum berangkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sorot 1 poin K3. (2) Konfirmasi izin operasi. (3) Ambil kit staging.</p>
  <h4>Contoh &amp; latihan</h4><p>Briefing singkat membuat teknisi berangkat 07.15 bukan 07.45. Latihan: konfirmasi utama selain K3 (kunci: izin operasi & kit).</p>
  <h4>Batas Cakupan</h4><p>Permit K3 di K3 Industri.</p>
  <h4>Keterkaitan</h4><p>Disiplin pembuka shift. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Mendadak Tengah Shift</h3></summary>
  <p><strong>Catatan:</strong> Keputusan cepat saat sakit atau temuan parah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga momentum kerja hari itu.</p>
  <h4>Poin bahasan</h4><p>Geser WO rendah; terbitkan WO baru untuk temuan berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat kendala waktu nyata di lembar eksekusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nilai urgensi temuan. (2) Eskalasi jika kritis. (3) Perbarui papan harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros aus tak terduga diterbitkan sebagai WO terencana baru. Latihan: manfaat WO baru untuk temuan (kunci: riwayat & plan tetap akurat).</p>
  <h4>Batas Cakupan</h4><p>Menjaga kerapian CMMS.</p>
  <h4>Keterkaitan</h4><p>Keluwesan harian. Sumber: Palmer (2019), Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Penutupan Shift dan Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Lima menit akhir shift catat jam aktual untuk planner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan akurasi estimasi SJP ke depan.</p>
  <h4>Poin bahasan</h4><p>Jam aktual, part terpakai, kendala, saran.</p>
  <h4>Definisi &amp; notasi</h4><p>Target >= 90% WO selesai berumpan balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis jam aktual. (2) Catat saran. (3) Masukkan kotak umpan balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan baut korosi +1 jam dipakai memperbarui SJP. Latihan: penerima utama umpan balik (kunci: planner).</p>
  <h4>Batas Cakupan</h4><p>Menutup siklus harian.</p>
  <h4>Keterkaitan</h4><p>Belajar berkelanjutan. Sumber: Palmer (2019), Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Koordinasi Maintenance, Operasi, dan Produksi</h2></summary>
<p><strong>Catatan:</strong> Menyelaraskan tiga fungsi agar serah terima mulus.</p>
  <details>
  <summary><h3>A. Peran Gatekeeper Permintaan</h3></summary>
  <p><strong>Catatan:</strong> Satu pintu permintaan operasi ke perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah instruksi langsung memotong antrian.</p>
  <h4>Poin bahasan</h4><p>Operator -> CMMS/supervisor -> Gatekeeper.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh permintaan dinilai seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan jalur tunggal. (2) Saring duplikat pagi. (3) Kabari status pelapor.</p>
  <h4>Contoh &amp; latihan</h4><p>Gatekeeper menekan permintaan ganda sebesar 25%. Latihan: bahaya perintah langsung ke teknisi (kunci: merusak prioritas/jadwal).</p>
  <h4>Batas Cakupan</h4><p>Disiplin alur kerja.</p>
  <h4>Keterkaitan</h4><p>Menunjang Bab 1D. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Penyerahan Mesin (Handover)</h3></summary>
  <p><strong>Catatan:</strong> Mesin berhenti, kosong, dingin tepat jam mulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah tunda start akibat mesin belum bebas.</p>
  <h4>Poin bahasan</h4><p>Target >= 90% on-time handover.</p>
  <h4>Definisi &amp; notasi</h4><p>t_tunggu = t_mulai_kerja - t_jadwal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Henti & kuras H-30 menit. (2) Pasang LOTO. (3) Konfirmasi ke supervisor.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunda 30 menit di 10 WO x 2 orang = 10 MH hilang. Latihan: 45 menit x 8 WO x 2 orang (kunci: 12 MH).</p>
  <h4>Batas Cakupan</h4><p>LOTO rinci di K3 Industri.</p>
  <h4>Keterkaitan</h4><p>Hemat tunggu terbesar. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Uji Coba dan Serah Terima Kembali</h3></summary>
  <p><strong>Catatan:</strong> Perbaikan tuntas tanpa bocor atau salah putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari rework dan salah status mesin.</p>
  <h4>Poin bahasan</h4><p>Cek putaran, bocor, pelindung, housekeeping.</p>
  <h4>Definisi &amp; notasi</h4><p>Selesai hanya pasca operator uji normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lepas LOTO aman. (2) Uji jalan bersama. (3) Tutup izin & bersihkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji putar 2 menit mencegah rusak seal akibat jalan mundur. Latihan: syarat lepas tanggung jawab perawatan (kunci: uji jalan bersama & bersih).</p>
  <h4>Batas Cakupan</h4><p>Terkait kualitas kerja.</p>
  <h4>Keterkaitan</h4><p>Penutup siklus lapangan. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Kepercayaan lewat Janji Realistis</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan 9/10 janji lebih baik dari 20 gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun reputasi dapat diandalkan.</p>
  <h4>Poin bahasan</h4><p>Kepatuhan jadwal = (selesai / dijadwalkan) x 100%.</p>
  <h4>Definisi &amp; notasi</h4><p>Target kelas dunia >= 80-90%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jadwalkan hanya WO siap. (2) Kabari kendala dini. (3) Konsisten mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Produksi lebih rela melepas mesin saat jadwal selalu ditepati. Latihan: akibat jadwal sering batal (kunci: operasi enggan melepas mesin).</p>
  <h4>Batas Cakupan</h4><p>Rumus KPI lengkap di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Modal sosial pabrik. Sumber: Palmer (2019), Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Mingguan Lintas Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Tinjau 3 hambatan terbesar tanpa menyalahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi akar tunda handover, kit, atau startup.</p>
  <h4>Poin bahasan</h4><p>Kategori: material, operasi, kru, alat, break-in.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi <= 15 menit bersama rapat Bab 5B.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek alasan gagal jadwal. (2) Kelompokkan kategori. (3) Tunjuk 1 pemilik perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Data 4 minggu mengungkap 60% gagal akibat telat handover. Latihan: 3 kategori alasan tunda utama (kunci: material, operasi, alat/break-in).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7.</p>
  <h4>Keterkaitan</h4><p>Jembatan outage pendek Bab 8. Sumber: Palmer (2019), Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Shutdown Mingguan dan Bulanan</h2></summary>
<p><strong>Catatan:</strong> Penghentian singkat <= 48 jam terukur sebelum TA besar.</p>
  <details>
  <summary><h3>A. Outage Pendek vs Turnaround Besar</h3></summary>
  <p><strong>Catatan:</strong> Batas 8-48 jam dibanding TA tahunan multi-minggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kerumitan perencanaan proporsional.</p>
  <h4>Poin bahasan</h4><p>Outage: kru internal dominan, jadwal per jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Outage <=48 j di Buku 26; TA besar di Buku 28.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan jendela maks. (2) Bekukan H-2 mgg. (3) Jadwal per jam jalur utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Henti bulanan 24 j pengemasan cukup memakai Buku 26. Latihan: buku pembahas TA besar (kunci: Buku 28).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Jembatan rutin ke TA. Sumber: Palmer (2019), Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Scope Freeze Outage Pendek</h3></summary>
  <p><strong>Catatan:</strong> Menyaring daftar kerja bernilai tinggi saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah tumpukan kerja dadakan menjelang H.</p>
  <h4>Poin bahasan</h4><p>Tinjau H-14, beku H-7, kit 100% H-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban jam tidak melebihi kapasitas tim.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan WO wajib henti. (2) Cek material. (3) Tolak non-kritis pasca H-7.</p>
  <h4>Contoh &amp; latihan</h4><p>Beku 12 WO sejak H-7 membuat 100% part siap tanpa kirim udara. Latihan: waktu beku outage bulanan (kunci: H-7 hari).</p>
  <h4>Batas Cakupan</h4><p>Scope TA penuh di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Cegah kepanikan hari H. Sumber: Palmer (2019), Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Jadwal Per Jam dan Jalur Utama</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian tugas terlama penentu nyala ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga durasi tetap di jendela disepakati.</p>
  <h4>Poin bahasan</h4><p>Jalur kritis = urutan terlama tanpa jeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Total = jumlah durasi jalur utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan dingin -> bongkar -> ganti -> pasang -> uji. (2) Tandai paralel. (3) Pantau tiap 2 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>2+3+4+1 = 10 jam jalur utama. Latihan: durasi bila pasang molor 1 jam (kunci: 11 jam).</p>
  <h4>Batas Cakupan</h4><p>CPM TA kompleks di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Kunci tepat nyala ulang. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Logistik dan Dukungan Area Kerja</h3></summary>
  <p><strong>Catatan:</strong> Drop zone alat, penerangan, listrik, limbah oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari waktu habis mencari alat bantu.</p>
  <h4>Poin bahasan</h4><p>Penempatan kit dan kunci torsi dekat mesin pada H-1.</p>
  <h4>Definisi &amp; notasi</h4><p>Siapkan cadangan alat vital.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan drop zone. (2) Kirim kit H-1. (3) Sediakan wadah limbah.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaruh kit di samping mesin memangkas 45 menit start. Latihan: waktu terbaik pindah kit (kunci: H-1/sebelum henti).</p>
  <h4>Batas Cakupan</h4><p>Logistik skala besar di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Praktik lapangan berdampak. Sumber: Palmer (2019), Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Singkat Pasca-Outage</h3></summary>
  <p><strong>Catatan:</strong> Merekam 3 sukses dan 3 perbaikan bulan depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat penghentian rutin berikutnya.</p>
  <h4>Poin bahasan</h4><p>Durasi target vs aktual, hambatan alat/part.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat 20 menit dalam <= 48 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpul umpan balik kru. (2) Update SJP. (3) Arsipkan aksi bulan depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan baut karatan +1 jam memicu semprot penetrant H-1. Latihan: waktu ideal evaluasi (kunci: <=48 jam).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8.</p>
  <h4>Keterkaitan</h4><p>Persiapan masuk Bab 9-18. Sumber: Palmer (2019), Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Optimasi dari Umpan Balik Riwayat</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan data eksekusi mempertajam estimasi.</p>
  <details>
  <summary><h3>A. File Riwayat Aset</h3></summary>
  <p><strong>Catatan:</strong> Arsip tiap pekerjaan selesai pada tag aset tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau kerusakan lama dalam 1 menit.</p>
  <h4>Poin bahasan</h4><p>Kode hierarki Area-Unit-Aset.</p>
  <h4>Definisi &amp; notasi</h4><p>Pisahkan riwayat tiap mesin berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Wajibkan tag aset WO. (2) Simpan ukuran part. (3) Cek saat plan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Melihat 3x ganti seal ukuran khusus menghemat survei ulang. Latihan: manfaat utama file riwayat (kunci: percepat plan & deteksi ulang).</p>
  <h4>Batas Cakupan</h4><p>Hierarki penuh di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Prinsip Doc Palmer. Sumber: Palmer (2019), Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Estimasi Jam Kerja</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rencana vs aktual tercatat teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki bias terlalu optimis atau longgar.</p>
  <h4>Poin bahasan</h4><p>Galat = (aktual - rencana) / rencana x 100%.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang akurat praktis ±15-20%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil rata-rata 3-5 eksekusi. (2) Revisi SJP bila >20%. (3) Hindari ubah karena 1 anomali.</p>
  <h4>Contoh &amp; latihan</h4><p>Rencana 4 MH aktual 5,2 MH -> galat +30% (revisi ~5-5,5 MH). Latihan: rencana 10, aktual 8 MH (kunci: -20%).</p>
  <h4>Batas Cakupan</h4><p>Menjaga akurasi jadwal.</p>
  <h4>Keterkaitan</h4><p>Peningkatan berkelanjutan. Sumber: Palmer (2019), Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Temuan PM menjadi WO Terencana</h3></summary>
  <p><strong>Catatan:</strong> Menutup lingkaran dari inspeksi ke jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan kecil berkembang fatal.</p>
  <h4>Poin bahasan</h4><p>PM deteksi -> terbitkan WO -> plan -> jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan kerjakan perbaikan besar di tengah rute PM.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Foto temuan. (2) Beri urgensi. (3) Masukkan backlog RTS.</p>
  <h4>Contoh &amp; latihan</h4><p>Sabuk retak saat PM dijadikan WO ganti terencana minggu depan. Latihan: alasan pisah dari WO PM (kunci: rute PM tidak terganggu).</p>
  <h4>Batas Cakupan</h4><p>Integrasi CBM/PdM di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Putaran 2. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Audit Kualitas Job Plan</h3></summary>
  <p><strong>Catatan:</strong> Menilai acak 10 WO terhadap 6 elemen baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga konsistensi antar planner.</p>
  <h4>Poin bahasan</h4><p>Skor 0-100% lingkup, durasi, alat, part, K3, riwayat.</p>
  <h4>Definisi &amp; notasi</h4><p>Target mutu >= 90%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil 10 WO acak/bln. (2) Nilai elemen. (3) Diskusikan perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit mengungkap 4 WO lupa alat angkat -> perbaiki template SJP. Latihan: sampel bulanan praktis (kunci: ~10 WO).</p>
  <h4>Batas Cakupan</h4><p>Audit penuh di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjaga mutu planning. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Rujukan Masalah Berulang ke Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Menandai aset penyedot WO berulang untuk RCA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalihkan masalah kronis ke tim keandalan.</p>
  <h4>Poin bahasan</h4><p>Ambang >= 3 gagal serupa/tahun -> tanda RCA.</p>
  <h4>Definisi &amp; notasi</h4><p>Terhubung ke metode Buku 15-17.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tinjau 10 aset teratas WO. (2) Kelompokkan mode. (3) Ajukan RCA.</p>
  <h4>Contoh &amp; latihan</h4><p>Ganti bantalan 4x/th dirujuk ke diagnosis ISO 15243 (Buku 16). Latihan: ambang rujukan RCA (kunci: >=3 kali/tahun).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4><p>Integrasi cabang. Sumber: Gulati (2020), Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: CMMS untuk Mendukung Perencanaan</h2></summary>
<p><strong>Catatan:</strong> Memakai perangkat lunak secara ramping tanpa birokrasi.</p>
  <details>
  <summary><h3>A. Data Dasar Wajib CMMS</h3></summary>
  <p><strong>Catatan:</strong> Aset, BOM, stok, dan kode status WO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fondasi perencanaan cepat.</p>
  <h4>Poin bahasan</h4><p>BOM memetakan aset ke kode part gudang.</p>
  <h4>Definisi &amp; notasi</h4><p>BOM memangkas waktu cari part >50%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lengkapi BOM 20% aset kritis dulu. (2) Perbarui terus. (3) Standarkan status.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 menit mencari kode seal menjadi 1 menit. Latihan: aset prioritas BOM (kunci: 20% aset kritis).</p>
  <h4>Batas Cakupan</h4><p>Arsitektur ERP di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Efisiensi harian planner. Sumber: Palmer (2019), Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Menjaga Kode Status Jujur</h3></summary>
  <p><strong>Catatan:</strong> Pemutakhiran tepat waktu agar papan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hindari WO selesai tetap terbuka.</p>
  <h4>Poin bahasan</h4><p>REQ -> PLAN -> WAIT-MAT -> RTS -> SCH -> COMP -> CLOSE.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu kode hanya punya satu arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci syarat RTS. (2) Tutup WO <=48 j. (3) Cek WO macet >30 hr.</p>
  <h4>Contoh &amp; latihan</h4><p>Menutup 50 WO usang mengembalikan akurasi backlog. Latihan: risiko WO selesai tak ditutup (kunci: backlog palsu).</p>
  <h4>Batas Cakupan</h4><p>KPI penuh di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Integritas data CMMS. Sumber: Palmer (2019), Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Otomasi dan Level-Loading PM</h3></summary>
  <p><strong>Catatan:</strong> Meratakan beban PM agar tidak menumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah jadwal PM terlewat.</p>
  <h4>Poin bahasan</h4><p>Auto-generate H-14; ratakan tiap minggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Level-loading menjaga beban stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bagi PM tahunan per minggu. (2) Set terbit H-14. (3) Cek kapasitas kru.</p>
  <h4>Contoh &amp; latihan</h4><p>52 PM bulanan diratakan jadi 13/minggu. Latihan: arti level-loading (kunci: ratakan beban sepanjang minggu/bulan).</p>
  <h4>Batas Cakupan</h4><p>Interval PM di RCM.</p>
  <h4>Keterkaitan</h4><p>Mengurangi puncak buatan. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Hindari Terlalu Banyak Klik</h3></summary>
  <p><strong>Catatan:</strong> Sederhanakan input teknisi <= 3 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>CMMS membantu bukan membebani.</p>
  <h4>Poin bahasan</h4><p>Wajib: status, jam aktual, part, catatan singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Sembunyikan kolom opsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pakai dropdown baku. (2) Ringkas layar tutup. (3) Sediakan kertas bila darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pangkas 15 ke 4 kolom menaikkan isi umpan balik dari 35% ke 92%. Latihan: 3 isian wajib teknisi (kunci: jam, part, catatan).</p>
  <h4>Batas Cakupan</h4><p>UI software di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Adopsi CMMS sukses. Sumber: Palmer (2019), Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Cadangan Manual Saat Sistem Mati</h3></summary>
  <p><strong>Catatan:</strong> Tetap jalankan jadwal dengan cetakan fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Keberlanjutan kerja tanpa tergantung jaringan.</p>
  <h4>Poin bahasan</h4><p>Cetak W+1 dan WO utama tiap Jumat sore.</p>
  <h4>Definisi &amp; notasi</h4><p>Input ulang saat sistem pulih.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Siapkan map fisik W+1. (2) Catat aktual kertas. (3) Sinkronisasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Cetakan menjaga Senin pagi tetap jalan saat server maintenance. Latihan: kapan cetak W+1 disiapkan (kunci: Jumat sore).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Ketahanan operasional. Sumber: Palmer (2019), Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Studi Kasus Implementasi</h2></summary>
<p><strong>Catatan:</strong> Transisi pabrik dari reaktif ke terencana dalam 6 bulan.</p>
  <details>
  <summary><h3>A. Kondisi Awal Reaktif</h3></summary>
  <p><strong>Catatan:</strong> 20 teknisi, WT 30%, tanpa planner, lembur 40%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami gejala awal organisasi reaktif.</p>
  <h4>Poin bahasan</h4><p>Waktu habis cari alat, izin, dan antre gudang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas = 20 x 0,30 = 6 teknisi penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur WT dasar. (2) Catat lembur tahunan. (3) Tetapkan target 6 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hampir 70% jam terbuang non-aktif. Latihan: kapasitas efektif 20 teknisi WT 30% (kunci: 6 teknisi penuh).</p>
  <h4>Batas Cakupan</h4><p>Pola kasus industri umum.</p>
  <h4>Keterkaitan</h4><p>Titik awal perbaikan. Sumber: Palmer (2019), Bab 1 & 12.</p>
  </details>
  <details>
  <summary><h3>B. Bulan 1-3: Planner dan Kitting</h3></summary>
  <p><strong>Catatan:</strong> Tunjuk 1 planner dan bangun 1 rak staging.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Urutan implementasi tercepat.</p>
  <h4>Poin bahasan</h4><p>19 teknisi tetap eksekusi; rapat mingguan 35 mnt.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan kit mencapai 85%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan planner. (2) Kit WO RTS. (3) Terbitkan jadwal W+1.</p>
  <h4>Contoh &amp; latihan</h4><p>Antre loket gudang pagi langsung hilang drastis. Latihan: perubahan paling cepat angkat WT (kunci: kitting/staging).</p>
  <h4>Batas Cakupan</h4><p>Prinsip Palmer.</p>
  <h4>Keterkaitan</h4><p>Tanpa belanja modal besar. Sumber: Palmer (2019), Bab 12.</p>
  </details>
  <details>
  <summary><h3>C. Bulan 4-6: Kepatuhan 78% dan WT 50%</h3></summary>
  <p><strong>Catatan:</strong> Hasil terukur tambahan kapasitas tanpa rekrut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ROI kapasitas tim.</p>
  <h4>Poin bahasan</h4><p>19 x 0,50 = 9,5 teknisi (+58,3% dibanding awal).</p>
  <h4>Definisi &amp; notasi</h4><p>Naik = (9,5 - 6,0) / 6,0 = +58,3%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Disiplin break-in. (2) Umpan balik rutin. (3) Update SJP.</p>
  <h4>Contoh &amp; latihan</h4><p>Tambahan efektif setara 3,5 teknisi penuh. Latihan: kapasitas 19 teknisi di WT 55% (kunci: 10,45).</p>
  <h4>Batas Cakupan</h4><p>Simulasi rumus Bab 1A.</p>
  <h4>Keterkaitan</h4><p>ROI kuat fungsi planner. Sumber: Palmer (2019), Bab 1 & 12.</p>
  </details>
  <details>
  <summary><h3>D. Mengatasi Resistensi Budaya</h3></summary>
  <p><strong>Catatan:</strong> Membangun dukungan lewat manfaat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajak teknisi senior meninjau SJP.</p>
  <h4>Poin bahasan</h4><p>Fokus bantu kerja lebih mudah, bukan mengawasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Libatkan produksi sejak draf W+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dengarkan hambatan. (2) Mulai 1 area pilot. (3) Tunjukkan turunnya lembur.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat kit selalu siap pagi, dukungan tumbuh alami. Latihan: cara kurangi resistensi senior (kunci: libatkan review SJP).</p>
  <h4>Batas Cakupan</h4><p>Manajemen perubahan praktis.</p>
  <h4>Keterkaitan</h4><p>Keberlanjutan sistem. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa 6 Bulan Pertama</h3></summary>
  <p><strong>Catatan:</strong> Lima indikator pastikan sistem mengakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Evaluasi objektif kemajuan.</p>
  <h4>Poin bahasan</h4><p>Planner bebas reaktif, kit >=90%, rapat rutin, RTS 2-4 mgg, feedback >=85%.</p>
  <h4>Definisi &amp; notasi</h4><p>Lulus minimal 4/5 indikator.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tinjau akhir bulan. (2) Perbaiki 1 titik terlemah. (3) Rayakan capaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembur darurat turun >30% saat kelima poin tercapai. Latihan: indikator terpenting stabilitas jadwal (kunci: kit >=90% / hanya jadwal RTS).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11.</p>
  <h4>Keterkaitan</h4><p>Persiapan masuk Bab 12-18. Sumber: Palmer (2019), Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kontraktor dan Multi-Shift</h2></summary>
<p><strong>Catatan:</strong> Integrasi vendor rutin dan serah terima antar shift.</p>
  <details>
  <summary><h3>A. Paket Kerja Kontraktor Rutin</h3></summary>
  <p><strong>Catatan:</strong> Lingkup tegas, hold point, dan kit siap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari jam menganggur vendor.</p>
  <h4>Poin bahasan</h4><p>Tunjuk 1 pengawas internal sebelum vendor tiba.</p>
  <h4>Definisi &amp; notasi</h4><p>Mesin dan kit wajib siap H-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci lingkup. (2) Siapkan akses/izin. (3) Cek hasil bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>5 kontraktor tunggu izin 2 jam = 10 MH sia-sia. Latihan: penyiap mesin sebelum vendor tiba (kunci: tim internal).</p>
  <h4>Batas Cakupan</h4><p>Kontrak EPC di Buku 46.</p>
  <h4>Keterkaitan</h4><p>Efisiensi vendor rutin. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Serah Terima Lintas Shift</h3></summary>
  <p><strong>Catatan:</strong> Melanjutkan tugas besar tanpa ulang kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tidak ada baut lupa dikencangkan.</p>
  <h4>Poin bahasan</h4><p>Overlap 15-30 menit; catatan selesai & sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda pita merah untuk baut belum torsi final.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai fisik komponen. (2) Catat langkah. (3) Jalan bersama singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencegah shift malam melewatkan sisi baut belum kencang. Latihan: tanda baut belum torsi (kunci: pita merah).</p>
  <h4>Batas Cakupan</h4><p>Disiplin serah terima.</p>
  <h4>Keterkaitan</h4><p>Cegah cacat K3. Sumber: Palmer (2019), Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Bantuan Silang antar Area</h3></summary>
  <p><strong>Catatan:</strong> Pinjam teknisi saat beban puncak sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Seimbangkan beban tanpa ganggu prioritas asal.</p>
  <h4>Poin bahasan</h4><p>Hanya ambil dari WO prioritas rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat jam pinjam di kode biaya penerima.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan prioritas. (2) Orientasi K3 area baru. (3) Kembalikan sesuai jadwal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pinjam 2 mekanik mempercepat outage 6 jam bottleneck. Latihan: syarat pinjam kru (kunci: dari WO prioritas lebih rendah).</p>
  <h4>Batas Cakupan</h4><p>Koordinasi sumber daya.</p>
  <h4>Keterkaitan</h4><p>Keluwesan organisasi. Sumber: Palmer (2019), Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Kerja Akhir Pekan Terencana</h3></summary>
  <p><strong>Catatan:</strong> Lembur efisien dengan kit 100% siap Jumat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah lembur boros tanpa hasil.</p>
  <h4>Poin bahasan</h4><p>Daftar kerja beku Kamis; kit penuh Jumat.</p>
  <h4>Definisi &amp; notasi</h4><p>Produktivitas target sama hari biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beku Kamis. (2) Kit Jumat. (3) Evaluasi biaya vs downtime.</p>
  <h4>Contoh &amp; latihan</h4><p>Paket Sabtu 8 j menuntaskan 2 WO besar tanpa ganggu produksi. Latihan: tenggat kit kerja Sabtu (kunci: Jumat siang).</p>
  <h4>Batas Cakupan</h4><p>Terkait biaya Buku 17.</p>
  <h4>Keterkaitan</h4><p>Efisiensi lembur terencana. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Visual Management Papan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Status jadwal, kit, dan hambatan terlihat 10 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Transparansi progres seluruh kru.</p>
  <h4>Poin bahasan</h4><p>Kolom: Belum Siap, Kitted, Hari Ini, Berjalan, Selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Stiker merah untuk tugas tertahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Perbarui pagi/sore. (2) Sorot hambatan. (3) Pakai briefing pagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Manajer langsung lihat 3 WO kurang part tanpa buka laporan. Latihan: manfaat utama papan visual (kunci: transparansi cepat).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12.</p>
  <h4>Keterkaitan</h4><p>Disiplin harian. Sumber: Gulati (2020), Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum Planning dan Scheduling</h2></summary>
<p><strong>Catatan:</strong> Jebakan klasik penggagal sistem perencanaan.</p>
  <details>
  <summary><h3>A. Jadwal Hanya 70% Jam Tersedia</h3></summary>
  <p><strong>Catatan:</strong> Menyisakan ruang kosong justru menurunkan hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pahami jadwal penuh 100% menurut Palmer.</p>
  <h4>Poin bahasan</h4><p>Ruang kosong cepat terisi tugas tak penting.</p>
  <h4>Definisi &amp; notasi</h4><p>Pakai WO fill-in, bukan mengosongkan jadwal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Isi 100% jam tersedia. (2) Geser bawah bila darurat. (3) Ukur alasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jadwal 100% capai 85-90% vs jadwal 70% capai <65%. Latihan: cara tepat siaga darurat (kunci: WO fill-in dan kru kecil reaktif).</p>
  <h4>Batas Cakupan</h4><p>Koreksi Bab 1C.</p>
  <h4>Keterkaitan</h4><p>Kesalahan tersering. Sumber: Palmer (2019), Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Menjadwalkan WO Tanpa Material</h3></summary>
  <p><strong>Catatan:</strong> Mengirim kru saat part belum ada di gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tegakkan gerbang keras status RTS.</p>
  <h4>Poin bahasan</h4><p>WO WAIT-MAT dilarang masuk jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Gagal kit mengikis kepercayaan operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci RTS hanya saat kit lengkap. (2) Tunda ke W+2. (3) Isi WO lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Bongkar pompa tanpa seal membuang 2 jam sia-sia. Latihan: status wajib sebelum jadwal (kunci: RTS).</p>
  <h4>Batas Cakupan</h4><p>Koreksi Bab 3-4.</p>
  <h4>Keterkaitan</h4><p>Kredibilitas jadwal. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Planner Jadi Pemadam Kebakaran</h3></summary>
  <p><strong>Catatan:</strong> Menarik planner tiap ada darurat hari ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Lindungi fokus masa depan planner.</p>
  <h4>Poin bahasan</h4><p>Planner: minggu depan; Supervisor: hari ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya libatkan planner bila darurat butuh part baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis batas tugas. (2) Ukur % waktu non-reaktif. (3) Lindungi fokus.</p>
  <h4>Contoh &amp; latihan</h4><p>50% waktu reaktif meruntuhkan jadwal minggu depan. Latihan: penanggung jawab darurat hari ini (kunci: supervisor eksekusi).</p>
  <h4>Batas Cakupan</h4><p>Koreksi Bab 1B.</p>
  <h4>Keterkaitan</h4><p>Kelangsungan sistem. Sumber: Palmer (2019), Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Job Plan Terlalu Panjang</h3></summary>
  <p><strong>Catatan:</strong> 10 halaman untuk ganti sabuk V sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Sesuaikan detail dengan keahlian teknisi.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis 1 halaman untuk tugas rutin.</p>
  <h4>Definisi &amp; notasi</h4><p>Rinci hanya pada tugas langka atau risiko K3 tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Fokus poin aksi, kunci, K3. (2) Hindari teori dasar. (3) Tambah gambar seperlunya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu 1 halaman jauh lebih dibaca daripada manual 12 halaman. Latihan: kapan detail rinci perlu (kunci: tugas langka/kritis K3/toleransi ketat).</p>
  <h4>Batas Cakupan</h4><p>Koreksi Bab 2A.</p>
  <h4>Keterkaitan</h4><p>Efisiensi waktu planner. Sumber: Palmer (2019), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Tidak Menutup Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Estimasi salah terus berulang tiap bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Wajibkan pembaruan SJP dari catatan aktual.</p>
  <h4>Poin bahasan</h4><p>Kartu umpan balik pascakerja dari teknisi ke planner.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi statis mengikis akurasi jadwal dari bulan ke bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) 30 menit tiap Jumat baca kartu selesai. (2) Update SJP. (3) Apresiasi saran kru.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi rajin mencatat bila sarannya langsung muncul di SJP baru. Latihan: durasi mingguan review feedback (kunci: ~30 menit Jumat).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4><p>Perbaikan berkelanjutan. Sumber: Palmer (2019), Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Jadwal Mingguan</h2></summary>
<p><strong>Catatan:</strong> Menyusun jadwal nyata kru 4 mekanik dari kapasitas ke evaluasi.</p>
  <details>
  <summary><h3>A. Kapasitas Bersih Kru</h3></summary>
  <p><strong>Catatan:</strong> 160 jam kotor dikurangi rapat 4 j dan cuti 16 j.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung J_tersedia jujur.</p>
  <h4>Poin bahasan</h4><p>4 mekanik x 5 hari x 8 jam.</p>
  <h4>Definisi &amp; notasi</h4><p>J_tersedia = 160 - 4 - 16 = 140 MH.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek hadir. (2) Potong rapat/cuti. (3) Jadikan plafon 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Plafon jadwal mingguan tepat 140 MH WO RTS. Latihan: J_tersedia bila tanpa cuti/training (kunci: 156 MH).</p>
  <h4>Batas Cakupan</h4><p>Penerapan Bab 1C.</p>
  <h4>Keterkaitan</h4><p>Langkah awal jadwal. Sumber: Palmer (2019), Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Memilih WO dari Backlog RTS</h3></summary>
  <p><strong>Catatan:</strong> 5 WO utama total 140 MH + cadangan fill-in.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Seimbangkan prioritas dan PM.</p>
  <h4>Poin bahasan</h4><p>32 + 24 + 40 + 28 + 16 = 140 MH.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua WO wajib RTS dan kitted.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kit. (2) Masukkan PM wajib. (3) Siapkan fill-in 16 MH.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengisian penuh menjaga kru produktif tanpa overload. Latihan: sisa jam bila WO 40 MH ditunda (kunci: 40 MH).</p>
  <h4>Batas Cakupan</h4><p>Penerapan Bab 4-5.</p>
  <h4>Keterkaitan</h4><p>Simulasi realistis. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi Senin sampai Jumat</h3></summary>
  <p><strong>Catatan:</strong> Meratakan beban agar tak menumpuk satu hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hindari bentrok window dan alat angkat.</p>
  <h4>Poin bahasan</h4><p>Sen 28, Sel 28, Rab 32, Kam 28, Jum 24 MH.</p>
  <h4>Definisi &amp; notasi</h4><p>Total = 140 MH.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Taruh henti produksi di changeover. (2) Jumat agak ringan. (3) Cek alat angkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Distribusi merata mempermudah pengawasan. Latihan: selisih hari terberat dan teringan (kunci: 8 MH).</p>
  <h4>Batas Cakupan</h4><p>Penerapan Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Siap rapat mingguan. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan Break-In Hari Rabu</h3></summary>
  <p><strong>Catatan:</strong> 1 darurat pompa 12 MH menggeser WO rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terapkan pertukaran transparan.</p>
  <h4>Poin bahasan</h4><p>WO-4 (16 MH, P3) digeser ke W+2.</p>
  <h4>Definisi &amp; notasi</h4><p>Total jam tetap ~136-140 MH.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Konfirmasi darurat. (2) Catat log. (3) Retur kit WO batal.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyelamatkan pompa kritis tanpa lembur paksa. Latihan: pemberi otorisasi tukar (kunci: manajer perawatan/produksi).</p>
  <h4>Batas Cakupan</h4><p>Integrasi Bab 5D & 6D.</p>
  <h4>Keterkaitan</h4><p>Dinamika nyata pabrik. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akhir Pekan</h3></summary>
  <p><strong>Catatan:</strong> 4/5 WO selesai = kepatuhan 80%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tutup siklus dan catat ke W+2.</p>
  <h4>Poin bahasan</h4><p>1 WO geser akibat break-in.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan = 4 / 5 x 100% = 80%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lapor minggu depan. (2) Tinjau alasan. (3) Prioritaskan sisa ke W+2.</p>
  <h4>Contoh &amp; latihan</h4><p>80% saat ada darurat menunjukkan sistem sehat. Latihan: kepatuhan bila 3/5 selesai (kunci: 60%).</p>
  <h4>Batas Cakupan</h4><p>KPI rinci di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14. Sumber: Palmer (2019), Bab 3 & 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Evaluasi Buku 26</h2></summary>
<p><strong>Catatan:</strong> Lima latihan numerik mandiri penguasaan inti.</p>
  <details>
  <summary><h3>A. Latihan 1: Kapasitas Wrench Time</h3></summary>
  <p><strong>Catatan:</strong> 15 teknisi, 8 jam; WT 32% naik ke 52%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hitung selisih jam aktif harian.</p>
  <h4>Poin bahasan</h4><p>Awal 38,4 j vs Target 62,4 j.</p>
  <h4>Definisi &amp; notasi</h4><p>Jam aktif = n x jam x WT.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung awal. (2) Hitung target. (3) Cari persen naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Tambahan +24 jam/hari (+62,5%). Latihan: persen kenaikan tersebut (kunci: +62,5%).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 1A.</p>
  <h4>Keterkaitan</h4><p>Latihan dasar wajib. Sumber: Palmer (2019), Bab 1.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Backlog Crew-Weeks</h3></summary>
  <p><strong>Catatan:</strong> RTS 1.350 MH; kapasitas 300 MH/mgg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tentukan status kesehatan backlog.</p>
  <h4>Poin bahasan</h4><p>1.350 / 300 = 4,5 minggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Backlog = RTS / kapasitas mingguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bagi langsung. (2) Bandingkan 2-4 mgg.</p>
  <h4>Contoh &amp; latihan</h4><p>Sedikit di atas batas sehat 4 mgg. Latihan: MH dipangkas untuk 3,5 mgg (kunci: 300 MH).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 4A.</p>
  <h4>Keterkaitan</h4><p>Evaluasi cepat kapasitas. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Window Henti Minimum</h3></summary>
  <p><strong>Catatan:</strong> Kerja 4 j, isolasi 0,5 j, startup 0,5 j, margin 15%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hindari memesan window pendek.</p>
  <h4>Poin bahasan</h4><p>(4+0,5+0,5) x 1,15 = 5,75 j.</p>
  <h4>Definisi &amp; notasi</h4><p>Pesan dibulatkan ke atas 6,0 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlah durasi. (2) Kali 1,15. (3) Bulatkan naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Memesan 6,0 jam memberi ruang aman. Latihan: tanpa margin untuk 6+1+1 j (kunci: 8,0 jam).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Akurasi koordinasi. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Galat Estimasi SJP</h3></summary>
  <p><strong>Catatan:</strong> Rencana 8,0 MH; rata-rata aktual 10,4 MH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Putuskan revisi SJP bila >±20%.</p>
  <h4>Poin bahasan</h4><p>(10,4 - 8,0) / 8,0 = +30%.</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib revisi ke ~10,0-10,5 MH.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kurangi rencana. (2) Bagi rencana. (3) Uji ±20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Revisi mencegah overload kronis. Latihan: galat bila aktual 6,8 MH (kunci: -15%, aman).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 9B.</p>
  <h4>Keterkaitan</h4><p>Kalibrasi berkelanjutan. Sumber: Palmer (2019), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Kapasitas Alat Angkat</h3></summary>
  <p><strong>Catatan:</strong> Beban 1.200 kg; faktor 1,25.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pilih ukuran standar chain block.</p>
  <h4>Poin bahasan</h4><p>1,25 x 1.200 = 1.500 kg.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih standar terdekat di atasnya (2 ton).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kali 1,25. (2) Pilih katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Chain block 2 ton aman digunakan. Latihan: beban 600 kg (kunci: min 750 kg, pilih 1 ton).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 2D.</p>
  <h4>Keterkaitan</h4><p>Menutup blok latihan. Sumber: Palmer (2019), Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Template Praktis</h2></summary>
<p><strong>Catatan:</strong> Format satu halaman siap pakai di lantai pabrik.</p>
  <details>
  <summary><h3>A. Template 1: Kartu Job Plan</h3></summary>
  <p><strong>Catatan:</strong> 6 blok baku siap cetak/CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Percepat penulisan job plan.</p>
  <h4>Poin bahasan</h4><p>Header, lingkup, MH, alat/part, K3, umpan balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Maksimal 1 halaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Isi dari field scoping. (2) Lampirkan foto seperlunya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pangkas waktu baca supervisor separuh. Latihan: blok paling bawah (kunci: umpan balik jam aktual).</p>
  <h4>Batas Cakupan</h4><p>Alat bantu praktis.</p>
  <h4>Keterkaitan</h4><p>Terhubung Bab 2 & 6. Sumber: Palmer (2019), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Template 2: Label Kotak Kitting</h3></summary>
  <p><strong>Catatan:</strong> Identitas jelas di rak staging.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Temukan kit dalam 10 detik.</p>
  <h4>Poin bahasan</h4><p>No. WO, aset, tanggal, status, jumlah item.</p>
  <h4>Definisi &amp; notasi</h4><p>Warna hijau (lengkap) / kuning (tunggu).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tempel menghadap lorong. (2) Update saat lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Hilangkan salah ambil pagi hari. Latihan: tanda visual siap (kunci: hijau lengkap).</p>
  <h4>Batas Cakupan</h4><p>Terhubung Bab 3B.</p>
  <h4>Keterkaitan</h4><p>Efisiensi staging. Sumber: Palmer (2019), Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Template 3: Jadwal Mingguan W+1</h3></summary>
  <p><strong>Catatan:</strong> Satu sumber kebenaran jadwal pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Komitmen perawatan dan produksi.</p>
  <h4>Poin bahasan</h4><p>WO, aset, MH, hari, henti, kit, blok fill-in.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua tanda tangan persetujuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bahas rapat. (2) Tandatangani. (3) Tempel papan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperkuat janji bebas mesin tepat waktu. Latihan: dua penandatangan (kunci: perawatan dan produksi/operasi).</p>
  <h4>Batas Cakupan</h4><p>Terhubung Bab 5E.</p>
  <h4>Keterkaitan</h4><p>Standar rapat mingguan. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Template 4: Log Break-In</h3></summary>
  <p><strong>Catatan:</strong> Mencatat sisipan dan alasan pergeseran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Analisis gangguan jadwal bulanan.</p>
  <h4>Poin bahasan</h4><p>Tanggal, WO masuk, WO geser, izin, alasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Isi < 1 menit per kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat tiap perubahan. (2) Rekap akhir bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengungkap sumber 70% gangguan. Latihan: data wajib selain WO masuk (kunci: WO digeser & alasan).</p>
  <h4>Batas Cakupan</h4><p>Terhubung Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Data evaluasi Bab 7E. Sumber: Palmer (2019), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Template 5: Evaluasi Outage Pendek</h3></summary>
  <p><strong>Catatan:</strong> Daftar cek 20 menit pasca-outage.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tangkap pelajaran sebelum lupa.</p>
  <h4>Poin bahasan</h4><p>Target vs aktual, hambatan, temuan, 2-3 aksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpan bersama SJP bulan depan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gelar <=48 j. (2) Bagi ringkasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Outage berikutnya 15-20% lebih cepat. Latihan: jumlah aksi ideal (kunci: 2-3 aksi berdampak).</p>
  <h4>Batas Cakupan</h4><p>Terhubung Bab 8E.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16. Sumber: Palmer (2019), Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Sinergi Planning dengan RCM</h2></summary>
<p><strong>Catatan:</strong> Menjaga jadwal rutin melayani keandalan jangka panjang.</p>
  <details>
  <summary><h3>A. Hasil RCM ke SJP Terjadwal</h3></summary>
  <p><strong>Catatan:</strong> Ubah strategi RCM jadi job plan siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan RCM jalan di lapangan.</p>
  <h4>Poin bahasan</h4><p>RCM: apa/kapan; Buku 26: siapa/alat/bagaimana.</p>
  <h4>Definisi &amp; notasi</h4><p>100% PM RCM punya SJP.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Impor daftar RCM. (2) Buat SJP. (3) Masuk CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa planning, RCM hanya jadi dokumen kertas. Latihan: peran Buku 26 pada RCM (kunci: wujudkan jadi SJP/jadwal).</p>
  <h4>Batas Cakupan</h4><p>Metodologi RCM di awal rumpun.</p>
  <h4>Keterkaitan</h4><p>Strategi ke eksekusi. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Melindungi PM dari Reaktif</h3></summary>
  <p><strong>Catatan:</strong> PM tertunda hari ini jadi darurat bulan depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga ketepatan waktu PM.</p>
  <h4>Poin bahasan</h4><p>Toleransi pelaksanaan ±10% interval.</p>
  <h4>Definisi &amp; notasi</h4><p>Pantau kepatuhan PM terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai PM kritis. (2) Jangan geser sembarangan.</p>
  <h4>Contoh &amp; latihan</h4><p>PM 30 hari berjendela ±3 hari. Latihan: toleransi PM 90 hari (kunci: ±9 hari).</p>
  <h4>Batas Cakupan</h4><p>Rumus kepatuhan PM di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Keandalan jangka panjang. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Tindak Lanjut Temuan PdM</h3></summary>
  <p><strong>Catatan:</strong> Jembatan deteksi dini ke eksekusi terjadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Alarm PdM jadi WO sebelum rusak.</p>
  <h4>Poin bahasan</h4><p>Alarm -> WO -> plan/kit -> W+1 -> verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode sumber WO 'PdM'.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rencanakan segera. (2) Jadwalkan aman. (3) Verifikasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Menangkap spalling dini menghilangkan risiko henti mendadak. Latihan: buku bahas loop CBM/PdM (kunci: Buku 27).</p>
  <h4>Batas Cakupan</h4><p>Transisi Putaran 2.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Buku 27. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Kalender Tahunan Outage dan PM</h3></summary>
  <p><strong>Catatan:</strong> Meratakan beban 12 bulan ke depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hindari bentrok dua outage besar.</p>
  <h4>Poin bahasan</h4><p>Jeda min 2 minggu antar kerja besar kru sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Bagikan ke gudang lebih awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai musim puncak. (2) Sebar outage di luar puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Gudang dapat peringatan 3 bulan untuk part impor. Latihan: manfaat bagi gudang (kunci: waktu pesan part lead time panjang).</p>
  <h4>Batas Cakupan</h4><p>TA besar di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Buku 28. Sumber: Gulati (2020), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Planner Penjaga Pengetahuan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan memori teknis aset pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pengetahuan senior hidup di SJP CMMS.</p>
  <h4>Poin bahasan</h4><p>Tambahkan tips lapangan baru tiap bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Wawancarai teknisi senior sebelum pensiun.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis trik bongkar di SJP. (2) Verifikasi kru baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelatihan teknisi baru menjadi 2x lebih cepat. Latihan: aset tak berwujud yang dijaga planner (kunci: memori teknis aset).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17.</p>
  <h4>Keterkaitan</h4><p>Nilai strategis jangka panjang. Sumber: Palmer (2019), Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis dan Transisi</h2></summary>
<p><strong>Catatan:</strong> Merangkum Buku 26 dan membuka Buku 27 serta 28.</p>
  <details>
  <summary><h3>A. Peta Konsep Terpadu Buku 26</h3></summary>
  <p><strong>Catatan:</strong> 6 prinsip planning, 6 scheduling, kitting, eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat alur Bab 1-17 utuh.</p>
  <h4>Poin bahasan</h4><p>WO -> Scoping -> Plan/SJP -> Kit/RTS -> W+1 -> Eksekusi -> Feedback.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiap tahap menaikkan WT.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan planner. (2) Tegakkan RTS. (3) Tutup loop feedback.</p>
  <h4>Contoh &amp; latihan</h4><p>Beralih dari antrian panik ke eksekusi tenang. Latihan: 2 rujukan utama Buku 26 (kunci: Palmer 2019 & Gulati 2020).</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah teori baru.</p>
  <h4>Keterkaitan</h4><p>Sintesis menyeluruh. Sumber: Palmer (2019); Gulati (2020).</p>
  </details>
  <details>
  <summary><h3>B. Jembatan ke Buku 25 (KPI)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keberhasilan dengan metrik kepatuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui rujukan rumus KPI.</p>
  <h4>Poin bahasan</h4><p>Schedule compliance, PM compliance, WT.</p>
  <h4>Definisi &amp; notasi</h4><p>Pakai data log Bab 5, 6, 10.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekap mingguan. (2) Lapor di Buku 25.</p>
  <h4>Contoh &amp; latihan</h4><p>KPI berbasis data mendorong diskusi solusi. Latihan: buku bahas KPI jadwal (kunci: Buku 25).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Rujukan balik satu rumpun. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan ke Buku 27 (CBM)</h3></summary>
  <p><strong>Catatan:</strong> Menutup loop PdM ke WO terjadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami integrasi alarm CBM.</p>
  <h4>Poin bahasan</h4><p>Deteksi -> Data -> Trigger -> Analisis -> WO -> Aksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Planning jadi mesin eksekusi CBM.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terima alarm. (2) Rencanakan WO. (3) Verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mayoritas rusak diperbaiki sebelum henti mendadak. Latihan: langkah sesudah analisis CBM (kunci: WO & aksi terencana).</p>
  <h4>Batas Cakupan</h4><p>Kelanjutan satu rumpun.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Putaran 2. Sumber: Palmer (2019), Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku 28 (Turnaround)</h3></summary>
  <p><strong>Catatan:</strong> Skala naik dari outage <=48 j ke TA besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Beda kompleksitas pengelolaan.</p>
  <h4>Poin bahasan</h4><p>Buku 28: CPM, kontraktor masal, PSSR.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip scope freeze tetap berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kuasai outage pendek dulu. (2) Eskalasi ke TA besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Rapi harian mempermudah TA sukses. Latihan: buku bahas TA plant besar (kunci: Buku 28).</p>
  <h4>Batas Cakupan</h4><p>Kelanjutan satu rumpun.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Putaran 3. Sumber: Palmer (2019), Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi akhir kemampuan planning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siap membangun langkah pertama.</p>
  <h4>Poin bahasan</h4><p>Hitung WT & backlog, job plan, kitting, rapat W+1.</p>
  <h4>Definisi &amp; notasi</h4><p>Lindungi planner dan hanya jadwal RTS.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Mulai 10 aset kritis. (2) 1 rak staging. (3) Rapat W+1 minggu depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah kecil memangkas lembur darurat segera. Latihan: 3 syarat sebelum jadwal WO (kunci: job plan, kit lengkap, window operasi).</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 26.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Buku 26. Sumber: Palmer (2019); Gulati (2020).</p>
  </details>
</details>


<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Palmer, R. D. (Doc). (2019).</strong> <em>Maintenance Planning and Scheduling Handbook</em> (4th ed.). New York, NY: McGraw-Hill Education. ISBN <code>978-1-260-13528-2</code>. <a href="https://www.mheducation.com/highered/mhp/product/maintenance-planning-scheduling-handbook-4th-edition.html">https://www.mheducation.com/highered/mhp/product/maintenance-planning-scheduling-handbook-4th-edition.html</a></li>
  <li><strong>Gulati, R. (2020).</strong> <em>Maintenance and Reliability Best Practices</em> (3rd ed.). South Norwalk, CT: Industrial Press. ISBN <code>978-0-8311-3647-5</code>. <a href="https://books.google.com/books/about/Maintenance_and_Reliability_Best_Practic.html?id=Uqw0yAEACAAJ">https://books.google.com/books/about/Maintenance_and_Reliability_Best_Practic.html?id=Uqw0yAEACAAJ</a></li>
</ol>

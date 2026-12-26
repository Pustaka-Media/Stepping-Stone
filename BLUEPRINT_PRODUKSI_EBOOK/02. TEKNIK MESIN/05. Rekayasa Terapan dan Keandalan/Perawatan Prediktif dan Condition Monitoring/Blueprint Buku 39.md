<h1>Alarm yang Waras: Manajemen Data dan Threshold</h1>

<h2>Daftar Bab Buku 39</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 05. Rekayasa Terapan dan Keandalan | Rumpun Perawatan Prediktif dan Condition Monitoring | Blueprint Buku 39.md</p>
<p><strong>Batas Cakupan:</strong> Alarm dan data management PDM: aturan alarm di atas ambang dari Buku 33 (delay, histeresis, deduplikasi); alarm rationalization; pengurangan false positive; validasi data dan kualitas; integrasi CM–CMMS–ERP; dashboard trending; audit program. Zona dan ambang getaran mengikuti Buku 33; integrasi CMMS mengikuti Buku 24. TIDAK membahas alarm management di BPCS (milik rumpun PLC, SCADA, dan Otomasi Pabrik), tidak membahas data science dan machine learning (di luar cakupan seri ini), dan tidak membahas statistik dasar (milik bidang 01 MATEMATIKA — rumpun Statistika).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> ISO 13374-1:2003 &amp; ISO 13374-2:2007. <em>Condition monitoring and diagnostics of machines &mdash; Data processing, communication and presentation</em> (General guidelines &amp; Data-processing requirements, 6 blok fungsional).</li>
  <li><strong>[S2]</strong> ANSI/ISA-18.2-2016 / IEC 62682:2022. <em>Management of Alarm Systems for the Process Industries</em> (adaptasi siklus hidup alarm, rasionalisasi, <em>on-delay</em>, <em>deadband</em>, <em>shelving</em>, dan metrik kinerja ke ranah PdM/CM).</li>
  <li><strong>[S3]</strong> ISO 20816-3:2022. <em>Mechanical vibration &mdash; Measurement and evaluation of machine vibration &mdash; Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min</em>.</li>
  <li><strong>[S4]</strong> Mobley, R. K. (2002). <em>An Introduction to Predictive Maintenance</em> (2nd ed.). Butterworth-Heinemann, ISBN <code>978-0-7506-7531-4</code>; serta <em>SMRP Best Practices Metrics &amp; BoK &mdash; Pilar 5</em> (2024, <code>smrp.org</code>).</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Masalah Alarm Fatigue dan Arsitektur Data PdM</h2></summary>
<p><strong>Catatan:</strong> Memetakan mengapa sistem peringatan perawatan prediktif kerap gagal akibat banjir alarm palsu dan bagaimana struktur ISO 13374 mengaturnya.</p>
  <details>
  <summary><h3>A. Mengapa Alarm PdM Gagal Sebelum Mesin Rusak</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola alarm fatigue pada tim keandalan akibat ambang batas asal pasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beban tinjauan alarm per analis dan mengenali gejala alarm fatigue [S1, Bab 1; S2].</p>
  <h4>Poin bahasan</h4>
  <p>Ketika ratusan sensor getaran, suhu, dan arus mengirim peringatan tanpa filter, analis berhenti membaca notifikasi dan membiarkan kerusakan nyata lolos [S2]. Gejala utamanya adalah waktu tanggap memanjang, alarm dibiarkan menumpuk (stale), dan notifikasi diabaikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio alarm per analis $R_a = N_{\text{alarm}} / N_{\text{analis}}$ per shift atau per hari [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung beban rata-rata harian dan bandingkan dengan kapasitas telaah efektif (umumnya $10\text{–}15$ alarm/analis/hari untuk investigasi menyeluruh) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik semen dengan 120 sensor memunculkan 60 alarm/hari untuk 2 analis, sehingga beban mencapai $60/2 = 30$ alarm/analis/hari ($2\times$ batas ideal 15) [S2]. Latihan: bila 3 analis menangani 90 alarm/hari, berapa beban per analis dan kelebihannya atas batas 15? (jawaban: $30$ alarm/analis/hari; kelebihan $15$ alarm atau $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Fokus pada alarm perawatan prediktif (PdM/CM), bukan alarm operator BPCS/SCADA ruang kontrol (rumpun PLC, SCADA, dan Otomasi Pabrik).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan ambang getaran dasar Buku 33 dan arsitektur CMMS Buku 24 [S1, S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap makin banyak notifikasi email otomatis berarti program monitoring makin canggih.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Alarm, Peringatan (Alert), dan Log Peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan tiga kelas notifikasi agar hanya kondisi yang menuntut aksi nyata yang berbunyi sebagai alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah data mentah ke kelas Event, Alert, dan Alarm serta menghitung proporsi masing-masing [S2, Klausul 9].</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai prinsip ANSI/ISA-18.2 / IEC 62682 yang diadaptasi ke PdM, <strong>Alarm</strong> wajib memiliki tindakan jelas dan batas waktu tanggap; <strong>Alert/Diagnostic</strong> bersifat informasional bagi analis; <strong>Event/Log</strong> hanya arsip status normal [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi alarm layak $= N_{\text{alarm\_beraksi}} / N_{\text{total\_notif}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji 3 syarat: (1) abnormal? (2) butuh aksi? (3) ada konsekuensi bila diabaikan? Bila satu saja tidak terpenuhi, turunkan menjadi <em>Alert</em> atau <em>Event</em> [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 200 notifikasi mingguan pada sistem pompa, hanya 24 yang menuntut <em>work order</em> ($24/200 = 12\%$ alarm sah), 76 adalah <em>Alert</em>, dan 100 hanya <em>Event</em> [S2]. Latihan: bila 45 dari 150 notifikasi memenuhi ketiga syarat alarm, hitung persentase alarm sah dan jumlah yang harus diturunkan kelasnya (jawaban: $30\%$ sah; $105$ notifikasi diturunkan kelasnya).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas pemrograman logika alarm di PLC/DCS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar rasionalisasi Bab 4 dan matriks prioritas Bab 5 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan status <em>pump start/stop</em> rutin sebagai alarm prioritas tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Enam Blok Pemrosesan Data ISO 13374-2</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan peran aturan alarm di dalam arsitektur data standar internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan alur data sensor hingga rekomendasi CMMS menggunakan 6 blok ISO 13374-2 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>ISO 13374-2 membagi sistem CM menjadi 6 blok: (1) Data Acquisition (DA), (2) Data Manipulation (DM), (3) State Detection (SD), (4) Health Assessment (HA), (5) Prognostic Assessment (PA), dan (6) Advisory Generation (AG) [S1]. Aturan ambang dan histeresis bekerja terutama di blok SD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Latensi total sistem $T_{\text{tot}} = T_{\text{DA}} + T_{\text{DM}} + T_{\text{SD}} + T_{\text{HA}} + T_{\text{AG}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap blok menyimpan metadata waktu sinkron (timestamp UTC) agar urutan sebab-akibat tidak terbalik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika akuisisi sensor $T_{\text{DA}} = 10$ menit, olah FFT $2$ menit, deteksi ambang $1$ menit, asesmen $15$ menit, dan tiket CMMS $2$ menit, maka $T_{\text{tot}} = 30$ menit ($0{,}5$ jam) [S1]. Latihan: hitung $T_{\text{tot}}$ bila $T_{\text{DA}} = 60$ menit dan blok lain total $12$ menit (jawaban: $72$ menit).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas desain perangkat keras sensor atau kabel (milik Buku 40).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka seluruh bab pengolahan data (Bab 2–12) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur logika <em>dashboard</em> tampilan langsung ke dalam firmware akuisisi sensor tanpa pemisahan blok.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan Ranah: PdM Alarm vs BPCS/DCS Alarm</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas tanggung jawab antara sistem keselamatan proses dan sistem pemantauan kesehatan aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan target waktu tanggap dan pemilik tindakan untuk alarm PdM dibanding BPCS [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Alarm BPCS menangani keselamatan proses detik-ke-menit oleh operator ruang kontrol, sedangkan alarm PdM menangani degradasi aset jam-ke-minggu oleh <em>Reliability Engineer</em> dan <em>Planner</em> [S2, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio waktu tanggap $= T_{\text{PdM}} / T_{\text{BPCS}}$ (umumnya puluhan hingga ribuan kali lebih longgar) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan arahkan alarm <em>trend</em> getaran bulanan langsung ke layar HMI operator panel kecuali melewati batas kerusakan parah (Zona D) [S3, S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Batas trip suhu bantalan BPCS memerlukan respons $5$ menit, sedangkan alarm tren vibrasi PdM membutuhkan <em>work order</em> dalam $72$ jam ($4.320$ menit), rasio $4.320/5 = 864\times$ [S2, S3]. Latihan: bandingkan respons PdM $48$ jam ($2.880$ menit) terhadap respons BPCS $10$ menit (jawaban: rasio $288\times$).</p>
  <h4>Batas cakupan</h4>
  <p>Buku ini hanya mengelola alarm PdM/CM di luar loop kendali BPCS.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah benturan tanggung jawab dengan tim otomasi proses (Buku 33 &amp; rumpun SCADA).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim alarm <em>bearing defect</em> frekuensi tinggi ke sirene darurat ruang kontrol.</p>
  </details>
  <details>
  <summary><h3>E. Memetakan Alur Nilai Data CM ke Keputusan Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa besar data mentah yang benar-benar berubah menjadi tindakan pencegahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi konversi data CM menjadi tiket kerja terencana [S4, Pilar 5].</p>
  <h4>Poin bahasan</h4>
  <p>Data mentah hanya bernilai ketika berhasil memicu deteksi anomali valid dan berubah menjadi <em>work order</em> terencana yang menutup risiko <em>downtime</em> [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio konversi valid $C_v = N_{\text{WO\_valid}} / N_{\text{alarm\_aktif}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak setiap alarm berstatus <em>acknowledged</em>: berapa yang berujung tiket kerja benar (<em>true positive</em>), dan berapa yang ditutup sebagai <em>false alarm</em> [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 1 bulan muncul 50 alarm aktif; 32 ditindaklanjuti menjadi WO sah dan 18 ternyata gangguan sinyal, maka $C_v = 32/50 = 64\%$ [S4]. Latihan: bila bulan berikutnya 42 dari 50 alarm menjadi WO sah, hitung $C_v$ dan kenaikan poin persentasenya (jawaban: $84\%$; naik $+20$ poin persentase).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas perhitungan ROI penuh program PdM (milik Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metrik pengantar menuju KPI audit Bab 16 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur keberhasilan tim CM dari terabyte data tersimpan tanpa memantau jumlah temuan tertangani.</p>
  </details>
  <details>
  <summary><h3>F. Navigasi Buku 39 dalam Rumpun Condition Monitoring</h3></summary>
  <p><strong>Catatan:</strong> Menautkan cakupan Buku 39 dengan buku tetangga Buku 33, Buku 40, Buku 41, dan Buku 24.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan kebutuhan spesifik lintas buku dalam rumpun CM secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 33 menetapkan ambang fisik getaran (ISO 20816-3); Buku 40 membahas perangkat sensor &amp; kalibrasi; Buku 39 fokus pada aturan alarm digital, kualitas data, rasionalisasi, dan integrasi CMMS; Buku 41 menghitung ROI bisnis [S1, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan lintas seri: $4$ buku inti dengan pembagian tanggung jawab $100\%$ saling melengkapi tanpa tumpang tindih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk Buku 33 saat menentukan angka mm/s RMS dasar, lalu gunakan Buku 39 saat menambahkan <em>on-delay</em>, histeresis, dan aturan <em>deduplication</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim membaca 4 buku CM dalam 12 minggu dengan bobot 3 minggu/buku ($3/12 = 25\%$ per buku) [S4]. Latihan: jika fokus audit data &amp; alarm diberi bobot $40\%$ dari program pelatihan 20 jam, berapa jam dialokasikan untuk Buku 39? (jawaban: $8$ jam).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas statistik inferensial dasar (Bidang 01 Matematika) atau <em>machine learning</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin batas cakupan dengan Buku 24, 33, 40, dan 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang tabel teori FFT atau konstruksi akselerometer di dalam buku manajemen alarm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ambang Batas Dasar dan Penyesuaian Dinamis</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan zona getaran ISO 20816-3 serta parameter proses menjadi ambang Alert dan Danger yang tahan variasi beban.</p>
  <details>
  <summary><h3>A. Mengambil Ambang Awal dari ISO 20816-3:2022</h3></summary>
  <p><strong>Catatan:</strong> Memakai batas kecepatan RMS mm/s sesuai kelompok mesin dan jenis fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas Zona B/C dan C/D pada mesin industri di atas 15 kW [S3].</p>
  <h4>Poin bahasan</h4>
  <p>ISO 20816-3:2022 membagi mesin industri (&gt;15 kW, 120–30.000 rpm) menjadi Group 1 (besar &gt;300 kW) dan Group 2 (menengah 15–300 kW) pada fondasi kaku (<em>rigid</em>) atau fleksibel (<em>flexible</em>) [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas Group 2 <em>rigid</em>: A/B $= 1{,}4$, B/C $= 2{,}8$, C/D $= 4{,}5$ mm/s RMS; Group 1 <em>rigid</em>: $2{,}3 / 4{,}5 / 7{,}1$ mm/s RMS [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan <em>Alert</em> (Warning) pada batas B/C dan <em>Danger</em> (Alarm Kritis) pada batas C/D untuk langkah awal sebelum data <em>baseline</em> terkumpul [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pompa motor 75 kW (Group 2, <em>rigid</em>) diukur $3{,}4$ mm/s RMS: masuk Zona C ($2{,}8 &lt; 3{,}4 &lt; 4{,}5$), yakni $21{,}4\%$ di atas batas <em>Alert</em> $2{,}8$ mm/s [S3]. Latihan: klasifikasikan motor 500 kW (<em>Group 1, rigid</em>) pada $5{,}4$ mm/s RMS dan hitung selisih terhadap batas B/C ($4{,}5$) (jawaban: Zona C; $+0{,}9$ mm/s atau $+20\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Teori pengukuran dan arah sumbu sensor mengacu pada Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas ISO 20816-3 ke aturan alarm digital Bab 3 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu angka $4{,}5$ mm/s untuk semua pompa, kipas, dan turbin tanpa melihat kelompok maupun fondasi.</p>
  </details>
  <details>
  <summary><h3>B. Ambang Berbasis Baseline Statistik (Mean + k·SD)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan ambang secara objektif dari histori operasi sehat masing-masing mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang <em>Alert</em> dan <em>Danger</em> dari nilai rata-rata dan simpangan baku <em>baseline</em> [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Mesin sehat sering bergetar jauh di bawah batas ISO (misal $0{,}8$ mm/s). Menunggu hingga $2{,}8$ mm/s berarti membiarkan getaran melonjak $3{,}5\times$ sebelum terdeteksi [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{alert}} = \mu + 3\sigma$; $T_{\text{danger}} = \mu + 6\sigma$ (dibatasi agar tidak melebihi batas ISO/OEM) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan minimal 30 sampel kondisi stabil sehat sebelum menghitung $\mu$ dan $\sigma$ [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pompa dengan $\mu = 0{,}80$ mm/s dan $\sigma = 0{,}15$ mm/s, maka $T_{\text{alert}} = 0{,}80 + 3(0{,}15) = 1{,}25$ mm/s dan $T_{\text{danger}} = 0{,}80 + 6(0{,}15) = 1{,}70$ mm/s [S4]. Latihan: hitung $T_{\text{alert}}$ dan $T_{\text{danger}}$ bila $\mu = 1{,}10$ mm/s dan $\sigma = 0{,}20$ mm/s (jawaban: $1{,}70$ dan $2{,}30$ mm/s).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas uji normalitas lanjutan (milik Bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai hasil <em>baseline</em> sebagai masukan aturan <em>deadband</em> Bab 3 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\mu$ dan $\sigma$ dari data yang sudah tercampur periode kerusakan berat.</p>
  </details>
  <details>
  <summary><h3>C. Ambang Relatif terhadap Persentase Kenaikan Baseline</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan kenaikan persentase (misal $+50\%$ dan $+100\%$) untuk deteksi dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang ganda (<em>absolute</em> vs <em>relative</em>) dan memilih nilai yang paling sensitif aman [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan persentase berguna saat data sebaran $\sigma$ terlalu sempit sehingga memicu alarm akibat perubahan kecil [S4]. Kombinasikan batas relatif dan absolut: aktifkan mana yang tercapai lebih dulu dengan batas bawah minimum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{rel}} = \mu \times (1 + p/100)$ dengan $p = 50\%$ (<em>Alert</em>) atau $100\%$ (<em>Danger</em>) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan lantai minimum (<em>floor</em>) misal $+0{,}5$ mm/s agar mesin yang sangat halus ($0{,}2$ mm/s) tidak memicu alarm di $0{,}3$ mm/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mu = 1{,}20$ mm/s, kenaikan $+50\%$ memberi $1{,}80$ mm/s dan $+100\%$ memberi $2{,}40$ mm/s — masih lebih dini dari batas ISO Zona C ($2{,}8$ mm/s) [S3, S4]. Latihan: hitung ambang $+50\%$ dan $+100\%$ untuk $\mu = 1{,}60$ mm/s (jawaban: $2{,}40$ dan $3{,}20$ mm/s).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan batas keselamatan absolut dari OEM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembandingan metode Bab 2.B dan 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan $+100\%$ pada mesin yang sudah beroperasi di dekat batas Zona C ($2{,}5 \to 5{,}0$ mm/s, sudah melewati Zona D).</p>
  </details>
  <details>
  <summary><h3>D. Ambang Multi-Kondisi Berdasarkan Beban dan Putaran</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan batas alarm untuk variasi kecepatan VFD atau beban produksi tinggi/rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel ambang tersegmentasi menurut rezim operasi mesin [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pompa atau kompresor berpenggerak VFD menghasilkan getaran dan arus berbeda antara beban $50\%$ dan $100\%$. Satu ambang tunggal pasti memicu <em>false positive</em> di beban puncak atau buta di beban rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian segmen contoh: <em>Low</em> ($&lt;60\%$ beban), <em>Nominal</em> ($60\text{–}90\%$), dan <em>High</em> ($&gt;90\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaitkan <em>tag</em> kecepatan/beban dari sistem kontrol (read-only) sebagai pemilih baris tabel ambang secara otomatis [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika batas <em>Alert</em> beban rendah $1{,}5$ mm/s dan beban puncak $2{,}6$ mm/s, getaran $2{,}2$ mm/s pada beban $95\%$ berstatus normal ($84{,}6\%$ ambang), sedangkan di beban $50\%$ berarti $46{,}7\%$ lewat batas [S4]. Latihan: bila beban normal $2{,}0$ mm/s ($+20\%$ di beban tinggi), berapa ambang beban tinggi? (jawaban: $2{,}4$ mm/s).</p>
  <h4>Batas cakupan</h4>
  <p>Hanya membaca tag beban secara pasif (<em>read-only</em>); tidak mengirim perintah balik ke VFD.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan <em>operating-state suppression</em> di Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan alarm sama sekali pada mesin VFD karena sering berbunyi saat putaran naik.</p>
  </details>
  <details>
  <summary><h3>E. Peninjauan Ulang Ambang Pasca-Overhaul</h3></summary>
  <p><strong>Catatan:</strong> Mengatur prosedur kalibrasi ulang <em>baseline</em> setelah penggantian bantalan atau modifikasi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah ambang lama masih berlaku pasca-perbaikan besar [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setelah <em>overhaul</em> atau <em>re-alignment</em>, nilai <em>baseline</em> getaran normalnya turun tajam; memakai ambang lama yang tinggi menyembunyikan degradasi awal siklus hidup baru [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih pergeseran $\Delta\mu = (\mu_{\text{baru}} - \mu_{\text{lama}}) / \mu_{\text{lama}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan masa pengumpulan <em>baseline</em> ulang selama 14–30 hari operasi stabil setelah <em>run-in</em> selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah <em>re-alignment</em>, rata-rata getaran turun dari $2{,}2$ mm/s menjadi $0{,}9$ mm/s ($\Delta\mu = -59{,}1\%$); ambang <em>Alert</em> baru $+50\%$ diset ke $1{,}35$ mm/s alih-alih $3{,}3$ mm/s [S4]. Latihan: bila $\mu$ turun dari $1{,}8$ ke $1{,}0$ mm/s, hitung $\Delta\mu$ dan ambang <em>Alert</em> baru ($+50\%$) (jawaban: $-44{,}4\%$; $1{,}5$ mm/s).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas prosedur teknis <em>alignment</em> atau <em>balancing</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan siklus <em>Management of Change</em> (MoC) Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpan <em>baseline</em> baru pada jam pertama <em>start-up</em> saat bantalan belum stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Aturan Anti-Ribut: Delay, Histeresis, dan Deduplikasi</h2></summary>
<p><strong>Catatan:</strong> Menerapkan filter teknis pada lapisan deteksi kondisi agar lonjakan sesaat dan sinyal bergetar di sekitar ambang tidak membanjiri analis.</p>
  <details>
  <summary><h3>A. On-Delay dan Off-Delay untuk Menapis Lonjakan Sesaat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lonjakan proses singkat dari kerusakan mekanis yang menetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menetapkan nilai <em>on-delay</em> serta <em>off-delay</em> yang tidak mengorbankan waktu deteksi [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Getaran atau suhu dapat melonjak singkat saat <em>water hammer</em> atau <em>valve switching</em>. <strong>On-delay</strong> menahan alarm hingga nilai melewati ambang selama durasi $t_{\text{on}}$ berturut-turut; <strong>off-delay</strong> memastikan sinyal benar-benar kembali normal selama $t_{\text{off}}$ sebelum alarm ditutup [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai awal praktis ANSI/ISA-18.2: tekanan $15\text{ s}$, aliran $15\text{ s}$, suhu $60\text{ s}$, level $60\text{ s}$ (untuk PdM vibrasi: $2\text{–}3$ sampel berurutan) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan $t_{\text{on}}$ jauh lebih kecil dari <em>P–F interval</em> (umumnya $t_{\text{on}} &lt; 1\%$ dari $P\text{–}F$) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor suhu bantalan (<em>sampling</em> 10 detik) memakai <em>on-delay</em> $60$ detik ($6$ sampel berturut-turut). Jika terjadi 2 lonjakan sesaat masing-masing $20$ detik dalam 1 jam, alarm palsu tersaring $100\%$ ($0$ alarm aktif) [S2]. Latihan: berapa sampel berurutan yang diperlukan untuk <em>on-delay</em> $120$ detik pada <em>sampling</em> $15$ detik? (jawaban: $8$ sampel).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menyarankan <em>delay</em> panjang untuk membiarkan lonjakan <em>Zone D</em> yang berbahaya.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan <em>deadband</em> (Bab 3.B) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <em>on-delay</em> 24 jam pada sensor suhu sehingga bantalan sempat terbakar sebelum alarm aktif.</p>
  </details>
  <details>
  <summary><h3>B. Histeresis (Deadband) untuk Mematikan Chattering</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lebar celah <em>return-to-normal</em> agar alarm tidak berkedip nyala-mati di tepi ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang pembersihan (<em>clear setpoint</em>) dari lebar <em>deadband</em> dan derau sinyal [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa histeresis, sinyal yang berosilasi antara $4{,}4$ dan $4{,}6$ mm/s di sekitar ambang $4{,}5$ mm/s akan menyala-mati berulang kali (<em>chattering</em>). ANSI/ISA-18.2 mendefinisikan <em>chattering</em> bila alarm bertransisi $\ge 3$ kali dalam 1 menit [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{clear}} = T_{\text{alarm}} - (\text{DB\%} \times R_{\text{instr}})$ atau $T_{\text{alarm}}(1 - \text{DB\%})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur simpangan derau puncak-ke-puncak saat kondisi stabil; tetapkan lebar <em>deadband</em> sekitar $1{,}5\text{–}2\times$ derau alami (acuan awal ISA: $1\%$ suhu, $2\%$ tekanan, $5\%$ aliran/level) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sensor suhu rentang $0\text{–}200\,^\circ\text{C}$ dengan ambang alarm $80\,^\circ\text{C}$ dan <em>deadband</em> $2\%$ rentang ($4\,^\circ\text{C}$), alarm baru bersih (<em>clear</em>) saat suhu turun ke $\le 76\,^\circ\text{C}$ [S2]. Latihan: hitung $T_{\text{clear}}$ untuk sensor tekanan rentang $0\text{–}10$ bar, ambang $6{,}0$ bar, dan <em>deadband</em> $2\%$ rentang (jawaban: $5{,}8$ bar).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak berlaku untuk sinyal diskrit biner murni (seperti sakelar level on/off tanpa filter).</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi angka <em>chattering</em> pada laporan KPI Bab 16 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan <em>deadband</em> $20\%$ sehingga alarm tetap menyala berminggu-minggu meski mesin sudah diperbaiki normal.</p>
  </details>
  <details>
  <summary><h3>C. Deduplikasi Alarm (Menekan Alarm Ganda dari Satu Penyebab)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa peringatan sensor berdekatan yang berasal dari satu kerusakan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang jendela waktu penggabungan (<em>aggregation window</em>) dan menghitung persen reduksi tiket [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Satu bantalan motor yang rusak dapat membunyikan 4 alarm sekaligus: getaran aksial, getaran horizontal, amplop <em>envelope</em>, dan suhu rumah bantalan. Tanpa <strong>deduplikasi</strong>, sistem mengirim 4 tiket terpisah untuk 1 perbaikan [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio deduplikasi $= (N_{\text{mentah}} - N_{\text{unik}}) / N_{\text{mentah}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan berdasarkan `Parent Asset ID` dalam jendela waktu misal $30$ menit; tampilkan 1 alarm induk berisi daftar <em>child tags</em> pendukung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu kejadian <em>bearing overheat</em> memicu 5 alarm sensor dalam 18 menit; setelah deduplikasi hanya 1 tiket utama terbit (reduksi $4/5 = 80\%$ tiket berulang) [S2]. Latihan: jika 36 alarm mentah pada pompa digabung menjadi 9 tiket induk, hitung rasio deduplikasinya (jawaban: $75\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak boleh menyembunyikan alarm keselamatan independen (misal kebocoran gas) ke dalam tiket getaran.</p>
  <h4>Keterkaitan</h4>
  <p>Melancarkan pembuatan <em>work order</em> bersih di CMMS (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus riwayat <em>child alarms</em> sepenuhnya sehingga analis kehilangan bukti spektral pendukung.</p>
  </details>
  <details>
  <summary><h3>D. State-Based Suppression (Start-Up, Stop, dan Standby)</h3></summary>
  <p><strong>Catatan:</strong> Menekan alarm sementara saat mesin sedang transisi atau mati terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun aturan <em>suppression</em> otomatis berdasarkan status <em>running</em> dan menghitung jam sunyi aman [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Saat <em>start-up</em> atau <em>coast-down</em>, poros melewati frekuensi resonansi sehingga getaran melonjak normal sementara. Tanpa <strong>suppression berbasis status</strong>, setiap siklus <em>start/stop</em> menciptakan banjir alarm palsu [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh syarat aktif alarm: `RPM &gt; 90% nominal AND Running &gt; 120 s` [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat seluruh periode <em>suppressed</em> di log audit dan beri batas waktu otomatis (<em>auto-restore</em>) agar tidak tertinggal mati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika motor pompa melakukan 4 kali <em>start/stop</em> per minggu dan tiap transisi memicu 2 alarm palsu, aturan <em>suppression</em> $2$ menit menghemat $4 \times 2 \times 52 = 416$ alarm palsu/tahun [S2]. Latihan: bila 6 kipas <em>start/stop</em> harian masing-masing memicu 1 alarm palsu, berapa alarm palsu dicegah per 30 hari? (jawaban: $180$ alarm).</p>
  <h4>Batas cakupan</h4>
  <p>Harus tetap mengizinkan alarm <em>hardware fault</em> (misal sensor putus) tampil sebagai <em>Alert</em> pemeliharaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen penting <em>Alarm Philosophy</em> Bab 4 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <em>shelving</em> manual tanpa tanggal kedaluwarsa sehingga pompa berjalan tanpa proteksi berbulan-bulan.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi dan Pembersihan Bad Actor Alarms</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi 10 alarm paling berisik menggunakan analisis Pareto bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pangsa <em>Top 10 Bad Actors</em> dan memprioritaskan perbaikan aturan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Dalam sistem yang belum tertata, sebagian kecil sensor bermasalah (biasanya 10 <em>tag</em> teratas) kerap menghasilkan lebih dari separuh seluruh notifikasi pabrik [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangsa Top 10 $= (\sum_{i=1}^{10} N_i / N_{\text{total}}) \times 100\%$ (target sehat $\le 5\%$ per <em>tag</em> atau total terkendali) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik log 30 hari → urutkan <em>tag</em> terbanyak → periksa penyebab fisik/sensor/ambang → terapkan perbaikan permanen [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 400 alarm bulanan, 10 <em>tag</em> teratas menyumbang 240 kejadian ($60\%$ total beban); memperbaiki 10 <em>tag</em> tersebut langsung memangkas alarm pabrik menjadi $160$/bulan [S2]. Latihan: bila 10 <em>tag</em> teratas menyumbang 135 dari 300 alarm, hitung pangsa <em>Top 10</em> dan sisa alarm setelah ditangani (jawaban: $45\%$; sisa $165$ alarm).</p>
  <h4>Batas cakupan</h4>
  <p>Memperbaiki <em>bad actor</em> bukan berarti mematikan sensor — harus melalui verifikasi akar masalah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi agenda tetap rapat tinjauan bulanan Bab 16 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan ambang batas terus-menerus untuk membungkam <em>bad actor</em> tanpa memeriksa apakah sensornya longgar.</p>
  </details>
  <details>
  <summary><h3>F. Latihan Terpadu: Merancang Paket Filter untuk Satu Pompa</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan ambang, <em>delay</em>, <em>deadband</em>, dan <em>state suppression</em> menjadi satu lembar spesifikasi siap unggah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi konsistensi keempat parameter filter pada simulasi derau sinyal [S1, S2, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan alarm yang baik harus diuji terhadap tiga skenario: (1) lonjakan sesaat <em>start-up</em>, (2) osilasi derau tepi ambang, dan (3) kenaikan degradasi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian filter: `State Gate` $\to$ `Setpoint` $\to$ `On-Delay` $\to$ `Deadband` $\to$ `Deduplication` [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simulasikan deret waktu 1 jam berisi gangguan tiruan sebelum merilis aturan baru ke sistem produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu paket filter (<em>Alert</em> $2{,}8$ mm/s, <em>DB</em> $0{,}2$ mm/s, <em>delay</em> $3$ sampel, <em>start-up</em> $120$ s) diuji pada 50 kejadian tiruan: menahan 35 gangguan semu dan meloloskan 15 gangguan nyata ($100\%$ <em>recall</em>, $0\%$ <em>false positive</em>) [S2]. Latihan: jika aturan lama meloloskan 12 gangguan semu dari 35, hitung persen penurunannya oleh paket baru (jawaban: $12/12 = 100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengulas skrip kode PLC; konfigurasi dilakukan di perangkat lunak CM.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan praktis menuju lokakarya rasionalisasi Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan semua filter baru serentak di 100 mesin tanpa uji simulasi pada 1 sistem percontohan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Filosofi dan Rasionalisasi Alarm PdM</h2></summary>
<p><strong>Catatan:</strong> Membangun dokumen Alarm Philosophy dan menjalankan tinjauan rasionalisasi terstruktur untuk seluruh tag CM.</p>
  <details>
  <summary><h3>A. Menyusun Dokumen Alarm Philosophy PdM</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan main tunggal terkait definisi, prioritas, dan tanggung jawab alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan target numerik dan tata kelola <em>Alarm Philosophy</em> sesuai ISA-18.2 [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa dokumen filosofi tertulis, setiap engineer memasang ambang dan prioritas berdasarkan selera pribadi [S2]. Filosofi memuat definisi kelas, matriks prioritas, target KPI, serta prosedur perubahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target distribusi prioritas acuan ISA-18.2: Rendah $\approx 80\%$, Menengah $\approx 15\%$, Tinggi $\approx 5\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau dan sahkan dokumen oleh Manajer Keandalan, Manajer Produksi, dan <em>Planner</em> sebelum memulai rasionalisasi [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 200 alarm terasionalisasi, target sehatnya adalah $160$ Rendah, $30$ Menengah, dan $10$ Tinggi [S2]. Latihan: hitung pembagian ideal untuk 120 alarm memakai rasio 80/15/5 (jawaban: $96$ Rendah, $18$ Menengah, $6$ Tinggi).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menyalin langsung tabel waktu tanggap operator BPCS ke dokumen PdM.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan seluruh Bab 4–6 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dokumen filosofi terlalu panjang tanpa matriks prioritas operasional.</p>
  </details>
  <details>
  <summary><h3>B. Tahapan Lokakarya Rasionalisasi per Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan evaluasi sistematis untuk tiap tag alarm aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan waktu lokakarya rasionalisasi untuk satu unit pabrik [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Rasionalisasi menanyakan 6 hal untuk tiap <em>tag</em>: penyebab, konsekuensi, aksi terdefinisi, waktu tanggap, ambang/delay, dan status prioritas [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan rata-rata tim terlatih: $15\text{–}20$ <em>tag</em> per jam efektif lokakarya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar kerja <em>Master Alarm Database</em> (MADB) sehingga keputusan langsung terdokumentasi [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Merasionalisasi 180 <em>tag</em> CM pada kecepatan 15 <em>tag</em>/jam membutuhkan $180/15 = 12$ jam rapat (4 sesi @3 jam) [S2]. Latihan: berapa sesi @2,5 jam yang diperlukan untuk 150 <em>tag</em> pada kecepatan 20 <em>tag</em>/jam? (jawaban: $7{,}5$ jam $= 3$ sesi).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengulas metode RCM penuh (milik Buku 22 &amp; 31).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data <em>tag</em> ke integrasi CMMS Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Merasionalisasi sendirian di meja kerja tanpa konfirmasi mekanik atau operator.</p>
  </details>
  <details>
  <summary><h3>C. Menyingkirkan Alarm Tanpa Aksi (Orphan Alarms)</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan peringatan yang tidak memiliki prosedur tindak lanjut jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase <em>orphan alarms</em> yang layak dihapus atau diturunkan menjadi <em>Alert</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip inti ISA-18.2: setiap alarm wajib memiliki tindakan korektif nyata [S2]. Alarm tanpa pemilik atau tanpa instruksi respons hanya menimbulkan kebisingan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persen eliminasi $= N_{\text{orphan}} / N_{\text{total}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan 'Apa yang harus dilakukan dalam 24–72 jam jika alarm ini menyala?' Bila jawabannya 'tunggu saja', ubah menjadi <em>Event</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit 80 alarm pompa menemukan 28 <em>orphan alarms</em> yang langsung diturunkan kelasnya (pemangkasan beban $28/80 = 35\%$) [S2]. Latihan: jika 18 dari 60 alarm tidak memiliki tindakan jelas, berapa persen penghematannya bila dibersihkan? (jawaban: $30\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Jangan hapus alarm K3 wajib sebelum ada persetujuan tim keselamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menurunkan rasio alarm palsu di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan alarm lama warisan proyek tetap aktif karena 'takut salah menghapus'.</p>
  </details>
  <details>
  <summary><h3>D. Membangun Master Alarm Database (MADB)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga satu sumber kebenaran digital untuk seluruh konfigurasi ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur tingkat keselarasan antara MADB dan konfigurasi aktif di perangkat lunak CM [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Konfigurasi ambang yang diubah langsung di aplikasi tanpa dicatat di MADB menyebabkan penyimpangan dokumentasi (<em>configuration drift</em>) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks sinkronisasi MADB $= N_{\text{cocok}} / N_{\text{total\_tag}} \times 100\%$ (target $\ge 98\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit rekonsiliasi kuartalan antara ekspor SQL/CSV perangkat lunak CM dan tabel MADB [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 250 <em>tag</em> aktif, 235 cocok sempurna dengan MADB, artinya tingkat sinkronisasi baru $235/250 = 94\%$ (selisih $15$ <em>tag</em> perlu diperbarui) [S2]. Latihan: bila 194 dari 200 <em>tag</em> cocok, apakah memenuhi target $\ge 98\%$? (jawaban: $97\% &lt; 98\%$; belum memenuhi).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas arsitektur basis data relasional (milik Bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi <em>Management of Change</em> Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan tabel ambang versi berbeda di laptop pribadi beberapa engineer.</p>
  </details>
  <details>
  <summary><h3>E. Menetapkan Waktu Tanggap dan Pemilik Alarm</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan setiap kelas alarm dengan SLA tindak lanjut yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat kepatuhan waktu tanggap (<em>SLA compliance</em>) tim keandalan [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Alarm yang jelas namun tidak punya pemilik (<em>unassigned</em>) sama berbahayanya dengan tidak memiliki alarm. Tetapkan SLA tegas per tingkat prioritas (misal Tinggi $&lt; 4$ jam, Menengah $&lt; 24$ jam, Rendah $&lt; 7$ hari) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SLA compliance $= N_{\text{tepat\_waktu}} / N_{\text{total\_alarm}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat waktu aktif (`t_open`) hingga waktu evaluasi selesai (`t_ack_action`) di CMMS atau aplikasi CM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bulan ini 27 dari 30 alarm prioritas Menengah dievaluasi dalam $&lt;24$ jam, menghasilkan kepatuhan $27/30 = 90\%$ [S4]. Latihan: bila 14 dari 20 alarm Tinggi ditangani dalam $&lt;4$ jam, hitung SLA compliance-nya (jawaban: $70\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas penganggaran lembur tim.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang dasbor kinerja Bab 13 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan semua alarm wajib ditangani dalam 1 jam tanpa melihat kapasitas kru malam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Mengukur dan Menekan False Positive serta Missed Detection</h2></summary>
<p><strong>Catatan:</strong> Menyeimbangkan sensitivitas deteksi menggunakan matriks konfusi sederhana khusus pemeliharaan prediktif.</p>
  <details>
  <summary><h3>A. Matriks Hasil Alarm: TP, FP, FN, dan TN</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan kebenaran setiap peringatan berdasarkan temuan fisik di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Precision</em> dan <em>False Positive Rate</em> dari riwayat tindak lanjut <em>work order</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap alarm yang diverifikasi teknisi masuk ke salah satu hasil: <strong>True Positive (TP)</strong> (ada kerusakan nyata), <strong>False Positive (FP)</strong> (mesin sehat), <strong>False Negative (FN)</strong> (mesin rusak tanpa alarm), atau <strong>True Negative (TN)</strong> [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Precision} = \text{TP} / (\text{TP} + \text{FP})$; $\text{Recall} = \text{TP} / (\text{TP} + \text{FN})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan teknisi mengisi kode `Kondisi Temuan Aktual` saat menutup WO hasil CM agar matriks dapat dihitung [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 alarm bulan ini, 30 benar ditemukan cacat (TP) dan 10 sehat (FP), serta ada 2 kerusakan mendadak lolos (FN): $\text{Precision} = 30/40 = 75\%$ dan $\text{Recall} = 30/32 = 93{,}75\%$ [S4]. Latihan: hitung <em>Precision</em> bila TP $= 24$ dan FP $= 16$ (jawaban: $60\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas pemodelan klasifikasi <em>machine learning</em> (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar evaluasi kualitas ambang Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kejadian <em>breakdown</em> lolos (FN) saat merayakan turunnya jumlah alarm.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Tersembunyi False Positive bagi Tim Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kerugian jam-orang akibat panggilan inspeksi semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total biaya <em>false positive</em> per tahun untuk mengesahkan investasi perbaikan filter [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap <em>false alarm</em> menyedot waktu teknisi untuk jalan ke lokasi, membuka pelindung, memeriksa, dan membuat laporan nihil — serta menggerus kepercayaan produksi kepada tim PdM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Biaya FP} = N_{\text{FP}} \times (t_{\text{cek}} \times c_{\text{jam}} + c_{\text{lain}})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit 1 bulan sampel WO bertag `No Fault Found` (NFF) lalu ekstrapolasi ke basis tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika terjadi 80 FP/tahun, masing-masing memakan 1,5 jam kerja @Rp 150.000/jam, kerugian langsungnya $= 80 \times 1{,}5 \times 150.000 = \text{Rp } 18.000.000$/tahun [S4]. Latihan: hitung biaya tahunan untuk 120 FP @2 jam dengan tarif Rp 120.000/jam (jawaban: Rp 28.800.000/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Perhitungan ROI program keseluruhan dibahas terpisah pada Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Argumen bisnis untuk proyek pembersihan <em>bad actor</em> Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>false positive</em> gratis karena 'tidak menghentikan mesin'.</p>
  </details>
  <details>
  <summary><h3>C. Menekan False Negative Tanpa Membanjiri Alarm</h3></summary>
  <p><strong>Catatan:</strong> Mengatur keseimbangan <em>trade-off</em> ambang agar kerusakan kritis tidak lolos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi perubahan <em>Recall</em> saat ambang diturunkan bertahap [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Memperketat ambang menaikkan <em>Recall</em> tetapi juga menaikkan risiko FP; melonggarkan ambang menekan FP tetapi berpotensi meningkatkan FN [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya risiko $= N_{\text{FN}} \times C_{\text{breakdown}} + N_{\text{FP}} \times C_{\text{cek}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih ambang dengan <strong>total biaya risiko minimum</strong>, bukan sekadar angka FP nol atau FN nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ambang longgar (1 FN @Rp 50 juta + 5 FP @Rp 0,2 juta) risikonya Rp 51 juta; pada ambang optimal (0 FN + 15 FP) risikonya Rp 3 juta — hemat Rp 48 juta [S4]. Latihan: hitung total risiko untuk 2 FN @Rp 30 juta dan 10 FP @Rp 0,3 juta (jawaban: Rp 63 juta).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas statistik Bayesian lanjutan (Bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan Bab 2 dengan nilai kekritisan aset.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar target FP = 0 dengan mengabaikan potensi kerusakan mesin kelas A.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Silang Dua Parameter Independen</h3></summary>
  <p><strong>Catatan:</strong> Mewajibkan konfirmasi silang antar-metrik sebelum menaikkan alarm ke prioritas Tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunnya tingkat alarm palsu melalui aturan konjungsi `AND` [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Lonjakan 1 sensor kerap dipicu kabel rusak atau interferensi listrik; kerusakan fisik sejati hampir selalu menggerakkan minimal dua indikator independen (misal vibrasi <em>RMS</em> <strong>AND</strong> suhu bantalan, atau vibrasi <strong>AND</strong> <em>ultrasound</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(\text{FP gabungan}) \approx P(\text{FP}_1) \times P(\text{FP}_2)$ bila saling bebas [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan logika `AND` untuk menaikkan alarm ke prioritas <strong>Tinggi</strong>, sementara indikator tunggal cukup tampil sebagai <em>Alert</em> investigasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua sensor independen masing-masing punya laju FP $10\%$ ($0{,}10$), syarat `AND` menekan laju FP gabungan menjadi $0{,}10 \times 0{,}10 = 1\%$ (turun $90\%$) [S4]. Latihan: hitung laju FP gabungan jika $P(\text{FP}_1) = 0{,}20$ dan $P(\text{FP}_2) = 0{,}15$ (jawaban: $3\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Waspadai mode kegagalan listrik bersama (<em>common-mode failure</em>) pada satu modul akuisisi yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan deduplikasi Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua kanal dari satu sensor yang sama dan menganggap keduanya independen.</p>
  </details>
  <details>
  <summary><h3>E. Umpan Balik Tertutup dari Teknisi (Feedback Loop)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan hasil bongkar/inspeksi aktual untuk menyempurnakan aturan alarm secara berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kelengkapan pengisian kode umpan balik pada penutupan WO [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa umpan balik `True/False` dari teknisi lapangan, sistem alarm tidak pernah belajar menjadi lebih akurat [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan umpan balik $= N_{\text{WO\_tervalidasi}} / N_{\text{WO\_CM}} \times 100\%$ (target $\ge 95\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan kolom `Hasil Verifikasi PdM` (`Terbukti / Palsu / Sensor Rusak`) sebagai kolom wajib sebelum WO dapat ditutup di CMMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dari 50 WO hasil CM bulan ini baru 35 yang dilengkapi status verifikasi, kepatuhannya baru $35/50 = 70\%$ (kurang $25$ poin dari target) [S4]. Latihan: bila 48 dari 50 WO diisi lengkap, hitung tingkat kepatuhannya (jawaban: $96\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas insentif SDM umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang audit mutu data Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup seluruh WO dengan teks umum 'sudah dicek, aman'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Validasi dan Kualitas Data Sensor PdM</h2></summary>
<p><strong>Catatan:</strong> Menyaring data cacat akibat sensor lepas, kabel putus, nilai membeku, dan gangguan satuan sebelum masuk mesin alarm.</p>
  <details>
  <summary><h3>A. Mendeteksi Nilai Hilang (Missing Data) dan Gap Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kontinuitas deret waktu pemantauan daring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat kelengkapan data (<em>data completeness</em>) bulanan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jaringan nirkabel atau gateway industri dapat terputus sementara sehingga meninggalkan ruang kosong (<em>gap</em>). Algoritma alarm harus membedakan 'mesin aman' dari 'data tidak masuk'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan $= (N_{\text{diterima}} / N_{\text{diharapkan}}) \times 100\%$ (target $\ge 98\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang alarm komunikasi <em>Device Offline</em> terpisah dari alarm kesehatan mesin agar tidak menipu analis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor dengan <em>sampling</em> tiap 5 menit menghasilkan $288$ titik/hari; jika hanya $270$ titik masuk, kelengkapan $= 270/288 = 93{,}75\%$ (hilang $18$ titik) [S1]. Latihan: hitung kelengkapan untuk sensor <em>sampling</em> per menit ($1.440$ titik/hari) bila diterima $1.411$ titik (jawaban: $97{,}99\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas perbaikan RF jaringan nirkabel (milik Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat validitas blok DA ISO 13374 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi nilai kosong otomatis dengan angka nol (`0`) sehingga mengacaukan rata-rata tren.</p>
  </details>
  <details>
  <summary><h3>B. Mengidentifikasi Nilai Membeku (Frozen/Flatline Signal)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap sensor atau <em>buffer</em> komunikasi yang mengulang angka persis sama terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang uji ragam nol (<em>zero variance check</em>) untuk memicu peringatan kesehatan sensor [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Getaran dan suhu operasi nyata selalu memiliki fluktuasi mikro; jika 10 pembacaan berurutan bernilai identik sampai desimal ketiga, besar kemungkinan modul akuisisi hang atau <em>data logger</em> membeku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat <em>flatline</em>: $\sigma_{\text{jendela}} = 0$ selama $k$ sampel berturut-turut (misal $k \ge 12$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai kualitas sinyal sebagai `BAD QUALITY` sehingga tidak menghentikan evaluasi <em>alarm sehat</em> maupun memalsukan ketenangan mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>sampling</em> tiap 10 menit, <em>flatline</em> selama 2 jam berarti $120/10 = 12$ sampel berurutan bernilai persis $1{,}42$ mm/s [S1]. Latihan: berapa sampel berurutan yang menunjukkan <em>flatline</em> 3 jam pada <em>sampling</em> 15 menit? (jawaban: $12$ sampel).</p>
  <h4>Batas cakupan</h4>
  <p>Jangan menganggap sinyal <em>off-line</em> nol sebagai <em>flatline</em> mesin rusak bila status mesin memang berhenti.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan pemeriksaan kesehatan sensor Buku 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai grafik datar sempurna sebagai bukti keandalan mesin tanpa memeriksa kualitas data.</p>
  </details>
  <details>
  <summary><h3>C. Menapis Outlier dan Spike Akibat Gangguan Pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan lonjakan akibat benturan sensor dari getaran fisik poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas <em>rate-of-change</em> (laju perubahan fisik wajar) untuk menyaring <em>spike</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Akselerometer yang tersenggol teknisi atau kabel yang kendur menghasilkan <em>spike</em> ribuan mm/s² selama pecahan detik (<em>ski-slope</em> pada FFT). Menilai <em>spike</em> sebagai kerusakan poros akan memicu panik palsu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{ROC} = |x_t - x_{t-1}| / \Delta t$; tolak/tandai bila melebihi batas fisik maksimum aset [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pengecekan rentang fisik masuk akal (<em>range check</em>, misal suhu bantalan $0\text{–}180\,^\circ\text{C}$) sebelum data masuk agregasi rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suhu rumah bantalan naik dari $55\,^\circ\text{C}$ ke $145\,^\circ\text{C}$ dalam 10 detik ($\text{ROC} = 9\,^\circ\text{C/detik}$), mustahil secara massa termal baja — otomatis ditandai sebagai <em>glitch</em> sensor [S1]. Latihan: hitung ROC bila suhu naik dari $60\,^\circ\text{C}$ ke $72\,^\circ\text{C}$ dalam 60 detik (jawaban: $0{,}2\,^\circ\text{C/detik}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menghapus nilai mentah dari arsip; simpan dengan bendera `Flag = Suspect`.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah alarm palsu di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>spike</em> sensor lepas untuk memicu penghentian darurat mesin.</p>
  </details>
  <details>
  <summary><h3>D. Konsistensi Satuan, Skala, dan Sinkronisasi Waktu</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan konversi `mm/s` vs `in/s` atau `peak` vs `RMS` serta jam server yang melenceng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi satuan getaran lintas standar dan mengoreksi selisih zona waktu [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Menggabungkan data dari dua vendor sensor yang berbeda satuan (`in/s` peak vs `mm/s` RMS) tanpa normalisasi akan menyebabkan kesalahan ambang hingga puluhan kali lipat [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$1\text{ in/s} = 25{,}4\text{ mm/s}$; untuk gelombang sinusoidal murni $v_{\text{RMS}} = 0{,}707 \times v_{\text{peak}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan seluruh sensor dan server CM memakai standar satuan tunggal (`mm/s RMS`, `°C`, `bar`) serta sinkronisasi NTP (`UTC`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembacaan $0{,}20\text{ in/s peak}$ setara $0{,}20 \times 25{,}4 = 5{,}08\text{ mm/s peak}$, atau $5{,}08 \times 0{,}707 \approx 3{,}59\text{ mm/s RMS}$ [S3]. Latihan: konversi $0{,}15\text{ in/s RMS}$ ke `mm/s RMS` (jawaban: $3{,}81\text{ mm/s RMS}$).</p>
  <h4>Batas cakupan</h4>
  <p>Prosedur kalibrasi fisik sensor berada di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi perbandingan lintas pabrik Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka <em>peak</em> dari alat portabel dengan ambang <em>RMS</em> ISO 20816-3.</p>
  </details>
  <details>
  <summary><h3>E. Skor Indeks Kualitas Data (Data Quality Index)</h3></summary>
  <p><strong>Catatan:</strong> Mengemas kelengkapan, validitas, dan ketepatan waktu menjadi satu indikator bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor <em>Data Quality Index</em> (DQI) berbobot untuk satu area pabrik [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tim manajemen membutuhkan satu angka ringkas yang menunjukkan apakah keputusan PdM berdiri di atas data yang sehat atau keruh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{DQI} = 0{,}4 \cdot K_{\text{lengkap}} + 0{,}4 \cdot K_{\text{valid}} + 0{,}2 \cdot K_{\text{sinkron}}$ [S1, S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ambang sehat $\text{DQI} \ge 95\%$; bila $&lt;90\%$, tahan perubahan ambang otomatis hingga akar gangguan data diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kelengkapan $= 98\%$, validitas bebas <em>spike/flatline</em> $= 92\%$, dan sinkronisasi jam $= 100\%$, maka $\text{DQI} = 0{,}4(98)+0{,}4(92)+0{,}2(100) = 39{,}2+36{,}8+20 = 96\%$ [S1, S4]. Latihan: hitung DQI bila kelengkapan $90\%$, validitas $85\%$, dan sinkronisasi $95\%$ (jawaban: $89\% &lt; 90\%$, perlu perbaikan).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>data governance</em> tingkat korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Ditampilkan pada dasbor eksekutif Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun analisis prediktif canggih di atas basis data ber-DQI di bawah 70%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penamaan Tag, Hierarki Aset, dan Metadata</h2></summary>
<p><strong>Catatan:</strong> Menyeragamkan struktur ID aset dan tag sensor agar data mudah dicari, digabung, dan diintegrasikan.</p>
  <details>
  <summary><h3>A. Struktur Penamaan Tag Sensor yang Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Menghindari nama bebas seperti 'Pump_1_Vib_Baru'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kode tag standar dan menghitung rasio kepatuhan penamaan [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Format standar `[Site]-[Area]-[AssetID]-[Point]-[Param]-[Unit]` memudahkan filter otomatis dan mencegah duplikasi tag saat ekspansi sensor [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan penamaan $= N_{\text{sesuai}} / N_{\text{total}} \times 100\%$ (target $100\%$ tag baru) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Larang karakter spasi dan simbol khusus; gunakan huruf kapital dan tanda hubung konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 160 tag di unit utilitas, 144 sudah mengikuti format baku ($144/160 = 90\%$), tersisa 16 tag warisan [S4]. Latihan: bila 180 dari 200 tag sudah baku, hitung persen kepatuhannya (jawaban: $90\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas skema <em>ISA-95</em> perusahaan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin mulusnya pemetaan ke CMMS Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nama teknisi atau tahun pemasangan di dalam ID tag.</p>
  </details>
  <details>
  <summary><h3>B. Penyelarasan Hierarki Aset CM dengan CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menautkan titik sensor ke pohon aset yang sama persis dengan sistem kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur tingkat keterpaduan pohon aset antara CM dan CMMS [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pohon aset biasanya 5 tingkat: Plant $\to$ Area $\to$ System $\to$ Equipment $\to$ Component/Point. Ketidakcocokan tingkat membuat tiket kerja mendarat di mesin yang salah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio keterpaduan $= N_{\text{tertaut\_CMMS}} / N_{\text{total\_aset\_CM}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan ekspor ID dari CMMS terlebih dahulu sebagai referensi wajib sebelum mendaftarkan sensor di perangkat lunak CM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 50 mesin termonitor, 47 terhubung ke `Asset ID` CMMS yang valid ($47/50 = 94\%$); 3 unit baru menunggu pendaftaran [S4]. Latihan: bila 76 dari 80 mesin terhubung, berapa persen yang masih perlu dipetakan? (jawaban: $5\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas tata kelola ERP akuntansi.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang Bab 10 tentang integrasi otomatis.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat kode aset bayangan berbeda hanya untuk memudahkan tampilan grafik CM.</p>
  </details>
  <details>
  <summary><h3>C. Atribut Metadata Wajib untuk Setiap Titik Ukur</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan konteks fisik mesin bersama angka pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase kelengkapan metadata pada inventaris titik sensor [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Metadata inti meliputi: putaran nominal (RPM), daya (kW), kode bantalan, jenis fondasi (<em>rigid/flexible</em>), dan orientasi sumbu (`H/V/A`). Tanpa ini, analis harus menelepon lapangan setiap kali memeriksa spektrum [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan metadata $= N_{\text{field\_terisi}} / (N_{\text{titik}} \times 5) \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan 5 field metadata sebagai syarat wajib saat <em>commissioning</em> titik sensor baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 40 titik sensor dengan 5 field wajib ($200$ sel), jika $184$ sel sudah terisi, kelengkapan $= 184/200 = 92\%$ [S1]. Latihan: hitung kelengkapan untuk 30 titik ($150$ sel) bila $135$ sel terisi (jawaban: $90\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan manual OEM lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat analisis ISO 20816-3 Bab 2.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan catatan RPM hanya dalam kertas log terpisah.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Penggantian Sensor Tanpa Memutus Tren</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan histori jangka panjang saat sensor fisik diganti akibat rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kontinuitas tren sebelum dan sesudah ganti sensor [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Penggantian sensor tidak boleh menghapus riwayat lama atau membuat <em>tag</em> baru terpisah; cukup perbarui atribut `Serial Number` dan `Calibration Factor` beserta tanggal perubahan di catatan metadata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran lompatan $\Delta x = |\bar{x}_{\text{sesudah}} - \bar{x}_{\text{sebelum}}|$ (harus di dalam batas ketidakpastian $\pm 5\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat <em>annotation marker</em> di grafik tren pada tanggal penggantian sensor fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum ganti sensor, rata-rata getaran $2{,}00$ mm/s; sesudah ganti $2{,}06$ mm/s ($\Delta = 3\% &lt; 5\%$, tren kontinu valid) [S1]. Latihan: bila nilai melompat dari $2{,}0$ ke $2{,}8$ mm/s sesudah ganti sensor, hitung selisih persennya (jawaban: $40\%$; wajib cek pemasangan/sensitivitas).</p>
  <h4>Batas cakupan</h4>
  <p>Kalibrasi sensitivitas sensor dibahas di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah alarm palsu pasca-penggantian komponen.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat tag baru `MTR-01_Vib_v2` setiap kali kabel atau sensor rusak.</p>
  </details>
  <details>
  <summary><h3>E. Katalog Standar Orientasi Titik Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Memastikan posisi `H/V/A` pada pompa dan motor konsisten di seluruh area.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keseragaman label orientasi antar-teknisi rute [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Jika teknisi A memberi nama arah horizontal sebagai `X` dan teknisi B sebagai `H`, perbandingan antar-mesin kembar menjadi gagal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan orientasi $= N_{\text{seragam}} / N_{\text{total}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tempelkan stiker penanda tetap (`DE-H`, `DE-V`, `DE-A`) di dekat titik ukur bantalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit 25 pompa (100 titik ukur) menemukan 92 titik sudah bertanda sesuai standar ($92\%$), tersisa 8 titik perlu pelabelan ulang [S3]. Latihan: jika 14 dari 70 titik belum terlabel baku, berapa persen kepatuhannya? (jawaban: $80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas pemilihan magnet atau stud mounting (milik Buku 40).</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah deduplikasi Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan ingatan teknisi senior untuk menentukan posisi letak sensor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Penyimpanan, Kompresi, dan Retensi Data</h2></summary>
<p><strong>Catatan:</strong> Mengelola volume data gelombang mentah (waveform) dan tren agregat agar biaya penyimpanan terkendali tanpa kehilangan bukti.</p>
  <details>
  <summary><h3>A. Menghitung Kebutuhan Penyimpanan Data Waveform vs Tren</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ukuran data <em>overall</em> harian terhadap rekaman <em>waveform/FFT</em> berfrekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi kapasitas <em>storage</em> tahunan untuk armada sensor pabrik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Data <em>overall</em> (1 angka tiap menit) sangat ringan, sedangkan <em>waveform</em> (misal 4.096 sampel/rekam) ratusan kali lebih besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\text{tahun}} = N_{\text{sensor}} \times N_{\text{rekam/hari}} \times B_{\text{rekam}} \times 365$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan <em>overall</em> tiap 1–5 menit dan picu <em>waveform</em> hanya tiap 4–24 jam atau saat terjadi transisi alarm (<em>event-triggered</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 100 sensor merekam <em>waveform</em> 20 KB tiap jam ($24$/hari), ukuran per tahun $= 100 \times 24 \times 20\text{ KB} \times 365 \approx 17{,}5$ GB/tahun [S1]. Latihan: hitung kebutuhan tahunan untuk 50 sensor @12 rekam/hari berukuran 30 KB (jawaban: $\approx 6{,}57$ GB/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas administrasi server TI atau <em>cloud architecture</em> detail (Bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kebijakan retensi Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Merekam <em>waveform</em> kontinu tiap detik untuk ratusan motor kecil tanpa strategi retensi.</p>
  </details>
  <details>
  <summary><h3>B. Strategi Tiered Retention (Panas, Hangat, Dingin)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa lama data beresolusi tinggi disimpan sebelum diringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan ruang simpan melalui kebijakan retensi bertingkat [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Simpan data mentah resolusi penuh di <em>hot storage</em> selama 90–180 hari, pindahkan ke <em>warm/archive</em> 1–3 tahun, dan pertahankan ringkasan harian/bulanan selama 5–10 tahun untuk riwayat umur aset.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan ruang $= (S_{\text{tanpa\_retensi}} - S_{\text{bertingkat}}) / S_{\text{tanpa\_retensi}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci pengecualian (<em>retention hold</em>) pada data di sekitar kejadian kegagalan nyata agar tidak terhapus otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengarsipkan data mentah di atas 6 bulan dengan rasio kompresi agregasi $10:1$ memangkas kebutuhan 100 GB/tahun menjadi $50 + 5 = 55$ GB ($45\%$ hemat) [S1]. Latihan: bila 80 GB data dibagi rata 6 bulan panas dan 6 bulan terkompresi $8:1$, berapa GB total? (jawaban: $40 + 5 = 45$ GB).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengulas aturan hukum retensi pajak/keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung audit histori kegagalan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh data tren lebih dari 1 tahun sehingga <em>baseline</em> musiman hilang.</p>
  </details>
  <details>
  <summary><h3>C. Downsampling Cerdas Tanpa Menghilangkan Puncak Anomali</h3></summary>
  <p><strong>Catatan:</strong> Memakai metode <em>min-max-avg</em> dibanding sekadar rata-rata saat meringkas data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kehilangan informasi antara agregasi rata-rata dan <em>min-max</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Merata-ratakan 60 titik data menjadi 1 titik per jam dapat menyembunyikan lonjakan getaran berbahaya yang berlangsung beberapa menit. Agregasi <em>min/max/avg</em> mempertahankan bukti puncak tertinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kehilangan puncak $= (x_{\max,\text{asli}} - \bar{x}_{\text{jam}}) / x_{\max,\text{asli}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>max envelope</em> sebagai input pengecekan batas <em>Danger</em> pada tren historis jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dalam 1 jam terdapat puncak $6{,}0$ mm/s namun rata-rata jam tersebut hanya $2{,}4$ mm/s, agregasi rata-rata menghilangkan informasi puncak sebesar $(6{,}0-2{,}4)/6{,}0 = 60\%$ [S1]. Latihan: hitung persen puncak yang hilang bila $x_{\max} = 5{,}0$ mm/s dan $\bar{x} = 2{,}5$ mm/s (jawaban: $50\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>lossy audio/video codec</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga validitas analisis pasca-kegagalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan grafik bulanan hanya memakai rata-rata harian saat menyelidiki <em>trip</em> singkat.</p>
  </details>
  <details>
  <summary><h3>D. Cadangan (Backup) dan Uji Pemulihan Data Historis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan arsip tren keandalan selamat dari kerusakan disk atau migrasi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung target RPO dan tingkat keberhasilan uji <em>restore</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Terapkan kaidah sederhana 3-2-1: 3 salinan data, 2 media berbeda, 1 di luar lokasi utama. Uji pemulihan sampel kuartalan wajib dilakukan agar <em>backup</em> tidak ternyata korup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan uji <em>restore</em> $= N_{\text{lulus}} / N_{\text{jadwal}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan RPO (kehilangan data maksimum yang ditoleransi) misal $\le 24$ jam untuk histori PdM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam setahun dilakukan 4 kali uji <em>restore</em> kuartalan; jika 4/4 berhasil dipulihkan dalam $&lt;2$ jam, kepatuhan $= 100\%$ [S1]. Latihan: bila 1 dari 4 uji gagal terbaca karena format korup, berapa persen keandalan cadangannya? (jawaban: $75\%$; segera perbaiki skrip <em>backup</em>).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengulas <em>disaster recovery</em> pusat data korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keamanan aset intelektual histori pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Merasa aman dengan status 'backup hijau' tanpa pernah mencoba membuka arsipnya.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Data Portabel (Route-Based) vs Online</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan arsip pengukuran rute bulanan dan sensor tetap ke satu repositori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio sinkronisasi pengunggahan rute portabel tepat waktu [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Alat ukur portabel rentan tertahan di kartu memori jika teknisi lupa mengunggah hasil rute usai keliling. Penyatuan data ke satu basis data wajib dijaga dengan batas unggah (misal $\le 24$ jam setelah rute selesai).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan unggah $= N_{\text{rute\_unggah}\le 24\text{ jam}} / N_{\text{rute\_selesai}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dasbor <em>Last Upload Timestamp</em> setiap Jumat sore sebelum rapat jadwal mingguan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 19 dari 20 rute portabel bulanan diunggah dalam $&lt;24$ jam, kepatuhan $= 19/20 = 95\%$ [S3]. Latihan: bila 15 dari 20 rute diunggah tepat waktu, berapa persen keterlambatannya? (jawaban: $25\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Pengoperasian fisik alat portabel dibahas di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang akurasi <em>dashboard</em> Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan hasil inspeksi tertahan berminggu-minggu di perangkat genggam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Trending, Prediksi Sisa Umur Sederhana, dan P–F Interval</h2></summary>
<p><strong>Catatan:</strong> Membaca laju perubahan tren untuk mengubah alarm statis menjadi peringatan waktu menuju kegagalan.</p>
  <details>
  <summary><h3>A. Trending Linear dan Laju Kenaikan (Slope)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan memburuknya parameter getaran atau suhu dari waktu ke waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju degradasi harian/mingguan dan memproyeksikan titik tembus ambang [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Dua mesin sama-sama di angka $3{,}0$ mm/s: mesin A stagnan sejak 2 tahun lalu, sedangkan mesin B melonjak dari $1{,}2$ mm/s dalam 3 minggu. <strong>Slope (laju perubahan)</strong> membedakan kondisi aman dari ancaman mendadak [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$m = (x_2 - x_1) / (t_2 - t_1)$; estimasi sisa waktu $t_{\text{sisa}} = (T_{\text{danger}} - x_2) / m$ (untuk $m &gt; 0$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>slope</em> sebagai pemicu alarm <em>rate-of-change</em> berdampingan dengan ambang statis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Getaran naik dari $1{,}5$ ke $3{,}0$ mm/s dalam 15 hari ($m = 0{,}10$ mm/s/hari); menuju batas <em>Danger</em> $4{,}5$ mm/s tersisa $(4{,}5-3{,}0)/0{,}10 = 15$ hari [S4]. Latihan: bila naik dari $2{,}0$ ke $2{,}8$ mm/s dalam 8 hari, hitung $m$ dan sisa hari menuju $4{,}4$ mm/s (jawaban: $0{,}10$ mm/s/hari; $16$ hari).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>deep learning RUL</em> atau pemodelan stokastik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penentuan prioritas P1/P2 di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat nilai sesaat tanpa pernah memplot grafik tren minimal 90 hari.</p>
  </details>
  <details>
  <summary><h3>B. Alarm Rate-of-Change (RoC) untuk Deteksi Dini</h3></summary>
  <p><strong>Catatan:</strong> Mengaktifkan peringatan saat kenaikan tiba-tiba melompat walau masih di bawah batas absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas <em>RoC</em> untuk menangkap degradasi cepat di dalam Zona B [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika getaran melonjak tajam dari $0{,}9$ ke $2{,}1$ mm/s dalam seminggu (masih Zona B ISO!), alarm statis tetap diam padahal telah terjadi masalah mekanis serius seperti baut pondasi kendor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas contoh: $\Delta x / \Delta t &gt; 0{,}5$ mm/s per minggu atau $&gt; 30\%$ dalam 7 hari [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Padukan dengan <em>on-delay</em> 2 sampel agar lonjakan pengukuran portabel tunggal tidak memicu alarm <em>RoC</em> palsu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan dari $1{,}0$ ke $1{,}8$ mm/s dalam 7 hari adalah $+80\%$ (melampaui batas $+30\%$/minggu meski masih $&lt;2{,}8$ mm/s) [S3, S4]. Latihan: hitung persen kenaikan mingguan bila nilai bergerak dari $1{,}2$ ke $1{,}5$ mm/s dalam 7 hari (jawaban: $+25\%$, di bawah batas $30\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak berlaku saat beban produksi sengaja naik drastis tanpa <em>state gate</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ambang absolut Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang alarm <em>RoC</em> terlalu sensitif pada mesin yang bebannya berubah tiap jam.</p>
  </details>
  <details>
  <summary><h3>C. Menyelaraskan Frekuensi Monitoring dengan P–F Interval</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jadwal ukur rute agar minimal dua kali lebih cepat dari waktu menuju gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung interval pengukuran aman berdasarkan <em>P–F interval</em> aset [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan klasik pemeliharaan prediktif: interval inspeksi/ukur harus $\le \frac{1}{2} (P\text{–}F)$ agar anomali pasti tertangkap dan masih tersisa waktu untuk merencanakan perbaikan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{monitor}} \le 0{,}5 \times (P\text{–}F)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika <em>P–F</em> bantalan diperkirakan 4 minggu, jadwal rute portabel wajib maksimal 2 minggu sekali (atau online).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>P–F interval</em> 6 minggu, jadwal inspeksi aman $\le 3$ minggu; memakai rute bulanan ($4{,}3$ minggu) menyisakan margin sempit ($1{,}7$ minggu) [S4]. Latihan: hitung interval monitoring maksimum untuk <em>P–F</em> 30 hari (jawaban: $\le 15$ hari).</p>
  <h4>Batas cakupan</h4>
  <p>Penentuan <em>P–F</em> berbasis RCM teoritis dirujuk ke Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data tren ke penjadwalan CMMS.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan rute tiap 3 bulan untuk aset yang riwayat <em>P–F</em>-nya hanya 4 minggu.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Tren Multi-Parameter dalam Satu Tampilan</h3></summary>
  <p><strong>Catatan:</strong> Membaca getaran, suhu, arus, dan tekanan secara sejajar untuk menghindari salah tafsir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan anomali mekanis sejati dari pergeseran proses melalui korelasi visual [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ketika getaran naik bersamaan dengan suhu bantalan sementara beban motor konstan, itu indikasi kuat kerusakan bantalan. Bila getaran naik seiring turunnya debit pompa, curigai kavitasi proses.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan relatif normalisasi $z = (x - \mu) / \sigma$ agar beberapa satuan dapat ditumpuk dalam satu grafik [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot minimal 3 parameter kunci dalam <em>time-aligned stack chart</em> saat menginvestigasi alarm Menengah/Tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Getaran $+3{,}0\sigma$ disertai suhu $+2{,}5\sigma$ pada beban $0{,}1\sigma$ menunjukkan kerusakan mekanis murni [S4]. Latihan: hitung nilai $z$ untuk suhu $76\,^\circ\text{C}$ bila $\mu = 64\,^\circ\text{C}$ dan $\sigma = 4\,^\circ\text{C}$ (jawaban: $z = +3{,}0$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>multivariate PCA/ML</em> (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konfirmasi silang Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendiagnosis kegagalan hanya dari satu grafik <em>overall</em> tanpa melihat parameter proses.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Proyeksi Jendela Perbaikan (Lead Time Alignment)</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan sisa waktu degradasi dengan waktu tunggu suku cadang dan jadwal stop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah perbaikan bisa menunggu <em>shutdown</em> terencana atau perlu stop dini [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Keputusan penjadwalan membandingkan `Waktu Sisa Estimasi` terhadap `Lead Time Suku Cadang + Persiapan`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin jadwal $M = t_{\text{sisa}} - t_{\text{lead}}$ (bila $M &lt; 0$, wajib siapkan tindakan darurat/mitigasi beban) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbarui estimasi $t_{\text{sisa}}$ setiap minggu saat tren memasuki Zona C [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sisa waktu ke <em>Danger</em> 20 hari, <em>lead time</em> bantalan 12 hari $\to$ margin $M = +8$ hari (cukup untuk dijadwalkan di stop terencana hari ke-15) [S4]. Latihan: bila $t_{\text{sisa}} = 10$ hari dan $t_{\text{lead}} = 14$ hari, berapa nilai $M$ dan apa artinya? (jawaban: $-4$ hari; defisit, wajib turunkan beban atau pesan ekspres).</p>
  <h4>Batas cakupan</h4>
  <p>Perhitungan persediaan gudang penuh berada di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk tiket prioritas Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu hingga alarm Zona D berbunyi baru memesan suku cadang impor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Integrasi Alarm CM ke CMMS dan ERP</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan sistem pemantauan kondisi ke alur kerja perintah kerja agar temuan berubah menjadi eksekusi nyata.</p>
  <details>
  <summary><h3>A. Alur Otomatis vs Semi-Otomatis (Human-in-the-Loop)</h3></summary>
  <p><strong>Catatan:</strong> Memilih kapan tiket CMMS dibuat otomatis atau lewat tinjauan analis dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi penghematan beban verifikasi sekaligus risiko tiket sampah [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Membuat WO otomatis dari setiap <em>alert</em> mentah akan memenuhi antrean <em>planner</em> dengan tiket palsu. Pola terbaik: <strong>semi-otomatis</strong> (<em>human-in-the-loop</em>) untuk alarm Rendah/Menengah, dan otomatis hanya untuk anomali terkonfirmasi ganda [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tiket valid masuk CMMS $= N_{\text{WO\_diterima}} / N_{\text{WO\_dikirim}} \times 100\%$ (target $\ge 90\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan tombol `Approve &amp; Create Notification` di aplikasi CM yang langsung mendorong ringkasan tren ke CMMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem otomatis tanpa verifikasi mengirim 40 tiket/bulan (20 palsu = $50\%$ valid); setelah gerbang analis <em>human-in-the-loop</em>, 22 tiket dikirim dan 21 valid ($95{,}5\%$ valid) [S4]. Latihan: hitung rasio validitas bila 28 dari 30 tiket disetujui <em>planner</em> (jawaban: $93{,}3\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Detail alur kerja internal CMMS merujuk pada Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil rasionalisasi Bab 4 ke eksekusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menembak seluruh alarm sensor langsung ke antrean WO darurat ERP.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan Kode Prioritas Alarm ke Prioritas Work Order</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keselarasan urgensi antara tim PdM dan perencana perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 3 tingkat alarm CM ke kode prioritas CMMS beserta SLA penyelesaiannya [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan padanan standar: <strong>Tinggi (Zona D)</strong> $\to$ P1/Darurat ($24\text{–}72$ jam); <strong>Menengah (Zona C)</strong> $\to$ P2/Terencana ($1\text{–}2$ minggu); <strong>Rendah (Alert Dini)</strong> $\to$ P3/Rutin ($3\text{–}6$ minggu) [S3, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan SLA perbaikan $= N_{\text{tuntas\_sesuai\_prioritas}} / N_{\text{WO\_CM}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan tanggal jatuh tempo (`Target Finish`) otomatis sesuai prioritas saat tiket CM dikirim ke CMMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 18 dari 20 tiket P2 selesai dalam 2 minggu, kepatuhan $= 18/20 = 90\%$ [S4]. Latihan: bila 9 dari 12 tiket P1 selesai sesuai SLA 72 jam, hitung kepatuhan P1-nya (jawaban: $75\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>budget approval</em> tingkat ERP.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan logika SLA Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim semua temuan PdM dengan label prioritas P1 sehingga <em>planner</em> mengabaikannya.</p>
  </details>
  <details>
  <summary><h3>C. Payload Data Minimum dalam Notifikasi CMMS</h3></summary>
  <p><strong>Catatan:</strong> Memastikan <em>planner</em> menerima informasi cukup tanpa harus membuka dua aplikasi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelengkapan <em>payload</em> JSON/API atau formulir notifikasi CMMS [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Satu tiket hasil CM wajib memuat 6 bidang inti: `Asset ID`, `Timestamp`, `Parameter &amp; Nilai Aktual`, `Ambang Dilanggar`, `Dugaan Mode Kegagalan`, dan `Tautan Grafik Tren/FFT` [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan <em>payload</em> $= N_{\text{field\_terisi}} / 6 \times 100\%$ (target $100\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>template</em> deskripsi terstruktur agar teks seragam mudah dicari di laporan histori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiket dengan hanya 3 field (`Asset ID`, `Timestamp`, 'getaran tinggi') baru memiliki kelengkapan $3/6 = 50\%$ dan memaksa <em>planner</em> bertanya ulang [S1]. Latihan: jika 5 dari 6 field wajib terisi otomatis, berapa persen kelengkapannya? (jawaban: $83{,}3\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas detail kode API REST/MQTT (milik Bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menopang akurasi <em>kitting</em> suku cadang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis pesan tiket kabur seperti 'cek pompa P-101 bunyi aneh'.</p>
  </details>
  <details>
  <summary><h3>D. Menutup Lingkaran Status (Status Sync CMMS → CM)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan aplikasi CM tahu ketika perbaikan selesai agar penghitung tren dapat direset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu jeda sinkronisasi antara penutupan WO dan reset alarm CM [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sering kali mekanik sudah mengganti bantalan dan menutup WO di CMMS, tetapi alarm di sistem CM tetap berstatus terbuka karena tidak ada sinkronisasi balik (<em>closed-loop</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio alarm <em>orphan closed</em> $= N_{\text{CM\_masih\_aktif\_padahal\_WO\_selesai}} / N_{\text{WO\_selesai}} \times 100\%$ (target $0\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinkronkan status `TECO/CLOSED` dari CMMS ke CM harian sehingga analis langsung menandai `Post-Repair Baseline`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 30 WO selesai bulan ini, 6 alarm di aplikasi CM masih terbuka ($20\%$ tidak sinkron) sehingga mengganggu dasbor [S1]. Latihan: bila hanya 1 dari 25 WO yang belum sinkron, berapa persen akurasi sinkronisasinya? (jawaban: $96\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Hanya membahas integrasi status <em>read/write</em> tingkat pesan, bukan konfigurasi ERP.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah tumpukan alarm basi (<em>stale alarms</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan alarm perbaikan lama menyala terus sampai analis menutupnya manual setahun kemudian.</p>
  </details>
  <details>
  <summary><h3>E. Menangani Antrean Tiket Tertunda (Backlog Hygiene)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah temuan PdM menumpuk tanpa dieksekusi di jadwal mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung umur rata-rata tiket PdM di <em>backlog</em> CMMS [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Jika sistem CM rajin menangkap anomali namun <em>backlog</em> CMMS menumpuk $&gt; 8$ minggu, kerusakan tetap terjadi sebelum sempat diperbaiki [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Umur rata-rata <em>backlog</em> $= \sum \text{Hari\_terbuka} / N_{\text{tiket\_aktif}}$ (target P2 $\le 14$ hari) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau daftar <em>PdM Backlog</em> sebagai agenda tetap 10 menit dalam rapat penjadwalan mingguan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima tiket P2 berumur 6, 8, 12, 14, dan 20 hari memiliki rata-rata umur $(6+8+12+14+20)/5 = 12$ hari (di bawah target 14 hari) [S4]. Latihan: hitung rata-rata umur bila terdapat 4 tiket berumur 10, 18, 22, dan 30 hari (jawaban: $20$ hari; lewat target).</p>
  <h4>Batas cakupan</h4>
  <p>Tata kelola <em>planning/kitting</em> lengkap berada di Buku 24 dan Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin manfaat nyata dari deteksi dini Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap misi tim PdM selesai segera setelah email laporan dikirim.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pelaporan Otomatis dan Protokol Eskalasi</h2></summary>
<p><strong>Catatan:</strong> Merancang alur notifikasi bertingkat agar pesan tepat waktu mendarat pada pengambil keputusan yang sesuai.</p>
  <details>
  <summary><h3>A. Matriks Eskalasi Berjenjang Berdasarkan Waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengalihkan peringatan yang belum direspons ke tingkat atasan secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jeda eskalasi yang proporsional terhadap prioritas alarm [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jika alarm prioritas Tinggi tidak diakui (<em>unacknowledged</em>) oleh analis dalam batas waktu tertentu (misal 2 jam), sistem wajib mengeskalasi ke <em>Reliability Lead</em> (4 jam) dan Manajer Perawatan (8 jam) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat eskalasi $= N_{\text{dieskalasi}} / N_{\text{total\_alarm}} \times 100\%$ (target $&lt; 10\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan daftar nomor kontak/email aktif diperbarui setiap kali terjadi rotasi shift atau cuti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 alarm Tinggi/Menengah per bulan, 3 tidak ditanggapi dalam SLA sehingga naik ke eskalasi ($3/40 = 7{,}5\% &lt; 10\%$) [S2]. Latihan: jika 6 dari 30 alarm naik ke eskalasi, hitung persentasenya (jawaban: $20\%$; perlu cek kapasitas piket).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>incident response</em> darurat kebakaran/K3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kepatuhan SLA Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim <em>CC</em> semua email alarm harian langsung ke Direktur Pabrik sejak menit pertama.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan Harian (Digest) vs Notifikasi Instan</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi gangguan ponsel tim dengan menggabungkan alarm prioritas rendah ke satu email pagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan jumlah notifikasi per hari melalui metode <em>digest</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Alarm prioritas <strong>Tinggi</strong> wajib dikirim instan (push/SMS/chat); peringatan <strong>Alert/Rendah</strong> cukup dikemas dalam satu <em>Daily Digest</em> pukul 07.30 pagi sebelum rapat pagi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi gangguan $= (N_{\text{instan\_lama}} - N_{\text{digest}}) / N_{\text{instan\_lama}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan <em>Daily Digest</em> dari tingkat keparahan tertinggi dan aset paling kritis (Kelas A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengemas 24 email notifikasi rendah per hari ke dalam 1 <em>Daily Digest</em> memangkas gangguan masuk sebesar $23/24 = 95{,}8\%$ [S2]. Latihan: bila 15 email rendah/hari dijadikan 1 <em>digest</em>, hitung persen reduksinya (jawaban: $93{,}3\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas konfigurasi server email korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan <em>alarm fatigue</em> Bab 1.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim pesan WhatsApp tengah malam untuk tren <em>Alert</em> minor yang tidak mendesak.</p>
  </details>
  <details>
  <summary><h3>C. Menangani Peringatan Saat Jam Non-Shift dan Hari Libur</h3></summary>
  <p><strong>Catatan:</strong> Memastikan alarm mesin 24 jam tetap terpantau pada akhir pekan tanpa membakar staf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung cakupan pengawasan piket (<em>on-call coverage</em>) berbasis kekritisan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Selama malam/akhir pekan, hanya alarm <strong>Tinggi (Zona D)</strong> pada aset Kelas A yang boleh membangunkan staf <em>on-call</em>; seluruh peringatan Menengah/Rendah ditahan hingga jam kerja pagi berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio gangguan malam yang sah $= N_{\text{sah\_malam}} / N_{\text{total\_bangunkan}} \times 100\%$ (target $\ge 90\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tinjauan pasca-panggilan setiap Senin pagi untuk memperbaiki aturan bila ada panggilan palsu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 1 kuartal terjadi 10 panggilan malam, di mana 9 benar darurat Kelas A dan 1 palsu ($9/10 = 90\%$ akurat) [S2]. Latihan: bila 4 dari 8 panggilan malam ternyata bukan kondisi kritis, hitung rasio sahnya (jawaban: $50\%$; aturan terlalu longgar).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas ketentuan upah lembur tenaga kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan <em>state-based suppression</em> Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan seluruh peringatan non-kritis ke ponsel teknisi piket 24/7.</p>
  </details>
  <details>
  <summary><h3>D. Protokol Shelving (Pengabaian Sementara Terkendali)</h3></summary>
  <p><strong>Catatan:</strong> Mengizinkan penghentian sementara alarm saat mesin diperbaiki dengan batas waktu kedaluwarsa wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau jumlah alarm <em>shelved</em> dan mencegah keterlambatan pemulihan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai ANSI/ISA-18.2, <em>shelving</em> wajib mencantumkan: (1) alasan, (2) pemilik, dan (3) <strong>masa berlaku otomatis</strong> (misal maks 24–72 jam) sehingga alarm hidup kembali otomatis jika lupa [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>shelved</em> kedaluwarsa $= N_{\text{lewat\_batas}} / N_{\text{total\_shelved}} \times 100\%$ (target $0\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan daftar alarm <em>shelved</em> aktif pada layar utama setiap serah terima shift [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 12 izin <em>shelving</em> bulan ini, seluruhnya kembali aktif dalam batas waktu 72 jam ($0\%$ lewat batas) [S2]. Latihan: bila 2 dari 10 alarm dibiarkan <em>shelved</em> lebih dari 7 hari, berapa persen ketidakpatuhannya? (jawaban: $20\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membolehkan <em>shelving</em> tanpa izin pada perangkat proteksi K3.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari alarm mati permanen seperti di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan (<em>disable</em>) alarm selamanya alih-alih memakai <em>shelving</em> sementara.</p>
  </details>
  <details>
  <summary><h3>E. Format Laporan Mingguan Aset Kritis (Top 5 Watchlist)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 5 mesin paling mengkhawatirkan secara ringkas bagi manajemen pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum status <em>watchlist</em> 1 halaman dengan angka sisa waktu dan status suku cadang [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pimpinan pabrik tidak butuh 300 baris log; mereka butuh daftar 5 aset dalam pemantauan khusus (<em>Watchlist</em>) lengkap dengan nilai saat ini, batas <em>Danger</em>, tren, dan rencana jadwal perbaikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan tindakan = jumlah aset <em>Watchlist</em> ber-WO terjadwal dibagi total aset <em>Watchlist</em> [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan konsistensi kolom: `Aset`, `Parameter`, `Nilai/Batas`, `Tren`, `WO/Jadwal`, `PIC`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 5 aset <em>Watchlist</em> minggu ini, 4 sudah memiliki tanggal stop &amp; <em>kitting</em> suku cadang siap ($4/5 = 80\%$ terkendali) [S4]. Latihan: bila seluruh 6 aset <em>Watchlist</em> sudah punya WO terjadwal, berapa persen kesiapannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Desain visual dasbor dibahas rinci pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan laporan teknis dengan rapat manajer.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan file <em>spreadsheet</em> 50 tab tanpa ringkasan 1 halaman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Perbandingan Lintas Aset Kembar dan Benchmarking</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan data populasi mesin serupa untuk menemukan <em>outlier</em> tersembunyi.</p>
  <details>
  <summary><h3>A. Menemukan Outlier pada Populasi Pompa atau Motor Kembar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan getaran unit kembar yang beroperasi pada beban serupa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penyimpangan getaran satu unit terhadap median populasi kembar [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Jika 7 pompa sejenis bergetar rata-rata $1{,}0$ mm/s sedangkan pompa ke-8 bergetar $2{,}4$ mm/s (masih Zona B!), pompa ke-8 tetap layak dicurigai memiliki cacat pemasangan atau <em>soft foot</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>outlier</em> $= x_i / \text{median}(\text{populasi})$ (curigai bila $\ge 1{,}8\times$ median) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh mesin pembanding punya daya, putaran, dan jenis fondasi yang setara sebelum dihitung mediannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan median 7 pompa kembar $= 1{,}1$ mm/s, pompa #8 di angka $2{,}4$ mm/s memiliki rasio $2{,}4/1{,}1 \approx 2{,}18\times$ median (melewati batas $1{,}8\times$) [S4]. Latihan: hitung rasio terhadap median $1{,}5$ mm/s untuk unit bergetar $2{,}4$ mm/s (jawaban: $1{,}60\times$, masih wajar).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan batas absolut ISO 20816-3.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat penentuan ambang <em>baseline</em> Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan kipas bertumpu pegas (<em>flexible</em>) langsung dengan pompa beton (<em>rigid</em>).</p>
  </details>
  <details>
  <summary><h3>B. Normalisasi Terhadap Beban dan Daya</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perbandingan apel dengan jeruk saat mesin bekerja pada persentase beban berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung indikator ternormalisasi (misal `arus/beban` atau `suhu naik ΔT`) [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Suhu rumah bantalan $68\,^\circ\text{C}$ di siang hari ($38\,^\circ\text{C}$ ambient) jauh lebih dingin secara mekanis daripada $65\,^\circ\text{C}$ di malam hari ($22\,^\circ\text{C}$ ambient). Gunakan kenaikan suhu $\Delta T = T_{\text{bantalan}} - T_{\text{ambient}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T = T_{\text{ukur}} - T_{\text{ambient}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selalu suhu ruang mesin/ambient sebagai tag pembanding wajib di tiap area.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Siang hari: $\Delta T = 68 - 38 = 30\,^\circ\text{C}$; malam hari: $\Delta T = 65 - 22 = 43\,^\circ\text{C}$ (malam hari ternyata $+13\,^\circ\text{C}$ lebih panas secara beban termal) [S4]. Latihan: hitung $\Delta T$ bila bantalan $72\,^\circ\text{C}$ pada ambient $30\,^\circ\text{C}$ dibanding $68\,^\circ\text{C}$ pada ambient $20\,^\circ\text{C}$ (jawaban: $42\,^\circ\text{C}$ vs $48\,^\circ\text{C}$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas perhitungan perpindahan panas detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari alarm palsu musiman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas suhu absolut tunggal untuk area tropis panas dan ruang ber-AC.</p>
  </details>
  <details>
  <summary><h3>C. Membentuk Pustaka Ambang Standar per Keluarga Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan template ambang dan filter terbaik agar mudah disalin ke pabrik cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan waktu <em>setup</em> memakai <em>template</em> keluarga aset [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Menyalin aturan alarm teruji (<em>asset class template</em>) untuk pompa sentrifugal, kompresor sekrup, atau <em>gearbox</em> mempercepat proyek ekspansi dan menjaga keseragaman standar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan waktu $= (t_{\text{manual}} - t_{\text{template}}) / t_{\text{manual}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tetap <em>fine-tuning</em> berbasis <em>baseline</em> lokal setelah 30 hari pertama berjalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyiapkan aturan 12 pompa baru secara manual memakan $24$ jam, sedangkan menyalin <em>template</em> hanya $6$ jam (hemat $18/24 = 75\%$) [S4]. Latihan: berapa jam dihemat pada 20 unit bila waktu per unit turun dari 2 jam menjadi 0,5 jam? (jawaban: $30$ jam).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengabaikan perbedaan spesifikasi OEM lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan <em>read-across</em> Buku 31.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin ambang tanpa memeriksa ulang ukuran daya dan kecepatan motor.</p>
  </details>
  <details>
  <summary><h3>D. Benchmarking Kinerja Alarm Antar-Area Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rasio alarm/aset dan kualitas data antar-lini produksi secara adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung metrik <em>alarm per monitored asset</em> untuk perbandingan lintas area [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Area A dengan 100 mesin tidak adil dibandingkan jumlah alarm mentahnya dengan Area B yang hanya punya 20 mesin. Normalisasi dengan jumlah aset termonitor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas alarm $= N_{\text{alarm/bulan}} / N_{\text{aset}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sandingkan densitas alarm bersama <em>DQI</em> agar area berdata mati tidak tampak sebagai pemenang semu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Area A: $120$ alarm / $60$ aset $= 2{,}0$ alarm/aset/bulan; Area B: $60$ alarm / $20$ aset $= 3{,}0$ alarm/aset/bulan (Area A lebih stabil $33{,}3\%$) [S2]. Latihan: bandingkan Area C ($90$ alarm / $45$ aset) dan Area D ($100$ alarm / $40$ aset) (jawaban: $2{,}0$ vs $2{,}5$ alarm/aset).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengulas <em>benchmarking</em> finansial industri penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan konten visual Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi penghargaan kepada area ber-alarm terendah padahal 40% sensornya sedang offline.</p>
  </details>
  <details>
  <summary><h3>E. Tinjauan Kuartalan Pergeseran Populasi (Fleet Drift)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi masalah sistemik seperti mutu pelumas buruk atau perubahan bahan baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran median seluruh populasi mesin dalam satu kuartal [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Jika hanya 1 pompa naik, itu masalah unit; bila seluruh 8 pompa naik bersamaan sebesar $+20\%$, curigai penyebab bersama seperti suhu air pendingin naik atau perubahan viskositas fluida.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran populasi $= (\text{Med}_{Q2} - \text{Med}_{Q1}) / \text{Med}_{Q1} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kuartal berjalan dengan kuartal yang sama tahun lalu untuk menghilangkan efek musim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Median getaran 10 pompa naik serentak dari $1{,}00$ ke $1{,}25$ mm/s ($+25\%$) — langsung mengarahkan audit ke perubahan tekanan <em>suction header</em> [S4]. Latihan: hitung persen pergeseran bila median bergerak dari $1{,}60$ ke $1{,}84$ mm/s (jawaban: $+15\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Analisis akar masalah proses detail berada di luar cakupan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan tinjauan kuartalan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menangani 10 mesin naik serentak dengan mengganti bantalan satu per satu tanpa memeriksa <em>header</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Dashboard Trending dan Komunikasi Visual</h2></summary>
<p><strong>Catatan:</strong> Menyajikan kondisi kesehatan mesin dan kesehatan sistem alarm agar mudah dibaca dalam hitungan detik.</p>
  <details>
  <summary><h3>A. Hirarki Tiga Lapis Dashboard (Eksekutif, Manajer, Analis)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan kepadatan informasi berdasarkan peran pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah metrik optimal untuk masing-masing lapisan layar [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Satu <em>dashboard</em> tidak bisa melayani semua orang: <strong>Eksekutif</strong> butuh 3–5 KPI kesehatan &amp; biaya; <strong>Manajer/Planner</strong> butuh <em>Watchlist</em> &amp; SLA; <strong>Analis</strong> butuh <em>trend</em>, <em>spectrum</em>, dan <em>waveform</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio keterbacaan: $\le 5$ kartu KPI pada layar eksekutif vs $10\text{–}15$ grafik pada layar analis [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>drill-down</em> berjenjang: klik satu area merah di layar manajer langsung membuka daftar mesin dan trennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyederhanakan layar pagi dari 22 grafik menjadi 5 kartu utama memangkas waktu tinjauan rapat dari 15 menit menjadi 3 menit (hemat $80\%$) [S1]. Latihan: bila rapat berlangsung 260 hari kerja/tahun, berapa jam dihemat dengan memangkas 12 menit/hari? (jawaban: $52$ jam/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>frontend web coding</em> (milik Bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan penyajian Blok 6 <em>Presentation</em> ISO 13374 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan seluruh grafik spektrum mentah di halaman pertama laporan direksi.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan Warna yang Konsisten dan Ramah Buta Warna</h3></summary>
  <p><strong>Catatan:</strong> Memastikan status bahaya tetap terbaca jelas oleh seluruh personel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi rasio ketegasan label teks/ikon pendamping warna [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hindari mengandalkan merah vs hijau semata. Pasangkan selalu warna dengan <strong>bentuk ikon atau teks status</strong> (`OK`, `WARN`, `CRIT`, `OFFLINE`) agar ramah bagi pembaca buta warna dan cetakan hitam-putih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar 4 warna maksimum: Hijau (Normal/B), Kuning/Oranye (Alert/C), Merah (Danger/D), Abu-abu (Offline/No Data) [S1, S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan warna khusus Abu-abu bagi sensor <em>offline</em> sehingga tidak salah terbaca sebagai hijau (sehat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 mesin, 30 Hijau, 5 Kuning, 2 Merah, dan 3 Abu-abu (<em>offline</em>): ketersediaan pemantauan aktual $= 37/40 = 92{,}5\%$ [S1]. Latihan: bila 4 dari 50 mesin berstatus Abu-abu, hitung persen cakupan pemantauan aktifnya (jawaban: $92\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas desain grafis umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari salah tafsir cepat di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan gradasi warna pelangi terang pada seluruh latar belakang kartu normal.</p>
  </details>
  <details>
  <summary><h3>C. Menampilkan Garis Ambang dan Anotasi Kejadian di Grafik</h3></summary>
  <p><strong>Catatan:</strong> Memberi konteks pada kurva tren agar mata langsung melihat jarak menuju bahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah setiap grafik tren memuat garis `Alert`, `Danger`, dan anotasi perbaikan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Garis kurva yang melayang tanpa sumbu ambang horizontal membingungkan pembaca. Tambahkan garis putus-putus `Alert` / `Danger` serta pin tanggal <em>overhaul</em> atau ganti bantalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan grafik $= N_{\text{grafik\_beranotasi}} / N_{\text{total\_grafik}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai sumbu vertikal Y dari nol (`0`) untuk besaran getaran/arus agar kemiringan tidak menyesatkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membandingkan grafik yang mulai dari `0` vs `2,5`: kenaikan dari `2,6` ke `2,9` mm/s tampak sebagai lonjakan visual $4\times$ lipat bila dipotong, padahal sebenarnya hanya naik $+11{,}5\%$ [S1]. Latihan: hitung persen kenaikan aktual dari $2{,}8$ ke $3{,}5$ mm/s (jawaban: $+25\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas statistik visualisasi akademis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang pembacaan <em>slope</em> Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong sumbu Y untuk membuat grafik laporan tampak lebih dramatis.</p>
  </details>
  <details>
  <summary><h3>D. KPI Kesehatan Sistem Alarm pada Satu Kartu Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan angka <em>alarm rate</em>, <em>chattering</em>, <em>stale</em>, dan <em>Top 10</em> di layar manajer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi status kesehatan sistem alarm dari 4 KPI utama ISA-18.2 [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Seperti mesin, sistem alarm itu sendiri perlu dipantau kesehatannya: rata-rata laju alarm, jumlah <em>stale alarms</em> ($&gt;24$ jam aktif), jumlah <em>chattering</em>, dan pangsa <em>Top 10</em> [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target acuan: <em>stale alarms</em> $&lt; 5$/hari; pangsa <em>Top 10</em> $\approx 1\text{–}5\%$; <em>chattering</em> $= 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau 4 kartu KPI ini selama 5 menit di rapat mingguan bersama tim keandalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik dengan <em>stale</em> $= 3$ (lulus $&lt;5$), <em>chattering</em> $= 0$ (lulus), <em>Top 10</em> $= 12\%$ (perlu perbaikan $&gt;5\%$), dan <em>SLA</em> $= 92\%$ mencatat $3/4 = 75\%$ KPI hijau [S2]. Latihan: jika bulan depan <em>Top 10</em> turun ke $4\%$, berapa skor KPI hijau? (jawaban: $4/4 = 100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan KPI operator ruang kontrol DCS.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan metrik Bab 3 &amp; Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menampilkan jumlah mesin rusak tanpa memantau kesehatan mesin alarmnya.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Dashboard Mati (Usability &amp; Review)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan layar yang dibangun benar-benar dipakai dalam rapat operasi harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur tingkat pemakaian aktif (<em>adoption rate</em>) <em>dashboard</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Dasbor tercanggih pun gagal bila tidak pernah dibuka. Lacak jumlah tampilan/login mingguan serta buang grafik yang tidak lagi dibahas dalam 2 bulan berturut-turut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat adopsi $= N_{\text{rapat\_pakai\_dashboard}} / N_{\text{total\_rapat}} \times 100\%$ (target $\ge 90\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>dashboard</em> langsung pada proyektor rapat mingguan sebagai satu-satunya bahan bacaan bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 11 dari 12 rapat jadwal mingguan memakai layar dasbor langsung, adopsi $= 11/12 = 91{,}7\%$ [S4]. Latihan: bila hanya 6 dari 12 rapat menggunakannya, berapa persen adopsinya? (jawaban: $50\%$; perlu penyederhanaan tampilan).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>UX research</em> aplikasi konsumen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga nilai jangka panjang proyek Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dasbor rumit penuh puluhan filter tersembunyi yang hanya dimengerti pembuatnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Tata Kelola Peran dan Keamanan Akses Data CM</h2></summary>
<p><strong>Catatan:</strong> Membagi kewenangan baca, ubah ambang, dan <em>shelving</em> agar konfigurasi tidak rusak akibat perubahan tak sengaja.</p>
  <details>
  <summary><h3>A. Matriks Kewenangan (Role-Based Access Control)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hak operator, analis PdM, dan administrator sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun hak akses minimum (<em>least privilege</em>) untuk 4 peran utama [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Hanya <strong>Reliability Engineer / Admin CM</strong> yang boleh mengubah ambang batas permanen; <strong>Analis</strong> boleh memvalidasi/menutup alarm; <strong>Operator &amp; Planner</strong> cukup akses baca (<em>read-only</em>) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio akun berhak ubah $= N_{\text{admin}} / N_{\text{total\_user}} \times 100\%$ (ideal $\le 10\text{–}15\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit daftar pengguna setiap 6 bulan untuk mencabut akses staf yang sudah mutasi atau berhenti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 pengguna dasbor CM, hanya 4 orang berhak mengubah ambang batas ($4/40 = 10\%$), sisanya 36 bersifat baca/validasi [S2]. Latihan: bila 12 dari 30 akun masih diberi akses admin penuh, berapa persen rasio adminnya? (jawaban: $40\%$; terlalu tinggi, wajib dipangkas).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas keamanan siber jaringan OT/IT mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi keutuhan MADB Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagikan satu akun `admin` bersama ke seluruh shift.</p>
  </details>
  <details>
  <summary><h3>B. Log Audit Perubahan (Siapa, Kapan, Apa, Mengapa)</h3></summary>
  <p><strong>Catatan:</strong> Mencatat seluruh modifikasi ambang dan <em>delay</em> secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kelengkapan catatan alasan pada setiap perubahan ambang [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa jejak audit, saat terjadi kegagalan lolos tidak ada yang tahu siapa yang menaikkan ambang dari $4{,}5$ menjadi $9{,}0$ mm/s dua bulan sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan alasan perubahan $= N_{\text{perubahan\_beralasan}} / N_{\text{total\_perubahan}} \times 100\%$ (target $100\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan nomor tiket MoC atau alasan teknis tertulis sebelum tombol `Save Threshold` aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 perubahan ambang kuartal ini, 18 memiliki tiket alasan lengkap ($18/20 = 90\%$); 2 perubahan tanpa catatan harus segera ditinjau [S2]. Latihan: jika 15 dari 15 perubahan tercatat lengkap, berapa persen kepatuhannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas forensik TI.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang <em>Management of Change</em> Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan perubahan ambang langsung di database tanpa jejak waktu atau nama pengubah.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Jaringan Baca-Saja (One-Way Data Flow)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi sistem kendali pabrik saat mengambil data beban dan putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi rasio tag proses yang berjalan dalam mode <em>read-only</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aplikasi CM membaca data RPM/beban/suhu dari sistem kontrol hanya satu arah (<em>read-only</em> via historian/OPC-UA terisolasi), tanpa pernah mengirim perintah tulis ke mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan isolasi $= N_{\text{tag\_read\_only}} / N_{\text{total\_tag\_proses}} \times 100\%$ (target $100\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koordinasikan setiap penyambungan tag baru bersama tim otomasi dan TI pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 65 tag beban dari sistem kontrol ditarik lewat <em>historian</em> satu arah ($65/65 = 100\%$ aman) [S1]. Latihan: bila 48 dari 50 tag melalui <em>historian</em> satu arah dan 2 masih akses langsung, berapa persen yang belum memenuhi standar? (jawaban: $4\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas konfigurasi <em>firewall</em> atau DMZ (ranah keamanan siber OT).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan integrasi data Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis balik nilai ambang dari perangkat lunak CM langsung ke register PLC.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Serah Terima Saat Rotasi Analis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah hilangnya konteks alarm yang sedang dipantau saat analis cuti atau pindah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase alarm aktif yang sudah memiliki catatan <em>handover</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap akhir minggu atau sebelum cuti, analis wajib menulis ringkasan singkat untuk alarm prioritas Menengah/Tinggi yang masih terbuka (nilai tren, sampel terakhir, dan status WO).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan <em>handover</em> $= N_{\text{tercatat}} / N_{\text{alarm\_terbuka}} \times 100\%$ (target $100\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan catatan serah terima di kolom komentar tiket CM, bukan hanya pesan obrolan pribadi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 8 alarm terbuka sebelum libur panjang, seluruhnya sudah dilengkapi catatan langkah lanjutan ($8/8 = 100\%$) [S4]. Latihan: bila 3 dari 6 alarm terbuka tanpa catatan, berapa persen celah serah terimanya? (jawaban: $50\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas manajemen SDM umum.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi kelangsungan SLA Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan analisis penting hanya di kepala satu analis senior.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi Data dan Aturan Berbagi ke Vendor Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Mengatur izin berbagi data tren saat bekerja sama dengan konsultan atau vendor sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi cakupan akses terbatas waktu (<em>time-boxed</em>) bagi pihak eksternal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Vendor luar yang membantu diagnostik cukup diberi akses baca terbatas pada aset tertentu dan durasi proyek tertentu (misal 30 hari), tanpa akses ke seluruh data produksi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persen akun vendor tepat batas $= N_{\text{terbatas\_waktu}} / N_{\text{total\_vendor}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lampirkan syarat penonaktifan akun otomatis saat kontrak dukungan diagnostik berakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 5 akun vendor eksternal, 4 memiliki masa berlaku otomatis 90 hari dan 1 lupa ditutup ($80\%$ patuh) [S1]. Latihan: bila 3 dari 3 akun vendor telah dinonaktifkan pasca-proyek, berapa persen kepatuhannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Detail hukum kontrak/NDA di luar cakupan teknis buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola akses Bab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi akses permanen seumur hidup kepada vendor yang proyeknya sudah selesai 3 tahun lalu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Management of Change (MoC) untuk Aturan Alarm</h2></summary>
<p><strong>Catatan:</strong> Mengendalikan setiap usulan ubah, tambah, atau hapus ambang agar sistem tidak kembali berantakan.</p>
  <details>
  <summary><h3>A. Membekukan Perubahan Liar (Ad-Hoc Threshold Edits)</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan kebiasaan menaikkan ambang secara diam-diam demi membungkam alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio perubahan resmi melalui MoC dibanding perubahan liar [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Satu perubahan ambang tanpa kajian teknis adalah penyebab utama <strong>threshold drift</strong> — lambat laun ambang naik begitu tinggi hingga alarm tidak pernah berbunyi lagi sebelum mesin meledak [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kepatuhan MoC $= N_{\text{melalui\_MoC}} / N_{\text{total\_perubahan}} \times 100\%$ (target $100\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan audit perbandingan berkala antara tabel MADB resmi dan nilai aktif di sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 perubahan ambang bulan ini, 9 melalui tiket MoC dan 1 diubah langsung ($9/10 = 90\%$; 1 kasus wajib dievaluasi ulang) [S2]. Latihan: bila 16 dari 20 perubahan memakai MoC, hitung persen kepatuhannya (jawaban: $80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas prosedur MoC proses kimia penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga integritas MADB Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan ambang dari $4{,}5$ ke $7{,}1$ mm/s hanya supaya notifikasi ponsel berhenti berbunyi.</p>
  </details>
  <details>
  <summary><h3>B. Alur Persetujuan MoC Alarm (Cepat vs Standar)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penyesuaian kecil <em>Alert</em> dari perubahan ambang Kritis Zona D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu rata-rata persetujuan MoC agar proses tidak lamban [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Terapkan dua jalur: <strong>Jalur Cepat</strong> (ubah <em>deadband</em> / <em>Alert</em> minor, persetujuan 1 <em>Reliability Lead</em>, target $\le 3$ hari) dan <strong>Jalur Standar</strong> (ubah <em>Danger</em>/hapus alarm, wajib tinjauan lintas fungsi + Manajer, target $\le 14$ hari).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata waktu siklus MoC $= \sum t_{\text{tutup}} / N_{\text{MoC}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap MoC menyertakan bukti grafik tren 30 hari sebagai dasar teknis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima MoC jalur cepat selesai dalam 2, 3, 2, 4, dan 4 hari: rata-rata $= 15/5 = 3{,}0$ hari (tepat target) [S2]. Latihan: hitung rata-rata waktu siklus untuk 4 MoC standar berdurasi 8, 10, 12, dan 18 hari (jawaban: $12$ hari; memenuhi $\le 14$ hari).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan prosedur izin kerja fisik/LOTO.</p>
  <h4>Keterkaitan</h4>
  <p>Menyeimbangkan ketertiban dengan kelincahan tim.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan birokrasi ubah <em>deadband</em> $0{,}1$ mm/s dengan modifikasi bejana tekan.</p>
  </details>
  <details>
  <summary><h3>C. Uji Penerimaan (Alarm Acceptance Test) Setelah Perubahan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa aturan baru bekerja benar sebelum ditutup resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat kelulusan pengujian aturan sebelum <em>go-live</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Uji 3 hal sederhana dengan data simulasi: (1) alarm aktif di ambang yang benar, (2) <em>on-delay</em> menahan lonjakan pendek, (3) alarm bersih kembali saat nilai melewati <em>deadband</em> [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelulusan uji $= N_{\text{lulus\_3\_syarat}} / N_{\text{total\_aturan\_baru}} \times 100\%$ (target $100\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan tangkapan layar bukti uji bersama tiket MoC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 12 aturan alarm baru, 11 lulus ketiga uji dan 1 gagal bersih di <em>deadband</em> ($11/12 = 91{,}7\%$; 1 diperbaiki sebelum aktif) [S2]. Latihan: bila 18 dari 20 aturan lulus, berapa persen yang masih perlu perbaikan? (jawaban: $10\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas uji komisioning listrik/FAT sensor.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan sintaks logika di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memproduksi aturan baru tanpa pernah menguji titik <em>clear</em> histeresis.</p>
  </details>
  <details>
  <summary><h3>D. Meninjau Alarm Setelah Modifikasi Mesin (Re-Rating)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan aturan alarm ikut diperbarui bila motor diganti daya atau pompa diubah impelernya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio proyek modifikasi fisik yang diikuti pembaruan alarm CM [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Mengganti motor 150 kW menjadi 350 kW memindahkan mesin dari ISO 20816-3 Group 2 ke Group 1 [S3]. Bila MoC fisik tidak memicu MoC alarm, batas getaran menjadi salah kelompok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterpaduan MoC $= N_{\text{MoC\_fisik\_dengan\_tindak\_CM}} / N_{\text{total\_MoC\_fisik}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan 1 kotak centang wajib di formulir MoC pabrik: `Apakah mengubah parameter/ambang Condition Monitoring?`</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 8 modifikasi mesin tahun ini, 7 telah diperbarui ambang CM-nya ($7/8 = 87{,}5\%$) [S2]. Latihan: jika 10 dari 10 modifikasi mesin diikuti pembaruan CM, berapa persen kepatuhannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas kalkulasi desain ulang mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pembaruan <em>baseline</em> Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti VFD atau ukuran impeler tanpa pernah memberi tahu tim PdM.</p>
  </details>
  <details>
  <summary><h3>E. Tinjauan Tahunan Daftar Alarm Nonaktif (Disabled Audit)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah alarm penting tertinggal dalam kondisi mati permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persen alarm nonaktif yang masih memiliki alasan sah [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Alarm yang dimatikan saat mesin berhenti panjang (<em>mothballed</em>) sering lupa dinyalakan saat mesin kembali beroperasi. Audit tahunan wajib memverifikasi setiap baris `Disabled`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>disabled</em> tak beralasan $= N_{\text{tanpa\_alasan}} / N_{\text{total\_disabled}} \times 100\%$ (target $0\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan ulang segera alarm tanpa alasan sah atau hapus resmi lewat MoC bila aset sudah dipensiunkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit menemukan 15 alarm `Disabled`: 12 berasal dari aset pensiun terverifikasi, 3 ternyata mesin sudah hidup lagi ($20\%$ temuan bahaya segera diaktifkan) [S2]. Latihan: bila 2 dari 20 alarm nonaktif tidak punya justifikasi sah, berapa persen ketidakpatuhannya? (jawaban: $10\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mencakup <em>bypass</em> keselamatan SIS/ESD.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan perlindungan seluruh armada.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan daftar `Disabled` karena merasa tidak pernah ada laporan gangguan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Audit Program Manajemen Alarm dan KPI</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi kesehatan sistem secara menyeluruh menggunakan tolok ukur terukur.</p>
  <details>
  <summary><h3>A. Scorecard 6 KPI Inti Alarm PdM</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kinerja alarm secara seimbang antara beban, ketepatan, dan tindakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor pencapaian total dari 6 KPI bulanan [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Enam KPI inti: (1) <em>Alarm rate/analis</em>, (2) <em>Precision</em> (TP/(TP+FP)), (3) <em>Stale alarms</em>, (4) <em>Chattering</em>, (5) <em>Data Quality Index</em>, dan (6) <em>SLA compliance</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor <em>scorecard</em> $= (\sum \text{KPI lulus} / 6) \times 100\%$ [S2, S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tren 6 bulan berturut-turut, bukan sekadar satu angka bulan terakhir [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bulan ini 5 dari 6 KPI memenuhi target (hanya <em>Precision</em> $72\%$ di bawah target $80\%$), memberi skor $5/6 = 83{,}3\%$ [S4]. Latihan: bila bulan depan seluruh 6 KPI memenuhi target, berapa skornya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan skor finansial perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum metrik Bab 1, 3, 5, 6, dan 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kinerja sistem hanya dari banyaknya alarm yang berhasil dibungkam.</p>
  </details>
  <details>
  <summary><h3>B. Audit Tahunan Mandiri Menggunakan Checklist 10 Butir</h3></summary>
  <p><strong>Catatan:</strong> Menilai kepatuhan terhadap filosofi, dokumentasi MADB, dan MoC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase kematangan tata kelola alarm pabrik [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Audit tahunan memeriksa apakah dokumen <em>Alarm Philosophy</em> mutakhir, MADB sinkron $\ge 98\%$, log <em>shelving</em> tertib, dan seluruh perubahan melewati MoC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor audit $= N_{\text{butir\_lulus}} / 10 \times 100\%$ (sehat $\ge 80\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun <em>action plan</em> bertenggat maksimal 60 hari untuk setiap butir yang gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit internal mencatat 7 lulus dari 10 butir ($70\% &lt; 80\%$); fokus perbaikan triwulan depan pada MADB dan <em>shelving</em> [S2]. Latihan: bila 9 dari 10 butir lulus, apakah memenuhi ambang sehat $80\%$? (jawaban: $90\%$; memenuhi).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan audit sertifikasi ISO eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan <em>roadmap</em> perbaikan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan dokumen filosofi berdebu tanpa pernah diaudit ulang.</p>
  </details>
  <details>
  <summary><h3>C. Menelusuri Kegagalan Terlewat (Post-Mortem FN)</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari setiap <em>breakdown</em> mendadak pada aset termonitor agar tidak terulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kerusakan mendadak yang terdeteksi dini (<em>Catch Rate</em>) [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kali mesin termonitor mengalami <em>trip</em> mendadak, lakukan penelusuran 5 langkah: apakah sensor aktif? apakah data valid? apakah ambang terlalu tinggi? apakah alarm terabaikan? apakah <em>P–F</em> terlalu pendek?</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Catch Rate} = N_{\text{terdeteksi\_dini}} / (N_{\text{terdeteksi\_dini}} + N_{\text{breakdown\_lolos}}) \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan setiap kasus FN sebagai masukan langsung bagi perbaikan aturan MoC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 18 masalah aset termonitor setahun, 15 tertangkap dini dan 3 lolos (<em>breakdown</em>), maka <em>Catch Rate</em> $= 15/18 = 83{,}3\%$ [S4]. Latihan: bila tahun depan 19 dari 20 masalah tertangkap dini, hitung kenaikan poin persentase <em>Catch Rate</em> (jawaban: $95\%$; naik $+11{,}7$ poin persentase).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>Root Cause Analysis</em> mekanis penuh (milik rumpun FMEA).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran evaluasi Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan sensor atau vendor tanpa memeriksa catatan <em>alert</em> yang sempat terabaikan.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur Pergeseran Waktu Investigasi per Alarm</h3></summary>
  <p><strong>Catatan:</strong> Menilai efisiensi kerja analis setelah perbaikan deduplikasi dan metadata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jam analis yang dihemat dalam setahun [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Rasionalisasi yang baik tidak hanya mengurangi <em>jumlah</em> alarm, tetapi juga mempercepat waktu telaah setiap alarm karena metadata, tren, dan tautan <em>FFT</em> sudah tersedia di satu layar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan tahunan $= N_{\text{alarm}} \times (t_{\text{lama}} - t_{\text{baru}}) / 60$ jam [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur waktu telaah sampel 20 alarm sebelum dan sesudah pembenahan dasbor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 600 alarm/tahun, waktu telaah turun dari 25 menit menjadi 12 menit per alarm $\to$ menghemat $600 \times 13/60 = 130$ jam analis/tahun [S4]. Latihan: hitung jam dihemat untuk 480 alarm/tahun bila waktu telaah turun dari 20 menit ke 10 menit (jawaban: $80$ jam/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan analisis penghematan biaya total program (Buku 41).</p>
  <h4>Keterkaitan</h4>
  <p>Bukti efisiensi langsung dari Bab 3 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur jumlah alarm tanpa memantau kemudahan analis membaca konteksnya.</p>
  </details>
  <details>
  <summary><h3>E. Rapat Tinjauan Manajemen Semesteran</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan progres kesehatan alarm dan kebutuhan perbaikan kepada pimpinan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum perubahan metrik sebelum–sesudah dalam satu perbandingan persen [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pertahankan kepercayaan manajemen dengan menyajikan 3 angka kunci: turunnya <em>false positive</em>, naiknya <em>Catch Rate</em>, dan stabilnya <em>DQI</em> data.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persen perbaikan $= (\text{Metrik}_{\text{sekarang}} - \text{Metrik}_{\text{awal}}) / \text{Metrik}_{\text{awal}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup rapat dengan keputusan konkret mengenai dukungan anggaran sensor pengganti atau pembersihan <em>bad actor</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama 6 bulan, <em>false alarm</em> turun dari $40$ ke $10$/bulan ($-75\%$) sementara <em>DQI</em> naik dari $82\%$ ke $96\%$ ($+14$ poin persen) [S4]. Latihan: bila <em>stale alarm</em> turun dari $20$ ke $4$/hari, hitung persen penurunannya (jawaban: $-80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas strategi bisnis korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan hasil audit ke rencana tahun depan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyampaikan laporan penuh istilah teknis tanpa angka perbandingan sebelum–sesudah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu dan Templat Praktis</h2></summary>
<p><strong>Catatan:</strong> Menyediakan contoh utuh pembenahan satu unit pabrik yang berisik beserta 4 templat siap pakai.</p>
  <details>
  <summary><h3>A. Kasus Awal: Unit Kipas dan Pompa Berisik</h3></summary>
  <p><strong>Catatan:</strong> Memotret kondisi sebelum pembenahan pada 25 mesin kritis pabrik semen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung baseline beban alarm dan tingkat <em>false positive</em> kasus nyata [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum pembenahan, 25 mesin (75 sensor) menghasilkan 300 alarm/bulan: 180 di antaranya berasal dari 10 <em>tag bad actor</em>, 60 akibat <em>chattering</em>, dan hanya 45 berujung WO sah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline <em>Precision</em> $= 45/300 = 15\%$; densitas $= 300/25 = 12$ alarm/mesin/bulan [S2, S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik data 30–60 hari pertama dan tandai 4 sumber gangguan terbesar sebelum mengubah satu angka pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pangsa <em>Top 10</em> pada kasus awal $= 180/300 = 60\%$, sedangkan <em>chattering</em> menyumbang $60/300 = 20\%$ [S2]. Latihan: hitung sisa alarm jika kedua kelompok masalah itu ($180+60$) diperiksa dan dipangkas $80\%$ (jawaban: $300 - 192 = 108$ alarm/bulan).</p>
  <h4>Batas cakupan</h4>
  <p>Studi kasus bersifat simulasi rekayasa berpola industri umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh konsep Bab 1–6 secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti seluruh sensor sebelum memetakan distribusi sumber kebisingan.</p>
  </details>
  <details>
  <summary><h3>B. Penerapan Paket Perbaikan 6 Minggu</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan rasionalisasi, <em>deadband</em>, <em>on-delay</em>, deduplikasi, dan validasi <em>DQI</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase pemangkasan alarm palsu pasca-perbaikan 6 minggu [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Minggu 1–2: filosofi &amp; bersihkan <em>bad actor</em>; Minggu 3–4: pasang <em>on-delay</em>, <em>deadband</em> $2\%$, <em>state gate</em> start-up; Minggu 5–6: aktifkan deduplikasi &amp; gerbang analis sebelum CMMS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi alarm $= (300 - 50) / 300 \times 100\% = 83{,}3\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau ketat apakah <em>Catch Rate</em> tetap tinggi (tidak ada kerusakan nyata yang ikut tersaring).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 6 minggu, alarm turun dari 300 ke 50/bulan dengan 42 TP dan 8 FP (<em>Precision</em> melonjak dari $15\%$ ke $42/50 = 84\%$) [S4]. Latihan: hitung kenaikan poin persentase <em>Precision</em> dari awal hingga akhir (jawaban: $+69$ poin persentase).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan perencanaan jangka panjang Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Pembuktian nyata kerangka Bab 3–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan hasil sempurna dalam 3 hari tanpa melalui tahap uji simulasi.</p>
  </details>
  <details>
  <summary><h3>C. Templat Lembar Kerja Rasionalisasi (MADB Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 8 kolom wajib siap pakai dalam format spreadsheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi satu baris templat secara lengkap beserta batas numeriknya [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Kolom inti: `Tag ID`, `Aset/CMMS ID`, `Parameter &amp; Satuan`, `Setpoint Alert/Danger`, `Deadband &amp; Delay`, `Prioritas`, `Aksi &amp; SLA`, `Pemilik/Tanggal MoC`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan baris $= N_{\text{kolom\_terisi}} / 8 \times 100\%$ (target $100\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan versi terkunci sebagai arsip resmi kuartalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh 1 baris lengkap (`P101A-DE-H-VEL`): $8/8$ kolom terisi $= 100\%$; batas $2{,}8 / 4{,}5$ mm/s, DB $0{,}2$ mm/s, <em>delay</em> 3 sampel, prioritas Menengah, aksi tiket P2 $&lt;24$ jam [S2, S3]. Latihan: jika 10 baris diuji dan 2 baris belum mencantumkan SLA, hitung kelengkapan selnya (jawaban: $78/80 = 97{,}5\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Hanya mencakup alarm PdM/CM.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 4.D ke alat kerja harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kolom `Aksi &amp; SLA` karena dianggap terlalu panjang.</p>
  </details>
  <details>
  <summary><h3>D. Templat Formulir MoC Perubahan Ambang (1 Halaman)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format standar pengajuan perubahan aturan alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan data sebelum menyetujui tiket MoC [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Blok wajib: Identitas Tag, Nilai Lama vs Nilai Baru, Alasan Teknis + Bukti Tren 30 Hari, Penilaian Risiko FN, Bukti Uji 3 Syarat (<em>Accept Test</em>), serta Tanda Tangan Persetujuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang deviasi persetujuan: ubah $&gt; \pm 25\%$ pada batas <em>Danger</em> wajib tanda tangan Manajer [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsipkan formulir digital tertaut ke `Tag ID` agar mudah dicari saat audit tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Usulan mengubah batas <em>Danger</em> dari $4{,}5$ ke $5{,}8$ mm/s naik $+28{,}9\% &gt; 25\%$ sehingga otomatis masuk Jalur Standar (wajib Manajer) [S2]. Latihan: apakah perubahan dari $4{,}5$ ke $5{,}0$ mm/s ($+11{,}1\%$) melewati ambang $25\%$? (jawaban: tidak, $+11{,}1\% &lt; 25\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan formulir MoC proses keselamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjalankan disiplin Bab 15 secara praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui perubahan ambang besar hanya lewat pesan singkat tanpa bukti grafik.</p>
  </details>
  <details>
  <summary><h3>E. Templat Checklist Audit Kesehatan Alarm Kuartalan</h3></summary>
  <p><strong>Catatan:</strong> Alat periksa 10 menit untuk memastikan sistem tetap waras sepanjang tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor kesiapan dari 8 butir audit cepat [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Delapan cek cepat: (1) <em>Top 10</em> $&lt;10\%$, (2) <em>stale</em> $&lt;5$/hari, (3) <em>chattering</em> $=0$, (4) <em>DQI</em> $\ge 95\%$, (5) <em>Precision</em> $\ge 80\%$, (6) <em>MADB</em> sinkron $\ge 98\%$, (7) <em>shelved</em> kedaluwarsa $=0$, (8) <em>MoC</em> $=100\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= (\text{Butir Lulus} / 8) \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai butir merah langsung menjadi tugas ber-PIC tunggal pada kuartal berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila 6 dari 8 butir hijau, skor $= 75\%$; fokuskan energi hanya pada 2 butir merah [S2]. Latihan: jika kuartal depan 7 butir hijau, berapa kenaikan poin persentase skornya? (jawaban: $87{,}5\%$; naik $+12{,}5$ poin persentase).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mencakup audit kalibrasi instrumen fisik (Buku 40).</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman operasional Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi semua kotak centang 'OK' tanpa melampirkan bukti angka ekspor sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Jalan Implementasi, Sintesis, dan Rujukan Kunci</h2></summary>
<p><strong>Catatan:</strong> Menyatukan langkah 90 hari pertama hingga keberlanjutan tahunan beserta navigasi ke buku tetangga.</p>
  <details>
  <summary><h3>A. Peta Jalan 90 Hari Pertama dari Sistem Berisik ke Tenang</h3></summary>
  <p><strong>Catatan:</strong> Membagi transformasi menjadi tiga tahap bulanan yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan target terukur di akhir Hari 30, Hari 60, dan Hari 90 [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Bulan 1 (Kendali):</strong> tulis filosofi, bekukan ubah liar, bersihkan <em>Top 10 bad actors</em>. <strong>Bulan 2 (Penalaan):</strong> terapkan <em>delay/deadband/suppression</em> &amp; cek <em>DQI</em>. <strong>Bulan 3 (Integrasi):</strong> rapikan <em>payload</em> CMMS, <em>shelving</em>, dan <em>scorecard</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target progres: reduksi alarm palsu $\ge 50\%$ pada Hari 60 dan $\text{Precision} \ge 80\%$ pada Hari 90 [S2, S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari 1 area percontohan sebelum memperluas ke seluruh pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan dari 240 menjadi 108 alarm palsu di Hari 60 berarti pencapaian $(240-108)/240 = 55\%$ (melampaui target $50\%$) [S2]. Latihan: bila <em>false alarm</em> turun dari 160 ke 64, hitung persen penurunannya (jawaban: $60\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Skala pengadaan perangkat keras baru dibahas di Buku 40 &amp; 41.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh bab menjadi urutan tindakan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merasionalisasi 1.000 sensor serentak di bulan pertama.</p>
  </details>
  <details>
  <summary><h3>B. Memelihara Disiplin Tanpa Kejenuhan Tim</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ritme review bulanan agar hasil baik tidak luntur kembali (<em>backsliding</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio retensi perbaikan 6–12 bulan pasca-proyek [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa review <em>Top 10</em> bulanan dan disiplin MoC, sistem alarm cenderung kembali berisik dalam 6–12 bulan akibat penambahan sensor baru dan modifikasi mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator stabilitas: variasi bulanan jumlah alarm $\le \pm 15\%$ dari rata-rata stabil [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasikan 30 menit tiap akhir bulan sebagai jadwal tetap (<em>protected time</em>) pada kalender tim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rata-rata stabil 50 alarm/bulan, rentang normalnya adalah $42{,}5\text{–}57{,}5$ alarm/bulan ($\pm 15\%$) [S2]. Latihan: bila bulan ini melonjak ke 70 alarm, berapa persen di atas rata-rata stabil 50? (jawaban: $+40\%$; wajib selidiki pemicunya).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>change management</em> umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kelanggengan hasil Bab 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membubarkan tim pengawal segera setelah angka alarm turun di bulan ke-3.</p>
  </details>
  <details>
  <summary><h3>C. Menyiapkan Langkah ke Analitik Lanjut (Tanpa Melompat)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan syarat prasyarat sebelum mencoba teknologi deteksi anomali otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa 4 gerbang kesiapan data sebelum beralih ke analitik lanjut [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Model prediktif modern hanya sebagus data dan alur kerjanya: wajib lulus `DQI &gt;= 95%`, `MADB &gt;= 98%`, `Precision &gt;= 80%`, dan `Umpan Balik WO &gt;= 95%` terlebih dahulu [S1, S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan $= N_{\text{syarat\_lulus}} / 4 \times 100\%$ (wajib $100\%$ sebelum investasi lanjut) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan seluruh pembenahan dasar Buku 39 sebelum menganggarkan proyek perangkat lunak mahal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik dengan <em>DQI</em> $96\%$, <em>MADB</em> $99\%$, <em>Precision</em> $84\%$, tetapi umpan balik WO baru $70\%$ mencatat kesiapan $3/4 = 75\%$ (tunda dulu, bereskan penutupan WO) [S4]. Latihan: jika umpan balik WO naik ke $96\%$, berapa skor kesiapannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas algoritma <em>machine learning</em> (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi anggaran perusahaan dari investasi prematur.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli perangkat lunak <em>AI predictive</em> untuk menutupi data sensor yang penuh <em>gap</em> dan <em>flatline</em>.</p>
  </details>
  <details>
  <summary><h3>D. Navigasi ke Buku Tetangga dalam Seri PdM</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memilih buku rujukan lanjutan sesuai masalah yang dihadapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan teknis lanjutan ke Buku 24, 33, 40, dan 41.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah manajemen alarm stabil: rujuk <strong>Buku 33</strong> untuk spektrum getaran &amp; ISO 20816-3, <strong>Buku 40</strong> untuk sensor/kalibrasi, <strong>Buku 24</strong> untuk alur CMMS penuh, dan <strong>Buku 41</strong> untuk menghitung ROI program PdM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan ekosistem: $5$ buku saling terkait ($100\%$ cakupan siklus PdM dari sensor hingga keputusan bisnis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>link</em> lintas buku ini saat menyusun kurikulum pelatihan tahunan tim keandalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1 analis membaca 5 buku dalam 10 bulan, alokasi rata-rata $= 10/5 = 2$ bulan/buku [S4]. Latihan: jika porsi Buku 39 dipercepat menjadi 1,5 bulan dari 10 bulan, berapa bulan rata-rata tersisa untuk 4 buku lainnya? (jawaban: $2{,}125$ bulan/buku).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengulang isi rinci buku tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga arsitektur seri tetap bersih.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari teori desain akselerometer atau perhitungan ROI penuh di dalam buku alarm.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Rujukan Kunci dan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keempat standar dan buku pegangan primer yang melandasi Buku 39.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi edisi, tahun, dan peran masing-masing referensi utama [S1–S4].</p>
  <h4>Poin bahasan</h4>
  <p>Empat rujukan primer: `[S1]` <strong>ISO 13374-1:2003 / 13374-2:2007</strong> (arsitektur pemrosesan data CM), `[S2]` <strong>ANSI/ISA-18.2-2016 / IEC 62682:2022</strong> (siklus hidup manajemen alarm, <em>deadband/delay</em>, <em>shelving</em>, rasionalisasi), `[S3]` <strong>ISO 20816-3:2022</strong> (batas getaran mesin industri), dan `[S4]` <strong>Mobley (2002) &amp; SMRP BoK (2024)</strong> (metodologi PdM &amp; KPI <em>Work Management</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validitas pustaka primer $= 4/4 = 100\%$ terverifikasi aktif dan relevan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan salinan daftar pustaka ini sebagai acuan resmi dalam dokumen <em>Alarm Philosophy</em> pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 4 rujukan primer, 3 merupakan standar internasional resmi (`ISO/ISA/IEC`) dan 1 merupakan kerangka praktik terbaik industri ($3/4 = 75\%$ standar formal) [S1–S4]. Latihan: bila tim menambahkan 1 manual vendor CM lokal sebagai referensi ke-5, berapa persen proporsi standar formalnya? (jawaban: $3/5 = 60\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Penyesuaian regulasi K3 nasional mengacu pada ketentuan sektor terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 39 secara konsisten.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip edisi lama ISO 10816-3 yang sudah digantikan ISO 20816-3:2022 tanpa catatan.</p>
  </details>
</details>

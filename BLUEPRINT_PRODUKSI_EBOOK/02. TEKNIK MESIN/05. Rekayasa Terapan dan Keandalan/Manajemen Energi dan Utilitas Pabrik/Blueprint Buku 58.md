<h1>Motor dan Daya: Efisiensi Utilitas Listrik</h1>

<h2>Daftar Bab Buku 58</h2>

<p><strong>Identitas:</strong> Bidang 02. TEKNIK MESIN — Cabang 05. Rekayasa Terapan dan Keandalan — Rumpun Manajemen Energi dan Utilitas Pabrik — Blueprint Buku 58 (20 Bab, 104 Subbab).</p>

<p><strong>Batas Cakupan:</strong> Efisiensi utilitas listrik: audit motor (loading, kW, efisiensi aktual); VFD benefits untuk aplikasi variabel (elektronika daya → bidang 04 KELISTRIKAN); power factor correction; losses transformator; audit pencahayaan; pengukuran demand dan peak; quick wins 6–24 bulan. Neraca utilitas pabrik dan manajemen aset utilitas ada di Buku 47 (Rekayasa Terapan dan Keandalan). TIDAK membahas elektronika daya dan VFD desain detail (milik bidang 04 KELISTRIKAN), tidak membahas sistem tenaga dan proteksi (milik bidang 04 KELISTRIKAN), dan tidak membahas tarif listrik dan negosiasi (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Kerangka Audit Utilitas Listrik Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan alur audit energi listrik tingkat industri sesuai ISO 50002:2014 [S3] serta memisahkan peran sistem motor, transformator, koreksi faktor daya, pencahayaan, dan beban puncak tanpa mengambil alih neraca utilitas pabrik milik Buku 47.</p>

  <details>
  <summary><h3>A. Posisi efisiensi listrik dalam utilitas pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kontribusi beban listrik utama pada fasilitas manufaktur tipikal dan batasnya terhadap Buku 47.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan proporsi konsumsi listrik pabrik ke dalam kategori motor, pencahayaan, transformator, dan beban proses lainnya [S2][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur beban listrik industri: motor industri menyerap porsi terbesar energi listrik manufaktur [S2].</li>
    <li>Pemisahan rugi tetap (transformator tanpa beban) dan rugi variabel (beban motor, proses).</li>
    <li>Klasifikasi level audit sesuai ISO 50002:2014 (walkthrough, detail, tingkat investasi) [S3].</li>
    <li>Indeks prioritas titik audit berdasarkan kWh tahunan dan potensi penghematan cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_total = total energi listrik tahunan (kWh/tahun); SEU (Significant Energy Use) = pengguna energi signifikan menurut kerangka audit energi [S3]; P_avg = daya rata-rata (kW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Inventarisasi seluruh feeder utama dan sub-panel motor, pencahayaan, serta utilitas dari diagram satu garis eksisting.</li>
    <li>Hitung pangsa tiap kategori beban: pangsa_i = E_i / E_total × 100%.</li>
    <li>Urutkan beban berdasarkan kontribusi kWh tahunan secara menurun untuk menetapkan daftar SEU.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pabrik mengonsumsi 4.200.000 kWh/tahun dengan motor 2.730.000 kWh (65,0%), pencahayaan 420.000 kWh (10,0%), rugi transformator 168.000 kWh (4,0%), dan lain-lain 882.000 kWh (21,0%).</li>
    <li>Latihan: kelompokkan daftar 12 panel distribusi pabrik ke dalam 4 kategori SEU dan tandai 3 prioritas audit pertama.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan batas energi listrik di dalam pabrik; neraca uap, udara tekan, dan manajemen aset terpadu berada di Buku 47 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemilihan fokus pengukuran di Bab 2 dan seluruh audit sistem pada Bab 4 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai audit dengan langsung mengganti lampu kecil tanpa lebih dulu menghitung pangsa beban motor yang jauh lebih besar [S2].</p>
  </details>

  <details>
  <summary><h3>B. Metodologi audit ISO 50002:2014 pada fasilitas listrik</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan tahapan perencanaan, pengumpulan data, pengukuran, analisis, dan pelaporan audit energi listrik [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rencana audit listrik yang dapat ditelusuri dengan kriteria kelengkapan data dan verifikasi lapangan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap pembukaan dan penetapan ruang lingkup serta batas sistem listrik.</li>
    <li>Pengumpulan data historis beban 12 bulan untuk menangkap variasi musiman.</li>
    <li>Rencana pengukuran lapangan menggunakan power logger dan clamp meter terkalibrasi.</li>
    <li>Catatan pembaruan standar menuju seri ISO 50002-1:2025 untuk audit energi masa kini [S3].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>EnB (Energy Baseline) = garis dasar energi listrik sebelum intervensi; EnPI (Energy Performance Indicator) = indikator kinerja energi spesifik (misalnya kWh/ton produk) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan batas pengukuran (boundary) dan daftar instrumen berakurasi kelas yang sesuai.</li>
    <li>Rekam profil arus, tegangan, daya aktif (kW), daya reaktif (kvar), dan faktor daya minimal 1 siklus produksi penuh.</li>
    <li>Verifikasi neraca rekonsiliasi antara pembacaan meter utama dan penjumlahan sub-meter (toleransi selisih lazim ≤ 5%).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: meter utama mencatat 350.000 kWh/bulan sedangkan jumlah 6 sub-meter hanya 329.000 kWh; terdapat celah 21.000 kWh (6,0%) yang mengindikasikan rugi trafo atau beban tak terukur.</li>
    <li>Latihan: susun tabel rencana pengukuran 7 hari untuk satu MCC pompa pendingin.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi ISO 50001 organisasi penuh maupun negosiasi kontrak tarif listrik utilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemetaan SEU dari subbab A dan menjadi kerangka dokumentasi untuk audit motor (Bab 4) hingga pencahayaan (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil satu kali pengukuran sesaat pada jam istirahat lalu mengekstrapolasinya sebagai konsumsi tahunan penuh [S3].</p>
  </details>

  <details>
  <summary><h3>C. Profil beban dasar, faktor beban, dan faktor utilitas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung metrik dasar pola pemakaian listrik agar potensi efisiensi motor dan demand puncak terbaca objektif [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung load factor (LF), diversity factor, dan jam operasi ekuivalen dari data logger 15 menit [S2][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara daya rata-rata, daya puncak, dan energi selama periode ukur.</li>
    <li>Interpretasi load factor rendah pada fasilitas multi-shift.</li>
    <li>Pembedaan beban dasar (base load) saat pabrik berhenti dari beban produksi aktif.</li>
    <li>Deteksi kebocoran daya siaga (standby draw) pada jam non-produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LF = P_avg / P_max (tanpa dimensi, 0–1); E = Σ(P_i × Δt_i) dalam kWh; t_eq = E / P_max (jam operasi ekuivalen beban penuh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil deret waktu daya aktif P_i pada interval Δt = 0,25 jam (15 menit).</li>
    <li>Hitung P_avg = E_total / T_total dan identifikasi nilai P_max pada interval integrasi yang sama.</li>
    <li>Bandingkan base load akhir pekan terhadap daya rata-rata hari kerja untuk mengkuantifikasi potensi pemadaman terjadwal.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada periode 720 jam, E = 288.000 kWh dan P_max = 600 kW, maka P_avg = 400 kW dan LF = 400 / 600 = 0,667 (66,7%).</li>
    <li>Latihan: hitung jam operasi ekuivalen t_eq untuk beban 180.000 kWh dengan P_max = 450 kW.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan dibatasi pada kuantitas energi dan daya aktif; tidak membahas komponen penalti kVA atau tarif waktu pakai utilitas [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi pengukuran demand dan peak shaving pada Bab 16 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan daya sesaat puncak (1 detik) sebagai pembagi load factor sehingga nilai LF tampak jauh lebih rendah dari kondisi integrasi 15 menit.</p>
  </details>

  <details>
  <summary><h3>D. Indikator kinerja energi (EnPI) utilitas listrik</h3></summary>
  <p><strong>Catatan:</strong> Merancang metrik kinerja terukur untuk memantau motor, transformator, pencahayaan, dan fasilitas listrik secara konsisten [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan menormalisasi EnPI listrik yang relevan dengan volume produksi dan kondisi lingkungan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda metrik absolut (kWh/bulan) versus metrik intensitas (kWh/unit produksi).</li>
    <li>Normalisasi terhadap variabel penggerak beban seperti tonase produksi atau jam operasi.</li>
    <li>Penggunaan efisiensi spesifik sistem (kW per m³/menit aliran atau W/m² pencahayaan).</li>
    <li>Pemantauan tren CUSUM untuk mendeteksi deviasi dini setelah retrofit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SEC = E / Q (kWh per unit output); LPD = P_lampu / A (W/m² luas lantai) [S7]; η_sys = P_output_berguna / P_input_listrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi variabel penggerak paling kuat dengan regresi linear sederhana antara E dan Q.</li>
    <li>Tetapkan nilai EnB dan batas peringatan (misalnya deviasi +5% dari garis dasar).</li>
    <li>Lakukan pelacakan bulanan untuk memisahkan efek penghematan efisiensi dari penurunan volume produksi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: sebelum perbaikan, E = 120.000 kWh untuk Q = 4.000 ton (SEC = 30,0 kWh/ton); sesudah perbaikan, E = 108.000 kWh untuk Q = 3.900 ton (SEC = 27,7 kWh/ton), turun 7,7%.</li>
    <li>Latihan: evaluasi apakah penurunan energi 10% saat output turun 12% merupakan perbaikan efisiensi nyata.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang sistem SCADA otomatis; fokus pada formulasi metrik EnPI dan cara memvalidasinya dalam audit [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan evaluasi keberhasilan program quick wins 6–24 bulan pada Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim keberhasilan efisiensi hanya dari turunnya kWh total tanpa menormalisasi terhadap penurunan output pabrik.</p>
  </details>

  <details>
  <summary><h3>E. Keselamatan kerja pengukuran dan verifikasi lapangan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum disiplin keselamatan listrik dasar bagi auditor mekanik-energi saat mengambil data arus, tegangan, dan daya [S2][S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa pra-ukur yang memenuhi praktik kerja aman dan integritas data di panel tegangan rendah [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggolongan panel dan risiko busur listrik (arc flash) serta kontak tidak sengaja.</li>
    <li>Penggunaan alat pelindung diri dan instrumen kategori pengukuran (CAT III / CAT IV) yang sesuai.</li>
    <li>Prosedur pemasangan tang arus (CT clamp) dan penjepit tegangan tanpa mengganggu produksi.</li>
    <li>Pengenalan kondisi abnormal (terminal panas, dengung trafo, kabel terkelupas) saat inspeksi visual/termografi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CAT III = kategori instrumen untuk sirkuit distribusi gedung/panel; CAT IV = sumber utilitas/service entrance; LOTO = lockout/tagout untuk isolasi energi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lakukan inspeksi visual panel sebelum membuka pintu dan pastikan ada pendamping listrik berlisensi.</li>
    <li>Verifikasi rentang tegangan dan kategori CAT meter sebelum menghubungkan probe ke busbar.</li>
    <li>Catat tanggal kalibrasi instrumen, arah panah CT, dan urutan fasa agar nilai kW serta faktor daya tidak bertanda negatif.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pemasangan satu CT terbalik pada sistem tiga fasa seimbang menyebabkan pembacaan daya total turun dari 100% menjadi sekitar 33,3%, memicu galat analisis besar.</li>
    <li>Latihan: buat daftar periksa keselamatan 8 butir sebelum memasang power quality logger pada panel MCC 400 V.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan manual desain proteksi sistem tenaga, perhitungan arus hubung singkat, atau regulasi K3 kelistrikan detail (bidang 04 KELISTRIKAN) [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menyertai seluruh kegiatan pengukuran praktis pada Bab 2, Bab 4, Bab 10, Bab 13, dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah panah CT atau urutan fasa saat memasang logger sehingga faktor daya dan kW tercatat keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Instrumentasi, Pengukuran, dan Kualitas Data Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemilihan instrumen ukur daya listrik, prinsip pengukuran tiga fasa, pencatatan profil waktu, dan koreksi ketidakpastian agar hasil audit motor maupun utilitas pabrik layak dipakai sebagai dasar keputusan investasi [S2][S3].</p>

  <details>
  <summary><h3>A. Pengukuran tegangan, arus, dan daya tiga fasa sejati</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pengukuran nilai efektif sejati (true-RMS) dengan rata-rata terarah pada beban motor dan penggerak modern [S2][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya aktif, reaktif, semu, serta memilih instrumen true-RMS untuk beban nonlinear [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep true-RMS pada gelombang terdistorsi akibat penyearah dan beban elektronik.</li>
    <li>Rumus daya tiga fasa seimbang dan pengukuran metode dua wattmeter / tiga wattmeter.</li>
    <li>Dampak ketidakseimbangan tegangan kecil terhadap arus fasa dan rugi motor.</li>
    <li>Seleksi probe tegangan dan rasio CT agar resolusi bacaan optimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S = √3 · V_LL · I_L (kVA); P = S · PF (kW); Q = √(S² − P²) (kvar); V_unb = ΔV_max / V_avg × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur ketiga tegangan fasa-ke-fasa (V_AB, V_BC, V_CA) dan ketiga arus fasa (I_A, I_B, I_C).</li>
    <li>Hitung nilai rata-rata dan persentase ketidakseimbangan tegangan terhadap batas operasi motor.</li>
    <li>Gunakan analyzer true-RMS bila terdapat penggerak kecepatan variabel atau catu daya switching.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 380 V menarik 110 A dengan PF = 0,85; S = √3 × 380 × 110 / 1000 = 72,40 kVA dan P = 72,40 × 0,85 = 61,54 kW.</li>
    <li>Latihan: hitung persentase ketidakseimbangan tegangan untuk V_AB = 402 V, V_BC = 398 V, dan V_CA = 391 V.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pengukuran audit tegangan rendah dan menengah sisi pelanggan; tidak membahas teori transduser proteksi gardu induk (bidang 04 KELISTRIKAN) [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi akurasi seluruh perhitungan efisiensi motor di Bab 4 dan koreksi faktor daya di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan clamp meter non-true-RMS pada jalur yang terhubung ke beban harmonik sehingga arus terbaca lebih rendah dari nilai sebenarnya.</p>
  </details>

  <details>
  <summary><h3>B. Konfigurasi data logger dan interval pencuplikan beban</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan durasi logging, interval pencatatan, dan sinkronisasi waktu untuk audit profil beban listrik [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang jadwal perekaman data logger untuk menangkap puncak sesaat sekaligus tren harian [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan interval pencatatan: 1 menit untuk diagnosa start motor, 15 menit untuk profil demand.</li>
    <li>Durasi perekaman minimal 7 hari untuk menangkap pola shift kerja dan akhir pekan [S4].</li>
    <li>Kapasitas memori dan sinkronisasi jam instrumen dengan jam produksi pabrik.</li>
    <li>Penyaringan lonjakan data (outlier) saat transien penyalaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>N_sample = (T_jam × 60) / Δt_menit; E_interval = P_avg,i × (Δt_menit / 60).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan tujuan perekaman (audit energi, pelacakan puncak demand, atau analisis harmonik).</li>
    <li>Hitung jumlah titik data dan pastikan kapasitas penyimpanan serta baterai cadangan memadai.</li>
    <li>Sinkronkan catatan waktu log produksi dengan stempel waktu logger sebelum menganalisis grafik.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: perekaman 7 hari penuh (168 jam) dengan interval 15 menit menghasilkan 168 × 4 = 672 baris data per parameter listrik.</li>
    <li>Latihan: hitung kapasitas sampel untuk logger 3 fasa selama 14 hari pada interval 5 menit.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman SCADA atau basis data deret waktu industri berskala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang pengambilan data aktual pada Bab 16 (demand dan peak) serta verifikasi penghematan Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur interval pencatatan terlalu jarang (misalnya 1 jam) sehingga puncak beban 15 menit yang memicu denda demand tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>C. Ketidakpastian ukur, kalibrasi, dan rekonsiliasi data</h3></summary>
  <p><strong>Catatan:</strong> Menilai batas kesalahan pengukuran lapangan agar klaim penghematan audit berada di atas derau instrumen [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan ketidakpastian gabungan perhitungan daya dan memvalidasi konsistensi dengan rekening listrik [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber galat: kelas akurasi CT, kesalahan fasa CT, resolusi tegangan, dan posisi penjepit.</li>
    <li>Perambatan ketidakpastian sederhana untuk perkalian daya P = √3·V·I·PF.</li>
    <li>Pentingnya sertifikat kalibrasi berkala untuk auditor energi.</li>
    <li>Rekonsiliasi hasil audit terhadap kWh historis utility meter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>u_rel(P) ≈ √(u_V² + u_I² + u_PF²) untuk galat tak berkorelasi; galat rekonsiliasi = |E_audit − E_meter| / E_meter × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat kelas akurasi setiap sensor dari lembar spesifikasi pabrikan.</li>
    <li>Hitung batas ketidakpastian daya P dan energi tahunan E sebelum mempresentasikan ROI.</li>
    <li>Bila selisih rekonsiliasi melampaui 5%, periksa beban tak terukur, jadwal libur, atau kesalahan rasio CT.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: bila u_V = 0,5%, u_I = 1,5%, dan u_PF = 1,0%, maka u_rel(P) = √(0,5² + 1,5² + 1,0²) = 1,87%.</li>
    <li>Latihan: evaluasi apakah klaim penghematan 1,5% pada sebuah pompa dapat dibuktikan jika ketidakpastian ukur total adalah 2,2%.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan pendekatan rekayasa dasar untuk ketidakpastian audit energi; analisis metrologi formal GUM berada di luar cakupan buku [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi integritas angka penghematan pada analisis quick wins Bab 19 dan verifikasi M&V Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan estimasi penghematan hingga tiga angka di belakang koma padahal ketidakpastian alat ukur mencapai 2%.</p>
  </details>

  <details>
  <summary><h3>D. Inspeksi termografi inframerah dan deteksi rugi sambungan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kamera termal sebagai pelengkap audit untuk menemukan rugi kontak panas pada panel motor dan trafo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi titik panas abnormal akibat resistansi kontak tinggi atau ketidakseimbangan beban [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara rugi resistif P_rugi = I²R dan kenaikan suhu lokal (ΔT).</li>
    <li>Pengaturan emisivitas permukaan logam telanjang versus kabel berisolasi.</li>
    <li>Klasifikasi tingkat keparahan berdasarkan ΔT terhadap fasa pembanding.</li>
    <li>Pemeriksaan bushing transformator, terminal kontaktor, dan koneksi bank kapasitor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_rugi = I² · R (W); ΔT = T_hotspot − T_ref (°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil citra termal saat panel berada pada beban operasi normal (minimal 40% beban nominal).</li>
    <li>Catat beban arus sesaat pada saat pengambilan foto agar ΔT dapat dibandingkan secara adil.</li>
    <li>Dokumentasikan foto visual pendamping guna memudahkan tim pemeliharaan menindaklanjuti.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: terminal yang mengalami kenaikan resistansi dari 0,1 mΩ menjadi 2,5 mΩ pada arus 200 A menimbulkan rugi kontak melonjak dari 4 W menjadi 100 W.</li>
    <li>Latihan: bandingkan foto termal tiga fasa terminal kabel yang menunjukkan 42 °C, 44 °C, dan 71 °C pada arus seimbang.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Termografi dipakai sebagai alat diagnostik pendamping audit energi, bukan pengganti prosedur uji dielektrik atau proteksi listrik [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemeriksaan transformator (Bab 13) dan keselamatan bank kapasitor (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai suhu absolut tanpa memperhitungkan emisivitas rendah pada busbar tembaga mengilap sehingga titik panas tampak normal.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi basis data peralatan listrik pabrik</h3></summary>
  <p><strong>Catatan:</strong> Merancang struktur inventarisasi nameplate motor, transformator, panel kapasitor, dan luminer agar mudah diperbarui [S2][S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat register aset listrik siap audit yang menyimpan spesifikasi nameplate dan jam operasi aktual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Atribut wajib nameplate motor: kW, V, I, rpm, Hz, PF, kelas efisiensi IE, dan frame.</li>
    <li>Atribut transformator: kVA, rasio tegangan, kelompok vektor, impedansi, dan usia.</li>
    <li>Atribut pencahayaan: jenis lampu, watt sistem (termasuk ballast/driver), jumlah titik, dan jam nyala.</li>
    <li>Pengkodean unik lokasi feeder untuk mempermudah audit ulang tahunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Register aset terstruktur dengan kunci primer ID_Aset yang menautkan lokasi feeder, rating nameplate, status operasi, dan hasil pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil foto jelas setiap nameplate saat walkthrough agar salah catat dapat diminimalkan.</li>
    <li>Klasifikasikan setiap aset menurut kekritisan operasi dan perkiraan jam jalan per tahun.</li>
    <li>Tandai data yang hilang atau nameplate yang tidak terbaca untuk pengukuran verifikasi lanjutan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: dari inventaris 60 motor, 12 motor ≥ 37 kW mencakup 74% total daya terpasang sehingga difokuskan untuk logging penuh terlebih dahulu.</li>
    <li>Latihan: rancang templat tabel inventarisasi 10 kolom untuk area utilitas kompresor dan pompa.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sistem CMMS atau manajemen aset menyeluruh pada Buku 47 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan data terstruktur untuk seluruh audit motor (Bab 4–6), trafo (Bab 13), dan pencahayaan (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat daya nominal lampu LED atau motor tanpa memasukkan daya rugi ballast/driver atau kondisi gulung ulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Dasar Mesin Motor Induksi dan Kelas Efisiensi IEC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip rugi daya pada motor induksi tiga fasa, membaca kelas efisiensi internasional IEC 60034-30-1:2014 [S1], serta memahami implikasi efisiensi pada beban parsial sebelum masuk ke audit lapangan.</p>

  <details>
  <summary><h3>A. Arsitektur dan komponen rugi motor induksi tiga fasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lima komponen rugi energi yang membedakan motor standar dan motor efisiensi tinggi [S1][S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci kelima jenis rugi internal motor dan kaitannya dengan parameter desain maupun kondisi operasi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi stator tembaga (I²R) dan pengaruh suhu belitan.</li>
    <li>Rugi rotor tembaga/aluminium yang berbanding lurus dengan slip.</li>
    <li>Rugi inti besi (histeresis dan arus eddy) yang relatif konstan terhadap beban.</li>
    <li>Rugi gesekan-angin (windage) dan rugi beban tambahan (stray load loss).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η = P_out / P_in = P_out / (P_out + ΣP_loss); P_loss = P_st + P_rt + P_core + P_fw + P_sll.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pisahkan rugi tetap (P_core + P_fw) dari rugi variabel yang bergantung kuadrat arus beban (P_st + P_rt + P_sll).</li>
    <li>Gunakan neraca daya pada titik beban nominal untuk membandingkan dua desain motor sekelas.</li>
    <li>Periksa pengaruh ventilasi kotor yang menaikkan suhu operasi dan resistansi belitan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 75 kW dengan efisiensi 94,7% memiliki P_in = 79,20 kW dan total rugi 4,20 kW yang berubah menjadi panas di dalam bodi motor.</li>
    <li>Latihan: jika rugi tetap mencakup 30% dari total rugi beban penuh, hitung besar rugi tetap dalam kW untuk contoh tersebut.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku efisiensi sistem; tidak menurunkan persamaan medan elektromagnetik Maxwell maupun desain lilitan stator [S1][S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan ilmiah bagi perbandingan kelas IE (subbab B) dan uji lapangan motor (Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rugi motor selalu tetap 5% dari daya input pada semua tingkat pembebanan dari 0% hingga 100%.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi efisiensi IEC 60034-30-1:2014 (IE1 hingga IE4)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas cakupan daya, jumlah kutub, frekuensi, dan batas nilai efisiensi standar IE1 sampai IE4 [S1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kelas efisiensi IE motor berdasarkan daya nominal, jumlah kutub, dan frekuensi operasi 50/60 Hz [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan IEC 60034-30-1:2014: motor AC line-operated 0,12 kW–1.000 kW, 50–1.000 V, 2/4/6/8 kutub [S1].</li>
    <li>Arti IE1 (Standard), IE2 (High), IE3 (Premium), dan IE4 (Super-Premium) [S1].</li>
    <li>Hubungan jumlah kutub dan efisiensi nominal pada daya yang sama.</li>
    <li>Metode uji efisiensi terstandar mengacu pada IEC 60034-2-1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IE1 < IE2 < IE3 < IE4 pada rating kW, kutub (p), dan frekuensi (f) yang sama; ΔP = P_out × (1/η_lama − 1/η_baru).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cocokkan data nameplate (kW, frekuensi, kecepatan sinkron/kutub) terhadap tabel efisiensi IEC 60034-30-1:2014 [S1].</li>
    <li>Hitung selisih daya input ΔP dan energi tahunan ΔE untuk jam operasi aktual.</li>
    <li>Pastikan perbandingan menggunakan metode uji yang setara (tidak mencampur efisiensi nominal lama dan baru).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menaikkan motor 75 kW (6000 jam/tahun) dari IE1 (η = 0.914, P_in = 82.06 kW) ke IE3 (η = 0.947, P_in = 79.20 kW) menurunkan daya input sebesar 2.86 kW dan menghemat 17,157 kWh/tahun [S1].</li>
    <li>Latihan: hitung penghematan kWh/tahun tambahan jika beralih dari IE3 (94,7%) ke IE4 (96,0%) pada jam operasi yang sama.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup motor AC yang dioperasikan langsung dari jaringan (line-operated); motor servo khusus atau IE5 berbasis magnet permanen dibahas sekilas sebagai konteks.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk perhitungan kelayakan retrofit motor pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi motor 2 kutub dengan motor 6 kutub pada daya sama tanpa menyesuaikan baris tabel IEC 60034-30-1:2014 [S1].</p>
  </details>

  <details>
  <summary><h3>C. Karakteristik kurva efisiensi dan faktor daya terhadap beban</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa motor yang sangat kebesaran (oversized) menurunkan efisiensi dan memperburuk faktor daya pabrik [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva efisiensi dan faktor daya motor sebagai fungsi dari persentase pembebanan 25%–100% [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang efisiensi optimal motor induksi lazim berada di sekitar 60%–90% beban nominal [S2].</li>
    <li>Penurunan tajam efisiensi saat beban turun di bawah 40% akibat dominasi rugi tetap.</li>
    <li>Penurunan faktor daya jauh lebih cepat dibanding efisiensi ketika motor beroperasi hampir tanpa beban.</li>
    <li>Perbandingan kurva motor IE1 versus IE3 pada beban parsial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η(x) = (x · P_rated) / (x · P_rated + P_fix + x² · P_var), dengan x = faktor beban (0–1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Plot atau evaluasi kurva η(x) pada x = 0,25; 0,50; 0,75; dan 1,00 dari lembar data pabrikan.</li>
    <li>Periksa bersamaan kurva PF(x) untuk memperkirakan kebutuhan daya reaktif tambahan.</li>
    <li>Tandai motor yang beroperasi terus-menerus di bawah x = 0,40 sebagai kandidat downsize atau evaluasi ulang [S2].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika P_fix = 1,4 kW dan P_var = 2,8 kW untuk motor 75 kW, pada x = 1,00 η = 94,7%, namun pada x = 0,25 η turun menjadi 18,75 / (18,75 + 1,4 + 0,175) = 92,3% dan PF anjlok drastis.</li>
    <li>Latihan: hitung efisiensi motor tersebut pada x = 0,50 dan x = 0,75.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Model dua parameter dipakai untuk estimasi cepat; kurva uji aktual pabrikan tetap menjadi rujukan utama saat pembelian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar keputusan right-sizing pada Bab 5 dan koreksi faktor daya lokal di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang motor berkapasitas dua kali lipat dari kebutuhan beban 'untuk keamanan' lalu mengabaikan jatuhnya faktor daya.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan motor IE3/IE4 terhadap karakteristik slip dan arus start</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji dampak praktis penggantian motor lama ke kelas efisiensi tinggi pada kecepatan poros dan sistem proteksi [S1][S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perubahan kecepatan pompa/kipas dan lonjakan arus start saat upgrade motor ke IE3/IE4 [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Motor efisiensi tinggi cenderung memiliki slip sedikit lebih kecil sehingga berputar lebih cepat.</li>
    <li>Efek kenaikan kecepatan 1%–2% terhadap daya beban kuadratik/kubik (pompa dan kipas).</li>
    <li>Evaluasi rasio arus start (locked rotor current) terhadap pengaturan pemutus arus lama.</li>
    <li>Kesesuaian dimensi rangka (frame size IEC) dan tinggi poros untuk pemasangan retrofit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n = n_s · (1 − s); P_fan ∝ (n_baru / n_lama)³.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan rpm nameplate motor lama dengan kandidat motor IE3/IE4 baru.</li>
    <li>Untuk beban pompa atau kipas, hitung potensi kenaikan daya akibat kenaikan kecepatan kecil.</li>
    <li>Pastikan kapasitas trafo dan setting proteksi beban lebih sesuai dengan arus nominal dan arus start baru.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: bila motor kipas 45 kW diganti motor berkecepatan lebih tinggi dari 1.460 rpm ke 1.485 rpm (+1,71%), daya poros kipas naik sebesar (1.485/1.460)³ = 1,052 (+5,2%) jika tidak diseimbangkan.</li>
    <li>Latihan: jelaskan apakah efek kenaikan slip serupa terjadi pada konveyor torsi konstan.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang skema starting elektronik (soft starter/star-delta detail berada di bidang 04 KELISTRIKAN) [S1][S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi catatan penting pada analisis kelayakan penggantian motor di Bab 6 dan aplikasi VFD di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti motor kipas lama dengan IE3 berkecepatan sedikit lebih tinggi tanpa memperhitungkan kenaikan aliran dan daya beban kubik.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh kualitas tegangan dan ketidakseimbangan fasa pada motor</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kenaikan rugi serta penurunan usia isolasi motor ketika tegangan pasokan menyimpang atau tak seimbang [S2][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor penurunan rating (derating) motor akibat ketidakseimbangan tegangan lapangan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak under-voltage (arus naik, panas belitan naik) dan over-voltage (rugi inti besi naik, PF turun).</li>
    <li>Ketidakseimbangan tegangan memunculkan komponen urutan negatif yang berputar berlawanan arah.</li>
    <li>Kenaikan suhu belitan ekstra diperkirakan sekitar dua kali kuadrat persentase ketidakseimbangan tegangan.</li>
    <li>Ambang batas evaluasi praktis sebelum mengoperasikan motor pada beban penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔT_rise (%) ≈ 2 × (V_unb %)²; V_unb (%) = max|V_i − V_avg| / V_avg × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur tiga tegangan fasa-ke-fasa langsung di terminal motor saat beroperasi.</li>
    <li>Hitung V_unb dan periksa apakah melebihi 1% (mulai memerlukan evaluasi derating) atau 5% (berbahaya).</li>
    <li>Telusuri penyebab ketidakseimbangan pada beban satu fasa atau tap transformator sebelum memvonis motor.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: ketidakseimbangan tegangan 3,0% menghasilkan tambahan kenaikan suhu belitan sekitar 2 × 3² = 18% di atas kondisi seimbang [S2].</li>
    <li>Latihan: periksa apakah tegangan 388 V, 401 V, 412 V pada jaringan 400 V melampaui ambang aman operasi.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Analisis komponen simetris lanjutan dan mitigasi gardu induk menjadi cakupan bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pemeriksaan kualitas daya (Bab 12) dan rugi transformator (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pemangkasan beban motor berulang karena trip termal padahal akar masalahnya adalah ketidakseimbangan tegangan 3,5%.</p>
  </details>

  <details>
  <summary><h3>F. Dampak perbaikan gulung ulang (rewinding) terhadap efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi apakah motor yang rusak sebaiknya digulung ulang atau diganti dengan motor IE3 baru [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penyebab turunnya efisiensi akibat rewinding yang tidak standar dan menerapkan ambang perbaikan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Degradasi efisiensi 0,5%–2% atau lebih bila pembakaran isolasi inti terlalu panas (merusak laminasi stator).</li>
    <li>Risiko perubahan ukuran kawat tembaga dan pola belitan oleh bengkel non-terstandar.</li>
    <li>Aturan praktis perbandingan biaya rewind terhadap biaya pembelian motor baru efisiensi tinggi.</li>
    <li>Pentingnya protokol kualitas bengkel (pengukuran rugi inti sebelum dan sesudah).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_rewind = P_out × (1/η_pasca − 1/η_awal) × t_op.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan biaya rewind terhadap selisih harga motor IE3 baru dan biaya energi kerugian efisiensi.</li>
    <li>Wajibkan uji core-loss (uji lingkaran/rugi besi) untuk motor daya besar yang akan di-rewind.</li>
    <li>Tetapkan kebijakan perusahaan mengenai batas daya motor untuk perbaikan versus penggantian langsung.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 37 kW (6.000 jam/tahun) yang efisiensinya turun dari 93,0% menjadi 91,5% akibat rewind buruk memboroskan 37 × (1/0,915 − 1/0,930) × 6.000 = 3.913 kWh/tahun.</li>
    <li>Latihan: tentukan ambang penurunan efisiensi maksimum yang masih layak secara ekonomi untuk motor 15 kW.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penggulungan kawat atau impregnasi pernis secara bengkel detail.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keputusan perbaikan versus ganti baru pada Bab 6 dan program quick wins Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memilih opsi rewind karena harga awalnya lebih murah tanpa menghitung biaya energi tambahan selama bertahun-tahun [S2].</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Audit Motor Lapangan: Loading, Daya, dan Efisiensi Aktual</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur teknis menentukan faktor beban (load factor) dan efisiensi operasional motor di lapangan tanpa membongkar mesin, sesuai pedoman DOE Motors Sourcebook [S2].</p>

  <details>
  <summary><h3>A. Metode estimasi beban menggunakan pengukuran daya input</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pembebanan motor secara langsung dari daya aktif input terukur dan efisiensi katalog [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan beban aktual motor dengan metode pengukuran daya input secara cepat dan terukur [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan metode input power dibandingkan pengukuran arus saja.</li>
    <li>Ketidakpekaan hubungan arus terhadap beban pada rentang beban rendah (0%–50%).</li>
    <li>Iterasi penyesuaian efisiensi η terhadap beban aktual hasil hitungan pertama.</li>
    <li>Syarat akurasi wattmeter atau power analyzer true-RMS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Load_P = (P_in,meas · η_est) / P_rated,out.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur daya aktif input P_in,meas menggunakan power analyzer tiga fasa saat kondisi proses normal.</li>
    <li>Ambil taksiran awal η_est = η_rated dari nameplate atau katalog, lalu hitung Load_P.</li>
    <li>Baca ulang η pada kurva efisiensi motor sesuai nilai Load_P terbaru dan ulangi satu kali untuk konvergensi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 55 kW (η_rated = 93,5%) menyerap P_in = 42,0 kW; iterasi pertama memberi beban (42,0 × 0,935)/55 = 71,4%. Jika kurva efisiensi di 71,4% adalah 93,9%, beban koreksi menjadi 71,7%.</li>
    <li>Latihan: lakukan estimasi beban untuk motor 30 kW (η = 92,0%) yang menyerap 18,5 kW.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Asumsi menggunakan kurva efisiensi pabrikan berlaku baik bila motor belum pernah mengalami kerusakan inti atau rewinding buruk [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja sejajar dengan metode slip (subbab B) dan metode rasio arus (subbab C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rasio daya input terhadap daya output nameplate sama dengan rasio beban tanpa mengalikan efisiensi motor.</p>
  </details>

  <details>
  <summary><h3>B. Metode slip untuk estimasi beban cepat motor induksi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pengukuran putaran poros dengan tachometer optik untuk menaksir pembebanan motor tanpa mematikan panel [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor beban motor berdasarkan perbandingan slip terukur terhadap slip nominal nameplate [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan linear antara slip dan beban poros pada daerah operasi normal.</li>
    <li>Pengukuran putaran dengan strobe atau tachometer optik tanpa kontak.</li>
    <li>Koreksi tegangan (voltage correction) karena slip berbanding terbalik kuadrat tegangan.</li>
    <li>Sumber kesalahan utama: pembulatan rpm nameplate hingga ±5 rpm atau motor pernah di-rewind.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Load_slip = (n_sync − n_meas) / (n_sync − n_nameplate); versi terkoreksi tegangan: × (V_meas / V_rated)².</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi n_sync dari jumlah kutub dan frekuensi (misalnya 1.500 rpm untuk 4 kutub 50 Hz).</li>
    <li>Ukur kecepatan poros aktual n_meas dengan tachometer optik minimal tiga kali pengulangan.</li>
    <li>Terapkan koreksi tegangan jika V_meas menyimpang lebih dari ±2% dari V_rated.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 45 kW 4 kutub memiliki n_sync = 1500 rpm, n_nameplate = 1470 rpm, dan n_meas = 1482 rpm (pada tegangan nominal); Load_slip = (1500−1482)/(1500−1470) = 0.60 (60,0%) [S2].</li>
    <li>Latihan: hitung ulang nilai Load_slip bila tegangan aktual terukur 380 V pada motor berating 400 V.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Kurang akurat untuk motor efisiensi sangat tinggi berslip kecil; gunakan hanya sebagai skrining awal sebelum metode input power [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode daya input (subbab A) dan membantu identifikasi awal motor oversized di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan antara kecepatan tertera di nameplate (sering dibulatkan oleh pabrikan) dan kecepatan sebenarnya saat uji pabrik [S2].</p>
  </details>

  <details>
  <summary><h3>C. Metode rasio arus dan keterbatasannya pada beban rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan pengukuran arus satu fasa atau tiga fasa boleh digunakan untuk skrining beban dan kapan akan gagal [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali galat metode rasio arus murni pada beban di bawah 50% dan menerapkan koreksi arus magnetisasi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran arus magnetisasi tanpa beban (I_0) yang biasanya mencapai 25%–45% dari arus nominal.</li>
    <li>Bentuk kurva arus yang mendatar pada beban ringan membuat metode I/I_rated selalu melebih-lebihkan beban.</li>
    <li>Penerapan rumus rata-rata rasio arus hanya di atas 60%–70% beban.</li>
    <li>Kegunaan uji arus untuk mendeteksi ketidakseimbangan fasa dan beban macet.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Load_I,approx = (I_meas / I_rated) × (V_meas / V_rated); galat tinggi saat I_meas < 0,6 · I_rated.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur ketiga arus fasa dan hitung rata-rata I_meas.</li>
    <li>Periksa apakah I_meas berada di atas 60% I_rated; jika di bawah, beralih ke metode input power.</li>
    <li>Bila motor dapat dilepas koplingnya saat berhenti terencana, ukur I_0 untuk koreksi vektor.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 22 kW berarus nominal 42 A terukur menarik 21 A (50% arus nominal); karena adanya arus magnetisasi, beban mekanik poros sebenarnya hanya berkisar 30%–35%, bukan 50%.</li>
    <li>Latihan: jelaskan mengapa motor dengan beban mekanik 0% masih menarik sekitar 30%–40% dari arus nominal.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak cocok sebagai dasar tunggal perhitungan kelayakan investasi retrofit motor; gunakan input power atau logging penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan teknis sebelum tim audit hanya bermodalkan clamp meter arus biasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim motor terbebani 45% hanya karena arus terukur 45% dari nameplate tanpa memperhitungkan arus magnetisasi reaktif [S2].</p>
  </details>

  <details>
  <summary><h3>D. Menentukan efisiensi aktual di lapangan dari kurva katalog</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan data beban terukur dengan kurva uji efisiensi dan faktor koreksi kondisi lingkungan [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak efisiensi operasional motor aktual dengan memperhatikan suhu, tegangan, dan riwayat servis [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan basis data pabrikan (atau perangkat bantu seperti DOE MotorMaster/MEASUR).</li>
    <li>Interpolasi efisiensi antara titik 50%, 75%, dan 100% beban.</li>
    <li>Penurunan efisiensi tambahan pada beban sangat rendah (< 30%) atau akibat suhu sekitar tinggi.</li>
    <li>Pembedaan antara efisiensi nominal dan efisiensi minimum terjamin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η_act = interpolasi(Load_meas, kurva η pabrikan) − Δη_koreksi; P_out,act = P_in,meas · η_act.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung Load_meas dari metode daya input yang telah dikonvergensi.</li>
    <li>Ambil minimal tiga titik kurva pabrikan (50%, 75%, 100%) dan lakukan interpolasi linear atau kuadratik.</li>
    <li>Terapkan penalti hati-hati jika motor pernah di-rewind non-terstandar atau memiliki ketidakseimbangan tegangan > 2%.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: katalog motor mencatat η = 92,8% di beban 50%, 94,0% di 75%, dan 93,8% di 100%; pada beban aktual 62,5%, interpolasi linear memberi η_act ≈ 93,4%.</li>
    <li>Latihan: hitung daya poros aktual P_out,act bila P_in,meas = 28,4 kW dan η_act = 92,5%.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Penentuan efisiensi sangat presisi menggunakan dinamometer laboratorium (IEC 60034-2-1) tidak tercakup karena berada di luar audit lapangan rutin [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter kunci dalam analisis ekonomi penggantian motor di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai efisiensi beban penuh nameplate untuk motor yang nyatanya beroperasi stabil di beban 35%.</p>
  </details>

  <details>
  <summary><h3>E. Prioritasi dan pemeringkatan populasi motor untuk audit lanjut</h3></summary>
  <p><strong>Catatan:</strong> Mengelola puluhan hingga ratusan motor pabrik agar sumber daya audit fokus pada unit paling berdampak [S2][S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks skrining populasi motor berdasarkan daya, jam jalan, beban, dan potensi penghematan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik tahunan kW·jam sebagai indikator paparan energi motor.</li>
    <li>Pengelompokan motor: kritis/terus-menerus (> 4.000 jam/tahun), intermiten, dan siaga.</li>
    <li>Penandaan otomatis untuk motor oversized (< 40% beban) dan motor kelas IE1/lama.</li>
    <li>Integrasi hasil skrining ke rencana kerja quick wins 6–24 bulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_est = P_in,meas · t_op (kWh/tahun); prioritas = f(E_est, usia/kelas IE, variabilitas beban).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung estimasi kWh/tahun seluruh motor ≥ 7,5 kW.</li>
    <li>Urutkan dari konsumsi energi terbesar dan tandai 20% motor teratas (sering menyumbang ~80% energi motor).</li>
    <li>Tetapkan jalur aksi per unit: tetap operasi, downsize, ganti ke IE3/IE4, atau studi aplikasi VFD.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: satu motor pompa 75 kW yang jalan 7.000 jam/tahun (≈ 420.000 kWh/tahun) memiliki dampak energi lebih besar dari dua puluh motor 2,2 kW yang jalan 1.000 jam/tahun (≈ 44.000 kWh/tahun).</li>
    <li>Latihan: kelompokkan 8 motor hasil survei ke dalam tiga tier prioritas audit detail.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit keandalan vibrasi atau analisis minyak pelumas bantalan motor (wilayah rekayasa keandalan mekanik) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari Bab 4 (diagnosis) menuju Bab 5 (right-sizing), Bab 6 (retrofit), dan Bab 7–8 (aplikasi variabel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu audit yang sama rata untuk motor 1,5 kW intermiten dan motor 110 kW yang beroperasi 24 jam sehari.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Sizing Motor, Beban Parsial, dan Strategi Right-Sizing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyebab pembesaran kapasitas motor yang berlebihan di pabrik, konsekuensinya pada rugi daya dan faktor daya, serta kriteria penggantian dengan motor berkapasitas lebih tepat (right-sizing) [S2].</p>

  <details>
  <summary><h3>A. Penyebab motor oversized di fasilitas industri</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi faktor historis dan keputusan desain yang membuat banyak motor beroperasi jauh di bawah beban nominalnya [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola oversizing pada pompa, kipas, dan mesin produksi beserta dampak energinya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penumpukan faktor keamanan berlebih di tahap desain mekanik dan listrik.</li>
    <li>Penggunaan suku cadang standar yang tersedia di gudang saat darurat.</li>
    <li>Perubahan resep produk atau penurunan target produksi jangka panjang.</li>
    <li>Cadangan start torsi tinggi yang sebenarnya bisa ditangani desain kelas torsi berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OSR (Oversizing Ratio) = P_rated / P_out,act; kondisi umum oversizing serius bila OSR > 2,0 pada operasi tunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan P_out,act hasil audit Bab 4 terhadap P_rated nameplate.</li>
    <li>Konfirmasi apakah beban pernah mencapai puncak tinggi (misalnya saat viskositas fluida dingin atau start penuh).</li>
    <li>Catat motor dengan faktor beban tunak < 40% sebagai kandidat studi right-sizing [S2].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 37 kW menggerakkan blower yang secara stabil hanya memerlukan 11,5 kW poros (beban 31,1%, OSR = 3,22).</li>
    <li>Latihan: evaluasi apakah motor 15 kW yang bekerja di 5,2 kW tunak namun memerlukan 13 kW selama 20 menit per shift termasuk oversized bermasalah.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi torsi start dan desain mekanik kopling/poros detail harus diverifikasi oleh tim rekayasa mesin pemroses.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil penentuan beban Bab 4 dan menjadi dasar pertimbangan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengecilkan daya motor hanya berdasarkan beban rata-rata tanpa memeriksa kebutuhan torsi puncak saat start atau beban transien.</p>
  </details>

  <details>
  <summary><h3>B. Konsekuensi energi dan faktor daya akibat beban ringan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kerugian ganda dari motor oversized: penurunan efisiensi serta peningkatan kebutuhan arus reaktif [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tambahan kWh rugi dan tambahan kvar akibat operasi motor jauh di bawah beban optimal [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi rugi inti besi dan rugi angin yang tetap sama meskipun beban turun.</li>
    <li>Anjloknya faktor daya induksi dari ~0,85 di beban penuh menjadi 0,35–0,55 di beban sangat ringan.</li>
    <li>Kenaikan arus saluran relatif terhadap daya aktif berguna sehingga memperbesar rugi kabel I²R.</li>
    <li>Kenaikan beban pada bank kapasitor dan transformator hulu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q = P · tan(arccos(PF)); rugi kabel ∝ (I/I_ref)² = (P/P_ref)² · (PF_ref/PF)².</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung Q pada kondisi beban ringan menggunakan PF hasil logging.</li>
    <li>Bandingkan nilai rugi total (P_in − P_out) motor eksisting terhadap motor yang berukuran lebih pas.</li>
    <li>Gabungkan penghematan energi langsung (kWh) dan manfaat pengurangan rugi distribusi/beban reaktif.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 75 kW pada beban 22,5 kW (30%) dengan PF = 0,58 menyerap daya reaktif Q = 22,5 × tan(arccos(0,58)) = 31,6 kvar, sedangkan motor 30 kW pada beban 75% (PF = 0,84) hanya menyerap 14,5 kvar.</li>
    <li>Latihan: hitung persentase kenaikan rugi kabel I²R jika PF turun dari 0,85 menjadi 0,60 pada daya aktif tetap.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Dampak penalti finansial faktor daya utilitas tidak dihitung dengan tarif khusus (di luar cakupan seri ini) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan efisiensi motor ke koreksi faktor daya di Bab 10 dan pengurangan rugi transformator di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan efisiensi nominal (93% vs 91%) tanpa melihat lonjakan kebutuhan kvar pada motor oversized.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan kapasitas baru dan verifikasi batas termal/torsi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur teknik memilih daya motor pengganti yang tepat tanpa mengorbankan keandalan operasi [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih ukuran frame dan daya motor pengganti yang menyasar rentang efisiensi puncak 70%–85% [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Target pembebanan optimal 65%–85% pada kondisi operasi normal.</li>
    <li>Pengecekan batas torsi breakdown dan torsi start terkunci untuk beban inersia besar.</li>
    <li>Ketersediaan ukuran frame IEC standar agar biaya modifikasi dudukan minimal.</li>
    <li>Pertimbangan temperatur ambien tinggi atau ketinggian lokasi (> 1.000 mdpl).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_new,target ≈ P_out,max_normal / 0,80 (lalu dibulatkan ke rating daya standar IEC terdekat di atasnya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil P_out maksimum operasional normal (persentil ke-95 dari data logging 7 hari).</li>
    <li>Bagi dengan target faktor beban 0,75–0,85 untuk mendapatkan daya kandidat.</li>
    <li>Verifikasi kesesuaian torsi start, kecepatan poros, dan dimensi baseplate sebelum mengeluarkan spesifikasi pembelian.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: beban pompa bervariasi antara 12 kW dan 15,6 kW (persentil ke-95); 15,6 / 0,80 = 19,5 kW sehingga rating standar terdekat yang optimal adalah 22 kW (beban maksimum 70,9%).</li>
    <li>Latihan: pilih rating motor IEC standar (15; 18,5; 22; 30; 37 kW) untuk beban maksimum 24,5 kW dengan target beban ≤ 85%.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Modifikasi mekanik dudukan, kopling, atau sistem pelumasan bantalan berada di luar cakupan audit efisiensi listrik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk analisis penghematan dan payback pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran motor baru yang bekerja tepat pada 100% beban terus-menerus tanpa menyisakan margin variasi proses maupun suhu ambien.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan efisiensi motor lama dan motor baru pada beban sama</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan head-to-head antara mempertahankan motor oversized dan menggantinya dengan ukuran tepat kelas IE3/IE4 [S1][S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan daya input riil (ΔP) pada daya poros mekanik yang identik [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip perbandingan adil: kedua motor diuji pada P_out poros yang sama persis.</li>
    <li>Menggunakan η pada titik beban aktual masing-masing motor, bukan η nominal.</li>
    <li>Memasukkan perbedaan kecepatan slip jika memengaruhi daya beban sentrifugal.</li>
    <li>Menilai skenario alternatif: menukar lokasi motor antar-mesin di pabrik (motor swap).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔP = P_out · (1/η_lama(x_lama) − 1/η_baru(x_baru)); ΔE = ΔP · t_op.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan daya poros berguna P_out dari audit Bab 4.</li>
    <li>Tentukan x_lama = P_out / P_rated,lama dan x_baru = P_out / P_rated,baru lalu baca efisiensi masing-masing.</li>
    <li>Hitung selisih daya input dan kalikan dengan jam operasi tahunan untuk memperoleh ΔE.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada P_out = 20 kW (6.000 jam/tahun), motor lama 55 kW (x = 36%, η = 88,5%) menarik 22,60 kW sedangkan motor IE3 22 kW (x = 91%, η = 93,2%) menarik 21,46 kW; penghematan mencapai 1,14 kW atau 6.840 kWh/tahun.</li>
    <li>Latihan: bandingkan biaya opsi pembelian motor baru 22 kW versus penukaran (swap) dari unit cadangan gudang yang sesuai.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan dibatasi pada energi listrik dan efisiensi operasional; biaya kontrak pembuangan motor bekas disesuaikan kebijakan internal [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari tabel pengembalian modal (payback) pada Bab 6 dan prioritas proyek quick wins Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka penghematan terlalu optimis akibat membandingkan efisiensi beban penuh motor baru terhadap efisiensi beban ringan motor lama.</p>
  </details>

  <details>
  <summary><h3>E. Strategi relokasi/tukar pakai motor (motor cascading) di pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan stok motor eksisting yang berkapasitas berbeda agar penghematan tercapai dengan investasi modal lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema penukaran motor antar-lini untuk memperbaiki kecocokan beban seluruh fasilitas [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi pasangan motor oversized dan motor yang hampir kelebihan beban (overloaded).</li>
    <li>Pemeriksaan kesamaan jumlah kutub, mounting (B3/B5), dan voltase.</li>
    <li>Penilaian biaya bongkar-pasang, alignment poros, dan downtime produksi.</li>
    <li>Kapan motor swap layak dibandingkan membeli motor IE3/IE4 baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan total bersih = (ΔE_A + ΔE_B) × biaya energi − biaya instalasi/alignment.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun tabel seluruh motor dengan beban < 40% dan seluruh motor dengan beban > 95%.</li>
    <li>Cocokkan pasangan daya yang dapat saling bertukar dengan frame dan rpm kompatibel.</li>
    <li>Hitung waktu balik modal sederhana (simple payback) dibandingkan opsi pengadaan motor baru.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: memindahkan motor 37 kW (semula di beban 32%) ke mesin lain yang motor 30 kW-nya bekerja di 102% dapat sekaligus mengakhiri trip termal dan membuka ruang right-sizing.</li>
    <li>Latihan: buat daftar verifikasi kompatibilitas mekanik-elektrik sebelum melakukan penukaran dua motor.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika kecocokan daya dan efisiensi; prosedur laser alignment mekanik berada di luar cakupan buku [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keputusan pengadaan motor baru pada Bab 6 dan manajemen aset utilitas di Buku 47.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan motor lama yang kondisi isolasinya sudah lemah ke mesin produksi kritis tanpa uji tahanan isolasi (megger) terlebih dahulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Upgrade Motor Efisiensi Tinggi dan Kelayakan Penggantian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan perhitungan energi listrik dengan evaluasi biaya siklus hidup (life-cycle cost) untuk menentukan kapan penggantian motor ke kelas IE3 atau IE4 layak dijalankan dalam horizon quick wins 6–24 bulan [S1][S2].</p>

  <details>
  <summary><h3>A. Anatomi biaya siklus hidup (LCC) motor listrik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa harga pembelian awal motor hanya mewakili sebagian kecil total biaya sepanjang umur pakai [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun komposisi biaya siklus hidup motor yang mencakup modal awal, energi, dan pemeliharaan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur LCC: biaya modal awal (CAPEX), biaya listrik sepanjang umur operasi, dan biaya pemeliharaan/rewind.</li>
    <li>Pada operasi industri kontinu, porsi biaya listrik sering melampaui 90%–95% LCC [S2].</li>
    <li>Pengaruh jam operasi tahunan terhadap sensitivitas harga beli awal.</li>
    <li>Konsep nilai sisa dan biaya downtime.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LCC = C_ic + C_in + C_e + C_m + C_d − C_sv; dengan C_e = ∑ P_in · t_op · c_e / (1 + r)^t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kumpulkan harga beli, ongkos pasang, daya input operasional, jam jalan tahunan, dan estimasi umur pakai.</li>
    <li>Hitung biaya energi tahunan dan bandingkan langsung terhadap harga beli motor.</li>
    <li>Gunakan tingkat diskonto internal pabrik untuk menghitung nilai kini (present value) bila umur proyek > 3 tahun.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 75 kW yang jalan 6.000 jam/tahun menyerap ~475.000 kWh/tahun; jika biaya energi diasumsikan Rp1.400/kWh (ilustratif internal), biaya listrik setahun Rp665 juta—jauh melampaui harga motor baru.</li>
    <li>Latihan: hitung persentase biaya energi selama 10 tahun terhadap total LCC motor tersebut.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Harga listrik digunakan hanya sebagai asumsi perhitungan internal pabrik; negosiasi tarif listrik di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penentuan prioritas penggantian motor IE3/IE4 (subbab B–D) dan ringkasan quick wins Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutuskan pembelian motor semata-mata dari penawaran harga awal terendah sambil mengabaikan biaya rugi listrik selama 10–15 tahun.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan penghematan energi dan waktu balik modal sederhana</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan alur kalkulasi cepat simple payback period (SPP) untuk proposal upgrade motor IE1/IE2 ke IE3/IE4 [S1][S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan kWh/tahun, pengurangan daya puncak (kW), dan waktu balik modal sederhana secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua skenario evaluasi: penggantian saat motor masih hidup (proaktif) vs saat motor rusak (burn-out).</li>
    <li>Pada skenario rusak, biaya tambahan (incremental cost) hanya selisih harga IE3 terhadap perbaikan/motor standar.</li>
    <li>Menghitung penghematan energi tahunan pada titik beban aktual.</li>
    <li>Batas kelayakan cepat: proyek 6–24 bulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔP = P_out · (1/η_1 − 1/η_2); SPP_proaktif = C_full / S_tahun; SPP_rusak = (C_IE3 − C_rewind) / S_tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung ΔP menggunakan efisiensi aktual pada beban terukur.</li>
    <li>Kalikan dengan jam operasi aktual t_op untuk memperoleh kWh/tahun yang dihemat.</li>
    <li>Tentukan biaya modal sesuai skenario (proaktif penuh atau selisih biaya saat rusak) lalu hitung SPP.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: upgrade proaktif motor 75 kW dari IE1 (91,4%) ke IE3 (94,7%) menghemat 17.163 kWh/tahun; pada asumsi nilai internal Rp1.400/kWh (≈ Rp24,03 juta/tahun) dan harga selisih saat rusak Rp18 juta, SPP = 0,75 tahun (9,0 bulan).</li>
    <li>Latihan: hitung SPP bila upgrade dilakukan secara proaktif dengan harga beli + pasang penuh Rp95 juta.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan analisis tekno-ekonomi standar proyek efisiensi tanpa merambah struktur pembiayaan bank atau pajak kompleks [S1][S2].</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk membandingkan proyek upgrade motor dengan koreksi PF (Bab 11) dan retrofit LED (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan skenario 'ganti saat rusak' dengan 'ganti proaktif' sehingga proyek yang sangat layak justru ditolak karena biaya modal tampak terlalu tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Kebijakan gagal-ganti (fail-replace) versus ganti terjadwal</h3></summary>
  <p><strong>Catatan:</strong> Merancang aturan baku bagi tim pengadaan dan pemeliharaan agar motor rusak tidak selalu digulung ulang otomatis [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks keputusan fail-replace berdasarkan daya motor, jam jalan, dan kelas efisiensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Motor dengan jam operasi tinggi (> 4.000 jam/tahun) umumnya memiliki ROI tercepat untuk fail-replace ke IE3/IE4.</li>
    <li>Penggunaan daftar stok cadangan terstandar agar waktu henti produksi tidak bertambah.</li>
    <li>Pertimbangan ketersediaan frame dan lead time pengiriman motor efisiensi tinggi.</li>
    <li>Pencegahan kembalinya motor IE1 ke jalur produksi kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan keputusan: Ganti ke IE3 jika (C_IE3 − C_rewind) / S_tahun ≤ target_payback (misalnya 2,0 tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung ambang jam jalan minimum di mana penggantian ke IE3 selalu mengalahkan biaya rewind.</li>
    <li>Kelompokkan motor pabrik ke zona hijau (ganti langsung saat rusak) dan zona abu-abu (evaluasi kasus per kasus).</li>
    <li>Dokumentasikan kebijakan ini dalam SOP pengadaan utilitas pabrik.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada motor 15 kW, bila selisih biaya IE3 terhadap rewind adalah Rp4,5 juta dan penghematan energi tahunan Rp3,2 juta (untuk 5.000 jam/tahun), payback 1,4 tahun sehingga masuk zona ganti langsung.</li>
    <li>Latihan: tentukan batas jam operasi minimum bagi motor 7,5 kW agar tetap memenuhi payback ≤ 2 tahun.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kontrak manajemen suku cadang terintegrasi vendor atau negosiasi harga beli massal [S1][S2].</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan panduan perbaikan rewinding di Bab 3 subbab F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu motor rusak darurat tanpa memiliki daftar vendor dan nomor rangka pengganti IE3 sehingga tim kembali ke rewind cepat.</p>
  </details>

  <details>
  <summary><h3>D. Analisis sensitivitas terhadap jam operasi dan variasi beban</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan hasil kelayakan investasi ketika kondisi produksi masa depan naik atau turun [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun analisis sensitivitas sederhana untuk jam operasi ±20% dan faktor beban bervariasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel paling sensitif pada SPP motor: jam operasi tahunan dan harga energi internal.</li>
    <li>Risiko penurunan volume produksi akibat musim atau pasar.</li>
    <li>Dampak penggunaan kurva efisiensi yang berbeda pada beban parsial.</li>
    <li>Rentang skenario pesimis, dasar, dan optimis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPP(k) = SPP_base / k, di mana k adalah faktor pengali jam operasi terhadap kasus dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan kasus dasar dari data logger dan riwayat jam jalan 12 bulan.</li>
    <li>Evaluasi SPP pada skenario pesimis (jam jalan −20%) dan optimis (+20%).</li>
    <li>Prioritaskan proyek yang tetap lolos batas 24 bulan bahkan pada skenario pesimis.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: proyek dengan SPP dasar 14,0 bulan berubah menjadi 17,5 bulan saat jam operasi turun 20% dan menjadi 11,7 bulan saat jam operasi naik 20%.</li>
    <li>Latihan: buat tabel sensitivitas 3×3 untuk variabel jam jalan (4.000; 5.500; 7.000 jam) dan selisih efisiensi (2%; 3%; 4%).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan analisis sensitivitas deterministik; simulasi stokastik Monte Carlo berada di luar fokus buku praktisi [S1][S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keputusan penganggaran proyek quick wins pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu angka payback tunggal tanpa menguji risiko penurunan jam operasi pabrik.</p>
  </details>

  <details>
  <summary><h3>E. Validasi pasca-pemasangan dan pencatatan kinerja</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penghematan dari motor IE3/IE4 yang baru benar-benar tercapai di lapangan [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan verifikasi singkat pasca-retrofit untuk mengonfirmasi turunnya daya aktif dan arus beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran ulang tegangan, arus, PF, kW, dan putaran poros pasca-komisioning.</li>
    <li>Verifikasi kenaikan kecepatan (efek slip lebih kecil) pada aplikasi pompa dan kipas.</li>
    <li>Pembaruan label aset dan basis data inventaris pabrik.</li>
    <li>Pencatatan deviasi antara prediksi audit dan hasil aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔP_verif = P_in,baseline − P_in,post (terkoreksi kondisi beban sebanding).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lakukan pengukuran pada kondisi aliran/produksi yang setara dengan baseline.</li>
    <li>Catat perubahan arus, daya aktif, dan suhu bodi motor.</li>
    <li>Arsipkan bukti verifikasi dalam laporan penutupan proyek efisiensi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: setelah mengganti motor IE1 dengan IE3, daya input turun dari 82,0 kW menjadi 79,1 kW (hemat 2,9 kW); sedikit lebih kecil dari prediksi 3,3 kW akibat kenaikan putaran 12 rpm pada pompa.</li>
    <li>Latihan: susun lembar berita acara pengukuran verifikasi 1 halaman untuk penggantian motor.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas protokol formal IPMVP lengkap seluruh pabrik (diringkas lebih lanjut pada Bab 20) [S1][S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus audit-implementasi motor sebelum beralih ke sistem gerak variabel (Bab 7–9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penghematan otomatis terwujud setelah pembelian tanpa mengukur ulang daya input pada kondisi beban riil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Aplikasi Beban Variabel dan Penghematan Energi VFD</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kapan dan bagaimana penggunaan Variable Frequency Drive (VFD) menghasilkan penghematan energi besar pada beban torsi variabel seperti pompa dan kipas [S2], tanpa memasuki desain rangkaian elektronika daya yang menjadi cakupan bidang 04 KELISTRIKAN.</p>

  <details>
  <summary><h3>A. Karakteristik beban torsi variabel versus torsi konstan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peluang penghematan energi VFD berdasarkan hubungan torsi dan kecepatan mekanis [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan beban industri ke dalam torsi variabel, torsi konstan, dan daya konstan untuk skrining VFD [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban torsi variabel (pompa sentrifugal, kipas, blower): torsi ∝ n², daya ∝ n³.</li>
    <li>Beban torsi konstan (konveyor, kompresor perpindahan positif, ekstruder): daya ∝ n.</li>
    <li>Beban daya konstan (penggulung/winder): torsi ∝ 1/n.</li>
    <li>Implikasi penghematan energi yang sangat berbeda di antara ketiga kelas tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T_var ∝ n², P_var ∝ n³; T_const ≈ tetap, P_const ∝ n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi jenis mesin yang digerakkan motor dari diagram proses.</li>
    <li>Periksa apakah mesin selama ini bekerja pada kapasitas tetap atau mengalami variasi aliran/tekanan.</li>
    <li>Beri prioritas tinggi pada beban torsi variabel yang dikontrol katup throttling atau damper [S2].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menurunkan kecepatan beban torsi variabel sebesar 20% memangkas daya poros ke 0,8³ = 0,512 (turun 48,8%), sedangkan pada beban torsi konstan daya poros hanya turun sekitar 20%.</li>
    <li>Latihan: klasifikasikan 6 mesin pabrik (menara pendingin, konveyor sabuk, exhaust fan, mixer, pompa sirkulasi, kompresor piston).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi inverter, PWM, atau skema switching IGBT (ranah bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemanfaatan hukum afinitas pada subbab B dan perhitungan penghematan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang VFD dengan ekspektasi penghematan kubik pada konveyor bertorsi konstan atau mesin yang selalu berjalan di 100% kecepatan [S2].</p>
  </details>

  <details>
  <summary><h3>B. Hukum afinitas pada pompa sentrifugal dan kipas industri</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum afinitas untuk menghitung hubungan kecepatan, debit aliran, head/tekanan, dan daya input [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan daya teoritis akibat penurunan kecepatan serta batas berlakunya saat terdapat static head [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga hukum afinitas dasar: Q ∝ n, H ∝ n², dan P ∝ n³.</li>
    <li>Efek komponen head statis (ketinggian angkat fluida) yang membatasi penurunan kecepatan pompa.</li>
    <li>Perbedaan antara kurva pompa tanpa static head (sirkulasi tertutup) dan sistem terbuka.</li>
    <li>Risiko kehilangan aliran total bila kecepatan pompa turun di bawah batas minimum static head.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q_2/Q_1 = n_2/n_1; H_2/H_1 = (n_2/n_1)²; P_2/P_1 = (n_2/n_1)³ (khusus head gesek murni).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan rasio aliran yang benar-benar dibutuhkan proses (misalnya 80% kapasitas).</li>
    <li>Periksa rasio static head terhadap total head sistem dari kurva pipa.</li>
    <li>Hitung P_2 dengan hukum afinitas lalu sesuaikan dengan efisiensi motor, pompa, dan rugi VFD.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: kipas 55 kW (head gesek murni) diturunkan ke 80% kecepatan; P_2 = 55.0 × 0.80³ = 28.16 kW. Pada 5.000 jam/tahun, penghematan poros mencapai 134,200 kWh/tahun [S2].</li>
    <li>Latihan: hitung ulang rasio penghematan jika kecepatan kipas hanya diturunkan dari 100% ke 90%.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Analisis hidraulika transien water hammer dan kurva NPSH detail berada di bidang mekanika fluida/perpipaan.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk membandingkan kontrol katup throttling (subbab C) dan studi kasus Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus P ∝ n³ secara langsung pada pompa sumur dalam yang didominasi static head sehingga penghematan energi meleset jauh [S2].</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan throttling katup/damper versus kontrol kecepatan VFD</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pemborosan energi akibat mencekik aliran dengan katup terhadap pengaturan kecepatan putar motor [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi rugi daya akibat throttling mekanis dan menunjukkan keuntungan kurva daya VFD [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat katup dicekik, tekanan di hulu naik dan energi terbuang menjadi panas/gesekan di katup.</li>
    <li>Pada kipas, perbandingan throttling damper keluaran, inlet guide vane (IGV), dan VFD.</li>
    <li>Pengurangan kebisingan, getaran, dan tekanan pipa berlebih saat beralih ke VFD.</li>
    <li>Tanda-tanda visual pemborosan di lapangan: bukaan katup kontrol < 60% atau bunyi mendesis keras.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η_valve_loss ≈ 1 − (P_VFD / P_throttle) pada debit aliran Q yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat posisi bukaan katup/damper dan perbedaan tekanan melintasi katup selama satu siklus produksi.</li>
    <li>Hitung konsumsi daya pada beberapa titik aliran menggunakan kurva throttling vs kurva VFD.</li>
    <li>Kalikan selisih daya dengan distribusi jam operasi per rentang aliran (duty profile).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada aliran 70%, sebuah kipas berdamper tetap menyerap sekitar 80% daya penuh (44 kW dari 55 kW), sedangkan dengan VFD hanya menyerap sekitar 38%–42% (≈ 22 kW inklusif rugi VFD), menghemat ~22 kW.</li>
    <li>Latihan: identifikasi tiga tanda lapangan bahwa sebuah pompa layak dievaluasi untuk pelepasan throttling.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada neraca energi; kontrol PID otomasi dan pemilihan actuator katup detail bukan fokus utama buku [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan analisis penghematan pada duty cycle riil di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap membiarkan katup kontrol tercekik di 50% setelah VFD dipasang sehingga potensi penghematan tidak pernah terwujud.</p>
  </details>

  <details>
  <summary><h3>D. Profil beban (duty cycle) dan distribusi jam operasi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan histogram beban hasil logging agar estimasi penghematan VFD berbasis jam nyata, bukan asumsi rata-rata [S2][S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun profil beban bertingkat (bin analysis) untuk menghitung penghematan tahunan VFD secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa rata-rata kubik berbeda jauh dari kubik rata-rata (ketidaksamaan Jensen).</li>
    <li>Memecah 8.760 jam tahunan ke dalam beberapa kelas beban (misalnya 40%, 60%, 80%, 100%).</li>
    <li>Menghitung energi baseline dan energi VFD pada setiap kelas beban.</li>
    <li>Sensitivitas terhadap porsi waktu operasi di beban penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_save = ∑ [P_base(i) − P_VFD(i)] × t_i; catatan: E(x³) ≠ [E(x)]³.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil deret data daya atau aliran minimal 7 hari (atau lebih jika musiman).</li>
    <li>Kelompokkan titik data ke dalam bin aliran (misalnya 50%–60%, 60%–70%, dst.).</li>
    <li>Jumlahkan penghematan energi dari masing-masing bin untuk mendapatkan total tahunan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika aliran 50% terjadi selama 50% waktu dan 100% selama 50% waktu, rata-rata aliran 75%; rata-rata daya kubik adalah 0,5×(0,5³) + 0,5×(1³) = 0,563 (hemat 43,7%), berbeda dengan 0,75³ = 0,422.</li>
    <li>Latihan: susun tabel 4 bin operasi untuk blower pengering berkapasitas 37 kW.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan prakiraan permintaan produksi jangka panjang [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi kalkulasi payback VFD pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung penghematan VFD hanya dari aliran rata-rata bulanan yang menyembunyikan jam kerja beban penuh dan beban rendah ekstrem.</p>
  </details>

  <details>
  <summary><h3>E. Pertimbangan efisiensi sistem drive dan rugi tambahan VFD</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan efisiensi internal VFD (sekitar 95%–98%) dan tambahan panas harmonik motor dalam neraca audit [S2][S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun neraca energi lengkap sistem jaringan–VFD–motor–mesin secara realistis [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi konduksi dan switching VFD sebesar 2%–5% daya yang mengalir.</li>
    <li>Penurunan efisiensi sistem total pada beban penuh (100% kecepatan): VFD sedikit lebih boros dibanding DOL.</li>
    <li>Kenaikan rugi motor akibat bentuk gelombang pulsa VFD (sekitar 1%–3% tambahan).</li>
    <li>Dampak panas panel ruang listrik VFD terhadap beban pendingin AC ruang kontrol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η_drive_sys = η_VFD × η_motor,VFD × η_driven_eq; pada operasi 100% konstan, P_in,VFD > P_in,DOL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tambahkan efisiensi VFD aktual dari katalog pada setiap titik kecepatan.</li>
    <li>Evaluasi apakah aplikasi tetap beroperasi dekat 100% kecepatan sepanjang waktu; jika ya, VFD tidak menghemat energi.</li>
    <li>Hitung tambahan beban pendinginan ruangan akibat rugi panas VFD (≈ 2%–3% × daya operasi).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pompa 30 kW yang selalu jalan 100% kapasitas dengan DOL (η_motor = 93%) menarik 32,26 kW; bila diberi VFD (η_VFD = 96,5%), daya input naik menjadi 33,43 kW (+1,17 kW pemborosan).</li>
    <li>Latihan: hitung titik kecepatan impas (break-even speed) di mana penghematan afinitas mulai melampaui rugi 3,5% VFD.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Topologi filter dV/dt, peredaman EMI, dan desain heatsink inverter adalah cakupan bidang 04 KELISTRIKAN [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memberi koreksi realistis pada studi kasus penghematan VFD di Bab 8 dan mitigasi harmonik di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim VFD menghemat energi di semua kondisi bahkan untuk motor yang beroperasi konstan pada 100% kecepatan penuh.</p>
  </details>

  <details>
  <summary><h3>F. Kriteria non-energi: soft start, pengurangan peak, dan perawatan</h3></summary>
  <p><strong>Catatan:</strong> Mencatat manfaat operasional pendamping VFD yang memperkuat kelayakan proyek di luar penghematan kWh [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi manfaat tambahan VFD seperti penurunan arus start, umur segel pompa, dan kenyamanan kontrol proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghapusan lonjakan arus start 5–7× nominal yang menurunkan stres kopling dan sabuk.</li>
    <li>Pengurangan fenomena water hammer pada jaringan pipa saat pompa hidup/mati.</li>
    <li>Stabilitas tekanan proses yang menurunkan tingkat cacat produk atau kebocoran udara.</li>
    <li>Kebutuhan koordinasi keselamatan dengan sistem proteksi dan bypass darurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Manfaat total proyek = penghematan kWh + penurunan demand puncak + pengurangan biaya perawatan terukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Wawancarai tim pemeliharaan untuk mencatat frekuensi penggantian sabuk, bantalan, dan katup akibat start kasar.</li>
    <li>Konversikan manfaat keandalan yang terukur secara konservatif (bukan spekulatif).</li>
    <li>Tandai kebutuhan pemeliharaan pendingin kipas dan filter debu VFD.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: eliminasi lonjakan start pada dua pompa 45 kW menurunkan arus start dari ~480 A menjadi di bawah 95 A sehingga mengurangi kedip tegangan busbar lokal.</li>
    <li>Latihan: daftar 4 risiko jika VFD dipasang tanpa mempertimbangkan pendinginan ruang panel yang berdebu.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman parameter internal VFD atau proteksi isolasi motor terhadap tegangan puncak refleksi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke Bab 8 (evaluasi aplikasi nyata) dan Bab 16 (pemanfaatan profil daya untuk peak shaving).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi suhu dan debu ruang panel sehingga VFD sering mengalami gangguan trip termal dan menggerus penghematan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Evaluasi Pemasangan VFD pada Sistem Pompa, Kipas, dan Kompresor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan prinsip Bab 7 ke dalam studi kelayakan terhitung untuk tiga beban utilitas listrik terbesar di pabrik serta menunjukkan batas penerapannya [S2].</p>

  <details>
  <summary><h3>A. Audit sistem pompa variabel dan efek static head</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kelayakan VFD pada pompa sirkulasi tertutup versus pompa transfer dengan ketinggian angkat tinggi [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan potensi penghematan VFD pada sistem pompa gesek murni dan pompa ber-static head besar [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep kurva sistem H = H_stat + k·Q² dan titik perpotongan dengan kurva pompa.</li>
    <li>Batasan kecepatan minimum agar pompa masih mampu mengalahkan H_stat.</li>
    <li>Peluang memangkas (trimming) impeler bila pompa selalu kebesaran namun aliran konstan.</li>
    <li>Bahaya operasi di luar kurva efisiensi terbaik (BEP) yang memicu kavitasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H_total = H_stat + k · Q²; rasio daya VFD pada aliran x tidak lagi x³ bila H_stat > 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur tekanan isap, tekanan tekan, dan elevasi fluida untuk memetakan H_stat.</li>
    <li>Bandingkan opsi potong impeler (untuk aliran tetap) versus VFD (untuk aliran berubah-ubah).</li>
    <li>Hitung titik kecepatan minimum n_min = n_rated · √(H_stat / H_rated).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pompa dengan H_rated = 60 m dan H_stat = 30 m (50% static head) memiliki n_min sekitar 70,7%; menurunkan kecepatan ke 50% akan menghentikan aliran total.</li>
    <li>Latihan: bandingkan biaya trimming impeler versus VFD pada pompa pendingin yang kelebihan aliran 15% secara permanen.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan hidraulika rinci NPSH dan desain mekanikal seal dibahas pada referensi teknik perpipaan/pompa.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hukum afinitas Bab 7 secara terkoreksi pada sistem fluida pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang VFD pada pompa transfer bertangki tinggi tanpa memeriksa rasio static head atau potensi terhentinya aliran [S2].</p>
  </details>

  <details>
  <summary><h3>B. Audit kipas HVAC, exhaust, dan menara pendingin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang quick wins VFD pada kipas sentrifugal dan aksial utilitas dengan perubahan beban cuaca/produksi [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai penghematan listrik VFD pada kipas menara pendingin dan sistem ventilasi pabrik [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kipas umumnya memiliki head gesek murni (static head nol) sehingga sangat cocok untuk VFD.</li>
    <li>Pengaturan kecepatan kipas menara pendingin berdasarkan suhu air keluar dan wet-bulb.</li>
    <li>Perbandingan sistem multi-kipas nyala-mati versus kontrol VFD serentak.</li>
    <li>Kebutuhan menghindari kecepatan kritis resonansi struktural pada rangka kipas (skip frequency).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_fan = (Q · Δp) / (η_fan · η_belt · η_motor · η_VFD).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rekam arus dan bukaan damper kipas selama perubahan shift atau cuaca siang-malam.</li>
    <li>Pastikan sistem sabuk (V-belt) dalam kondisi prima sebelum menyimpulkan efisiensi mekanik.</li>
    <li>Rancang strategi kontrol kecepatan bersama seluruh sel menara pendingin agar daya kubik maksimal.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: dua kipas menara pendingin 15 kW yang dijalankan bersama pada kecepatan 70% menyerap 2 × 15 × 0,7³ = 10,29 kW poros, jauh lebih hemat dibanding 1 kipas mati dan 1 kipas 100% (15 kW).</li>
    <li>Latihan: hitung penghematan harian jika 1 exhaust fan 22 kW diturunkan dari 100% ke 75% kecepatan selama 10 jam malam.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas desain akustik saluran udara atau termodinamika psikrometrik menara pendingin penuh [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan strategi quick wins 6–24 bulan pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan satu kipas menara pendingin dan memaksa kipas lain tetap di 100% alih-alih memodulasi keduanya di kecepatan lebih rendah.</p>
  </details>

  <details>
  <summary><h3>C. Audit kompresor udara beban variabel (tinjauan utilitas listrik)</h3></summary>
  <p><strong>Catatan:</strong> Menilai sisi efisiensi daya listrik pada kontrol kompresor beban parsial tanpa mengulang bahasan kebocoran udara tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan profil daya listrik kompresor load/unload terhadap kompresor berkecepatan variabel (VSD) [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban tanpa beban (unload power) kompresor ulir tetap dapat memakan 30%–70% daya penuh.</li>
    <li>Pemanfaatan VSD paling efektif sebagai unit trim (penyeimbang fluktuasi), bukan unit base load.</li>
    <li>Rentang operasi efisien VSD biasanya 40%–85% kapasitas.</li>
    <li>Pentingnya menjaga harmonik dan faktor daya pada panel kompresor VSD.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_eff_spesifik = P_in,listrik (kW) / Q_udara (m³/menit); penghematan dari penghilangan jam unload.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rekam grafik daya listrik kompresor selama minimal 1 minggu untuk melihat persentase waktu load/unload.</li>
    <li>Jika rasio waktu unload > 20%, evaluasi kompresor trim VSD atau perbaikan strategi kontrol tekanan.</li>
    <li>Pastikan urutan base load menggunakan kompresor tetap yang paling efisien pada 100% beban.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: kompresor 75 kW yang mengalami unload 35% waktu (menyerap 35 kW saat unload) memboroskan banyak energi dibanding kontrol trim VSD yang menyesuaikan arus terhadap kebutuhan.</li>
    <li>Latihan: evaluasi apakah mengganti satu-satunya kompresor yang beroperasi stabil di 92% beban dengan VSD layak secara energi.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Audit kebocoran jaringan pipa, pemilihan pengering, dan manajemen tekanan udara tekan dibahas pada buku utilitas udara tekan/Buku 47 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman aplikasi VFD pada utilitas pabrik bersama Bab 7 dan kualitas daya harmonik Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kompresor VSD untuk bekerja stabil pada beban 95%–100% sehingga rugi inverter justru menaikkan konsumsi kWh.</p>
  </details>

  <details>
  <summary><h3>D. Keterkaitan VFD dengan batas harmonik IEEE 519-2022</h3></summary>
  <p><strong>Catatan:</strong> Menyadari konsekuensi injeksi arus harmonik ketika banyak motor pabrik beralih ke VFD [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan kebutuhan mitigasi harmonik dasar (choke, filter, atau multi-pulse) saat populasi VFD tumbuh [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyearah 6-pulsa VFD menimbulkan harmonik orde 5, 7, 11, dan 13 [S4].</li>
    <li>Pencegahan resonansi antara kapasitor koreksi faktor daya dan arus harmonik VFD.</li>
    <li>Prinsip pengukuran THD/TDD pada Point of Common Coupling (PCC) menurut IEEE 519-2022 [S4].</li>
    <li>Pemilihan AC line reactor 3%–5% sebagai pelindung dasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>THD_V dan TDD dihitung di PCC berdasarkan rasio I_SC / I_L (batas tegangan THD ≤ 8,0% untuk V ≤ 1 kV; ≤ 5,0% untuk 1–69 kV) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung porsi beban nonlinear (total kVA VFD) terhadap kapasitas kVA transformator.</li>
    <li>Jika porsi beban nonlinear > 20%–30% kapasitas trafo, rencanakan studi harmonik sebelum pengadaan.</li>
    <li>Koordinasikan rencana VFD dengan desain bank kapasitor detuned (Bab 11).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika transformator 1.000 kVA mulai memikul 350 kVA beban VFD 6-pulsa (35%), arus harmonik orde 5 dan 7 dapat memicu panas lebih trafo dan kerusakan kapasitor tanpa detuned reactor.</li>
    <li>Latihan: sebutkan perbedaan evaluasi TDD pada saat beban ringan versus THD arus sesaat menurut IEEE 519-2022 [S4].</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Desain detail filter aktif, rekayasa penyearah 12/18-pulsa, dan analisis impedansi jaringan berada di bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi Bab 12 (kualitas daya dan harmonik utilitas).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang banyak VFD baru di jaringan yang sudah memiliki bank kapasitor polos tanpa memeriksa potensi resonansi harmonik.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan keputusan dan studi kelayakan proyek VFD</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format ringkas evaluasi biaya-manfaat VFD agar memenuhi disiplin audit 6–24 bulan [S2][S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempresentasikan proposal VFD lengkap dengan asumsi aliran, efisiensiDrive, biaya instalasi, dan payback.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen biaya proyek VFD: unit VFD, panel, kabel berpelindung, reactor, komisioning, dan kontrol.</li>
    <li>Kalkulasi penghematan kWh tahunan berdasarkan analisis bin (Bab 7 subbab D).</li>
    <li>Skenario yang wajib dicantumkan: verifikasi sebelum dan sesudah pemasangan.</li>
    <li>Checklist risiko teknis (harmonik, pendinginan panel, static head, dan frekuensi kritis).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPP_VFD = C_total_installed / (E_save_kWh × c_e + nilai_pengurangan_perawatan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Masukkan seluruh komponen biaya terpasang, bukan hanya harga katalog inverter.</li>
    <li>Gunakan angka penghematan konservatif pasca-potongan rugi inverter 3%–4%.</li>
    <li>Tandai proyek yang dapat mencapai balik modal ≤ 24 bulan untuk masuk daftar eksekusi cepat.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: proyek VFD kipas 55 kW menghabiskan biaya terpasang Rp140 juta dan menghemat 65.000 kWh/tahun (Rp91 juta/tahun pada asumsi internal Rp1.400/kWh); SPP = 1,54 tahun (18,5 bulan).</li>
    <li>Latihan: hitung ulang SPP bila pemasangan memerlukan tambahan reactor harmonik dan AC panel sebesar Rp28 juta.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan dibatasi pada kelayakan proyek efisiensi internal, tidak termasuk skema sewa energi pihak ketiga [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 19 (portofolio quick wins 6–24 bulan) dan Bab 20 (M&V).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun payback VFD hanya menggunakan harga unit inverter tanpa memasukkan biaya panel, kabel, reactor, dan komisioning.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Optimasi Transmisi Mekanik dan Sistem Penggerak Pendukung</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi audit motor listrik dengan memeriksa kehilangan daya di antara poros motor dan mesin yang digerakkan, seperti sabuk penggerak, gearbox, dan misalignment [S2].</p>

  <details>
  <summary><h3>A. Evaluasi efisiensi sabuk-V (V-belt) versus sabuk bergigi (synchronous)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi rugi energi pada transmisi sabuk konvensional yang kendur atau usang [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan listrik saat beralih dari sabuk-V standar ke cogged V-belt atau synchronous belt [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efisiensi sabuk-V standar sekitar 93%–95% saat optimal, namun turun ke 88%–90% bila kendur/aus.</li>
    <li>Cogged V-belt (bergerigi dalam) menaikkan efisiensi 1%–2% karena fleksibilitas lebih baik.</li>
    <li>Synchronous belt (timing belt) mampu mencapai ~98% efisiensi karena tanpa selip.</li>
    <li>Indikator lapangan kehilangan energi: bau karet hangus, debu hitam di pelindung sabuk, dan panas puli tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η_belt = P_driven / P_motor; ΔE = P_in · (1 − η_lama/η_baru) · t_op.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur kecepatan poros motor dan kecepatan poros beban sekaligus untuk memeriksa persentase selip.</li>
    <li>Periksa keselarasan (alignment) puli dan tegangan sabuk menggunakan alat ukur tegangan.</li>
    <li>Hitung biaya retrofit synchronous belt versus penghematan listrik tahunan pada motor ≥ 15 kW.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menaikkan efisiensi sabuk pada motor kipas 37 kW (6.000 jam/tahun) dari 92% menjadi 98% menghemat sekitar 37 × (1/0,92 − 1/0,98) × 6.000 = 14.775 kWh/tahun [S2].</li>
    <li>Latihan: evaluasi apakah penggantian sabuk-V ke cogged belt layak secara biaya pada motor 7,5 kW yang jalan 2.000 jam/tahun.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan umur fatik sabuk atau desain puli dari logam tuang.</p>
  <h4>Keterkaitan</h4>
  <p>Quick win mekanik berbiaya rendah yang melengkapi audit motor (Bab 4–6) dan masuk ke portofolio Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan sabuk secara berlebihan untuk mencegah selip sehingga malah merusak bantalan motor dan menaikkan rugi gesekan.</p>
  </details>

  <details>
  <summary><h3>B. Rugi energi pada gearbox dan sistem reduksi kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi jenis gearbox umum (worm gear vs helical gear) dan pengaruh pelumasan terhadap daya listrik [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi pemborosan daya listrik akibat gearbox efisiensi rendah dan viskositas oli tak tepat [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Worm gear memiliki efisiensi lebih rendah (sering 60%–85%) dibanding helical/bevel gear (94%–98%).</li>
    <li>Pengaruh suhu lingkungan dan viskositas pelumas terhadap rugi aduk (churning loss).</li>
    <li>Tanda panas permukaan bodi gearbox berlebih sebagai sinyal pemborosan energi.</li>
    <li>Evaluasi penggantian worm gear rasio tinggi pada motor yang berjalan kontinu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_in,gear = P_out / η_gear; penurunan efisiensi dari 95% ke 75% menaikkan daya input motor sebesar 26,7%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat jenis gearbox, rasio reduksi, dan suhu permukaan bodi saat kondisi beban penuh.</li>
    <li>Bandingkan konsumsi daya motor untuk aplikasi torsi serupa antara unit helical dan worm.</li>
    <li>Gunakan pelumas sintetis sesuai rekomendasi pabrikan untuk mengurangi rugi gesekan internal.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: konveyor yang membutuhkan daya poros 7,5 kW memerlukan input motor 10,0 kW jika memakai worm gear (η = 75%), namun hanya 7,89 kW bila memakai helical gear (η = 95%).</li>
    <li>Latihan: hitung penghematan energi tahunan (5.000 jam/tahun) dari penggantian gearbox pada contoh di atas.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kekuatan gigi, keausan pitting, dan analisis getaran gearbox berada di cakupan teknik mesin elemen mesin [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi pembacaan efisiensi total sistem penggerak saat melakukan audit Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengaudit efisiensi motor IE1 ke IE3 sambil membiarkan worm gear ber-efisiensi 70% beroperasi di belakangnya.</p>
  </details>

  <details>
  <summary><h3>C. Dampak misalignment poros dan ketegangan kopling</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kesalahan penyelarasan poros menggerus energi listrik sekaligus memperpendek umur bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai potensi rugi energi akibat misalignment sudut atau paralel melalui observasi arus dan termografi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen rugi tambahan pada bantalan dan elemen kopling akibat gaya reaksi misalignment.</li>
    <li>Perubahan tren arus beban dan suhu bearing housing sebelum/sesudah penyelarasan ulang.</li>
    <li>Manfaat pelengkap keandalan operasional di luar penghematan energi 0,5%–2%.</li>
    <li>Penggunaan alignment laser sebagai standar pemeliharaan presisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔP_align = f(offset, sudut, torsi, rpm); suhu bearing yang meningkat merupakan indikator primer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Inspeksi suhu rumah bantalan dengan kamera termal atau termometer inframerah.</li>
    <li>Periksa bunyi abnormal dan kondisi keausan elemen karet kopling.</li>
    <li>Jadwalkan penyelarasan ulang presisi pada motor daya besar saat pemeliharaan terencana.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: penurunan rugi gesekan 1,5% pada motor pompa 90 kW (7.000 jam/tahun) setara penghematan sekitar 9.450 kWh/tahun di samping pencegahan gagal bantalan.</li>
    <li>Latihan: daftar 3 gejala lapangan yang membedakan rugi kopling dari rugi listrik motor.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan langkah kerja penyetelan laser alignment secara mekanis [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi program quick wins pemeliharaan efisiensi di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbaikan alignment pada saat memasang motor baru IE3 sehingga efisiensi total tetap tergerus.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh kualitas pelumasan bantalan motor dan mesin</h3></summary>
  <p><strong>Catatan:</strong> Meninjau dampak pemilihan pelumas dan jadwal pelumasan berlebih terhadap rugi panas bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dampak negatif over-greasing atau viskositas salah terhadap kenaikan rugi gesekan listrik [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Over-greasing menyebabkan panas berlebih akibat kerja aduk mekanis di dalam rumah bantalan.</li>
    <li>Kesesuaian kelas kekentalan pelumas dengan suhu dan kecepatan putaran poros.</li>
    <li>Penggunaan oli sintetis pada gearbox besar yang beroperasi kontinu.</li>
    <li>Hubungan kenaikan suhu bantalan dengan rugi daya mekanis terukur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_friction ∝ μ · N · r (pengaruh viskositas dan kecepatan terhadap rugi gesekan fluida).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tinjau jadwal dan takaran gemuk bantalan agar sesuai spesifikasi buku manual motor.</li>
    <li>Gunakan ultrasonik atau pemantauan suhu saat melakukan relubrikasi.</li>
    <li>Cek potensi penggantian pelumas mineral ke sintetis untuk pengurangan rugi 1%–3% pada gearbox besar.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menurunkan rugi mekanis 2% pada satu gearbox besar 45 kW yang jalan 6.000 jam/tahun menghemat sekitar 5.400 kWh/tahun.</li>
    <li>Latihan: jelaskan mengapa menambahkan gemuk dua kali lebih sering dari jadwal justru dapat menaikkan suhu operasi motor.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Kimia aditif pelumas dan tribologi mendalam berada di luar lingkup buku efisiensi utilitas listrik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan strategi pemeliharaan energi rendah biaya pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan gemuk hingga keluar dari seal motor karena asumsi 'semakin penuh semakin aman'.</p>
  </details>

  <details>
  <summary><h3>E. Pendekatan holistik sistem motor: wire-to-shaft-to-process</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh efisiensi berantai dari panel distribusi hingga keluaran akhir mesin produksi [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi total rantai transmisi dan memprioritaskan mata rantai terlemah terlebih dahulu [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip perkalian efisiensi berantai: η_total = η_trafo × η_kabel × η_VFD × η_motor × η_transmisi × η_mesin.</li>
    <li>Dampak berlipat ganda: menghemat 1 kW di ujung proses menghemat > 1,3 kW di sumber listrik.</li>
    <li>Urutan audit yang benar: kurangi beban proses dulu, baru perbaiki transmisi, lalu motor dan daya.</li>
    <li>Integrasi ke rencana aksi pabrik terpadu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η_total = ∏ η_i; penghematan daya input per 1 kW penghematan beban = 1 / η_total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun diagram blok rantai efisiensi untuk satu sistem utilitas utama (misalnya pompa pendingin).</li>
    <li>Isi estimasi efisiensi setiap blok berdasarkan data audit lapangan dan spesifikasi katalog.</li>
    <li>Identifikasi blok dengan rugi kW absolut terbesar sebagai titik intervensi utama.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika η_trafo = 0,98, η_kabel = 0,985, η_motor = 0,93, η_belt = 0,94, dan η_pompa = 0,72, maka η_total = 0,607 (60,7%); memotong 10 kW beban berguna menghemat 16,5 kW di sisi primer trafo.</li>
    <li>Latihan: hitung ulang η_total jika efisiensi pompa ditingkatkan menjadi 0,78 dan sabuk ke 0,98.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada audit sistem listrik-mekanik terintegrasi tanpa mengambil alih perancangan proses kimia atau termal [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup blok sistem motor (Bab 3–9) sebelum beralih ke blok koreksi faktor daya dan kualitas daya (Bab 10–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran besar pada upgrade motor 2% sementara efisiensi pompa atau katup di hilir membuang 30% energi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Dasar Faktor Daya dan Perhitungan Koreksi Bank Kapasitor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konsep daya aktif, reaktif, dan semu serta prosedur perhitungan kapasitas bank kapasitor untuk menaikkan faktor daya utilitas listrik pabrik ke rentang target yang sehat [S2].</p>

  <details>
  <summary><h3>A. Segitiga daya, displacement PF, dan true PF</h3></summary>
  <p><strong>Catatan:</strong> Membedakan faktor daya pergeseran (cos φ) dan faktor daya sejati (true PF) pada jaringan berbeban nonlinear [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penyebab rendahnya faktor daya akibat beban induktif versus akibat distorsi harmonik [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi segitiga daya: P (kW), Q (kvar), dan S (kVA).</li>
    <li>Displacement Power Factor (DPF = cos φ_1) hanya memperhitungkan gelombang fundamental.</li>
    <li>True Power Factor (PF = P/S) ikut memasukkan daya distorsi harmonik (D).</li>
    <li>Mengapa bank kapasitor hanya memperbaiki DPF, bukan komponen harmonik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>True PF = P / √(P² + Q_1² + D²) = DPF / √(1 + THD_I²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Baca nilai DPF, true PF, dan THD_I secara terpisah dari layar power quality analyzer.</li>
    <li>Hitung selisih antara DPF dan true PF untuk menilai besar pengaruh harmonik.</li>
    <li>Tentukan strategi perbaikan: kapasitor untuk Q_1 induktif, atau mitigasi harmonik untuk D.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada jaringan dengan DPF = 0,95 dan THD_I = 40% (0,40), True PF = 0,95 / √(1 + 0,16) = 0,882; menambah kapasitor biasa tidak akan mampu menaikkan PF menjadi 0,95.</li>
    <li>Latihan: hitung daya semu S dan daya reaktif Q untuk beban 500 kW dengan PF = 0,76.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem kompensasi elektronika daya seperti STATCOM atau active front end secara detail (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis untuk penentuan kapasitas kapasitor pada subbab B dan desain panel di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menaikkan True PF yang rendah akibat harmonik VFD hanya dengan menambah step kapasitor biasa [S4].</p>
  </details>

  <details>
  <summary><h3>B. Menghitung kebutuhan kvar kompensasi bank kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus standar perhitungan daya reaktif kapasitif untuk menaikkan faktor daya dari nilai awal ke nilai target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar Qc (kvar) yang dibutuhkan serta penurunan arus dan daya semu yang dihasilkan [S2][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan titik target PF (umumnya 0,92–0,96 lagging) untuk mencegah kondisi leading.</li>
    <li>Menghindari koreksi berlebihan saat beban rendah agar tidak terjadi kenaikan tegangan busbar.</li>
    <li>Perbandingan nilai kVA terbebaskan (released capacity) pada transformator.</li>
    <li>Variasi nilai Qc sepanjang hari berdasarkan data profil logging.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Qc = P · (tan φ_1 − tan φ_2) = P · [√(1/PF_1² − 1) − √(1/PF_2² − 1)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil nilai rata-rata dan maksimum P serta PF_1 dari data logger selama 7 hari.</li>
    <li>Hitung Qc untuk beberapa target (0,92; 0,95; 0,97) dan amati kenaikan marginal kvar yang cepat.</li>
    <li>Evaluasi kapasitas transformator yang terbebaskan: ΔS = P · (1/PF_1 − 1/PF_2).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pabrik dengan beban P = 800 kW pada PF_1 = 0.78 ingin dinaikkan ke PF_2 = 0.95; Qc = 800 × (0.802 − 0.329) = 378.9 kvar. Daya semu turun dari 1025.6 kVA menjadi 842.1 kVA (terbebaskan 183.5 kVA).</li>
    <li>Latihan: hitung kebutuhan Qc jika beban yang sama dinaikkan ke PF = 0,98 dan bandingkan lonjakan kvar-nya.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kalkulasi rekayasa utilitas pabrik; rumus denda/tarif kVARh utilitas berada di luar cakupan seri ini [S2][S4].</p>
  <h4>Keterkaitan</h4>
  <p>Masukan langsung untuk pemilihan step panel kapasitor otomatis di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang kapasitor berdasarkan satu pengukuran PF sesaat sehingga panel kekurangan kapasitas saat beban puncak atau berlebih saat libur.</p>
  </details>

  <details>
  <summary><h3>C. Pengurangan rugi tembaga (I²R) pada transformator dan kabel</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penghematan energi nyata (kWh) dari penurunan arus distribusi pasca-koreksi faktor daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase dan nilai kWh penurunan rugi distribusi setelah faktor daya diperbaiki [S2][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi konduktor berbanding lurus dengan kuadrat arus total, sehingga berbanding terbalik kuadrat PF.</li>
    <li>Peningkatan margin tegangan pada ujung kabel panjang motor.</li>
    <li>Pembebasan ruang kapasitas transformator yang hampir penuh tanpa investasi trafo baru.</li>
    <li>Estimasi konservatif penghematan energi internal pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio rugi baru/lama = (I_2/I_1)² = (PF_1/PF_2)²; ΔP_loss = P_loss,lama · [1 − (PF_1/PF_2)²].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Perkirakan rugi distribusi eksisting dari resistansi kabel utama dan rugi beban transformator.</li>
    <li>Hitung rasio pengurangan rugi kuadratik berdasarkan perbaikan PF.</li>
    <li>Verifikasi penurunan rugi dengan membandingkan arus feeder sebelum dan sesudah bank kapasitor aktif.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menaikkan PF dari 0,78 ke 0,95 menurunkan rasio rugi I²R menjadi (0,78/0,95)² = 0,674 (turun 32,6% pada rugi kabel dan lilitan trafo).</li>
    <li>Latihan: jika rugi beban saluran dan trafo eksisting mencapai 18 kW rata-rata selama 6.000 jam/tahun, hitung kWh/tahun yang dihemat.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan dibatasi pada segmen distribusi internal pelanggan; tidak menghitung rugi jaringan transmisi luar [S2][S4].</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penghematan energi fisik di luar manfaat kapasitas trafo dan kualitas tegangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim koreksi faktor daya menurunkan konsumsi daya aktif kW mesin motor secara langsung.</p>
  </details>

  <details>
  <summary><h3>D. Kompensasi lokal, kelompok, dan terpusat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan dan kelemahan tiga strategi penempatan kapasitor di dalam pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi penempatan kapasitor yang tepat untuk profil motor besar versus beban tersebar [S2][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompensasi lokal (di terminal motor besar): paling efektif menurunkan rugi kabel pabrik.</li>
    <li>Kompensasi kelompok (di sub-panel MCC): cocok untuk sekelompok motor operasi serempak.</li>
    <li>Kompensasi terpusat (APFC di panel MDP): termurah per kvar dan mudah dikendalikan otomatis.</li>
    <li>Batas kapasitas kapasitor lokal agar tidak menimbulkan self-excitation saat motor dimatikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q_c,lokal maksimum ≤ 90% · Q_0 (daya reaktif tanpa beban motor) guna mencegah tegangan berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Petakan motor berdaya besar yang jalan kontinu dan jauh dari ruang trafo untuk kandidat lokal.</li>
    <li>Gunakan APFC terpusat di MDP untuk menyeimbangkan variasi beban campuran.</li>
    <li>Periksa rasio Q_c lokal terhadap arus magnetisasi tanpa beban motor sebelum pemasangan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 75 kW dengan daya reaktif tanpa beban sekitar 22 kvar sebaiknya diberi kapasitor lokal tidak lebih dari 0,9 × 22 ≈ 19,8 kvar (rating standar 15 atau 17,5 kvar).</li>
    <li>Latihan: tentukan penempatan optimal untuk pabrik dengan 3 motor chiller 110 kW di atap dan 40 motor kecil di lantai produksi.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Detail skema switching kontaktor maupun pengkabelan proteksi lokal mengikuti bidang 04 KELISTRIKAN [S2][S4].</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan dalam perancangan step dan pengoperasian panel APFC pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor lokal terlalu besar pada motor sehingga ketika daya terputus, tegangan sisa motor merusak isolasi.</p>
  </details>

  <details>
  <summary><h3>E. Penurunan tegangan jatuh dan kapasitas trafo terbebaskan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung manfaat tambahan perbaikan profil tegangan serta penundaan investasi upgrade transformator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah koreksi PF cukup untuk mengatasi overload kVA transformator yang mendekati batas [S2][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara arus reaktif tinggi dan jatuh tegangan ΔV = √3·I·(R cos φ + X sin φ).</li>
    <li>Penambahan margin daya aktif yang dapat disuplai transformator setelah PF membaik.</li>
    <li>Dampak positif kestabilan tegangan terhadap kinerja starting motor besar.</li>
    <li>Kondisi di mana upgrade fisik transformator tetap tak terhindarkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_max_baru = S_trafo · PF_2; ΔP_kapasitas = S_trafo · (PF_2 − PF_1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung kVA beban puncak saat ini dan bandingkan dengan rating nameplate trafo.</li>
    <li>Hitung kVA terbebaskan pasca-koreksi PF menuju 0,95.</li>
    <li>Periksa apakah ruang kVA tambahan mampu menampung rencana penambahan mesin baru.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: transformator 1.000 kVA pada PF = 0,78 hanya sanggup menyuplai daya aktif maksimum 780 kW; saat dinaikkan ke PF = 0,95, kapasitas daya aktif naik menjadi 950 kW (tambahan ruang 170 kW tanpa ganti trafo).</li>
    <li>Latihan: tentukan apakah pabrik berbeban 860 kW dengan trafo 1.000 kVA perlu ganti trafo jika PF saat ini 0,80.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup koordinasi relay tegangan atau desain pengubah tap otomatis OLTC [S2][S4].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbaikan PF (Bab 10–11) dengan analisis pembebanan transformator (Bab 13–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengusulkan pembelian transformator kedua padahal kapasitas trafo lama tercekik oleh daya reaktif rendah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Implementasi dan Pemeliharaan Bank Kapasitor (APFC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemilihan step panel Automatic Power Factor Correction (APFC), pencegahan resonansi dengan reaktor detuned, dan pemeliharaan aman di ruang panel pabrik [S4].</p>

  <details>
  <summary><h3>A. Pemilihan konfigurasi step dan sensitivitas kontroler APFC</h3></summary>
  <p><strong>Catatan:</strong> Merancang ukuran step kapasitor agar faktor daya stabil dekat target tanpa sering terjadi switching berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio step bank kapasitor (misalnya 1:2:2:4 atau linear) berdasarkan profil beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trade-off antara resolusi koreksi (step kecil) dan biaya panel/kontaktor.</li>
    <li>Pengaturan ambang switching C/K agar tidak terjadi hunting (nyala-mati berulang).</li>
    <li>Pengaturan waktu tunda (delay time) untuk menunggu pengosongan muatan kapasitor.</li>
    <li>Pemilihan regulator APFC yang mendukung pengukuran true-RMS dan alarm THD [S4].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C/K ≈ (Q_step_terkecil / (√3 · V_LL · rasio_CT)) × 0,65.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi daya reaktif minimum saat beban malam/akhir pekan dan beban puncak produksi.</li>
    <li>Pilih step terkecil sekitar 10%–20% dari total bank untuk menjaga transisi mulus.</li>
    <li>Verifikasi waktu pengosongan resistor discharge (≤ 50 V dalam 60 detik atau sesuai standar pabrikan).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: untuk bank total 400 kvar pada beban bervariasi, konfigurasi 8 step (25+25+50+50+50+50+75+75 kvar) memberi resolusi 25 kvar sehingga PF tetap stabil di 0,94–0,96.</li>
    <li>Latihan: hitung apakah satu step tunggal 100 kvar memadai jika beban malam hanya menarik 60 kvar.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pengkabelan internal kontaktor dan skema proteksi busbar panel mengikuti standar bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil kebutuhan Qc dari Bab 10 menjadi spesifikasi pengadaan panel praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel waktu tunda controller terlalu cepat sehingga kontaktor menutup saat kapasitor masih bermuatan penuh dan memicu ledakan kontak.</p>
  </details>

  <details>
  <summary><h3>B. Resonansi harmonik dan penggunaan detuned reactor</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan dini kapasitor akibat resonansi paralel dengan beban nonlinear seperti VFD [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan bank kapasitor wajib dilengkapi detuned reactor (p = 7% atau 14%) [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep frekuensi resonansi paralel antara induktansi transformator dan kapasitansi bank.</li>
    <li>Bahaya penguatan arus harmonik orde 5 (250 Hz) dan orde 7 (350 Hz) pada sistem 50 Hz [S4].</li>
    <li>Fungsi detuned reactor 7% (frekuensi tala ~189 Hz) untuk mencegah resonansi di bawah orde 5.</li>
    <li>Pemilihan rating tegangan kapasitor yang dinaikkan (misalnya 440 V–525 V pada jaringan 400 V).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f_r = f_1 · √(S_SC / Q_c); rasio detuning p = X_L / X_C (p = 7% → f_tune = 50/√0,07 ≈ 189 Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung daya hubung singkat S_SC transformator dan periksa orde resonansi h_r = √(S_SC / Q_c).</li>
    <li>Jika h_r dekat dengan orde harmonik dominan (5, 7, 11) atau beban nonlinear > 20%, wajibkan detuned reactor.</li>
    <li>Sesuaikan rating tegangan kapasitor akibat kenaikan tegangan kontinu U_c = U_n / (1 − p).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada jaringan 400 V 50 Hz dengan detuning 7%, tegangan di terminal kapasitor naik menjadi 400 / (1 − 0,07) = 430,1 V sehingga diperlukan kapasitor minimal kelas 440 V atau 480 V.</li>
    <li>Latihan: hitung frekuensi resonansi f_r untuk trafo dengan S_SC = 18 MVA dan bank kapasitor 300 kvar.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Desain filter aktif dan studi spektrum harmonik detail merupakan kewenangan bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keamanan bank kapasitor saat populasi VFD (Bab 8) dan beban nonlinear meningkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor polos di pabrik ber-VFD tinggi yang kemudian membengkak dan terbakar akibat resonansi orde 5.</p>
  </details>

  <details>
  <summary><h3>C. Inspeksi berkala, pengukuran arus, dan deteksi degradasi kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rutinitas pemeliharaan sederhana agar kapasitas kvar panel APFC tidak menyusut diam-diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapasitor yang turun nilai kapasitansinya atau sekring putus melalui inspeksi arus dan termografi [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan nilai kapasitansi μF secara bertahap akibat degradasi dielektrik metalized film.</li>
    <li>Gejala kerusakan: arus fasa tidak seimbang, bodi kaleng menggembung, dan suhu tinggi.</li>
    <li>Pemeriksaan kekencangan baut terminal dan keandalan kipas ventilasi panel.</li>
    <li>Rekam jejak bulanan jumlah step aktif dan PF puncak pada meter utama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_c = Q_c / (√3 · V_LL); kapasitor dinyatakan turun kinerja bila I_c < 90% nilai nominal nameplate.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur arus tiap fasa per step saat aktif dengan clamp meter true-RMS.</li>
    <li>Bandingkan arus terukur terhadap arus nominal step dan antar-ketiga fasa.</li>
    <li>Lakukan pemindaian termografi tahunan pada kontaktor, reaktor, dan terminal sekring.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: step 50 kvar pada 400 V semestinya menarik arus 50.000 / (√3 × 400) = 72,2 A; bila satu fasa hanya menarik 48 A (66,5%), elemen internal sudah rusak sebagian dan perlu diganti.</li>
    <li>Latihan: buat daftar periksa pemeliharaan triwulanan 7 butir untuk ruang panel APFC.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode perbaikan internal kaleng kapasitor karena bersifat komponen sekali pakai [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan keandalan penghematan koreksi PF dalam jangka panjang (Bab 19–20).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat angka PF pada layar panel tanpa memeriksa bahwa 3 dari 8 step kapasitor sudah putus sekring.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur keselamatan pengosongan muatan dan ventilasi ruang panel</h3></summary>
  <p><strong>Catatan:</strong> Menekankan keselamatan kerja saat audit maupun pemeliharaan bank kapasitor bertegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan langkah LOTO dan verifikasi tegangan sisa sebelum menyentuh terminal kapasitor [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitor dapat menyimpan muatan berbahaya beberapa menit setelah pemutus dibuka.</li>
    <li>Kebutuhan waktu tunggu wajib (≥ 5 menit) serta pengukuran langsung multimeter DC.</li>
    <li>Batas suhu ambien ruang panel kapasitor agar umur dielektrik tidak turun drastis.</li>
    <li>Kewajiban menjaga jarak aman dari bahan mudah terbakar di sekitar reaktor panas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T_ruang ideal ≤ 35–40 °C; kenaikan suhu +10 °C dapat memangkas umur pakai dielektrik kapasitor secara drastis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Matikan suplai utama panel dan lakukan prosedur LOTO.</li>
    <li>Tunggu minimal 5 menit untuk pengosongan resistor discharge, lalu verifikasi tegangan fasa-fasa dan fasa-tanah = 0 V.</li>
    <li>Pastikan filter udara dan exhaust fan panel bebas debu untuk membuang panas reaktor.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: sebuah panel APFC detuned 400 kvar menghasilkan rugi panas sekitar 1,5% (≈ 6 kW), setara dengan beban pendinginan signifikan yang membutuhkan aliran ventilasi memadai.</li>
    <li>Latihan: identifikasi tiga bahaya utama jika membuka pintu panel APFC sambil langsung mengganti sekring.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Standar proteksi arc-flash penuh dan desain pemadam kebakaran panel merujuk pada regulasi keselamatan bidang 04 KELISTRIKAN [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi protokol keselamatan lapangan Bab 1 subbab E dan evaluasi keandalan utilitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tegangan langsung hilang ketika MCB bank kapasitor dimatikan tanpa mengukur muatan sisa DC.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi pengembalian modal (payback) proyek koreksi PF</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kelayakan finansial perbaikan faktor daya dari sisi pengurangan rugi internal dan pembebasan kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun perhitungan ROI koreksi PF yang memisahkan penghematan kWh rugi dan nilai kapasitas trafo [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen biaya: panel APFC (polos vs detuned), kabel, pemasangan, dan proteksi.</li>
    <li>Penghematan fisik: turunnya rugi kabel dan lilitan trafo (Bab 10 subbab C).</li>
    <li>Nilai strategis: menghindari pembelian trafo baru saat ekspansi beban.</li>
    <li>Catatan batas: penalti tarif kVARh utilitas dihitung hanya sebagai parameter kebijakan eksternal di luar seri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPP_APFC = C_panel_terpasang / (ΔE_rugi × c_e + nilai_penghindaran_upgrade_aset).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Masukkan biaya terpasang panel APFC termasuk detuned reactor bila diperlukan.</li>
    <li>Hitung penurunan kWh rugi internal I²R sebagai dasar penghematan energi murni.</li>
    <li>Dokumentasikan manfaat kapasitas kVA trafo yang terbebaskan secara kualitatif dan kuantitatif.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: panel APFC detuned 400 kvar seharga Rp135 juta menurunkan rugi distribusi 22.000 kWh/tahun (Rp30,8 juta/tahun) sekaligus menunda kebutuhan trafo tambahan; bila pabrik juga mencatat efisiensi biaya kVARh internal, payback lazim berada di kisaran 10–22 bulan.</li>
    <li>Latihan: bandingkan risiko biaya jangka panjang antara panel kapasitor polos yang lebih murah versus panel detuned.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merumuskan skema denda atau negosiasi tarif perusahaan listrik (di luar cakupan seri ini) [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian penting dalam matriks quick wins 6–24 bulan pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan harga panel polos langsung terhadap panel detuned tanpa memperhitungkan risiko kerusakan total akibat harmonik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kualitas Daya dan Pengendalian Harmonik Utilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan audit kualitas daya dasar mengacu IEEE 519-2022 [S4] untuk mendeteksi distorsi harmonik, kedip tegangan, dan ketidakseimbangan fasa yang menggerus efisiensi motor serta transformator.</p>

  <details>
  <summary><h3>A. Sumber beban nonlinear dan mekanisme pembentukan harmonik</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi peralatan pabrik yang menyuntikkan arus harmonik ke jaringan distribusi internal [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan sumber harmonik dominan di pabrik serta spektrum orde karakteristiknya [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban nonlinear utama: VFD 6-pulsa, UPS, rectifier, lampu LED driver murah, dan mesin las.</li>
    <li>Harmonik karakteristik penyearah 6-pulsa: h = 6k ± 1 (orde 5, 7, 11, 13).</li>
    <li>Harmonik urutan nol (triplen: orde 3, 9, 15) pada beban satu fasa yang menumpuk di kabel netral.</li>
    <li>Perbedaan antara arus fundamental (50 Hz) dan arus distorsi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>h = 6k ± 1 (untuk konverter 6-pulsa); I_h,ideal ≈ I_1 / h pada gelombang persegi ideal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Inventarisasi seluruh feeder dengan beban VFD, UPS, dan penerangan elektronik skala besar.</li>
    <li>Catat rasio daya beban nonlinear terhadap daya nominal transformator suplai.</li>
    <li>Ukur arus kabel netral pada panel penerangan dan perkantoran untuk mendeteksi arus triplen.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada konverter 6-pulsa ideal dengan arus fundamental 100 A, arus harmonik orde ke-5 dapat mencapai mendekati 100/5 = 20 A dan orde ke-7 mendekati 14,3 A.</li>
    <li>Latihan: sebutkan mengapa beban tiga fasa VFD tidak menimbulkan harmonik orde ke-3 signifikan pada kondisi seimbang.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan matematis deret Fourier dan simulasi konverter switching berada di bidang 04 KELISTRIKAN [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman dampak VFD (Bab 8) dan rugi tambahan transformator (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan beban kecil dalam jumlah masif (seperti ratusan driver LED tanpa PFC) yang bersama-sama memicu arus netral tinggi.</p>
  </details>

  <details>
  <summary><h3>B. Batas distorsi tegangan THD dan arus TDD IEEE 519-2022</h3></summary>
  <p><strong>Catatan:</strong> Membaca tabel batas kepatuhan IEEE 519-2022 di titik sambung bersama (PCC) dan perubahan edisi 2022 [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah hasil logging harmonik pabrik melampaui batas tegangan THD dan arus TDD IEEE 519-2022 [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas THD tegangan pada PCC: 8,0% (V ≤ 1,0 kV), 5,0% (1 kV < V ≤ 69 kV), 2,5% (69–161 kV) [S4].</li>
    <li>Perbedaan krusial antara THD_I (pembagi arus sesaat) dan TDD (pembagi arus demand maksimum I_L) [S4].</li>
    <li>Pengaruh rasio hubung singkat I_SC / I_L terhadap batas TDD (5% hingga 20%) [S4].</li>
    <li>Perubahan utama edisi 2022: harmonik genap orde 2, 4, dan 6 dibatasi 50% dari nilai tabel [S4].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>THD_V = √(Σ V_h²) / V_1 × 100%; TDD = √(Σ I_h²) / I_L × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan lokasi PCC (titik pertemuan instalasi pabrik dan jaringan utilitas) [S4].</li>
    <li>Dapatkan nilai arus hubung singkat I_SC dan rata-rata demand maksimum 12 bulan I_L.</li>
    <li>Rekam data selama minimal 7 hari dan bandingkan persentil harian/mingguan terhadap tabel IEEE 519-2022 [S4].</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada bus 20 kV dengan I_SC/I_L = 35 (rentang 20–50), batas TDD yang diizinkan adalah 8,0% dan batas THD tegangan adalah 5,0% [S4].</li>
    <li>Latihan: jelaskan mengapa pengukuran THD_I = 60% saat beban pabrik hanya 10% belum tentu melanggar batas TDD IEEE 519-2022 [S4].</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan audit sertifikasi kepatuhan utilitas resmi; hasil dipakai sebagai skrining rekayasa internal sebelum melibatkan konsultan kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penentuan kebutuhan mitigasi harmonik pada subbab D dan audit trafo Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur THD arus di terminal satu unit VFD lalu langsung menyimpulkan seluruh pabrik melanggar IEEE 519-2022 [S4].</p>
  </details>

  <details>
  <summary><h3>C. Dampak harmonik terhadap rugi motor, transformator, dan kabel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tambahan panas dan pemborosan energi akibat arus RMS yang membesar oleh komponen harmonik [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor peningkatan arus RMS dan rugi panas tambahan pada kabel maupun belitan akibat harmonik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan arus RMS total tanpa menghasilkan daya kerja berguna tambahan.</li>
    <li>Efek kulit (skin effect) yang menaikkan resistansi efektif kabel pada frekuensi harmonik tinggi.</li>
    <li>Peningkatan rugi arus eddy di dalam transformator yang berbanding lurus kuadrat orde harmonik (h²).</li>
    <li>Kelebihan beban kabel netral akibat penjumlahan harmonik kelipatan tiga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_RMS = I_1 · √(1 + THD_I²); rugi eddy trafo ∝ ∑ (I_h / I_1)² · h².</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung rasio kenaikan rugi tembaga I_RMS² / I_1² dari nilai THD_I hasil logging.</li>
    <li>Periksa suhu kabel netral pada panel distribusi beban satu fasa elektronik.</li>
    <li>Identifikasi transformator yang perlu derating karena memikul beban harmonik tinggi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika THD_I = 35% (0,35), arus RMS naik menjadi I_1 × √(1 + 0,1225) = 1,060 × I_1, sehingga rugi resistif I²R meningkat 12,25% di atas arus fundamental murni.</li>
    <li>Latihan: hitung kenaikan rugi I²R pada kabel jika THD_I mencapai 50%.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan faktor K (K-factor) transformator secara mendetail berada di ranah desain kelistrikan (bidang 04) [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan evaluasi rugi beban transformator pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan THD arus 40% karena menganggapnya hanya 'gangguan sinyal' tanpa menghitung tambahan rugi panas 16%.</p>
  </details>

  <details>
  <summary><h3>D. Gambaran umum strategi mitigasi harmonik untuk auditor energi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara ringkas opsi mitigasi harmonik agar auditor dapat memberi rekomendasi awal yang realistis [S4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arah mitigasi awal (line reactor, detuned filter, passive/active filter, atau multi-pulse) sesuai skala masalah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>AC line reactor (3%–5%): solusi murah dan efektif untuk meredam THD_I VFD tunggal.</li>
    <li>Penyearah 12-pulsa atau 18-pulsa pada motor penggerak daya sangat besar.</li>
    <li>Passive tuned filter untuk menyerap orde dominan tunggal (misalnya orde 5).</li>
    <li>Active harmonic filter (AHF) untuk beban berubah-ubah yang memerlukan kepatuhan ketat [S4].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi awal: biaya mitigasi per ampere harmonik vs risiko rugi panas dan kegagalan kapasitor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Mulai dari perbaikan murah seperti penambahan choke/reactor pada VFD berdaya besar.</li>
    <li>Pertimbangkan AHF bila banyak beban nonlinear kecil tersebar dan terus berubah.</li>
    <li>Libatkan insinyur kelistrikan bidang 04 untuk studi akhir sebelum pengadaan filter aktif.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menambahkan AC line reactor 3%–5% pada satu VFD 55 kW umumnya memangkas THD_I dari sekitar 80%–100% menjadi 35%–45% dengan biaya jauh di bawah filter aktif.</li>
    <li>Latihan: bandingkan keunggulan dan keterbatasan filter pasif versus filter aktif pada pabrik beban dinamis.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang nilai induktansi/kapasitansi filter maupun algoritma kontrol AHF (ranah bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan tindak lanjut atas temuan VFD Bab 8 dan panel APFC Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung merekomendasikan filter aktif mahal untuk satu masalah kecil yang sebenarnya dapat ditangani line reactor sederhana.</p>
  </details>

  <details>
  <summary><h3>E. Audit kedip tegangan (voltage sag) dan ketidakseimbangan fasa</h3></summary>
  <p><strong>Catatan:</strong> Memetakan gangguan tegangan singkat yang memicu trip VFD, restart produksi, dan pemborosan energi startup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kejadian voltage sag internal pabrik dari gangguan eksternal jaringan utilitas [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kedip tegangan (penurunan RMS 10%–90% selama 0,5 siklus hingga 1 menit).</li>
    <li>Penyebab internal: penyalaan motor besar DOL tanpa soft start/VFD.</li>
    <li>Dampak energi: terbuangnya bahan baku, waktu restart, dan beban puncak berulang.</li>
    <li>Solusi praktis sisi beban: pengurutan waktu start (staggered starting).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV_sag(%) = (V_nom − V_min) / V_nom × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Konfigurasikan mode trigger event pada power quality logger selama minimal 7 hari.</li>
    <li>Cocokkan stempel waktu sag dengan jadwal penyalaan mesin besar di lantai pabrik.</li>
    <li>Rekomendasikan penjadwalan start bertahap untuk mencegah dua motor besar menyala serentak.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika penyalaan kompresor 110 kW memicu kedip tegangan dari 400 V ke 344 V (turun 14%), beberapa VFD yang peka dapat trip dan menyebabkan penghentian lini produksi.</li>
    <li>Latihan: buat urutan start bertahap untuk 4 motor pompa besar agar lonjakan arus simultan berkurang.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Proteksi penangkal petir, recloser utilitas, dan desain sistem UPS skala besar berada di bidang 04 KELISTRIKAN [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kualitas data Bab 2 dan pengaturan beban puncak pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan suplai jaringan utilitas sebelum memeriksa apakah sag berasal dari start motor besar di dalam pabrik sendiri.</p>
  </details>

  <details>
  <summary><h3>F. Protokol pelaporan survei kualitas daya untuk manajemen pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan temuan harmonik dan kualitas daya yang teknis menjadi rekomendasi tindakan yang dapat dipahami manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum data spektrum harmonik dan event sag ke dalam laporan ringkas berprioritas risiko.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan eksekutif indikator merah/kuning/hijau (THD_V, TDD, V_unb, PF).</li>
    <li>Visualisasi grafik tren 7 hari dan tangkapan layar event abnormal utama.</li>
    <li>Estimasi dampak finansial akibat panas berlebih, kegagalan kapasitor, atau downtime.</li>
    <li>Peta jalan tindakan bertahap bersama tim listrik internal atau konsultan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi risiko: Kritis (melampaui batas IEEE 519-2022 / panas panel), Waspada (mendekati batas), Normal [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan angka terukur persentil ke-95 terhadap batas standar yang relevan.</li>
    <li>Sertakan foto termografi pendukung bila ditemukan titik panas akibat arus harmonik/netral.</li>
    <li>Tutup laporan dengan daftar prioritas tindakan beserta penanggung jawab dan tenggat.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: dari 5 bus panel utama yang diuji, 4 bus berstatus hijau (THD_V < 3,5%) dan 1 bus utilitas VFD berstatus kuning (THD_V = 6,2%, TDD = 11,5%) sehingga direkomendasikan pemasangan reactor terfokus.</li>
    <li>Latihan: susun templat ringkasan eksekutif kualitas daya setengah halaman.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan laporan sertifikasi resmi kelistrikan laik operasi (SLO).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok kualitas daya (Bab 10–12) sebelum masuk ke blok transformator (Bab 13–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan puluhan halaman grafik mentah tanpa ringkasan apakah kondisi pabrik aman, waspada, atau kritis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Rugi Transformator dan Pemodelan Efisiensi Beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen rugi tetap dan rugi variabel transformator distribusi pabrik mengacu IEC 60076-1 serta IEEE C57.12.00/C57.12.90 [S5], beserta perhitungan efisiensi pada beban aktual.</p>

  <details>
  <summary><h3>A. Komponen rugi tanpa beban (P0) dan rugi beban (Pk)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan rugi inti magnetik yang mengalir 24 jam penuh dari rugi tembaga yang berubah terhadap kuadrat beban [S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca lembar uji transformator dan memisahkan rugi tetap (core loss) dari rugi variabel (load loss) [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tanpa beban (P_0): histeresis dan arus eddy di inti baja silikon/amorf; hadir selama trafo bertegangan [S5].</li>
    <li>Rugi beban (P_k): rugi I²R lilitan ditambah stray loss; sebanding dengan kuadrat faktor beban [S5].</li>
    <li>Pengaruh suhu referensi berbeda: 75 °C pada IEC 60076 vs 85 °C pada IEEE C57.12.00 [S5].</li>
    <li>Toleransi rugi pabrikan: +10% total rugi (IEC) vs +6% total rugi (IEEE) [S5].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_loss(LF) = P_0 + (LF)² · P_k; dengan LF = S_load / S_rated.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Salin nilai P_0 dan P_k terjamin dari laporan uji rutin pabrikan atau nameplate.</li>
    <li>Periksa suhu referensi (75 °C vs 85 °C) bila membandingkan dua trafo dari standar berbeda [S5].</li>
    <li>Gunakan profil beban 24 jam dari logger untuk menghitung energi rugi harian total.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: transformator 1000 kVA memiliki P_0 = 1.45 kW dan P_k = 10.8 kW. Pada beban rata-rata 55% (LF = 0.55), rugi total P_loss = 1.45 + (0.55²)×10.8 = 4.72 kW [S5].</li>
    <li>Latihan: hitung energi rugi tahunan (8.760 jam) jika trafo dibiarkan menyala tanpa beban sama sekali.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada neraca energi dan rugi operasional; tidak merancang dimensi inti, lilitan, atau pengujian impuls petir (IEC 60076-3).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan optimasi titik beban dan manajemen trafo pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan spesifikasi rugi beban penawaran trafo IEC (75 °C) langsung terhadap trafo IEEE (85 °C) tanpa konversi suhu [S5].</p>
  </details>

  <details>
  <summary><h3>B. Menghitung kurva efisiensi dan titik beban efisiensi maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pada persentase pembebanan berapa sebuah transformator bekerja paling efisien [S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi sesaat transformator dan faktor beban efisiensi puncak (LF_opt) [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efisiensi maksimum tercapai saat rugi beban sama dengan rugi tanpa beban (LF²·P_k = P_0).</li>
    <li>Rentang pembebanan optimal trafo distribusi umumnya 40%–70% kapasitas.</li>
    <li>Pengaruh faktor daya beban terhadap efisiensi transformator.</li>
    <li>Bentuk kurva efisiensi trafo yang cenderung datar di sekitar titik puncak lalu turun tajam di beban < 20%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>η_tr = (LF · S · PF) / (LF · S · PF + P_0 + LF² · P_k); LF_opt = √(P_0 / P_k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung LF_opt dari nilai P_0 dan P_k nameplate.</li>
    <li>Plot atau tabelkan nilai efisiensi pada LF = 0,10; 0,25; 0,50; 0,75; dan 1,00.</li>
    <li>Bandingkan posisi beban aktual pabrik terhadap titik LF_opt.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada trafo 1000 kVA di atas (P_0 = 1.45 kW, P_k = 10.8 kW), LF_opt = √(1.45/10.8) = 0.366 (36,6%). Pada LF = 0,55 dan PF = 0,90, efisiensi sesaat adalah 99.06%.</li>
    <li>Latihan: hitung ulang efisiensi trafo pada LF = 0,55 jika faktor daya memburuk menjadi PF = 0,75.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan sedikit perubahan suhu belitan terhadap nilai P_k pada analisis skrining awal [S5].</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari strategi penyeimbangan beban dan pemadaman trafo cadangan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira transformator selalu bekerja paling efisien pada beban 100% seperti sebagian mesin mekanik.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh faktor beban tahunan (loss load factor) pada energi rugi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi tahunan transformator yang bebannya berfluktuasi tanpa melakukan penjumlahan jam demi jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep Loss Load Factor (LLF) untuk mengestimasi kWh rugi tembaga tahunan secara tepat [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tembaga berbanding kuadrat arus, sehingga tidak boleh dihitung dari kuadrat beban rata-rata saja.</li>
    <li>Hubungan empiris antara Load Factor (LF) dan Loss Load Factor (LLF).</li>
    <li>Pemisahan perhitungan kWh rugi inti (konstan 8.760 jam) dari kWh rugi beban.</li>
    <li>Penggunaan data deret waktu langsung bila tersedia dari logger.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_loss_thn = P_0 · 8760 + P_k · (I_max/I_rated)² · LLF · 8760; estimasi LLF ≈ 0,3·LF + 0,7·LF².</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil profil beban per jam atau 15 menit dari panel utama trafo.</li>
    <li>Hitung langsung ∑ LF_i² · Δt_i bila data lengkap tersedia; gunakan rumus LLF hanya bila data terbatas.</li>
    <li>Totalkan energi rugi inti dan energi rugi beban untuk mendapatkan biaya rugi tahunan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika trafo 1.000 kVA berbeban puncak 80% dengan LF = 0,55, maka LLF ≈ 0,3(0,55) + 0,7(0,55²) = 0,377; energi rugi tembaga = 10,8 × 0,8² × 0,377 × 8.760 = 22.828 kWh/tahun ditambah rugi inti 12.702 kWh/tahun.</li>
    <li>Latihan: hitung persentase selisih jika rugi tembaga keliru dihitung memakai LF² saja (0,3025).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Koefisien empiris LLF 0,3/0,7 merupakan pendekatan industri umum; data pengukuran langsung selalu diprioritaskan [S5].</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk mengevaluasi penghematan penggantian trafo lama ke trafo efisiensi tinggi (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengkuadratkan rata-rata arus bulanan untuk menaksir rugi tembaga sehingga nilai rugi nyata terhitung terlalu rendah.</p>
  </details>

  <details>
  <summary><h3>D. Dampak suhu operasi, harmonik, dan tap tegangan pada rugi trafo</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi faktor lapangan yang membuat rugi aktual transformator lebih tinggi dari angka katalog [S4][S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dampak over-voltage terhadap rugi inti serta panas harmonik terhadap rugi beban [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi inti tanpa beban naik kira-kira sebanding dengan kuadrat tegangan eksitasi (P_0 ∝ V²).</li>
    <li>Suhu ruang trafo yang pengap menaikkan resistansi belitan dan menurunkan kapasitas beban aman.</li>
    <li>Arus harmonik orde tinggi memperbesar rugi eddy dan stray loss di dalam tangki [S4].</li>
    <li>Pentingnya koreksi posisi tap changer agar tegangan sekunder tepat pada nominal beban.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_0,act ≈ P_0,nom · (V_act / V_nom)²; rugi resistansi berubah ~0,4% per °C (tembaga).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur tegangan sisi sekunder pada beban ringan dan beban penuh untuk memeriksa kecenderungan over-voltage.</li>
    <li>Pantau suhu minyak atas (top-oil) dan suhu ruang gardu selama beban puncak.</li>
    <li>Pastikan ventilasi ruang trafo dan sirip radiator bersih dari debu tebal.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: apabila tegangan pasokan terlalu tinggi 5% (V_act/V_nom = 1,05), rugi inti tanpa beban melonjak sekitar 1,05² = 1,1025 (+10,3%) sepanjang 24 jam penuh [S5].</li>
    <li>Latihan: jelaskan mengapa membersihkan sirip radiator berdebu sekaligus menurunkan rugi listrik I²R transformator.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pengujian kualitas minyak (DGA) dan pemeliharaan dielektrik berada di lingkup manajemen keandalan kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan audit harmonik Bab 12 dengan operasi trafo ekonomis pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tap transformator pada posisi terlalu tinggi di akhir pekan sehingga rugi inti naik terus-menerus.</p>
  </details>

  <details>
  <summary><h3>E. Audit operasi transformator paralel versus beban tunggal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi menjalankan dua transformator secara paralel berbeban ringan terhadap satu transformator terfokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik beban ambang kapan mematikan satu transformator paralel mulai menghemat energi [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjalankan dua trafo identik pada beban masing-masing 25% menggandakan rugi tetap P_0.</li>
    <li>Satu trafo pada beban 50% hanya menanggung 1×P_0 namun rugi bebannya berlipat dua (2×(0,5²·P_k) vs 0,5²·P_k).</li>
    <li>Syarat teknis sebelum mempertimbangkan pengoperasian satu trafo: kecukupan keandalan N-1 dan arus start.</li>
    <li>Titik potong rugi total sebagai panduan penjadwalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang ekonomis 1 trafo vs 2 trafo paralel identik: LF_total = √(2 · P_0 / P_k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan total rugi P_loss(2 trafo) = 2P_0 + 2·(LF/2)²·P_k terhadap P_loss(1 trafo) = P_0 + LF²·P_k.</li>
    <li>Hitung nilai ambang LF_total = √(2·P_0 / P_k).</li>
    <li>Pertimbangkan konsekuensi risiko padam dan prosedur peralihan beban sebelum mematikan trafo kedua.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: untuk dua trafo 1.000 kVA identik (P_0 = 1,45 kW, P_k = 10,8 kW), titik potong rugi terjadi pada beban total 1 unit = √(2 × 1,45 / 10,8) = 0,518 (518 kVA); di bawah 518 kVA, 1 trafo lebih hemat rugi.</li>
    <li>Latihan: hitung selisih rugi daya dalam kW saat beban total 350 kVA dipikul 2 trafo paralel versus 1 trafo tunggal.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Analisis proteksi sinkronisasi, kelompok vektor, dan koordinasi arus hubung singkat paralel merupakan wewenang bidang 04 KELISTRIKAN [S5].</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada perencanaan jadwal trafo akhir pekan di Bab 14 dan pengurangan base load.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan dua transformator cadangan tetap bertegangan (energized) di akhir pekan saat beban pabrik hampir nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Strategi Pengurangan Rugi dan Modernisasi Transformator</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas langkah praktis menekan rugi transformator eksisting, evaluasi ekonomis penggantian ke trafo inti amorf/rendah rugi, dan penyeimbangan beban antar-unit [S5].</p>

  <details>
  <summary><h3>A. Evaluasi penggantian trafo tua menuju inti efisiensi tinggi/amorf</h3></summary>
  <p><strong>Catatan:</strong> Menilai penghematan rugi tanpa beban saat mengganti trafo lama berinti baja konvensional ke desain rugi rendah atau amorf [S5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan kWh tahunan dan kelayakan biaya evaluasi rugi terkapitalisasi (TOC) [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensi penurunan rugi tanpa beban (P_0) hingga 60%–75% menggunakan inti amorf dibanding CRGO lama [S5].</li>
    <li>Konsep Total Owning Cost (TOC) yang menjumlahkan harga beli ditambah nilai sekarang rugi energi seumur hidup.</li>
    <li>Pengaruh besarnya jam operasi bertegangan (8.760 jam/tahun).</li>
    <li>Kapan penggantian trafo masuk quick wins vs proyek modal jangka panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TOC = C_beli + A · P_0 + B · P_k (A dan B = faktor kapitalisasi rugi per W selama umur aset).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan nilai P_0 dan P_k trafo eksisting terhadap kandidat baru pada suhu referensi yang sama.</li>
    <li>Hitung selisih rugi tahunan ΔE_loss = (ΔP_0 + ΔP_k · LF_avg_eq²) × 8.760.</li>
    <li>Hitung SPP proaktif (jarang < 2 tahun) vs selisih biaya saat penggantian unit rusak/ekspansi (sering sangat layak).</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: mengganti trafo 1.000 kVA tua (P_0 = 2,6 kW) ke trafo inti amorf (P_0 = 0,65 kW) menghemat (2,6 − 0,65) × 8.760 = 17.082 kWh/tahun hanya dari penurunan rugi inti saja [S5].</li>
    <li>Latihan: hitung apakah penggantian trafo baru bernilai tambah jika selisih harga beli Rp65 juta dan penghematan energi total Rp30 juta/tahun.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan tingkat isolasi BIL/Um dan uji dielektrik pabrik mengacu standar penuh IEC 60076 / IEEE C57.12 [S5].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan jangka panjang di luar daftar quick wins cepat Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli transformator baru saat ekspansi hanya dari harga termurah tanpa memperhitungkan biaya rugi 8.760 jam/tahun selama 25 tahun.</p>
  </details>

  <details>
  <summary><h3>B. Penjadwalan pemadaman transformator tak terpakai (de-energizing)</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi pemborosan rugi inti pada area gedung, gudang, atau lini produksi yang berhenti lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur penghematan energi dari prosedur de-energizing terkontrol pada libur panjang [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi inti P_0 tetap berjalan 24 jam selama sakelar sisi primer masih menutup.</li>
    <li>Identifikasi beban kecil (seperti lampu darurat atau server) yang perlu dipindah agar trafo bisa mati.</li>
    <li>Pertimbangan kelembapan udara dan pemanas ruang (space heater) pada trafo saat dimatikan lama.</li>
    <li>Pengecekan keamanan dan koordinasi utilitas sebelum operasi switching.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_save_idle = P_0 × t_libur_jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Petakan transformator yang melayani lini produksi non-24/7 atau gudang musiman.</li>
    <li>Hitung penghematan kWh selama libur akhir pekan/nasional.</li>
    <li>Pastikan prosedur pengecekan tahanan isolasi tersedia bila trafo dimatikan lebih dari beberapa minggu.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: mematikan dua transformator 1.250 kVA yang menganggur (P_0 = 2,0 kW per unit) selama 1.500 jam libur akhir pekan/tahun menghemat 2 × 2,0 × 1.500 = 6.000 kWh/tahun tanpa biaya investasi.</li>
    <li>Latihan: sebutkan 3 risiko yang harus dicek sebelum mematikan trafo minyak selama 10 hari libur.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Switching tegangan menengah wajib dilakukan oleh operator berwenang sesuai SOP keselamatan kelistrikan bidang 04 [S5].</p>
  <h4>Keterkaitan</h4>
  <p>Menyumbang kategori quick wins tanpa biaya (zero-cost) pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan seluruh beban sekunder namun membiarkan pemutus primer tetap aktif sepanjang libur panjang.</p>
  </details>

  <details>
  <summary><h3>C. Penyeimbangan beban antar-fasa dan antar-transformator</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rugi kuadrat arus I²R pada belitan trafo melalui distribusi ulang beban satu fasa dan multi-feeder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dampak ketidakseimbangan arus fasa terhadap rugi panas transformator [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara ketidakseimbangan fasa dan naiknya rugi total (P_loss ∝ I_A² + I_B² + I_C²).</li>
    <li>Pemetaan ulang beban penerangan, AC, dan mesin satu fasa di sub-panel.</li>
    <li>Penyeimbangan beban antara dua trafo distribusi agar keduanya mendekati titik efisiensi optimal.</li>
    <li>Pengurangan risiko panas lokal pada satu fasa trafo.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelebihan rugi akibat ketidakseimbangan: (I_A²+I_B²+I_C²) / [3·I_avg²] − 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat rata-rata arus ketiga fasa pada bus sekunder setiap transformator.</li>
    <li>Identifikasi perbedaan > 10% antar-fasa sebagai peluang penyeimbangan ulang.</li>
    <li>Rencanakan pemindahan sirkuit satu fasa secara terkoordinasi pada jadwal pemeliharaan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: bila arus fasa terukur 400 A, 450 A, dan 650 A (rata-rata 500 A), rasio rugi I²R adalah (400²+450²+650²)/(3×500²) = 1,047 (+4,7% rugi lebih tinggi dari kondisi seimbang sempurna).</li>
    <li>Latihan: hitung persentase penghematan rugi jika arus fasa diseimbangkan menjadi 490 A, 500 A, dan 510 A.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pekerjaan pemindahan terminasi kabel dilakukan oleh teknisi listrik bersertifikat dengan LOTO [S5].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengendalian kualitas daya Bab 12 subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan satu fasa transformator hampir penuh (overload) sementara dua fasa lainnya baru terisi 60%.</p>
  </details>

  <details>
  <summary><h3>D. Perbaikan sistem pendinginan dan suhu ruang gardu transformator</h3></summary>
  <p><strong>Catatan:</strong> Memastikan suhu operasi transformator rendah agar rugi resistansi belitan dan penuaan isolasi terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kecukupan ventilasi alami maupun paksa di ruang transformator pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kenaikan suhu belitan menaikkan resistansi tembaga ~0,4% per °C.</li>
    <li>Dampak penumpukan debu di sirip pendingin dan filter udara ruang gardu.</li>
    <li>Pemanfaatan exhaust fan ruang gardu berbasis termostat (hanya menyala saat suhu tinggi).</li>
    <li>Manfaat sampingan: perpanjangan umur isolasi kertas-minyak transformator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_T2 = R_T1 · [234,5 + T_2] / [234,5 + T_1] (untuk konduktor tembaga).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa suhu ruang trafo dan suhu tangki minyak atas dibandingkan batas desain ambien (40 °C maks) [S5].</li>
    <li>Bersihkan sirip radiator dan saringan udara ruang gardu secara berkala.</li>
    <li>Evaluasi tambahan rugi listrik kipas pendingin ruangan agar tidak melebihi penghematan penurunan rugi trafo.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menurunkan suhu operasi belitan tembaga rata-rata sebesar 15 °C (misal dari 85 °C ke 70 °C) menurunkan resistansi dan rugi beban sebesar 15 / (234,5 + 85) = 4,7%.</li>
    <li>Latihan: sebutkan dua tanda visual di ruang trafo bahwa sirkulasi udara pendingin tersumbat.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain HVAC kompleks ruang gardu bawah tanah atau uji pemadam kebakaran.</p>
  <h4>Keterkaitan</h4>
  <p>Quick win pemeliharaan berbiaya rendah yang mendukung Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kipas ruang trafo menyala 24 jam penuh di malam dingin padahal suhu ambien sudah rendah.</p>
  </details>

  <details>
  <summary><h3>E. Penghapusan bottleneck beban akibat rugi faktor daya dan harmonik</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan temuan Bab 10–13 agar transformator bekerja dingin, efisien, dan berumur panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi ruang kapasitas dan penurunan rugi gabungan pasca-koreksi PF dan peredaman harmonik [S5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi koreksi PF (menurunkan arus fundamental reaktif) dan mitigasi harmonik (menurunkan arus distorsi).</li>
    <li>Pengurangan suhu operasi belitan yang menurunkan resistansi sekaligus rugi beban.</li>
    <li>Pencegahan investasi prematur pembelian transformator baru.</li>
    <li>Ringkasan metrik pemantauan kesehatan transformator pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_loss_new ≈ P_0 + (S_new / S_rated)² · P_k · (1 + koreksi_suhu/harmonik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur arus, kVA, PF, dan THD_I di sisi sekunder transformator sebelum proyek.</li>
    <li>Simulasikan beban kVA baru pasca-koreksi PF menuju 0,95 dan pengurangan harmonik.</li>
    <li>Catat penurunan suhu tangki dan konsumsi energi pasca-implementasi sebagai bukti M&V.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada trafo 1.000 kVA berbeban aktif 700 kW, menaikkan PF dari 0,76 ke 0,95 menurunkan beban semu dari 921 kVA ke 737 kVA dan memangkas rugi beban sekitar 36%.</li>
    <li>Latihan: rangkum urutan 3 langkah biaya-terendah untuk menurunkan suhu operasi trafo yang hampir overload.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang proteksi Buchholz maupun relay diferensial transformator (ranah bidang 04 KELISTRIKAN) [S5].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok transformator (Bab 13–14) sebelum beralih ke audit pencahayaan (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti transformator berkapasitas lebih besar tanpa terlebih dahulu memperbaiki faktor daya dan harmonik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Audit Pencahayaan Industri dan Retrofit LED</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik survei iluminansi mengacu EN 12464-1:2021 [S6] serta evaluasi penghematan daya melalui metrik LPD ASHRAE 90.1-2022 [S7], retrofit LED, dan kontrol pencahayaan otomatis.</p>

  <details>
  <summary><h3>A. Pengukuran iluminansi (lux), keseragaman, dan EN 12464-1:2021</h3></summary>
  <p><strong>Catatan:</strong> Melaksanakan survei tingkat cahaya di area kerja pabrik agar efisiensi tidak mengorbankan keselamatan maupun ergonomi visual [S6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur iluminansi rata-rata, keseragaman, dan membandingkannya terhadap acuan EN 12464-1:2021 [S6].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep iluminansi terjaga (maintained illuminance, Ē_m) dan faktor pemeliharaan (f_m) [S6].</li>
    <li>Acuan contoh EN 12464-1:2021: koridor/sirkulasi 100 lx, penyimpanan 100–200 lx, area kantor/baca 500 lx, gambar teknik 750 lx [S6].</li>
    <li>Kriteria keseragaman (U_0), glare rating (UGR), dan rendering warna (Ra) [S6].</li>
    <li>Pemisahan area tugas (task area), sekitar langsung (immediate surrounding), dan latar belakang [S6].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ē_initial = Ē_m / f_m; U_0 = E_min / Ē_avg.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lakukan pengukuran dengan lux meter terkalibrasi pada tinggi bidang kerja (0,75–0,85 m atau lantai untuk koridor).</li>
    <li>Gunakan pola kisi titik ukur teratur dan hindari bayangan tubuh pengukur.</li>
    <li>Catat area yang terlalu terang (over-lit) sekaligus area yang kurang terang (under-lit) untuk relokasi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: area kerja dengan syarat Ē_m = 300 lx dan faktor pemeliharaan f_m = 0,80 memerlukan iluminansi awal saat instalasi baru minimal 300 / 0,80 = 375 lx [S6].</li>
    <li>Latihan: buat denah kisi 6 titik ukur sederhana untuk menilai keseragaman sebuah lorong gudang.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada audit energi pencahayaan industri; desain artistik atau sirkadian penuh kantor tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pengurangan lampu secara sembarangan yang dapat menurunkan standar K3 visual.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan sebagian lampu di area perakitan presisi sehingga lux turun di bawah batas keselamatan kerja hanya demi mengejar hemat kWh.</p>
  </details>

  <details>
  <summary><h3>B. Kerapatan daya pencahayaan (LPD) dan evaluasi inventaris luminer</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efisiensi pencahayaan per meter persegi mengacu pendekatan ASHRAE 90.1-2022 [S7].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung LPD ruang produksi dan gudang serta membandingkannya terhadap tolok ukur efisiensi [S7].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pentingnya menggunakan daya sistem total (lampu + rugi ballast/driver), bukan watt tabung lampu saja.</li>
    <li>Perbandingan efikasi luminer (lumen/watt): merkuri/halida logam vs TL-T8 vs LED industri modern.</li>
    <li>Konsep Lighting Power Density (LPD = W/m²) untuk benchmarking antar-ruang [S7].</li>
    <li>Catatan tren penurunan ambang LPD pada pembaruan standar ASHRAE 90.1-2022 [S7].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LPD = ∑ (n_i · P_sistem,i) / A_lantai (W/m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung seluruh titik luminer per zona fungsi (produksi, gudang, kantor, jalan luar).</li>
    <li>Masukkan daya aktual ballast magnetik/elektronik (umumnya +10%–20% di atas watt lampu).</li>
    <li>Bagi total daya terpasang dengan luas lantai zona untuk memperoleh LPD.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: bengkel seluas 1200 m² memakai 80 unit high-bay metal halide (440 W termasuk ballast) sehingga LPD_lama = 29.33 W/m². Retrofit ke 80 LED 150 W menurunkan LPD menjadi 10.00 W/m².</li>
    <li>Latihan: hitung persentase penurunan daya total bila lampu TL 2×36 W (total sistem 88 W) diganti LED 2×16 W (32 W).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Kode bangunan nasional wajib diperiksa sesuai yurisdiksi lokasi pabrik (misalnya acuan SNI pencahayaan lokal).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data dasar perhitungan penghematan energi LED pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung daya metal halide 400 W hanya sebesar 400 W tanpa menambahkan rugi ballast magnetik ~40–50 W.</p>
  </details>

  <details>
  <summary><h3>C. Studi kelayakan retrofit LED high-bay dan pencahayaan area</h3></summary>
  <p><strong>Catatan:</strong> Menyusun analisis penghematan energi dan payback proyek penggantian lampu konvensional ke LED industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan kWh/tahun, pengurangan beban pendinginan AC, dan SPP retrofit LED [S6][S7].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan spesifikasi LED: efikasi ≥ 130 lm/W, faktor daya ≥ 0,90, THD rendah, dan IP rating sesuai lingkungan.</li>
    <li>Manfaat ganda di area ber-AC: turunnya panas lampu ikut menurunkan beban pendinginan ruangan.</li>
    <li>Pengurangan biaya pemeliharaan akibat umur pakai LED yang jauh lebih panjang.</li>
    <li>Kesesuaian sudut pancaran cahaya (beam angle) agar lux tepat di bidang kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_light = ∑ [n · (P_lama − P_baru) / 1000] × t_nyala; ΔE_AC ≈ ΔE_light / COP_AC (bila ber-AC).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung selisih daya terpasang per zona dan kalikan jam nyala tahunan aktual.</li>
    <li>Tambahkan koreksi beban AC khusus untuk zona kantor atau ruang bersih berpendingin.</li>
    <li>Bandingkan biaya pembelian dan instalasi total terhadap penghematan energi tahunan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada bengkel 1200 m² (4.000 jam/tahun), mengganti 80 unit 440 W ke 80 LED 150 W menghemat 92,800 kWh/tahun.</li>
    <li>Latihan: jika biaya retrofit terpasang Rp1,8 juta/titik dan nilai energi internal Rp1.400/kWh, hitung SPP proyek tersebut.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit desain instalasi penerangan darurat atau uji fotometri laboratorium LM-79/LM-80 [S6][S7].</p>
  <h4>Keterkaitan</h4>
  <p>Salah satu proyek quick wins paling umum dan cepat dalam portofolio Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli lampu LED murah ber-PF rendah (< 0,6) dan THD tinggi yang justru membebani arus netral panel penerangan.</p>
  </details>

  <details>
  <summary><h3>D. Kontrol pencahayaan: sensor gerak, timer, dan daylight harvesting</h3></summary>
  <p><strong>Catatan:</strong> Menambah penghematan 20%–50% di atas retrofit LED melalui pemadaman dan peredupan otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jenis kontrol otomatis yang sesuai untuk gudang, lorong, area terbuka, dan ruang kerja [S6][S7].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor gerak/okupansi (PIR atau microwave) untuk lorong rak gudang jarang dilalui.</li>
    <li>Pengatur waktu (timer/astro) untuk lampu luar ruangan dan area shift terjadwal.</li>
    <li>Daylight harvesting (photosensor + driver dimmable) di bawah skylight atap pabrik.</li>
    <li>Zonasi sakelar agar hanya bagian area yang dipakai yang dinyalakan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_ctrl = E_LED_base × fraksi_jam_reduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lakukan pengamatan singkat berapa persen waktu gudang/lorong benar-benar kosong saat lampu tetap menyala.</li>
    <li>Pilih tipe sensor sesuai tinggi plafon dan pola halangan rak.</li>
    <li>Pastikan pengaturan waktu tunda (time delay) aman bagi pekerja agar area tidak mendadak gelap.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: memasang sensor okupansi di lorong gudang berdaya total 6 kW yang kosong 60% waktu dalam 4.000 jam/tahun menghemat 6 × 4.000 × 0,60 = 14.400 kWh/tahun.</li>
    <li>Latihan: bandingkan keunggulan kontrol astro-timer versus photosensor untuk lampu jalan halaman pabrik.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol otomasi bangunan gedung seperti KNX atau DALI secara pemrograman detail [S6][S7].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi retrofit LED (subbab C) untuk menekan konsumsi jam non-produktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang satu sakelar induk untuk seluruh lantai gudang sehingga menyalakan satu lorong memaksa 100 lampu lain ikut menyala.</p>
  </details>

  <details>
  <summary><h3>E. Pemeliharaan dan verifikasi kualitas visual pasca-retrofit</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kinerja pencahayaan bertahan sesuai spesifikasi keamanan dan efisiensi setelah pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol pembersihan luminer dan uji ulang lux agar penghematan serta kenyamanan terjaga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan keluaran cahaya akibat penumpukan debu pabrik di lensa luminer.</li>
    <li>Pemeriksaan keluhan silau (glare) atau kedip (flicker) di sekitar mesin berputar (efek stroboskopik) [S6].</li>
    <li>Pengukuran ulang daya panel penerangan untuk memverifikasi klaim audit.</li>
    <li>Pencatatan jadwal penggantian driver LED secara terpusat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kesesuaian pasca-retrofit: Ē_ukur ≥ Ē_m standar dan ΔP_panel sesuai estimasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur ulang lux di titik kisi yang sama dengan survei awal Bab 15 subbab A.</li>
    <li>Tanyakan umpan balik operator mengenai kenyamanan visual dan ada-tidaknya efek kedip dekat mesin.</li>
    <li>Tetapkan jadwal pembersihan berkala agar faktor pemeliharaan f_m tidak jatuh drastis.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: akumulasi debu di pabrik semen/tekstil dapat menurunkan iluminansi hingga 20%–30% dalam setahun; pembersihan rutin mencegah kebutuhan menambah titik lampu baru.</li>
    <li>Latihan: identifikasi risiko efek stroboskopik jika lampu LED ber-flicker dipasang di atas mesin bubut atau gergaji.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Audit pencahayaan berfokus pada energi dan keselamatan visual dasar, bukan sertifikasi K3 higiene industri resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok pencahayaan sebelum masuk ke manajemen demand dan beban puncak (Bab 16–17).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa potensi flicker pada LED di ruang permesinan berputar sehingga menimbulkan risiko keselamatan kerja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pengukuran Demand, Profil Puncak, dan Analisis Kurva Beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metodologi perekaman daya permintaan (demand) interval 15 menit, dekomposisi kurva beban harian, dan identifikasi penyebab lonjakan puncak (peak demand) di fasilitas industri [S3].</p>

  <details>
  <summary><h3>A. Konsep interval integrasi demand (15 menit) versus daya sesaat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lonjakan arus sesaat saat start motor dari daya rata-rata integrasi yang membentuk tagihan demand [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung demand 15 menit dari data daya beresolusi tinggi dan mengidentifikasi jendela puncak sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi block interval demand vs sliding/rolling window demand.</li>
    <li>Mengapa lonjakan start motor 5 detik hampir tidak memengaruhi nilai demand 15 menit.</li>
    <li>Perbandingan demand daya aktif (kW) dan demand daya semu (kVA).</li>
    <li>Hubungan antara faktor daya rendah dan melonjaknya puncak kVA.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D_15m = (1 / 0,25) × ∫ P(t) dt (kW) = E_15m (kWh) × 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil data logging daya utama dengan resolusi 1 menit atau 15 menit.</li>
    <li>Kelompokkan menjadi rata-rata blok 15 menit dan urutkan 10 jendela puncak tertinggi dalam sebulan.</li>
    <li>Cocokkan stempel waktu puncak tertinggi dengan catatan log aktivitas produksi pabrik.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika energi yang tercatat selama satu interval 15 menit adalah 162,5 kWh, maka nilai demand interval tersebut adalah 162,5 × 4 = 650 kW.</li>
    <li>Latihan: bandingkan dampak energi 15 menit dari satu motor 100 kW yang start 10 detik (arus 6×) versus 1 oven listrik 50 kW yang menyala terus 15 menit.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fisika pengukuran dan analisis profil beban internal; tidak membahas struktur tarif maupun negosiasi kontrak daya utilitas [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi strategi peak shaving dan manajemen beban pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menahan puncak demand dengan memasang soft starter pada motor 10 detik sambil membiarkan mesin pemanas besar menyala serentak.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi Load Duration Curve (LDC) pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kurva durasi beban untuk melihat seberapa jarang puncak tertinggi benar-benar terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat dan menafsirkan Load Duration Curve guna mengukur potensi pemangkasan beban puncak [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan pembuatan LDC: mengurutkan data daya 15 menit dari tertinggi hingga terendah.</li>
    <li>Bagian puncak lancip (spiky peak) yang hanya terjadi beberapa jam per bulan sangat ideal untuk dikendalikan.</li>
    <li>Area di bawah kurva sama dengan total konsumsi energi kWh periode tersebut.</li>
    <li>Beda karakteristik LDC pabrik 1 shift vs pabrik 3 shift kontinu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_target_shave = P_max − P_cap; durasi kejadian = jumlah interval dengan P_i > P_cap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil seluruh data demand 15 menit selama minimal 30 hari.</li>
    <li>Urutkan menurun dan plot terhadap persentase waktu (0%–100%).</li>
    <li>Ukur berapa jam per bulan beban melampaui ambang 90% dan 85% dari puncak tertinggi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika puncak 850 kW hanya melampaui 780 kW selama 12 interval (3 jam/bulan), memangkas puncak 70 kW hanya memerlukan penggeseran beban singkat, bukan mengurangi produksi.</li>
    <li>Latihan: hitung total energi kWh yang perlu digeser jika beban 820 kW terjadi konstan selama 2 jam di atas batas 770 kW.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan prakiraan beban cuaca jangka tahunan [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Membantu memilih antara penggeseran jadwal (load shifting) dan pemangkasan (peak shaving) pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap beban puncak selalu berlangsung berjam-jam sehingga melewatkan peluang cepat pemangkasan puncak 15–30 menit.</p>
  </details>

  <details>
  <summary><h3>C. Mengidentifikasi kontributor puncak (coincident peak contributors)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sub-metering sementara untuk menentukan mesin mana yang menyala bersamaan saat puncak terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan dekomposisi kontribusi beban individu terhadap puncak total pabrik (coincident factor) [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan puncak individu mesin (non-coincident peak) versus kontribusi saat puncak pabrik (coincident peak).</li>
    <li>Pengelompokan beban: tidak dapat digeser (kritis) versus dapat digeser/dihentikan sementara (deferrable).</li>
    <li>Peran kompresor cadangan, pemanas listrik, pompa pengisian tangki, dan chiller.</li>
    <li>Pola puncak yang berulang pada jam pergantian shift atau awal pagi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CF = P_coincident_max / ∑ P_non_coincident_max (CF ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pasang data logger serentak pada incoming utama dan 3–6 feeder beban terbesar selama 1–2 minggu.</li>
    <li>Iris profil seluruh feeder tepat pada jam terjadinya puncak tertinggi pabrik.</li>
    <li>Urutkan kontributor beban saat jendela puncak dan tandai mana yang memiliki fleksibilitas jadwal.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: empat mesin memiliki puncak sendiri-sendiri 200 kW, 180 kW, 150 kW, dan 120 kW (jumlah 650 kW), namun karena tidak serentak, puncak gabungannya hanya 520 kW (CF = 520 / 650 = 0,80).</li>
    <li>Latihan: kelompokkan 5 peralatan utilitas pabrik ke dalam kategori kritis versus dapat digeser 30 menit.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang sistem otomasi shedding berbasis PLC secara pengkodean [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Masukan langsung untuk menyusun prosedur penjadwalan ulang beban di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi satu mesin secara terpisah tanpa memeriksa apakah puncak mesin itu benar-benar bertepatan dengan jam puncak pabrik.</p>
  </details>

  <details>
  <summary><h3>D. Deteksi kebocoran energi base load jam non-produksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar daya yang tetap mengalir saat pabrik tutup malam atau akhir pekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan beban wajib (server, keamanan, lemari pendingin) dari pemborosan base load yang dapat dimatikan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio base-to-peak (daya minimum saat libur dibagi daya puncak produksi).</li>
    <li>Penyebab umum base load tinggi: AC kantor menyala malam, kompresor mengatasi kebocoran, lampu area penuh.</li>
    <li>Nilai penghematan energi besar karena jam non-produksi pabrik 1–2 shift dapat mencapai 4.000–6.000 jam/tahun.</li>
    <li>Strategi shutdown checklist terverifikasi saat akhir shift.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_idle_waste = (P_base_act − P_base_essential) × t_non_prod.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ekstrak profil daya akhir pekan/hari libur dari kurva logger.</li>
    <li>Lakukan malam hari walkthrough (energy treasure hunt) untuk mencocokkan peralatan yang menyala dengan daya meter.</li>
    <li>Hitung potensi kWh tahunan hanya dari pemadaman beban tak esensial.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pabrik 1 shift mencatat base load 120 kW saat malam/akhir pekan padahal beban wajib (keamanan, server, pendingin produk) hanya 45 kW; sisa 75 kW selama 5.500 jam/tahun memboroskan 412.500 kWh/tahun.</li>
    <li>Latihan: hitung persentase rasio base-to-peak bila P_base = 120 kW dan P_peak = 600 kW.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keamanan fisik gedung saat sistem tertentu dimatikan [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Sumber penghematan zero-cost tercepat untuk masuk ke daftar Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan base load akhir pekan karena terfokus hanya pada jam sibuk produksi siang hari.</p>
  </details>

  <details>
  <summary><h3>E. Pemantauan tren real-time dan sistem alarm demand</h3></summary>
  <p><strong>Catatan:</strong> Merancang mekanisme peringatan dini sederhana ketika rata-rata daya mulai mendekati batas target internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan ambang batas peringatan bertingkat (warning & action level) pada meter daya utama [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep proyeksi akhir interval 15 menit (rolling demand forecast).</li>
    <li>Ambang peringatan: hijau (< 85% target), kuning (85%–95%), merah (> 95%).</li>
    <li>Respon operasional jelas saat alarm kuning/merah berbunyi.</li>
    <li>Peran papan indikator visual di ruang utilitas atau kontrol produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_proj = (E_elapsed + P_now × t_remaining) / 0,25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan batas target puncak demand bulanan dari data historis dan analisis LDC.</li>
    <li>Aktifkan alarm kontak kering atau notifikasi sederhana pada meter daya yang ada.</li>
    <li>Latih operator shift dengan SOP singkat beban mana yang ditunda saat alarm berbunyi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pada menit ke-9 interval 15 menit, energi sudah terkumpul 130 kWh dan daya saat ini 700 kW (sisa 6 menit = 0,1 jam); proyeksi akhir interval = (130 + 70) / 0,25 = 800 kW.</li>
    <li>Latihan: tentukan nilai proyeksi jika operator segera mematikan beban tunda 150 kW pada menit ke-9 tersebut.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pengembangan aplikasi IoT khusus atau platform SaaS pemantauan energi [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat kontrol aktif untuk menjaga keberhasilan program Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang meter pintar namun hanya mengunduh datanya di akhir bulan setelah puncak demand terlanjur terjadi.</p>
  </details>

  <details>
  <summary><h3>F. Rekonsiliasi profil demand dengan data produksi dan cuaca</h3></summary>
  <p><strong>Catatan:</strong> Memahami variasi puncak musiman akibat suhu udara panas atau lonjakan order produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan kenaikan puncak akibat cuaca (beban pendinginan) dari kenaikan akibat ketidakefisienan alat [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Korelasi kuat antara suhu bola kering siang hari dan beban chiller/cooling tower.</li>
    <li>Normalisasi puncak beban berdasarkan output produksi per shift.</li>
    <li>Identifikasi hari-hari ekstrem (outlier) yang membentuk puncak bulanan.</li>
    <li>Pemanfaatan analisis untuk menetapkan target tahunan yang adil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R² dari regresi linear sederhana P_peak terhadap T_ambien dan volume produksi Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Plot grafik pencar (scatter plot) antara demand puncak harian dengan suhu maksimum harian.</li>
    <li>Hitung korelasi atau garis tren guna melihat sensitivitas kW per °C kenaikan suhu.</li>
    <li>Bandingkan hari dengan suhu dan produksi sama sebelum dan sesudah perbaikan efisiensi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: bila kemiringan regresi menunjukkan kenaikan +14 kW per °C di atas 28 °C, lonjakan suhu dari 30 °C ke 35 °C otomatis menambah beban pendingin sekitar 70 kW.</li>
    <li>Latihan: jelaskan mengapa puncak bulanan tetap bisa naik 5% meski efisiensi motor membaik jika suhu rata-rata bulan tersebut jauh lebih panas.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan termal bangunan penuh (EnergyPlus) berada di luar lingkup buku audit utilitas listrik [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi adil M&V pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan program efisiensi gagal ketika puncak listrik naik di musim kemarau tanpa mengecek faktor suhu udara.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Strategi Peak Shaving, Load Shifting, dan Manajemen Beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas opsi praktis meratakan profil beban puncak listrik pabrik melalui penjadwalan ulang operasional, pemangkasan beban sementara, dan pemanfaatan efisiensi peralatan [S3].</p>

  <details>
  <summary><h3>A. Penggeseran beban (load shifting) melalui penjadwalan produksi</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan operasi beban listrik besar yang fleksibel keluar dari jendela puncak pabrik tanpa memangkas output total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal ulang bergilir (staggered schedule) untuk peralatan energi besar seperti oven, mixer, atau pengisian tangki [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat utama: proses batch, pompa pengisian tandon air/bahan baku, charging forklift listrik.</li>
    <li>Perbedaan antara load shifting (kWh total sama, puncak turun) dan efisiensi energi (kWh turun).</li>
    <li>Koordinasi wajib dengan tim PPIC dan supervisor produksi agar target pengiriman aman.</li>
    <li>Menghindari puncak ganda baru di jam perpindahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔP_peak = P_max_lama − P_max_baru (dengan energi harian total relatif konstan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil daftar beban deferrable dari analisis Bab 16 subbab C.</li>
    <li>Pindahkan waktu operasi beban besar ke luar jendela puncak 2–4 jam tersibuk.</li>
    <li>Simulasikan ulang kurva beban 15 menit setelah penggeseran untuk memastikan tidak muncul puncak baru.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: memindahkan pengisian 12 baterai forklift (total 60 kW selama 4 jam) dari siang hari ke malam hari menurunkan puncak siang sebesar 60 kW dengan biaya investasi nol.</li>
    <li>Latihan: susun jadwal bergilir untuk 3 mesin crusher batch berdaya 90 kW agar tidak pernah berjalan bersamaan pada jam puncak.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan jadwal beban teknis; tidak membahas optimasi tarif waktu pakai utilitas secara finansial [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil kontributor puncak Bab 16 dan menjadi bagian penting quick wins Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser seluruh beban tunda ke jam yang sama persis di malam hari sehingga justru menciptakan puncak baru di luar dugaan.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur peak shaving manual dan semi-otomatis</h3></summary>
  <p><strong>Catatan:</strong> Mengatur penghentian singkat terencana pada beban utilitas berinersia termal atau berkapasitas penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang aturan shedding berdurasi singkat (10–30 menit) saat beban mendekati batas target [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan kapasitas penyangga (thermal mass/storage) pada ruang dingin, tangki air, dan kompresor.</li>
    <li>Penetapan prioritas pelepasan beban dari dampak produksi terendah hingga tertinggi.</li>
    <li>Batas durasi pemadaman agar kualitas produk dan kenyamanan pekerja tetap aman.</li>
    <li>Aturan pengaktifan ulang bertahap (rebound management) agar puncak tidak kembali melonjak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_max_shed = batas kapasitas penyangga / laju pemakaian rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi beban yang memiliki cadangan penyangga (misalnya tangki air dingin atau ruang beku).</li>
    <li>Tetapkan batas aman suhu/tekanan minimum sebelum beban wajib menyala kembali.</li>
    <li>Uji coba skenario shedding pada shift terkendali sambil memantau meter utama.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menunda operasi satu unit pompa transfer berdaya 45 kW selama 15 menit saat tandon masih terisi 70% menurunkan demand blok 15 menit sebesar 45 kW tanpa mengganggu produksi.</li>
    <li>Latihan: tentukan risiko jika pompa sirkulasi utama chiller dihentikan mendadak demi mengejar peak shaving.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Otomasi load shedding darurat untuk kestabilan frekuensi jaringan atau genset berada di bidang 04 KELISTRIKAN [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sistem alarm demand real-time pada Bab 16 subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan kembali semua beban shedding secara bersamaan tepat setelah interval puncak lewat sehingga memicu puncak baru di interval berikutnya.</p>
  </details>

  <details>
  <summary><h3>C. Staggered start-up dan pencegahan puncak awal shift</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan lonjakan daya kolektif ketika seluruh mesin lini pabrik dinyalakan serentak di pagi hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan penyalaan bertahap selama 15–30 menit pertama awal shift [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebiasaan umum awal shift: menghidupkan oven, kompresor, chiller, dan seluruh lini dalam 5 menit.</li>
    <li>Dampak pemanasan awal (warm-up) simultan terhadap terbentuknya puncak tertinggi hari itu.</li>
    <li>Pemberian jeda 5–15 menit antar-kelompok mesin sesuai urutan proses.</li>
    <li>Zero-cost quick win dengan dampak langsung pada profil beban.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔP_startup = P_serentak − P_bertahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Amati grafik daya 1 menit selama 60 menit pertama jam masuk kerja.</li>
    <li>Urutkan kelompok mesin berdasarkan waktu tunggu proses (mulai dari yang paling lambat panas/stabil).</li>
    <li>Sosialisasikan SOP urutan penyalaan sederhana di dekat panel utama setiap lini.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menunda start kompresor cadangan dan mesin pemanas kedua selama 20 menit setelah mesin utama stabil menurunkan puncak awal pagi sekitar 85 kW.</li>
    <li>Latihan: buat urutan start 4 tahap untuk bengkel yang memiliki HVAC, kompresor, pengering, dan 2 lini cetak.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi proteksi relay start ulang otomatis setelah padam listrik merujuk bidang 04 KELISTRIKAN [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pengendalian kedip tegangan (Bab 12 subbab E) dan SOP shift.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan disiplin operator sehingga di hari Senin pagi seluruh mesin tetap menyala serentak karena mengejar target awal.</p>
  </details>

  <details>
  <summary><h3>D. Kontribusi efisiensi motor, VFD, dan LED terhadap penurunan puncak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pengurangan daya aktif permanen juga otomatis menekan puncak kW dan kVA pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek ganda (co-benefit) antara penghematan kWh tahunan dan penurunan demand puncak [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari load shifting, efisiensi fisik (motor IE3, VFD, LED) sekaligus memotong kWh dan kW puncak.</li>
    <li>Faktor koinsidensi (coincidence factor) menentukan seberapa besar penghematan kW benar-benar mengurangi puncak utama.</li>
    <li>Retrofitting pencahayaan di area siang hari dan kipas beban kontinu memberi efek puncak konsisten.</li>
    <li>Peluang pembebasan kapasitas trafo dan panel induk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔP_peak_total = ∑ (ΔP_i × CF_i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil daftar proyek penghematan daya dari Bab 6, 8, 11, dan 15.</li>
    <li>Kalikan penghematan kW tiap proyek dengan faktor koinsidensi terhadap jam puncak pabrik (0–1).</li>
    <li>Jumlahkan untuk mengestimasi pengurangan puncak total yang realistis.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: retrofit LED memangkas 23,2 kW dengan CF = 0,90 (−20,9 kW puncak), ditambah VFD kipas yang rata-rata hemat 18 kW pada jam puncak (CF = 0,75 → −13,5 kW); penurunan puncak terpadu mencapai 34,4 kW.</li>
    <li>Latihan: hitung apakah penggantian lampu gudang yang hanya menyala malam hari ikut menurunkan puncak demand siang hari.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan manfaat penghematan finansial demand charge khusus yang bergantung kontrak eksternal [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh bab teknis sebelumnya ke dalam portofolio terintegrasi Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan 100% penghematan kW semua proyek sebagai penurunan puncak tanpa memperhatikan waktu beroperasinya.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi batas teknis dan risiko manajemen beban puncak</h3></summary>
  <p><strong>Catatan:</strong> Menimbang sisi penghematan puncak terhadap kemungkinan gangguan mutu produk, keausan alat, atau lembur pekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji kelayakan operasional sebelum mengesahkan kebijakan load shifting atau shedding [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tersembunyi: jam kerja lembur malam untuk mengejar proses yang digeser.</li>
    <li>Risiko kelelahan siklus start-stop motor dan kontaktor jika shedding terlalu sering.</li>
    <li>Potensi penurunan kualitas produk akibat jeda termal yang terlalu panjang.</li>
    <li>Kesimpulan praktis: pilih langkah paling sederhana dan tidak mengganggu ritme produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Manfaat bersih = nilai pengurangan puncak + kWh − biaya lembur/risiko gangguan terukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Diskusikan setiap skenario shedding/shifting dengan bagian produksi, QA, dan pemeliharaan.</li>
    <li>Batasi frekuensi start ulang motor besar sesuai rekomendasi pabrikan (maks start per jam).</li>
    <li>Pantau tren puncak selama 3 bulan berturut-turut untuk memvalidasi stabilitas operasi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menggeser satu mesin 50 kW ke luar jam puncak menghemat demand, namun jika memaksa tambahan 2 jam lembur operator setiap hari, biaya operasional baru dapat mengalahkan penghematan energi.</li>
    <li>Latihan: identifikasi 3 kriteria 'lampu merah' yang harus membatalkan sebuah rencana load shifting.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema kontrak demand response utilitas eksternal maupun sistem penyimpanan baterai (BESS) skala besar [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi saring kelayakan terakhir sebelum menyusun paket quick wins pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memerintahkan penghentian paksa peralatan kritis tanpa melibatkan bagian produksi sehingga memicu cacat batch bernilai besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Efisiensi Distribusi Internal dan Rugi Kabel Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup aspek teknis utilitas listrik dengan memeriksa rugi daya pada penghantar feeder utama, kabel motor panjang, dan keseimbangan panel distribusi internal.</p>

  <details>
  <summary><h3>A. Perhitungan rugi resistif (I²R) dan jatuh tegangan pada kabel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan energi sepanjang penghantar tembaga/aluminium dari trafo ke panel motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rugi daya kabel tiga fasa dan persentase jatuh tegangan untuk mendeteksi kabel terlalu kecil [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi konduktor berbanding lurus resistansi, panjang kabel, dan kuadrat arus.</li>
    <li>Kenaikan resistansi akibat suhu kerja kabel yang tinggi.</li>
    <li>Dampak faktor daya rendah dan harmonik terhadap arus yang lewat di kabel.</li>
    <li>Batas jatuh tegangan praktis pada feeder dan cabang motor (lazim ≤ 3%–5%).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_loss_3ph = 3 · I² · R_line (W); ΔV_3ph = √3 · I · L · (r·cos φ + x·sin φ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi feeder terpanjang dan berarus paling besar di pabrik.</li>
    <li>Ambil nilai resistansi konduktor (Ω/km) dari tabel katalog kabel sesuai luas penampang.</li>
    <li>Hitung daya rugi kW dan kWh tahunan untuk menentukan apakah penambahan kabel paralel layak.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: kabel tembaga 3×120 mm² (R ≈ 0,18 Ω/km pada suhu kerja) sepanjang 150 m yang membawa 220 A selama 6.000 jam/tahun memiliki rugi 3 × 220² × (0,18×0,15) = 3,92 kW atau 23.522 kWh/tahun.</li>
    <li>Latihan: hitung ulang rugi tersebut jika luas penampang digandakan (kabel paralel kedua dipasang).</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan arus hubung singkat termal kabel dan penentuan ukuran proteksi MCB/MCCB mengacu bidang 04 KELISTRIKAN [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi neraca wire-to-shaft Bab 9 subbab E dan manfaat koreksi PF Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kabel pengumpan panjang yang hangat disentuh padahal setiap tahun membuang puluhan ribu kWh menjadi panas.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan rugi kabel melalui perbaikan ukuran penghantar</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan penggantian atau penambahan kabel paralel menjadi investasi efisiensi yang layak (economical cable sizing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan biaya pengadaan kabel baru terhadap penurunan rugi kWh tahunan selama umur instalasi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar ukuran kabel minimum berdasarkan arus aman (ampacity) sering bukan ukuran paling ekonomis.</li>
    <li>Kriteria kabel satu hingga dua ukuran lebih besar untuk feeder berarus besar dan operasi 24 jam.</li>
    <li>Evaluasi pemasangan kabel paralel tambahan dibandingkan pembongkaran kabel lama.</li>
    <li>Waktu balik modal yang umumnya 2–5 tahun (lebih cepat saat ekspansi baru).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPP_kabel = C_upgrade_kabel / [(P_loss_lama − P_loss_baru) × t_op × c_e].</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung selisih rugi daya antara ukuran standar dan ukuran satu/dua tingkat di atasnya.</li>
    <li>Gunakan jam operasi penuh dan biaya energi internal untuk menghitung penghematan tahunan.</li>
    <li>Prioritaskan perbesaran ukuran kabel pada proyek pemasangan mesin baru di mana biaya bongkar nol.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: menambah satu set kabel paralel pada feeder di subbab A memangkas rugi dari 23.522 kWh menjadi 11.761 kWh/tahun (hemat 11.761 kWh/tahun ≈ Rp16,47 juta/tahun).</li>
    <li>Latihan: jelaskan mengapa upgrading kabel lebih layak saat instalasi baru dibandingkan retrofit membongkar tray kabel lama.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Standar pemasangan tray, radius tekuk, dan faktor koreksi kelompok kabel mengikuti PUIL/IEC 60364 (bidang 04) [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Memberi alternatif teknis untuk proyek efisiensi jangka menengah di luar quick wins 6–24 bulan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih penampang kabel terkecil yang hanya lolos batas KHA sehingga pabrik menanggung rugi panas tinggi selama 20 tahun.</p>
  </details>

  <details>
  <summary><h3>C. Dampak perbaikan sambungan dan busbar panas terhadap rugi energi</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penghematan energi dan peningkatan keselamatan dari pengencangan ulang koneksi listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah temuan titik panas termografi menjadi estimasi prioritas perbaikan koneksi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Oksidasi, getaran mesin, dan siklus panas-dingin memicu kenaikan resistansi kontak.</li>
    <li>Rugi titik kontak memicu lingkaran setan: semakin panas, semakin teroksidasi, semakin besar resistansi.</li>
    <li>Pengencangan torsi sesuai spesifikasi pabrikan dan pembersihan permukaan kontak.</li>
    <li>Keterkaitan langsung dengan pencegahan kebakaran panel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_kontak = I² · R_kontak; dapat dipantau dari ΔT terhadap kondisi normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Gunakan daftar titik panas dari inspeksi termografi Bab 2 subbab D.</li>
    <li>Urutkan prioritas berdasarkan ΔT tertinggi dan arus operasi terbesar.</li>
    <li>Lakukan pembersihan serta pengencangan ulang dengan kunci torsi terkalibrasi saat jadwal shutdown.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: satu sambungan busbar 400 A yang mengalami degradasi hingga resistansi kontak 2 mΩ membuang panas 400² × 0,002 = 320 W terus-menerus (≈ 2.800 kWh/tahun) sekaligus rawan meleleh.</li>
    <li>Latihan: identifikasi penyebab umum naiknya resistansi kontak pada sambungan aluminium-ke-tembaga.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengelasan busbar atau pelapisan perak industri [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tindakan quick wins biaya sangat rendah pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda perbaikan sambungan panel yang bersuhu > 75 °C sampai terjadi trip atau kebakaran.</p>
  </details>

  <details>
  <summary><h3>D. Audit sistem pengumpan panjang motor pompa dan sumur dalam</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus khusus rugi besar dan jatuh tegangan pada motor yang jauh dari gardu induk pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi trade-off antara menaikkan penampang kabel, memperbaiki PF lokal, atau tegangan transmisi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh panjang lintasan > 100 m terhadap tegangan terminal motor saat start dan beban penuh.</li>
    <li>Penurunan tegangan memaksa arus naik untuk mempertahankan torsi sehingga rugi makin besar.</li>
    <li>Manfaat ganda kompensasi kapasitor lokal di dekat motor jauh.</li>
    <li>Perbandingan biaya kabel LV besar terhadap saluran tegangan menengah (jika sangat jauh).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV% = (V_source − V_motor) / V_nom × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur tegangan secara simultan di panel sumber dan langsung di terminal motor saat beban penuh.</li>
    <li>Hitung jatuh tegangan persentase dan bandingkan terhadap batas aman operasi motor (umumnya ≤ 5%).</li>
    <li>Evaluasi solusi termurah: kapasitor lokal, re-balancing, atau kabel paralel.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: motor 30 kW berjarak 250 m dari trafo mengalami jatuh tegangan 6,2%; penurunan tegangan ini menaikkan arus dan menurunkan torsi start secara nyata.</li>
    <li>Latihan: jelaskan bagaimana kapasitor lokal di dekat motor ikut mengurangi jatuh tegangan kabel panjang tersebut.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Perancangan gardu sisipan tegangan menengah baru berada di bidang 04 KELISTRIKAN [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep kabel Bab 18 dengan kompensasi lokal Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur tegangan di panel MDP lalu mengira tegangan di terminal motor 200 m di ujung pabrik juga normal.</p>
  </details>

  <details>
  <summary><h3>E. Rekonsiliasi neraca rugi sistem kelistrikan internal pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun neraca kWh lengkap dari sisi primer transformator sampai beban proses terakhir untuk mendeteksi anomali [S3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat diagram aliran rugi listrik pabrik (Sankey sederhana) guna memvalidasi kelengkapan audit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjumlahkan konsumsi motor, pencahayaan, beban lain, rugi trafo, dan rugi kabel.</li>
    <li>Membandingkan total estimasi audit terhadap angka meter utama rekening listrik.</li>
    <li>Selisih tak terjelaskan (unaccounted losses) > 5% menjadi sinyal beban tersembunyi.</li>
    <li>Penggunaan neraca ini untuk komunikasi transparan ke manajemen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_meter = E_motor + E_light + E_other + E_loss_trafo + E_loss_kabel + E_unaccounted.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kumpulkan seluruh hasil estimasi tahunan dari Bab 4 hingga Bab 18.</li>
    <li>Susun tabel neraca persentase terhadap E_meter tahunan.</li>
    <li>Investigasi kembali area yang menyumbang selisih jika E_unaccounted terlalu besar.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika E_meter = 4.200.000 kWh, estimasi motor 2.730.000, lampu 420.000, lain-lain 780.000, rugi trafo 115.000, dan rugi kabel 65.000, maka sisa tak terjelaskan adalah 90.000 kWh (2,1%) — dapat diterima [S3].</li>
    <li>Latihan: sebutkan 3 kemungkinan penyebab jika selisih neraca mencapai 12%.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan neraca energi multi-utilitas (uap, gas, udara) di Buku 47.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan penutupan teknis sebelum menyusun portofolio quick wins di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan laporan penghematan audit tanpa merekonsiliasi apakah total proyek yang diusulkan masih masuk akal terhadap total rekening listrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Portofolio Quick Wins 6–24 Bulan dan Prioritasi Investasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkonsolidasikan seluruh peluang efisiensi listrik dari Bab 1–18 menjadi portofolio proyek terstruktur berhorison pengembalian modal cepat (6–24 bulan) [S2][S3].</p>

  <details>
  <summary><h3>A. Klasifikasi peluang: tanpa biaya, biaya rendah, dan investasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan rekomendasi audit ke dalam tiga tier pelaksanaan berdasarkan biaya dan kompleksitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan tindakan zero-cost, low-cost, dan capital quick wins dalam peta jalan 6–24 bulan [S2][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tier 1 (0–6 bulan, tanpa/sangat murah): matikan base load libur, staggered start, matikan trafo idle, perbaiki koneksi panas.</li>
    <li>Tier 2 (6–12 bulan, biaya rendah): sensor pencahayaan, upgrade sabuk bergigi, koreksi tap trafo, kebijakan fail-replace IE3.</li>
    <li>Tier 3 (12–24 bulan, investasi cepat): retrofit LED high-bay, VFD pada kipas/pompa variabel, bank kapasitor APFC.</li>
    <li>Pembangkitan arus kas awal dari Tier 1 untuk membiayai Tier 2 dan Tier 3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks prioritas = (Penghematan Tahunan / Biaya Modal) × Skor Kemudahan Operasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kumpulkan seluruh temuan teknis terhitung dari Bab 4 hingga Bab 18.</li>
    <li>Tetapkan estimasi biaya terpasang, penghematan kWh/tahun, penurunan kW puncak, dan SPP tiap item.</li>
    <li>Kelompokkan menjadi tiga gelombang eksekusi sesuai ketersediaan anggaran dan jadwal shutdown.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: gabungan 6 tindakan Tier 1 (Rp15 juta biaya kerja internal) yang menghemat 160.000 kWh/tahun memberi payback < 1 bulan dan langsung membangun dukungan manajemen untuk Tier 3.</li>
    <li>Latihan: kelompokkan 8 temuan audit lapangan ke dalam Tier 1, Tier 2, dan Tier 3.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan struktur pendanaan pihak ketiga (ESCO) atau insentif pajak investasi [S2][S3].</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh hasil teknis buku ini ke dalam rencana aksi praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengusulkan proyek mahal berpayback 4 tahun sambil menunda pemadaman base load akhir pekan yang gratis.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun tabel perbandingan ROI, SPP, dan penghematan kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Menghadirkan seluruh proyek efisiensi dalam satu matriks keputusan yang mudah dibandingkan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat kurva biaya marjinal penghematan (marginal abatement/cost curve sederhana) untuk memilih paket optimal [S2][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib matriks: kode proyek, kategori, CAPEX terpasang, ΔkWh/tahun, ΔkW puncak, SPP (bulan), dan risiko.</li>
    <li>Menghindari penghitungan ganda (double counting) antar-proyek yang saling memengaruhi.</li>
    <li>Contoh interaksi: mengurangi jam nyala lampu mengurangi dasar penghematan jika retrofit LED juga dilakukan.</li>
    <li>Urutan perhitungan dari sisi pengurangan beban ke sisi pasokan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_gabungan ≠ ∑ ΔE_tunggal jika dua proyek bekerja pada sistem yang sama (efek multiplikatif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun tabel terurut dari SPP terpendek ke terpanjang.</li>
    <li>Periksa interaksi antara proyek (misalnya LED + sensor gerak, atau VFD + upgrade motor IE3).</li>
    <li>Koreksi angka penghematan proyek kedua menggunakan baseline setelah proyek pertama diterapkan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: retrofit LED menghemat 50% (dari 100.000 ke 50.000 kWh); menambah sensor gerak (hemat 40% dari sisa 50.000 kWh) menambah 20.000 kWh sehingga total hemat 70.000 kWh (bukan 90.000 kWh).</li>
    <li>Latihan: koreksi estimasi gabungan antara upgrade motor IE1→IE3 (+3,5%) dan pemasangan VFD (−35%) pada kipas 55 kW.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan metrik tekno-ekonomi standar (SPP, ROI sederhana); analisis NPV/IRR multi-tahun dibahas ringkas sebagai pelengkap [S2][S3].</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah over-claiming penghematan sebelum verifikasi M&V di Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan persentase penghematan dua proyek bertumpuk secara langsung hingga muncul klaim penghematan tidak realistis > 80%.</p>
  </details>

  <details>
  <summary><h3>C. Mengelola risiko eksekusi, downtime, dan koordinasi lintas tim</h3></summary>
  <p><strong>Catatan:</strong> Memastikan implementasi proyek efisiensi tidak mengganggu target produksi maupun keselamatan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan downtime, suku cadang, dan pihak terkait sebelum mengeksekusi quick wins [S2][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjadwalan pekerjaan panel/trafo bertepatan dengan jadwal libur terencana atau PM rutin.</li>
    <li>Koordinasi antara tim Energi, Produksi, Pemeliharaan, Pengadaan, dan K3.</li>
    <li>Rencana kontingensi (rollback plan) jika pemasangan VFD atau APFC mengalami kendala komisioning.</li>
    <li>Komunikasi transparan dampak perubahan pencahayaan/kecepatan kipas kepada operator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana aksi memuat: Pemilik (PIC), Jadwal Shutdown, Anggaran, Kriteria Lulus Komisioning.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi proyek yang memerlukan pemadaman panel utama versus yang dapat dilakukan bertahap.</li>
    <li>Pastikan seluruh material (motor IE3, reactor, sensor) tiba sebelum jendela shutdown dibuka.</li>
    <li>Lakukan briefing keselamatan singkat sebelum setiap eksekusi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: memotong waktu eksekusi APFC dengan merakit dan menguji panel di bengkel vendor terlebih dahulu memangkas waktu henti panel induk pabrik dari 2 hari menjadi 4 jam saat libur Minggu.</li>
    <li>Latihan: buat tabel RACI ringkas untuk proyek retrofit VFD pompa air pendingin.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi manajemen proyek besar (PMBOK/Agile penuh) [S2][S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani dokumen audit menjadi realisasi lapangan sebelum masuk ke verifikasi hasil Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pembongkaran kabel motor tanpa memeriksa ketersediaan kopling dan dimensi rangka motor pengganti.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari double counting dan jebakan estimasi optimis</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan disiplin konservatisme teknik agar realisasi di rekening listrik cocok dengan janji proposal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sumber bias optimisme dalam proposal vendor peralatan efisiensi [S2][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klaim vendor umumnya diukur pada kondisi laboratorium ideal, bukan beban bervariasi pabrik.</li>
    <li>Batas konservatif (haircut 10%–15%) untuk memperhitungkan fluktuasi produksi atau degradasi alami.</li>
    <li>Verifikasi independen asumsi jam operasi dan titik beban dari data logger internal.</li>
    <li>Pencegahan penggunaan nilai rupiah penghematan fiktif dari asumsi tarif tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_konservatif = E_teoritis × (1 − margin_aman); lazimnya margin_aman = 0,10–0,15.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan angka jam jalan dan beban yang dipakai proposal vendor terhadap data logger Bab 2.</li>
    <li>Tuntut rincian rumus dan asumsi kurva efisiensi di balik setiap brosur penghematan.</li>
    <li>Gunakan angka konservatif saat meminta persetujuan anggaran ke direksi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: jika proposal vendor menjanjikan penghematan VFD 100.000 kWh/tahun dengan asumsi 7.500 jam/tahun padahal pabrik hanya jalan 6.000 jam/tahun, penghematan langsung turun minimal menjadi 80.000 kWh/tahun.</li>
    <li>Latihan: daftar 3 pertanyaan kritis yang wajib diajukan saat meninjau proposal retrofit LED atau VFD dari pemasok.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tinjauan hukum kontrak pengadaan vendor [S2][S3].</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi kredibilitas auditor energi saat hasil diverifikasi pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin mentah-mentah angka payback 8 bulan dari brosur pemasok tanpa mengaudit ulang asumsi jam jalan pabrik.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan kasus terpadu portofolio 12–24 bulan pabrik contoh</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh utuh bagaimana seluruh proyek motor, VFD, PF, trafo, dan pencahayaan disatukan menjadi rencana kerja pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lembar ringkasan rencana kerja efisiensi listrik pabrik yang siap dipresentasikan ke manajemen puncak [S2][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur studi kasus terpadu: pabrik manufaktur konsumsi 4.200.000 kWh/tahun.</li>
    <li>Gabungan: pemadaman base load, upgrade motor IE3, 1 proyek VFD kipas, panel APFC, dan retrofit LED bengkel.</li>
    <li>Rekap total investasi, total kWh/tahun dihemat, persentase terhadap total pabrik, dan SPP gabungan.</li>
    <li>Tindak lanjut audit tahun berikutnya untuk mengejar sisa peluang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total % hemat = (∑ ΔE_terkoreksi) / E_total_pabrik × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun 1 tabel ringkas berisi 5 proyek unggulan terintegrasi tanpa double counting.</li>
    <li>Hitung SPP rata-rata tertimbang (total CAPEX dibagi total penghematan tahunan).</li>
    <li>Sertakan rencana pemantauan EnPI bulanan selama 12 bulan pasca-eksekusi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: paket gabungan terdiri atas base load (120.000 kWh, Rp15 jt), upgrade motor IE3 (17.163 kWh, Rp18 jt selisih saat rusak), VFD kipas (65.000 kWh, Rp140 jt), APFC (22.000 kWh rugi, Rp135 jt), dan LED bengkel (92.800 kWh, Rp144 jt) = hemat 316.963 kWh/tahun (7,5% total pabrik) dengan CAPEX Rp452 jt dan penghematan energi murni ≈ Rp443,7 jt/tahun (SPP gabungan ≈ 12,2 bulan pada asumsi internal Rp1.400/kWh).</li>
    <li>Latihan: sesuaikan portofolio contoh tersebut jika anggaran modal pabrik hanya dibatasi Rp200 juta pada tahun pertama.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Angka rupiah murni bersifat ilustratif internal untuk menunjukkan metode perhitungan SPP, bukan rujukan tarif listrik resmi [S2][S3].</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan sintesis nyata seluruh konsep buku sebelum masuk ke verifikasi M&V di Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempresentasikan daftar teknis 50 halaman tanpa satu tabel ringkasan keputusan berisi CAPEX, kWh, dan payback gabungan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Pengukuran, Verifikasi (M&V), dan Keberlanjutan Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum cara membuktikan penghematan energi setelah proyek berjalan, mencegah kembalinya pemborosan (drift), dan menjaga keberlanjutan siklus perbaikan sesuai kerangka ISO 50002:2014 [S3].</p>

  <details>
  <summary><h3>A. Prinsip dasar M&V: baseline, batas ukur, dan penyesuaian rutin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa membandingkan tagihan listrik mentah sebelum dan sesudah proyek tidak cukup untuk membuktikan penghematan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rencana Measurement and Verification (M&V) sederhana untuk proyek motor, VFD, dan pencahayaan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan fundamental M&V: Penghematan = (Baseline Energi ± Penyesuaian) − Energi Pasca-Retrofit.</li>
    <li>Pemisahan penyesuaian rutin (volume produksi, cuaca) dari penyesuaian non-rutin (penambahan gedung baru).</li>
    <li>Pemilihan batas pengukuran: terisolasi per peralatan (retroaktif retrofit) versus seluruh fasilitas.</li>
    <li>Kesesuaian lama periode pengukuran dengan siklus operasional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_saved = (E_base_adj − E_post) ± E_non_routine.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Catat parameter operasi baseline (aliran, jam jalan, output, suhu) tepat sebelum proyek dieksekusi.</li>
    <li>Lakukan pengukuran pasca-pemasangan dengan instrumen yang kelas akurasinya setara.</li>
    <li>Lakukan normalisasi jika output produksi atau cuaca berubah signifikan.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: sebelum VFD, kipas menyerap 44 kW selama 500 jam/bulan (22.000 kWh); sesudah VFD pada beban produksi 10% lebih tinggi, konsumsi terukur 23 kW × 550 jam (12.650 kWh). Baseline terkoreksi 24.200 kWh sehingga penghematan nyata adalah 11.550 kWh.</li>
    <li>Latihan: identifikasi apakah penambahan satu lini pengemasan baru di gedung yang sama termasuk penyesuaian rutin atau non-rutin.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Bukan manual sertifikasi penuh IPMVP volume I–III untuk kontrak EPC kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus audit energi ISO 50002:2014 yang dimulai sejak Bab 1 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh penurunan tagihan listrik bulan depan adalah hasil proyek padahal pabrik libur 4 hari lebih lama bulan itu.</p>
  </details>

  <details>
  <summary><h3>B. Pemantauan tren CUSUM untuk mendeteksi penyimpangan kinerja dini</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan grafik selisih kumulatif energi aktual terhadap baseline untuk menangkap masalah secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel dan membaca perubahan kemiringan grafik CUSUM bulanan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti garis menurun pada CUSUM: penghematan energi terus terakumulasi.</li>
    <li>Arti garis mendatar atau berbalik naik: terjadi kebocoran efisiensi (misalnya filter tersumbat, APFC trip, sensor rusak).</li>
    <li>Kemudahan implementasi CUSUM menggunakan spreadsheet standar bulanan.</li>
    <li>Pemicu investigasi lapangan otomatis saat tren berubah arah dua bulan berturut-turut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CUSUM_n = ∑ (E_actual,i − E_expected,i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung energi perkiraan E_expected tiap bulan berdasarkan model baseline (kWh/ton atau jam jalan).</li>
    <li>Hitung selisih (Aktual − Perkiraan) dan jumlahkan secara kumulatif dari bulan ke bulan.</li>
    <li>Investigasi segera setiap perubahan kemiringan grafik menuju positif.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: selama 3 bulan pertama pasca-retrofit, selisih bulanan adalah −25.000, −27.000, dan −26.000 kWh (CUSUM −78.000 kWh); pada bulan ke-4 berubah menjadi −4.000 kWh akibat katup bypass VFD terbuka kembali.</li>
    <li>Latihan: hitung nilai CUSUM 5 bulan berturut-turut dari data selisih −12, −15, −14, +2, dan +6 MWh.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma deteksi anomali berbasis machine learning kompleks [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan penghematan dari Bab 19 tidak hilang dalam 6–12 bulan pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi kinerja hanya dengan membandingkan tahun ini terhadap tahun lalu tanpa memantau kemiringan bulanan.</p>
  </details>

  <details>
  <summary><h3>C. Mencegah regresi efisiensi (persistence) melalui SOP dan pelatihan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar perbaikan teknis maupun perilaku tetap bertahan ketika terjadi rotasi operator atau teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dokumen serah terima operasional agar penghematan listrik menjadi kebiasaan kerja baku [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko umum: VFD di-bypass ke DOL saat ada gangguan kecil lalu lupa dikembalikan.</li>
    <li>Risiko umum: sensor lampu dipotong/dibypass karena keluhan sesaat.</li>
    <li>Pembuatan label peringatan sederhana dan SOP singkat di dekat panel.</li>
    <li>Penyertaan indikator kWh/ton dalam tinjauan operasional bulanan manajemen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor persistence = persentase proyek yang masih aktif dan memenuhi target 12 bulan pasca-serah terima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Dokumentasikan parameter setting VFD, controller APFC, dan timer pencahayaan dalam buku catatan ruang listrik.</li>
    <li>Lakukan audit singkat setengah tahunan untuk memeriksa posisi switch auto/manual seluruh perangkat kontrol.</li>
    <li>Latih minimal dua operator cadangan pada setiap shift.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: mengembalikan satu kipas 55 kW yang tak sengaja ditinggalkan di mode bypass DOL selama 3 bulan mencegah pemborosan sekitar 16.000 kWh.</li>
    <li>Latihan: buat daftar audit kepatuhan 6 butir untuk memastikan semua proyek quick wins tetap aktif setelah 1 tahun.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada tata kelola teknis ruang utilitas; sistem manajemen SDM organisasi penuh berada di luar lingkup buku [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kesenjangan antara keberhasilan proyek teknis dan keberlanjutan jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setelah proyek selesai dipasang dan diresmikan, penghematan akan berjalan otomatis selamanya tanpa pengawasan.</p>
  </details>

  <details>
  <summary><h3>D. Siklus audit ulang tahunan dan perluasan cakupan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan audit listrik sebagai proses berulang yang terus memperbaiki garis dasar pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjadwalkan audit ulang ringan tahunan serta menentukan kapan audit detail ulang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit ulang dilakukan saat terjadi perubahan besar (ekspansi lini, ganti mesin utama) atau setiap 2–3 tahun.</li>
    <li>Memperbarui basis data aset motor, trafo, dan lampu pasca-implementasi proyek.</li>
    <li>Menggeser fokus ke peluang gelombang kedua (misalnya upgrade IE4, pendinginan ruang, atau energi terbarukan).</li>
    <li>Pemanfaatan pengalaman pembaruan standar menuju ISO 50002-1:2025 [S3].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>EnB_baru = E_terverifikasi pasca-gelombang 1 (sebagai dasar tantangan gelombang berikutnya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tinjau pencapaian EnPI dan nilai CUSUM di akhir tahun anggaran.</li>
    <li>Perbarui daftar 20% motor terbesar yang belum diaudit atau masih berkelas IE1/IE2.</li>
    <li>Susun rencana kerja efisiensi listrik tahun berikutnya yang lebih terarah.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: setelah gelombang pertama memangkas 7,5% konsumsi pabrik (317 MWh/tahun), audit gelombang kedua fokus pada penggantian motor IE1 tersisa saat rusak dan optimasi proses termal-listrik.</li>
    <li>Latihan: tentukan tiga pemicu yang mengharuskan pabrik melakukan audit energi ulang di luar jadwal 3 tahun.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan energi terbarukan (PLTS atap) atau audit termal penuh berada di luar cakupan buku motor dan daya listrik ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan akhir Buku 58 kembali ke manajemen utilitas terpadu pada Buku 47.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap audit energi listrik sebagai proyek satu kali selesai lalu menyimpan laporan di lemari arsip.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa penutupan laporan audit utilitas listrik</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap laporan audit listrik memenuhi kelengkapan teknis, keselamatan, keterlacakan sumber, dan kejelasan tindakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kualitas laporan audit akhir sebelum diserahkan kepada manajemen maupun tim teknis pelaksana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan identitas data: periode ukur, alat & kalibrasi, diagram satu garis, dan batas cakupan.</li>
    <li>Konsistensi angka: rekonsiliasi meter utama vs sub-meter dan pencegahan double counting.</li>
    <li>Keterlacakan standar: rujukan IEC 60034-30-1:2014 [S1], DOE [S2], ISO 50002:2014 [S3], IEEE 519-2022 [S4], IEC 60076/C57.12 [S5], EN 12464-1:2021 [S6], dan ASHRAE 90.1-2022 [S7].</li>
    <li>Rencana aksi konkret lengkap dengan penanggung jawab, estimasi biaya, dan protokol verifikasi M&V.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan audit dianggap siap eksekusi bila 100% angka penghematan memiliki dasar perhitungan, sumber, dan jadwal verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa ulang seluruh rumus, satuan (kW vs kWh vs kVA vs kvar), dan angka pada ringkasan eksekutif.</li>
    <li>Pastikan rekomendasi di luar cakupan (misal elektronika daya VFD atau tarif utilitas) ditandai jelas sebagai catatan lintas bidang.</li>
    <li>Dapatkan tanda tangan verifikasi teknis dari perwakilan kelistrikan pabrik dan produksi.</li>
  </ul>
  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: audit akhir yang melewati checklist ini berhasil menemukan dan mengoreksi kesalahan pencampuran satuan kVA dengan kW pada satu perhitungan beban puncak sebelum dipresentasikan ke direksi.</li>
    <li>Latihan: gunakan checklist 4 kategori (Data, Perhitungan, Standar/Keselamatan, Rencana Aksi) untuk meninjau draf laporan audit listrik.</li>
  </ul>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi audit energi wajib oleh auditor bersertifikat pemerintah (mengikuti regulasi lokal masing-masing yurisdiksi).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 20 bab Buku 58 secara menyeluruh dan siap masuk tahap penulisan naskah buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan laporan audit yang tidak mencantumkan asumsi jam jalan, tanggal pengukuran, ataupun batas akurasi instrumen.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Primer</h2></summary>
<ul>
  <li><strong>[S1]</strong> IEC. (2014). <em>IEC 60034-30-1:2014 — Rotating electrical machines — Part 30-1: Efficiency classes of line operated AC motors (IE code)</em>. International Electrotechnical Commission. Tautan: <a href="https://cdn.standards.iteh.ai/samples/19304/87264c341ee9453fabf58933851aa67a/IEC-60034-30-1-2014.pdf">https://cdn.standards.iteh.ai/samples/19304/87264c341ee9453fabf58933851aa67a/IEC-60034-30-1-2014.pdf</a> (rujukan metode uji terkait: IEC 60034-2-1).</li>
  <li><strong>[S2]</strong> U.S. Department of Energy (DOE), Office of Energy Efficiency &amp; Renewable Energy. (2014). <em>Improving Motor and Drive System Performance: A Sourcebook for Industry</em>. Tautan: <a href="https://www.energy.gov/sites/prod/files/2014/04/f15/amo_motors_sourcebook_web.pdf">https://www.energy.gov/sites/prod/files/2014/04/f15/amo_motors_sourcebook_web.pdf</a>.</li>
  <li><strong>[S3]</strong> ISO. (2014). <em>ISO 50002:2014 — Energy audits — Requirements with guidance for use</em> (catatan pembaruan menuju kerangka seri ISO 50002-1:2025). International Organization for Standardization. Tautan: <a href="https://cdn.standards.iteh.ai/samples/60088/c604e3d01faf4ca6bf0b579619384787/ISO-50002-2014.pdf">https://cdn.standards.iteh.ai/samples/60088/c604e3d01faf4ca6bf0b579619384787/ISO-50002-2014.pdf</a>.</li>
  <li><strong>[S4]</strong> IEEE Power and Energy Society. (2022). <em>IEEE Std 519-2022 — IEEE Standard for Harmonic Control in Electric Power Systems</em> (diterbitkan 5 Agustus 2022). Tautan: <a href="https://standards.ieee.org/ieee/519/10677/">https://standards.ieee.org/ieee/519/10677/</a>.</li>
  <li><strong>[S5]</strong> Perbandingan standar transformator distribusi: <em>IEC 60076-1</em> (suhu referensi rugi beban 75 °C, toleransi rugi total +10%) dan <em>IEEE C57.12.00 / C57.12.90</em> (suhu referensi rugi beban 85 °C, toleransi rugi total +6%). Ringkasan teknis rujukan: <a href="https://www.seatrustransformer.com/technical-resources/ieee-c57-12-vs-iec-60076-transformer-standards">https://www.seatrustransformer.com/technical-resources/ieee-c57-12-vs-iec-60076-transformer-standards</a>.</li>
  <li><strong>[S6]</strong> CEN. (2021). <em>EN 12464-1:2021 — Light and lighting — Lighting of work places — Part 1: Indoor work places</em>. Tautan: <a href="https://www.aurataitle.com/wp-content/uploads/2023/05/Normative-interne-1.pdf">https://www.aurataitle.com/wp-content/uploads/2023/05/Normative-interne-1.pdf</a>.</li>
  <li><strong>[S7]</strong> ASHRAE / U.S. DOE Building Energy Codes Program. (2023). <em>ANSI/ASHRAE/IES Standard 90.1-2022 — Energy Standard for Sites and Buildings Except Low-Rise Residential Buildings</em> (bagian Interior &amp; Exterior Lighting Power Density). Tautan: <a href="https://www.energycodes.gov/sites/default/files/2023-11/ASHRAE90-1_2022_20231116_webinar.pdf">https://www.energycodes.gov/sites/default/files/2023-11/ASHRAE90-1_2022_20231116_webinar.pdf</a>.</li>
</ul>
</details>

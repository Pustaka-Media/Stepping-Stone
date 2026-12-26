<h1>Blueprint Buku 25 — KPI Perawatan: MTBF, MTTR, dan OEE</h1>

<p><strong>Bidang:</strong> 02 — Teknik Mesin<br>
<strong>Cabang:</strong> Rekayasa Terapan dan Keandalan<br>
<strong>Rumpun:</strong> Manajemen Perawatan dan RCM<br>
<strong>Nomor / Berkas:</strong> Buku 25 — <code>Blueprint Buku 25.md</code><br>
<strong>Judul:</strong> KPI Perawatan: MTBF, MTTR, dan OEE<br>
<strong>Target Pembaca:</strong> Manajer pemeliharaan, insinyur keandalan, perencana perawatan, manajer produksi, dan pimpinan pabrik.<br>
<strong>Prasyarat:</strong> Pemahaman dasar alur kerja <em>work order</em> CMMS (Buku 24) dan jadwal PM (Buku 23).</p>

<p><strong>Tujuan Buku:</strong> Menyajikan panduan operasional komprehensif tentang pemilihan, rumus, tolok ukur, pembacaan tren, audit integritas, dan pelaporan indikator kinerja utama (KPI) perawatan—mencakup MTBF/MTTF, MTTR, <em>Availability</em>, <em>wrench time</em>, <em>schedule compliance</em>, <em>backlog</em>, rasio pekerjaan terencana vs darurat (PMP), OEE dan TEEP, biaya perawatan terhadap nilai aset (MC/RAV), hingga rancangan <em>dashboard</em> eksekutif satu halaman.</p>

<p><strong>Batas Cakupan:</strong> Metrik dan indikator perawatan: MTBF/MTTR/MTTF; availability; wrench time; schedule compliance; backlog; pekerjaan terencana versus darurat; OEE (availability–performance–quality) dan TEEP; benchmark dan target realistis; cara membaca tren; dashboard eksekutif. Definisi dasar metrik ada di Buku 01 (Rekayasa Terapan dan Keandalan) dan perlakuan rekayasanya di Buku 07 (Rekayasa Terapan dan Keandalan); definisi operasional schedule compliance dan backlog mengikuti Buku 26 (Rekayasa Terapan dan Keandalan); di sini KPI, target, dan pelaporan. TIDAK membahas availability/maintainability sebagai subjek rekayasa (milik Buku 07 (Rekayasa Terapan dan Keandalan)), tidak membahas manajemen shift dan produksi (di luar cakupan seri ini), dan tidak membahas integrasi CMMS (milik Buku 24 (Rekayasa Terapan dan Keandalan)).</p>

<h2>Daftar Bab Buku 25</h2>
<ol>
<li>Bab 1: Hierarki Pengukuran, Metrik, KPI, dan Target Perawatan</li>
<li>Bab 2: MTBF dan MTTF: Mengukur Interval Antar-Kegagalan</li>
<li>Bab 3: MTTR: Mengukur Kecepatan Pemulihan dan Efisiensi Perbaikan</li>
<li>Bab 4: Availability: Inheren, Operasional, dan Perhitungan Uptime</li>
<li>Bab 5: Wrench Time (Tool Time): Mengukur Produktivitas Teknisi</li>
<li>Bab 6: Schedule Compliance, Work Readiness, dan Break-In Work</li>
<li>Bab 7: Backlog Perawatan: Ukuran, Kesehatan, dan Umur Antrean</li>
<li>Bab 8: Pekerjaan Terencana vs Darurat (PMP &amp; Reactive Ratio)</li>
<li>Bab 9: OEE (Overall Equipment Effectiveness): Konsep dan Formula</li>
<li>Bab 10: Six Big Losses dan Tanggung Jawab Perawatan</li>
<li>Bab 11: TEEP (Total Effective Equipment Performance) dan Hidden Factory</li>
<li>Bab 12: KPI Biaya Perawatan dan Nilai Aset (MC/RAV &amp; Unit Cost)</li>
<li>Bab 13: Benchmark dan Penetapan Target Realistis</li>
<li>Bab 14: Cara Membaca Tren KPI dan Analisis Variasi</li>
<li>Bab 15: Audit Integritas Data KPI dan Pencegahan Manipulasi</li>
<li>Bab 16: Desain Dashboard Eksekutif dan Ritme Rapat Kinerja</li>
<li>Bab 17: Studi Kasus Terpadu Pembacaan KPI Pabrik</li>
<li>Bab 18: Peta Jalan Implementasi Sistem KPI Perawatan</li>
</ol>

<details>
<summary><h2>Bab 1: Hierarki Pengukuran, Metrik, KPI, dan Target Perawatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan indikator kinerja perawatan dalam struktur standar SMRP dan EN 15341 agar angka yang diukur benar-benar menuntun keputusan.</p>
  <details>
  <summary><h3>A. Membedakan Measure, Metric, KPI, Target, dan Benchmark</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lima tingkat istilah kinerja agar tim tidak menyebut semua angka mentah sebagai KPI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan observasi mentah dari metrik terhitung, KPI terikat sasaran, target internal, dan tolok ukur eksternal.</p>
  <h4>Poin bahasan</h4><p>Lima jenjang Fiix/SMRP: *Measure* (jam henti mentah), *Metric* (nilai rasio MTTR), *KPI* (terikat tujuan strategis), *Target* (sasaran waktu tertentu), *Benchmark* (titik banding standar).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Measure</em>: observasi dasar berdimensi tunggal (contoh 12 jam henti); <em>KPI</em>: indikator terpilih yang memicu tindakan perbaikan terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: mulai dari sasaran bisnis → identifikasi dimensi kinerja → pilih 1 *outcome KPI* → pilih 2–3 *leading indicator* penggeraknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: '12 jam downtime' adalah *measure*, 'MTTR = 2,4 jam' adalah *metric*, dan 'Turunkan MTTR sebesar 15% dalam 6 bulan' adalah *KPI* bertarget. Latihan: klasifikasikan 6 pernyataan laporan bulanan ke lima tingkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metodologi *Balanced Scorecard* korporat penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan penyusunan dashboard eksekutif Bab 17. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 40 metrik mentah pada laporan bulanan lalu menyebut semuanya sebagai KPI utama.</p>
  </details>
  <details>
  <summary><h3>B. Empat Pilar KPI SMRP dan Struktur EN 15341:2019+A1:2022</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan pemilihan indikator dengan dua kerangka acuan internasional paling luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan indikator pabrik ke pilar keandalan peralatan, manajemen kerja, proses produksi, dan biaya.</p>
  <h4>Poin bahasan</h4><p>Pilar SMRP (<em>Equipment Reliability, Work Management, Manufacturing Process Reliability, Business &amp; Management</em>); kelompok EN 15341:2019+A1:2022 (efektivitas, efisiensi, keberlanjutan).</p>
  <h4>Definisi &amp; notasi</h4><p><em>SMRP</em>: standar praktik Amerika Utara; <em>EN 15341:2019+A1:2022</em>: standar Eropa (CEN/TC 319) untuk indikator pemeliharaan aset fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) tetapkan tujuan area; (2) ambil minimal satu KPI dari pilar manajemen kerja dan satu dari pilar keandalan; (3) dokumentasikan rumus dan sumber datanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: *Schedule Compliance* masuk pilar *Work Management*, *MTBF* masuk *Equipment Reliability*, dan *OEE* masuk *Manufacturing Process Reliability*. Latihan: petakan 8 KPI ke empat pilar SMRP.</p>
  <h4>Batas Cakupan</h4><p>Tidak mereproduksi seluruh daftar kode numerik standar berbayar EN 15341.</p>
  <h4>Keterkaitan</h4><p>Mendasari pembagian bab pada seluruh Blueprint Buku 25. Sumber: [S2] ReliaMag; [S3] CEN EN 15341:2019+A1:2022.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur KPI *lagging* biaya tanpa memantau indikator *leading* perencanaan kerja.</p>
  </details>
  <details>
  <summary><h3>C. Leading vs Lagging Indicators dan Rantai Kausalitas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan indikator pemicu masa depan dari indikator hasil masa lalu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun rantai sebab-akibat sederhana antara disiplin eksekusi dan penurunan kerusakan.</p>
  <h4>Poin bahasan</h4><p><em>Leading</em> (PM compliance, PMP, akurasi perencanaan, ready backlog); <em>lagging</em> (MTBF, MTTR, OEE, lembur, biaya total).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Leading indicator</em>: indikator pengendali proses yang dapat dipengaruhi minggu ini; <em>lagging indicator</em>: indikator hasil yang baru terlihat trennya dalam 90–180 hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kausal: perbaiki *work readiness* → naikkan *schedule compliance* → tingkatkan *PMP* → turunkan *break-in work* → naikkan *MTBF* dan *OEE*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengejar kenaikan OEE tanpa membenahi *PM Compliance* yang masih 65% ibarat menatap spion tanpa menyentuh setir. Latihan: gambar rantai kausalitas 4 kotak untuk 1 sasaran pabrik.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan ekonometrik kausalitas multivariat di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan urutan prioritas perbaikan pada Bab 16 dan Bab 18. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menghukum tim perawatan karena MTBF tidak langsung naik dalam satu bulan setelah perubahan prosedur.</p>
  </details>
  <details>
  <summary><h3>D. Peran Definisi Data Bersih Sebelum Menghitung KPI</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan ketergantungan penuh metrik pada konsistensi pencatatan CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa tiga syarat mutu data (definisi gagal, konsistensi status WO, kelengkapan jam kerja) sebelum memublikasikan KPI.</p>
  <h4>Poin bahasan</h4><p>Risiko definisi gagal berbeda antar-regu (henti kecil vs rusak besar); perbedaan pencatatan *clock time* vs *wrench time*; tautan ke disiplin penutupan Buku 24.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Data bias</em>: penyimpangan sistematis nilai KPI akibat aturan pencatatan waktu atau kategorisasi yang tidak seragam antar-shift.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa pra-hitung: (1) definisi kegagalan terkunci; (2) tiket `CM`, `EM`, `PM` terpisah bersih; (3) seluruh jam kerja aktual tercatat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika Shift A mencatat macet 5 menit sebagai kegagalan sementara Shift B tidak, perbandingan MTBF kedua shift langsung menyesatkan. Latihan: temukan 3 sumber bias pencatatan pada contoh log harian.</p>
  <h4>Batas Cakupan</h4><p>Alur kerja penutupan dan konfigurasi status CMMS dibahas lengkap di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integritas data induk Buku 24 dengan validitas KPI Buku 25. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mempresentasikan angka KPI presisi dua desimal di depan direksi padahal 30% tiket belum ditutup.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 25 Terhadap Buku Terkait</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar pembahasan fokus pada KPI, target, dan pelaporan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merujuk secara tepat ke Buku 01, Buku 07, Buku 24, dan Buku 26 saat membutuhkan definisi dasar atau desain rekayasa.</p>
  <h4>Poin bahasan</h4><p>Definisi pengantar metrik (Buku 01), perlakuan rekayasa ketersediaan/maintainability (Buku 07), integrasi sistem CMMS (Buku 24), definisi operasional *schedule compliance* dan *backlog* (Buku 26).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cross-book boundary</em>: batas materi yang menegaskan peran Buku 25 sebagai panduan kalkulasi praktis, penetapan target realistis, pembacaan tren, dan pelaporan eksekutif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks rujukan: butuh desain sistem seri-paralel → Buku 07; butuh setup kode status WO → Buku 24; butuh alur rapat jadwal mingguan → Buku 26; butuh target, tren, dan dashboard → Buku 25.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alih-alih mengulang penurunan distribusi eksponensial sistem seri, buku ini langsung memakai formula MTBF operasional untuk evaluasi tren bulanan. Latihan: petakan 4 pertanyaan manajer ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen shift produksi maupun integrasi teknis CMMS.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sebagai kerangka acuan seluruh bab berikutnya. Sumber: [S2] ReliaMag; [S3] CEN EN 15341:2019+A1:2022.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka KPI sebagai tujuan akhir alih-alih alat memicu diskusi perbaikan nyata.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: MTBF dan MTTF: Mengukur Interval Antar-Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan perhitungan operasional, interpretasi, dan jebakan umum metrik interval keandalan aset.</p>
  <details>
  <summary><h3>A. Formula Operasional MTBF untuk Aset yang Diperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata waktu operasi antar-kegagalan fungsional secara benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung MTBF dari jam operasi bersih dan jumlah kegagalan terencana yang dikecualikan.</p>
  <h4>Poin bahasan</h4><p>Hanya aset *repairable*; kecualikan jam henti terencana (PM), libur pabrik, dan *idle*; gunakan waktu jalan sesungguhnya (*operating time*).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MTBF} = \dfrac{\text{Total Waktu Operasi}}{\text{Jumlah Kegagalan Tak Terencana}}$ (satuan: jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) tentukan jendela evaluasi (misal 1 bulan/kuartal); (2) hitung total jam mesin benar-benar berjalan; (3) bagi dengan jumlah kejadian gagal fungsional tak terencana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa berjalan 1.000 jam dalam kuartal dengan 5 kejadian gagal menghasilkan $\text{MTBF} = 1.000/5 = 200$ jam. Latihan: hitung MTBF jika 200 jam dari 1.200 jam kalender adalah waktu *standby* dan terjadi 4 gagal.</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik Weibull lengkap untuk optimasi interval PM berada di Buku 23 dan Buku 07.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi kalkulasi ketersediaan operasional Bab 4. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan jam mati pabrik (akhir pekan) ke dalam pembilang sehingga MTBF tampak tinggi secara semu.</p>
  </details>
  <details>
  <summary><h3>B. Formula MTTF untuk Komponen Sekali Pakai (Non-Repairable)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas kapan harus memakai MTTF alih-alih MTBF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung MTTF untuk komponen yang langsung dibuang dan diganti baru saat rusak.</p>
  <h4>Poin bahasan</h4><p>Contoh aset *non-repairable*: lampu LED, sekring, bantalan sekali pakai, filter, segel elastomer; perbedaan konseptual dari MTBF.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MTTF} = \dfrac{\text{Total Waktu Operasi Kumulatif hingga Gagal}}{\text{Jumlah Unit Gagal}}$ (satuan: jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: kumpulkan jam pakai tiap unit sejak baru hingga rusak; pastikan unit yang masih berjalan baik dicatat terpisah bila melakukan analisis statistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 unit lampu panel mati pada jam 900, 1.050, 980, 1.100, dan 970; total 5.000 jam / 5 = $\text{MTTF} = 1.000$ jam. Latihan: tentukan apakah 6 contoh aset industri menggunakan MTBF atau MTTF.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan data tersensor kanan penuh dibahas di Buku 23 Bab 6A.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman indikator interval dasar Bab 2A. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menyebut waktu rata-rata rusak sebuah sekring sebagai MTBF padahal komponen itu tidak diperbaiki.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Laju Kegagalan ($\lambda$) dan Estimasi Reliabilitas Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti praktis angka MTBF dalam memprediksi peluang jalan tanpa henti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan peluang mesin beroperasi selama periode $t$ tanpa gangguan pada asumsi laju gagal konstan.</p>
  <h4>Poin bahasan</h4><p>Pendekatan eksponensial ($\lambda = 1/\text{MTBF}$); kehati-hatian bahwa asumsi ini hanya valid untuk kegagalan acak ($\beta \approx 1$), bukan keausan lanjut.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Laju kegagalan</em> ($\lambda$): frekuensi rata-rata kerusakan per satuan jam operasi ($\text{jam}^{-1}$); pada distribusi eksponensial bernilai $\lambda = 1/\text{MTBF}$. <em>Reliabilitas</em> $R(t)$: peluang tak berdimensi (0–1) aset beroperasi tanpa kegagalan fungsi selama durasi misi $t$ (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>$R(t) = e^{-\lambda t} = e^{-t/\text{MTBF}}$, dengan $R(t)$ peluang bertahan (0–1) selama misi durasi $t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin dengan MTBF = 500 jam yang diminta berjalan kontinyu $t=100$ jam memiliki peluang bertahan $R(100) = e^{-100/500} \approx 0{,}819$ (81,9%). Latihan: hitung $R(24)$ bila MTBF = 200 jam.</p>
  <h4>Batas Cakupan</h4><p>Aspek rekayasa keandalan distribusi non-eksponensial berada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metrik MTBF laporan dengan ekspektasi kesiapan produksi. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menganggap MTBF = 500 jam berarti mesin dijamin pasti tidak akan rusak sebelum jam ke-500.</p>
  </details>
  <details>
  <summary><h3>D. Menetapkan Definisi Kegagalan dan Menangani Zero-Failure</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kewajaran angka saat terjadi nol kerusakan dalam satu bulan pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jendela evaluasi bergulir (*rolling window*) agar grafik MTBF tidak melonjak ke tak terhingga.</p>
  <h4>Poin bahasan</h4><p>Masalah pembagi nol ketika bulan ini 0 gagal; solusi memakai agregasi bergulir 3–12 bulan (*rolling 12-month MTBF*) atau melaporkan *jumlah hari sejak gagal terakhir*.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Rolling MTBF</em>: rasio total jam jalan 12 bulan terakhir dibagi total kegagalan 12 bulan terakhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: pada aset berfrekuensi gagal rendah (misal turbin), jangan tampilkan MTBF bulanan; gunakan tren kuartalan atau 12 bulan bergulir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin yang biasanya rusak 1 kali per 4 bulan akan menghasilkan grafik tak terdefinisi di 3 bulan tanpa gagal; memakai *rolling 12 months* menjaga tren terbaca halus. Latihan: hitung *rolling 3-month MTBF* dari data tabel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi batas kepercayaan chi-kuadrat statistik.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan pembacaan tren pada Bab 15. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mencatat MTBF = 0 pada bulan tanpa kerusakan sehingga manajemen mengira keandalan mesin memburuk.</p>
  </details>
  <details>
  <summary><h3>E. Cara Membaca Tren MTBF dan Menghindari Jebakan Perbandingan</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa arah tren internal jauh lebih bermakna daripada angka absolut lintas pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan kenaikan atau penurunan MTBF secara kontekstual bersama perubahan beban dan kualitas data.</p>
  <h4>Poin bahasan</h4><p>Perbandingan aset sejenis (*apples-to-apples*); dampak perubahan jam produksi atau definisi baru kegagalan; korelasi dengan MTTR dan biaya.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Baseline-driven target</em>: sasaran peningkatan yang diukur dari rata-rata historis fasilitas sendiri (misal $+15\%$ dalam 12 bulan), bukan angka acak industri lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit tren: bila MTBF mendadak naik 50% dalam sebulan, cek dulu (1) apakah definisi henti kecil berubah, (2) apakah aset sedang *low load*, atau (3) apakah tiket belum ditutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MTBF dua lini tidak dapat dibandingkan mentah bila Lini 1 menghitung gangguan sensor 3 menit sebagai gagal sementara Lini 2 hanya menghitung berhenti $>30$ menit. Latihan: analisis 2 skenario lonjakan MTBF semu.</p>
  <h4>Batas Cakupan</h4><p>Korelasi ke strategi RCM dibahas pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembacaan grafik gabungan Bab 15. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka MTBF pabrik pengecoran berat secara mentah terhadap angka pabrik perakitan elektronik bersih.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: MTTR: Mengukur Kecepatan Pemulihan dan Efisiensi Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan waktu perbaikan teknis murni dari waktu tunggu logistik agar strategi penurunan downtime tepat sasaran.</p>
  <details>
  <summary><h3>A. Formula Operasional MTTR dan Pemisahan Komponen Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata waktu pemulihan kerusakan tanpa mencampuradukkan aktivitas di luar perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung MTTR dan memilah jeda waktu diagnosis, tunggu part, perbaikan aktif, dan uji startup.</p>
  <h4>Poin bahasan</h4><p>Definisi waktu henti aktif perbaikan vs total waktu henti operasional (*Mean Down Time* / MDT); penggunaan tiket korektif/darurat saja (bukan PM rutin).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MTTR} = \dfrac{\text{Total Waktu Perbaikan Tak Terencana}}{\text{Jumlah Perbaikan}}$ (satuan: jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan dekomposisi: `t_lapor` → `t_respon` → `t_diagnosa` → `t_tunggu_part` → `t_perbaikan_aktif` → `t_uji_serah_terima`. Laporkan MTTR konsisten memakai definisi yang disepakati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 kali perbaikan menghabiskan total 15 jam maka $\text{MTTR} = 15/5 = 3{,}0$ jam. Latihan: hitung selisih MTTR (hanya kerja aktif) dan MDT (termasuk 4 jam tunggu suku cadang).</p>
  <h4>Batas Cakupan</h4><p>Rekayasa *maintainability* rancangan mesin dibahas secara teknis di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyebut kunci bersama MTBF dalam rumus ketersediaan Bab 4. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan durasi pekerjaan modifikasi terencana ke dalam pembilang MTTR sehingga angka tampak melonjak.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Perbaikan Kecil Berulang vs Perbaikan Besar Jarang</h3></summary>
  <p><strong>Catatan:</strong> Mencegah rata-rata MTTR menyembunyikan satu perbaikan ekstrem yang sangat mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan nilai median dan sebaran P90 mendampingi rata-rata MTTR.</p>
  <h4>Poin bahasan</h4><p>Sifat MTTR yang sensitif terhadap pencilan (*outlier*); contoh perbaikan 40 jam di antara sepuluh perbaikan 1 jam.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Median repair time</em> (P50): nilai tengah durasi perbaikan; P90: 90% perbaikan selesai di bawah durasi ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan pelaporan: tampilkan `MTTR (rata-rata)` berdampingan dengan `Median` dan `Insiden Terlama` pada laporan bulanan aset kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data jam perbaikan `[1, 1, 1, 1, 16]` menghasilkan rata-rata 4,0 jam namun median 1,0 jam; satu kasus langka menarik angka rata-rata jauh ke atas. Latihan: hitung rata-rata dan median dari 7 catatan waktu perbaikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji distribusi lognormal parametrik penuh.</p>
  <h4>Keterkaitan</h4><p>Menambah ketajaman interpretasi tren pada Bab 15. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menilai efektivitas teknisi hanya dari rata-rata MTTR tanpa melihat adanya satu kasus tunggu suku cadang impor.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Penyebab Utama Tingginya MTTR (Diagnosis vs Logistik)</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan perbaikan ke hambatan waktu terbesar pada rantai pemulihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi total jam downtime ke dalam porsi menunggu teknisi, mencari penyebab, menunggu part, atau bongkar-pasang lama.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan jam: `WAIT-TECH`, `DIAG`, `WAIT-PART`, `REPAIR`, `WAIT-OPS`; penghematan cepat melalui kitting darurat dan SOP diagnostik.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pareto recovery loss</em>: urutan persentase kontribusi masing-masing tahapan pemulihan terhadap total jam henti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: ambil 10 kejadian downtime terlama kuartal lalu → pecah ke 5 kategori waktu → fokuskan aksi perbaikan pada 2 kategori teratas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika 55% waktu MTTR habis di `WAIT-PART`, solusi utamanya bukan pelatihan kecepatan las teknisi melainkan daftar stok kritis gudang. Latihan: susun prioritas perbaikan dari tabel pecahan 5 tahap.</p>
  <h4>Batas Cakupan</h4><p>Manajemen rantai pasok gudang penuh di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan laporan MTTR dengan ketersediaan suku cadang Bab 13 dan Buku 23 Bab 13. Sumber: [S2] ReliaMag; [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap MTTR tinggi selalu berarti teknisi bekerja lambat.</p>
  </details>
  <details>
  <summary><h3>D. Interaksi MTBF dan MTTR pada Aset Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua jalur berbeda untuk meningkatkan ketersediaan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah prioritas lebih menguntungkan pada perpanjangan MTBF atau pemangkasan MTTR.</p>
  <h4>Poin bahasan</h4><p>Kuadran aset: (1) MTBF rendah & MTTR tinggi (prioritas krisis); (2) MTBF rendah & MTTR rendah (*micro-stop* kronis); (3) MTBF tinggi & MTTR tinggi (risiko suku cadang langka); (4) ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas: saat $A = \text{MTBF}/(\text{MTBF}+\text{MTTR})$, memangkas MTTR 20% dan menaikkan MTBF 25% memberikan efek ketersediaan setara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: bandingkan biaya menaikkan MTBF (PM/modifikasi) terhadap biaya menurunkan MTTR (stok cadangan/perkakas bantu cepat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor dengan MTBF 400 jam dan MTTR 8 jam ($A=98{,}04\%$) naik ke $A=98{,}43\%$ bila MTTR dipangkas menjadi 6,4 jam atau MTBF naik ke 500 jam. Latihan: hitung dampak keduanya pada aset pilihan.</p>
  <h4>Batas Cakupan</h4><p>Optimasi biaya suku cadang penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 2 dan Bab 3 langsung ke Bab 4 tentang *Availability*. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Berinvestasi besar-besaran memangkas waktu perbaikan dari 2 jam ke 1 jam sambil membiarkan mesin rusak setiap 2 hari.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Praktis Menurunkan MTTR Tanpa Mengorbankan K3</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar perbaikan lapangan yang mempercepat pemulihan dengan tetap menjaga prosedur aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih minimal tiga inisiatif teknis/persiapan untuk mempercepat pemulihan peralatan kelas A.</p>
  <h4>Poin bahasan</h4><p>Standardisasi perkakas khusus; *pre-assembled spares* (pompa cadangan/cartridge seal); kode diagram isolasi LOTO jelas; panduan *troubleshooting* 1 halaman; larangan pintas keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Quick-recovery kit</em>: paket alat dan suku cadang siap pakai khusus untuk kegagalan paling sering pada aset bottleneck.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pilih 3 mode kegagalan terlama → siapkan daftar cek alat+part → latih urutan aman → ukur penurunan waktu perbaikan pada kejadian berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyimpan unit pompa cadangan siap pasang (*rotable*) memangkas MTTR penggantian seal dari 9 jam menjadi 2,5 jam tanpa mempercepat prosedur LOTO. Latihan: usulkan 3 langkah aman untuk memangkas MTTR.</p>
  <h4>Batas Cakupan</h4><p>Prosedur kerja aman isolasi energi (LOTO/PTW) dirujuk ke Buku 70.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan indikator keandalan tunggal sebelum integrasi ketersediaan Bab 4. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mengejar MTTR rendah dengan membolehkan teknisi melompati langkah isolasi atau uji fungsi akhir.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Availability: Inheren, Operasional, dan Perhitungan Uptime</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan variasi rumus ketersediaan agar perbedaan angka antara laporan perawatan dan laporan produksi dapat dijelaskan secara akurat.</p>
  <details>
  <summary><h3>A. Availability Inheren ($A_i$) Berbasis MTBF dan MTTR</h3></summary>
  <p><strong>Catatan:</strong> Menghitung potensi ketersediaan teknis mesin pada kondisi sumber daya ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $A_i$ dan menjelaskan mengapa angkanya hampir selalu lebih tinggi dari ketersediaan lapangan.</p>
  <h4>Poin bahasan</h4><p>Mengabaikan waktu tunggu logistik, antrean teknisi, dan penghentian PM terencana; hanya mencerminkan kualitas desain dan perawatan teknis.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_i = \dfrac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: gunakan MTBF dan MTTR dari definisi murni perbaikan aktif pada jendela waktu yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\text{MTBF} = 195$ jam dan $\text{MTTR} = 5$ jam, maka $A_i = 195/(195+5) = 97{,}5\%$. Latihan: hitung $A_i$ untuk tiga mesin dengan rasio berbeda.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan ketersediaan sistem seri/paralel rekayasa berada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbandingan terhadap ketersediaan operasional Bab 4B. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan angka $A_i$ kepada bagian penjualan sebagai kapasitas produksi nyata padahal ada waktu tunggu part dan PM.</p>
  </details>
  <details>
  <summary><h3>B. Availability Operasional ($A_o$) Berbasis Uptime dan Downtime Aktual</h3></summary>
  <p><strong>Catatan:</strong> Menghitung persentase waktu nyata ketika mesin siap berproduksi di lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan porsi kehilangan akibat kegagalan mendadak, tunggu logistik, dan henti terencana.</p>
  <h4>Poin bahasan</h4><p>Seluruh downtime nyata (*unplanned + planned + tunggu logistik*); indikator paling dekat dengan pengalaman departemen produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_o = \dfrac{\text{Uptime}}{\text{Uptime} + \text{Downtime Total}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan pencatatan menjadi *Planned Downtime* (PM terjadwal) dan *Unplanned Downtime* agar penurunan $A_o$ mudah dilacak penyebabnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 720 jam sebulan, mesin beroperasi 660 jam, PM terencana 24 jam, dan rusak/tunggu 36 jam → $A_o = 660/720 = 91{,}7\%$. Latihan: hitung ulang $A_o$ bila waktu PM dikecualikan dari penyebut.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan *Availability* faktor OEE terhadap *Planned Production Time* dibahas khusus pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjembatani bahasa perawatan dengan laporan kapasitas produksi. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mengubah definisi penyebut (total kalender vs jam jadwal) antar-bulan sehingga grafik ketersediaan tampak naik palsu.</p>
  </details>
  <details>
  <summary><h3>C. Unplanned Downtime % sebagai Indikator Dampak Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti porsi kehilangan waktu yang tidak direncanakan dan paling mengganggu jadwal kirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase waktu henti tak terencana per lini bottleneck.</p>
  <h4>Poin bahasan</h4><p>Pemisahan *scheduled* vs *unscheduled downtime*; fokus eliminasi kejadian mendadak pada aset kelas A.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Unplanned Downtime \%} = \dfrac{\text{Jam Henti Tak Terencana}}{\text{Total Waktu Tersedia}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: rekap seluruh menit berhenti tak terduga akibat kerusakan peralatan per lini dan urutkan dengan Pareto setiap bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 18 jam henti tak terencana dari 400 jam operasi terjadwal menghasilkan $4{,}5\%$ kehilangan kapasitas mendadak. Latihan: bandingkan dua lini yang memiliki total downtime sama namun porsi terencana berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan satu target baku tunggal tanpa melihat jenis proses industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengukuran MTBF Bab 2 dan pengantar OEE Bab 9. Sumber: [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan gangguan listrik atau mekanis kecil (<10 menit) di luar laporan *unplanned downtime*.</p>
  </details>
  <details>
  <summary><h3>D. Menyelaraskan Definisi Waktu Berhenti Bersama Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sengketa angka di rapat bulanan antara departemen produksi dan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kamus kode penyebab berhenti (*downtime reason codes*) yang disepakati kedua pihak.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tanggung jawab: `DT-MNT` (kerusakan mekanis/listrik), `DT-OPS` (ganti produk/setting), `DT-MAT` (tunggu bahan baku), `DT-UTL` (listrik PLN/uap luar).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Reason code attribution</em>: aturan pencatatan satu kode penyebab utama pada setiap kejadian henti lini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kesepakatan: tandatangani tabel 10–15 kode berhenti bersama manajer produksi dan perawatan sebelum angka digunakan untuk evaluasi KPI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mesin berhenti karena bahan baku kemasan habis, kode dicatat `DT-MAT` (bukan kegagalan perawatan). Latihan: klasifikasikan 6 kejadian berhenti ke 4 kode kategori.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alur kerja shift operator secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjaga keadilan angka OEE Bab 9–11. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mencatat semua waktu mesin tidak berproduksi sebagai tanggung jawab departemen perawatan.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Perhitungan Terintegrasi MTBF, MTTR, dan Availability</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh rumus Bab 2–4 dalam satu lembar kerja evaluasi aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun ringkasan bulanan lengkap satu lini produksi dari data mentah log kejadian.</p>
  <h4>Poin bahasan</h4><p>Rekap waktu kalender, *idle*, PM terencana, gagal tak terencana, jam kerja perbaikan aktif, serta waktu tunggu material.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Lembar rekonsiliasi waktu</em>: tabel keseimbangan durasi (jam) yang memisahkan waktu operasi aktual, waktu perbaikan aktif ($T_{\text{aktif}}$), dan waktu tunggu logistik ($T_{\text{tunggu}}$) agar nilai $A_i$, $A_o$, dan $A_a$ tidak saling tertukar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang konsistensi: verifikasi perbedaan $A_i$ (berdasar MTBF/MTTR) terhadap $A_o$ (berdasar jam nyata) untuk menampakkan besarnya waktu tunggu logistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini jalan 500 jam, 4 kerusakan (perbaikan aktif 12 jam, tunggu part 8 jam), PM terjadwal 20 jam → $\text{MTBF}=125$ jam, $\text{MTTR}=3$ jam, $A_i=97{,}66\%$, $A_o=500/(500+20+20)=92{,}6\%$. Latihan: ulangi hitungan untuk bulan kedua.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis biaya finansial kehilangan laba.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok metrik keandalan peralatan (Bab 2–4) dan membuka manajemen kerja (Bab 5–8). Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih antara $A_i$ dan $A_o$ sebagai kesalahan hitung padahal menunjukkan besarnya kehilangan non-teknis.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Wrench Time (Tool Time): Mengukur Produktivitas Teknisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan metode pengukuran, tolok ukur, dan cara meningkatkan porsi waktu kerja produktif teknisi tanpa menekan mereka bekerja terburu-buru.</p>
  <details>
  <summary><h3>A. Definisi Wrench Time dan Komponen Waktu Non-Alat</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan waktu tangan benar-benar bekerja pada aset dari waktu tunggu dan perjalanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase *wrench time* dan mengenali 5 kategori kehilangan waktu umum.</p>
  <h4>Poin bahasan</h4><p><em>Hands-on tool time</em> vs waktu perjalanan, mencari suku cadang, menunggu izin kerja (PTW), instruksi kabur, dan rapat/istirahat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Wrench Time (\%)} = \dfrac{\text{Waktu Kerja Langsung pada Aset}}{\text{Total Waktu Dibayar}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi: tandai aktivitas teknisi pada kategori `Aktif Kerja`, `Perjalanan`, `Tunggu Part`, `Tunggu Izin`, `Cari Info/Alat`, atau `Administrasi`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada studi *work sampling* Innovapptive (2026), dari 1.200 observasi acak ditemukan 396 aktivitas kerja langsung sehingga $\text{Wrench Time} = 396/1.200 = 33{,}0\%$. Latihan: hitung untuk 280 observasi kerja dari 800 total.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan untuk menghukum teknisi secara individu.</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator puncak efektivitas perencanaan dan kitting (Buku 23 & 24). Sumber: [S4] Innovapptive / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menganggap *wrench time* rendah disebabkan kemalasan teknisi padahal akar masalahnya adalah ketiadaan perencanaan dan suku cadang.</p>
  </details>
  <details>
  <summary><h3>B. Metode Pengukuran: Work Sampling vs Full-Shift Observation</h3></summary>
  <p><strong>Catatan:</strong> Memilih cara mengukur *wrench time* yang akurat secara statistik namun tetap etis di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan studi *work sampling* sederhana tanpa mengganggu pekerjaan teknisi.</p>
  <h4>Poin bahasan</h4><p>Pengambilan sampel acak berulang selama 1–2 minggu (*work sampling*) vs pendampingan satu shift penuh (*DILO / full-shift*); sosialisasi transparan bahwa tujuan studi adalah memperbaiki proses dukungan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Wrench Time}_{\text{sampling}} = (\text{Observasi Kerja Langsung}/\text{Total Observasi})\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: komunikasikan tujuan ke tim → buat jadwal rute acak → catat kategori aktivitas pada detik pengamatan pertama (jangan menebak) → agregasikan hasil anonim per regu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: observasi acak pada pagi–siang–sore selama 10 hari kerja menghasilkan gambaran kehilangan terbesar ternyata ada di antrean gudang (18%). Latihan: rancang 6 kategori observasi sederhana untuk bengkel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus penentuan ukuran sampel statistik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi data evaluasi waktu kerja CMMS pada Buku 24 Bab 11E. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengumumkan tanggal dan rute pengamatan persis sehingga hasil observasi bias.</p>
  </details>
  <details>
  <summary><h3>C. Tolok Ukur Wrench Time dan Target Realistis</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ekspektasi peningkatan bertahap agar tim tidak mengejar angka mustahil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan baseline pabrik terhadap rentang industri tipikal dan kelas dunia.</p>
  <h4>Poin bahasan</h4><p>Rentang umum pabrik tanpa perencanaan kuat (25–35%); rentang kelas dunia (*world-class*) menurut referensi industri (55–65%); mustahil mencapai 100% karena ada perjalanan dan keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Practical ceiling</em>: batas atas wajar *wrench time* akibat waktu wajib K3/LOTO, perpindahan area, dan istirahat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target bertahap: naikkan 5–10 poin persentase per tahun melalui kitting, instruksi jelas, dan koordinasi izin kerja lebih awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan *wrench time* dari 30% ke 45% pada regu 10 orang menghasilkan tambahan kapasitas efektif setara **5 teknisi baru** ($10\times 0{,}45/0{,}30 = 15$) tanpa menambah gaji. Latihan: hitung tambahan kapasitas efektif dari 28% ke 42%.</p>
  <h4>Batas Cakupan</h4><p>Angka tolok ukur adalah referensi umum, wajib divalidasi dengan baseline pabrik.</p>
  <h4>Keterkaitan</h4><p>Mendorong prioritas perbaikan perencanaan sebelum merekrut personel tambahan. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target *wrench time* 90% yang justru memicu pemotongan prosedur keselamatan LOTO.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan Wrench Time dengan Kesiapan Pekerjaan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan tuas manajemen paling efektif untuk mengangkat produktivitas teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan 3 penyebab terbesar kehilangan *wrench time* ke solusi operasional konkret.</p>
  <h4>Poin bahasan</h4><p>Hubungan kausal: *kitting* menurunkan waktu tunggu gudang; *job plan* jelas menurunkan waktu cari informasi; *schedule freeze* dan izin H-1 menurunkan waktu tunggu akses mesin.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Support leverage</em>: prinsip bahwa peningkatan 1% pada kesiapan perencanaan langsung memangkas pemborosan waktu di seluruh regu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: ambil dua kategori non-kerja terbesar dari hasil studi → tetapkan satu perbaikan struktural per kategori → ulangi studi dalam 6 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyiapkan kotak suku cadang berlabel pada H-3 memangkas perjalanan bolak-balik teknisi ke gudang sebesar 40 menit/shift. Latihan: cocokkan 4 jenis kehilangan waktu ke solusi perencanaannya.</p>
  <h4>Batas Cakupan</h4><p>Rincian teknis kitting ada di Buku 23 Bab 13C.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 5 dengan metrik kesiapan kerja Bab 6. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Melakukan studi *wrench time* lalu menyimpan hasilnya di laci tanpa memperbaiki satu pun hambatan perencanaan.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga Etika Pengukuran dan Kepercayaan Tim Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah resistensi akibat kekhawatiran pekerja bahwa studi waktu dipakai untuk PHK atau penilaian pribadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun pesan komunikasi pembuka yang jujur dan menyajikan laporan secara agregat regu.</p>
  <h4>Poin bahasan</h4><p>Pelaporan hanya tingkat grup (bukan nama individu); fokus kritik pada sistem pendukung (akses, part, alat); melibatkan perwakilan teknisi sebagai pengamat bersama.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Psychological safety rule</em>: seluruh data studi *wrench time* dilarang digunakan sebagai dasar sanksi disiplin individu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist komunikasi: jelaskan tujuan, anonimitas data, tanggal studi, dan komitmen berbagi temuan serta rencana perbaikan bersama seluruh tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: supervisor membagikan grafik 'kami kehilangan 16% waktu karena tunggu akses mesin dari produksi' sehingga teknisi melihat studi itu membela kepentingan mereka. Latihan: tulis memo pembuka studi 1 paragraf.</p>
  <h4>Batas Cakupan</h4><p>Teori psikologi industri mendalam berada di Bidang 12.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 menuju disiplin penjadwalan Bab 6. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Memasang kamera atau pengawas diam-diam di belakang teknisi untuk mengukur waktu kerja.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Schedule Compliance, Work Readiness, dan Break-In Work</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas indikator disiplin eksekusi mingguan dengan merujuk definisi operasional Buku 26 dan fokus pada target, rumus, serta pembacaan tren.</p>
  <details>
  <summary><h3>A. Schedule Compliance Berdasarkan Jam vs Jumlah Work Order</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dua sisi ketepatan pelaksanaan agar tugas besar yang tertunda tidak tertutup tugas kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung *schedule compliance* dengan kedua metode dan menafsirkan selisihnya.</p>
  <h4>Poin bahasan</h4><p>Rumus berbasis jam kerja terjadwal vs jumlah tiket WO; bahaya *cherry-picking* (mengerjakan 10 tiket ringan lalu menunda 1 overhaul besar).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{SC}_{\text{jam}} = (\text{Jam Terjadwal Selesai}/\text{Jam pada Jadwal Terkunci})\times 100\%$; $\text{SC}_{\text{WO}} = (\text{WO Selesai}/\text{WO Terkunci})\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan keduanya berdampingan setiap minggu; tolok ukur SMRP kelas dunia adalah $\ge 90\%$ (umum dinilai baik $>85\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (Innovapptive 2026): 398 dari 476 jam selesai menghasilkan $\text{SC}_{\text{jam}} = 83{,}6\%$, sedangkan 57 dari 70 WO menghasilkan $\text{SC}_{\text{WO}} = 81{,}4\%$. Latihan: hitung keduanya saat 1 WO 40 jam batal meski 9 WO 1 jam selesai.</p>
  <h4>Batas Cakupan</h4><p>Definisi operasional alur rapat jadwal mingguan mengikuti Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menjadi penggerak utama indikator PMP Bab 8. Sumber: [S4] Innovapptive / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan pekerjaan baru ke jadwal setelah dikunci hanya agar angka kepatuhan tampak lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Planning Accuracy dan Work Readiness Sebelum Penguncian</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kualitas persiapan sebelum pekerjaan masuk ke layar penjadwalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung *planning accuracy* dan *work readiness* sebagai alarm awal kegagalan jadwal.</p>
  <h4>Poin bahasan</h4><p>Perbandingan jam aktual terhadap jam estimasi pada pekerjaan terencana; persentase pekerjaan yang benar-benar lengkap (part, alat, izin, SOP) saat jadwal dikunci.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Planning Accuracy} = (\text{Jam Aktual}/\text{Jam Estimasi})\times 100\%$ (ideal mendekati $100\%$); $\text{Work Readiness} = (\text{WO Siap Penuh}/\text{WO Terjadwal})\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau estimasi pada job plan jika deviasi rata-rata melebihi $\pm 15\%$ selama 4 minggu berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (Innovapptive 2026): 430 jam aktual dibanding 398 jam estimasi memberi *planning accuracy* $108{,}0\%$ (estimasi kurang 8%), dan kesiapan 61/70 memberi *work readiness* $87{,}1\%$. Latihan: evaluasi implikasi 9 WO belum siap yang dipaksa masuk jadwal.</p>
  <h4>Batas Cakupan</h4><p>Detail pengisian job plan berada di Buku 24 Bab 8B.</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator *leading* bagi *schedule compliance* Bab 6A. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap *planning accuracy* 150% berarti teknisi lambat tanpa memeriksa apakah estimasi awalnya tidak realistis.</p>
  </details>
  <details>
  <summary><h3>C. Break-In Work: Mengukur Gangguan pada Jadwal Terkunci</h3></summary>
  <p><strong>Catatan:</strong> Melacak seberapa sering pekerjaan mendadak menyela jadwal mingguan yang sudah disepakati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase *break-in work* dan menetapkan aturan persetujuan ketat untuk penyelaan jadwal.</p>
  <h4>Poin bahasan</h4><p>Pekerjaan mendesak yang ditambahkan *setelah* jadwal mingguan dikunci; tolok ukur sehat umumnya $<15\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Break-In Work (\%)} = (\text{Jam Mendesak Pasca-Freeze}/\text{Jam pada Jadwal Terkunci})\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap pekerjaan penyela dengan kode penyebab (kerusakan K3/produksi darurat vs permintaan mendadak non-darurat dari departemen lain).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada minggu berjadwal 476 jam, masuk 95 jam pekerjaan mendadak ($20{,}0\%$) yang langsung mendorong mundur 4 tugas PM penting. Latihan: bedakan 5 contoh tiket apakah *valid break-in* atau seharusnya masuk minggu depan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur izin kerja darurat (Buku 70).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan langsung penyebab jatuhnya *schedule compliance*. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh pekerjaan ringan 'titipan manajer' sebagai *break-in* tanpa persetujuan penyaringan.</p>
  </details>
  <details>
  <summary><h3>D. Schedule Loading dan Cadangan Kapasitas Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah beban jadwal mingguan sesuai dengan kapasitas bersih tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio *schedule loading* agar tidak terjadi *over-scheduling* yang merusak moral tim.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara jam terjadwal dan kapasitas bersih (*net available hours*); kebijakan alokasi 80–90% (menyisakan sedikit buffer untuk ketidakpastian) vs 100% beban penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Schedule Loading (\%)} = (\text{Jam Terjadwal}/\text{Jam Tersedia Bersih})\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi mingguan: bila *break-in* rata-rata masih 15%, jangan kunci beban jadwal di atas 85% kapasitas bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (Innovapptive 2026): 476 jam terjadwal dari 560 jam tersedia menghasilkan loading $85{,}0\%$. Latihan: hitung sisa jam cadangan saat kapasitas 400 jam dan loading 88%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kapasitas bersih tahunan dirinci di Buku 23 Bab 11C.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ekosistem 9 KPI perencanaan dan penjadwalan. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan 100% jam kerja saat laju kerusakan darurat masih tinggi sehingga selalu terjadi kegagalan jadwal.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Sembilan KPI Perencanaan dalam Satu Lembar Mingguan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh indikator Bab 5–6 menjadi diagnosis cepat kesehatan regu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menarik akar penyebab dari kombinasi angka kesiapan, loading, break-in, dan compliance.</p>
  <h4>Poin bahasan</h4><p>Pola diagnosis: *ready backlog* cukup + *loading* wajar + *compliance* rendah = periksa *break-in* atau *work readiness*!</p>
  <h4>Definisi &amp; notasi</h4><p><em>Weekly scorecard</em>: ringkasan 1 halaman berisi 9 KPI perencanaan (Akurasi, Ready Backlog, Readiness, Loading, SC, Break-in, PM Compliance, Wrench Time, Overtime).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baca: mulai dari kanan/bawah (SC/PM Compliance) → tarik ke kiri mencari indikator *leading* mana yang memerah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat *ready backlog* 2,2 minggu-kru (sehat) namun *SC* 83,6%, pemeriksaan pada kolom *work readiness* (87,1%) langsung menunjuk 9 WO belum siap sebagai pemicu. Latihan: diagnosis 2 kasus minggu kerja dari tabel 5 KPI.</p>
  <h4>Batas Cakupan</h4><p>Tampilan dashboard eksekutif bulanan dirinci pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 menuju analisis backlog Bab 7. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Membahas masing-masing KPI secara terpisah tanpa melihat hubungan sebab-akibat antar-metrik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Backlog Perawatan: Ukuran, Kesehatan, dan Umur Antrean</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengukur beban kerja tertunda secara proporsional terhadap kapasitas regu (satuan minggu-kru).</p>
  <details>
  <summary><h3>A. Total Backlog vs Ready Backlog dalam Satuan Crew-Weeks</h3></summary>
  <p><strong>Catatan:</strong> Membedakan seluruh daftar keinginan pekerjaan dari antrean kerja yang benar-benar siap dieksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedua jenis backlog dan memahami mengapa *ready backlog* lebih relevan bagi penjadwal.</p>
  <h4>Poin bahasan</h4><p><em>Total backlog</em> (semua WO terbuka termasuk tunggu part/izin); <em>ready backlog</em> (hanya WO berstatus `READY` lengkap); satuan *crew-weeks* jauh lebih bermakna daripada jumlah tiket.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Ready Backlog (crew-weeks)} = \dfrac{\text{Total Jam Estimasi WO Siap}}{\text{Kapasitas Jam Bersih Regu per Minggu}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pisahkan WO siap dari WO tertahan → jumlahkan estimasi jam per disiplin → bagi dengan kapasitas bersih mingguan disiplin terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (Innovapptive 2026): 1.232 jam kerja siap dibagi 560 jam/minggu menghasilkan **2,2 minggu-kru** (sehat dalam rentang SMRP 2–4 minggu-kru), sementara total backlog mencapai 6,5 minggu-kru. Latihan: hitung untuk disiplin listrik (160 jam/mgg).</p>
  <h4>Batas Cakupan</h4><p>Definisi operasional pengelolaan status backlog mengikuti Buku 26 dan Buku 24.</p>
  <h4>Keterkaitan</h4><p>Mencegah pengosongan jadwal minggu depan akibat kekurangan pekerjaan siap. Sumber: [S4] Innovapptive / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan backlog sebagai '120 tiket' tanpa membedakan apakah itu 120 tugas 15 menit atau 120 overhaul 20 jam.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan Rentang Sehat Backlog (2–4 Crew-Weeks)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti bisnis ketika angka *ready backlog* terlalu rendah atau terlalu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tindakan manajemen saat backlog jatuh di bawah 2 minggu-kru atau melampaui 4 minggu-kru.</p>
  <h4>Poin bahasan</h4><p>Di bawah 2 minggu (jadwal mudah kosong, perencanaan terlalu lambat, atau kelebihan tenaga kerja); di atas 4 minggu (pekerjaan menua, kapasitas kurang, atau tiket usang tidak dibersihkan).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Backlog band</em>: rentang acuan SMRP 2–4 *crew-weeks* untuk pekerjaan terencana siap dieksekusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan korektif: `<2 minggu` → percepat perencanaan/cek potensi overstaff; `>4 minggu` → bersihkan duplikat, tinjau prioritas, atau evaluasi lembur/kontraktor sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanik memiliki *ready backlog* 5,8 minggu-kru; peninjauan mengungkap 1,5 minggu-kru di antaranya adalah tiket duplikat lama yang belum ditutup. Latihan: tentukan aksi tepat untuk 3 level backlog (0,9; 2,8; 7,2 minggu-kru).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perekrutan permanen HRD.</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan kapasitas dan permintaan bersama Bab 6D. Sumber: [S4] Innovapptive / SMRP (2026); [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap backlog nol (0 minggu) sebagai kondisi paling ideal padahal menandakan tim perencanaan tak punya penyangga jadwal.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Umur Backlog (Backlog Aging)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pekerjaan penting yang terus terpinggirkan dan terancam berubah menjadi kerusakan darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan backlog berdasarkan usia tiket (`0–30`, `31–60`, `61–90`, `>90 hari`).</p>
  <h4>Poin bahasan</h4><p>Pengelompokan umur per kelas prioritas (`P2/P3/P4`); bahaya tumpukan tiket `>90 hari` yang hilang kepercayaan operator.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Aging distribution</em>: persentase total jam backlog yang berusia melampaui 60 dan 90 hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ritual bulanan: tinjau seluruh WO berusia $>60$ hari; eksekusi bila risiko meningkat, atau tutup dengan alasan jelas bila tidak lagi relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 18 tiket kebocoran ringan berusia >90 hari ternyata merupakan penyebab turunnya moral pelaporan operator; pembersihan dan penjadwalan ulang memulihkan kepercayaan tim. Latihan: petakan tabel 10 WO ke 4 kelompok umur.</p>
  <h4>Batas Cakupan</h4><p>Alur persetujuan penutupan tiket ada di Buku 24 Bab 8E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengukuran volume backlog Bab 7A. Sumber: [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau total angka backlog tanpa pernah mengecek ada tidaknya tiket kritis berusia 6 bulan.</p>
  </details>
  <details>
  <summary><h3>D. Melacak Backlog per Disiplin dan Area Kritis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah rata-rata pabrik menutupi kemacetan parah di satu keahlian tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah angka backlog ke masing-masing disiplin (`MEC`, `ELE`, `INS`).</p>
  <h4>Poin bahasan</h4><p>Disiplin spesialis (misal instrumentasi) sering menumpuk saat angka rata-rata seluruh bengkel tampak sehat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Segmentasi backlog</em>: pemecahan total jam kerja tertunda berdasarkan disiplin (mekanik, listrik, instrumen) dan kelas kekritisan aset (A/B/C), dinyatakan dalam satuan minggu-kru per kelompok keahlian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pelaporan: jangan pernah hanya menampilkan 1 angka backlog gabungan pabrik; selalu tampilkan rincian per disiplin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rata-rata pabrik tampak ideal di 3,1 minggu-kru, tetapi rincian menunjukkan mekanik 1,8 sedangkan instrumentasi 6,4 minggu-kru. Latihan: buat rekomendasi penyeimbangan dari data 3 disiplin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelatihan *multi-skilling* penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengambilan keputusan alih daya sementara atau lembur terarah. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan tambah staf mekanik padahal penumpukan backlog berada di regu listrik.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan Tren Backlog untuk Mendeteksi Ketidakseimbangan Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lonjakan musiman sesaat dari kekurangan kapasitas struktural permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva tren *total backlog* 12 minggu untuk melihat apakah laju masuk melebihi laju selesai.</p>
  <h4>Poin bahasan</h4><p>Laju pertumbuhan: `Net Backlog Change = Jam Masuk Baru − Jam Selesai`. Pertumbuhan konsisten $>8$ minggu beruntun menandakan kekurangan kapasitas atau kerusakan berulang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kemiringan tren backlog</em> ($\Delta B/\Delta t$): laju perubahan backlog siap-eksekusi per minggu (minggu-kru/minggu); nilai positif persisten menandakan defisit kapasitas kru atau hambatan perencanaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi bulanan: bandingkan kurva *total backlog* terhadap *ready backlog*; bila *total* naik tajam sementara *ready* tetap datar, berarti hambatan ada di perencanaan/pengadaan (bukan eksekusi!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: grafik 10 minggu memperlihatkan *total backlog* melonjak karena 40 WO tertahan di status `WAITING_PARTS`. Latihan: tafsirkan 3 pola kombinasi tren *total* vs *ready*.</p>
  <h4>Batas Cakupan</h4><p>Integrasi pengadaan suku cadang dibahas di Buku 24 Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum membahas proporsi kerja terencana vs darurat Bab 8. Sumber: [S4] Innovapptive / SMRP (2026); [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menambah lembur eksekusi saat hambatan sebenarnya adalah tertahannya pekerjaan di meja pembeli suku cadang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Pekerjaan Terencana vs Darurat (PMP & Reactive Ratio)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantau pergeseran organisasi dari budaya 'pemadam kebakaran' menuju perawatan proaktif yang terkendali.</p>
  <details>
  <summary><h3>A. Planned Maintenance Percentage (PMP) dan Tolok Ukur SMRP</h3></summary>
  <p><strong>Catatan:</strong> Mengukur porsi jam kerja yang benar-benar direncanakan sebelum dieksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PMP dan membandingkannya dengan ambang kesehatan organisasi.</p>
  <h4>Poin bahasan</h4><p>Definisi jam kerja terencana (PM + PdM + korektif terencana yang sudah diplan) terhadap total jam kerja perawatan; tolok ukur SMRP: kelas dunia $\ge 85\%$, memadai 70–84%, reaktif $<70\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{PMP} = \dfrac{\text{Jam Perawatan Terencana}}{\text{Total Jam Perawatan}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pastikan kode WO memisahkan `PM`/`PdM`/`CM-Terencana` dari `EM`/`CM-Darurat` sebelum menghitung rasio bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 1.000 jam kerja bulan ini, 780 jam merupakan pekerjaan terencana sehingga $\text{PMP} = 78{,}0\%$ (kategori memadai, masih perlu naik menuju target $\ge 85\%$). Latihan: hitung PMP untuk dua bulan berturut-turut dan tafsirkan arahnya.</p>
  <h4>Batas Cakupan</h4><p>Penguatan proses perencanaan dibahas di Buku 24 dan Buku 26.</p>
  <h4>Keterkaitan</h4><p>Indikator utama yang menentukan keberhasilan indikator *lagging* biaya dan OEE. Sumber: [S5] eWorkOrders / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pekerjaan yang selesai pada jam kerja normal (bukan lembur) sebagai pekerjaan terencana.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Kerja Reaktif/Darurat (Emergency Work Order Rate)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur langsung porsi beban 'pemadaman kebakaran' yang merusak jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak persentase jam dan biaya yang diserap oleh gangguan mendadak.</p>
  <h4>Poin bahasan</h4><p>Target industri sehat umumnya $<10\%$–$15\%$; biaya per jam perbaikan darurat jauh lebih mahal akibat kirim kilat, lembur, dan downtime mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Reactive (\%)} = \dfrac{\text{Jam Kerja Reaktif/Darurat}}{\text{Total Jam Perawatan}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi bulanan: pasangkan angka rasio darurat dengan daftar 3 aset penyumbang jam darurat terbesar bulan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 90 jam darurat dari 1.200 total jam menghasilkan rasio reaktif $7{,}5\%$ (berada di bawah ambang sehat 10%). Latihan: identifikasi dampak jika satu overhaul darurat 80 jam terjadi bulan depan.</p>
  <h4>Batas Cakupan</h4><p>Rujukan definisi kelas WO ada di Buku 24 Bab 4D.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan PMP Bab 8A dan *break-in work* Bab 6C. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mengganti label tiket darurat menjadi `CM` biasa agar angka *Emergency Work Order* tampak nol di laporan direksi.</p>
  </details>
  <details>
  <summary><h3>C. PM Compliance Rate dan Aturan Jendela ±10%</h3></summary>
  <p><strong>Catatan:</strong> Merangkum metrik kepatuhan PM dari Buku 23 sebagai bagian dari skor KPI terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kepatuhan PM dengan aturan jendela waktu yang konsisten di laporan bulanan.</p>
  <h4>Poin bahasan</h4><p>Tolok ukur SMRP: $\ge 90\%$ seluruh aset, $\ge 95\%$ aset kritis A, risiko efektivitas $<80\%$; aturan jendela $\pm 10\%$ interval (bulanan $\pm 3$ hari, kuartalan $\pm 9$ hari).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{PM Compliance} = (\text{PM Selesai dalam Jendela}/\text{PM Terjadwal})\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan terpisah kepatuhan aset kelas A vs kelas B/C agar kegagalan pada mesin kritis tidak tenggelam dalam rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 40 PM bulanan, 37 selesai dalam $\pm 3$ hari sehingga kepatuhan $92{,}5\%$. Latihan: hitung kepatuhan aset A (12/14) dibandingkan keseluruhan.</p>
  <h4>Batas Cakupan</h4><p>Detail pengelolaan tugas dan penundaan PM dibahas penuh di Buku 23 Bab 12.</p>
  <h4>Keterkaitan</h4><p>Indikator *leading* pertama yang wajib diperbaiki sebelum menganalisis OEE atau MTBF. Sumber: [S5] eWorkOrders / SMRP (2026); [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menghitung PM yang terlambat dua minggu sebagai patuh selama selesai di bulan kalender yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Tingkat Lembur (Overtime %) dan Pengulangan Kerja (Rework %)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap gejala tersembunyi kelelahan kru dan penurunan mutu pengerjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memantau rasio jam lembur dan tiket pengulangan akibat perbaikan sebelumnya gagal.</p>
  <h4>Poin bahasan</h4><p>Target lembur sehat $\le 5\%$ (Innovapptive/SMRP); *rework* ideal mendekati $0\%$ (biasanya ditandai bila aset gagal lagi mode sama dalam 7–30 hari pasca-perbaikan).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Overtime (\%)} = (\text{Jam Lembur}/\text{Total Jam Kerja})\times 100\%$; $\text{Rework (\%)} = (\text{WO Pengulangan}/\text{Total WO Selesai})\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau seluruh tiket berlabel `REWORK` tiap bulan sebagai sinyal perlunya perbaikan SOP, pelatihan, atau kualitas suku cadang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 68 jam lembur dari 1.200 jam kerja ($5{,}7\%$) beriringan dengan 4 tiket *rework* menunjukkan tekanan waktu mulai merusak mutu pemasangan. Latihan: usulkan indikator ambang peringatan untuk kedua metrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis teknis akar kegagalan (rumpun FMEA).</p>
  <h4>Keterkaitan</h4><p>Melengkapi gambaran kesehatan eksekusi Bab 5–8. Sumber: [S4] Innovapptive / SMRP (2026); [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap lembur tinggi sebagai bukti loyalitas tim alih-alih gejala perencanaan yang rapuh.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Keseimbangan Portofolio Strategi Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan organisasi bergerak menuju komposisi proaktif yang sehat tanpa terjebak over-maintenance.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menampilkan distribusi persentase jam kerja antara PM, PdM, korektif terencana, dan darurat.</p>
  <h4>Poin bahasan</h4><p>Pergeseran bertahap: menurunkan reaktif mendadak dengan memperkuat perencanaan, inspeksi kondisi, dan PM tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Strategy mix chart</em>: diagram batang tumpuk 100% bulanan menunjukkan komposisi `PM + PdM + Planned CM + Reactive EM`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan grafik ini di rapat triwulanan manajemen untuk membuktikan manfaat investasi keandalan dalam menurunkan porsi darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 12 bulan, porsi `Reactive EM` turun dari 35% ke 12% sementara `Planned CM` dan `PdM` naik proporsional. Latihan: susun grafik komposisi untuk 3 kuartal simulasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu rasio ideal kaku untuk seluruh jenis industri.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok metrik manajemen kerja (Bab 5–8) menuju OEE Bab 9. Sumber: [S5] eWorkOrders / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Memaksa seluruh pabrik memakai satu target rasio PM 20% / PdM 50% kaku tanpa melihat konteks aset dan usia pabrik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: OEE (Overall Equipment Effectiveness): Konsep dan Formula</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan metrik efektivitas peralatan menyeluruh ala Seiichi Nakajima (TPM) dalam kerangka perawatan dan kapasitas produksi.</p>
  <details>
  <summary><h3>A. Tiga Faktor OEE: Availability, Performance, dan Quality</h3></summary>
  <p><strong>Catatan:</strong> Memecah efektivitas mesin menjadi tiga komponen yang menunjuk sumber kehilangan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung OEE dari tiga rasio komponen dan menjelaskan mengapa versi tiga faktor wajib dilaporkan dibanding pintasan satu baris.</p>
  <h4>Poin bahasan</h4><p>Availability ($A$), Performance ($P$), Quality ($Q$); sifat perkalian yang membuat tiga angka baik (90%) tetap menghasilkan OEE 72,9%.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{OEE} = A \times P \times Q$; $A = \text{Run Time}/\text{Planned Production Time}$; $P = (\text{Ideal Cycle Time}\times \text{Total Count})/\text{Run Time}$; $Q = \text{Good Count}/\text{Total Count}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan *Planned Production Time*; (2) kurangi henti tak terencana & *changeover* → *Run Time*; (3) hitung $A$, $P$, $Q$; (4) kalikan ketiga faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (OpenMES 2026): shift 480 menit − 30 menit henti terencana = 450 menit *Planned Production Time*; dikurangi 45 menit henti tak terencana = 405 menit *Run Time* ($A=90{,}0\%$); dengan $P=86{,}4\%$ dan $Q=97{,}0\%$, maka $\text{OEE}=0{,}90\times 0{,}864\times 0{,}97=75{,}4\%$. Latihan: hitung OEE untuk shift 450 menit dengan $A=92\%, P=90\%, Q=98\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen shift produksi atau penjadwalan operator.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi analisis Six Big Losses Bab 10 dan TEEP Bab 11. Sumber: [S6] OpenMES (2026); [S7] OEE.com.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya rumus pintas $(\text{Good Count}\times \text{Ideal Cycle Time})/\text{PPT}$ sehingga penyebab kehilangan tidak tampak.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Planned Production Time Secara Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Mencegah manipulasi angka OEE melalui pemindahan henti tak terencana ke kategori terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan *planned stops* sah (istirahat resmi, PM terjadwal, rapat shift, tak ada pesanan) dari *unplanned stops*.</p>
  <h4>Poin bahasan</h4><p>Shift length vs Planned Production Time; larangan memasukkan *changeover* berulang atau kerusakan kecil sebagai pengurang penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{PPT} = \text{Waktu Shift Total} - \text{Henti Terencana Resmi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kunci: dokumentasikan daftar *planned stops* bersama produksi dan perawatan serta kunci kategorinya di sistem pelaporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti cetakan (*changeover*) 40 menit adalah *Availability Loss* di dalam OEE (bukan *planned stop* yang boleh dikeluarkan dari penyebut). Latihan: klasifikasikan 6 aktivitas shift ke *Planned* vs *Loss*.</p>
  <h4>Batas Cakupan</h4><p>Pemanfaatan seluruh waktu kalender 24/7 dibahas pada TEEP Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjaga kejujuran angka *Availability* pada Bab 9A. Sumber: [S6] OpenMES (2026); [S7] OEE.com.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan waktu *changeover* dari penyebut agar angka OEE terlihat melompat tinggi tanpa perbaikan nyata.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Performance dengan Ideal Cycle Time yang Jujur</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan terbesar OEE akibat memilih kecepatan standar yang terlalu longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan *ideal cycle time* per produk berdasarkan kecepatan tercepat yang andal dicapai mesin.</p>
  <h4>Poin bahasan</h4><p>Perbedaan *design/nameplate speed*, *best demonstrated cycle time*, dan *target standard speed*; larangan memakai kecepatan rata-rata masa lalu sebagai ideal (memicu $P > 100\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>$P = \dfrac{\text{Ideal Cycle Time} \times \text{Total Count}}{\text{Run Time}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kewajaran: bila nilai $P$ sering menembus $>100\%$, segera periksa kembali apakah *ideal cycle time* terlalu lambat atau *count* terhitung ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin mengisi 1 botol setiap 0,5 detik secara andal (120 botol/menit); jika *run time* 400 menit dan output 43.200 botol, maka $P=(0{,}5/60\times 43.200)/400 = 90{,}0\%$. Latihan: diagnosis penyebab ketika $P=108\%$.</p>
  <h4>Batas Cakupan</h4><p>Pengendalian kecepatan proses teknis mesin berada di bidang produksi/otomasi.</p>
  <h4>Keterkaitan</h4><p>Menopang identifikasi *minor stops* dan *reduced speed* Bab 10. Sumber: [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai angka kecepatan rata-rata tahun lalu sebagai *ideal cycle time* sehingga kerugian kecepatan tersembunyi.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Faktor Quality dan Memisahkan Rework</h3></summary>
  <p><strong>Catatan:</strong> Menjamin produk cacat awal startup maupun reject proses tetap terhitung jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan baik produk *scrap* maupun *rework* ke dalam pengurang *Quality* (*First Pass Yield*).</p>
  <h4>Poin bahasan</h4><p>Definisi *Good Count* (lulus spesifikasi pada percobaan pertama); *Total Count* (semua unit masuk termasuk cacat startup).</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = \dfrac{\text{Good Count First Pass}}{\text{Total Count}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan: unit yang harus dikerjakan ulang tetap dihitung sebagai cacat pada putaran pertama karena telah memakan waktu mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 1.000 unit diproduksi, 950 langsung baik, 30 *rework*, dan 20 *scrap* → $Q = 950/1.000 = 95{,}0\%$. Latihan: hitung dampak terhadap OEE bila *rework* salah dimasukkan ke *Good Count*.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengendalian kualitas statistik (SPC/Six Sigma) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tiga komponen OEE sebelum pemetaan Six Big Losses Bab 10. Sumber: [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka *Quality* 97% sudah sangat bagus padahal standar referensi TPM Nakajima mendekati 99,9%.</p>
  </details>
  <details>
  <summary><h3>E. Memahami Angka World-Class OEE 85% Secara Kontekstual</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan rujukan historis Seiichi Nakajima (TPM) secara tepat sebagai arah perbaikan, bukan target paksa instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pita OEE pabrik (`<65%`, `65–85%`, `>=85%`) terhadap karakter prosesnya.</p>
  <h4>Poin bahasan</h4><p>Rujukan Nakajima (manufaktur diskrit): $A=90\%$, $P=95\%$, $Q=99{,}9\% \implies \text{OEE} \approx 85\%$; perbedaan industri proses kontinyu vs *high-mix changeover*.</p>
  <h4>Definisi &amp; notasi</h4><p><em>OEE target bands</em>: `<65%` (ruang perbaikan besar), `65–85%` (cukup baik), `>=85%` (kelas dunia — periksa ulang kejujuran *ideal cycle time*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip OEE.com: tetapkan target bertahap 3–4 bulanan dari *baseline* pabrik sendiri alih-alih melompat memaksa 85% dari 42%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini dengan 10 pergantian varian produk per hari wajar memiliki *Availability* lebih rendah daripada lini satu produk 24 jam. Latihan: rumuskan target OEE 3 kuartal bertahap untuk lini dengan baseline 56%.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu angka OEE universal wajib untuk semua industri.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penetapan target realistis Bab 14. Sumber: [S7] OEE.com; [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan skor OEE dua pabrik berbeda jenis produk atau berbeda aturan definisi *planned stop*.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Six Big Losses dan Tanggung Jawab Perawatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan angka OEE yang turun dengan enam akar kategori kerugian agar perawatan fokus pada masalah yang paling relevan.</p>
  <details>
  <summary><h3>A. Pemetaan Six Big Losses ke Availability, Performance, dan Quality</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan setiap kerugian lantai pabrik langsung ke salah satu faktor OEE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan enam kerugian utama Nakajima ke faktor penyebab dan departemen pemilik utamanya.</p>
  <h4>Poin bahasan</h4><p>Availability Loss (1. *Equipment failure/breakdowns*, 2. *Setup &amp; adjustments*); Performance Loss (3. *Idling &amp; minor stops*, 4. *Reduced speed*); Quality Loss (5. *Process defects*, 6. *Reduced yield/startup*).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Six Big Losses</em>: kerangka klasifikasi TPM untuk mengubah skor OEE agregat menjadi daftar aksi spesifik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: petakan setiap menit hilang dan setiap unit cacat ke satu dari enam kotak kerugian tanpa tumpukan ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: patahnya poros penggerak masuk kotak *Equipment Failure* (Availability), sedangkan macet sesaat 20 detik masuk *Idling &amp; Minor Stops* (Performance). Latihan: petakan 8 kejadian lapangan ke 6 kategori.</p>
  <h4>Batas Cakupan</h4><p>Solusi mekanik perbaikan poros berada di bidang Elemen Mesin/FMEA.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil perhitungan Bab 9 ke prioritas kerja perawatan. Sumber: [S6] OpenMES (2026); [S7] OEE.com.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya kotak nomor 1 (*breakdowns*) yang berkaitan dengan perawatan sementara *minor stops* dan *reduced speed* diabaikan.</p>
  </details>
  <details>
  <summary><h3>B. Melacak Idling dan Minor Stops (Pengganggu Tersembunyi)</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap besarnya kehilangan kapasitas dari henti singkat berulang yang jarang tercatat di WO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan *minor stop* (<5 menit) dari *breakdown* besar dan mengukur dampak kumulatifnya.</p>
  <h4>Poin bahasan</h4><p>Sensor kotor, selip sabuk sesaat, produk tersangkut; sering diatasi operator dengan tombol reset sehingga tak pernah masuk ke CMMS.</p>
  <h4>Definisi &amp; notasi</h4><p>Total kehilangan minor stop $= \sum t_{\text{mikro}}$ dalam satu shift (sering mencapai 10–15% waktu jalan!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: buat log pencatatan sederhana 1 minggu (hitung *tally* frekuensi reset per shift) pada mesin bottleneck sebelum memutuskan perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 45 henti singkat rata-rata 1,5 menit per shift tampak sepele namun menghilangkan 67,5 menit kapasitas setiap hari. Latihan: hitung total menit hilang per bulan dari 30 reset harian berdurasi 2 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modifikasi otomasi PLC penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa $P$ di OEE turun meski MTBF tercatat sangat bagus. Sumber: [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Mencatat seluruh *minor stop* sebagai nol masalah hanya karena tidak memerlukan perbaikan teknisi.</p>
  </details>
  <details>
  <summary><h3>C. Reduced Speed Loss Akibat Degradasi Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana mesin yang sengaja 'diperlambat' menyembunyikan masalah keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pengurangan kecepatan operasi yang dipicu getaran berlebih, panas, atau keausan komponen.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara kecepatan lambat akibat kualitas bahan baku vs akibat keterbatasan mesin (misal operator menurunkan RPM 15% agar bantalan tidak berbunyi).</p>
  <h4>Definisi &amp; notasi</h4><p>Loss kecepatan (menit setara) $= \text{Run Time} - (\text{Ideal Cycle Time}\times \text{Total Count})$ (setelah dikurangi *minor stops*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: wawancarai operator mengapa mesin tidak berjalan di *ideal speed*; ubah keterbatasan mekanis tersebut menjadi tiket perbaikan terencana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini pengemasan dijalankan 80% kecepatan karena rol panduan aus sehingga tiap jam kehilangan 12 menit kapasitas tersembunyi. Latihan: hitung ekuivalen menit hilang per shift 400 menit pada kecepatan 85%.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran getaran diagnostik dirujuk ke rumpun PDM (Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan manfaat perbaikan keandalan bagi peningkatan *Performance* OEE. Sumber: [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerima kecepatan operasi lebih lambat sebagai 'standar baru' alih-alih memperbaiki keausan mesinnya.</p>
  </details>
  <details>
  <summary><h3>D. Kontribusi Perawatan Terhadap Startup Loss dan Cacat Proses</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran kalibrasi, *alignment*, dan kualitas PM dalam menjaga mutu produk pasca-perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memantau lonjakan scrap pada 1 jam pertama setelah PM besar atau *changeover*.</p>
  <h4>Poin bahasan</h4><p>Ketidakstabilan suhu/tekanan pasca-shutdown; *alignment* rol tidak presisi; kebocoran katup kontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator sederhana: bandingkan rasio cacat *first hour post-PM* terhadap rata-rata jam normal produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan: tambahkan langkah *verifikasi startup &amp; parameter kunci* pada akhir job plan PM mesin bottleneck.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemanasan awal *die* yang terlalu singkat pasca-PM menyebabkan 40 unit pertama cacat; penyesuaian prosedur *return-to-service* memangkas kehilangan itu separuhnya. Latihan: buat checklist serah terima pasca-PM 4 butir.</p>
  <h4>Batas Cakupan</h4><p>Rincian prosedur PM dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas kerja perawatan dengan faktor $Q$ pada OEE. Sumber: [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan mesin segera setelah baut terakhir dikencangkan tanpa mengecek kestabilan parameter kualitas produk.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah Six Big Losses Menjadi Diagram Pareto Aksi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan prioritas serangan perbaikan yang paling berdampak terhadap kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah data kerugian menit dari keenam kategori menjadi grafik Pareto satu halaman.</p>
  <h4>Poin bahasan</h4><p>Satuan bersama (*lost minutes* atau *lost units*); pemilihan 1–2 kontributor teratas untuk proyek perbaikan 90 hari.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Diagram Pareto kerugian</em>: pengurutan kategori <em>Six Big Losses</em> dari penyumbang <em>fully productive time lost</em> terbesar ke terkecil (jam/bulan dan % kumulatif) untuk menentukan fokus perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi kerugian ke *fully productive time lost* sehingga kerugian *Availability, Performance, dan Quality* dapat dibandingkan adil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada satu lini, *equipment failure* menghabiskan 120 menit/shift, *changeover* 60 menit, *minor stops* 45 menit, *speed* 20 menit, *scrap* 15 menit → fokus utama jelas pada *equipment failure* terlebih dahulu. Latihan: susun urutan Pareto 6 kerugian.</p>
  <h4>Batas Cakupan</h4><p>Alat analisis akar masalah (5 Why/fishbone) dirujuk ke Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 menuju konsep pemanfaatan kalender penuh TEEP Bab 11. Sumber: [S7] OEE.com; [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan sepuluh proyek kecil sekaligus di semua kategori sehingga tidak satu pun selesai tuntas.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: TEEP (Total Effective Equipment Performance) dan Hidden Factory</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas sudut pandang dari waktu terjadwal (OEE) ke seluruh waktu kalender 24/7 untuk melihat cadangan kapasitas pabrik.</p>
  <details>
  <summary><h3>A. Formula TEEP dan Hubungannya dengan OEE</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efektivitas pemanfaatan aset terhadap total waktu kalender penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung *Loading (Utilization)* dan TEEP serta menjelaskan perbedaannya dari OEE.</p>
  <h4>Poin bahasan</h4><p>Total kalender 24 jam × 7 hari (8.760 jam/tahun); *Loading* = *Planned Production Time / All Calendar Time*.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TEEP} = \text{OEE} \times \dfrac{\text{Planned Production Time}}{\text{All Calendar Time}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung OEE dulu → hitung rasio jadwal produksi terhadap jam kalender penuh → kalikan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini berjalan 1 shift (40 jam/minggu dari 168 jam kalender → *Loading* $23{,}8\%$) dengan $\text{OEE}=75\%$ menghasilkan $\text{TEEP}=0{,}75\times 0{,}238=17{,}9\%$. Latihan: hitung TEEP untuk pabrik 2 shift (80 jam/mgg) dengan OEE 70%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keputusan investasi pembangunan pabrik baru.</p>
  <h4>Keterkaitan</h4><p>Melengkapi indikator OEE Bab 9 untuk kebutuhan perencanaan kapasitas manajemen. Sumber: [S2] ReliaMag; [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Menghukum tim perawatan karena angka TEEP rendah padahal pabrik memang hanya beroperasi 1 shift karena keterbatasan permintaan pasar.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Hidden Factory: Menemukan Kapasitas Tanpa Beli Mesin Baru</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan berapa banyak jam produktif yang dapat dibuka hanya dengan memangkas kerugian OEE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan tambahan output tahunan jika OEE dinaikkan 5–10 poin persentase.</p>
  <h4>Poin bahasan</h4><p>Kapasitas tersembunyi di balik henti tak terencana, *minor stops*, *speed loss*, dan *rework*.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahan output relatif $= (\text{OEE}_{\text{baru}} - \text{OEE}_{\text{lama}})/\text{OEE}_{\text{lama}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung output aktual sekarang → proyeksikan output pada target OEE baru → bandingkan biaya perbaikan keandalan terhadap harga beli mesin tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan OEE dari 60% ke 72% pada lini penuh membuka tambahan kapasitas produksi sebesar **20%** ($12/60$) tanpa membeli satu mesin baru pun. Latihan: hitung kenaikan output dari OEE 55% ke 66%.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi NPV belanja modal penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen bisnis kuat saat mengajukan anggaran PM/keandalan ke pimpinan. Sumber: [S7] OEE.com.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengusulkan pembelian mesin kedua saat mesin pertama masih berada di OEE 50%.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Menggunakan OEE vs TEEP dalam Rapat Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan pilihan indikator dengan audiens dan keputusan yang sedang dibahas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih OEE untuk rapat operasi/perawatan dan TEEP untuk rapat ekspansi kapasitas.</p>
  <h4>Poin bahasan</h4><p>OEE menjawab 'seberapa baik kami menjalankan waktu yang dijadwalkan?'; TEEP menjawab 'berapa potensi total jika kami menambah shift atau pasar bertumbuh?'.</p>
  <h4>Definisi &amp; notasi</h4><p><em>OEE</em>: efektivitas selama waktu produksi terencana (<em>Planned Production Time</em>); <em>TEEP</em>: efektivitas terhadap seluruh waktu kalender 168 jam/minggu; selisih keduanya mencerminkan porsi <em>Schedule Loss</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan presentasi: gunakan **OEE** untuk evaluasi kinerja harian/bulanan tim; gunakan **TEEP** hanya pada tinjauan kapasitas strategis tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pabrik yang hampir penuh 24/7, selisih antara OEE dan TEEP sangat tipis sehingga setiap 1% kenaikan OEE langsung berarti tambahan penjualan. Latihan: tentukan metrik yang tepat untuk 4 pertanyaan direksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi pemasaran atau peramalan permintaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 ke desain dashboard eksekutif Bab 17. Sumber: [S6] OpenMES (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan angka TEEP dan OEE di satu slide tanpa memberi label penyebut waktunya.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Perhitungan OEE di Mesin Non-Bottleneck</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan fokus pengukuran ke aset yang benar-benar menentukan laju output seluruh pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprioritaskan pengukuran OEE/TEEP hanya pada *constraint machine* atau lini utama.</p>
  <h4>Poin bahasan</h4><p>Risiko beban pencatatan berlebih jika semua mesin pendukung kecil diukur OEE; keterkaitan dengan prinsip kendala (*bottleneck*).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Aset bottleneck (constraint)</em>: unit tunggal atau stasiun kerja berkapasitas paling sempit yang membatasi laju output seluruh lini produksi (unit/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: identifikasi 1–3 mesin pembatas output (*drum/constraint*) → ukur OEE lengkap di sana → pantau mesin pendukung cukup dengan MTBF/MTTR/PM compliance.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 80 mesin pabrik, memfokuskan pengukuran OEE penuh pada 2 lini pengemasan utama menghasilkan visibilitas kapasitas tanpa membebani operator. Latihan: pilih aset tepat untuk diukur OEE dari diagram aliran 4 mesin.</p>
  <h4>Batas Cakupan</h4><p>Teori *Theory of Constraints* penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjaga efisiensi sistem pelaporan Bab 17. Sumber: [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Memaksa seluruh mesin bor kecil yang hanya dipakai 2 jam sehari memiliki laporan OEE harian.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Perhitungan Terpadu OEE dan TEEP Satu Minggu</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi konsistensi seluruh angka waktu dari 168 jam kalender hingga menit produktif bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun neraca waktu penuh (*waterfall*) yang menyeimbangkan total jam kalender hingga output baik.</p>
  <h4>Poin bahasan</h4><p>Total kalender → Tidak dijadwalkan → *Planned stops* → *Availability loss* → *Performance loss* → *Quality loss* → *Fully Productive Time*.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Neraca waktu kalender mingguan</em>: penguraian lengkap 168 jam menjadi blok <em>Unscheduled Time</em>, <em>Downtime Loss</em>, <em>Speed Loss</em>, <em>Quality Loss</em>, dan <em>Fully Productive Time</em> (jam dan %).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek akhir: jumlah seluruh blok kerugian ditambah *Fully Productive Time* wajib sama dengan 100% total jam kalender (168 jam/mgg).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 168 jam − 48 jam tak dijadwalkan = 120 jam PPT; setelah kehilangan $A=12$ jam, $P=10{,}8$ jam, dan $Q=2{,}9$ jam tersisa $94{,}3$ jam produktif bersih ($	ext{OEE}=78{,}6\%, 	ext{TEEP}=56{,}1\%$). Latihan: susun neraca waktu untuk minggu dengan 10 jam PM terjadwal.</p>
  <h4>Batas Cakupan</h4><p>Analisis keuangan margin kontribusi per jam berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok metrik OEE/TEEP (Bab 9–11). Sumber: [S6] OpenMES (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menghitung persen tiap kerugian terpisah sehingga total penjumlahan melebihi 100%.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: KPI Biaya Perawatan dan Nilai Aset (MC/RAV & Unit Cost)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan metrik finansial ringkas untuk mengevaluasi efisiensi belanja perawatan relatif terhadap ukuran aset pabrik.</p>
  <details>
  <summary><h3>A. Maintenance Cost as % of Replacement Asset Value (MC/RAV)</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan pengeluaran perawatan agar pabrik berukuran berbeda dapat dibandingkan secara wajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung MC/RAV dan memahami batasannya sebagai indikator strategis tahunan.</p>
  <h4>Poin bahasan</h4><p>Pengeluaran perawatan tahunan (tenaga kerja, material, kontraktor, overhead perawatan) dibagi nilai penggantian aset (*Replacement Asset Value*, bukan nilai buku terdepresiasi!).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MC/RAV (\%)} = \dfrac{\text{Biaya Perawatan Tahunan}}{\text{Total Nilai Penggantian Aset (RAV)}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolok ukur SMRP (eWorkOrders 2026): kelas terbaik umumnya $<3\%$ (kuartil atas 0,7–3,6% tergantung industri), matang 2–3%, reaktif berat 4–6%+.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik dengan RAV Rp500 miliar dan biaya perawatan Rp14 miliar/tahun mencatat $\text{MC/RAV} = 2{,}8\%$ (berada di kisaran matang). Latihan: hitung MC/RAV bila RAV naik 10% karena inflasi harga mesin.</p>
  <h4>Batas Cakupan</h4><p>Metode valuasi asuransi atau depresiasi akuntansi penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator eksekutif utama pada Bab 17. Sumber: [S5] eWorkOrders / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai buku akuntansi yang sudah mendekati nol untuk mesin tua sehingga MC/RAV tampak melonjak ekstrem palsu.</p>
  </details>
  <details>
  <summary><h3>B. Stocked MRO Inventory Value as % of RAV</h3></summary>
  <p><strong>Catatan:</strong> Memantau keseimbangan modal kerja yang tertanam di rak suku cadang perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio nilai persediaan MRO terhadap RAV bersama tingkat ketersediaan layanan (*service level*).</p>
  <h4>Poin bahasan</h4><p>Nilai stok aktif (pisahkan suku cadang asuransi kritis *insurance spares* jika perlu) dibagi total RAV.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MRO/RAV (\%)} = (\text{Nilai Persediaan MRO}/\text{RAV})\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau rasio ini tiap tahun bersama metrik `WAIT-PART` MTTR (Bab 3C) agar pengurangan stok tidak memicu lonjakan downtime.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik memangkas stok MRO hingga rasio turun drastis, namun berakibat *stockout* bantalan kritis yang menghentikan lini 3 hari. Latihan: tafsirkan hubungan kedua metrik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Optimasi rantai pasok gudang penuh di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi efisiensi biaya Bab 12A. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mengejar rasio MRO/RAV serendah mungkin tanpa melindungi suku cadang asuransi ber-lead time panjang.</p>
  </details>
  <details>
  <summary><h3>C. Maintenance Cost per Unit Output</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan belanja perawatan secara langsung dengan volume produksi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya perawatan per ton, liter, atau unit produk jadi untuk melacak efisiensi jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Perbandingan terhadap target anggaran; kewaspadaan terhadap efek penurunan volume produksi (biaya tetap dibagi output lebih kecil menaikkan angka per unit).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Unit Cost} = \dfrac{\text{Total Biaya Perawatan}}{\text{Total Unit Produk Baik}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tren 12 bulan bergulir untuk meredam dampak jadwal overhaul tahunan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: biaya perawatan Rp2 miliar/bulan dengan produksi 100.000 unit menghasilkan Rp20.000/unit. Latihan: hitung dampaknya saat volume produksi turun 20% sementara biaya tetap sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penetapan harga jual produk.</p>
  <h4>Keterkaitan</h4><p>Menjembatani bahasa perawatan dengan laporan keuangan pabrik. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menilai tim perawatan gagal hanya karena biaya/unit naik saat pasar lesu dan volume produksi dipangkas.</p>
  </details>
  <details>
  <summary><h3>D. Mencegah Pemotongan Biaya Buta (*Deferring Maintenance Trap*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya menaikkan kinerja biaya jangka pendek dengan menunda PM wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasangkan indikator biaya dengan indikator kondisi aset (PM compliance, backlog, MTBF) untuk mencegah manipulasi.</p>
  <h4>Poin bahasan</h4><p>Biaya yang terlihat 'hemat' tahun ini akibat menunda overhaul dapat muncul sebagai kegagalan besar berlipat ganda 12–24 bulan kemudian.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Perangkap penundaan perawatan</em> (<em>deferred maintenance trap</em>): penurunan semu biaya tahunan akibat pemangkasan PM atau penundaan perbaikan korektif yang menggeser risiko ke lonjakan kerusakan tahun berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keseimbangan (*paired metrics*): jangan pernah melapor `MC/RAV` tanpa didampingi `PMP`, `Ready Backlog`, dan `Unplanned Downtime %`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemangkasan anggaran PM sebesar 25% membuat biaya tahun ke-1 tampak turun, namun backlog menua dan kerusakan darurat meledak pada tahun ke-2. Latihan: pilih 3 pasangan metrik pengaman untuk mencegah pemotongan buta.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan nilai aset ISO 55001 jangka panjang dibahas pada Buku 42.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok KPI biaya sebelum masuk Bab 13 tentang benchmark dan target. Sumber: [S2] ReliaMag; [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Memberi bonus tahunan kepada manajer hanya berdasarkan penurunan anggaran perawatan tanpa memeriksa tren *backlog* dan keandalan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Empat Kuadran Biaya vs Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan metrik efisiensi belanja dan efektivitas output dalam satu tampilan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan posisi pabrik terhadap sumbu biaya (`MC/RAV`) dan sumbu keandalan (`Availability`/`OEE`).</p>
  <h4>Poin bahasan</h4><p>Kuadran: (1) Biaya rendah & keandalan tinggi (*world-class*); (2) Biaya tinggi & keandalan tinggi (*over-maintained*); (3) Biaya rendah & keandalan rendah (*under-maintained*); (4) Biaya tinggi & keandalan rendah (*reaktif krisis*).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Matriks empat kuadran biaya vs kinerja</em>: peta posisi pabrik dengan sumbu horizontal rasio <code>MC/RAV</code> (%) dan sumbu vertikal <em>Availability</em> (%) untuk membedakan operasi efisien dari boros atau berisiko.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan arah perbaikan sesuai posisi: dari kuadran 4 perbaiki disiplin perencanaan dulu; dari kuadran 2 jalankan PMO (Buku 23 Bab 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik dengan MC/RAV 5,2% dan Availability 88% berada di kuadran 4 sehingga prioritasnya menekan kerusakan darurat melalui stabilisasi PM. Latihan: petakan 3 skenario pabrik ke 4 kuadran.</p>
  <h4>Batas Cakupan</h4><p>Rujukan perbandingan biaya hanya berlaku untuk industri sejenis.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar penetapan target realistis Bab 13. Sumber: [S5] eWorkOrders / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Berusaha memangkas biaya dari kuadran 3 padahal aset justru sedang kekurangan perawatan dasar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Benchmark dan Penetapan Target Realistis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara memakai angka tolok ukur industri secara hati-hati dan menyusun target bertahap yang memotivasi tim.</p>
  <details>
  <summary><h3>A. Bahaya Benchmark Tanpa Verifikasi Sumber dan Konteks</h3></summary>
  <p><strong>Catatan:</strong> Melatih skeptisisme sehat terhadap angka 'standar industri' yang beredar bebas di blog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan angka tolok ukur bersumber resmi (SMRP/EN 15341) dari angka populer tanpa rujukan.</p>
  <h4>Poin bahasan</h4><p>Prinsip ReliaMag: laporkan angka benchmark hanya jika sumber standarnya jelas; selain itu perlakukan sebagai referensi ilustratif yang wajib divalidasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Benchmark hygiene</em>: catat nama standar/edisi, tahun publikasi, dan kategori industri di samping setiap angka perbandingan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: cek definisi rumus pembilang dan penyebut sebelum membandingkan angka pabrik Anda dengan tabel benchmark luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: angka ~85% OEE berakar dari studi TPM Nakajima untuk manufaktur diskrit, bukan hukum universal bagi pabrik kimia batch. Latihan: audit 4 klaim benchmark dan beri label 'terverifikasi standar' vs 'perlu cek konteks'.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim satu angka tunggal berlaku lintas semua sektor.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas target Bab 13B–C. Sumber: [S2] ReliaMag; [S7] OEE.com.</p>
  <h4>Kesalahan umum</h4><p>Menyalin angka benchmark dari infografis daring tanpa memeriksa definisi rumusnya.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Target Bertahap dari Baseline Internal</h3></summary>
  <p><strong>Catatan:</strong> Menghindari demotivasi akibat menetapkan target kelas dunia secara mendadak pada tim yang masih reaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tangga target 3–6–12 bulan berdasarkan kinerja aktual saat ini (*baseline*).</p>
  <h4>Poin bahasan</h4><p>Aturan *stretch yet achievable* (OEE.com: 3–4 bulan per tahap); perbaikan bertahap 5–10 poin persentase lebih berkelanjutan daripada lompatan 30 poin.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Fraksi penutupan kesenjangan</em> ($\alpha$, 0–1): proporsi jarak antara <em>baseline</em> internal dan target kelas dunia yang ditetapkan sebagai sasaran realistis untuk satu periode kuartal atau tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target kuartalan = `Baseline + (Kesenjangan × fraksi bertahap yang didukung inisiatif nyata)`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika *PM Compliance* saat ini 64%, target realistis kuartal 1 adalah 75% (fokus aset A), kuartal 2 adalah 85%, baru menuju 90%+ di akhir tahun. Latihan: susun tangga target 4 kuartal untuk *PMP* awal 52%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metodologi OKR perusahaan penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penetapan SLA dan sasaran di Bab 17. Sumber: [S7] OEE.com; [S5] eWorkOrders / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target 95% PM Compliance pada minggu pertama tanpa menambah dukungan kitting maupun kesepakatan akses mesin.</p>
  </details>
  <details>
  <summary><h3>C. Mengaitkan Setiap Target dengan Inisiatif Pendukung Konkret</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada target KPI yang menggantung tanpa rencana aksi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melengkapi setiap baris target dengan pemilik, tindakan utama, dan sumber daya yang diperlukan.</p>
  <h4>Poin bahasan</h4><p>Format tabel 4 kolom: `KPI | Baseline → Target | Inisiatif Utama | Pemilik`. Jika tidak ada inisiatif, target hanyalah harapan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pohon keterkaitan inisiatif</em> (<em>driver tree</em>): pemetaan eksplisit dari satu target KPI akhir menuju 1–3 proyek perbaikan operasional, pemilik tunggal, dan tenggat penyelesaian terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rapat target: tolak penambahan target baru apabila belum jelas proses mana yang akan diubah untuk mencapainya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target menurunkan `WAIT-PART` MTTR 25% terikat langsung pada inisiatif 'menetapkan daftar *critical spares* 20 aset A dan kitting H-3'. Latihan: isi tabel 3 KPI beserta inisiatif pendukungnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek implementasi secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan KPI langsung ke pekerjaan harian planner dan supervisor. Sumber: [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengumumkan kenaikan target OEE 10% di papan pengumuman tanpa perubahan prosedur atau anggaran dukungan.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Target Antar-Departemen (Produksi vs Perawatan)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah konflik ketika dua departemen memegang KPI yang saling bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi benturan target dan merancang KPI bersama (*shared KPI*).</p>
  <h4>Poin bahasan</h4><p>Contoh benturan: produksi mengejar output maksimal (menolak berhenti untuk PM) vs perawatan mengejar *PM Compliance* 95%; solusi: *shared KPI* pada `Unplanned Downtime` dan `OEE`.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Shared ownership</em>: indikator akhir lini produksi harus dimiliki bersama oleh manajer produksi dan manajer perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: tinjau kartu skor kedua departemen setiap awal tahun untuk menghapus insentif yang saling melemahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat *schedule compliance* PM turut menjadi tanggung jawab pelepasan mesin oleh produksi, konflik penundaan turun drastis. Latihan: identifikasi 2 contoh benturan target klasik dan solusinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem bonus/kompensasi SDM.</p>
  <h4>Keterkaitan</h4><p>Mendukung tata kelola rapat bulanan Bab 17. Sumber: [S1] Fiix / SMRP (2026); [S7] OEE.com.</p>
  <h4>Kesalahan umum</h4><p>Menilai produksi hanya dari output harian dan perawatan hanya dari biaya sehingga keduanya saling menyalahkan saat mesin rusak.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Target dan Baseline Perlu Disesuaikan Ulang?</h3></summary>
  <p><strong>Catatan:</strong> Mengatur revisi target secara transparan bila terjadi perubahan struktural pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kondisi sah untuk menetapkan ulang (*re-baseline*) seperti pergantian lini mesin, perubahan aturan definisi, atau shift kerja baru.</p>
  <h4>Poin bahasan</h4><p>Larangan mengubah target diam-diam di tengah tahun hanya agar rapor terlihat hijau; perubahan resmi wajib diberi catatan penanda garis vertikal pada grafik tren.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Re-baselining</em>: penyesuaian resmi nilai dasar dan target KPI yang hanya diizinkan setelah perubahan struktural permanen (lini baru, perubahan <em>shift</em>, atau perubahan standar perhitungan).</p>
  <h4>Rumus &amp; prosedur</h4><p><em>Re-baselining note</em>: anotasi tanggal dan alasan tepat pada grafik waktu saat terjadi perubahan metodologi pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik menambah lini produk baru dengan frekuensi *changeover* dua kali lipat; target OEE dievaluasi ulang dengan catatan resmi pada bulan transisi. Latihan: bedakan 3 alasan sah vs 2 alasan tidak sah untuk merevisi target.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah nilai histori masa lalu kecuali ditemukan kesalahan hitung nyata.</p>
  <h4>Keterkaitan</h4><p>Menjaga kejujuran pembacaan tren Bab 14–15. Sumber: [S7] OEE.com.</p>
  <h4>Kesalahan umum</h4><p>Menggeser tiang gawang target setiap kuartal ketika realisasi meleset.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Cara Membaca Tren KPI dan Analisis Variasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca membedakan fluktuasi acak normal dari sinyal perubahan nyata agar tidak bereaksi berlebihan terhadap satu angka bulanan.</p>
  <details>
  <summary><h3>A. Bahaya Bereaksi pada Satu Titik Data (*Point-to-Point Thinking*)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perlunya melihat minimal 6–12 titik waktu sebelum menarik kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti tabel perbandingan 'bulan ini vs bulan lalu' dengan grafik garis tren (*run chart*).</p>
  <h4>Poin bahasan</h4><p>Fluktuasi acak bulanan; kesalahan *knee-jerk reaction* (heboh setiap kali angka turun 2% padahal masih dalam variasi normal); keunggulan *rolling average*.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Run chart</em>: grafik urutan waktu dengan garis median referensi untuk memisahkan variasi biasa dari perubahan nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: jangan buat keputusan struktural dari dua titik data; periksa minimal 6 bulan bergulir terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MTTR bulan ini naik dari 2,8 ke 3,3 jam hanya karena 1 gangguan langka; grafik 12 bulan menunjukkan median tetap stabil di 2,9 jam. Latihan: bandingkan kesimpulan dari 2 titik vs 12 titik data simulasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peta kendali statistik industri (SPC X-bar/R penuh).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar tampilan grafik dashboard Bab 17. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Mengirim teguran keras tiap kali satu metrik bulanan bergeser tipis di dalam rentang variasi wajar.</p>
  </details>
  <details>
  <summary><h3>B. Mengenali Pola Tren: Shift, Trend, Siklik, dan Outlier</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan empat pola visual utama pada grafik kinerja perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan grafik KPI ke salah satu dari empat pola dan memilih respons yang tepat.</p>
  <h4>Poin bahasan</h4><p><em>Shift</em> (loncatan permanen pasca-perubahan); <em>Trend</em> (kenaikan/penurunan beruntun $\ge 5$ titik); <em>Siklik</em> (musiman tahunan); <em>Outlier</em> (puncak tunggal ekstrem).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pola deret waktu KPI</em>: empat pola diagnostik utama — <em>shift</em> (pergeseran level permanen), <em>trend</em> (kemiringan naik/turun bertahap), <em>siklik</em> (pola musiman berulang), dan <em>outlier</em> (lonjakan satu titik ekstrem).</p>
  <h4>Rumus &amp; prosedur</h4><p>Respons berbeda per pola: `Outlier` → selidiki satu kejadian khusus; `Trend` → evaluasi penyebab sistemik; `Shift` → periksa apakah proses/definisi berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: grafik lembur selalu naik setiap Desember karena pemadatan overhaul akhir tahun (pola *siklik*), bukan kegagalan disiplin mendadak. Latihan: beri label pola yang tepat pada 4 deskripsi deret angka.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan *time-series* ARIMA.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kualitas diskusi rapat bulanan manajemen. Sumber: [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menghapus titik *outlier* dari grafik tanpa penyelidikan sehingga risiko kegagalan besar tersembunyi.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Korelasi Antar-KPI (Cross-Metric Checking)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi anomali dan manipulasi dengan menyilangkan dua metrik berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kombinasi 'hijau palsu' seperti *PM Compliance 98%* bersamaan dengan *Breakdown meningkat*.</p>
  <h4>Poin bahasan</h4><p>Pasangan cek wajib: (1) *PM Compliance vs Unplanned Downtime*; (2) *Schedule Compliance vs Break-In*; (3) *Biaya Turun vs Backlog Naik*; (4) *OEE Naik vs Scrap Naik*.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pemeriksaan silang metrik</em> (<em>cross-metric triangulation</em>): pengujian konsistensi dua atau lebih KPI berpasangan (misalnya <em>Schedule Compliance</em> terhadap <em>Emergency Rate</em>) guna mendeteksi perbaikan semu.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>Triangulation check</em>: prinsip bahwa tidak satu pun KPI tunggal boleh dipercaya tanpa konfirmasi indikator pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: angka *Schedule Compliance* melonjak ke 95% tepat saat *Ready Backlog* kosong dan *PMP* turun → kemungkinan tim hanya menjadwalkan sedikit pekerjaan mudah. Latihan: temukan kemungkinan akar masalah dari 3 kombinasi kontradiktif.</p>
  <h4>Batas Cakupan</h4><p>Menghindari manipulasi metrik (*Goodhart's Law*).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh kelompok indikator Bab 2–12. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Merayakan satu KPI yang menghijau sendirian tanpa memeriksa apakah KPI pasangannya justru memerah.</p>
  </details>
  <details>
  <summary><h3>D. Menyaring Sinyal dari Kebisingan Data (Rolling 3/12 Months)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rata-rata bergerak untuk menghaluskan indikator berfrekuensi jarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung *rolling 3-month* dan *rolling 12-month* untuk MTBF, biaya/unit, dan MC/RAV.</p>
  <h4>Poin bahasan</h4><p>Mengurangi distorsi bulan pendek (Februari), libur panjang, atau satu overhaul besar dalam setahun.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Rolling}_{12} = \dfrac{\sum_{i=t-11}^{t} \text{Pembilang}_i}{\sum_{i=t-11}^{t} \text{Penyebut}_i}$ (hindari merata-ratakan persentase secara langsung!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas agregasi: selalu jumlahkan pembilang dan penyebut mentah terlebih dahulu baru bagi, bukan menghitung rata-rata dari 12 angka rasio.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: *rolling 12-month* MTBF menghilangkan efek nol gagal di satu bulan tunggal dan menunjukkan tren keandalan sejati pabrik. Latihan: buktikan selisih antara rasio total vs rata-rata rasio pada 3 bulan tidak sama beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter *exponential smoothing* kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjamin akurasi grafik tren dashboard Bab 17. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan dua belas angka persen OEE atau MTTR bulanan tanpa pembobotan jam operasi.</p>
  </details>
  <details>
  <summary><h3>E. Menulis Narasi Insight Singkat di Bawah Setiap Grafik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tampilan angka mati menjadi cerita bisnis yang memicu keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun komentar 2–3 kalimat dengan pola `Apa yang terjadi → Mengapa → Apa aksi kita`.</p>
  <h4>Poin bahasan</h4><p>Menghindari teks pengulangan angka ('OEE turun dari 74% ke 69%'); langsung menyajikan penyebab terverifikasi dan langkah perbaikan beserta tenggat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Narasi insight</em> (pola <em>SO-WHAT</em>): teks ringkas 2–3 kalimat di bawah grafik KPI yang menyatakan status tren, akar pemicu utama, dan tindakan korektif beserta penanggung jawabnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola *SO-WHAT*: (1) status tren & selisih terhadap target; (2) 1–2 penyebab dominan; (3) aksi korektif spesifik & pemiliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Availability turun 4 poin akibat dua kerusakan pompa umpan boiler (total 18 jam); seal cadangan telah ditambah ke stok kritis dan jadwal inspeksi diperketat minggu ini (PIC: Hendra).' Latihan: ubah 3 kalimat deskriptif mentah menjadi narasi aksi.</p>
  <h4>Batas Cakupan</h4><p>Keterampilan presentasi publik umum di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada tata letak dashboard Bab 17. Sumber: [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menampilkan 10 grafik tanpa satu pun kalimat kesimpulan atau rencana tindak lanjut.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Audit Integritas Data KPI dan Pencegahan Manipulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan angka yang tersaji ke manajemen bebas dari permainan definisi (*gaming*) maupun kesalahan rumus spreadsheet.</p>
  <details>
  <summary><h3>A. Daftar Periksa Audit Rumus dan Sumber Data KPI</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa setiap angka di dashboard dapat ditelusuri kembali ke transaksi CMMS asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit *trace-back* dari satu angka ringkasan manajemen ke daftar tiket pembentuknya.</p>
  <h4>Poin bahasan</h4><p>Kamus KPI tertulis (nama, rumus, filter status, pengecualian, sumber kolom, frekuensi, pemilik); uji acak 10% sampel setiap kuartal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kamus data KPI</em> (<em>KPI Data Dictionary</em>): dokumen terkendali yang mendefinisikan nama, rumus baku, sumber tabel CMMS, pengecualian kode status, frekuensi pembaruan, dan pemilik setiap indikator.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>KPI Data Dictionary</em>: satu dokumen terkendali yang mencegah perbedaan hitung antar-departemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah: pilih 1 KPI acak (misal MTTR) → tarik ulang transaksi mentah dari CMMS sesuai kamus → bandingkan hasil hitung ulang terhadap angka slide rapat.</p>
  <h4>Batas Cakupan</h4><p>Audit mutu master data teknis CMMS dibahas pada Buku 24 Bab 15B.</p>
  <h4>Keterkaitan</h4><p>Menjaga kredibilitas seluruh laporan eksekutif Bab 17. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan angka di PowerPoint tanpa ada yang ingat rumus Excel mana yang menghasilkannya.</p>
  </details>
  <details>
  <summary><h3>B. Mengenali Pola Gaming / Manipulasi KPI yang Umum</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perilaku buruk akibat tekanan target yang terlalu kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi empat pola permainan angka yang sering terjadi di bengkel perawatan.</p>
  <h4>Poin bahasan</h4><p>Empat pola umum: (1) mengubah `EM` jadi `CM`; (2) menutup PM terlambat dengan tanggal mundur (*backdating*); (3) memecah 1 proyek besar menjadi 10 WO kecil agar kepatuhan tinggi; (4) menunda input WO gagal hingga bulan berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Goodhart's Law</em>: ketika sebuah ukuran menjadi target kaku berisiko hukuman, ia berhenti menjadi ukuran yang baik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara menangkal: gunakan pasangan KPI penyeimbang (Bab 14C) dan audit acak jejak perubahan (*audit trail* CMMS Buku 24 Bab 16C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat *PM Compliance* mendadak menyentuh 100% selama 3 bulan beruntun, periksa apakah ada pola penutupan tiket massal pada jam 16.55 hari terakhir bulan. Latihan: usulkan detektor anomali untuk 2 pola *gaming* lainnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit forensik hukum perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mengawasi kesehatan budaya pelaporan Bab 16. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Memberi sanksi keras bila KPI memerah sehingga tim terpaksa mempercantik laporan.</p>
  </details>
  <details>
  <summary><h3>C. Mengotomatiskan Perhitungan KPI Tanpa Salin-Tempel Manual</h3></summary>
  <p><strong>Catatan:</strong> Menekan kesalahan manusia dan menghemat waktu admin setiap akhir bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi titik rawan kesalahan pada alur pelaporan manual berbasis spreadsheet.</p>
  <h4>Poin bahasan</h4><p>Risiko rumus Excel tergeser, baris baru tidak ikut terjumlah, dan filter tanggal keliru; prinsip *extract once, calculate centrally*.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Alur ETL pelaporan KPI</em>: rangkaian penarikan otomatis data dari CMMS, transformasi validasi rumus, hingga penyajian dasbor tanpa langkah salin-tempel manual antar-berkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa otomasi ringan: kunci rumus dengan proteksi lembar, validasi jumlah baris mentah, dan terapkan rekonsiliasi silang otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghapus proses salin-tempel manual 5 file CSV menghemat 8 jam kerja admin/bulan sekaligus menghilangkan selisih rumus antar-sheet. Latihan: petakan 3 titik paling rawan kesalahan pada alur laporan bulanan.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan teknis skrip BI/SQL berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan dashboard Bab 17. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan satu staf senior memegang file Excel rumit tanpa dokumentasi sehingga laporan macet saat ia cuti.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Kesinambungan Definisi Saat Pergantian Tahun atau Sistem</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perbandingan kinerja *year-over-year* tetap adil dan bermakna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelola transisi definisi ketika pabrik berganti CMMS atau memperbarui aturan downtime.</p>
  <h4>Poin bahasan</h4><p>Arsipkan hasil lama sesuai aturan lama; beri garis pemisah jelas pada grafik saat sistem baru aktif; hitung tumpang tindih 1–2 bulan bila memungkinkan untuk kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Aturan keterbandingan</em> (<em>comparability rule</em>): penandaan eksplisit garis putus atau catatan transisi pada grafik deret waktu saat terjadi perubahan definisi, sistem CMMS, atau struktur kode kerusakan.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>Comparability rule</em>: tandai secara eksplisit apabila perbandingan antar-tahun mengandung perbedaan cakupan definisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah berpindah dari pencatatan kertas ke CMMS otomatis, jumlah kejadian gagal terlihat 'naik' 20% bukan karena mesin memburuk melainkan karena pelaporan jauh lebih lengkap. Latihan: susun catatan kaki penjelasan transisi untuk grafik tahunan.</p>
  <h4>Batas Cakupan</h4><p>Strategi migrasi data CMMS dibahas pada Buku 24 Bab 6D.</p>
  <h4>Keterkaitan</h4><p>Menutup pengawasan mutu data menuju tata kelola rapat Bab 16. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan tim karena angka kerusakan 'melonjak' tepat setelah pencatatan lapangan diperbaiki.</p>
  </details>
  <details>
  <summary><h3>E. Transparansi dan Sikap Belajar dari Angka Merah</h3></summary>
  <p><strong>Catatan:</strong> Membangun budaya di mana angka KPI buruk dipakai untuk memperbaiki proses, bukan mencari kambing hitam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfasilitasi tinjauan KPI bulanan yang konstruktif dan berorientasi solusi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan masalah proses vs individu; perayaan atas keberanian mengungkap hambatan nyata; tindak lanjut tertulis maksimal 3–5 aksi per rapat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Blameless review</em>: prinsip bahwa indikator merah adalah sinyal sistem yang meminta bantuan, bukan alasan menghukum pelapor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rapat: untuk setiap metrik merah, habiskan 20% waktu membahas penyebab terverifikasi dan 80% waktu menyepakati aksi perbaikan bulan depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: supervisor berani melaporkan *PM Compliance* turun ke 81% akibat keterlambatan filter impor sehingga manajemen segera menyetujui revisi stok pengaman. Latihan: tulis 3 pertanyaan pembuka rapat yang konstruktif.</p>
  <h4>Batas Cakupan</h4><p>Teori psikologi keselamatan dibahas pada Buku 72.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi budaya bagi dashboard eksekutif Bab 17. Sumber: [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menyelenggarakan rapat KPI seperti ruang sidang yang membuat semua orang sibuk menyiapkan alasan defensif.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Desain Dashboard Eksekutif dan Ritme Rapat Kinerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang tampilan satu halaman dan irama tinjauan berjenjang dari lantai pabrik hingga direksi.</p>
  <details>
  <summary><h3>A. Hierarki Tampilan: Harian, Mingguan, Bulanan, dan Triwulanan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap tingkat manajemen hanya melihat indikator yang berada dalam kendali dan ritme keputusannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan 4 lapis metrik sesuai audiens dan frekuensi rapat.</p>
  <h4>Poin bahasan</h4><p>Harian (operator/supervisor: downtime shift, P1 terbuka); Mingguan (planner: 9 KPI jadwal & backlog); Bulanan (manajer pabrik: MTBF, MTTR, OEE, PMP, biaya); Triwulanan (direksi: MC/RAV, TEEP, tren strategis).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Decision cadence</em>: setiap KPI wajib memiliki satu forum rapat resmi yang membahasnya secara rutin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: jangan pernah menumpuk semua 30 KPI ke satu slide bulanan; sebar ke forum yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: *break-in work* dibahas di rapat mingguan planner–operasi, sementara `MC/RAV` hanya ditinjau bulanan/triwulanan bersama manajemen keuangan. Latihan: petakan 8 KPI ke 4 jenjang rapat.</p>
  <h4>Batas Cakupan</h4><p>Dashboard operasional antrean tiket CMMS dibahas pada Buku 24 Bab 15A.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan penerapan praktis seluruh isi Bab 1–15. Sumber: [S1] Fiix / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan grafik *break-in work* harian di rapat direksi tahunan sambil melupakan metrik strategi biaya.</p>
  </details>
  <details>
  <summary><h3>B. Tata Letak Dashboard Eksekutif Satu Halaman (5–8 KPI Utama)</h3></summary>
  <p><strong>Catatan:</strong> Merancang ringkasan visual yang dapat dipahami direksi dalam 60 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tata letak 4 kuadran yang seimbang antara keandalan, kerja, efektivitas, dan biaya.</p>
  <h4>Poin bahasan</h4><p>Kuadran 1: Keselamatan & Kepatuhan (PM Compliance aset A); Kuadran 2: Keandalan (MTBF/MTTR/Availability); Kuadran 3: Efektivitas (OEE & Pareto kerugian); Kuadran 4: Efisiensi (PMP, Ready Backlog, MC/RAV).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kartu KPI eksekutif</em>: komponen visual ringkas satu halaman yang memuat nilai aktual bulan ini, selisih terhadap target, arah tren 6–12 bulan, serta indikator status warna merah/kuning/hijau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip desain: maksimal 5–8 grafik inti, selalu tampilkan tren 6–12 bulan, beri garis target putus-putus, gunakan warna merah/kuning/hijau hanya untuk status terhadap target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu slide A4/16:9 berisi 6 kartu ringkas + kotak narasi '3 Isu Utama &amp; Aksi Bulan Ini' langsung mengarahkan diskusi rapat 15 menit. Latihan: buat sketsa susunan 6 grafik dashboard pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keterampilan desain grafis perangkat lunak BI tertentu.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prinsip narasi aksi Bab 14E. Sumber: [S2] ReliaMag; [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Memenuhi satu halaman penuh dengan 18 diagram lingkaran (*pie chart*) warna-warni tanpa garis target maupun tren.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Visual yang Tepat (Run Chart, Pareto, Stacked Bar)</h3></summary>
  <p><strong>Catatan:</strong> Memilih jenis grafik sesuai pertanyaan yang ingin dijawab pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasangkan setiap tipe data KPI dengan visualisasi paling mudah dibaca.</p>
  <h4>Poin bahasan</h4><p>Run chart/garis (tren MTBF, MTTR, OEE, PM Compliance); Stacked bar (komposisi PM/PdM/CM/EM atau umur backlog); Pareto (penyebab downtime & aset *bad actor*); Kartu angka tunggal (*delta* terhadap baseline).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Chart matching rule</em>: hindari *pie chart* untuk perbandingan lebih dari 3 kategori dan hindari grafik 3D yang mendistorsi proporsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: tentukan pertanyaan bisnis dulu (*apa trennya? apa kontributor terbesar?*) sebelum memilih jenis diagram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengubah *pie chart* 12 alasan downtime menjadi grafik batang Pareto berurut langsung memperlihatkan 2 penyebab teratas menyumbang 68% masalah. Latihan: pilih visual terbaik untuk 4 jenis data KPI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pustaka visualisasi kode Python/JavaScript.</p>
  <h4>Keterkaitan</h4><p>Mempertajam kejelasan dashboard Bab 16B. Sumber: [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan grafik lingkaran untuk membandingkan kinerja 12 bulan berturut-turut.</p>
  </details>
  <details>
  <summary><h3>D. Agenda Rapat Tinjauan Kinerja Bulanan 45 Menit</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rapat KPI yang biasanya berlarut-larut menjadi forum keputusan tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memandu tinjauan bulanan terstruktur yang menghasilkan daftar aksi bertenggat dan berpemilik.</p>
  <h4>Poin bahasan</h4><p>Pembagian waktu: 5 mnt cek progres aksi bulan lalu → 15 mnt tinjau dashboard 4 kuadran (fokus indikator merah/kuning) → 15 mnt bedah 2 *bad actor* / Pareto terbesar → 10 mnt kunci 3–5 aksi baru.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ritme tinjauan 45 menit</em>: alokasi waktu terstruktur rapat bulanan (distribusi pra-baca H-1, bahas hanya KPI merah/kuning, penetapan aksi dan pemilik, tanpa pembacaan ulang angka mentah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas: kirim dashboard H-1 sebelum rapat agar peserta membaca angka terlebih dahulu dan rapat fokus pada solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rapat tidak lagi membacakan angka satu per satu selama 40 menit, melainkan langsung membedah mengapa `WAIT-PART` menyumbang 45% MTTR bulan ini. Latihan: susun agenda 45 menit lengkap dengan batas menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fasilitasi konflik manajemen tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengubah KPI dari angka pajangan menjadi mesin perbaikan berkelanjutan. Sumber: [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Membaca ulang teks slide kata demi kata selama satu jam lalu bubar tanpa satu pun aksi bertenggat.</p>
  </details>
  <details>
  <summary><h3>E. Papan Visual Lantai Pabrik (*Shop-Floor Scorecard*)</h3></summary>
  <p><strong>Catatan:</strong> Membawa metrik yang relevan langsung ke depan teknisi dan operator dengan bahasa sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih 3–4 indikator operasional yang dapat dipahami dan dipengaruhi langsung oleh regu lapangan.</p>
  <h4>Poin bahasan</h4><p>Indikator cocok: kepatuhan PM minggu ini, *schedule compliance*, jumlah temuan dini dari operator, dan hari tanpa henti darurat aset utama; pembaruan mingguan manual/digital sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Line of sight lantai pabrik</em>: penerjemahan indikator strategis manajemen menjadi papan metrik visual harian di bengkel (contoh: PM selesai, WO darurat, waktu tunggu suku cadang) yang langsung dipahami teknisi.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>Line of sight</em>: prinsip agar setiap teknisi mengerti bagaimana kerja rapinya minggu ini menggerakkan angka lini pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: papan putih di bengkel menampilkan grafik batang sederhana 'PM Minggu Ini: 14/15 Selesai' beserta daftar 2 hambatan akses mesin yang sedang dibantu supervisor. Latihan: pilih 4 indikator untuk papan bengkel.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan papan K3 khusus (Buku 72).</p>
  <h4>Keterkaitan</h4><p>Menjaga keselarasan antara lantai pabrik dan ruang direksi. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menempelkan laporan keuangan MC/RAV rumit di dinding bengkel tanpa menjelaskan kaitannya dengan kerja harian.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Terpadu Pembacaan KPI Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca mendiagnosis masalah nyata dari kumpulan data KPI yang saling berkaitan pada tiga skenario industri.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Pabrik Makanan yang Sibuk Namun Sering Mogok</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis jebakan reaktif melalui kombinasi PMP, PM Compliance, Backlog, dan MTBF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi urutan perbaikan pertama dari tabel 6 indikator yang seluruhnya memerah.</p>
  <h4>Poin bahasan</h4><p>Data kasus: PM Compliance 68%, PMP 54%, Ready Backlog 0,8 minggu-kru, Break-in 32%, MTBF turun 20%, OEE 58%.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Profil jebakan reaktif</em>: kombinasi diagnostik khas berupa <em>ready backlog</em> rendah (&lt; 1 minggu-kru), <em>break-in rate</em> tinggi (&gt; 25%), dan tren MTBF menurun meskipun jadwal PM terlihat penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan perbaikan SMRP (eWorkOrders 2026): perbaiki indikator *leading* (`PM Compliance`, `Work Readiness`, `PMP`) terlebih dahulu sebelum mengejar `MTBF` dan `OEE`.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis: *ready backlog* rendah (0,8) dan *break-in* tinggi (32%) menunjukkan planner kewalahan; langkah 90 hari pertama adalah *triage* ketat, penguncian jadwal mingguan, dan kitting aset A. Latihan: urutkan 4 aksi perbaikan berdasarkan dampak tercepat.</p>
  <h4>Batas Cakupan</h4><p>Angka merupakan skenario sintetis edukatif berbasis pola SMRP.</p>
  <h4>Keterkaitan</h4><p>Menguji sintesis Bab 1, Bab 6, Bab 7, dan Bab 8. Sumber: [S5] eWorkOrders / SMRP (2026); [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Langsung membentuk tim Six Sigma untuk mengutak-atik OEE saat *PM Compliance* saja masih 68%.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Pemeliharaan Terlihat Murah Tetapi Risiko Menumpuk</h3></summary>
  <p><strong>Catatan:</strong> Membaca tanda bahaya penundaan perawatan terstruktur (*deferred maintenance*) dari angka silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membongkar klaim keberhasilan penghematan biaya ketika indikator aset mulai memburuk.</p>
  <h4>Poin bahasan</h4><p>Data kasus: MC/RAV turun dari 2,9% ke 2,0% dalam setahun, lembur naik 3% ke 9%, *Total Backlog* naik dari 4 ke 11 minggu-kru, *over-60-day backlog* melonjak 3 kali lipat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Indikator peringatan dini keusangan</em>: kombinasi rasio <code>MC/RAV</code> yang turun tajam bersamaan dengan peningkatan frekuensi kerusakan berulang dan usia tunggakan WO prioritas 1–2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola *delayed collapse*: penurunan biaya jangka pendek dicapai dengan memakan cadangan kesehatan aset dan menunda pekerjaan wajib.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekomendasi eksekutif: kembalikan anggaran suku cadang kritis dan prioritaskan pembersihan backlog berusia >60 hari pada aset kelas A sebelum terjadi kegagalan besar. Latihan: susun narasi 3 kalimat peringatan untuk direksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit keuangan perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan deteksi pasangan metrik Bab 12D dan Bab 14C. Sumber: [S2] ReliaMag; [S5] eWorkOrders / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Memberi penghargaan penghematan anggaran tanpa memeriksa lonjakan *backlog aging* dan lembur.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Lini Pengemasan dengan OEE 62% — Cari Tuas Tercepat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dekomposisi $A, P, Q$ dan Six Big Losses untuk memilih proyek perbaikan 90 hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung OEE dan menentukan faktor mana yang memberi lompatan kapasitas terbesar.</p>
  <h4>Poin bahasan</h4><p>Data kasus: $A=80\%$ (45 mnt rusak, 45 mnt ganti produk per shift 450 mnt), $P=80\%$ (banyak *minor stops* 1–2 mnt & kecepatan turun 10%), $Q=97\%$; $\text{OEE}=0{,}80\times 0{,}80\times 0{,}97=62{,}1\%$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Analisis sensitivitas OEE</em>: perhitungan perubahan absolut OEE (poin persentase) akibat kenaikan terukur pada satu faktor ($A$, $P$, atau $Q$) sambil menahan dua faktor lainnya tetap konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi marjinal: menaikkan $A$ sebesar 10 poin (80→90%) menaikkan OEE menjadi 69,8% (+7,8 poin); menaikkan $P$ 10 poin juga +7,8 poin; sedangkan menaikkan $Q$ 2 poin (97→99%) hanya +1,3 poin.</p>
  <h4>Contoh &amp; latihan</h4><p>Prioritas jelas: serang kehilangan terbesar di *Availability* (kerusakan utama + persiapan *changeover*) dan catat frekuensi *minor stops* untuk perbaikan bertahap. Latihan: hitung dampak OEE jika $A$ naik ke 88% dan $P$ ke 86%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain ulang mekanik cetakan *changeover*.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 9, Bab 10, dan Bab 11. Sumber: [S6] OpenMES (2026); [S7] OEE.com.</p>
  <h4>Kesalahan umum</h4><p>Mengerahkan seluruh energi tim menekan reject 2% sementara kehilangan *Availability* dan *Performance* masing-masing mencapai 20%.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Menyelamatkan Angka Schedule Compliance dari 'Hijau Palsu'</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ketidaksinkronan antara laporan kepatuhan tinggi dan keluhan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi manipulasi ringan seperti *loading* terlalu rendah atau *cherry-picking*.</p>
  <h4>Poin bahasan</h4><p>Data kasus: `SC (WO)` = 94%, tetapi `SC (Jam)` = 68%, `Schedule Loading` = 62%, dan `Ready Backlog` = 4,5 minggu-kru.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Schedule Compliance berbasis jam</em> (<code>SC Jam</code>): rasio jam kerja terjadwal yang benar-benar tuntas terhadap total kapasitas jam kerja terjadwal minggu itu; mencegah manipulasi jumlah tugas kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnosis: tim hanya memasukkan banyak tugas kecil ke jadwal (62% kapasitas) sehingga angka jumlah tiket tampak tinggi, sementara pekerjaan besar terlewat dan backlog terus menumpuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Koreksi: wajibkan pelaporan `SC (Jam)` berdampingan dengan `SC (WO)`, naikkan *loading* ke kisaran realistis 80–85%, dan tahan *cherry-picking*. Latihan: tulis 3 aturan perbaikan pelaporan mingguan.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan rumus Innovapptive/SMRP pada Bab 6A.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6, Bab 7, dan Bab 15B. Sumber: [S4] Innovapptive / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerima angka `SC (WO)` 94% begitu saja sebagai bukti kedisiplinan jadwal yang prima.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus 5: Membandingkan Kinerja Dua Unit Pompa Serupa</h3></summary>
  <p><strong>Catatan:</strong> Melakukan analisis *apples-to-apples* sebelum memutuskan penggantian atau perombakan aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai mengapa satu pompa memiliki biaya dan downtime jauh lebih buruk dari kembarannya.</p>
  <h4>Poin bahasan</h4><p>Data kasus: Pompa A (MTBF 600 jam, MTTR 3 jam, $A_i=99{,}5\%$, biaya/thn Rp12 juta) vs Pompa B (MTBF 180 jam, MTTR 7 jam, $A_i=96{,}3\%$, biaya/thn Rp48 juta).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Perbandingan apples-to-apples</em>: normalisasi kinerja dua aset sejenis terhadap jam jalan aktual, profil beban, sifat fluida, dan siklus kerja agar evaluasi tidak bias oleh perbedaan lingkungan operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek keadilan konteks: pastikan jam jalan, fluida, beban tekanan, dan definisi pencatatan kegagalan kedua unit sama sebelum menyimpulkan kerusakan teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah lanjut: bila kondisi operasi sama, dorong Pompa B ke investigasi akar masalah/FMEA (Buku 12–13) dan tinjau kembali interval PM (Buku 23). Latihan: hitung selisih biaya dan jam henti per 7.200 jam operasi tahunan.</p>
  <h4>Batas Cakupan</h4><p>Investigasi teknis poros dan seal dibahas pada rumpun FMEA.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pelaporan KPI dengan keputusan rekayasa keandalan. Sumber: [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti total Pompa B tanpa memeriksa apakah ternyata ia memompa fluida abrasif berbeda dari Pompa A.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Peta Jalan Implementasi Sistem KPI Perawatan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum urutan pembangunan sistem pengukuran kinerja bertahap selama 12 bulan pertama agar data tetap dipercaya dan ditindaklanjuti.</p>
  <details>
  <summary><h3>A. Tahap 1 (Hari 1–30): Kunci Definisi dan Mulai dari Dua Leading KPI</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kelumpuhan analisis dengan memilih dua indikator pemicu paling berdampak terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meluncurkan *PM Compliance* dan *PMP* dalam 30 hari pertama lengkap dengan kamus definisi singkat.</p>
  <h4>Poin bahasan</h4><p>Urutan SMRP/eWorkOrders (2026): mulai dengan `PM Compliance` dan `PMP` sebelum menambahkan indikator hasil yang menuntut histori panjang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Fase fondasi (Hari 1–30)</em>: tahap penguncian definisi dua <em>leading KPI</em> utama (misalnya <em>PM Compliance</em> dan <em>Ready Backlog</em>) lengkap dengan persetujuan lintas fungsi produksi–perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target Bulan 1: definisi pembilang/penyebut disetujui produksi & perawatan; jendela $\pm 10\%$ dikunci; grafik mingguan pertama tayang di papan bengkel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik tidak menunggu seluruh 25 metrik siap; cukup pastikan dua metrik dasar diukur jujur setiap minggu. Latihan: tulis kartu definisi 1 halaman untuk `PM Compliance` dan `PMP`.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan status data induk merujuk ke Buku 24.</p>
  <h4>Keterkaitan</h4><p>Mengikuti panduan implementasi bertahap eWorkOrders/SMRP. Sumber: [S5] eWorkOrders / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Meluncurkan 30 KPI sekaligus pada minggu pertama sehingga tidak satu pun terverifikasi kebenarannya.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 2 (Bulan 2–3): Tambahkan MTBF, MTTR, dan Ready Backlog</h3></summary>
  <p><strong>Catatan:</strong> Memperluas pemantauan ke keandalan aset kritis dan kesiapan antrean kerja setelah data 90 hari terkumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan memvalidasi MTBF, MTTR, *Availability*, dan *Ready Backlog* untuk 10–20 aset kelas A.</p>
  <h4>Poin bahasan</h4><p>Setelah 90 hari data CMMS konsisten, tambahkan indikator keandalan peralatan (*Equipment Reliability*) dan antrean kerja dalam satuan *crew-weeks*.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Baseline awal 90 hari</em>: kumpulan data transaksi bersih selama minimal satu kuartal pada aset kritis kelas A yang menjadi titik acuan penetapan target realistis MTBF dan MTTR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target Bulan 3: tersedia *baseline* awal 90 hari untuk aset kritis A serta rapat tinjauan mingguan berbasis data mulai berjalan stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daftar 15 mesin bottleneck mulai dipantau `MTBF` dan `MTTR` memakai pemisahan waktu perbaikan aktif vs tunggu suku cadang. Latihan: periksa kesiapan 3 syarat data sebelum mengaktifkan MTBF.</p>
  <h4>Batas Cakupan</h4><p>Definisi pemisahan *WAIT-PART* tetap merujuk Bab 3C.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti tahap 1 Bab 18A. Sumber: [S5] eWorkOrders / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan laporan MTBF pada bulan pertama memakai data kotor yang belum dipisahkan jam *standby*-nya.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 3 (Bulan 4–6): Integrasikan Emergency Rate, Schedule Compliance, dan OEE</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kinerja perawatan langsung dengan efektivitas mesin bottleneck produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan *weekly scorecard* 9 KPI perencanaan dan OEE satu lini utama bersama departemen produksi.</p>
  <h4>Poin bahasan</h4><p>Kesepakatan *downtime reason codes* bersama produksi; pengenalan *OEE* 3 faktor pada mesin bottleneck; pemantauan `Emergency WO %` dan `Break-In Work %`.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Integrasi lintas fungsi (Bulan 4–6)</em>: penyatuan pelaporan <em>Emergency Rate</em>, <em>Schedule Compliance</em>, dan OEE lini <em>bottleneck</em> ke dalam satu forum rapat bulanan bersama produksi dan perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target Bulan 6: rapat bulanan 45 menit berjalan rutin menggunakan dashboard 1 halaman dengan narasi aksi terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: produksi dan perawatan mulai berbagi satu angka OEE pada lini pengemasan utama sehingga prioritas perbaikan menjadi searah. Latihan: susun jadwal aktivasi metrik Bulan 4, 5, dan 6.</p>
  <h4>Batas Cakupan</h4><p>Definisi teknis *ideal cycle time* mengacu Bab 9C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6, Bab 8, dan Bab 9. Sumber: [S5] eWorkOrders / SMRP (2026); [S6] OpenMES (2026).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pengukuran OEE sebelum kode penyebab berhenti disepakati bersama produksi.</p>
  </details>
  <details>
  <summary><h3>D. Tahap 4 (Bulan 7–12): Lengkapi KPI Biaya (MC/RAV) dan Kalibrasi Target</h3></summary>
  <p><strong>Catatan:</strong> Menutup lingkaran pengukuran dengan aspek efisiensi finansial dan evaluasi kematangan tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun laporan tahunan `MC/RAV`, `MRO/RAV`, dan memperbarui target tahun kedua berbasis data aktual.</p>
  <h4>Poin bahasan</h4><p>Rekonsiliasi biaya perawatan tahunan bersama keuangan; pembaruan nilai RAV yang wajar; audit rumus dan penghapusan metrik tak terpakai.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Evaluasi kematangan tahunan (Bulan 7–12)</em>: penutupan siklus dengan metrik biaya <code>MC/RAV</code>, pembersihan metrik yang tidak dipakai mengambil keputusan, dan kalibrasi target tahun berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target Bulan 12: tersedia 1 tahun penuh tren bersih (*baseline* solid) untuk membandingkan kinerja antar-tahun secara adil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tinjauan akhir tahun, dua metrik yang tidak pernah memicu aksi dihapus sementara `MC/RAV` mulai disajikan berpasangan dengan `OEE`. Latihan: buat agenda tinjauan akhir tahun 1 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup akuntansi anggaran korporat ERP penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup peta jalan implementasi 12 bulan. Sumber: [S5] eWorkOrders / SMRP (2026); [S2] ReliaMag.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan terus pencatatan indikator lama yang tidak pernah dibahas di rapat mana pun.</p>
  </details>
  <details>
  <summary><h3>E. Peta Integrasi KPI dengan Seluruh Rumpun Manajemen Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi Buku 25 sebagai kompas ukur yang membimbing perbaikan di buku-buku pasangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan setiap sinyal metrik memerah ke buku referensi solusi yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pemetaan aksi: `MTBF` turun → tinjau strategi RCM (Buku 22), interval PM (Buku 23), atau pantau kondisi (Buku 27); kualitas data buruk → benahi CMMS (Buku 24); `Schedule Compliance` & `Backlog` memburuk → perbaiki perencanaan operasional (Buku 26); konsep dasar metrik → Buku 01 & 07.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Siklus umpan balik tertutup</em>: keterkaitan fungsional tempat anomali KPI (Buku 25) langsung memicu audit CMMS (Buku 24), revisi jadwal PM (Buku 23), atau analisis akar masalah (Buku 08).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip siklus tertutup: KPI hanyalah indikator di dasbor; perbaikan sesungguhnya terjadi saat Anda kembali ke buku proses terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat *PM Compliance* bagus (94%) tetapi *MTBF* tetap turun, rujukan perbaikan langsung berpindah dari Buku 25 ke Buku 22/23/27 untuk mengevaluasi ketepatan tugas. Latihan: petakan 5 alarm KPI merah ke buku tujuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang materi teknis buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan rangkaian Blueprint Buku 25. Sumber: [S2] ReliaMag; [S1] Fiix / SMRP (2026).</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbaiki angka KPI hanya dengan mengedit definisi rumus di spreadsheet alih-alih memperbaiki proses di lapangan.</p>
  </details>
  <details>
  <summary><h3>F. Checklist Audit Tahunan Sistem Pengukuran KPI</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar sistem pelaporan tetap relevan, jujur, dan ringkas dari tahun ke tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan tinjauan tahunan 6 gerbang terhadap kamus KPI, integritas data, dan efektivitas rapat.</p>
  <h4>Poin bahasan</h4><p>Enam gerbang: (1) definisi & rumus terdokumentasi di kamus resmi; (2) audit *trace-back* acak cocok 100%; (3) semua KPI berpasangan penyeimbang anti-*gaming*; (4) jumlah kartu eksekutif tetap 5–8; (5) rapat menghasilkan aksi bertenggat; (6) target tahun depan selaras dengan inisiatif nyata.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Skor audit integritas tahunan</em>: daftar periksa biner (0/1) atas konsistensi definisi rumus, jejak transaksi CMMS, keterlibatan pemilik KPI, dan pemanfaatan dasbor dalam keputusan nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa skor 0/1 setiap Desember untuk menentukan 1–2 perbaikan sistem pengukuran di tahun baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit tahunan menemukan dua rapat masih memakai rumus `Availability` berbeda; keduanya langsung disatukan ke satu template resmi. Latihan: nilai kesiapan sistem KPI Anda saat ini pada keenam gerbang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit eksternal sistem manajemen mutu ISO 9001 atau aset ISO 55001 (Buku 42).</p>
  <h4>Keterkaitan</h4><p>Menutup secara tuntas Blueprint Buku 25. Sumber: [S2] ReliaMag; [S3] CEN EN 15341:2019+A1:2022.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kamus KPI tidak pernah diperbarui saat struktur mesin atau lini produksi sudah berubah total.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[S1]</strong> Fiix Software (2026) — <em>Maintenance KPIs: 30+ Maintenance Metrics, Formulas &amp; Benchmarks (SMRP-aligned)</em> (<a href="https://fiixsoftware.com/maintenance-metrics/important-kpis-metrics/">https://fiixsoftware.com/maintenance-metrics/important-kpis-metrics/</a>).</li>
<li><strong>[S2]</strong> ReliaMag — <em>Maintenance and Reliability KPI Reference (SMRP &amp; EN 15341)</em> (<a href="https://reliamag.com/topics/guides/maintenance-reliability-kpi-reference">https://reliamag.com/topics/guides/maintenance-reliability-kpi-reference</a>).</li>
<li><strong>[S3]</strong> CEN/TC 319 — <em>EN 15341:2019+A1:2022: Maintenance — Maintenance Key Performance Indicators</em> (<a href="https://standards.iteh.ai/catalog/standards/cen/fd8282fc-5fa6-4b32-b7ce-e5e3d6d735ec/en-15341-2019a1-2022">iTeh Standards Catalog</a>).</li>
<li><strong>[S4]</strong> Innovapptive (2026) — <em>Maintenance Planning and Scheduling KPIs: 9 Metrics Every Plant Needs</em> (<a href="https://www.innovapptive.com/blog/maintenance-planning-and-scheduling-kpis">https://www.innovapptive.com/blog/maintenance-planning-and-scheduling-kpis</a>).</li>
<li><strong>[S5]</strong> eWorkOrders (2026) — <em>Preventive Maintenance KPIs: The 7 Metrics That Prove Your PM Program Is Working (SMRP Best Practices 6th Ed.)</em> (<a href="https://eworkorders.com/preventive-maintenance/preventive-maintenance-kpis/">https://eworkorders.com/preventive-maintenance/preventive-maintenance-kpis/</a>).</li>
<li><strong>[S6]</strong> OpenMES (2026) — <em>What Is OEE? Definition, Formula and Example (Nakajima TPM)</em> (<a href="https://getopenmes.com/what-is-oee/">https://getopenmes.com/what-is-oee/</a>).</li>
<li><strong>[S7]</strong> OEE.com — <em>World-Class OEE: Set Targets To Drive Improvement</em> (<a href="https://www.oee.com/world-class-oee/">https://www.oee.com/world-class-oee/</a>).</li>
</ol>

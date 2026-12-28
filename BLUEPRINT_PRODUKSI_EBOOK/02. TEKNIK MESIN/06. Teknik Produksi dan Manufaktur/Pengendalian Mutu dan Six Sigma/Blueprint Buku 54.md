<h1>Peta Kendali: Membaca Sinyal di Dalam Kebisingan</h1>

<h2>Daftar Bab Buku 54</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur<br>
<strong>Rumpun:</strong> Pengendalian Mutu dan Six Sigma<br>
<strong>Identitas Buku:</strong> No. 461 — <em>Blueprint Buku 54.md</em><br>
<strong>Bahasa:</strong> Bahasa Indonesia baku (istilah teknis asli dipertahankan bila diperlukan)</p>

<p><strong>Batas Cakupan:</strong> Peta kendali SPC (<em>Statistical Process Control</em>): jenis peta variabel (X-bar/R, X-bar/S, I-MR) dan atribut (p, np, c, u); diagram alir pemilihan jenis peta; batas kendali (UCL/LCL) versus batas spesifikasi (USL/LSL); pembagian zona serta aturan deteksi Western Electric dan Nelson; diagnosis pola tak alami; <em>process behavior chart</em> (pendekatan Wheeler); tinjauan ringkas CUSUM/EWMA; contoh numerik berlangkah; penerapan dan pemeliharaan lantai pabrik; serta integrasi dengan MSA (<em>Buku 29</em>) dan kapabilitas proses (<em>Buku 53</em>). TIDAK membahas pembuktian teori probabilitas mendalam (milik bidang <em>01 MATEMATIKA — rumpun Statistika</em>), tidak mengulang rumus penuh kapabilitas dan transformasi data tak normal (milik <em>Buku 53</em>), tidak membahas pelaksanaan studi Gage R&amp;R (milik <em>Buku 29</em>), dan tidak membahas manajemen proyek DMAIC atau 7 QC Tools (milik <em>Buku 55</em> dan <em>Buku 58</em>).</p>

<p><strong>Sumber Primer &amp; Otoritatif Utama:</strong> ISO 7870-2:2023 (<a href="https://cdn.standards.iteh.ai/samples/78859/6c83dddb94864b6596cb6bbe897b1cc9/ISO-7870-2-2023.pdf">ISO Sample PDF</a>); NIST/SEMATECH e-Handbook of Statistical Methods, Ch. 6 (<a href="https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm">NIST Ch. 6</a>, pembaruan 27 April 2022); ISO 22514-2:2017 (<a href="https://cdn.standards.iteh.ai/samples/71617/8152123015e24ae0bf029028cbb8d796/ISO-22514-2-2017.pdf">ISO Sample PDF</a>).</p>

<details>
<summary><h2>Bab 1: Filsafat Pengendalian Proses Statistik (SPC) dan Sinyal vs Kebisingan</h2></summary>
<p><strong>Catatan:</strong> Membedakan variasi alami (common cause) dari sinyal penyebab khusus (special cause) serta menetapkan posisi peta kendali dalam sistem mutu.</p>
  <details>
  <summary><h3>A. Variasi Penyebab Umum vs Penyebab Khusus</h3></summary>
  <p><strong>Catatan:</strong> Memahami dua sumber variasi proses agar insinyur tidak bereaksi berlebihan terhadap fluktuasi acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ciri, dampak, dan strategi penanganan variasi penyebab umum dan penyebab khusus menurut Shewhart.</p>
  <h4>Poin bahasan</h4><p>Definisi variasi penyebab umum (bawaan sistem, acak, stabil) dan penyebab khusus (gangguan teridentifikasi, tidak stabil); prinsip tindakan berbeda: stabilkan sistem vs ubah desain sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Common cause variation (noise / kebisingan); Special cause variation (signal / sinyal); Proses terkendali statistik (in statistical control).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati pola titik data dalam urutan waktu. 2. Tandai bila ada titik di luar batas kendali atau pola non-acak sebagai sinyal penyebab khusus. 3. Investigasi faktor 4M khusus untuk sinyal tersebut, bukan mengutak-atik mesin pada fluktuasi acak biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diameter poros berayun acak antara 19,98–20,02 mm (common cause), lalu tiba-tiba melonjak ke 20,08 mm setelah pergantian batch baja (special cause). Latihan: mengapa menaikkan offset mesin saat hanya muncul kebisingan acak justru memperburuk variasi? (Kunci: tindakan itu disebut tampering yang menambah variansi total sistem). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori probabilitas lanjut di balik kesalahan Tipe I dan II secara teoretis (rujuk 01 MATEMATIKA — Statistika).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi filosofis untuk seluruh Bab 2–18.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang mesin setiap kali satu buah pengukuran sedikit berbeda dari nilai nominal.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Kebisingan dan Sinyal pada Grafik Deret Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran urutan waktu (time order) dalam mengungkap pola yang tersembunyi pada histogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa informasi urutan pengambilan sampel wajib dipertahankan sebelum menghitung statistik ringkasan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan histogram statis vs grafik run/peta kendali; risiko kehilangan sinyal tren, lonjakan, atau siklus periodik bila data diurutkan ulang atau dirata-ratakan langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Deret waktu x(t) pada indeks sampel t = 1, 2, ..., k; pola alami vs pola tak alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat waktu, nomor shift, dan urutan produksi tiap pengamatan. 2. Plot titik secara kronologis sebelum membuat ringkasan distribusi. 3. Periksa tren naik/turun, pergeseran mendadak, atau lonjakan terisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua lot memiliki rata-rata dan simpangan baku identik, namun Lot A berfluktuasi acak sementara Lot B menanjak terus akibat keausan pahat. Latihan: apakah histogram mampu membedakan Lot A dari Lot B? (Kunci: tidak, karena histogram menghapus urutan waktu). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Analisis distribusi statis dan indeks Cp/Cpk penuh dibahas pada Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan peran Buku 53 (kapabilitas) dan Buku 54 (stabilitas waktu).</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan data dari terkecil ke terbesar sebelum memplotnya ke peta kendali.</p>
  </details>
  <details>
  <summary><h3>C. Sejarah Singkat Shewhart dan Evolusi Process Behavior Chart</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan konsep peta kendali Walter Shewhart (1924) hingga standar ISO 7870-2:2023.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip tiga sigma sebagai kompromi ekonomi antara alarm palsu dan keterlambatan deteksi.</p>
  <h4>Poin bahasan</h4><p>Latar belakang Bell Labs (1920-an); kontribusi Deming dan Wheeler dalam istilah process behavior chart; pembaruan standar ISO 8258:1991 ke ISO 7870-2:2013 dan edisi kedua ISO 7870-2:2023.</p>
  <h4>Definisi &amp; notasi</h4><p>UCL = CL + 3*sigma_stat; CL = pusat estimasi; LCL = CL - 3*sigma_stat; probabilitas alarm palsu normal sekitar 0,27% (1 dalam 370).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa batas 3-sigma dirancang untuk menyeimbangkan risiko mencari masalah yang tidak ada (Type I) dan melewatkan masalah nyata (Type II). 2. Gunakan standar ISO 7870-2:2023 sebagai acuan terminologi dan konstruksi resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas 2-sigma memicu alarm palsu sekitar 4,5% (hampir 1 dari 22 sampel normal), membuat operator cepat bosan dan mengabaikan peta kendali; batas 3-sigma menekan alarm palsu ke ~0,27%. Latihan: apa kepanjangan dan fungsi UCL/LCL? (Kunci: Upper/Lower Control Limit sebagai batas perilaku alami proses). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Peta kendali khusus tingkat lanjut seperti CUSUM dan EWMA hanya disinggung sebagai pembanding singkat.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman perbedaan batas kendali vs batas spesifikasi pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas 3-sigma sebagai angka magis yang menjamin 100% tanpa alarm palsu atau cacat.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan Buku 54 dalam Rumpun Pengendalian Mutu</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan Buku 54 dengan MSA (Buku 29), Statistik/Capability (Buku 53), DMAIC (Buku 55), dan 7 QC Tools (Buku 58).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara tepat kapan sebuah masalah manufaktur diselesaikan di Buku 54 versus buku tetangga.</p>
  <h4>Poin bahasan</h4><p>Alur kerja mutu terpadu: validasi alat ukur (Buku 29) → stabilitas peta kendali (Buku 54) → penilaian kapabilitas (Buku 53) → proyek perbaikan lintas fungsi (Buku 55).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta ekosistem buku Pengendalian Mutu dan Six Sigma.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan alat ukur sudah layak (%GRR memadai di Buku 29). 2. Gunakan peta kendali Buku 54 untuk mendeteksi dan menghilangkan penyebab khusus. 3. Setelah stabil, ukur kapabilitas di Buku 53.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila nilai pengamatan tampak melompat liar karena perbedaan dua operator membaca mikrometer, masalahnya bukan sinyal proses melainkan sistem pengukuran (Buku 29). Latihan: buku mana yang membahas rumus lengkap Cp, Cpk, Pp, dan Ppk? (Kunci: Buku 53). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi rumus kapabilitas mendalam maupun tata kelola proyek Six Sigma DMAIC.</p>
  <h4>Keterkaitan</h4><p>Menjadi rambu batas lintas buku sepanjang seluruh bab Buku 54.</p>
  <h4>Kesalahan umum</h4><p>Memasang peta kendali di atas alat ukur yang belum lolos studi Gage R&amp;R.</p>
  </details>
  <details>
  <summary><h3>E. Fase I (Pembelajaran) vs Fase II (Pemantauan Rutin)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tahap penetapan batas kendali awal dari tahap pemantauan produksi berkelanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan transisi yang benar dari batas kendali uji coba (Fase I) ke batas kendali standar operasional (Fase II).</p>
  <h4>Poin bahasan</h4><p>Tujuan Fase I (mengumpulkan 20–25 subgrup, membersihkan penyebab khusus teridentifikasi, menghitung batas awal) vs Fase II (menerapkan batas beku untuk pemantauan waktu-nyata dan deteksi cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas trial (parameter tak diketahui) vs batas standar (parameter ditetapkan/beku).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada Fase I, kumpulkan minimal 20–25 subgrup rasional tanpa perubahan desain besar. 2. Evaluasi peta sebaran (R atau S) terlebih dahulu, baru peta pusat (X-bar). 3. Setelah penyebab khusus terselesaikan dan dihitung ulang, bekukan batas untuk Fase II. 4. Tinjau ulang hanya saat terjadi perbaikan proses terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini baru mengumpulkan 25 subgrup; 2 subgrup di luar batas terbukti karena listrik padam sehingga dihapus dan batas dihitung ulang dari 23 subgrup bersih untuk dipakai sebagai batas Fase II bulan berikutnya. Latihan: mengapa batas kendali tidak boleh dihitung ulang otomatis setiap shift? (Kunci: pergeseran bertahap akan ikut terserap ke dalam batas baru sehingga sinyal menghilang). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Pengendalian otomatis umpan-balik (APC/PID) di luar cakupan peta kendali Shewhart.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 menuju pembedaan batas kendali vs spesifikasi pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyalin batas kendali Fase I yang masih memuat titik out-of-control langsung ke lembar kontrol operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Batas Kendali (UCL/LCL) vs Batas Spesifikasi (USL/LSL)</h2></summary>
<p><strong>Catatan:</strong> Menegaskan perbedaan mendasar antara 'suara proses' dan 'suara pelanggan' untuk menghentikan kekeliruan paling umum di lantai pabrik.</p>
  <details>
  <summary><h3>A. Suara Proses vs Suara Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan batas statistik internal dari toleransi fungsional produk pada gambar teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sumber, rumus, dan fungsi keputusan antara batas kendali dan batas spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Batas kendali dihitung dari data proses aktual (mengukur konsistensi/stabilitas); batas spesifikasi ditetapkan desain/pelanggan (mengukur kelayakan guna); mengapa keduanya berada pada skala berbeda (subgrup rata-rata vs unit individu).</p>
  <h4>Definisi &amp; notasi</h4><p>UCL/LCL = batas suara proses; USL/LSL = batas suara pelanggan (gambar teknik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung UCL/LCL dari variasi alami data proses (tanpa memasukkan angka USL/LSL). 2. Bandingkan USL/LSL hanya terhadap unit individu (peta I atau histogram kapabilitas di Buku 53). 3. Jangan pernah menggambar garis USL/LSL di atas peta X-bar rata-rata subgrup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesifikasi lubang adalah 10,00 ± 0,10 mm (LSL = 9,90; USL = 10,10). Jika rata-rata 5 lubang (X-bar) berada di 10,08 mm, sangat mungkin ada lubang individu di atas 10,10 mm sehingga memplot USL di peta X-bar memberi rasa aman palsu. Latihan: mengapa batas kendali X-bar lebih sempit daripada batas toleransi individu? (Kunci: karena simpangan baku rata-rata subgrup adalah sigma / akar(n), bukan sigma individu). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Rumus lengkap kapabilitas proses (Cp/Cpk) merujuk ke Buku 53.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep stabilitas Bab 1 menuju matriks empat kondisi proses pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan angka USL dan LSL sebagai batas kontrol UCL dan LCL di lembar peta kendali operator.</p>
  </details>
  <details>
  <summary><h3>B. Empat Kondisi Proses: Stabilitas vs Kesesuaian Spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan proses nyata ke dalam empat kuadran kondisi operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tindakan prioritas berbeda untuk setiap kombinasi stabil/tidak stabil dan mampu/tidak mampu.</p>
  <h4>Poin bahasan</h4><p>Kuadran ideal (stabil dan memenuhi spek); stabil tapi tak mampu (masalah sistem/variansi lebar, butuh desain/perbaikan proses); tak stabil tapi sementara memenuhi spek (berisiko gagal tiba-tiba); tak stabil dan tak mampu (krisis, tahan pengiriman &amp; stabilkan dulu).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks 2x2: (In Control / Out of Control) × (Capable / Not Capable).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji stabilitas lebih dulu lewat peta kendali. 2. Uji kesesuaian spesifikasi lewat histogram/kapabilitas (Buku 53). 3. Plot kondisi saat ini ke matriks 2x2. 4. Jalankan prioritas tindakan sesuai kuadran sebelum meluncurkan proyek perbaikan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin bubut menghasilkan 0% cacat bulan ini tetapi peta X-bar/R menunjukkan 4 titik keluar batas UCL (kondisi: tak stabil tapi memenuhi spek). Tanpa perbaikan, pergeseran berikutnya dapat langsung menciptakan scrap massal. Latihan: apa tindakan tepat pada proses stabil namun menghasilkan 5% cacat? (Kunci: perbaiki sistem/kurangi variansi atau pusatkan rata-rata, bukan mencari penyebab khusus harian). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Manajemen karantina produk cacat menyeluruh mengikuti prosedur ISO 9001 di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan hasil peta kendali langsung dengan keputusan kapabilitas Buku 53.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sinyal out-of-control selama produk kebetulan masih lulus inspeksi akhir.</p>
  </details>
  <details>
  <summary><h3>C. Risiko Memplot Batas Spesifikasi pada Peta X-bar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara numerik kesalahpahaman klasik perbandingan rata-rata subgrup terhadap toleransi komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa satu titik X-bar yang berada di dalam USL/LSL bisa tetap memuat unit cacat.</p>
  <h4>Poin bahasan</h4><p>Efek perataan dalam subgrup berukuran n; rumus hubungan sigma_Xbar = sigma / sqrt(n); ilustrasi numerik sebaran individu vs sebaran rata-rata subgrup.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_Xbar = sigma / sqrt(n) (selalu lebih kecil daripada sigma untuk n ≥ 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan visualisasi: peta X-bar hanya menampilkan CL, UCL, dan LCL. 2. Bila ingin memantau posisi terhadap spesifikasi, tampilkan histogram unit individu di panel terpisah atau gunakan peta Individu (I-MR). 3. Beri label jelas 'Nilai Rata-Rata Subgrup (n=...)' pada sumbu vertikal peta X-bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 4 dan sigma individu = 0,05 mm, maka sigma_Xbar = 0,025 mm. Bila LSL = 9,90 mm, USL = 10,10 mm, dan X-bar = 10,06 mm, satu subgrup [10,01; 10,02; 10,09; 10,12] lolos secara rata-rata tetapi mengandung 1 unit cacat (10,12 mm). Latihan: kapan batas spesifikasi boleh ditampilkan di peta kendali? (Kunci: hanya sebagai referensi sekunder pada peta individu I, tidak pada peta rata-rata X-bar). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Peta kendali penerimaan (acceptance control chart) tingkat lanjut tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemilihan jenis peta kendali variabel pada Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'Aman — masih di dalam toleransi' pada peta X-bar tanpa memeriksa nilai individu di dalamnya.</p>
  </details>
  <details>
  <summary><h3>D. Alarm Palsu dan Sensitivitas Deteksi (ARL)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep Average Run Length (ARL) untuk mengevaluasi kinerja batas kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan ARL_0 (saat proses stabil) dan ARL_1 (saat proses bergeser).</p>
  <h4>Poin bahasan</h4><p>Arti ARL_0 = 1/alpha (~370 subgrup pada batas 3-sigma tanpa aturan tambahan); arti ARL_1 (rata-rata jumlah subgrup sebelum pergeseran terdeteksi); trade-off mempersempit batas kendali vs lonjakan alarm palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>ARL_0 = 1 / P(alarm palsu | proses stabil); ARL_1 = 1 / P(deteksi | pergeseran terjadi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan p = 0,0027 (aturan 3-sigma dasar) → ARL_0 ≈ 370 subgrup. 2. Evaluasi apakah penambahan aturan run tambahan (Bab 11) menurunkan ARL_0 terlalu drastis. 3. Bandingkan nilai ARL_1 untuk pergeseran kecil (mis. 1 sigma) terhadap besar (mis. 3 sigma).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu subgrup diambil per jam, ARL_0 = 370 berarti rata-rata hanya muncul 1 alarm palsu setiap 370 jam (~15 hari operasi nonstop). Bila batas dipersempit ke 2-sigma (alpha = 0,0455), alarm palsu terjadi setiap 22 jam. Latihan: bila pergeseran 2-sigma memberi peluang deteksi p = 0,16 per subgrup, berapa ARL_1-nya? (Kunci: 1 / 0,16 = 6,25 subgrup). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan integral fungsi kekuatan (OC curve) kompleks dirujuk ke buku 01 MATEMATIKA — Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi risiko aturan tambahan Western Electric/Nelson di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan seluruh 8 aturan Nelson sekaligus tanpa menyadari bahwa ARL_0 bisa anjlok ke bawah 100 subgrup.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Tindakan Saat Terjadi Sinyal (OCAP)</h3></summary>
  <p><strong>Catatan:</strong> Merancang Out-of-Control Action Plan (OCAP) agar peta kendali menghasilkan aksi nyata, bukan sekadar hiasan dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bagan alir keputusan sederhana yang mencantumkan siapa melakukan apa dan kapan saat muncul sinyal.</p>
  <h4>Poin bahasan</h4><p>Elemen wajib OCAP: definisi pemicu sinyal, langkah verifikasi cepat (cek alat ukur/salah catat), isolasi produk sejak titik aman terakhir, investigasi akar penyebab, dan pencatatan tindakan korektif pada peta.</p>
  <h4>Definisi &amp; notasi</h4><p>OCAP = Out-of-Control Action Plan; batas karantina mundur (containment window).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan pemicu sinyal (mis. titik di luar UCL/LCL atau 8 titik satu sisi). 2. Periksa validitas data dan alat ukur dalam 5 menit pertama. 3. Tahan/periksa batch produksi sejak subgrup terkendali terakhir. 4. Jalankan perbaikan penyebab khusus, catat di log, dan verifikasi dengan minimal 3 subgrup normal berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila titik X-bar mesin injeksi keluar UCL, OCAP memerintahkan: (1) cek ulang suhu nozzle dan cetakan, (2) karantina kotak produk terakhir, (3) lapor teknisi proses bila suhu menyimpang, (4) tulis penyebab di belakang lembar peta kendali. Latihan: mengapa menuliskan catatan kejadian pada peta kendali sangat penting? (Kunci: membangun memori historis untuk mencegah masalah berulang). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Prosedur eskalasi manajemen krisis perusahaan tidak dibahas rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 menuju pemilihan jenis peta kendali pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasang peta kendali digital di layar besar tanpa menunjuk penanggung jawab saat muncul titik merah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Peta Pemilihan Jenis Peta Kendali (Variabel vs Atribut)</h2></summary>
<p><strong>Catatan:</strong> Menyediakan panduan logis memilih peta kendali yang tepat berdasarkan jenis data, ukuran sampel, dan struktur pengambilan subgrup.</p>
  <details>
  <summary><h3>A. Membedakan Data Variabel (Kontinu) vs Data Atribut (Diskret)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi tipe skala pengukuran agar tidak memakai rumus batas kendali yang salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan karakteristik mutu pabrik ke dalam kategori variabel, proporsi cacat, atau jumlah kecacatan.</p>
  <h4>Poin bahasan</h4><p>Data variabel (diukur dengan alat ukur: mm, kg, MPa, detik); data atribut biner/defective (lulus/gagal → p, np); data atribut hitungan/defects (jumlah goresan/titik las cacat per unit → c, u).</p>
  <h4>Definisi &amp; notasi</h4><p>Unit cacat (defective, binomial) vs jumlah ketidaksesuaian (defect, Poisson).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tanyakan: apakah karakteristik diukur pada skala kontinu? Jika ya, pilih peta variabel (Bab 5–7). 2. Jika tidak, tanyakan: apakah menghitung unit lulus/gagal (biner)? Jika ya, pilih p atau np (Bab 8). 3. Jika menghitung jumlah cacat per unit/area, pilih c atau u (Bab 9).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diameter poros (mm) → variabel (X-bar/R atau I-MR). Jumlah botol retak dari 200 botol (unit gagal) → p atau np. Jumlah gelembung udara pada 1 m2 pelat cat → c atau u. Latihan: satu panel bodi mobil bisa memiliki 3 goresan sekaligus. Apakah ini tipe p/np atau c/u? (Kunci: c/u, karena menghitung jumlah ketidaksesuaian per unit). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Pengubahan paksa data variabel menjadi lulus/gagal (attribute-ization) tidak dianjurkan karena membuang banyak informasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang utama sebelum masuk ke peta khusus Bab 5–9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta X-bar/R untuk data persentase barang gagal harian.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Alir Pemilihan Peta Data Variabel</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara X-bar/R, X-bar/S, atau Individuals–Moving Range (I-MR) sesuai ukuran subgrup n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pasangan peta variabel yang paling efisien dan akurat untuk pola produksi tertentu.</p>
  <h4>Poin bahasan</h4><p>n = 1 (batch kimia, laju produksi lambat, uji destruktif) → I-MR; 2 ≤ n ≤ 8 (subgrup kecil umum) → X-bar/R; n ≥ 9 atau komputasi otomatis → X-bar/S (efisiensi lebih tinggi daripada rentang R).</p>
  <h4>Definisi &amp; notasi</h4><p>n = ukuran subgrup rasional (jumlah pengamatan yang diambil dalam kondisi homogen).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah pengamatan dapat dikelompokkan dalam subgrup rasional berukuran n ≥ 2. 2. Bila n = 1 (hanya satu angka bermakna per waktu/batch), pilih peta I-MR. 3. Bila 2 ≤ n ≤ 8 dan perhitungan manual/sederhana, pilih X-bar/R. 4. Bila n ≥ 9 (atau pakai perangkat lunak), pilih X-bar/S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kimia hanya menguji 1 sampel viskositas per reaktor batch 8 jam → gunakan I-MR. Lini permesinan mengambil 5 poros berurutan tiap jam → gunakan X-bar/R. Sensor otomatis mengambil 12 bacaan per subgrup → gunakan X-bar/S. Latihan: mengapa peta R tidak disarankan untuk n = 15? (Kunci: rentang hanya memakai nilai maks dan min sehingga membuang informasi 13 titik tengah). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Peta median/R hanya dibahas singkat sebagai alternatif tahan pencilan bila dibutuhkan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 3 dengan Bab 5 (X-bar/R), Bab 6 (X-bar/S), dan Bab 7 (I-MR).</p>
  <h4>Kesalahan umum</h4><p>Membuat subgrup buatan berukuran n = 5 dari data batch independen harian hanya demi memakai peta X-bar/R.</p>
  </details>
  <details>
  <summary><h3>C. Diagram Alir Pemilihan Peta Data Atribut</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara p, np, c, dan u berdasarkan keseragaman ukuran sampel n dan tipe distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan peta atribut yang tepat tanpa melanggar asumsi Binomial atau Poisson.</p>
  <h4>Poin bahasan</h4><p>Binomial (defective): ukuran sampel tetap → np (atau p); ukuran sampel berubah-ubah → wajib p. Poisson (defect): area/unit inspeksi tetap → c (atau u); area/unit berubah-ubah → wajib u.</p>
  <h4>Definisi &amp; notasi</h4><p>n = ukuran sampel inspeksi; np = jumlah unit cacat; p = proporsi unit cacat; c = jumlah cacat; u = cacat per unit inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan apakah yang dicatat adalah jumlah unit cacat (defective) atau jumlah titik cacat (defect). 2. Periksa apakah ukuran sampel inspeksi konstan dari waktu ke waktu. 3. Jika berubah-ubah, wajib gunakan peta proporsi/laju (p atau u) dengan batas kendali bertingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi harian memeriksa jumlah baut cacat dari sampel berubah-ubah (antara 180 hingga 250 baut/hari) → wajib peta p. Inspeksi kain menghitung noda per roll berukuran tetap 100 m → boleh peta c. Latihan: mengapa peta np tidak sah jika jumlah unit yang diperiksa berubah tiap hari? (Kunci: karena ekspektasi jumlah cacat np otomatis naik/turun mengikuti besarnya n). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Overdispersion pada data atribut (Laney p'/u') disinggung sebagai catatan batas pada Bab 8–9.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan langsung menuju Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta c untuk memantau total cacat pabrik ketika jumlah jam operasi berubah-ubah tiap minggu.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Rasionalitas Pengambilan Subgrup (Rational Subgrouping)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep terpenting dalam desain SPC: meminimalkan variasi di dalam subgrup dan memaksimalkan peluang deteksi antar-subgrup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jadwal dan cara pengelompokan sampel agar variasi penyebab khusus terlihat jelas antar-subgrup.</p>
  <h4>Poin bahasan</h4><p>Ambil sampel berturut-turut dalam waktu singkat dari satu mesin/aliran (homogen di dalam subgrup); hindari mencampur dua shift atau dua rongga cetakan ke dalam satu subgrup; perbedaan konsekuensi salah subgrup.</p>
  <h4>Definisi &amp; notasi</h4><p>Subgrup rasional = kelompok unit yang dihasilkan di bawah kondisi proses seseragam mungkin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil n unit berurutan secara cepat (snapshot) pada satu mesin/kepala/rongga. 2. Jarak waktu antar-subgrup harus cukup untuk menangkap potensi drift/pergeseran. 3. Pisahkan peta kendali bila ada aliran paralel yang berbeda karakteristiknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika cetakan memiliki 4 rongga berbeda, mengambil 1 unit dari tiap rongga ke dalam 1 subgrup membuat variasi antar-rongga masuk ke peta R dan melebarkan batas X-bar sehingga menyembunyikan masalah. Yang benar: pantau per rongga atau strata jelas. Latihan: apa tujuan meminimalkan variasi dalam-subgrup? (Kunci: agar batas kendali X-bar sensitif terhadap pergeseran rata-rata antar-subgrup). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Desain pengambilan sampel penerimaan (ISO 2859) bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas data awal dengan ketajaman seluruh peta variabel Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan 5 potong secara acak dari seluruh kotak hasil satu shift lalu menyebutnya satu subgrup rasional.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Matriks Cepat Pemilihan Peta Kendali</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel rujukan satu halaman untuk pemilihan cepat di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan skenario industri dengan pasangan peta kendali yang tepat secara instan.</p>
  <h4>Poin bahasan</h4><p>Tujuh skenario utama: dimensi cepat (X-bar/R), sensor otomatis banyak (X-bar/S), batch/lambat (I-MR), % scrap n berubah (p), jumlah unit cacat n tetap (np), cacat per luas tetap (c), cacat per luas berubah (u).</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuh peta Shewhart utama ISO 7870-2:2023.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi tipe data. 2. Cek ukuran subgrup dan konsistensi ukuran sampel. 3. Pilih pasangan peta sesuai matriks. 4. Verifikasi apakah tersedia alternatif yang lebih hemat bila ada data variabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketebalan cat (mikrometer, n = 5/jam) → X-bar/R; hasil uji tekanan tangki (1 tangki/hari) → I-MR; goresan per batch papan PCB berjumlah bervariasi → u. Latihan: jika tersedia pengukuran numerik berat kemasan (gram), mana yang lebih sensitif: peta X-bar/R atau peta p (pass/fail)? (Kunci: peta X-bar/R karena data variabel jauh lebih kaya informasi daripada data biner). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Peta multivariat (Hotelling T2) berada di luar cakupan pengantar praktis buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 menuju persiapan data dan pemeriksaan asumsi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih peta atribut karena malas mencatat angka ukur sebenarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Persiapan Data, MSA, dan Asumsi Dasar Peta Kendali</h2></summary>
<p><strong>Catatan:</strong> Memastikan data yang masuk ke peta kendali bebas dari bias alat ukur, resolusi buruk, salah pencatatan, dan korelasi waktu yang merusak batas kendali.</p>
  <details>
  <summary><h3>A. Prasyarat Kelayakan Sistem Pengukuran (MSA)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak resolusi dan Gage R&amp;R terhadap kemampuan peta kendali membaca sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah alat ukur memiliki resolusi cukup agar peta R tidak terlihat 'berundak-undak'.</p>
  <h4>Poin bahasan</h4><p>Aturan resolusi (discrimination rule): jumlah kategori berbeda (ndc ≥ 5) dan resolusi alat ukur ≤ 1/10 variasi proses (rule of ten); mengapa chunking membuat batas kendali menyempit semu dan memicu alarm palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi efektif: minimal 5 tingkat nilai berbeda di dalam rentang variasi alami 6-sigma.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa jumlah nilai unik yang muncul di dalam peta R. 2. Bila lebih dari 25% nilai R sama dengan nol atau hanya muncul 2–3 angka diskret, curigai resolusi alat ukur kurang tajam. 3. Rujuk studi Gage R&amp;R lengkap ke Buku 29 sebelum meluncurkan peta kendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: variasi alami tebal lapisan adalah ±0,02 mm, tetapi mikrometer hanya membaca hingga 0,01 mm. Banyak subgrup memberi R = 0 sehingga batas kendali X-bar runtuh terlalu sempit dan memicu alarm palsu terus-menerus. Latihan: berapa nilai minimal ndc agar sistem ukur layak untuk pemantauan? (Kunci: minimal 5 kategori berbeda). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Metode pelaksanaan ANOVA Gage R&amp;R lengkap sepenuhnya dibahas pada Buku 29 (MSA).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prasyarat Buku 29 langsung ke keandalan peta R/S/I-MR.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan operator saat peta R bernilai nol berulang kali padahal alat ukurnya yang kurang presisi.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Pengamatan Hilang dan Salah Catat</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol transparan bila ada data terlewat dalam deret waktu produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga integritas urutan waktu tanpa mengarang nilai pengganti (imputasi semu).</p>
  <h4>Poin bahasan</h4><p>Mengapa mengisi titik kosong dengan rata-rata merusak variansi; cara memberi tanda 'mesin mati/tidak ada produksi' pada sumbu waktu; pencatatan ukuran subgrup yang berubah sementara (n berkurang).</p>
  <h4>Definisi &amp; notasi</h4><p>Status data hilang: tidak diproduksi vs gagal diukur vs salah ketik terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jangan menimpa sel kosong dengan angka nol atau nilai rata-rata. 2. Beri catatan waktu libur/berhenti pada sumbu horizontal. 3. Jika satu subgrup kehilangan 1 dari 5 bacaan, gunakan faktor batas kendali untuk n = 4 (atau gunakan peta X-bar/S).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: listrik padam selama 1 jam pada jam 14:00 sehingga tidak ada sampel. Biarkan titik jam 14:00 kosong dengan garis terputus dan keterangan 'listrik padam', bukan angka 0. Latihan: mengapa mengisi 0 sangat berbahaya bagi peta X-bar? (Kunci: angka nol akan menarik rata-rata turun drastis dan melebarkan R secara palsu). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Teknik imputasi statistik multivariat berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melindungi kemurnian data sebelum perhitungan batas Fase I Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengisi sel kosong di Excel dengan nol sehingga grafik langsung memberi alarm palsu.</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi Pengambilan Sampel dan Penentuan Ukuran Subgrup</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya inspeksi dengan kecepatan deteksi pergeseran proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan interval waktu antar-subgrup berdasarkan laju produksi dan riwayat stabilitas proses.</p>
  <h4>Poin bahasan</h4><p>Proses baru/tidak stabil → frekuensi tinggi; proses sudah stabil matang → frekuensi dapat direnggangkan; ukuran subgrup umum n = 4–5 untuk keseimbangan biaya dan daya deteksi pergeseran ≥ 1,5 sigma.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval sampling (T_s) vs waktu deteksi rata-rata (ARL_1 × T_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung volume produksi yang dihasilkan di antara dua subgrup (biaya risiko jika terjadi cacat tak terdeteksi). 2. Pilih n = 4 atau 5 untuk peta X-bar/R awal. 3. Sesuaikan frekuensi: perketat saat ada perubahan 4M, longgarkan secara bertahap setelah stabil berbulan-bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin stamping menghasilkan 1.000 potong/jam; bila subgrup diambil tiap 4 jam, pergeseran bisa merusak hingga 4.000 potong sebelum terdeteksi. Menurunkan interval menjadi tiap 1 jam memangkas risiko empat kali lipat. Latihan: apa dampak menaikkan ukuran subgrup dari n = 3 ke n = 5 pada lebar batas X-bar? (Kunci: batas menyempit sehingga lebih sensitif terhadap pergeseran rata-rata kecil). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Optimasi ekonomi model Duncan untuk desain peta kendali tidak dibahas matematis di sini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penentuan jumlah subgrup awal (k = 20–25) di Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sampel hanya sekali di akhir shift untuk mesin berkecepatan ribuan unit per jam.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah Subgrup Minimum untuk Estimasi Batas Fase I</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa batas kendali tidak boleh ditetapkan hanya dari 5 atau 10 subgrup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan ketersediaan minimal 20–25 subgrup rasional sebelum membekukan batas kendali.</p>
  <h4>Poin bahasan</h4><p>Ketidakstabilan estimasi simpangan baku pada sampel kecil; dampak faktor koreksi pada k = 5 vs k = 25; opsi short-run atau batas sementara yang diberi label tegas 'Sementera' bila produksi pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>k = jumlah subgrup awal (rekomendasi umum ISO 7870-2:2023: k ≥ 20 hingga 25 subgrup).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah subgrup yang tersedia. 2. Bila k ≥ 25, gunakan batas Fase I standar. 3. Bila 10 ≤ k kurang dari 25, tandai batas sebagai 'Sementara' dan perbarui setelah mencapai 25 subgrup. 4. Bila k kurang dari 10, gunakan run chart biasa tanpa batas 3-sigma kaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batch pertama hanya menghasilkan 8 subgrup. Memplot garis 3-sigma dari 8 subgrup sangat berisiko meleset sehingga lebih tepat memakai run chart dan garis median hingga terkumpul 25 subgrup. Latihan: berapa total pengamatan jika k = 25 dengan n = 4? (Kunci: 25 × 4 = 100 pengamatan). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Metode peta kendali short-run (DNOM/Z-MR) hanya disinggung sebagai catatan praktis.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat awal sebelum menghitung batas pada Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Langsung membekukan batas kendali tahunan dari hanya 6 subgrup pertama hari peluncuran.</p>
  </details>
  <details>
  <summary><h3>E. Asumsi Independensi dan Bahaya Autokorelasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali data deret waktu kontinu (suhu, tekanan, laju alir) yang saling berkorelasi antar-waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi autokorelasi sederhana yang menyebabkan banjir alarm palsu pada peta Shewhart standar.</p>
  <h4>Poin bahasan</h4><p>Perbedaan data manufaktur diskret (poros independen) vs proses kontinu (tangki kimia, oven berinersia termal); ciri grafik berayun lambat seperti gelombang; dampak pada moving range yang terlalu kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Autokorelasi lag-1 (r_1): korelasi antara x_t dan x_(t-1); signifikan bila |r_1| jauh melampaui 2 / sqrt(N).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati apakah setiap titik cenderung sangat dekat dengan titik sebelumnya (pola berkelok mulus). 2. Cek nilai korelasi lag-1 bila data berasal dari sensor waktu-nyata berfrekuensi tinggi. 3. Jika autokorelasi tinggi, renggangkan jarak waktu sampling atau gunakan model residual/deret waktu sebelum memplot peta kendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu oven dicatat setiap 5 detik; karena inersia panas tinggi, r_1 = 0,95 sehingga moving range sangat kecil dan hampir seluruh titik tampak di luar batas I-MR. Melonggarkan sampling menjadi tiap 15 menit menurunkan r_1 mendekati nol. Latihan: mengapa autokorelasi positif membuat batas kendali I-MR terlalu sempit? (Kunci: karena selisih dua bacaan berdekatan menjadi jauh lebih kecil daripada variasi sejati proses). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan deret waktu ARIMA penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kehati-hatian peta Individu (Bab 7) dan pengenalan pola palsu (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta I-MR langsung pada pembacaan sensor per detik dari proses termal atau tekanan fluida.</p>
  </details>
  <details>
  <summary><h3>F. Uji Cepat Non-Normalitas pada Data Awal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketahanan (robustness) peta X-bar berkat Teorema Limit Pusat dibanding kepekaan peta Individu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan peta kendali tetap aman dipakai dan kapan data miring perlu diperiksa ulang.</p>
  <h4>Poin bahasan</h4><p>Peta X-bar relatif tahan ketidaknormalan ringan karena efek perataan subgrup (n ≥ 4–5); peta I-MR sangat peka terhadap kemencengan kuat; rujukan ke uji normalitas dan transformasi di Buku 53.</p>
  <h4>Definisi &amp; notasi</h4><p>Central Limit Theorem (CLT): distribusi rata-rata subgrup mendekati normal saat n bertambah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk peta X-bar/R (n ≥ 4), periksa sekilas bentuk sebaran terhadap adanya puncak ganda atau pencilan ekstrem. 2. Untuk peta I-MR (n = 1), wajib periksa kemencengan menggunakan histogram/Q-Q plot (Buku 53). 3. Bila sangat miring pada I-MR (mis. kekasaran/kebocoran), pertimbangkan transformasi atau batas kuantil sebelum menetapkan alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data waktu tunggu miring ke kanan kuat; memplot langsung ke peta I-MR memicu banyak alarm palsu di atas UCL. Setelah transformasi logaritma natural (atau evaluasi berbasis median), sinyal palsu mereda. Latihan: mana yang lebih tahan terhadap distribusi miring: peta X-bar (n = 5) atau peta Individu (n = 1)? (Kunci: peta X-bar karena adanya efek perataan subgrup). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Detail uji normalitas Anderson–Darling dan ISO 5479:1997 sepenuhnya dibahas di Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 menuju konstruksi lengkap peta X-bar/R pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji normalitas ketat hanya pada data X-bar sambil mengabaikan kemencengan kuat pada peta I-MR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Peta Kendali X-bar dan R (Rata-Rata dan Rentang)</h2></summary>
<p><strong>Catatan:</strong> Membedah rumus, konstanta, urutan pembacaan (R dulu baru X-bar), dan contoh numerik berlangkah untuk pasangan peta paling populer di manufaktur.</p>
  <details>
  <summary><h3>A. Menghitung Rata-Rata Subgrup, Rentang, dan Garis Tengah</h3></summary>
  <p><strong>Catatan:</strong> Membangun fondasi numerik dari tabel data pengamatan subgrup rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung X-bar_i, R_i, X-double-bar, dan R-bar secara akurat dari data produksi.</p>
  <h4>Poin bahasan</h4><p>Rumus rata-rata tiap subgrup (i = 1..k), rentang R_i = maks - min; rata-rata global X-double-bar dan rata-rata rentang R-bar; pemetaan kolom lembar kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>X-bar_i = sum(x_ij)/n; R_i = max(x_i) - min(x_i); X-double-bar = sum(X-bar_i)/k; R-bar = sum(R_i)/k.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun data ke dalam k baris subgrup dengan n kolom pengamatan. 2. Hitung X-bar_i dan R_i untuk setiap baris. 3. Hitung rata-rata seluruh X-bar_i menjadi X-double-bar (CL peta X-bar). 4. Hitung rata-rata seluruh R_i menjadi R-bar (CL peta R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu subgrup n = 5 memiliki ukuran [20,01; 19,99; 20,02; 20,00; 20,03]. Maka X-bar = 20,010 mm dan R = 20,03 - 19,99 = 0,040 mm. Latihan: jika 25 subgrup menghasilkan jumlah X-bar = 500,25 mm dan jumlah R = 1,00 mm, berapa X-double-bar dan R-bar? (Kunci: X-double-bar = 20,010 mm dan R-bar = 0,040 mm). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan rumus manual untuk n besar (n ≥ 9) dialihkan ke peta X-bar/S di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah hitung pertama sebelum menerapkan konstanta pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Membagi R-bar dengan n untuk memperoleh batas kendali X-bar alih-alih menggunakan faktor A2.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta Shewhart (A2, D3, D4) dan Rumus Batas Kendali</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas UCL dan LCL resmi untuk peta X-bar dan peta R sesuai ukuran subgrup n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung UCL dan LCL peta X-bar dan R menggunakan konstanta baku ISO 7870-2:2023.</p>
  <h4>Poin bahasan</h4><p>Daftar konstanta n = 2..6 (mis. n=5: A2=0,577, D3=0, D4=2,114; n=4: A2=0,729, D3=0, D4=2,282; n=3: A2=1,023, D3=0, D4=2,574); mengapa D3 = 0 untuk n ≤ 6 (rentang tidak mungkin negatif).</p>
  <h4>Definisi &amp; notasi</h4><p>X-bar: UCL = X-double-bar + A2*R-bar, LCL = X-double-bar - A2*R-bar; R: UCL = D4*R-bar, LCL = D3*R-bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca konstanta A2, D3, D4 sesuai nilai n dari tabel standar ISO 7870-2:2023. 2. Hitung batas kendali peta R terlebih dahulu (D3*R-bar dan D4*R-bar). 3. Hitung batas kendali peta X-bar (X-double-bar ± A2*R-bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 5, X-double-bar = 20,010 mm, R-bar = 0,040 mm (A2 = 0,577, D3 = 0, D4 = 2,114). Peta R: UCL_R = 0,0846 mm, LCL_R = 0. Peta X-bar: UCL_X = 20,010 + 0,0231 = 20,0331 mm, LCL_X = 19,9869 mm. Latihan: jika n = 4 dan R-bar = 0,050 mm, hitung UCL_R. (Kunci: 2,282 × 0,050 = 0,1141 mm). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Derivasi matematis tabel faktor d2, d3, A2, D3, D4 dirujuk ke buku 01 MATEMATIKA — Statistika.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perhitungan CL Subbab A menuju aturan interpretasi Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai A2 untuk n = 5 ketika data subgrup aktual hanya berukuran n = 4.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Emas Pembacaan: Evaluasi Peta R Sebelum Peta X-bar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa peta rata-rata tidak boleh ditafsirkan sebelum peta sebaran (R) terbukti terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan urutan diagnostik wajib saat membaca pasangan peta X-bar dan R.</p>
  <h4>Poin bahasan</h4><p>Alasan statistik: batas kendali peta X-bar bergantung langsung pada R-bar; bila peta R tidak terkendali, nilai R-bar terkontaminasi sehingga batas X-bar menjadi tidak sah; ilustrasi false alarm atau sinyal tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan evaluasi wajib: (1) Peta R → (2) Jika R bersih, baca Peta X-bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa semua titik dan pola pada peta R terlebih dahulu. 2. Bila ada titik keluar UCL_R, cari penyebab khusus variasi (mis. kelonggaran mesin, operator berbeda, batch bahan campuran). 3. Setelah variasi terkendali dan R-bar diperbarui, barulah evaluasi peta X-bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah titik lonjakan ekstrim pada subgrup 12 membuat R_12 = 0,15 mm (jauh di atas UCL_R = 0,085 mm). Karena R-bar ikut membengkak, batas X-bar melebar semu sehingga pergeseran rata-rata pada subgrup 15–20 gagal terdeteksi. Latihan: apa yang terjadi pada batas X-bar jika satu titik R ekstrem dihapus karena penyebab khusus terbukti? (Kunci: R-bar turun sehingga batas X-bar menyempit ke ukuran sejati proses). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Langkah serupa berlaku persis untuk pasangan peta X-bar dan S (Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan peta R langsung ke validitas estimasi sigma_within di Buku 53.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari tren di peta X-bar sambil mengabaikan tiga titik di atas UCL pada peta R.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Ulang Batas Kendali Fase I Setelah Eliminasi Penyebab Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan prosedur iteratif membersihkan batas kendali dari gangguan terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbarui R-bar, X-double-bar, UCL, dan LCL secara sah setelah investigasi penyebab khusus.</p>
  <h4>Poin bahasan</h4><p>Syarat mutlak penghapusan subgrup (harus ada bukti fisik penyebab khusus, bukan sekadar karena di luar garis); iterasi ulang hingga seluruh subgrup tersisa berada di dalam kendali; larangan menghapus terlalu banyak titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas trial (iterasi 1) → batas revisi (iterasi bersih) → batas operasional Fase II.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai subgrup di luar kendali pada peta R; investigasi bukti fisik. 2. Bila terbukti ada penyebab khusus, keluarkan subgrup itu dari perhitungan (tandai di peta sebagai 'dikeluarkan — alasan'). 3. Hitung ulang batas R; bila bersih, lanjutkan membersihkan peta X-bar. 4. Simpan batas akhir untuk pemantauan Fase II.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 25 subgrup (n = 5), subgrup 9 memiliki R_9 = 0,12 mm akibat pahat patah. Setelah subgrup 9 dikeluarkan dari kalkulasi, R-bar turun dari 0,044 menjadi 0,040 mm dan seluruh 24 subgrup tersisa berada di dalam kendali. Latihan: bolehkah menghapus titik di luar batas jika tidak ada catatan penyebab khusus yang ditemukan? (Kunci: tidak, investigasi lebih lanjut atau pertahankan titik tersebut dengan catatan terbuka). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Audit log pengecualian data lengkap selaras dengan aturan dokumentasi Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menutup fase uji coba menuju pemantauan harian Fase II.</p>
  <h4>Kesalahan umum</h4><p>Menghapus berulang-ulang 40% titik data sampai semua titik sisanya rapi di dalam batas kendali.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Numerik Lengkap Peta X-bar/R pada Dimensi Poros</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan satu studi mini hitungan lengkap dari 10 subgrup ringkas hingga plot kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi perhitungan manual UCL/LCL, evaluasi peta R, dan interpretasi peta X-bar.</p>
  <h4>Poin bahasan</h4><p>Data simulasi ringkas 10 subgrup (n = 4, A2 = 0,729, D3 = 0, D4 = 2,282); perhitungan CL, UCL, LCL; pembacaan sinyal dan estimasi sigma_within = R-bar / d2 (d2 = 2,059).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan contoh: k = 10 (ilustrasi cepat), n = 4, X-double-bar = 15,002 mm, R-bar = 0,040 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung UCL_R = 2,282 × 0,040 = 0,091 mm; LCL_R = 0. 2. Konfirmasi seluruh R_i kurang dari 0,091 mm. 3. Hitung UCL_X = 15,002 + 0,729 × 0,040 = 15,031 mm; LCL_X = 14,973 mm. 4. Plot dan periksa titik X-bar. 5. Estimasi sigma_within = 0,040 / 2,059 = 0,0194 mm untuk diteruskan ke Buku 53.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila subgrup 8 menunjukkan X-bar = 15,038 mm (melampaui UCL_X = 15,031 mm), maka terdapat sinyal pergeseran rata-rata ke atas yang wajib memicu OCAP. Latihan: jika semua 10 titik berada di dalam batas, apakah angka ini sudah cukup untuk dibekukan menjadi batas tahunan? (Kunci: belum, perlu minimal 20–25 subgrup sesuai Bab 4.D). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan indeks Cp/Cpk lanjutan dikerjakan pada Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 menuju alternatif presisi tinggi peta X-bar/S pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus d2 = 2,326 (milik n = 5) untuk subgrup berukuran n = 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peta Kendali X-bar dan S (Rata-Rata dan Simpangan Baku)</h2></summary>
<p><strong>Catatan:</strong> Menangani subgrup berukuran sedang hingga besar (n ≥ 9) atau pengukuran otomatis menggunakan simpangan baku sampel S.</p>
  <details>
  <summary><h3>A. Kapan Memilih Peta X-bar/S Dibanding X-bar/R</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan efisiensi statistik simpangan baku sampel S saat ukuran subgrup membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara tepat batas ukuran subgrup dan kondisi perangkat lunak yang mengutamakan peta S.</p>
  <h4>Poin bahasan</h4><p>Perbandingan efisiensi R vs S (relatif sama pada n ≤ 5; S jelas lebih unggul pada n ≥ 9); kemudahan komputasi otomatis di era sensor/CMM; ketahanan lebih baik terhadap variasi dalam subgrup besar.</p>
  <h4>Definisi &amp; notasi</h4><p>S_i = sqrt(sum((x_ij - X-bar_i)^2) / (n - 1)); S-bar = sum(S_i) / k.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa ukuran subgrup n. 2. Bila n ≥ 9 atau pencatatan dilakukan dengan spreadsheet/software SPC, pilih X-bar/S. 3. Bila data berasal dari subgrup kecil (n = 4–5) namun dicatat manual di kertas, X-bar/R tetap praktis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini pemeriksaan kamera otomatis mengukur 15 baut per sampel setiap jam → peta X-bar/S menangkap perubahan sebaran jauh lebih akurat dibanding X-bar/R. Latihan: mengapa efisiensi peta R merosot tajam pada n = 15? (Kunci: R hanya menggunakan dua nilai ekstrem dan mengabaikan 13 pengamatan lainnya). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian variansi estimator R vs S dirujuk ke buku 01 MATEMATIKA — Statistika.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5 untuk skenario ukuran subgrup lebih besar.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai rumus rentang R untuk subgrup berukuran n = 20 pada sistem otomatis.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta Shewhart (A3, B3, B4) dan Rumus Batas Kendali</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas kendali X-bar/S dengan konstanta koreksi bias yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor A3, B3, dan B4 pada tabel standar ISO 7870-2:2023.</p>
  <h4>Poin bahasan</h4><p>Nilai konstanta umum: n = 5 (A3=1,427, B3=0, B4=2,089), n = 10 (A3=0,975, B3=0,284, B4=1,716), n = 15 (A3=0,789, B3=0,428, B4=1,572); kemunculan LCL_S lebih dari 0 mulai n ≥ 6.</p>
  <h4>Definisi &amp; notasi</h4><p>X-bar: UCL = X-double-bar + A3*S-bar, LCL = X-double-bar - A3*S-bar; S: UCL = B4*S-bar, LCL = B3*S-bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung S_i tiap subgrup dengan pembagi (n - 1). 2. Hitung rata-rata S-bar dan X-double-bar. 3. Ambil A3, B3, B4 sesuai ukuran subgrup n. 4. Hitung batas S (B3*S-bar dan B4*S-bar) lalu batas X-bar (X-double-bar ± A3*S-bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 10, X-double-bar = 50,00 mm dan S-bar = 0,10 mm (A3 = 0,975, B3 = 0,284, B4 = 1,716). Peta S: UCL_S = 0,1716 mm, LCL_S = 0,0284 mm. Peta X-bar: UCL_X = 50,0975 mm, LCL_X = 49,9025 mm. Latihan: apa arti titik pada peta S yang jatuh DI BAWAH LCL_S = 0,0284 mm? (Kunci: sinyal positif bahwa variasi tiba-tiba mengecil secara signifikan—atau perlu dicek adanya pembulatan/sensor macet). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Faktor c4 dan hubungannya dengan sigma_within dibahas pada Subbab D dan Buku 53.</p>
  <h4>Keterkaitan</h4><p>Sejajar secara struktur dengan rumus Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur konstanta A2 milik R-bar ke dalam rumus yang memakai S-bar.</p>
  </details>
  <details>
  <summary><h3>C. Menangani Ukuran Subgrup yang Berubah-Ubah (Variable n)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan keluwesan peta X-bar/S ketika jumlah sampel per periode tidak selalu sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata terbobot S-bar dan batas kendali bertingkat untuk ukuran subgrup n_i yang bervariasi.</p>
  <h4>Poin bahasan</h4><p>Kondisi lapangan (data hilang, laju produksi berubah); rumus rata-rata terbobot X-double-bar dan S-bar berbasis (n_i - 1); batas kendali bertingkat (stepped limits) mengikuti masing-masing n_i.</p>
  <h4>Definisi &amp; notasi</h4><p>X-double-bar = sum(n_i * X-bar_i) / sum(n_i); S-bar = sqrt(sum((n_i - 1)*S_i^2) / sum(n_i - 1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika variasi ukuran subgrup kecil (mis. sesekali n = 9 atau 11 di sekitar 10), boleh pakai batas rata-rata dengan verifikasi titik dekat batas. 2. Bila variasi lebar (mis. n = 5 hingga 20), hitung batas kendali UCL_i dan LCL_i terpisah untuk tiap subgrup n_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: subgrup 1–20 berukuran n = 10, tetapi subgrup 21 hanya berisi n = 6 karena perawatan mesin. Batas kendali subgrup 21 wajib melebar (A3 untuk n = 6 = 1,287, bukan 0,975). Latihan: mengapa titik pada subgrup lebih kecil cenderung lebih sering tampak keluar batas bila batas rata-rata dipaksakan? (Kunci: karena variasi rata-rata sampel kecil secara alami lebih besar). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Untuk data berfluktuasi ekstrem, alternatif peta Z terstandarisasi dapat dipertimbangkan pada tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjaga keakuratan analisis ketika prinsip ukuran tetap Bab 5 sulit dipenuhi.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata sederhana dari S_i tanpa bobot saat ukuran subgrup berbeda jauh.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Sigma Dalam-Subgrup (S-bar/c4) dan Koneksi ke Buku 53</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran peta S stabil secara langsung ke perhitungan Cp/Cpk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi sigma_within tanpa bias menggunakan konstanta c4.</p>
  <h4>Poin bahasan</h4><p>Mengapa S-bar sedikit bias ke bawah untuk mengestimasi sigma; konstanta c4 (n = 5: 0,9400; n = 10: 0,9727; n = 15: 0,9823); perbandingan langsung dengan R-bar/d2.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_within = S-bar / c4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan peta S berada dalam kendali statistik (tidak ada titik di luar B3/B4). 2. Bagi S-bar dengan nilai c4 sesuai ukuran subgrup n. 3. Gunakan sigma_within tersebut untuk menghitung Cp dan Cpk pada Buku 53.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada subgrup n = 10 yang stabil dengan S-bar = 0,0973 mm, maka sigma_within = 0,0973 / 0,9727 = 0,1000 mm. Latihan: makin besar ukuran subgrup n, mendekati angka berapakah nilai konstanta c4? (Kunci: mendekati 1,0000). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang contoh lengkap perhitungan Cp/Cpk yang sudah ada di Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan numerik resmi dari Buku 54 ke Buku 53.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai S-bar tanpa dibagi c4 pada ukuran subgrup kecil.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Sinyal Variasi Mengecil di Bawah LCL_S</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan secara cerdas titik yang jatuh di bawah batas bawah peta S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perbaikan proses nyata dari gejala gangguan alat ukur atau manipulasi data.</p>
  <h4>Poin bahasan</h4><p>Sinyal di bawah LCL_S tetap merupakan penyebab khusus (special cause); kemungkinan baik (bahan baku lebih seragam, setelan baru berhasil) vs kemungkinan buruk (sensor macet/frozen, pembulatan kasar, operator menyalin angka sebelumnya).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik di bawah LCL_S = variasi dalam subgrup jauh lebih kecil dari ekspektasi normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jangan otomatis mengabaikan titik di bawah LCL_S. 2. Periksa fisik: apakah ada perbaikan nyata atau alat ukur tersangkut/membaca konstan. 3. Bila perbaikan nyata terverifikasi, dokumentasikan untuk dibakukan; bila sensor rusak, perbaiki alat ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada peta S diameter injeksi, 3 subgrup berturut-turut menunjukkan S mendekati 0,000. Setelah diperiksa, perangkat CMM sempat gagal memperbarui pembacaan sehingga mencetak nilai yang sama berulang kali. Latihan: bila ternyata perbaikan nosel baru benar-benar menurunkan S secara permanen, apa yang harus dilakukan? (Kunci: verifikasi keberlanjutan lalu hitung ulang batas Fase II baru). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 menuju skenario pengamatan tunggal (I-MR) pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembacaan dua arah pada peta sebaran.</p>
  <h4>Kesalahan umum</h4><p>Merayakan S = 0 sebagai kesempurnaan mutlak tanpa mengecek kemungkinan sensor macet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Peta Kendali Individu dan Rentang Bergerak (I-MR)</h2></summary>
<p><strong>Catatan:</strong> Menangani situasi ketika setiap periode atau batch hanya menghasilkan satu pengamatan tunggal yang bermakna (n = 1).</p>
  <details>
  <summary><h3>A. Situasi Industri yang Mewajibkan Peta I-MR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konteks nyata di mana pengelompokan subgrup n ≥ 2 tidak efisien atau tidak masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi skenario manufaktur dan proses kontinu yang cocok untuk peta I-MR.</p>
  <h4>Poin bahasan</h4><p>Uji destruktif mahal (uji ledak, uji kuat tarik), batch kimia lambat (1 batch/hari), metrik akuntansi/mutu bulanan, dan fitur produk produksi volume sangat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>I = Individual value (x_i); MR = Moving Range |x_i - x_(i-1)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah hanya tersedia satu angka valid per batch/periode. 2. Susun data secara kronologis. 3. Hitung MR_i untuk setiap pasangan data berurutan (mulai baris ke-2 sehingga ada k - 1 nilai MR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik cat hanya membuat 1 batch per hari dan mengukur viskositas 1 kali per batch; karena tiap batch unik, tidak rasional menggabungkan 4 hari berbeda menjadi satu subgrup → wajib I-MR. Latihan: dari 25 data individu, berapa jumlah nilai MR yang dihasilkan? (Kunci: 24 nilai MR). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Untuk proses berfrekuensi sensor detik dengan korelasi tinggi, rujuk catatan autokorelasi Bab 4.E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dua peta subgrup Bab 5–6 untuk kasus n = 1.</p>
  <h4>Kesalahan umum</h4><p>Mengelompokkan 5 angka harian menjadi satu subgrup X-bar hanya untuk meniru format laporan otomotif.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Batas Kendali Peta I dan Peta MR</h3></summary>
  <p><strong>Catatan:</strong> Menghitung garis tengah dan batas 3-sigma menggunakan konstanta baku rentang bergerak 2 titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor 2,66 (yaitu 3 / d2 untuk d2 = 1,128) dan D4 = 3,267 secara tepat.</p>
  <h4>Poin bahasan</h4><p>Rumus CL, UCL, dan LCL untuk peta I dan peta MR (rentang bergerak w = 2); estimasi sigma_within = MR-bar / 1,128; alasan LCL_MR = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>I: UCL = X-bar + 2,66*MR-bar, LCL = X-bar - 2,66*MR-bar; MR: UCL = 3,267*MR-bar, LCL = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung X-bar dari seluruh k data individu. 2. Hitung MR_i = |x_i - x_(i-1)| lalu rata-ratakan menjadi MR-bar. 3. Hitung batas MR (0 dan 3,267 * MR-bar). 4. Evaluasi peta MR dulu; bila stabil, hitung batas I (X-bar ± 2,66 * MR-bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 20 pengukuran didapatkan X-bar = 100,0 dan MR-bar = 2,0. Peta MR: UCL_MR = 6,534, LCL_MR = 0. Peta I: UCL_I = 105,32, LCL_I = 94,68. Estimasi sigma_within = 2,0 / 1,128 = 1,773. Latihan: dari mana asal angka 2,66 pada peta I? (Kunci: 3 / d2 untuk w = 2, yaitu 3 / 1,128 = 2,6596 ≈ 2,66). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Untuk rentang bergerak span w ≥ 3, gunakan nilai d2 dan D4 sesuai tabel ISO 7870-2:2023.</p>
  <h4>Keterkaitan</h4><p>Mengikuti prinsip evaluasi variasi-dulu-baru-pusat dari Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus simpangan baku keseluruhan (STDEV.S) langsung di batas kendali I ketika terdapat tren atau lonjakan.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Peta I-MR Peka terhadap Ketidaknormalan dan Outlier</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keterbatasan peta n = 1 karena tidak adanya efek perataan Teorema Limit Pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi bentuk distribusi dan meredam distorsi MR-bar akibat satu lonjakan ekstrem.</p>
  <h4>Poin bahasan</h4><p>Satu nilai outlier x_k menaikkan DUA nilai MR sekaligus (MR_k dan MR_(k+1)); kepekaan terhadap distribusi miring; opsi menggunakan median moving range (mMR) sebagai estimasi tahan pencilan bila diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>mMR = median dari seluruh nilai MR_i; faktor batas alternatif 3,145 * mMR.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa peta MR terhadap lonjakan kembar bersebelahan yang berasal dari satu titik ekstrem. 2. Periksa histogram/Q-Q plot data individu (Buku 53). 3. Bila data sangat miring, lakukan transformasi (mis. logaritma) atau uji kecocokan distribusi sebelum mengunci batas I-MR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu kesalahan ketik menaikkan x_10 dari 10 menjadi 50; akibatnya MR_10 = 40 dan MR_11 = 40 sekaligus melambungkan MR-bar dan melebarkan batas kendali I secara ekstrem. Latihan: mengapa median MR (mMR) lebih tahan terhadap satu salah ketik tersebut? (Kunci: karena median tidak terpengaruh besarnya nilai paling ekstrem). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan transformasi Box–Cox/Johnson lengkap berada di Buku 53 Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 4.F dengan praktik nyata peta I-MR.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan satu salah ketik ekstrem berada di dalam perhitungan MR-bar lalu mengklaim proses sangat stabil.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Peta I dan MR Secara Bersamaan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari alarm palsu ganda akibat korelasi antar-titik pada peta MR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pergeseran tingkat (level shift) dari peningkatan volatilitas sejati pada pasangan I-MR.</p>
  <h4>Poin bahasan</h4><p>Sifat nilai MR berurutan yang saling berkorelasi (berbagi satu observasi); cara membaca lonjakan tunggal di peta I yang otomatis memicu lonjakan MR; kehati-hatian menerapkan aturan run pada peta MR.</p>
  <h4>Definisi &amp; notasi</h4><p>Korelasi MR_i dan MR_(i+1): keduanya bergantung pada x_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca peta MR terlebih dahulu untuk menemukan lompatan mendadak antar-pasangan data. 2. Cocokkan tanggal/nomor titik MR tinggi dengan peta I untuk melihat apakah penyebabnya adalah satu outlier atau perubahan tingkat permanen. 3. Jangan menerapkan aturan Western Electric/Nelson panjang secara kaku pada peta MR karena nilai MR berkorelasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mesin berpindah ke lot baja lebih tebal, hanya satu nilai MR tepat di titik transisi yang melambung tinggi, sementara nilai MR sesudahnya kembali rendah meskipun peta I sudah berada di tingkat atas baru. Latihan: bolehkah menerapkan aturan '9 titik berturut-turut satu sisi' pada peta MR? (Kunci: tidak disarankan karena MR berkorelasi dan berdistribusi miring ke kanan). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Aturan deteksi pola run pada peta I tetap boleh diterapkan secara hati-hati (lihat Bab 11).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan interpretasi sinyal lanjutan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencari dua masalah terpisah ketika satu lonjakan tunggal di peta I memunculkan dua titik tinggi bersebelahan di peta MR.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Numerik Lengkap Peta I-MR untuk Batch Kimia</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan contoh perhitungan menyeluruh dari data konsentrasi 12 batch hingga batas kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tabel MR, CL, UCL/LCL, serta menafsirkan satu anomali batch.</p>
  <h4>Poin bahasan</h4><p>Data 12 batch konsentrasi (mg/L); perhitungan kolom MR_2 hingga MR_12; penghitungan X-bar dan MR-bar; identifikasi titik keluar batas dan rekomendasi OCAP.</p>
  <h4>Definisi &amp; notasi</h4><p>Data contoh: 12 nilai di sekitar 45,0 mg/L dengan MR-bar = 1,40 mg/L.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung MR untuk setiap pasangan berurutan (11 nilai). 2. Jumlahkan dan bagi 11 untuk mendapat MR-bar = 1,40 mg/L. 3. Hitung UCL_MR = 3,267 × 1,40 = 4,57 mg/L; LCL_MR = 0. 4. Hitung UCL_I = 45,0 + 2,66 × 1,40 = 48,72 mg/L; LCL_I = 41,28 mg/L. 5. Periksa seluruh titik terhadap batas dan pola.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batch ke-9 bernilai 49,5 mg/L (melebihi UCL_I = 48,72 mg/L) dan MR_9 = 5,0 mg/L (melebihi UCL_MR = 4,57 mg/L). Penelusuran menunjukkan katup takaran katalis sempat tersumbat. Latihan: jika nilai MR_9 = 5,0 dikeluarkan setelah terbukti penyebab khusus, apakah MR_10 juga perlu ditinjau? (Kunci: ya, karena MR_10 = |x_10 - x_9| ikut mengandung nilai anomali x_9). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Estimasi kapabilitas proses batch dirujuk ke Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok peta variabel (Bab 5–7) menuju peta atribut (Bab 8–9).</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris x_9 lalu tetap menggunakan MR_10 lama yang dihitung dari x_9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Peta Kendali Atribut: p dan np (Proporsi dan Jumlah Unit Cacat)</h2></summary>
<p><strong>Catatan:</strong> Memantau karakteristik lulus/gagal (biner) menggunakan model distribusi Binomial dengan ukuran sampel tetap maupun berubah.</p>
  <details>
  <summary><h3>A. Peta p untuk Proporsi Unit Cacat (Ukuran Sampel Berubah)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas kendali bertingkat ketika jumlah unit inspeksi berbeda-beda antar-periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun peta p lengkap dengan batas kendali UCL_i dan LCL_i berbasis Binomial.</p>
  <h4>Poin bahasan</h4><p>Rumus p_i = x_i / n_i, p-bar = total cacat / total inspeksi (bukan rata-rata sederhana dari p_i!); batas kendali melebar saat n_i kecil dan menyempit saat n_i besar; batas bawah LCL dipotong di nol bila negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>p_i = d_i / n_i; p-bar = sum(d_i) / sum(n_i); UCL_i / LCL_i = p-bar ± 3 * sqrt(p-bar*(1 - p-bar)/n_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat jumlah unit diperiksa (n_i) dan unit cacat (d_i) per periode. 2. Hitung proporsi p_i = d_i / n_i. 3. Hitung p-bar berbobot = total d_i dibagi total n_i. 4. Hitung UCL_i dan LCL_i (maksimumkan LCL_i dengan 0 bila bernilai negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 10 hari, total unit inspeksi 2.500 dan total cacat 100 sehingga p-bar = 0,04 (4%). Pada hari dengan n = 200: UCL = 0,04 + 3*sqrt(0,04*0,96/200) = 0,0816 (8,16%); LCL = 0. Latihan: mengapa hari dengan n = 100 memiliki batas UCL lebih lebar dibanding hari dengan n = 400? (Kunci: karena pembagi n berada di dalam akar sehingga sampel lebih kecil berfluktuasi lebih lebar). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Aturan syarat ukuran sampel agar pendekatan normal valid dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan peta jalan pemilihan peta Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung p-bar dari rata-rata sederhana persentase harian ketika volume inspeksi berbeda-beda.</p>
  </details>
  <details>
  <summary><h3>B. Peta np untuk Jumlah Unit Cacat (Ukuran Sampel Tetap)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pilihan yang lebih intuitif bagi operator karena langsung memplot jumlah unit rusak, bukan persentase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung CL, UCL, dan LCL untuk peta np saat n selalu konstan.</p>
  <h4>Poin bahasan</h4><p>Syarat mutlak ukuran sampel n konstan; hubungan langsung np = n × p; interpretasi langsung jumlah buah gagal per kotak/hari.</p>
  <h4>Definisi &amp; notasi</h4><p>CL = np-bar = sum(d_i) / k; UCL/LCL = np-bar ± 3 * sqrt(np-bar * (1 - p-bar)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi bahwa jumlah inspeksi n persis sama setiap periode. 2. Hitung rata-rata jumlah cacat np-bar = total cacat / k dan p-bar = np-bar / n. 3. Hitung UCL dan LCL menggunakan simpangan baku Binomial sqrt(np-bar*(1 - p-bar)). 4. Tetapkan LCL = 0 bila hasil perhitungan negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap hari tepat n = 200 botol diperiksa; rata-rata botol cacat np-bar = 8 (p-bar = 0,04). Maka simpangan baku = sqrt(8 * 0,96) = 2,77 sehingga UCL = 8 + 8,31 = 16,31 botol dan LCL = 0. Latihan: jika hari ini terdapat 18 botol cacat, bagaimana statusnya? (Kunci: di luar kendali / out-of-control karena 18 lebih dari 16,31). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Bila ukuran sampel mulai berubah antar-hari, wajib segera beralih ke peta p (Subbab A).</p>
  <h4>Keterkaitan</h4><p>Alternatif langsung dari peta p untuk inspeksi lot tetap.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta np saat jumlah inspeksi berfluktuasi antara 150 hingga 250 unit per shift.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Ukuran Sampel Minimum dan Bahaya Overdispersion</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pendekatan 3-sigma Binomial sah secara statistik pada laju cacat sangat rendah maupun volume sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kapan peta p/np menghasilkan batas terlalu sempit (overdispersion) atau LCL selalu nol.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis n*p-bar ≥ 5 agar pendekatan normal memadai; fenomena overdispersion (Laney p') saat n sangat besar (mis. 50.000 unit/hari) sehingga variasi antar-hari melebihi prediksi Binomial murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Overdispersion: variansi aktual antar-periode jauh lebih besar daripada p-bar*(1 - p-bar)/n_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah nilai rata-rata cacat n*p-bar minimal sekitar 5 unit per subgrup; bila terlalu kecil (mis. 0,2), perbesar ukuran sampel atau gabungkan periode waktu. 2. Bila n sangat besar dan hampir semua titik keluar batas tanpa sebab fisik khusus, periksa kemungkinan overdispersion.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada laju cacat p = 0,002 (0,2%), ukuran sampel n = 100 hanya menghasilkan n*p = 0,2 cacat/sampel—sehingga peta p tidak informatif. Untuk memperoleh n*p ≈ 5 dibutuhkan sampel minimal n = 2.500 unit. Latihan: apa alternatif peta bila n*p sangat besar dan hampir semua titik keluar batas Binomial murni? (Kunci: peta p' / Laney yang memasukkan faktor dispersi antar-subgrup). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Formulasi rinci Laney p' berada di luar pengantar Shewhart dasar ISO 7870-2:2023.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah tafsir alarm palsu pada data volume tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan peta p harian pada lini berproduksi cacat 0,1% dengan sampel hanya 50 unit.</p>
  </details>
  <details>
  <summary><h3>D. Menafsirkan Titik di Bawah LCL pada Peta p/np</h3></summary>
  <p><strong>Catatan:</strong> Menilai penurunan laju cacat secara kritis sebelum merayakan keberhasilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perbaikan mutu sejati dari pelonggaran standar inspeksi atau pergantian inspektor.</p>
  <h4>Poin bahasan</h4><p>Sinyal positif (perbaikan proses berhasil) vs sinyal negatif tersembunyi (inspektor baru melewatkan cacat, standar visual berubah, pencahayaan berkurang).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik di bawah LCL pada peta p/np = laju cacat jauh lebih rendah dari rata-rata historis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi terlebih dahulu keakuratan penilaian inspeksi (uji kesepakatan inspektor/MSA atribut di Buku 29). 2. Jika terbukti perbaikan nyata (mis. material baru lebih baik), bakukan metode tersebut dan perbarui p-bar. 3. Jika inspeksi melonggar, latih ulang inspektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tingkat cacat cat mobil mendadak turun dari 5% menjadi 0,5% pada shift malam. Penyelidikan mengungkap dua lampu sorot bilik inspeksi padam sehingga goresan halus tidak terlihat. Latihan: mengapa sinyal di bawah LCL tetap wajib diselidiki? (Kunci: bisa menandakan perbaikan berharga yang harus dibakukan atau kegagalan sistem deteksi cacat). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Prosedur Kappa agreement MSA atribut dibahas lengkap pada Buku 29.</p>
  <h4>Keterkaitan</h4><p>Sejajar secara logis dengan interpretasi LCL_S pada Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menghapus penyelidikan titik di bawah LCL karena dianggap 'kabar baik'.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Numerik Perbandingan p vs np</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kesetaraan kesimpulan statistik antara peta p dan np ketika ukuran sampel konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa sinyal keluar batas identik baik diplot dalam proporsi maupun hitungan unit.</p>
  <h4>Poin bahasan</h4><p>Data 10 hari, n = 200 konstan; perhitungan berdampingan p_i dan d_i; verifikasi identiknya posisi relatif titik terhadap garis CL dan batas UCL.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala p = skala np / n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun satu tabel berisi kolom d_i, n = 200, dan p_i = d_i / 200. 2. Hitung UCL_np = 16,31 dan UCL_p = 16,31 / 200 = 0,0816. 3. Konfirmasi bahwa setiap titik yang melampaui UCL_np otomatis melampaui UCL_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada hari ke-7 ditemukan 18 botol cacat (p_7 = 0,090). Baik di peta np (18 lebih dari 16,31) maupun di peta p (0,090 lebih dari 0,0816), keduanya serempak memberi sinyal out-of-control. Latihan: mana yang lebih mudah dijelaskan kepada operator lantai produksi bila n selalu tetap 200? (Kunci: peta np karena memakai hitungan unit nyata). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 menuju peta hitungan ketidaksesuaian (c dan u) pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menguatkan konsistensi pemilihan peta Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peta p dan np secara bersamaan untuk laporan harian yang sama tanpa tujuan komunikasi tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Peta Kendali Atribut: c dan u (Jumlah dan Laju Ketidaksesuaian)</h2></summary>
<p><strong>Catatan:</strong> Memantau banyaknya titik cacat per unit/area/waktu menggunakan distribusi Poisson.</p>
  <details>
  <summary><h3>A. Peta c untuk Jumlah Cacat (Area atau Unit Tetap)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model Poisson ketika ruang inspeksi persis sama setiap pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung CL, UCL, dan LCL untuk peta c pada kasus goresan, gelembung, atau sambungan las.</p>
  <h4>Poin bahasan</h4><p>Asumsi Poisson (banyak peluang cacat kecil yang saling independen, ruang inspeksi konstan); rumus simpangan baku akar(c-bar); batas bawah dipotong nol jika negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>CL = c-bar = sum(c_i) / k; UCL = c-bar + 3 * sqrt(c-bar); LCL = max(0, c-bar - 3 * sqrt(c-bar)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan luas/panjang/jumlah unit inspeksi persis sama tiap pengamatan. 2. Hitung jumlah total titik cacat c_i. 3. Hitung rata-rata c-bar. 4. Hitung UCL dan LCL dari akar(c-bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi gulungan kain selalu memeriksa luas tepat 100 m2; dari 20 gulungan diperoleh c-bar = 9 noda/gulungan. Maka sqrt(9) = 3 sehingga UCL = 9 + 9 = 18 noda dan LCL = 0. Latihan: jika satu gulungan mencatat 20 noda, bagaimana statusnya? (Kunci: di luar kendali karena 20 lebih dari 18). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Bila satu jenis cacat berulang pada pola tertentu akibat satu goresan panjang beruntun, asumsi independensi Poisson perlu dicek.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan peta atribut dari Bab 8 ke data hitungan defect.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta c saat panjang gulungan kain bervariasi antara 60 m hingga 150 m.</p>
  </details>
  <details>
  <summary><h3>B. Peta u untuk Laju Cacat per Unit (Area atau Unit Berubah)</h3></summary>
  <p><strong>Catatan:</strong> Menormalisasi jumlah cacat terhadap ukuran sampel inspeksi yang berubah-ubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju u_i dan batas kendali bertingkat UCL_i dan LCL_i untuk data Poisson.</p>
  <h4>Poin bahasan</h4><p>Rumus u_i = c_i / n_i; u-bar = total c_i / total n_i; batas bertingkat berbasis sqrt(u-bar / n_i); aplikasi pada perakitan jumlah berbeda per shift.</p>
  <h4>Definisi &amp; notasi</h4><p>u_i = c_i / n_i; u-bar = sum(c_i) / sum(n_i); UCL_i/LCL_i = u-bar ± 3 * sqrt(u-bar / n_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat jumlah unit inspeksi (n_i) dan total titik cacat (c_i) per periode. 2. Hitung u_i = c_i / n_i. 3. Hitung u-bar berbobot = sum(c_i) / sum(n_i). 4. Hitung batas kendali UCL_i dan LCL_i untuk tiap ukuran n_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan kabel menghasilkan rata-rata u-bar = 0,5 cacat/unit dari total 2.000 unit. Pada hari dengan n = 100 unit: UCL = 0,5 + 3*sqrt(0,5/100) = 0,712 cacat/unit dan LCL = 0,288 cacat/unit. Latihan: bagaimana perubahan lebar batas jika besok diperiksa n = 400 unit? (Kunci: batas menyempit setengahnya menjadi 0,5 ± 0,106). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Alternatif Laney u' untuk data volume besar yang overdispersed berada di luar pengantar Shewhart dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi padanan Poisson untuk peta p (Bab 8.A).</p>
  <h4>Kesalahan umum</h4><p>Menghitung u-bar dari rata-rata aritmetika nilai u_i tanpa pembobotan n_i.</p>
  </details>
  <details>
  <summary><h3>C. Memilih Satuan Pengamatan yang Tepat pada Peta u</h3></summary>
  <p><strong>Catatan:</strong> Mencegah distorsi skala dengan menetapkan satuan 'per unit inspeksi' yang bermakna operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor n_i secara konsisten (mis. per 100 titik las atau per 10 m2).</p>
  <h4>Poin bahasan</h4><p>Pengaruh pemilihan basis (per 1 m2 vs per 100 m2); konsistensi penulisan satuan pada sumbu vertikal; mencegah angka u_i terlalu kecil (0,0002) yang sulit dibaca operator.</p>
  <h4>Definisi &amp; notasi</h4><p>n_i = jumlah unit dasar pengamatan dalam periode ke-i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih ukuran basis unit yang menghasilkan rata-rata u-bar di kisaran angka nyaman (mis. 0,5 hingga 10 cacat/unit). 2. Konversikan seluruh n_i ke basis yang sama. 3. Cantumkan basis satuan tegas pada judul grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika cacat las hanya 0,02 per meter, gunakan basis 'per 100 meter' sehingga u-bar = 2,0 cacat per 100 meter—jauh lebih mudah dibaca operator dan pengawas. Latihan: apakah perubahan basis dari per 1 m ke per 100 m mengubah status titik out-of-control? (Kunci: tidak, hanya menggeser skala angka secara proporsional). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Pengelompokan cacat berdasarkan keparahan (bobot demerit) disinggung sebagai catatan di Subbab E.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keterbacaan visual peta atribut.</p>
  <h4>Kesalahan umum</h4><p>Mengubah satuan basis di tengah perjalanan grafik (mis. bulan lalu per m2, bulan ini per roll).</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Pemisahan Kategori Cacat (Pareto + Peta Kendali)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sinyal cacat kritis tenggelam di dalam ratusan cacat kosmetik ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan analisis stratifikasi sederhana dengan pemantauan peta c/u.</p>
  <h4>Poin bahasan</h4><p>Bahaya menggabungkan cacat fungsional berat (mis. retak struktur) dengan goresan cat halus ke satu peta c; strategi memisah peta kendali untuk 2–3 jenis cacat paling penting.</p>
  <h4>Definisi &amp; notasi</h4><p>Cacat kritis vs cacat mayor vs cacat minor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kategorikan temuan cacat berdasarkan tingkat keparahan atau jenis kerusakan. 2. Gunakan diagram Pareto (Buku 58) untuk memilih penyumbang utama. 3. Buat peta c atau u terpisah untuk cacat kritis agar lonjakannya tidak tersamarkan oleh cacat minor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lini cat, total cacat tampak stabil di 20/unit, padahal goresan minor turun dari 19 ke 12 sementara cacat retak kritis melonjak dari 1 ke 8. Pemisahan peta langsung mengungkap krisis retak tersebut. Latihan: buku mana yang membahas pembuatan diagram Pareto secara rinci? (Kunci: Buku 58 — 7 QC Tools). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Rincian 7 QC Tools sepenuhnya berada pada Buku 58.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemantauan atribut dengan alat diagnostik Buku 58.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan semua cacat minor dan fatal menjadi satu angka tunggal c pada papan pantau pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan p, np, c, dan u</h3></summary>
  <p><strong>Catatan:</strong> Mengunci pemahaman empat peta atribut Shewhart sebelum masuk ke pemodelan aturan pola lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan distribusi, syarat ukuran sampel, dan contoh tepat bagi masing-masing keempat peta.</p>
  <h4>Poin bahasan</h4><p>Perbandingan Binomial (p, np) vs Poisson (c, u); sampel tetap (np, c) vs berubah (p, u); catatan singkat sistem bobot keparahan (demerit chart) bila cacat kritis perlu bobot lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>p (proporsi), np (jumlah unit gagal), c (jumlah cacat), u (laju cacat per unit).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tanyakan: unit gagal (0/1) atau jumlah titik cacat? 2. Tanyakan: ukuran sampel tetap atau berubah? 3. Verifikasi kembali syarat minimal rata-rata hitungan (n*p-bar atau u-bar) agar pendekatan 3-sigma akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada inspeksi PCB, jumlah papan yang ditolak total dari 500 papan → np/p; total cacat solder yang ditemukan pada papan-papan tersebut → c/u. Latihan: bila ukuran batch PCB berubah setiap hari dari 300 ke 700, peta mana untuk jumlah titik cacat solder? (Kunci: peta u). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok peta atribut (Bab 8–9) menuju tata letak &amp; visualisasi peta kendali Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memastikan pembaca tidak pernah lagi mencampuradukkan peta Binomial dan Poisson.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta p untuk data cacat ganda per unit sehingga nilai proporsi p bisa melampaui 100%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Zona Peta Kendali dan Aturan Deteksi Dasar</h2></summary>
<p><strong>Catatan:</strong> Membagi ruang antara garis tengah dan batas kendali menjadi Zona A, B, dan C sebagai fondasi pembacaan pola non-acak.</p>
  <details>
  <summary><h3>A. Pembagian Zona A, B, dan C (±1, ±2, ±3 Sigma)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas internal pada sepertiga dan dua pertiga jarak menuju UCL/LCL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung garis batas zona 1-sigma, 2-sigma, dan 3-sigma pada peta kendali variabel.</p>
  <h4>Poin bahasan</h4><p>Zona C (CL hingga ±1σ, ~68,3% titik normal); Zona B (±1σ hingga ±2σ, ~27,1%); Zona A (±2σ hingga ±3σ, ~4,3%); di luar ±3σ (~0,27%).</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_stat = (UCL - CL) / 3; Zona C = [CL-sigma_stat, CL+sigma_stat]; Zona B = [±sigma_stat, ±2*sigma_stat]; Zona A = [±2*sigma_stat, ±3*sigma_stat].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak total dari CL ke UCL. 2. Bagi jarak tersebut dengan 3 untuk mendapatkan satu lebar sigma statistik (sigma_stat). 3. Gambarkan garis tipis pembatas Zona C/B pada CL ± 1*sigma_stat dan Zona B/A pada CL ± 2*sigma_stat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika CL = 20,00 mm dan UCL = 20,03 mm, maka 1*sigma_stat = 0,01 mm. Zona C berada di 19,99–20,01 mm, Zona B di 19,98–19,99 dan 20,01–20,02 mm, serta Zona A di 19,97–19,98 dan 20,02–20,03 mm. Latihan: berapa persentase kira-kira titik normal yang seharusnya jatuh di dalam Zona C? (Kunci: sekitar 68,3%). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pembagian zona paling bermakna pada peta rata-rata/individu yang mendekati simetris.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat visual sebelum menerapkan aturan Western Electric dan Nelson di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggambar batas peringatan 2-sigma dengan garis merah tebal yang sama seperti batas 3-sigma sehingga membingungkan operator.</p>
  </details>
  <details>
  <summary><h3>B. Aturan 1 Titik di Luar Batas 3-Sigma</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan aturan deteksi paling fundamental dan paling rendah risiko alarm palsunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi sinyal tunggal di luar UCL atau LCL secara cepat.</p>
  <h4>Poin bahasan</h4><p>Mengapa aturan ini selalu diaktifkan pertama kali; probabilitas kejadian acak hanya ~0,27% (ARL_0 ≈ 370); tanggapan langsung OCAP ketika terjadi pelanggaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal luar batas: x_i lebih dari UCL atau x_i kurang dari LCL.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan setiap titik baru terhadap garis UCL dan LCL. 2. Bila melampaui batas (meski hanya tipis), tandai dengan lingkaran merah atau catatan sinyal. 3. Jalankan langkah pertama OCAP (cek alat ukur dan salah catat dalam 5 menit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan CL = 20,00 mm dan UCL = 20,03 mm, satu subgrup dengan X-bar = 20,034 mm wajib ditandai out-of-control dan diselidiki. Latihan: jika titik jatuh tepat di angka UCL = 20,030 mm, apakah perlu diperiksa? (Kunci: ya, titik pada batas umumnya tetap diperlakukan sebagai sinyal peringatan untuk dicek). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Tidak peka terhadap pergeseran rata-rata kecil (≤ 1 sigma) tanpa bantuan aturan tambahan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Dasar semua varian peta Shewhart.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan titik yang hanya 'sedikit lewat' di atas UCL karena dianggap kebetulan.</p>
  </details>
  <details>
  <summary><h3>C. Garis Peringatan (Warning Limits) ±2 Sigma</h3></summary>
  <p><strong>Catatan:</strong> Membedakan garis peringatan dini dari garis tindakan wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan garis ±2σ untuk memicu kesiagaan tanpa menghentikan produksi secara prematur.</p>
  <h4>Poin bahasan</h4><p>Fungsi warning limit (amati sampel berikutnya lebih cermat atau ambil sampel konfirmasi); perbedaan tegas dari action limit (±3σ); risiko terlalu sering menghentikan mesin jika diperlakukan sebagai batas keras.</p>
  <h4>Definisi &amp; notasi</h4><p>UWL = CL + 2*sigma_stat; LWL = CL - 2*sigma_stat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambarkan UWL/LWL dengan garis putus-putus halus. 2. Tetapkan aturan: satu titik di antara UWL dan UCL bukan alasan langsung menghentikan lini, melainkan tanda untuk memantau titik berikutnya secara ketat. 3. Bila 2 dari 3 titik berturut-turut melampaui ±2σ di sisi sama, barulah naikkan ke sinyal tindakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: subgrup jam 10:00 jatuh di 20,023 mm (antara UWL 20,020 dan UCL 20,030). Operator memeriksa kesiapan pahat tanpa mematikan mesin; subgrup jam 11:00 jatuh kembali ke 20,002 mm (normal). Latihan: mengapa menghentikan mesin setiap kali 1 titik melewati 2-sigma tidak efisien? (Kunci: peluang alarm palsunya sekitar 4,5% atau 1 dari 22 subgrup). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Prosedur rinci kombinasi aturan 2-dari-3 dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas dasar (Bab 10) ke aturan zona multi-titik (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menulis instruksi operator 'Hentikan mesin setiap kali melewati garis kuning 2-sigma'.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali Pola Sebaran Alami yang Sehat</h3></summary>
  <p><strong>Catatan:</strong> Melatih mata pembaca untuk mengenali rupa grafik dari proses yang benar-benar berada dalam kendali statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ciri distribusi titik acak normal di sekitar garis tengah.</p>
  <h4>Poin bahasan</h4><p>Sebagian besar titik berkumpul dekat CL (Zona C); sesekali menyebar ke Zona B; sangat jarang ke Zona A; tidak ada tren, siklus, pengelompokan, atau pola bolak-balik terlalu rapi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola alami (natural/random pattern) = bebas dari kecenderungan sistematis terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kerapatan titik: sekitar 2/3 titik harus dekat CL. 2. Periksa pergantian sisi di atas dan bawah CL (tampak acak, tidak tersusun kaku). 3. Pastikan tidak ada rangkaian titik mendekati garis batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 25 titik X-bar tersebar acak dengan 17 titik di Zona C, 7 titik di Zona B, 1 titik di Zona A, dan 0 titik di luar batas tanpa pola tren. Proses dinyatakan sehat secara statistik. Latihan: bila 25 titik berurutan seluruhnya berdesakan sangat rapat di tengah Zona C tanpa satu pun menyentuh Zona B, apa kemungkinan penyebabnya? (Kunci: stratifikasi/pencampuran populasi dalam satu subgrup atau batas kendali terhitung terlalu lebar). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pola 'stratifikasi' (hugging the centerline) diuraikan lebih lanjut pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur pembanding untuk seluruh pola anomali Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap grafik yang semua titiknya persis datar di garis tengah selalu menandakan kondisi terbaik tanpa mengecek cara sampling.</p>
  </details>
  <details>
  <summary><h3>E. Pengaturan Skala Grafik dan Pencegahan Manipulasi Visual</h3></summary>
  <p><strong>Catatan:</strong> Memastikan proporsi sumbu vertikal dan horizontal menampilkan perilaku proses secara jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan skala visual peta kendali agar pola tidak diperbesar atau diperkecil secara menyesatkan.</p>
  <h4>Poin bahasan</h4><p>Menampilkan rentang minimal dari sedikit di bawah LCL hingga sedikit di atas UCL (termasuk titik ekstrem bila ada); jarak waktu antar-subgrup seragam; pelabelan sumbu, satuan, tanggal, dan versi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang sumbu Y ideal ≈ CL ± 4*sigma_stat (bila tidak ada titik lebih jauh).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan batas bawah sumbu Y di sekitar LCL - sigma_stat dan atas di sekitar UCL + sigma_stat. 2. Jika ada titik keluar batas ekstrem, perluas skala atau beri tanda panah terpotong jelas beserta angkanya. 3. Pastikan legenda CL, UCL, LCL, dan ukuran subgrup n terbaca jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: grafik dibuat sangat pipih dengan sumbu Y dari 0 hingga 100 mm padahal UCL = 20,03 mm dan LCL = 19,97 mm sehingga tren naik berbahaya terlihat seperti garis datar lurus. Latihan: apa dampak buruk memperlebar sumbu Y terlalu ekstrem? (Kunci: menyembunyikan tren dan pola non-acak yang seharusnya terlihat jelas). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 menuju aturan resmi Western Electric dan Nelson pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kualitas pembacaan visual peta sebelum masuk ke aturan deteksi sensitif.</p>
  <h4>Kesalahan umum</h4><p>Memotong sumbu Y tepat di UCL/LCL sehingga titik di luar batas kendali hilang dari pandangan layar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Aturan Western Electric dan Nelson untuk Deteksi Dini</h2></summary>
<p><strong>Catatan:</strong> Membandingkan secara jernih empat aturan klasik Western Electric (1956) dan delapan aturan Nelson (1984) beserta trade-off alarm palsunya.</p>
  <details>
  <summary><h3>A. Empat Aturan Klasik Western Electric</h3></summary>
  <p><strong>Catatan:</strong> Menguasai aturan deteksi run paling terkenal di dunia manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan keempat aturan Western Electric untuk menangkap pergeseran rata-rata kecil maupun sedang lebih cepat.</p>
  <h4>Poin bahasan</h4><p>WE-1: 1 titik di luar ±3σ; WE-2: 2 dari 3 titik berturut-turut di Zona A atau lebih jauh (sisi sama); WE-3: 4 dari 5 titik berturut-turut di Zona B atau lebih jauh (sisi sama); WE-4: 8 titik berturut-turut di satu sisi garis tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan WE (Western Electric Rules, 4 aturan): fokus pada pergeseran rata-rata dan sinyal dini.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selalu periksa WE-1 terlebih dahulu. 2. Periksa urutan 3 titik untuk WE-2 dan 5 titik untuk WE-3 pada sisi yang sama terhadap CL. 3. Hitung panjang rangkaian titik berturut-turut di atas atau di bawah CL untuk WE-4 (ambang 8 titik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 titik berturut-turut di atas CL memiliki posisi zona [C, B, B, B, B]. Meskipun tidak ada satu pun titik melampaui UCL (3σ), aturan WE-3 (4 dari 5 di Zona B+) memicu sinyal dini pergeseran naik. Latihan: jika muncul 8 titik berturut-turut sedikit di bawah garis tengah CL, aturan Western Electric mana yang terpicu? (Kunci: WE-4). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Jangan menerapkan keempat aturan ini secara kaku pada peta R, S, atau MR yang berdistribusi miring.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep pembagian zona Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan titik dari sisi atas dan bawah CL sekaligus saat mengecek aturan WE-2 atau WE-3.</p>
  </details>
  <details>
  <summary><h3>B. Delapan Aturan Nelson (Tambahan Tren dan Pola)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan Western Electric dengan empat pola tambahan untuk tren, osilasi, stratifikasi, dan campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan keempat aturan Nelson pertama dari empat aturan tambahan (N-5 hingga N-8).</p>
  <h4>Poin bahasan</h4><p>Perbedaan utama Nelson vs WE: N-2 memakai 9 titik satu sisi (bukan 8); N-3: 6 titik terus naik atau turun (tren); N-4: 14 titik bergantian naik-turun (osilasi gergaji); N-5 dan N-6: 2 dari 3 titik di Zona A+ dan 4 dari 5 titik di Zona B+ (padanan WE-2 dan WE-3); N-7: 15 titik di dalam Zona C (stratifikasi); N-8: 8 titik di luar Zona C di kedua sisi (campuran/bimodal).</p>
  <h4>Definisi &amp; notasi</h4><p>Nelson Rules (8 aturan): N-1 (1 titik di luar ±3σ), N-2 (9 satu sisi), N-3 (6 tren), N-4 (14 naik-turun), N-5 (2/3 di Zona A+), N-6 (4/5 di Zona B+), N-7 (15 di Zona C), N-8 (8 di luar Zona C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan aturan dasar N-1 s.d. N-2 serta N-5/N-6 sebagai standar utama pendeteksi pergeseran. 2. Gunakan N-3 (tren) untuk menangkap keausan pahat atau pemanasan mesin. 3. Gunakan N-4, N-7, dan N-8 hanya bila ada alasan fisik untuk mencurigai osilasi, pencampuran populasi, atau batas salah hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6 titik subgrup berturut-turut tercatat 20,001 → 20,004 → 20,007 → 20,011 → 20,015 → 20,019 mm (semua masih di dalam batas UCL = 20,030). Aturan tren 6 titik terus naik memberi peringatan dini keausan pahat sebelum muncul scrap. Latihan: apa beda ambang jumlah titik satu sisi pada Western Electric dibanding Nelson? (Kunci: Western Electric memakai 8 titik; Nelson memakai 9 titik). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Aktifkan aturan tambahan secara selektif sesuai risiko agar tidak membanjiri operator dengan alarm palsu.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab A ke diagnostik pola lengkap Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghafal aturan tren dengan syarat '7 titik' atau '6 titik' lalu menyalahkan perangkat lunak yang memakai definisi berbeda tanpa mengecek pengaturan.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Penambahan Aturan Run terhadap Alarm Palsu (ARL_0)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif biaya tersembunyi dari mengaktifkan semua aturan sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa ARL_0 merosot tajam saat aturan WE/Nelson digabungkan.</p>
  <h4>Poin bahasan</h4><p>Probabilitas alarm palsu kumulatif naik dari ~0,27% (1 aturan → ARL_0 ≈ 370) menjadi ~1–2% saat seluruh aturan Nelson aktif (ARL_0 turun di bawah 100); kelelahan alarm (alarm fatigue) di lantai pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off deteksi: sensitivitas pergeseran kecil (ARL_1 turun) vs risiko alarm palsu (ARL_0 juga turun).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk lini produksi baru atau operator pemula, mulai dengan 2–3 aturan inti saja (1 titik di luar 3σ, 8/9 titik satu sisi, 6 titik tren). 2. Aktifkan aturan zona tambahan hanya pada karakteristik keselamatan kritis atau saat memantau perbaikan. 3. Catat tingkat alarm palsu aktual selama 3 bulan pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu pabrik mengaktifkan ke-8 aturan Nelson pada 20 parameter mesin sekaligus dan mengambil data tiap jam, secara acak bisa muncul 3–5 alarm palsu per shift meski semua mesin sehat. Latihan: mengapa alarm palsu berlebihan berbahaya bagi budaya mutu? (Kunci: operator kehilangan kepercayaan dan cenderung mematikan atau mengabaikan sinyal yang benar-benar penting). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Simulasi Markov chain eksak untuk ARL gabungan dirujuk ke literatur statistika industri.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali konsep ARL Bab 2.D dengan praktik pemilihan aturan.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan semua centang aturan otomatis di perangkat lunak SPC tanpa mempertimbangkan kelelahan alarm.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Konflik antara Aturan Titik dan Interpretasi Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa aturan statistik adalah alat bantu investigasi, bukan keputusan hukum mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil tindakan proporsional ketika aturan sensitif (mis. 14 titik naik-turun) terpicu.</p>
  <h4>Poin bahasan</h4><p>Pentingnya memverifikasi urutan pengambilan sampel, dua mesin bergantian, atau efek penyesuaian operator; jangan membongkar mesin bila pola berasal dari penggabungan data.</p>
  <h4>Definisi &amp; notasi</h4><p>Triangulasi sinyal: bukti statistik pada peta + bukti operasional pada catatan shift/mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi nomor aturan mana yang terpicu. 2. Amati apakah pemicunya adalah lonjakan ekstrem (prioritas tinggi) atau pola ringan seperti osilasi/stratifikasi. 3. Cek log perawatan, pergantian material, atau dua operator berbeda. 4. Tentukan tindakan sesuai akar fisik yang ditemukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pola 14 titik bergantian naik-turun ternyata terjadi tepat karena dua mesin paralel (Mesin A rata-rata sedikit tinggi, Mesin B sedikit rendah) diukur bergantian ke dalam satu peta kendali tunggal. Solusinya bukan memperbaiki mesin, melainkan memisahkan peta Mesin A dan Mesin B. Latihan: apakah pola naik-turun 14 titik itu berasal dari kerusakan komponen acak? (Kunci: tidak, biasanya dari penggabungan dua sumber sistematis atau over-adjustment operator). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Investigasi akar masalah teknis mekanis/elektrik dirujuk ke buku Rekayasa Terapan &amp; Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan Nelson langsung ke tabel gejala Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghentikan lini produksi berjam-jam karena pola stratifikasi tanpa mengecek pencatatan dua sumber data.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Paket Aturan Sesuai Tingkat Risiko</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan rekomendasi praktis aturan aktif untuk proses kritis, standar, dan pengawasan ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kebijakan aturan peta kendali yang konsisten di satu pabrik.</p>
  <h4>Poin bahasan</h4><p>Proses standar (1 titik di luar ±3σ + 8/9 satu sisi + 6 tren); proses kritis/keselamatan (+ 2/3 Zona A + 4/5 Zona B); fase diagnostik insinyur (+ aturan stratifikasi &amp; campuran).</p>
  <h4>Definisi &amp; notasi</h4><p>Kebijakan aturan SPC tertulis pada SOP lini produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Klasifikasikan parameter menurut dampak kegagalannya (kritis, mayor, minor). 2. Tetapkan paket aturan yang sesuai pada dokumen kontrol rencana (control plan). 3. Pastikan perangkat lunak dan lembar manual menggunakan definisi aturan yang sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dimensi rem otomotif memakai paket kritis (WE-1 sampai WE-4 + tren 6 titik), sedangkan suhu ruang gudang umum cukup memakai aturan dasar (1 titik luar 3σ dan 8 titik satu sisi). Latihan: siapa yang perlu memahami arti keempat aturan inti tersebut? (Kunci: operator, teknisi proses, dan insinyur mutu yang terlibat langsung). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 menuju interpretasi mendalam pola tak alami pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk mendiagnosis penyebab fisik dari setiap pola visual.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan berbeda-beda secara tak tertulis antar shift pagi dan shift malam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Mendiagnosis Pola Tidak Alami (Unnatural Patterns)</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan bentuk visual anomali pada peta kendali dengan kemungkinan penyebab fisik di lantai produksi.</p>
  <details>
  <summary><h3>A. Tren Naik/Turun Berkelanjutan (Drift)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pergeseran bertahap searah akibat keausan, pemanasan, atau degradasi kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis sumber drift fisik dan menentukan kapan melakukan perawatan preventif.</p>
  <h4>Poin bahasan</h4><p>Ciri grafik (kemiringan konsisten melintasi 6+ titik); penyebab khas di manufaktur (keausan pahat/mata bor, pemanasan spindel, penguapan pelarut, kejenuhan filter, pengentalan lem).</p>
  <h4>Definisi &amp; notasi</h4><p>Drift/trend = perubahan rata-rata berkesinambungan seiring waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung laju kemiringan perubahan (satuan per jam atau per 100 unit). 2. Bandingkan laju tersebut terhadap umur pakai pahat atau jadwal pengisian ulang bahan. 3. Tetapkan jadwal penggantian/kompensasi sebelum rata-rata menyentuh batas peringatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diameter luar poros bubut naik stabil 0,002 mm setiap jam akibat keausan ujung insert karbida. Dengan mencatat kemiringan pada peta X-bar, jadwal pengindeksan insert dapat disetel tepat tiap 6 jam sebelum menyentuh UCL. Latihan: apakah drift dapat dihilangkan hanya dengan memperlebar batas UCL? (Kunci: tidak, itu hanya menunda deteksi cacat). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Peta kendali kemiringan/regresi khusus untuk proses keausan panjang tidak dibahas rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan aturan tren Nelson pada Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tren naik sebagai 'bagus karena masih jauh dari garis merah' hingga akhirnya tiba-tiba melewati UCL.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran Tingkat Mendadak (Step Shift)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali lompatan permanen rata-rata menuju tingkat operasi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan waktu terjadinya lompatan dengan catatan perubahan 4M di log produksi.</p>
  <h4>Poin bahasan</h4><p>Ciri grafik (rangkaian titik tiba-tiba berada pada elevasi baru); penyebab khas (pergantian lot bahan baku, pergantian shift/operator, penggantian cetakan/tooling, kalibrasi ulang mesin, perubahan pemasok).</p>
  <h4>Definisi &amp; notasi</h4><p>Step shift = perubahan mendadak pada lokasi proses (mu_1 → mu_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai titik tepat di mana rata-rata tampak berpindah tingkat. 2. Periksa log kejadian produksi (ganti rol bahan, istirahat makan, ganti operator) di sekitar waktu tersebut. 3. Evaluasi apakah tingkat baru lebih buruk (perlu dikoreksi) atau lebih baik (bakukan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tepat setelah pergantian gulungan baja jam 13:00, ketebalan stamping langsung melompat +0,04 mm dan bertahan di level itu selama 10 subgrup berikutnya. Log mengungkap pemasok baru memakai baja dengan ketebalan sedikit lebih tinggi. Latihan: bagaimana membedakan step shift dari satu outlier tunggal? (Kunci: step shift menetap pada level baru selama banyak titik berurutan, sedangkan outlier langsung kembali normal). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Metode deteksi titik perubahan otomatis (CUSUM) disinggung pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pola dengan kekuatan OCAP Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ulang batas kendali baru tanpa mencari tahu siapa atau apa yang menyebabkan lompatan tingkat.</p>
  </details>
  <details>
  <summary><h3>C. Pola Siklus (Cyclicity) dan Osilasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi fluktuasi berulang periodik yang berasal dari ritme lingkungan atau peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali hubungan periode siklus terhadap jam shift, siklus suhu ruangan, atau putaran alat.</p>
  <h4>Poin bahasan</h4><p>Ciri pola gelombang periodik atau gergaji teratur; penyebab umum (suhu pabrik pagi vs siang, kelelahan operator menjelang akhir shift, tegangan listrik fluktuatif, penyetelan ulang terlalu sering / over-adjustment).</p>
  <h4>Definisi &amp; notasi</h4><p>Periode siklus (T) = jarak waktu antara dua puncak berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur jarak waktu antar-puncak pada peta. 2. Cocokkan periode T dengan jadwal pabrik (mis. T = 8 jam → efek shift; T = 24 jam → suhu lingkungan). 3. Bila gergaji cepat titik-demi-titik, curigai kebiasaan operator menyetel mesin setiap kali satu bacaan menyimpang sedikit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tekanan injeksi memuncak setiap pukul 13:00–15:00 dan menurun setiap dini hari; penyelidikan menunjukkan suhu udara ruang produksi yang tidak ber-AC memengaruhi viskositas oli hidrolik. Latihan: apa istilah untuk pola naik-turun tajam akibat operator terlalu sering mengoreksi mesin pada noise acak? (Kunci: over-adjustment atau tampering). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Analisis spektral Fourier untuk sinyal frekuensi tinggi di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali konsep tampering Bab 1.A.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa satu titik ekstrem puncak tanpa melihat pola gelombang periodik secara menyeluruh.</p>
  </details>
  <details>
  <summary><h3>D. Pola Campuran (Mixture) dan Stratifikasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua pola kebalikan yang keduanya timbul dari pencampuran lebih dari satu populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan data berkumpul ekstrem di dekat UCL/LCL (mixture) versus menumpuk sempit di tengah (stratification).</p>
  <h4>Poin bahasan</h4><p>Mixture (8 titik di luar Zona C di kedua sisi, menghindari garis tengah → biasanya dua distribusi bergantian antar-subgrup); Stratification (15 titik di Zona C → dua distribusi bercampur DI DALAM satu subgrup sehingga R-bar terlalu besar dan batas X-bar terlalu lebar).</p>
  <h4>Definisi &amp; notasi</h4><p>Mixture = pencampuran antar-subgrup; Stratification = pencampuran dalam-subgrup.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika grafik tampak 'kosong di tengah', pisahkan urutan waktu berdasarkan mesin/operator/pemasok untuk melihat apakah tiap sub-populasi stabil sendiri. 2. Jika grafik 'terlalu rapat di tengah', periksa ulang cara pengambilan subgrup (pastikan tiap subgrup tidak berisi gabungan beberapa mesin atau rongga cetakan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan 2 rongga menghasilkan rongga A di 19,95 mm dan rongga B di 20,05 mm. Jika subgrup diambil 1 potong dari A dan 1 potong dari B, X-bar selalu tampak rapi di 20,00 mm (stratifikasi). Jika subgrup diambil jam ganjil dari A dan jam genap dari B, peta tampak bolong di tengah (mixture). Latihan: bagaimana solusi paling bersih untuk keduanya? (Kunci: pisahkan peta kendali per rongga atau per mesin). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Terhubung erat dengan bahasan distribusi bimodal di Buku 53 Bab 14.D.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran konsep rational subgrouping dari Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira pola stratifikasi di dalam Zona C sebagai bukti bahwa proses sudah sangat presisi.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Cepat Pola Visual ke Hipotesis 4M</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat bantu diagnostik cepat di papan kendali produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan lima pola utama langsung ke kandidat akar penyebab Man, Machine, Material, Method, dan Environment.</p>
  <h4>Poin bahasan</h4><p>Lonjakan tunggal → salah catat/pahat patah/material asing; Drift → keausan/suhu naik; Step shift → ganti batch/setelan; Siklus → lingkungan/kelelahan/tampering; Mixture/stratifikasi → pencampuran rongga/mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerangka 4M+E (Man, Machine, Material, Method, Environment).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cocokkan bentuk grafik dengan lima pola kunci. 2. Pilih 2–3 hipotesis 4M+E teratas untuk diperiksa terlebih dahulu. 3. Lanjutkan investigasi mendalam menggunakan diagram tulang ikan (fishbone) dari Buku 58 bila penyebab tidak langsung tampak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang supervisor melihat lonjakan tunggal hanya pada subgrup pukul 08:15; hipotesis tercepat yang diperiksa adalah start-up mesin belum mencapai suhu kerja (Environment/Method) atau salah baca shift awal (Man). Latihan: buku mana yang membahas diagram fishbone dan check sheet sebagai alat pelengkap investigasi? (Kunci: Buku 58 — 7 QC Tools). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan investigasi kegagalan mekanis mendalam pada buku Rekayasa Terapan &amp; Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 menuju pendekatan Process Behavior Chart Wheeler pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencari penyebab hanya pada faktor 'operator lalai' tanpa memeriksa mesin, material, dan metode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Process Behavior Chart (Pendekatan Donald Wheeler)</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan perspektif praktis 'Process Behavior Chart' untuk memahami batas alami proses pada data manajerial, operasional, dan produksi.</p>
  <details>
  <summary><h3>A. Mengapa Disebut Process Behavior Chart</h3></summary>
  <p><strong>Catatan:</strong> Menekankan komunikasi bahwa peta kendali adalah cermin perilaku proses, bukan alat menghukum operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan filosofi Donald Wheeler tentang penyederhanaan istilah SPC agar mudah diterima manajemen non-statistik.</p>
  <h4>Poin bahasan</h4><p>Istilah natural process limits (UNPL/LNPL) menggantikan jargon menakutkan; fokus utama memprediksi apakah proses stabil (predictable) atau tidak (unpredictable); hubungan langsung dengan metode XmR (I-MR).</p>
  <h4>Definisi &amp; notasi</h4><p>UNPL = Upper Natural Process Limit; LNPL = Lower Natural Process Limit; URL = Upper Range Limit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan peta XmR (setara I-MR) untuk memantau kinerja bisnis/operasional harian, mingguan, atau bulanan. 2. Labeli garis batas dengan kalimat intuitif 'Batas Perilaku Alami Proses'. 3. Jelaskan bahwa titik di antara LNPL dan UNPL merupakan variasi rutin yang tidak perlu dirapatkan panik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan biaya lembur bulanan dibandingkan antar-bulan dengan 'tabel dua angka' (bulan ini vs bulan lalu) sering memicu reaksi panik; memplotnya ke Process Behavior Chart langsung memperlihatkan apakah kenaikan bulan ini memang sinyal nyata atau hanya ayunan alami. Latihan: mengapa istilah 'membandingkan dua titik saja' (red/green scorecard) berbahaya? (Kunci: dua titik tidak dapat membedakan sinyal nyata dari kebisingan alami). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar tetap mematuhi matematika Shewhart ISO 7870-2:2023.</p>
  <h4>Keterkaitan</h4><p>Memperluas penggunaan peta I-MR (Bab 7) ke luar lantai permesinan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Process Behavior Chart memerlukan rumus yang berbeda dari peta I-MR standar.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Laporan Red/Green dari Prediksi Perilaku</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesalahan manajemen yang selalu bereaksi terhadap perubahan warna merah/hijau dibanding target anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah cara membaca KPI pabrik dari sekadar perbandingan target tunggal menjadi grafik deret waktu.</p>
  <h4>Poin bahasan</h4><p>Kelemahan tabel KPI berwarna merah/hijau bulanan (tidak membedakan variasi alami dari perubahan sistemik); bahaya menuntut penjelasan atas fluktuasi acak; cara menyandingkan target dengan batas perilaku alami.</p>
  <h4>Definisi &amp; notasi</h4><p>Target (Goal/Voice of Business) vs UNPL/LNPL (Voice of Process).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil 12–24 data KPI historis berurutan. 2. Hitung dan plot garis X-bar, UNPL, dan LNPL. 3. Jika seluruh data stabil di dalam batas namun masih di bawah target, hentikan menyalahkan staf dan ubahlah proses kerja sistemnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tingkat pengiriman tepat waktu (OTD) berayun acak antara 88%–96% (stabil, rata-rata 92%) sementara target manajemen adalah 98%. Rapat evaluasi setiap kali OTD jatuh ke 89% tidak mengubah sistem; perbaikan membutuhkan perubahan kapasitas/penjadwalan. Latihan: kapan rapat investigasi harian layak difokuskan pada satu angka OTD tunggal? (Kunci: ketika angka tersebut menembus di bawah LNPL atau menunjukkan pergeseran sistematis). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Strategi penyusunan target bisnis Balanced Scorecard berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengulang paralelisme penting dengan Bab 2 (UCL/LCL vs USL/LSL).</p>
  <h4>Kesalahan umum</h4><p>Memberi sanksi tiap kali satu metrik berada di sisi merah target padahal masih berada di dalam kebisingan alami sistem.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Aturan Tiga Sigma Sederhana pada XmR</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan kesederhanaan agar grafik tetap mudah dipakai oleh manajer maupun supervisor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas deteksi minimal yang praktis untuk pemantauan KPI manajerial.</p>
  <h4>Poin bahasan</h4><p>Tiga sinyal praktis pada XmR: (1) satu titik di luar UNPL/LNPL, (2) pergeseran 8+ titik berurutan di satu sisi rata-rata, (3) 3 dari 4 titik berturut-turut berada lebih dekat ke batas daripada ke garis tengah (sisi sama).</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi cepat tanpa membebani pengguna dengan banyak aturan zona.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung X-bar dan mR-bar dari minimal 12–20 titik awal. 2. Gambar UNPL/LNPL = X-bar ± 2,66*mR-bar. 3. Terapkan tiga aturan deteksi sederhana tersebut untuk memutuskan apakah sebuah perubahan layak ditindaklanjuti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konsumsi energi bulanan pabrik (kWh/unit) selama 8 bulan terakhir selalu berada sedikit di atas garis rata-rata historis meskipun belum melewati UNPL. Aturan 8 titik mengonfirmasi adanya kebocoran atau penurunan efisiensi peralatan yang perlu diaudit. Latihan: mengapa minimal 12–20 titik awal tetap dianjurkan sebelum mengunci garis rata-rata? (Kunci: agar estimasi kebisingan mR-bar tidak terlalu labil). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Untuk audit proses manufaktur presisi tinggi, gunakan standar lengkap ISO 7870-2:2023 (Bab 5–6 dan 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi versi terapan cepat dari Bab 7 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan tren permanen dari hanya 3 atau 4 data bulanan.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Tampering pada Keputusan Manajerial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak nyata reaksi berlebihan pada jadwal pembelian, inventaris, dan tenaga kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi contoh tampering non-mesin dan cara menghentikannya.</p>
  <h4>Poin bahasan</h4><p>Efek cambuk (bullwhip effect) akibat selalu mengubah pesanan mengikuti lonjakan acak bulan lalu; prinsip Deming Funnel Experiment (ringkas konseptual) sebagai gambaran bahwa koreksi pada noise memperbesar sebaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Over-reaction / tampering = mengubah parameter sistem hanya berdasarkan satu titik kebisingan acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sebelum mengubah SOP, jadwal, atau anggaran akibat kenaikan/penurunan bulan ini, plot angka tersebut ke XmR. 2. Bila masih dalam batas alami, pertahankan stabilitas keputusan sambil fokus pada perbaikan sistem jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika komplain pelanggan naik dari 4 menjadi 7 kasus bulan ini (padahal batas UNPL = 11), manajer menambah 2 staf layanan permanen; bulan berikutnya komplain turun ke 3. Tanpa peta perilaku, keputusan bereaksi pada noise menciptakan biaya tak perlu. Latihan: apa yang terjadi pada variansi output bila seseorang terus menggeser setelan ke arah berlawanan tiap kali bacaan meleset di dalam batas normal? (Kunci: variansi total justru membengkak sekitar dua kali lipat). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan matematis eksperimen corong Deming tidak diturunkan di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menguatkan filosofi Bab 1.A di ranah kepemimpinan mutu.</p>
  <h4>Kesalahan umum</h4><p>Mengejar fluktuasi acak harian seolah-olah selalu ada perubahan mendasar di lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Studi Mini: Laporan Kinerja Limbah Bulanan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Process Behavior Chart pada data scrap bulanan pabrik untuk membedakan perbaikan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara visual apakah program pengurangan scrap berhasil menggeser perilaku proses.</p>
  <h4>Poin bahasan</h4><p>Data 18 bulan persentase scrap; 12 bulan sebelum program (CL = 3,2%) vs 6 bulan sesudah program; deteksi apakah penurunan benar-benar menembus LNPL atau membentuk rangkaian 8 titik di bawah CL.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keberhasilan perbaikan pada grafik: perpindahan tingkat rata-rata (step shift turun) yang menetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot seluruh 18 bulan berurutan dengan batas dihitung dari 12 bulan baseline awal. 2. Amati posisi 6 bulan setelah perbaikan terhadap garis CL dan LNPL baseline. 3. Hanya bila sinyal penurunan terbukti nyata secara statistik, hitung ulang CL baru yang lebih rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah perbaikan setelan die-casting, scrap turun dari 3,2% ke 1,9% selama 6 bulan beruntun dan 3 titik berada di bawah LNPL = 2,1%. Bukti statistik kuat mengonfirmasi perbaikan berhasil. Latihan: mengapa batas baseline awal tidak langsung dihapus begitu perbaikan diluncurkan? (Kunci: agar ada pembanding objektif untuk membuktikan apakah perubahan benar-benar berbeda dari perilaku lama). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 menuju pengenalan singkat peta sensitif pergeseran kecil (CUSUM/EWMA) pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemantauan KPI dengan validasi proyek DMAIC pada Buku 55.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung ulang batas kendali pada hari pertama perbaikan sehingga keberhasilan tidak dapat dibuktikan secara visual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Mengenal Peta Pergeseran Kecil: CUSUM dan EWMA (Tinjauan Ringkas)</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan keterbatasan peta Shewhart untuk mendeteksi pergeseran sangat kecil (kurang dari 1,5σ) serta mengenalkan dua alternatif utamanya sebagai wawasan lanjutan.</p>
  <details>
  <summary><h3>A. Keterbatasan Shewhart pada Pergeseran Sangat Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa peta Shewhart lambat menangkap pergeseran rata-rata 0,5 hingga 1,0 sigma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan pergeseran kecil menjadi alasan beralih dari Shewhart murni ke CUSUM atau EWMA.</p>
  <h4>Poin bahasan</h4><p>Sifat 'tanpa memori' (memoryless) pada aturan dasar Shewhart 3-sigma; perbandingan ARL_1 pada pergeseran 0,5σ (Shewhart ≈ 155 subgrup vs CUSUM/EWMA ≈ 20–30 subgrup); perbandingan pada pergeseran besar 3σ (Shewhart tetap cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran delta = |mu_1 - mu_0| / sigma_stat; peta bermemori (memory charts).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nilai besarnya pergeseran terkecil yang penting secara rekayasa/ekonomi. 2. Bila fokus utama adalah menangkap lonjakan besar cepat (≥ 2σ), Shewhart sudah optimal. 3. Bila proses sangat presisi dan pergeseran halus (0,5σ–1,0σ) sangat mahal, pertimbangkan CUSUM atau EWMA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lini pengisian obat bernilai tinggi, kelebihan isi sebesar 0,5σ merugikan jutaan rupiah per minggu meski belum menyentuh UCL Shewhart. Peta EWMA mendeteksi pergeseran itu jauh lebih cepat. Latihan: mengapa Shewhart disebut peta tanpa memori pada aturan dasarnya? (Kunci: karena keputusan titik ke-t hanya melihat posisi titik ke-t saja, tidak mengakumulasi deviasi titik sebelumnya). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derivasi penuh parameter optimal CUSUM/EWMA (termasuk di ISO 7870-3 dan 7870-4).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas alami standar Shewhart ISO 7870-2:2023.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CUSUM/EWMA selalu menggantikan Shewhart pada semua mesin pabrik tanpa mempertimbangkan kompleksitas operasionalnya.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Dasar Peta CUSUM (Cumulative Sum)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara CUSUM menjumlahkan deviasi kecil secara kumulatif agar sinyal halus cepat menumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan intuisi parameter k (reference value) dan h (decision interval) pada CUSUM tabular.</p>
  <h4>Poin bahasan</h4><p>Prinsip penjumlahan beruntun deviasi (x_i - target - k); dua statistik satu sisi C+ (naik) dan C- (turun); pemicu sinyal ketika C+ atau C- melampaui batas h.</p>
  <h4>Definisi &amp; notasi</h4><p>C+_i = max(0, x_i - (mu_0 + K) + C+_(i-1)); C-_i = max(0, (mu_0 - K) - x_i + C-_(i-1)); K = k*sigma, H = h*sigma.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan nilai target mu_0 dan besarnya pergeseran yang ingin dideteksi (mis. 1σ → pilih k = 0,5). 2. Pilih batas keputusan h (umumnya 4 atau 5 untuk ARL_0 tinggi). 3. Perbarui nilai kumulatif C+ dan C- setiap sampel baru; bunyikan alarm jika salah satu melampaui H.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika target 10,00 mm dan tiap sampel konsisten sedikit tinggi di 10,03 mm (deviasi kecil), peta Shewhart diam saja namun CUSUM menumpuk +0,03 setiap jam hingga cepat melewati batas H. Latihan: mengapa nilai C+ dan C- selalu dibatasi minimum 0? (Kunci: agar akumulasi deviasi negatif masa lalu tidak memperlambat deteksi lonjakan positif baru). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Implementasi perangkat lunak dan tabel ARL CUSUM penuh berada pada literatur lanjutan ISO 7870-4.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep batas sensitivitas Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Memaksa operator menghitung CUSUM tabular secara manual dengan pensil di lantai pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Dasar Peta EWMA (Exponentially Weighted Moving Average)</h3></summary>
  <p><strong>Catatan:</strong> Memahami rata-rata bergerak terbobot eksponensial yang sangat efektif untuk data individu dan pemantauan otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti parameter bobot lambda (0 kurang dari lambda ≤ 1) terhadap memori grafik EWMA.</p>
  <h4>Poin bahasan</h4><p>Rumus z_i = lambda * x_i + (1 - lambda) * z_(i-1); nilai lambda kecil (0,05–0,20) peka terhadap pergeseran halus; lambda = 1 identik dengan peta Shewhart biasa; ketahanan relatif baik terhadap ketidaknormalan ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>z_i = lambda * x_i + (1 - lambda) * z_(i-1); batas stabil asimtotik = mu_0 ± L * sigma * sqrt(lambda / (2 - lambda)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih faktor bobot lambda (biasanya 0,10 hingga 0,20) dan pengali batas L (biasanya 2,7–3,0). 2. Inisialisasi z_0 = target mu_0. 3. Perbarui z_i setiap kali data baru x_i masuk. 4. Bandingkan z_i terhadap UCL/LCL EWMA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan lambda = 0,20, setiap titik EWMA memberi bobot 20% pada data terbaru dan 80% pada ringkasan sejarah sebelumnya; akibatnya garis grafik terlihat sangat mulus dan mudah menangkap pergeseran halus 0,75σ. Latihan: apa yang terjadi jika lambda disetel ke nilai 1,0? (Kunci: memori masa lalu nol sehingga EWMA berubah persis menjadi peta Shewhart biasa). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain standar EWMA lengkap mengacu ke ISO 7870-6.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif populer terhadap peta I-MR saat proses otomatis berpresisi tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan bobot lambda kepada operator sebagai 'rata-rata biasa' tanpa menerangkan pengaruh lambatnya respons pada lonjakan tiba-tiba.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Kombinasi Shewhart + EWMA/CUSUM</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keunggulan Shewhart (lonjakan besar) dan EWMA/CUSUM (pergeseran kecil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi tepat pada sistem pemantauan otomatis modern (MES/SCADA).</p>
  <h4>Poin bahasan</h4><p>Mengapa lonjakan 4σ tiba-tiba tetap lebih cepat tertangkap Shewhart; cara memasang keduanya secara paralel pada layar insinyur sementara operator tetap memakai Shewhart sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Dual monitoring: Shewhart untuk lonjakan besar + EWMA/CUSUM untuk drift halus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Biarkan operator lantai produksi memantau peta Shewhart (X-bar/R atau I-MR) yang mudah dibaca. 2. Di tingkat perangkat lunak insinyur, jalankan pemantauan EWMA/CUSUM latar belakang untuk mendeteksi pergeseran kecil lebih awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lini pengemasan farmasi, sistem alarm otomatis memberi notifikasi kuning ke insinyur bila EWMA melewati batas (drift 0,6σ), sementara lampu merah lini berhenti hanya menyala bila Shewhart mendeteksi lonjakan besar atau pelanggaran spesifikasi. Latihan: mana yang lebih mudah diterangkan saat pelatihan operator baru: X-bar/R atau CUSUM? (Kunci: X-bar/R). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pembangunan perangkat lunak MES/SCADA berada pada bidang teknik komputer/otomasi.</p>
  <h4>Keterkaitan</h4><p>Menutup tinjauan lanjutan menuju penerapan praktis di lantai pabrik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan grafik CUSUM dan Shewhart bertumpuk di satu layar operator hingga memicu kebingungan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Shewhart, CUSUM, dan EWMA</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria pemilihan tegas agar pembaca memakai alat proporsional dengan kebutuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketiga keluarga peta berdasarkan kemudahan, sensitivitas pergeseran, dan kecocokan operator.</p>
  <h4>Poin bahasan</h4><p>Shewhart (paling mudah, cepat pada ≥ 2σ, standar operator); CUSUM (sangat cepat pada 0,5–1,5σ, ideal deteksi shift kecil terkomputerisasi); EWMA (mulus, tahan non-normalitas ringan, bagus untuk data individu kontinu).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks pemilihan keluarga peta kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nilai ketersediaan perangkat lunak dan kompetensi tim. 2. Evaluasi ukuran pergeseran kritis yang paling merugikan. 3. Pilih Shewhart sebagai fondasi wajib sebelum menambah CUSUM/EWMA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bengkel CNC kecil berkapasitas 10 mesin cukup memaksimalkan X-bar/R dan I-MR Shewhart tanpa perlu membeli perangkat lunak CUSUM. Latihan: peta mana yang paling tahan terhadap sedikit ketidaknormalan pada data individu (n = 1)? (Kunci: EWMA dengan lambda kecil). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 menuju tata kelola pemeliharaan peta kendali harian pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mengembalikan fokus penuh buku ke penerapan Shewhart yang kokoh.</p>
  <h4>Kesalahan umum</h4><p>Mengadopsi metode statistik canggih ketika pencatatan dasar X-bar/R belum berjalan konsisten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Penerapan dan Pemeliharaan Peta Kendali di Lantai Pabrik</h2></summary>
<p><strong>Catatan:</strong> Membahas faktor manusia, disiplin pencatatan, dan aturan kapan batas kendali boleh direvisi agar sistem SPC bertahan jangka panjang.</p>
  <details>
  <summary><h3>A. Merancang Lembar Peta Kendali yang Ramah Operator</h3></summary>
  <p><strong>Catatan:</strong> Menjamin formulir kertas atau layar digital mudah diisi dalam waktu di bawah satu menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun elemen tata letak minimal untuk lembar kerja SPC operator.</p>
  <h4>Poin bahasan</h4><p>Informasi kepala (nama part, nomor mesin, karakteristik, satuan, alat ukur, tanggal batas revisi); kotak data vertikal sejajar dengan titik grafik; ruang khusus catatan kejadian/tindakan korektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip visual factory: mudah diisi, mudah dibaca, mudah ditindaklanjuti.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Batasi satu lembar kerja untuk satu karakteristik kritis (CTQ). 2. Sediakan ruang hitung sederhana bila manual (jumlah, rata-rata, rentang). 3. Tempelkan ringkasan OCAP tepat di samping atau bagian belakang lembar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti formulir SPC tiga halaman penuh rumus rumit menjadi satu kartu A4 dengan garis UCL/LCL berwarna jelas dan 3 baris OCAP menaikkan kepatuhan pengisian operator dari 40% menjadi 96%. Latihan: informasi apa yang wajib dicatat tepat di titik di mana sebuah sinyal keluar batas muncul? (Kunci: waktu/shift, dugaan penyebab, dan tindakan yang diambil). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan antarmuka aplikasi HMI/web SPC di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori OCAP Bab 2.E dengan eksekusi nyata harian.</p>
  <h4>Kesalahan umum</h4><p>Memakai layar Excel penuh tabel angka kecil tanpa grafik besar yang bisa langsung dilihat dari jarak 2 meter.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Batas Kendali Boleh Dihitung Ulang (Revisi Batas)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah dua kutub kesalahan: membiarkan batas usang selamanya vs merevisi batas terlalu sering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kriteria objektif untuk menghitung ulang batas kendali Fase II.</p>
  <h4>Poin bahasan</h4><p>Alasan sah revisi: perbaikan proses terverifikasi (mis. alat baru menurunkan variasi permanen), penggantian mesin/cetakan/desain, perubahan material permanen. Alasan terlarang: sekadar agar titik merah menghilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Manajemen perubahan batas: versi batas, tanggal efektif, alasan teknis, persetujuan insinyur mutu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan arsip batas lama beserta tanggal berlakunya. 2. Pastikan terdapat minimal 20–25 subgrup bersih setelah perubahan proses sebelum menetapkan batas baru. 3. Beri garis vertikal putus-putus pada grafik yang menandai tanggal berlakunya batas baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah proyek perbaikan mengganti pompa takar, variasi turun 35% dan seluruh 25 titik berikutnya berada sangat dekat garis tengah (di dalam Zona C). Barulah batas kendali dipersempit dengan nomor revisi 'Batas v2 — efektif 1 Mei'. Latihan: mengapa menghitung ulang batas kendali setiap minggu secara otomatis adalah praktik berbahaya? (Kunci: pergeseran buruk bertahap akan ikut terserap ke batas baru sehingga proses memburuk tanpa alarm). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengendalian dokumen ISO 9001 tidak dibahas rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep batas beku Fase II dari Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui permintaan operator 'minta tolong lebarkan garis UCL karena mesin lagi sering bunyi alarm'.</p>
  </details>
  <details>
  <summary><h3>C. Mencegah Praktik Pengisian Data Palsu ('Pencil-Whipping')</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala dan akar budaya yang mendorong operator menuliskan angka karangan di peta kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lingkungan kerja dan pemeriksaan ringan yang mendorong pelaporan jujur.</p>
  <h4>Poin bahasan</h4><p>Gejala khas data palsu (angka selalu persis di tengah, tanpa variasi acak, tidak pernah ada titik di luar batas, angka terakhir selalu nol/lima); penyebab utama (operator takut disalahkan saat ada titik merah); solusi audit lembut &amp; budaya belajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Integritas data lantai produksi (data integrity).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kewajaran pola sebaran angka dan digit terakhir secara berkala. 2. Ubahlah respons manajemen saat ada titik merah dari 'siapa yang salah?' menjadi 'apa yang terjadi pada mesin?'. 3. Bila memungkinkan, hubungkan alat ukur langsung ke komputer untuk mengurangi salah ketik dan bias.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama 6 bulan, 120 subgrup dimensi poros tercatat selalu di rentang 20,000–20,002 mm (nol alarm), padahal audit acak menunjukkan banyak poros berada di 20,018 mm. Operator mengaku takut dimarahi jika titik keluar batas. Latihan: apa langkah terpenting untuk mencegah pencil-whipping selain otomatisasi? (Kunci: menghilangkan budaya menyalahkan operator dan menjadikan sinyal merah sebagai informasi perbaikan bersama). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Audit kepatuhan regulasi farmasi (21 CFR Part 11) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan faktor manusia dengan mutu input seluruh rumus SPC.</p>
  <h4>Kesalahan umum</h4><p>Memberi bonus shift berdasarkan 'berapa sedikit titik merah yang tertulis di lembar peta kendali'.</p>
  </details>
  <details>
  <summary><h3>D. Audit Periodik Kesehatan Program SPC Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan peta kendali tidak berubah menjadi tumpukan kertas tak terpakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan tinjauan bulanan singkat terhadap efektivitas peta kendali yang aktif.</p>
  <h4>Poin bahasan</h4><p>Tiga pertanyaan audit: apakah parameter ini masih kritis? apakah setiap titik merah memiliki catatan tindakan? apakah peta ini pernah memicu perbaikan nyata?</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjauan relevansi (living control plan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih sampel 5 peta kendali aktif per area setiap bulan. 2. Periksa kelengkapan tanggal, garis batas terbaru, dan catatan OCAP pada titik anomali. 3. Hentikan/arsipkan peta pada parameter yang sudah sangat stabil bertahun-tahun agar tim fokus pada titik risiko baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu pabrik memelihara 80 peta kendali namun hanya 12 yang benar-benar dibaca supervisor; sisanya diarsipkan langsung tanpa diperiksa. Memangkas menjadi 25 peta berisiko tinggi menaikkan kualitas respons drastis. Latihan: kapan sebuah karakteristik kritis boleh dikurangi frekuensi pemantauannya? (Kunci: setelah menunjukkan stabilitas dan kapabilitas tinggi dalam jangka panjang dan tidak ada perubahan 4M). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Audit sistem mutu menyeluruh berada pada domain manajemen mutu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 menuju integrasi penuh dengan MSA dan Kapabilitas di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menambah puluhan peta kendali baru setiap tahun tanpa pernah menonaktifkan peta usang.</p>
  </details>
  <details>
  <summary><h3>E. Pelatihan Singkat Operator untuk Membaca Sinyal Sendiri</h3></summary>
  <p><strong>Catatan:</strong> Memberdayakan operator sebagai penjaga garis depan kualitas proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kurikulum pelatihan 60 menit bagi operator produksi.</p>
  <h4>Poin bahasan</h4><p>Materi inti: cara mengukur yang konsisten; cara memplot titik; arti garis CL/UCL/LCL (bukan batas lulus/gagal); tiga sinyal wajib lapor; cara mengisi catatan kejadian; larangan mengubah setelan pada variasi acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemberdayaan lini depan (operator-led SPC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan contoh angka nyata dari mesin mereka sendiri. 2. Lakukan simulasi latihan memplot 5 subgrup dan memutuskan kapan harus menekan tombol berhenti/panggil teknisi. 3. Dampingi selama 2 minggu pertama hingga kebiasaan terbentuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melalui simulasi 1 jam dengan data mesin sendiri, operator langsung memahami mengapa satu titik di luar garis merah bukan berarti kegagalan pribadi, melainkan tanda untuk memeriksa keausan mata pahat. Latihan: topik apa yang TIDAK perlu dibebankan pada pelatihan operator dasar? (Kunci: derivasi rumus konstanta A2/d2 atau perhitungan ARL teoritis). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Desain kurikulum pendidikan formal berada pada bidang Pendidikan.</p>
  <h4>Keterkaitan</h4><p>Memastikan penerapan SPC bertahan saat insinyur tidak berada di samping mesin.</p>
  <h4>Kesalahan umum</h4><p>Melatih operator dengan slide rumus statistik kuliah sehingga mereka langsung merasa SPC terlalu rumit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Integrasi Peta Kendali (SPC) dengan MSA dan Capability</h2></summary>
<p><strong>Catatan:</strong> Menyatukan tiga pilar utama Pengendalian Mutu Statistik: Buku 29 (MSA), Buku 54 (SPC), dan Buku 53 (Capability).</p>
  <details>
  <summary><h3>A. Ketergantungan Peta Kendali terhadap MSA (Buku 29)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan dampak variansi alat ukur terhadap lebar batas kendali dan sensitivitas deteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana %GRR buruk dapat menyamarkan sinyal proses sejati.</p>
  <h4>Poin bahasan</h4><p>Variansi total teramati = variansi proses + variansi alat ukur; bila %GRR terlalu tinggi, batas kendali melebar sehingga pergeseran rata-rata tidak terdeteksi; bila resolusi buruk, peta R menjadi berundak dan memicu alarm palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_obs^2 = sigma_proses^2 + sigma_ukur^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan studi Gage R&amp;R (%GRR dan ndc) diselesaikan sebelum memasang peta kendali permanen. 2. Bila ditemukan pola aneh atau lonjakan tiba-tiba pada peta, selalu verifikasi apakah alat ukur terkalibrasi dan bebas kerusakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikrometer rusak menambah noise pengukuran besar sehingga batas kendali X-bar melebar dua kali lipat dan gagal menangkap pergeseran 0,04 mm selama berhari-hari. Latihan: berapa syarat umum nilai ndc minimal agar peta kendali dapat membaca variasi dengan baik? (Kunci: ndc ≥ 5, rincian penuh di Buku 29). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Metode pelaksanaan MSA penuh tidak diulang di sini (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang hubungan erat dengan Buku 29 sejak Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Membuat batas kendali dari data mentah tanpa pernah menguji kesepakatan antar-operator dan alat ukur.</p>
  </details>
  <details>
  <summary><h3>B. Mengirim Estimasi Sigma Stabil dari Buku 54 ke Buku 53</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara eksplisit alur matematis dari peta kendali stabil menuju perhitungan Cp/Cpk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan estimasi sigma_within untuk Buku 53 diambil hanya setelah peta R/S/MR terbukti terkendali.</p>
  <h4>Poin bahasan</h4><p>Tiga jembatan estimasi: R-bar / d2 (dari peta X-bar/R), S-bar / c4 (dari peta X-bar/S), dan MR-bar / 1,128 (dari peta I-MR); mengapa proses tak stabil menghancurkan arti prediktif Cpk.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_within = R-bar / d2 = S-bar / c4 = MR-bar / 1,128.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan peta kendali Fase I dan bersihkan penyebab khusus terverifikasi. 2. Konfirmasi tidak ada titik di luar batas pada peta sebaran maupun pusat. 3. Ekspor nilai sigma_within stabil tersebut ke rumus Cp dan Cpk pada Buku 53.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peta X-bar/R (n = 5) stabil menghasilkan R-bar = 0,0465 mm. Maka sigma_within = 0,0465 / 2,326 = 0,0200 mm yang sah dipakai untuk menghitung Cp/Cpk pada Buku 53. Latihan: apa risikonya bila seseorang menghitung Cpk saat peta R menunjukkan 5 titik di atas UCL? (Kunci: nilai sigma_within membengkak tidak valid dan tidak mampu memprediksi laju cacat masa depan). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh interval kepercayaan, non-normalitas, dan Pp/Ppk berada pada Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menjadi simpul utama yang mengikat Buku 54 dan Buku 53.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Cp dan Cpk setiap hari langsung dari data mentah tanpa memeriksa grafik kendali terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah Peta Kendali dari Pemantauan ke Pemicu DMAIC (Buku 55)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana proses yang stabil tetapi tidak mampu (stabil, Cpk rendah) memicu proyek perbaikan terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan masalah yang cukup diselesaikan dengan OCAP lokal versus masalah yang butuh proyek Six Sigma DMAIC.</p>
  <h4>Poin bahasan</h4><p>Sinyal penyebab khusus → OCAP cepat oleh operator/teknisi. Variasi penyebab umum terlalu lebar (stabil tetapi Ppk kurang dari 1,33) → buka charter proyek DMAIC (Buku 55).</p>
  <h4>Definisi &amp; notasi</h4><p>OCAP (tindakan reaktif stabilisasi) vs DMAIC (tindakan sistemik reduksi variasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika peta kendali menunjukkan titik di luar batas, selesaikan dengan OCAP. 2. Jika peta kendali sudah mulus stabil namun tingkat scrap masih tinggi atau Cpk kurang dari 1,33, kumpulkan data dan ajukan proyek perbaikan DMAIC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peta X-bar/R mesin cetak plastik sangat stabil tanpa satu pun titik keluar batas selama 3 bulan, namun Ppk hanya 0,85 sehingga scrap mencapai 1%. Mengubah setelan harian tidak membantu; tim membuka proyek DMAIC (Buku 55) untuk mengoptimalkan desain parameter cetakan. Latihan: buku mana yang membahas tahap define–measure–analyze–improve–control dan peran belt? (Kunci: Buku 55 — DMAIC Six Sigma). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Tata kelola proyek DMAIC sepenuhnya dibahas pada Buku 55.</p>
  <h4>Keterkaitan</h4><p>Memperjelas transisi estafet ke buku berikutnya di rumpun ini.</p>
  <h4>Kesalahan umum</h4><p>Menyuruh operator terus mencari 'penyebab khusus' padahal masalah sebenarnya adalah keterbatasan sistem yang stabil.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Pemisahan Tegas dengan Batas Cakupan Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peta batas kompetensi Buku 54 dalam satu matriks rujukan lintas buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah tumpang tindih pembahasan saat menyusun laporan mutu gabungan.</p>
  <h4>Poin bahasan</h4><p>Buku 29 → akurasi &amp; presisi sistem ukur; Buku 53 → distribusi, normalitas, Cp/Cpk/Pp/Ppk; Buku 54 → stabilitas waktu &amp; sinyal peta kendali; Buku 55 → manajemen proyek perbaikan &amp; DPMO; Buku 58 → 7 QC tools (Pareto, fishbone, check sheet).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta tanggung jawab teknis antar-buku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat menulis laporan mutu, cantumkan bab rujukan sesuai masalah: stabilitas dari peta kendali (Buku 54), angka kemampuan dari histogram/indeks (Buku 53), dan keandalan ukur dari MSA (Buku 29).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan PPAP ideal memisahkan tiga bagian: lampiran A validasi Gage R&amp;R (Buku 29), lampiran B stabilitas X-bar/R 25 subgrup (Buku 54), dan lampiran C perhitungan Ppk beserta interval kepercayaan (Buku 53). Latihan: jika laporan hanya melampirkan lampiran C tanpa A dan B, apakah layak dipercaya? (Kunci: tidak, karena asumsi stabilitas dan kelayakan alat ukur belum terbukti). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Memastikan tidak ada duplikasi materi lintas buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 menuju studi kasus terpadu Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu angka Cpk dapat menggantikan seluruh fungsi pemantauan waktu-nyata peta kendali.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Harian Terpadu: Ukur → Plot → Bertindak → Evaluasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum siklus kerja berulang di lantai pabrik dalam empat langkah ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rutinitas SPC yang berkesinambungan tanpa membebani produksi.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: ukur dengan alat layak; Langkah 2: plot segera secara waktu-nyata; Langkah 3: jika ada sinyal, jalankan OCAP dan catat; Langkah 4: rekap berkala untuk evaluasi kapabilitas (Buku 53).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus real-time vs siklus evaluasi berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan pengukuran dan plotting langsung di titik kerja (bukan menumpuk kertas di akhir shift). 2. Tangani sinyal seketika saat akar masalah masih segar. 3. Rekap bulanan untuk melihat tren jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memplot titik setiap jam membuat operator menemukan suhu cetakan naik tepat jam 11:00 (hanya merusak sedikit produk); bila diinput ke Excel esok pagi, kerugian sudah berlangsung satu shift penuh. Latihan: mengapa plotting waktu-nyata jauh lebih bernilai daripada laporan akhir bulan? (Kunci: memungkinkan pencegahan cacat sebelum batch besar telanjur diproduksi). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 menuju studi kasus industri menyeluruh Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori menjadi kebiasaan operasional.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan seluruh data pengukuran selama sebulan lalu baru menggambar peta kendali untuk arsip audit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Industri Menyeluruh</h2></summary>
<p><strong>Catatan:</strong> Mempraktikkan pemilihan peta, perhitungan batas, pembacaan aturan, dan penentuan tindakan korektif pada tiga skenario pabrik nyata.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Mesin Bubut CNC (X-bar/R dan Deteksi Keausan Pahat)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan urutan pembacaan R dulu baru X-bar disertai deteksi tren keausan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas kendali, mengidentifikasi titik sinyal, dan merancang interval pergantian pahat.</p>
  <h4>Poin bahasan</h4><p>Proses pembubutan diameter poros, n = 5/jam, k = 25 subgrup (A2 = 0,577, D3 = 0, D4 = 2,114); R-bar = 0,035 mm, X-double-bar = 25,000 mm; pola tren 6 titik naik menjelang akhir shift.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas: UCL_R = 0,0740 mm, LCL_R = 0; UCL_X = 25,0202 mm, LCL_X = 24,9798 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konfirmasi seluruh 25 titik R berada di bawah UCL_R = 0,0740 mm (variasi stabil). 2. Evaluasi peta X-bar terhadap batas 25,000 ± 0,0202 mm. 3. Deteksi rangkaian 6 titik naik terus (25,002 → 25,017 mm) meski masih di dalam UCL_X. 4. Jadwalkan penggantian/kompensasi offset pahat sebelum titik melampaui UCL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: penerapan jadwal offset preventif setiap 6 jam menghentikan lonjakan di luar UCL dan menekan scrap hingga di bawah 0,05%. Latihan: hitung estimasi sigma_within untuk diteruskan ke perhitungan Cp di Buku 53 (d2 = 2,326). (Kunci: 0,035 / 2,326 = 0,0150 mm). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan kode G kompensasi CNC berada pada domain teknik pemesinan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5, 11, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menunggu sampai titik benar-benar melewati UCL_X sebelum mengganti pahat yang sudah tampak aus sejak 6 jam lalu.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Batch Pencampuran Kimia (I-MR dan Sinyal Penyumbatan)</h3></summary>
  <p><strong>Catatan:</strong> Menangani produksi bervolume rendah satu bacaan per batch menggunakan I-MR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas kendali I-MR, menemukan lonjakan tunggal, dan merevisi batas secara sah.</p>
  <h4>Poin bahasan</h4><p>Pengukuran viskositas 20 batch berturut-turut; X-bar = 120 cP, MR-bar = 3,5 cP; lonjakan pada batch 14 sebesar 132 cP akibat saringan pipa tersumbat sebagian.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas awal: UCL_MR = 11,43 cP, LCL_MR = 0; UCL_I = 129,31 cP, LCL_I = 110,69 cP.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa peta MR: MR_14 = 12,0 cP dan MR_15 = 11,8 cP keduanya melewati UCL_MR = 11,43 cP (pola kembar akibat 1 lonjakan). 2. Verifikasi peta I: batch 14 (132 cP) melewati UCL_I = 129,31 cP. 3. Konfirmasi penyebab fisik (filter kotor). 4. Keluarkan batch 14 (dan tinjau MR_14/MR_15), lalu hitung ulang batas Fase II bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah filter dibersihkan dan batch 14 dikeluarkan dari estimasi batas, MR-bar turun ke 2,6 cP sehingga batas I menyempit ke ukuran sejati proses (sekitar ±6,9 cP). Latihan: mengapa satu kesalahan di batch 14 memicu dua titik tinggi sekaligus di peta MR? (Kunci: karena batch 14 dipakai menghitung MR_14 dan MR_15). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain filtrasi fluida berada pada teknik kimia/proses.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan MR_15 atau mencari kerusakan kedua padahal penyebabnya sama yaitu batch 14.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Inspeksi Visual Botol Kemasan (Peta p Berubah-Ubah)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan batas kendali bertingkat pada volume inspeksi harian yang tidak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung p-bar berbobot dan batas UCL_i harian untuk membedakan lonjakan sejati dari sampel kecil.</p>
  <h4>Poin bahasan</h4><p>Data 15 hari volume inspeksi berfluktuasi antara 500 hingga 1.500 botol/hari; total botol 15.000, total cacat 300 (p-bar = 0,020 = 2,0%); perbandingan hari dengan n = 500 vs n = 1.500.</p>
  <h4>Definisi &amp; notasi</h4><p>UCL_i = 0,020 + 3 * sqrt(0,020 * 0,980 / n_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung p-bar berbobot = 300 / 15.000 = 0,020. 2. Pada hari n = 500: UCL = 0,020 + 3*sqrt(0,0196/500) = 0,0388 (3,88%). 3. Pada hari n = 1.500: UCL = 0,020 + 3*sqrt(0,0196/1.500) = 0,0308 (3,08%). 4. Nilai setiap titik harian terhadap batas UCL_i miliknya sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada hari A (n = 500) terdapat 17 cacat (p = 3,4% — masih di bawah UCL 3,88%, terkendali); sedangkan pada hari B (n = 1.500) terdapat 51 cacat (p = 3,4% — MELAMPAUI UCL 3,08%, di luar kendali!). Latihan: mengapa persentase 3,4% yang persis sama berstatus berbeda pada hari A dan hari B? (Kunci: karena bukti pada sampel 1.500 botol jauh lebih kuat daripada 500 botol sehingga batasnya lebih sempit). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Untuk cacat ganda per unit botol, beralihlah ke peta u (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu garis batas lurus rata-rata untuk seluruh 15 hari meski volume produksi berubah tiga kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Papan Sirkuit Cetak — Pemilihan Peta u vs Pareto</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pemetaan laju cacat total (peta u) dengan stratifikasi Pareto (Buku 58).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari tertutupi lonjakan cacat kritis di dalam tren total cacat.</p>
  <h4>Poin bahasan</h4><p>Inspeksi PCB berjumlah batch bervariasi; total cacat solder per papan (peta u) tampak datar, tetapi pemisahan 'jembatan solder (short)' mengungkap lonjakan tajam setelah pergantian stencil.</p>
  <h4>Definisi &amp; notasi</h4><p>u_total vs u_kritis per papan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot laju cacat keseluruhan pada peta u untuk memantau tren makro. 2. Pisahkan 2 jenis cacat kritis ke peta u tersendiri. 3. Cocokkan tanggal kenaikan u_kritis dengan jadwal penggantian stencil/pasta solder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: total cacat terlihat stabil di 1,2 cacat/PCB, tetapi cacat short kritis melonjak dari 0,05 ke 0,35/PCB akibat bukaan stencil aus. Pemisahan peta menyelamatkan ribuan papan dari penolakan pelanggan. Latihan: kapan kita memilih peta c dibanding peta u pada kasus PCB? (Kunci: peta c hanya boleh jika jumlah PCB per batch selalu persis sama setiap waktu). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Detail pembuatan diagram Pareto dibahas di Buku 58.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menilai kesehatan lini solder hanya dari satu angka total defect per papan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kesalahan Umum dari Keempat Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan pola kekeliruan teknis yang paling sering muncul di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan pencegahan kesalahan sebelum merancang sistem SPC baru.</p>
  <h4>Poin bahasan</h4><p>Lima jebakan teratas: salah pilih peta (X-bar vs I-MR, np vs p), salah subgrup (mencampur dua mesin), membandingkan X-bar dengan USL/LSL, membaca X-bar sebelum R bersih, serta merevisi batas tanpa alasan perbaikan nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan lima jebakan klasik SPC.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau setiap peta baru terhadap daftar lima jebakan ini sebelum diluncurkan. 2. Minta rekan sejawat meninjau desain subgrup dan perhitungan batas awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum meluncurkan peta kendali pada lini perakitan baru, audit internal menemukan bahwa subgrup diambil dari gabungan 3 stasiun berbeda; tim segera memisahkannya menjadi 3 peta terpisah per stasiun. Latihan: dari lima jebakan tersebut, mana yang paling sering terjadi saat mempresentasikan laporan kepada manajemen? (Kunci: menaruh garis toleransi USL/LSL pada peta rata-rata X-bar). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 menuju daftar periksa akhir praktisi pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh pembelajaran kasus menjadi kesiapan audit lapangan.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggandakan satu template Excel peta kendali ke seluruh lini tanpa mengecek kecocokan tipe data.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir Praktisi dan Peta Jalan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Menyediakan checklist operasional 10 poin untuk audit peta kendali serta jembatan penutup menuju DMAIC Six Sigma (Buku 55).</p>
  <details>
  <summary><h3>A. Daftar Periksa 10 Poin Sebelum Meluncurkan Peta Kendali</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap peta kendali yang dipasang di lantai produksi memenuhi standar ISO 7870-2:2023.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi kesiapan data, metode, operator, dan OCAP sebelum hari pertama pemantauan.</p>
  <h4>Poin bahasan</h4><p>Sepuluh poin: CTQ terpilih; MSA layak (Buku 29); tipe data &amp; peta tepat; subgrup rasional bebas campuran; k ≥ 20–25 subgrup (Fase I); peta sebaran bersih dulu; tidak ada garis USL/LSL pada X-bar; aturan deteksi proporsional; OCAP tertulis &amp; dipahami operator; jadwal audit &amp; revisi batas jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Status kesiapan peluncuran: 10/10 terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi setiap poin secara berurutan pada dokumen rencana kendali. 2. Tunda pembekuan batas Fase II bila ada prasyarat dasar (MSA atau subgrup rasional) yang belum terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum memasang peta I-MR pada tangki pencampur baru, insinyur mendapati poin 'OCAP tertulis' masih kosong sehingga ia menyusun 4 langkah respons bersama supervisor sebelum meluncurkannya. Latihan: poin mana yang menjadi prasyarat sebelum batas kendali dihitung? (Kunci: kelayakan MSA, pemilihan jenis peta, dan desain subgrup rasional). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan persyaratan audit eksternal IATF 16949 penuh.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh syarat dari Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Meluncurkan peta kendali tanpa melengkapi OCAP dan tanggung jawab tindak lanjut.</p>
  </details>
  <details>
  <summary><h3>B. Panduan Singkat Pemilihan Perangkat Lunak vs Manual</h3></summary>
  <p><strong>Catatan:</strong> Membantu tim memilih media kerja yang paling sesuai dengan skala pabrik dan tingkat kematangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan lembar kertas, spreadsheet terkontrol, dan sistem SPC digital.</p>
  <h4>Poin bahasan</h4><p>Kertas (baik untuk belajar, zero IT cost, tapi rawan salah hitung); spreadsheet terproteksi (mudah disesuaikan, perlu kunci rumus); perangkat lunak SPC/MES (otomatis, peringatan real-time, integrasi alat ukur, mencegah pencil-whipping).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pemilihan media: volume data, laju produksi, dan kedisiplinan tim.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan rumus pada spreadsheet dikunci agar tidak tertimpa tidak sengaja. 2. Pada lini cepat atau jumlah parameter banyak, prioritaskan koneksi otomatis alat ukur ke perangkat lunak SPC. 3. Pastikan semua tampilan tetap sederhana dan mudah dibaca operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bengkel dengan 2 mesin manual tetap sangat efektif memakai kartu A4 tercetak selama rutin ditinjau harian, sedangkan pabrik otomotif bervolume 50.000 unit/hari sangat terbantu oleh SPC digital waktu-nyata. Latihan: apa risiko utama memakai spreadsheet Excel yang rumusnya tidak dikunci? (Kunci: rumus batas kendali mudah berubah atau terhapus secara tidak sengaja saat input data). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi merek perangkat lunak komersial tertentu tidak dibahas demi menjaga netralitas teknis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan pemeliharaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membeli perangkat lunak SPC mahal dengan harapan masalah disiplin pengukuran otomatis selesai.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Keberhasilan Implementasi SPC</h3></summary>
  <p><strong>Catatan:</strong> Menentukan indikator dampak nyata agar SPC tidak berhenti sebagai proyek pelaporan semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi efektivitas program peta kendali dari penurunan scrap, waktu deteksi, dan stabilitas.</p>
  <h4>Poin bahasan</h4><p>Metrik keberhasilan bukan 'jumlah lembar peta terisi', melainkan: waktu rata-rata deteksi &amp; respons anomali, jumlah penyebab khusus permanen yang berhasil ditutup, penurunan laju scrap/rework, serta kenaikan Ppk jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>KPI kesehatan SPC: % anomali tertindaklanjuti, tren scrap, dan kestabilan Cpk/Ppk.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pantau persentase sinyal out-of-control yang memiliki catatan tindakan korektif nyata (target mendekati 100%). 2. Bandingkan laju scrap sebelum dan sesudah penerapan SPC melalui grafik perilaku proses (Bab 13). 3. Rayakan penutupan akar masalah yang permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 6 bulan setelah OCAP berjalan konsisten pada 5 karakteristik paling bermasalah, laju scrap turun dari 2,4% ke 0,8% dan keluhan pelanggan berkurang drastis. Latihan: mengapa metrik 'jumlah peta yang dicetak' bukan ukuran keberhasilan SPC yang baik? (Kunci: peta yang dicetak namun tidak dibaca dan tidak ditindaklanjuti tidak menghasilkan peningkatan mutu apa pun). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan finansial ROI/COPQ lengkap dibahas pada Buku 55.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemantauan rutin dengan hasil bisnis terukur.</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan tim mutu hanya dari kerapian warna binder peta kendali bulanan.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Transisi ke Buku 55 (DMAIC Six Sigma)</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca yang telah menguasai pemantauan proses menuju proyek peningkatan mutu lintas fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana data stabil dari peta kendali menjadi fondasi fase Measure dan Control dalam DMAIC.</p>
  <h4>Poin bahasan</h4><p>Pada DMAIC: fase Measure membutuhkan MSA (Buku 29) &amp; baseline stabilitas (Buku 54) + kapabilitas (Buku 53); fase Control mengandalkan peta kendali (Buku 54) dan OCAP untuk menjaga hasil perbaikan tetap bertahan selamanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur seri Pengendalian Mutu dan Six Sigma: Buku 29 → Buku 53 → Buku 54 → Buku 55 → Buku 58.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setelah proses stabil dan sinyal penyebab khusus terkuasai, pilih masalah biaya mutu tinggi yang persisten. 2. Bawa data baseline peta kendali dan nilai Ppk menuju proyek DMAIC pada Buku 55. 3. Gunakan kembali peta kendali di fase Control untuk mengunci keberhasilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim proyek Six Sigma tidak perlu menunggu berminggu-minggu memulai fase Control karena peta X-bar/R dan OCAP dari Buku 54 sudah siap memantau parameter kritis baru. Latihan: pada fase mana di DMAIC peta kendali paling berperan penting untuk mempertahankan hasil perbaikan? (Kunci: fase Control, dan juga fase Measure untuk menilai stabilitas baseline). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Detail proyek charter, DPMO, dan peran Yellow/Green/Black Belt sepenuhnya berada pada Buku 55.</p>
  <h4>Keterkaitan</h4><p>Menjadi simpul transisi resmi dari Buku 54 menuju Buku 55.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke proyek Six Sigma tanpa menguasai cara membaca peta kendali dasar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Akhir dan Pesan Utama Peta Kendali</h3></summary>
  <p><strong>Catatan:</strong> Mengunci inti filosofi Shewhart sebagai kebiasaan berpikir berbasis data dan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup Buku 54 dengan tiga prinsip kerja tahan uji untuk setiap insinyur mutu.</p>
  <h4>Poin bahasan</h4><p>Prinsip 1: selalu hormati urutan waktu; Prinsip 2: pisahkan suara proses (UCL/LCL) dari suara pelanggan (USL/LSL); Prinsip 3: bertindak pada sinyal, jangan mengutak-atik kebisingan acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pilar berpikir SPC.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulailah dengan satu parameter kritis nyata di area kerja Anda. 2. Pastikan alat ukurnya layak, pilih peta tepat, dan libatkan operator sejak hari pertama. 3. Gunakan peta untuk belajar dan memperbaiki sistem secara berkelanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh rencana 3 minggu: minggu 1 validasi MSA &amp; ambil 25 subgrup; minggu 2 hitung batas awal, bersihkan sinyal, dan latih operator OCAP; minggu 3 jalankan pemantauan waktu-nyata dan rekap estimasi sigma_within ke Buku 53. Latihan: rumuskan dalam satu kalimat mengapa peta kendali membantu menghindari reaksi panik di pabrik. (Kunci: karena peta kendali memisahkan sinyal penyebab khusus yang wajib ditindaklanjuti dari kebisingan acak alami yang tidak boleh diutak-atik). (Sumber: ISO 7870-2:2023, Control charts — Part 2: Shewhart control charts).</p>
  <h4>Batas Cakupan</h4><p>Menutup keseluruhan cakupan Buku 54 secara utuh dan siap produksi.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri buku sekaligus menyiapkan pembaca melanjutkan ke Buku 55.</p>
  <h4>Kesalahan umum</h4><p>Berhenti membaca teori tanpa pernah memplot satu pun grafik proses nyata.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>ISO 7870-2:2023. <em>Control charts — Part 2: Shewhart control charts</em> (edisi kedua, menggantikan ISO 7870-2:2013). Geneva: International Organization for Standardization. Tersedia di: https://cdn.standards.iteh.ai/samples/78859/6c83dddb94864b6596cb6bbe897b1cc9/ISO-7870-2-2023.pdf</li>
  <li>NIST/SEMATECH. <em>e-Handbook of Statistical Methods — Chapter 6: Process or Product Monitoring and Control</em>. National Institute of Standards and Technology (diperbarui 27 April 2022). Tersedia di: https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm</li>
  <li>ISO 22514-2:2017. <em>Statistical methods in process management — Capability and performance — Part 2: Process capability and performance of time-dependent process models</em>. Geneva: International Organization for Standardization. Tersedia di: https://cdn.standards.iteh.ai/samples/71617/8152123015e24ae0bf029028cbb8d796/ISO-22514-2-2017.pdf</li>
</ul>

<h1>Statistik untuk Mutu: Capability dan Distribusi</h1>

<h2>Daftar Bab Buku 53</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur<br>
<strong>Rumpun:</strong> Pengendalian Mutu dan Six Sigma<br>
<strong>Identitas Buku:</strong> No. 460 — <em>Blueprint Buku 53.md</em><br>
<strong>Bahasa:</strong> Bahasa Indonesia baku (istilah teknis asli dipertahankan bila diperlukan)</p>

<p><strong>Batas Cakupan:</strong> Statistik mutu: distribusi normal, skewness, dan outliers; ukuran pemusatan dan sebaran; estimasi simpangan baku jangka pendek vs jangka panjang; indeks kapabilitas dan kinerja proses (Cp, Cpk, Cpm, Pp, Ppk); histogram berspesifikasi; batas spesifikasi (USL/LSL) versus variasi alami proses; contoh perhitungan numerik berlangkah; ketidakpastian sampling dan interval kepercayaan; spesifikasi satu sisi dan asimetris; serta penanganan data tidak normal (transformasi Box–Cox/Johnson dan metode persentil ISO 22514-2:2017). TIDAK membahas distribusi lanjut dan probabilitas mendalam (milik bidang <em>01 MATEMATIKA — rumpun Statistika</em>), tidak membahas peta kendali SPC (milik <em>Buku 54</em>), tidak membahas pelaksanaan MSA/Gage R&amp;R (milik <em>Buku 29</em>), dan tidak membahas tata kelola proyek DMAIC atau 7 QC Tools (milik <em>Buku 55</em> dan <em>Buku 58</em>).</p>

<p><strong>Sumber Primer &amp; Otoritatif Utama:</strong> ISO 22514-2:2017 (<a href="https://cdn.standards.iteh.ai/samples/71617/8152123015e24ae0bf029028cbb8d796/ISO-22514-2-2017.pdf">ISO Sample PDF</a>); ISO 5479:1997 (<a href="https://cdn.standards.iteh.ai/samples/22506/873ec69ca1b84b4e82191f9721696a9c/ISO-5479-1997.pdf">ISO Sample PDF</a>); NIST/SEMATECH e-Handbook of Statistical Methods, Ch. 6 (<a href="https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm">NIST Ch. 6</a>, pembaruan 27 April 2022).</p>

<details>
<summary><h2>Bab 1: Peran Statistik dalam Pengendalian Mutu Industri</h2></summary>
<p><strong>Catatan:</strong> Menempatkan analisis distribusi dan kapabilitas proses dalam sistem mutu manufaktur serta menegaskan batasnya dari statistika teoretis, SPC, dan MSA.</p>
  <details>
  <summary><h3>A. Mengapa Data Tunggal Tidak Cukup untuk Menilai Mutu Proses</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lulus per-potong dari kemampuan konsisten proses memproduksi sesuai spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep variasi alami pada setiap hasil manufaktur.</p>
  <h4>Poin bahasan</h4><p>Tidak ada dua poros atau lubang hasil produksi yang berukuran identik mutlak; Satu sampel lulus inspeksi tidak menjamin lot produksi seluruhnya bebas cacat; Keputusan mutu berbasis sebaran data jauh lebih andal daripada nilai rata-rata saja; Pemahaman variasi mendasari perhitungan Cp, Cpk, Pp, dan Ppk.</p>
  <h4>Definisi &amp; notasi</h4><p>Variasi (sebaran) adalah perbedaan nilai antar-unit yang diproduksi pada kondisi yang tampak sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi awal: (1) kumpulkan sampel terukur n ≥ 25–30; (2) amati pusat dan rentang sebaran; (3) bandingkan terhadap batas spesifikasi pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua mesin bubut menghasilkan rata-rata diameter 20,00 mm, namun Mesin A berkisar 19,98–20,02 mm sedangkan Mesin B 19,85–20,15 mm. Jika toleransi 20,00 ± 0,05 mm, hanya Mesin A yang layak. Latihan: sebutkan mengapa nilai rata-rata saja berbahaya dipakai menilai kualitas mesin. (Kunci: menyembunyikan besarnya sebaran/variasi yang dapat melampaui batas toleransi). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori probabilitas aksiomatik mendalam (milik bidang 01 Matematika — rumpun Statistika).</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk seluruh analisis kuantitatif Bab 2–18.</p>
  <h4>Kesalahan umum</h4><p>Menilai mesin siap produksi seri hanya bermodal satu unit sampel pertama yang kebetulan tepat di target.</p>
  </details>
  <details>
  <summary><h3>B. Batas Cakupan Buku 53 terhadap Buku 54, Buku 29, dan Bidang 01</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar fokus tetap pada ukuran pemusatan, distribusi, histogram, dan kapabilitas proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pemilik bahasan untuk probabilitas lanjut, peta kendali SPC, dan analisis sistem pengukuran (MSA).</p>
  <h4>Poin bahasan</h4><p>Cakupan inti: distribusi normal, skewness, outlier, pemusatan/sebaran, Cp/Cpk/Pp/Ppk, histogram, USL/LSL vs batas proses, dan data tak normal pengantar; Rujukan keluar: probabilitas teoretis dan inferensi lanjut (01 Matematika — Statistika); Rujukan keluar: peta kendali X-bar/R, I-MR, p/np/c/u (milik Buku 54); Rujukan keluar: Gage R&amp;R dan kalibrasi sistem ukur (milik Buku 29 — MSA).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan prasyarat mutu industri: MSA (Buku 29) → stabilitas SPC (Buku 54) → kapabilitas (Buku 53).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek pra-analisis: (1) pastikan alat ukur layak (Buku 29); (2) pastikan data stabil tanpa sinyal khusus (Buku 54); (3) hitung indeks kapabilitas (Buku 53).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung Cpk dari timbangan yang belum diuji Gage R&amp;R mencampur variasi alat ukur dengan variasi proses asli. Latihan: ke buku mana pembahasan lengkap peta kendali X-bar/R dan aturan Nelson dirujuk? (Kunci: Buku 54). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Hanya mendefinisikan batas cakupan tingkat buku.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan posisi Buku 53 dalam rumpun Pengendalian Mutu dan Six Sigma.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan pembahasan penuh MSA dan peta kendali SPC ke dalam buku kapabilitas.</p>
  </details>
  <details>
  <summary><h3>C. Jenis Data Mutu: Variabel Kontinu vs Atribut Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode statistik dan kapabilitas yang sesuai jenis data pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan data kontinu (diameter, massa, suhu) dari data atribut (lulus/gagal, jumlah cacat).</p>
  <h4>Poin bahasan</h4><p>Data kontinu diukur pada skala nyata (mm, kg, MPa, detik) dan menjadi fokus ISO 22514-2:2017; Data atribut bersifat hitungan bulat (cacat per unit atau unit gagal); Data kontinu mengandung jauh lebih banyak informasi per sampel dibanding atribut; Konversi data kontinu menjadi sekadar 'OK/NG' membuang informasi arah pergeseran.</p>
  <h4>Definisi &amp; notasi</h4><p>Karakteristik mutu kontinu (variable data) vs diskrit (attribute data).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi: (1) periksa apakah besaran dapat dibagi desimal bermakna; (2) bila ya, gunakan histogram &amp; Cp/Cpk; (3) bila tidak, gunakan rasio cacat/DPMO (Buku 55).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketebalan pelapisan 52,4 µm adalah data kontinu, sedangkan jumlah goresan pada panel adalah data atribut. Latihan: ISO 22514-2:2017 berlaku khusus untuk jenis karakteristik mutu apa? (Kunci: karakteristik mutu kontinu). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Analisis atribut lanjut dibahas pada Buku 54 (peta p/np/c/u) dan Buku 55 (DPMO).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan teknik Bab 2 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung indeks Cp/Cpk langsung pada data biner Lulus/Gagal.</p>
  </details>
  <details>
  <summary><h3>D. Peran Standar ISO 22514-2:2017 dalam Evaluasi Kapabilitas</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan struktur model distribusi waktu-bergantung menurut edisi kedua ISO 22514-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pembaruan cakupan dan konsep dasar ISO 22514-2:2017.</p>
  <h4>Poin bahasan</h4><p>ISO 22514-2:2017 menggantikan edisi 2013 dan ISO 21747:2006; Mengakui bahwa proses nyata jarang benar-benar stasioner dan normal murni sepanjang waktu; Mengelompokkan hasil proses ke dalam 8 kemungkinan tipe distribusi berbasis waktu; Menekankan bahwa indeks hitung adalah estimasi titik sehingga interval kepercayaan disarankan.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi titik (point estimate) vs interval kepercayaan (confidence interval) indeks kapabilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pelaporan standar: (1) definisikan model distribusi; (2) nyatakan metode lokasi &amp; dispersi; (3) laporkan indeks beserta ukuran sampel N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melapor Cpk = 1,40 dari hanya n = 15 sangat tidak pasti; ISO 22514-2:2017 menyarankan menyertakan interval kepercayaan agar risiko sampel kecil terlihat. Latihan: edisi ISO 22514-2 tahun berapa yang menggantikan versi 2013? (Kunci: ISO 22514-2:2017). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus interval kepercayaan non-parametrik penuh berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menjadi payung standar internasional untuk Bab 9–17.</p>
  <h4>Kesalahan umum</h4><p>Mengutip Cp/Cpk dari sampel sangat kecil tanpa mencantumkan ukuran sampel n.</p>
  </details>
  <details>
  <summary><h3>E. Pengumpulan Data yang Bersih dan Representatif</h3></summary>
  <p><strong>Catatan:</strong> Menghindari bias pencatatan, pembulatan berlebih, atau pemilihan sampel yang mengaburkan kapabilitas asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rencana pengambilan sampel awal sebelum analisis distribusi dimulai.</p>
  <h4>Poin bahasan</h4><p>Catat data berurutan sesuai waktu produksi untuk mendeteksi tren atau pergeseran shift; Hindari pembulatan angka ukur terlalu kasar yang merusak resolusi histogram; Sertakan variasi nyata antar-operator, lot bahan, dan waktu operasi bila mengevaluasi Pp/Ppk; Dokumentasikan kondisi khusus (ganti pahat, mati listrik) di samping baris data.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengambilan sampel berurutan waktu (time-ordered sampling) vs acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: ambil resolusi alat ukur minimal 10 kali lebih halus daripada lebar toleransi gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencatat diameter baut dalam milimeter penuh '10 mm' pada toleransi ±0,1 mm menghilangkan seluruh bentuk sebaran; alat harus mencatat minimal hingga 0,01 mm. Latihan: mengapa urutan waktu pengambilan sampel penting disimpan meski nantinya diplot sebagai histogram? (Kunci: agar pergeseran atau tren antar-waktu dapat diperiksa terlebih dahulu). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain survei sampling kompleks berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data mentah bersih untuk Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan ulang data dari kecil ke besar di spreadsheet hingga informasi tren waktu hilang permanen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ukuran Pemusatan: Mean, Median, dan Modus</h2></summary>
<p><strong>Catatan:</strong> Memahami kapan rata-rata aritmetika akurat mewakili proses dan kapan median/trimmed mean lebih tahan terhadap pencilan.</p>
  <details>
  <summary><h3>A. Rata-Rata Aritmetika (Mean) dan Sifat Kesetimbangannya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pusat massa distribusi dan menilai kepekaannya terhadap nilai ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mean sampel x_bar dari kumpulan pengukuran manufaktur.</p>
  <h4>Poin bahasan</h4><p>Mean sampel x_bar adalah jumlah seluruh observasi dibagi banyaknya sampel n; Merupakan penaksir lokasi paling efisien untuk distribusi normal simetris; Sangat peka terhadap satu atau dua nilai pencilan (outlier) ekstrem; Bandingkan x_bar terhadap nilai target nominal T untuk mengukur bias proses.</p>
  <h4>Definisi &amp; notasi</h4><p>x_bar = (1/n) × sum(x_i) untuk i = 1..n; target nominal T; bias lokasi = x_bar - T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) jumlahkan seluruh n data; (2) bagi dengan n (n ≥ 1); (3) hitung selisih terhadap target T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lima hasil ukur panjang pin (mm): 10,01; 9,99; 10,02; 9,98; 10,00 → x_bar = 50,00/5 = 10,00 mm (bias 0,00 mm). Latihan: jika nilai kelima salah ketik menjadi 11,00 mm, hitung x_bar baru. (Kunci: 10,20 mm). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk data kuantitatif kontinu atau interval.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembilang pergeseran lokasi pada rumus Cpk dan Ppk Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai mean untuk menyimpulkan proses bergeser tanpa memeriksa adanya kesalahan ketik outlier.</p>
  </details>
  <details>
  <summary><h3>B. Median sebagai Ukuran Pemusatan Tahan Pencilan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan nilai tengah terurut ketika data miring (skewed) atau mengandung nilai ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan median dan menafsirkan selisihnya terhadap mean pada data waktu siklus.</p>
  <h4>Poin bahasan</h4><p>Median membagi data terurut menjadi 50% di bawah dan 50% di atas (kuantil X_50%); Tidak berubah drastis meskipun satu nilai ekstrem melonjak 10 kali lipat; Dalam ISO 22514-2:2017, X_50% dipakai sebagai acuan lokasi untuk beberapa distribusi tak normal; Pada distribusi simetris sempurna, mean sama dengan median.</p>
  <h4>Definisi &amp; notasi</h4><p>Median (M atau X_50%): nilai ke-(n+1)/2 jika n ganjil; rata-rata dua nilai tengah jika n genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) urutkan data kecil ke besar; (2) tentukan posisi tengah; (3) bandingkan |mean - median| untuk cek indikasi kemiringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: waktu siklus layanan (detik): 12, 13, 14, 15, 46 → mean = 20,0 s, sedangkan median = 14,0 s (jauh lebih menggambarkan kondisi normal). Latihan: hitung median dari data genap: 10, 12, 14, 20. (Kunci: 13). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2; NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas median terboboti.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran lokasi dengan kemiringan distribusi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan waktu siklus rata-rata 20 detik sebagai standar kerja padahal sebagian besar siklus hanya 14 detik.</p>
  </details>
  <details>
  <summary><h3>C. Modus dan Deteksi Distribusi Bimodal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali nilai yang paling sering muncul untuk menangkap indikasi dua populasi tercampur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kemungkinan campuran dua mesin/shift ketika muncul dua puncak modus.</p>
  <h4>Poin bahasan</h4><p>Modus adalah nilai atau kelas interval dengan frekuensi kemunculan tertinggi; Satu puncak (unimodal) adalah ciri proses tunggal yang sehat; Dua puncak (bimodal) sering menandakan dua mesin, dua operator, atau dua lot bahan tercampur; Gunakan bersama histogram untuk melihat pemisahan puncak secara visual.</p>
  <h4>Definisi &amp; notasi</h4><p>Modus tunggal (unimodal) vs modus ganda (bimodal/multimodal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur deteksi: (1) bentuk histogram dengan lebar kelas wajar; (2) hitung jumlah puncak jelas; (3) jika ≥ 2, stratifikasi data berdasarkan mesin/shift/lot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran tebal lembaran menunjukkan dua puncak di 1,95 mm dan 2,05 mm; stratifikasi membuktikan Shift A memakai setelan berbeda dari Shift B. Latihan: kondisi produksi apa yang paling sering memicu histogram bermodus dua (bimodal)? (Kunci: tercampurnya dua populasi berbeda seperti dua mesin, cetakan, operator, atau lot bahan). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Metode pemisahan campuran Gaussian statistik lanjut berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menyambung interpretasi pola histogram Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Cp/Cpk langsung dari data bimodal tanpa memisahkan kedua mesin.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Mean, Median, dan Modus pada Berbagai Bentuk Data</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan posisi relatif ketiganya sebagai indikator cepat arah kemiringan kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan arah kemiringan (skewness) dari urutan nilai mean, median, dan modus.</p>
  <h4>Poin bahasan</h4><p>Simetris (normal): mean ≈ median ≈ modus; Miring kanan (positif): modus kurang dari median kurang dari mean (ekor panjang ke kanan, misal waktu tunggu/kekasaran); Miring kiri (negatif): mean kurang dari median kurang dari modus (ekor panjang ke kiri, misal efisiensi/rendemen); Perbedaan besar menuntut pemeriksaan distribusi sebelum memakai rumus Cpk normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator arah skewness kualitatif dari urutan ketiga ukuran pemusatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat: (1) hitung mean, median, modus; (2) periksa urutan nilainya; (3) konfirmasi dengan grafik histogram dan uji normalitas Bab 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran kerataan (batas bawah 0,00 mm) mencatat modus 0,02 mm, median 0,03 mm, dan mean 0,045 mm → distribusi miring kanan (positif). Latihan: jika mean = 92%, median = 96%, dan modus = 98%, ke arah mana distribusi miring? (Kunci: miring kiri / skewness negatif). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Uji hipotesis resmi kemiringan dirujuk ke ISO 5479 (Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar identifikasi distribusi tak normal Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus Cpk simetris normal pada data kerataan yang jelas miring kanan.</p>
  </details>
  <details>
  <summary><h3>E. Trimmed Mean sebagai Jalan Tengah Pengendalian Data Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Mengenal pemangkasan persentase kecil ekor atas-bawah untuk menaksir pusat proses yang stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung trimmed mean 10% sederhana pada kumpulan data pengukuran kecil.</p>
  <h4>Poin bahasan</h4><p>Trimmed mean memangkas k% nilai terendah dan k% tertinggi sebelum menghitung rata-rata; Lebih tahan outlier dibanding mean murni namun memakai lebih banyak informasi dibanding median; Wajib mencantumkan alasan teknis bila data ekstrem diabaikan dalam laporan resmi; Tidak boleh dipakai untuk menyembunyikan cacat proses nyata dari pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Trimmed mean k% dengan jumlah data terbuang per ekor m = floor(n × k/100).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) urutkan data; (2) buang sementara m nilai terkecil dan m terbesar; (3) hitung rata-rata dari sisa n - 2m data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 10 data terurut [9,0; 9,9; 10,0; 10,0; 10,0; 10,1; 10,1; 10,1; 10,2; 12,0]. Dengan 10% trimmed (m=1 per sisi), rata-rata sisa 8 data = 80,4/8 = 10,05. Latihan: berapa mean biasa dari seluruh 10 data tersebut? (Kunci: 10,14). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Statistika robust lanjutan (M-estimator) berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penanganan pencilan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memangkas nilai ekstrem diam-diam untuk menaikkan nilai Cpk laporan tanpa memperbaiki akar cacat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ukuran Sebaran: Rentang, Varians, Simpangan Baku, dan IQR</h2></summary>
<p><strong>Catatan:</strong> Memahami perbedaan estimasi sebaran jangka pendek (within) dan jangka panjang (overall) sebagai penyebut Cp/Cpk dan Pp/Ppk.</p>
  <details>
  <summary><h3>A. Rentang (Range) dan Keterbatasannya</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan selisih maksimum–minimum sebagai ukuran variasi tercepat pada subgrup kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang R dan memahami kepekaannya terhadap ukuran sampel n.</p>
  <h4>Poin bahasan</h4><p>Range R = nilai maksimum dikurangi nilai minimum; Sangat cepat dihitung di lantai pabrik untuk subgrup kecil (n = 3–5); Hanya memakai dua titik ekstrem dan mengabaikan seluruh nilai di tengah; Nilai R cenderung membesar seiring bertambahnya jumlah sampel n.</p>
  <h4>Definisi &amp; notasi</h4><p>R = x_max - x_min; estimasi simpangan baku dalam subgrup sigma_within ≈ R_bar / d_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ambil data subgrup; (2) hitung R_i = max - min tiap subgrup; (3) rata-ratakan menjadi R_bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: subgrup n = 5 memiliki data 49,8; 50,1; 50,0; 50,3; 49,9 → R = 50,3 - 49,8 = 0,5. Dengan konstanta d_2 = 2,326 (untuk n=5), taksiran sigma ≈ 0,5 / 2,326 = 0,215. Latihan: hitung R untuk subgrup: 12,1; 12,4; 11,9; 12,2. (Kunci: 0,5). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2; NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tabel konstanta d_2 lengkap untuk peta kendali dibahas pada Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan estimasi sigma_within pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai R dari seluruh 100 data sekaligus untuk menaksir sigma tanpa membagi subgrup.</p>
  </details>
  <details>
  <summary><h3>B. Varians dan Simpangan Baku Sampel (s)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur penyebaran rata-rata kuadrat deviasi terhadap mean dengan satuan asli proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung varians s^2 dan simpangan baku sampel s menggunakan pembagi n - 1.</p>
  <h4>Poin bahasan</h4><p>Varians s^2 menjumlahkan kuadrat selisih tiap titik terhadap x_bar dibagi (n - 1); Simpangan baku s adalah akar kuadrat dari varians dan memiliki satuan fisik sama dengan data asli; Pembagi (n - 1) mengoreksi bias estimasi sampel (derajat bebas); Dipakai sebagai penyebut indeks kinerja jangka panjang Pp dan Ppk.</p>
  <h4>Definisi &amp; notasi</h4><p>s^2 = sum[(x_i - x_bar)^2] / (n - 1); s = sqrt(s^2) untuk n ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung x_bar; (2) hitung (x_i - x_bar)^2 tiap data; (3) jumlahkan; (4) bagi (n-1); (5) tarik akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data 10, 12, 14, 16 (n=4, x_bar=13): kuadrat deviasi = 9+1+1+9 = 20 → s^2 = 20/3 = 6,67 → s = 2,58. Latihan: hitung s untuk data 4, 6, 8 (n=3). (Kunci: 2,00). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penaksir varians populasi tak terhingga teoretis lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan Pp dan Ppk Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan n alih-alih (n-1) saat menghitung simpangan baku sampel kecil sehingga sigma terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Simpangan Baku Within-Subgroup vs Overall</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan paling fundamental yang memisahkan indeks Cp/Cpk dari Pp/Ppk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan variasi dalam-subgrup (short-term) dari variasi total keseluruhan (long-term).</p>
  <h4>Poin bahasan</h4><p>sigma_within: hanya menangkap variasi di dalam subgrup sempit (umumnya via R_bar/d_2 atau S_bar/c_4); sigma_overall (s): menangkap seluruh variasi termasuk pergeseran antar-waktu/shift/lot; Pada proses stabil sempurna, sigma_within ≈ sigma_overall sehingga Cpk ≈ Ppk; Jika Ppk jauh lebih rendah dari Cpk, artinya proses mengalami pergeseran antar-waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_within (jangka pendek / potensial) vs sigma_overall = s (jangka panjang / aktual).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis: (1) hitung kedua sigma; (2) bandingkan rasio Cpk/Ppk; (3) bila selisih besar, cari penyebab pergeseran antar-subgrup lewat peta kendali Buku 54.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah mesin mencatat sigma_within = 0,04 mm dan sigma_overall = 0,08 mm → Cpk dua kali lipat lebih tinggi dari Ppk; menandakan proses stabil sesaat namun bergeser antar-shift. Latihan: bila Cpk = 1,60 dan Ppk = 0,95, apakah proses stabil dalam jangka panjang? (Kunci: tidak, terjadi pergeseran atau tren antar-subgrup). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Detail metode pengumpulan subgrup rasional dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti perbandingan Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengutip hanya nilai Cpk tanpa memeriksa Ppk ketika terjadi pergeseran suhu atau keausan pahat.</p>
  </details>
  <details>
  <summary><h3>D. Kuartil dan Rentang Antarkuartil (IQR)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur lebar 50% data tengah secara tahan terhadap pencilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Q1, Q3, dan IQR untuk analisis boxplot dan deteksi awal outlier.</p>
  <h4>Poin bahasan</h4><p>Q1 (persentil ke-25) dan Q3 (persentil ke-75) membatasi setengah bagian tengah data; IQR = Q3 - Q1 kebal terhadap lonjakan ekstrem di ujung distribusi; Dipakai sebagai standar dasar pagar deteksi pencilan (Tukey fences: 1,5 × IQR); Menjadi alternatif sebaran informatif bagi data tak simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>IQR = Q3 - Q1; batas bawah pagar = Q1 - 1,5×IQR; batas atas pagar = Q3 + 1,5×IQR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) urutkan data; (2) tentukan Q1 dan Q3; (3) hitung IQR = Q3 - Q1; (4) evaluasi data di luar pagar Tukey.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data memiliki Q1 = 48, Q3 = 52 → IQR = 4. Batas outlier bawah = 48 - 6 = 42; atas = 52 + 6 = 58. Data bernilai 61 terindikasi outlier. Latihan: hitung batas atas pagar Tukey jika Q1 = 10 dan Q3 = 16. (Kunci: 25). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Varian perhitungan kuantil perangkat lunak berbeda tipis untuk sampel sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada deteksi pencilan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghapus data di luar pagar Tukey tanpa menyelidiki penyebab fisik di mesin.</p>
  </details>
  <details>
  <summary><h3>E. Koefisien Variasi (CV) untuk Membandingkan Dua Skala</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tingkat sebaran relatif antar-dua karakteristik yang berbeda rata-rata atau satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung CV (%) untuk mengevaluasi konsistensi relatif dua proses berbeda skala.</p>
  <h4>Poin bahasan</h4><p>CV = (s / x_bar) × 100% bersifat tak berdimensi; Berguna membandingkan ketelitian mesin pemotong baut 10 mm versus baut 100 mm; Hanya valid untuk skala rasio yang memiliki titik nol mutlak (bukan suhu Celsius); Jangan gunakan CV jika nilai rata-rata mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Coefficient of Variation CV = (s / |x_bar|) × 100% dengan x_bar != 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan data berskala rasio dengan x_bar jauh dari nol; (2) bagi s dengan x_bar; (3) kalikan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proses A (x_bar = 100, s = 2) → CV = 2%. Proses B (x_bar = 20, s = 1) → CV = 5%. Secara relatif Proses A lebih konsisten. Latihan: hitung CV untuk proses dengan x_bar = 50 g dan s = 1,5 g. (Kunci: 3,0%). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh dipakai pada data suhu °C atau data bernilai positif-negatif seimbang.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian ukuran sebaran menuju visualisasi histogram Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan simpangan baku mentah baut besar dan baut kecil untuk menyimpulkan mana lebih presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Histogram dan Analisis Pola Sebaran</h2></summary>
<p><strong>Catatan:</strong> Mengubah tabel angka mentah menjadi gambar distribusi yang langsung menyingkap pusat, lebar, celah, dan batas spesifikasi.</p>
  <details>
  <summary><h3>A. Aturan Penentuan Jumlah dan Lebar Kelas Histogram</h3></summary>
  <p><strong>Catatan:</strong> Menghindari histogram terlalu rata (kelas terlalu sedikit) atau bergerigi acak (kelas terlalu banyak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah kelas k dan lebar kelas h menggunakan aturan akar n atau Sturges.</p>
  <h4>Poin bahasan</h4><p>Aturan sederhana praktis: k ≈ sqrt(n) atau Sturges k = 1 + 3,322 × log10(n); Lebar kelas h = (x_max - x_min) / k (bulatkan ke angka bersih); Semua batang kelas wajib memiliki lebar sama agar luas mewakili frekuensi secara jujur; Gunakan minimal n ≥ 30–50 agar pola bentuk distribusi mulai terbaca stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kelas k; lebar kelas h = R / k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung R = x_max - x_min; (2) pilih k ≈ sqrt(n); (3) hitung h = R / k; (4) susun batas kelas non-tumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 100 data dengan R = 1,20 mm → k = sqrt(100) = 10 kelas → h = 1,20 / 10 = 0,12 mm. Latihan: hitung k (aturan akar) dan lebar kelas untuk n = 64 data dengan R = 4,0 mm. (Kunci: k = 8 kelas; h = 0,50 mm). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Aturan Freedman-Diaconis lanjutan berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat visual utama analisis Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai hanya 3 batang kelas untuk 200 data hingga bentuk miring atau dua puncak tak terlihat.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Pola Bentuk Histogram Klasik Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan pola lonceng, miring, datar, terpotong (truncated), dan dua puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan lima pola histogram klasik dengan kemungkinan kondisi nyata lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Bentuk lonceng (normal): variasi alami stabil satu populasi; Bentuk terpotong tajam (cliff-like/truncated): indikasi barang cacat telah disortir 100% sebelum diukur; Dua puncak (bimodal): campuran dua mesin, cetakan, operator, atau lot; Pola gigi sisir (comb): pembulatan data berlebih atau resolusi alat ukur kasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Lima pola diagnostik histogram: Bell, Skewed, Bimodal, Truncated, dan Comb.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca: (1) cek jumlah puncak; (2) cek simetri ekor; (3) cek apakah ujung terpotong tepat di garis USL/LSL; (4) periksa celah kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: histogram berhenti tajam persis di garis USL = 10,05 mm tanpa satu pun nilai di atasnya menandakan proses masih menghasilkan cacat tetapi disortir sebelum pencatatan. Latihan: pola histogram apa yang muncul saat alat ukur hanya membaca sampai 1 desimal padahal proses butuh 2 desimal? (Kunci: pola gigi sisir / comb). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Interpretasi deret waktu urutan data tetap membutuhkan run chart/SPC (Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menyambung deteksi modus Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Cp/Cpk pada histogram terpotong pasca-sortir yang memberi angka kapabilitas palsu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Menampilkan Garis USL, LSL, dan Target di Atas Histogram</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara visual apakah distribusi benar-benar nyaman berada di dalam pita spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kondisi keterpusatan dan lebar relatif sebaran terhadap USL/LSL secara grafis.</p>
  <h4>Poin bahasan</h4><p>Gambar garis vertikal USL, LSL, dan Target nominal T pada sumbu mendatar yang sama; Bila ekor histogram menyentuh/melewati USL atau LSL, berarti cacat sedang diproduksi; Bila seluruh lonceng sempit tetapi bergeser ke dekat USL, cukup geser rata-rata ke target; Bila lonceng lebih lebar dari (USL - LSL), geser rata-rata saja tak cukup — wajib pangkas variasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar toleransi = USL - LSL; lebar proses alami (±3s) = 6s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) plot histogram + garis USL/LSL; (2) cek apakah lebar 6s kurang dari (USL - LSL); (3) cek posisi x_bar terhadap titik tengah (USL+LSL)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh batang histogram jauh lebih sempit dari jarak LSL–USL namun menempel di sisi kiri LSL → solusi utama adalah kalibrasi ulang offset mesin, bukan ganti mesin. Latihan: apa tindakan prioritas jika lebar lonceng (6s) lebih lebar daripada (USL - LSL)? (Kunci: kurangi variasi proses / perbaiki akar sebaran, bukan sekadar menggeser rata-rata). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2; NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan numerik proporsi cacat dibahas pada Bab 5 dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan visual menuju Bab 9 (USL/LSL vs batas proses).</p>
  <h4>Kesalahan umum</h4><p>Memplot histogram tanpa garis batas spesifikasi sehingga manajemen tak bisa menilai kelayakan proses.</p>
  </details>
  <details>
  <summary><h3>D. Stratifikasi Histogram Berdasarkan Mesin, Shift, dan Lot</h3></summary>
  <p><strong>Catatan:</strong> Membongkar sumber variasi tersembunyi dengan memisahkan histogram menurut faktor kategori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan stratifikasi data gabungan untuk menemukan penyumbang utama variasi lebar.</p>
  <h4>Poin bahasan</h4><p>Satu histogram lebar sering merupakan gabungan beberapa histogram sempit yang bergeser; Pisahkan warna atau panel berdasarkan mesin A/B, shift pagi/malam, atau lot bahan; Stratifikasi cepat menemukan mesin mana yang perlu kalibrasi ulang; Catat variabel kategori sejak awal pencatatan data.</p>
  <h4>Definisi &amp; notasi</h4><p>Stratifikasi data adalah pemilahan himpunan data ke subkelompok homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi faktor dugaan (mesin/shift/lot); (2) plot histogram terpisah pada skala sumbu X sama; (3) bandingkan pusat dan lebarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gabungan 3 mesin memiliki lebar sebaran 0,40 mm, namun setelah distratifikasi tiap mesin hanya selebar 0,12 mm dengan rata-rata bergeser sedikit; cukup selaraskan setelan tengah ketiga mesin. Latihan: syarat sumbu apa yang wajib sama saat membandingkan dua histogram hasil stratifikasi? (Kunci: rentang skala dan lebar kelas sumbu X). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Uji ANOVA statistik formal dirujuk ke bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan temuan pola bimodal Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan histogram Mesin A dan B dengan skala sumbu X berbeda hingga terkesan sama lebar.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan Histogram dengan Kurva Normal Teoritis</h3></summary>
  <p><strong>Catatan:</strong> Menilai secara visual seberapa dekat distribusi aktual mengikuti asumsi lonceng Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pemeriksaan kecocokan visual (overlay kurva normal) sebelum memakai rumus kapabilitas standar.</p>
  <h4>Poin bahasan</h4><p>Tumpangkan garis kurva normal berbasis x_bar dan s di atas batang histogram; Amati apakah puncak batang terlalu tinggi/runcing atau ekor terlalu panjang/tebal; Perbedaan kecil wajar pada sampel kecil (n = 30), tetapi deviasi besar perlu uji formal; Gunakan bersama plot probabilitas normal (Q-Q / probability plot) Bab 7.</p>
  <h4>Definisi &amp; notasi</h4><p>Visual goodness-of-fit overlay kurva normal vs frekuensi empiris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) buat histogram; (2) tambahkan kurva normal (mu = x_bar, sigma = s); (3) tandai area penyimpangan mencolok di ekor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di sekitar rata-rata kurva tampak cocok namun ekor kanan jauh melampaui kurva normal → indikasi skewness positif atau outlier. Latihan: mengapa pemeriksaan ekor distribusi sangat penting dalam pengendalian mutu? (Kunci: bagian ekor justru tempat terjadinya produk cacat di luar USL/LSL). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2; ISO 5479:1997, Statistical interpretation of data — Tests for departure from the normal distribution).</p>
  <h4>Batas Cakupan</h4><p>Uji kecocokan chi-square dan Anderson-Darling dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke distribusi normal Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa simetri di puncak tengah histogram sambil mengabaikan ekor panjang yang melampaui spesifikasi.</p>
  </details>
  <details>
  <summary><h3>F. Penggunaan Boxplot Sejajar untuk Perbandingan Multi-Batch</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan lima angka ringkasan sekaligus untuk membandingkan puluhan batch secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca median, IQR, panjang kumis, dan titik pencilan pada boxplot sejajar.</p>
  <h4>Poin bahasan</h4><p>Boxplot jauh lebih hemat ruang daripada menumpuk 10 histogram terpisah; Menampilkan Q1, median, Q3, batas kumis, dan titik outlier sekaligus; Memudahkan deteksi pergeseran antar-shift atau antar-minggu secara visual; Tidak cocok mendeteksi pola dua puncak (bimodal) — tetap kombinasikan dengan histogram.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan lima angka: Min, Q1, Median, Q3, Max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) buat boxplot per batch pada satu sumbu Y; (2) bandingkan tinggi kotak (variasi) dan garis tengah (lokasi); (3) cek titik outlier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: boxplot 6 batch berturut-turut menunjukkan ukuran kotak stabil namun posisi median terus naik perlahan → sinyal keausan pahat. Latihan: pola distribusi apa yang tidak dapat terlihat jelas hanya dari satu gambar boxplot? (Kunci: pola dua puncak / bimodal). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan peta kendali SPC formal (Buku 54).</p>
  <h4>Keterkaitan</h4><p>Melengkapi stratifikasi histogram pada Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan boxplot tunggal untuk menyimpulkan data pasti berdistribusi normal unimodal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Distribusi Normal dan Aturan Empiris 68–95–99,7</h2></summary>
<p><strong>Catatan:</strong> Memahami sifat dasar kurva Gaussian, skor Z baku, dan cara menghitung perkiraan persentase produk di luar batas spesifikasi.</p>
  <details>
  <summary><h3>A. Karakteristik Kurva Normal (Gaussian) dalam Mutu</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan dua parameter penentu kurva normal: mean (mu) dan simpangan baku (sigma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sifat simetri, bentuk lonceng, dan arti luas di bawah kurva normal.</p>
  <h4>Poin bahasan</h4><p>Total luas di bawah kurva normal selalu tepat sama dengan 1 (100%); Kurva simetris penuh terhadap mean mu (mean = median = modus); Parameter mu menggeser posisi mendatar; sigma mengatur lebar/kerataan kurva; Banyak dimensi pemesinan terkendali mendekati distribusi normal karena penjumlahan galat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>f(x) ditentukan sepenuhnya oleh parameter lokasi mu dan skala sigma.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemodelan: (1) pastikan data stabil &amp; unimodal; (2) taksir mu ≈ x_bar dan sigma ≈ s; (3) uji normalitas sebelum menghitung probabilitas cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua mesin memiliki mu sama (50 mm), tetapi Mesin A (sigma = 0,1 mm) menghasilkan lonceng tinggi sempit sedangkan Mesin B (sigma = 0,3 mm) menghasilkan kurva landai lebar. Latihan: jika mean mu dinaikkan tanpa mengubah sigma, bagaimana perubahan bentuk kurva normal? (Kunci: bentuk tetap sama, seluruh kurva hanya bergeser ke kanan). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Penurunan integral analitik fungsi densitas Gaussian berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan skor Z subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap proses industri otomatis normal tanpa menguji bentuk distribusinya.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Empiris 68–95–99,7 dan Batas ±3 Sigma</h3></summary>
  <p><strong>Catatan:</strong> Menghafal proporsi area utama kurva normal untuk estimasi cepat risiko cacat di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkiraan persentase produk yang berada di dalam dan di luar batas ±1s, ±2s, dan ±3s.</p>
  <h4>Poin bahasan</h4><p>mu ± 1 sigma mencakup ~68,27% populasi; mu ± 2 sigma mencakup ~95,45% populasi; mu ± 3 sigma mencakup ~99,73% populasi (0,27% atau ~2.700 PPM di luar batas); Angka 0,135% di tiap ekor pada ±3 sigma menjadi dasar kuantil X_0,135% dan X_99,865% di ISO 22514-2:2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang ±3 sigma = 6 sigma (lebar proses alami 99,73%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi cepat: (1) hitung jarak USL/LSL ke mean dalam satuan sigma; (2) cocokkan terhadap pita 68,27% / 95,45% / 99,73%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proses normal memiliki mu = 100 mm, sigma = 2 mm, LSL = 94 mm, USL = 106 mm. Jarak ke kedua batas tepat 3 sigma → ~99,73% produk lulus (~2.700 PPM cacat). Latihan: perkirakan persentase produk di luar batas jika toleransi tepat ±2 sigma. (Kunci: sekitar 4,55%). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2; NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Berlaku akurat hanya untuk distribusi normal simetris.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan angka 6 pada pembilang rumus Cp = (USL - LSL) / 6s di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan batas ±3 sigma (2.700 PPM) dengan target Six Sigma 3,4 DPMO.</p>
  </details>
  <details>
  <summary><h3>C. Standardisasi Skor Z dan Pembacaan Tabel Normal Baku</h3></summary>
  <p><strong>Catatan:</strong> Mengubah batas spesifikasi nyata menjadi angka Z tak berdimensi untuk menghitung peluang cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung skor Z_U dan Z_L serta menafsirkan proporsi cacat di atas USL atau di bawah LSL.</p>
  <h4>Poin bahasan</h4><p>Skor Z menyatakan berapa simpangan baku jarak suatu nilai x dari rata-rata proses mu; Z_U = (USL - mu) / sigma dan Z_L = (mu - LSL) / sigma; Pada distribusi normal, Z_U dan Z_L langsung berhubungan dengan Cpk (Cpk = min(Z_U, Z_L) / 3); Semakin besar skor Z, semakin kecil peluang produk keluar spesifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Z = (x - mu) / sigma (satuan tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung peluang cacat: (1) hitung Z_U dan Z_L; (2) baca area ekor p_U dan p_L pada tabel normal baku; (3) jumlahkan p_total = p_U + p_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mu = 20,04 mm, sigma = 0,02 mm, USL = 20,10 mm → Z_U = (20,10 - 20,04) / 0,02 = 3,00 (ekor atas ~0,135% atau 1.350 PPM). Latihan: hitung Z_L jika LSL = 19,98 mm. (Kunci: Z_L = 3,00). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control; ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian fungsi distribusi kumulatif Phi(z) berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung indeks kapabilitas ke estimasi PPM Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda negatif saat menghitung Z_L ketika rata-rata berada di bawah LSL.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Estimasi Fraksi Cacat (p_t) dan PPM</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan probabilitas ekor kurva normal ke dalam bahasa bisnis Parts Per Million (PPM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi fraksi cacat desimal p_t menjadi angka PPM dan memperkirakan jumlah cacat per lot.</p>
  <h4>Poin bahasan</h4><p>p_t = p_L + p_U (fraksi cacat total di bawah LSL dan di atas USL); PPM = p_t × 1.000.000; ISO 22514-2:2017 memakai notasi p_L, p_U, dan p_t untuk fraksi tak sesuai; Berguna memprediksi beban inspeksi dan biaya scrap pada volume produksi besar.</p>
  <h4>Definisi &amp; notasi</h4><p>PPM = (p_L + p_U) × 10^6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cari p_L dan p_U dari Z_L dan Z_U; (2) jumlahkan; (3) kalikan 10^6 untuk PPM dan kalikan N lot untuk estimasi unit gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila p_L = 0,0002 dan p_U = 0,0013 → p_t = 0,0015 → 1.500 PPM. Pada produksi 20.000 unit, diperkirakan 0,0015 × 20.000 = 30 unit cacat. Latihan: berapa PPM bila p_t = 0,000063? (Kunci: 63 PPM). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Konversi lengkap sigma level dengan pergeseran 1,5 sigma dibahas di Buku 55 (DMAIC). Fokus subbab ini terbatas pada probabilitas dasar ekor normal baku (Z); konversi operasional langsung dari Ppu/Ppl ke ppm dan DPMO dibahas pada Bab 11.D.</p>
  <h4>Keterkaitan</h4><p>Menyambung estimasi risiko biaya cacat pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan salah satu sisi ekor saat spesifikasi dua arah (hanya menghitung p_U).</p>
  </details>
  <details>
  <summary><h3>E. Contoh Nyata Verifikasi Batas Spesifikasi dengan Skor Z</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan mean, simpangan baku, dan skor Z dalam satu kasus komponen mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penurunan PPM ketika rata-rata proses digeser tepat ke tengah toleransi.</p>
  <h4>Poin bahasan</h4><p>Proses yang tidak terpusat memiliki satu ekor jauh lebih berat daripada ekor lain; Menggeser mu ke tengah toleransi sering memangkas cacat lebih dari 50% tanpa biaya perangkat keras; Hitung ulang Z_U dan Z_L setelah simulasi pemusatan rata-rata; Gunakan sebagai bahan presentasi penghematan cepat tim produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik tengah toleransi M_spec = (USL + LSL) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung Z_U, Z_L awal; (2) bandingkan terhadap kondisi terpusat mu = M_spec; (3) hitung pengurangan PPM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesifikasi 50,00 ± 0,30 mm, sigma = 0,10 mm. Bila mu = 50,10 mm → Z_U = 2,0 (~2,28% cacat) dan Z_L = 4,0 (~0,003%) → total ~2,28%. Bila mu digeser ke 50,00 mm → Z_U = Z_L = 3,0 → total ~0,27% (turun hampir 88%). Latihan: hitung Z_U dan Z_L baru bila sigma diperkecil ke 0,075 mm pada mu = 50,00 mm. (Kunci: keduanya 4,0). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku apabila data normal dan stabil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 menuju data miring dan pencilan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pengurangan cacat tanpa mengecek apakah rata-rata mesin benar-benar bisa digeser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kemiringan (Skewness), Kurtosis, dan Distribusi Tak Normal</h2></summary>
<p><strong>Catatan:</strong> Mengenali karakter distribusi yang menyimpang dari normalitas agar tidak salah memakai rumus kapabilitas standar.</p>
  <details>
  <summary><h3>A. Mengukur Kemiringan Distribusi (Skewness)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan distribusi simetris dari distribusi miring kiri/kanan menggunakan koefisien skewness.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan tanda dan besar nilai skewness pada data mutu industri.</p>
  <h4>Poin bahasan</h4><p>Skewness ≈ 0 menunjukkan distribusi relatif simetris; Skewness positif (lebih dari 0) menandakan ekor panjang di kanan (umum pada waktu tunggu, kekasaran, eksentrisitas); Skewness negatif (kurang dari 0) menandakan ekor panjang di kiri (umum pada kekuatan tarik terpotong batas atas/rendemen); Nilai |skewness| lebih dari 0,5–1,0 memberi sinyal kuat deviasi dari normalitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien kemiringan g_1 = [n / ((n-1)(n-2))] × sum[((x_i - x_bar)/s)^3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung skewness melalui perangkat lunak; (2) periksa arah ekor di histogram; (3) jika |g_1| lebih dari 0,5, lakukan uji normalitas formal Bab 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data kekasaran permukaan Ra menghasilkan g_1 = +1,45 (miring kanan kuat karena tak mungkin bernilai negatif). Latihan: apa makna fisis jika data rendemen kimia mencatat g_1 = -1,20? (Kunci: sebagian besar batch tinggi mendekati 100%, dengan segelintir batch gagal bernilai rendah menarik ekor ke kiri). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control; ISO 5479:1997, Statistical interpretation of data — Tests for departure from the normal distribution).</p>
  <h4>Batas Cakupan</h4><p>Distribusi eksponensial/Weibull/lognormal teoretis penuh berada di bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menyambung perbandingan mean–median–modus Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua data teknis yang memiliki batas fisik nol pasti berdistribusi simetris normal.</p>
  </details>
  <details>
  <summary><h3>B. Kurtosis: Ketebalan Ekor dan Keruncingan Puncak</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa distribusi ber-ekor tebal (leptokurtic) memproduksi lebih banyak cacat ekstrem dibanding normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan excess kurtosis untuk mendeteksi risiko pencilan tinggi.</p>
  <h4>Poin bahasan</h4><p>Distribusi normal memiliki excess kurtosis = 0 (kurtosis penuh = 3); Excess kurtosis positif (lebih dari 0, leptokurtic): puncak runcing dan ekor lebih tebal (banyak kejadian ekstrem); Excess kurtosis negatif (kurang dari 0, platykurtic): puncak datar dan ekor pendek (sering akibat campuran proses/batas keras); Ekor tebal meremehkan jumlah cacat sebenarnya bila memakai tabel normal standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Excess kurtosis k_ex = kurtosis - 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cek nilai excess kurtosis; (2) tinjau histogram terutama di daerah ekor; (3) periksa kemungkinan outlier atau campuran beberapa sumber variasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data getaran mesin mencatat k_ex = +3,2 akibat beberapa lonjakan benturan mendadak meski rata-rata rendah. Latihan: kondisi apa yang umumnya membuat excess kurtosis bernilai negatif datar (platykurtic)? (Kunci: distribusi seragam, campuran beberapa rata-rata, atau pemotongan batas). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas momen statistik orde tinggi di luar kurtosis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis bentuk data sebelum uji formal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai kurtosis positif tinggi karena mengira rata-rata sudah aman.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Banyak Data Mutu Nyata Tidak Normal</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan contoh fisik umum data tak normal di pabrik (kebulatan, waktu tunggu, konsentrasi, umur pakai).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi empat penyebab fisik alami ketidaknormalan data mutu.</p>
  <h4>Poin bahasan</h4><p>Batas alami satu sisi di nol (contoh: kebulatan, kerataan, jarak celah, konsentrasi pengotor); Waktu proses atau waktu perbaikan (sering mendekati distribusi lognormal); Umur lelah atau keausan komponen (sering mendekati distribusi Weibull); Kondisi proses yang belum stabil (ada tren keausan pahat atau beda shift).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidaknormalan alami (inherent non-normality) vs ketidaknormalan buatan (akibat proses tak stabil/campuran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur saring: (1) cek apakah ada penyebab fisik batas nol; (2) bila tidak ada, periksa kestabilan waktu (SPC) dan stratifikasi dulu sebelum transformasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebulatan lubang selalu ≥ 0 mm sehingga wajar miring kanan; sedangkan diameter poros yang bimodal biasanya karena dua mesin tercampur. Latihan: distribusi apa yang sering menggambarkan data waktu penyelesaian layanan atau perbaikan? (Kunci: lognormal / miring kanan). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2; NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan Weibull keandalan penuh berada pada rumpun Rekayasa Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pijakan untuk Bab 14 (kapabilitas data tak normal).</p>
  <h4>Kesalahan umum</h4><p>Langsung menerapkan transformasi logaritma pada data bimodal yang sebenarnya hanya butuh dipisah per mesin.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Memaksakan Rumus Normal pada Data Miring</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan seberapa jauh salah estimasi PPM bila Cpk normal dihitung pada data miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bias perkiraan ekor pada distribusi miring kanan terhadap batas USL.</p>
  <h4>Poin bahasan</h4><p>Rumus normal menganggap ekor kiri dan kanan sama panjang; Pada data miring kanan, ekor atas jauh lebih panjang sehingga peluang melewati USL sebenarnya lebih besar daripada perkiraan Z normal; Sebaliknya, batas bawah LSL palsu bisa terlihat terlalu dekat atau bahkan bernilai negatif; ISO 22514-2:2017 memakai kuantil aktual (X_0,135%, X_50%, X_99,865%) untuk mengatasi hal ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantil distribusi: X_0,135%, X_50%, dan X_99,865% pada ISO 22514-2:2017.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) identifikasi arah miring; (2) periksa batas spesifikasi di sisi ekor panjang; (3) hindari pelaporan Cpk normal mentah pada data sangat miring.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data waktu respons miring kanan menunjukkan estimasi cacat normal 0,1% padahal hitungan aktual melampaui USL mencapai 2,4%. Latihan: pada data miring kanan, rumus normal cenderung menaksir cacat di atas USL terlalu tinggi atau terlalu rendah? (Kunci: terlalu rendah / meremehkan risiko cacat ekor kanan). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Rincian metode kuantil dibahas lebih lanjut pada Bab 14. Subbab ini membatasi diri pada gejala visual kemencengan; konsekuensi bias ppm, uji formal, serta jalur transformasi/persentil non-normal dibahas penuh pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan skewness langsung dengan risiko bisnis.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan estimasi cacat normal dari data kerataan dengan batas bawah negatif yang tak masuk akal.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Penyebab Tak Normal Sebelum Transformasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah transformasi matematis prematur bila masalah sebenarnya hanyalah proses kotor atau tercampur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan tiga pemeriksaan wajib sebelum memutuskan data harus ditransformasi atau memakai model non-normal.</p>
  <h4>Poin bahasan</h4><p>Cek 1: apakah ada kesalahan ketik, satuan campur, atau outlier khusus yang jelas?; Cek 2: apakah data stabil secara waktu (tidak ada tren keausan)?; Cek 3: apakah data berasal dari satu populasi homogen (sudah distratifikasi)?; Jika ketiga sudah bersih dan tetap tak normal, baru pilih distribusi cocok/transformasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki diagnosis: Bersihkan → Stabilkan → Stratifikasi → Pilih Distribusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti urutan empat langkah tanpa melompat langsung ke tombol transformasi perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim hampir melakukan Box-Cox pada data berat botol yang tampak miring, namun stratifikasi mengungkap satu nosel pengisi macet setengah jam; setelah diperbaiki, data normal alami. Latihan: sebutkan 3 langkah pemeriksaan sebelum memutuskan melakukan transformasi data. (Kunci: periksa outlier/ketik, stabilitas waktu, dan homogenitas populasi/stratifikasi). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Detail teknik transformasi dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 menuju uji normalitas formal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua data gagal uji normalitas wajib langsung di-Box-Cox tanpa melihat grafik run chart.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengujian Normalitas Data (Visual dan Statistik)</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan plot probabilitas normal (Q-Q) serta uji formal Anderson-Darling dan Shapiro-Wilk berdasarkan ISO 5479.</p>
  <details>
  <summary><h3>A. Normal Probability Plot (Q-Q Plot) dan Cara Membacanya</h3></summary>
  <p><strong>Catatan:</strong> Menilai kecocokan distribusi normal secara visual melalui kelurusan titik terhadap garis diagonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan pola lurus, melengkung S, dan melengkung C pada Normal Probability Plot.</p>
  <h4>Poin bahasan</h4><p>Jika data normal, titik-titik data menempel rapi di sepanjang garis lurus referensi; Lengkungan bentuk busur (U/C) menandakan kemiringan (skewness) kuat; Lengkungan bentuk S menandakan ekor terlalu tebal atau tipis (kurtosis); Titik tunggal yang melenceng jauh di ujung menandakan potensi outlier.</p>
  <h4>Definisi &amp; notasi</h4><p>Normal Probability Plot memplot kuantil sampel terhadap kuantil distribusi normal baku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca: (1) amati keselarasan titik tengah; (2) perhatikan deviasi tajam di kedua ujung ekor; (3) konfirmasi dengan p-value uji formal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh 50 titik diameter poros berada lurus dalam pita kepercayaan 95% plot normal sehingga asumsi normalitas aman dipakai. Latihan: pola lengkung seperti huruf apa pada Q-Q plot yang sering menandakan kemiringan (skewness)? (Kunci: pola busur / C atau J). (Sumber: ISO 5479:1997, Statistical interpretation of data — Tests for departure from the normal distribution; NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Penurunan nilai posisi plotting Weibull/Blom berada di bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi overlay histogram Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menolak normalitas hanya karena 1 titik dari 100 agak bergeser tanpa memeriksa penyebab titik tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Uji Anderson-Darling (AD) untuk Kepekaan Ekor</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan uji formal favorit perangkat lunak mutu karena bobot ekstra pada bagian ekor distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan statistik AD dan p-value terhadap tingkat signifikansi alpha = 0,05.</p>
  <h4>Poin bahasan</h4><p>Uji Anderson-Darling memberi bobot lebih besar di area ekor dibanding uji Kolmogorov-Smirnov; Sangat cocok untuk analisis kapabilitas karena cacat berada di ekor distribusi; Hipotesis nol H0: data berasal dari distribusi normal; Jika p-value ≥ 0,05 → gagal menolak H0 (data cukup konsisten normal); jika p-value kurang dari 0,05 → indikasi tak normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Statistik Anderson-Darling (AD) dan nilai peluang p-value (ambang umum alpha = 0,05).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) jalankan uji AD bersama Q-Q plot; (2) cek p-value; (3) bila p kurang dari 0,05, periksa besar deviasi praktis pada ekor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji AD memberi statistik 0,32 dengan p-value = 0,52 (≥ 0,05) → aman memakai indeks kapabilitas normal. Latihan: bila uji Anderson-Darling memberi p-value = 0,012 (kurang dari 0,05), apa kesimpulan statistiknya? (Kunci: menolak H0 / data signifikan menyimpang dari distribusi normal). (Sumber: ISO 5479:1997, Statistical interpretation of data — Tests for departure from the normal distribution; NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tabel nilai kritis AD eksak dirujuk ke pustaka statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang resmi sebelum memakai rumus normal Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membaca p-value kurang dari 0,05 sebagai 'data pasti normal' (terbalik dengan definisi hipotesis nol).</p>
  </details>
  <details>
  <summary><h3>C. Uji Shapiro-Wilk untuk Ukuran Sampel Kecil-Menengah</h3></summary>
  <p><strong>Catatan:</strong> Memilih uji normalitas berdaya statistik tinggi terutama saat n ≤ 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kegunaan Shapiro-Wilk terhadap Anderson-Darling.</p>
  <h4>Poin bahasan</h4><p>Uji Shapiro-Wilk (W) sangat kuat mendeteksi penyimpangan pada sampel kecil hingga sedang; Jika W mendekati 1,0 dan p-value ≥ 0,05, data selaras dengan distribusi normal; Tersedia di hampir seluruh perangkat lunak statistik modern (R, Python SciPy, Minitab); Tetap harus didampingi pemeriksaan grafik histogram/Q-Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Statistik Shapiro-Wilk W (0 kurang dari W ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan data bebas duplikat pembulatan kasar; (2) jalankan uji W; (3) evaluasi p-value terhadap alpha = 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 30 data ketebalan pelat memberi W = 0,972 dan p-value = 0,59 → tidak ada bukti deviasi dari normalitas. Latihan: kisaran nilai W mendekati angka berapa yang menunjukkan kesesuaian baik dengan distribusi normal? (Kunci: mendekati 1,0). (Sumber: ISO 5479:1997, Statistical interpretation of data — Tests for departure from the normal distribution).</p>
  <h4>Batas Cakupan</h4><p>Penurunan bobot kovarians statistik tatanan berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alternatif uji formal selain Anderson-Darling.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan uji normalitas tanpa menyadari bahwa pada sampel n sangat besar (lebih dari 1.000), penyimpangan kecil tak berarti pun bisa memicu p kurang dari 0,05.</p>
  </details>
  <details>
  <summary><h3>D. Jebakan Ukuran Sampel: Terlalu Kecil vs Terlalu Besar</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa p-value saja tak pernah boleh menggantikan penilaian rekayasa dan grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bias daya uji normalitas pada sampel n = 10 dan sampel n = 2.000.</p>
  <h4>Poin bahasan</h4><p>Pada sampel sangat kecil (n kurang dari 15–20), uji sering gagal mendeteksi data yang sebenarnya sangat miring (p tetap besar); Pada sampel sangat besar (n lebih dari 1.000), penyimpangan mikro tak signifikan secara praktis bisa menghasilkan p kurang dari 0,05; Selalu gabungkan penilaian visual Q-Q plot, besar skewness, dan dampaknya terhadap estimasi ekor; Gunakan sampel ideal n = 50–100 untuk pengujian normalitas rutin yang seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Signifikansi statistik (p-value) vs signifikansi praktis rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa ukuran n; (2) jika n sangat besar dan p kurang dari 0,05, cek apakah Q-Q plot sebenarnya nyaris lurus; (3) putuskan secara proporsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2.500 pembacaan diameter otomatis memberi p = 0,01 akibat pembulatan sensor 0,001 mm, namun Q-Q plot hampir lurus sempurna dan selisih PPM kurang dari 5 → masih layak memakai model normal. Latihan: mengapa uji normalitas pada n = 8 tidak cukup untuk menjamin data benar-benar normal? (Kunci: daya deteksi uji sangat lemah pada sampel kecil). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kurva power uji formal berada di bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah pilih model distribusi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menolak model normal pada n = 3.000 hanya karena p = 0,03 tanpa pernah membuka Q-Q plot.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Baku Pemeriksaan Normalitas ISO 5479</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan visualisasi dan uji formal ke satu protokol singkat yang siap dijalankan tim QA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan empat langkah verifikasi normalitas sebelum analisis kapabilitas.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: cek kebersihan data, outlier, dan stabilitas urutan waktu; Langkah 2: plot histogram dan Normal Probability Plot (Q-Q); Langkah 3: jalankan uji Anderson-Darling atau Shapiro-Wilk; Langkah 4: dokumentasikan keputusan (Normal / Non-Normal / Transformasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol keputusan normalitas terdokumentasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila grafik dan uji formal sepakat normal → lanjut Bab 10; bila sepakat tak normal → lanjut Bab 14.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan kapabilitas pabrik selalu menempelkan gambar Q-Q plot kecil dan angka p-value AD di samping kotak Cpk. Latihan: apa yang harus dicantumkan di laporan kapabilitas agar pembaca yakin asumsi normalitas telah diperiksa? (Kunci: Q-Q plot / histogram dan hasil uji normalitas seperti AD/Shapiro-Wilk). (Sumber: ISO 5479:1997, Statistical interpretation of data — Tests for departure from the normal distribution; ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Pengujian multivariat normalitas berada di bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 menuju penanganan outlier Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan angka Cpk sendirian di laporan pelanggan tanpa bukti verifikasi distribusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pencilan (Outliers): Deteksi, Penyebab, dan Keputusan Teknis</h2></summary>
<p><strong>Catatan:</strong> Membedakan kesalahan pencatatan dari anomali proses nyata agar tidak menghapus bukti kegagalan secara keliru.</p>
  <details>
  <summary><h3>A. Aturan Pagar Tukey (1,5 × IQR) dan Skor Z Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi nilai mencurigakan secara objektif tanpa mengandalkan tebakan mata semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan dua aturan penyaringan outlier sederhana pada data pengukuran kontinu.</p>
  <h4>Poin bahasan</h4><p>Aturan Tukey (tahan miring): nilai di luar [Q1 - 1,5×IQR ; Q3 + 1,5×IQR] adalah kandidat outlier; Aturan Z-score (data normal): nilai dengan |Z| lebih dari 3,0 sangat jarang terjadi secara alami; Kedua aturan hanya memberi tanda peringatan (flag), bukan izin otomatis menghapus data; Tandai baris data yang terindikasi agar mudah diperiksa ke log mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pagar dalam (inner fence 1,5×IQR) dan pagar luar (outer fence 3,0×IQR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung Q1, Q3, IQR; (2) tandai data di luar pagar dalam; (3) periksa log fisik pada nomor sampel tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data memiliki Q1 = 20,00, Q3 = 20,20 → IQR = 0,20 → batas pagar 19,70 hingga 20,50. Nilai 20,62 ditandai kandidat outlier. Latihan: hitung batas bawah pagar luar (3,0×IQR) untuk data tersebut. (Kunci: 19,40). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Uji formal Grubbs dan Dixon berada pada bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menggunakan IQR dari Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan rumus pembersihan otomatis yang langsung menghapus semua titik di luar 1,5×IQR.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Galat Ukur/Ketik dari Cacat Proses Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah outlier boleh diperbaiki, dihapus, atau justru wajib dipertahankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tiga kategori penyebab umum nilai ekstrem dalam catatan mutu.</p>
  <h4>Poin bahasan</h4><p>Kategori 1 (Galat ketik/input): misal koma desimal bergeser (10,2 menjadi 102) → boleh diperbaiki jika log asli terbukti; Kategori 2 (Galat alat ukur): listrik mati atau benda uji terjatuh saat ditimbang → boleh diulang dengan catatan; Kategori 3 (Anomali proses nyata): pahat gompal, listrik padam, lonjakan suhu → WAJIB dipertahankan atau dicatat dalam NCR; Jangan pernah membuang Kategori 3 hanya untuk memperindah angka Cpk.</p>
  <h4>Definisi &amp; notasi</h4><p>Valid assignable cause (penyebab khusus terbuktikan secara fisik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: periksa bukti fisik → bila murni galat input terkonfirmasi, koreksi; bila tidak diketahui, pertahankan dan laporkan keduanya (dengan &amp; tanpa outlier).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai 105 mm di antara data ~10,5 mm jelas salah desimal saat diketik manual dan cocok dengan foto kaliper 10,5 mm → diperbaiki dengan jejak revisi. Latihan: jika satu produk cacat nyata terukur jauh di luar batas tanpa ada kesalahan alat ukur, apakah boleh dihapus agar Cpk naik? (Kunci: tidak boleh, wajib dipertahankan dan diselidiki penyebabnya). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Etika integritas data selaras dengan prinsip ALCOA+ (Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas data ke laporan jujur Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus 2 data terburuk tanpa bukti kesalahan pencatatan sehingga laporan menipu manajemen.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Satu Outlier terhadap Mean, s, dan Indeks Cpk</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif betapa besar satu angka liar menghancurkan nilai Cpk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan simpangan baku dan Cpk sebelum serta sesudah kehadiran satu outlier.</p>
  <h4>Poin bahasan</h4><p>Karena deviasi dikuadratkan dalam rumus varians, satu outlier menaikkan s secara drastis; Mean ikut tertarik ke arah outlier sehingga pusat tampak bergeser; Nilai Cp dan Cpk anjlok tajam meski 99% produk lain sebenarnya presisi; Melaporkan analisis sensitivitas (dengan &amp; tanpa outlier) membantu keputusan rekayasa objektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis sensitivitas dua skenario (full dataset vs cleaned dataset).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung x_bar, s, dan Cpk penuh; (2) hitung ulang tanpa kandidat outlier hanya sebagai pembanding; (3) cantumkan keduanya disertai penjelasan akar masalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada toleransi 10,00 ± 0,50 mm, 29 data normal memiliki s = 0,08 mm (Cp ≈ 2,08). Masuknya 1 data rusak bernilai 10,90 mm mendongkrak s menjadi 0,18 mm (Cp anjlok ke 0,93). Latihan: mengapa kuadrat selisih pada rumus varians membuat s jauh lebih peka terhadap outlier dibanding IQR? (Kunci: karena selisih besar yang dikuadratkan membesar secara eksponensial). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Metode estimasi M-scale robust berada di bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dengan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya versi 'tanpa outlier' tanpa pernah menyebut bahwa satu outlier telah dikeluarkan.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Outlier Berulang Sebagai Sinyal Proses Tak Stabil</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kapan beberapa titik ekstrem sebenarnya merupakan tanda proses membutuhkan perbaikan SPC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pola berulang outlier berdasarkan shift, waktu, atau nomor mesin.</p>
  <h4>Poin bahasan</h4><p>Satu outlier terisolasi mungkin kebetulan acak; 3–4 outlier dalam satu minggu adalah pola sistemik; Periksa keterkaitan waktu kemunculan outlier dengan pergantian bahan, operator, atau suhu ruang; Jika outlier terus muncul, artinya proses belum stabil secara statistik (alih ke Buku 54); Cpk belum layak dijadikan klaim jaminan sebelum sumber ketidakstabilan dihentikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Outlier berulang (recurring special causes).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tandai waktu tiap outlier; (2) kelompokkan menurut shift/lot/suhu; (3) jalankan tindakan korektif akar masalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan diameter berlebih selalu terjadi 15 menit pertama setelah mesin baru menyala setiap pagi → akar masalah adalah pemanasan spindel yang belum stabil. Latihan: ke buku mana tindak lanjut stabilisasi sinyal khusus berulang dirujuk? (Kunci: Buku 54 — Peta Kendali SPC). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control; ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Investigasi kegagalan mesin fisik rinci berada pada rumpun Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani deteksi statistik ke tindakan perbaikan pabrik.</p>
  <h4>Kesalahan umum</h4><p>Terus menganggap anomali setiap pagi sebagai 'outlier biasa' lalu membuangnya dari statistik bulanan.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Pencatatan Transparan Keputusan Outlier</h3></summary>
  <p><strong>Catatan:</strong> Menyusun jejak audit singkat setiap kali ada data ekstrem yang dikoreksi atau diberi tanda khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan catatan pengecualian data yang siap dipertanggungjawabkan saat audit pelanggan.</p>
  <h4>Poin bahasan</h4><p>Simpan selalu file data mentah asli sebagai cadangan tak berubah (read-only); Buat kolom komentar khusus di sebelah nilai ekstrem berisi bukti pemeriksaan; Cantumkan jumlah data awal, jumlah data dikoreksi, dan alasannya pada lembar ringkasan; Minta persetujuan kepala QA sebelum mengecualikan titik dari perhitungan resmi.</p>
  <h4>Definisi &amp; notasi</h4><p>Data Exclusion Log yang terdokumentasi dan tertaut bukti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan tegas: tidak ada data yang boleh hilang tanpa catatan tertulis alasan dan bukti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: log mencatat 'Baris 47, x = 88,0 mm dikoreksi menjadi 8,80 mm; bukti foto kartu ukur asli ditandatangani Supervisor QA'. Latihan: mengapa berkas data mentah awal tetap wajib disimpan utuh? (Kunci: menjaga integritas audit agar setiap koreksi dapat diverifikasi ulang). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen keamanan TI. Subbab ini mengatur pencatatan keputusan outlier di tahap pra-analisis; integrasi log pengecualian ke dalam laporan resmi siap audit dibahas pada Bab 15.D.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 menuju perbedaan batas spesifikasi dan batas proses Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris data bermasalah langsung dari berkas utama tanpa menyisakan jejak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Batas Spesifikasi (USL/LSL) versus Batas Proses Alami</h2></summary>
<p><strong>Catatan:</strong> Meluruskan salah tafsir paling sering di pabrik: memisahkan suara pelanggan (VoC) dari suara proses (VoP).</p>
  <details>
  <summary><h3>A. Suara Pelanggan (USL/LSL) vs Suara Proses (UCL/LCL &amp; ±3s)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan batas yang ditetapkan desainer/pelanggan dari batas yang mampu dicapai mesin secara alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kesalahan fatal menyamakan batas spesifikasi dengan batas kendali proses.</p>
  <h4>Poin bahasan</h4><p>USL dan LSL (suara pelanggan / VoC): berasal dari kebutuhan fungsi desain dan gambar teknik; Batas proses alami (±3s, suara proses / VoP): berasal dari variasi aktual kinerja mesin; Batas kendali peta X-bar (UCL/LCL pada Buku 54) berlaku untuk rata-rata subgrup, bukan unit individu; Proses dapat sangat stabil namun seluruhnya di luar USL/LSL (tidak kapabel).</p>
  <h4>Definisi &amp; notasi</h4><p>Voice of the Customer (VoC: USL/LSL) vs Voice of the Process (VoP: ±3s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) hitung lebar toleransi T = USL - LSL; (2) hitung lebar proses W_p = 6s; (3) bandingkan apakah W_p jauh lebih kecil dari T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gambar menetapkan 50,00 ± 0,10 mm (VoC, lebar 0,20 mm), sementara mesin menghasilkan 6s = 0,26 mm (VoP) → proses stabil tetapi tak mampu memenuhi toleransi tanpa perbaikan. Latihan: mengapa garis USL/LSL tidak boleh dipakai sebagai pengganti UCL/LCL di peta kendali rata-rata? (Kunci: UCL/LCL mengukur kestabilan alami proses, sedangkan USL/LSL adalah syarat pelanggan). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control; ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Rincian rumus batas kendali subgrup berada penuh pada Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke rasio Cp dan Cpk pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaruh garis USL/LSL di grafik rata-rata X-bar sehingga produk cacat individu tersembunyi di dalam rata-rata.</p>
  </details>
  <details>
  <summary><h3>B. Empat Kuadran Kondisi Proses: Stabilitas vs Kapabilitas</h3></summary>
  <p><strong>Catatan:</strong> Memetakan empat kemungkinan posisi nyata mesin agar tindakan perbaikan tidak salah arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tindakan rekayasa tepat untuk tiap kombinasi Stabil/Tak Stabil dan Kapabel/Tak Kapabel.</p>
  <h4>Poin bahasan</h4><p>Stabil &amp; Kapabel (Ideal): pertahankan pemantauan rutin dan lanjutkan produksi seri; Stabil tapi Tak Kapabel: proses terkendali tapi variasi terlalu lebar/tergeser → butuh perbaikan desain/mesin atau pergeseran rata-rata; Tak Stabil tapi tampak Kapabel (sementara): ada sinyal khusus tersembunyi → wajib stabilkan dulu (Buku 54); Tak Stabil &amp; Tak Kapabel (Kritis): hentikan pengiriman tanpa sortir, stabilkan proses baru evaluasi ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks 2×2 Stabilitas (SPC) terhadap Kapabilitas (Cpk/Ppk).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas: selalu kejar STABILITAS terlebih dahulu sebelum mengejar angka KAPABILITAS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin presisi menghasilkan 100% produk di dalam batas namun rata-rata meloncat-loncat tiap 2 jam (Tak Stabil, tampak Kapabel) → berisiko keluar batas kapan saja. Latihan: apa tindakan prioritas pada proses yang Stabil namun Tak Kapabel karena lonceng terlalu lebar? (Kunci: pangkas variasi alami proses lewat perbaikan mesin/metode, atau tinjau ulang toleransi bila memungkinkan). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Rincian alat penstabil proses dibahas pada Buku 54 dan Buku 55.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka diagnosis sebelum menafsirkan Cpk Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyetel ulang offset tombol mesin tiap jam pada proses yang stabil hanya karena salah baca variasi acak (tampering).</p>
  </details>
  <details>
  <summary><h3>C. Spesifikasi Dua Sisi vs Satu Sisi</h3></summary>
  <p><strong>Catatan:</strong> Menangani fitur yang hanya memiliki batas atas (misal kebulatan/kerataan) atau hanya batas bawah (misal kekuatan tarik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rumus indeks kapabilitas yang tepat untuk spesifikasi satu sisi (one-sided).</p>
  <h4>Poin bahasan</h4><p>Spesifikasi dua sisi memiliki LSL dan USL sekaligus (contoh: diameter poros 20,00 ± 0,05 mm); Spesifikasi satu sisi atas hanya punya USL (contoh: kekasaran Ra ≤ 1,6 µm; kebulatan ≤ 0,02 mm); Spesifikasi satu sisi bawah hanya punya LSL (contoh: kekuatan tarik ≥ 400 MPa); Pada spesifikasi satu sisi, indeks Cp tidak terdefinisi — gunakan hanya Cpk_U atau Cpk_L.</p>
  <h4>Definisi &amp; notasi</h4><p>Cpk_U = (USL - mu) / (3×sigma); Cpk_L = (mu - LSL) / (3×sigma).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa apakah gambar memberi dua batas atau satu batas; (2) jika satu sisi, laporkan hanya indeks sisi yang ada; (3) jangan mengarang LSL nol bila bukan batas fungsional asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: syarat kekuatan tarik kabel baja hanya memiliki LSL = 500 MPa. Jika mu = 560 MPa dan sigma = 15 MPa → Cpk_L = (560 - 500) / (3×15) = 1,33. Latihan: hitung Cpk_U untuk kekasaran dengan USL = 2,0 µm, mu = 1,1 µm, dan sigma = 0,20 µm. (Kunci: 1,50). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Catatan: data satu sisi berbatas nol sering miring kanan sehingga perlu cek Bab 14. Subbab ini hanya memperkenalkan perbedaan konsep spesifikasi dua sisi vs satu sisi; rumus dan perhitungan indeks Cpu/Ppu serta Cpl/Ppl dibahas penuh pada Bab 13.A–B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas spesifikasi dengan rumus Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menghitung Cp pada spesifikasi satu sisi dengan memasukkan batas nol buatan.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Lebar Proses Alami (6 Sigma) vs Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan persen pemakaian toleransi sebagai indikator intuitif yang mudah dipahami operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio pemakaian toleransi (%Tolerance Used) untuk laporan harian cepat.</p>
  <h4>Poin bahasan</h4><p>Persen toleransi terpakai = [6s / (USL - LSL)] × 100% = (1 / Cp) × 100%; Pada Cp = 1,00, proses memakan tepat 100% lebar toleransi (hampir tak ada ruang geser); Pada Cp = 1,33, proses hanya memakai 75% toleransi (tersisa 25% ruang aman); Pada Cp = 2,00, proses hanya memakai 50% toleransi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tolerance Utilization %TU = [6×sigma / (USL - LSL)] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung T = USL - LSL; (2) hitung 6×sigma; (3) bagi 6×sigma dengan T lalu kalikan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: toleransi T = 0,60 mm dan sigma = 0,06 mm → 6×sigma = 0,36 mm → %TU = (0,36/0,60)×100% = 60% (setara Cp = 1,67). Latihan: berapa %TU yang setara dengan nilai Cp = 1,33? (Kunci: sekitar 75,2%). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan pergeseran rata-rata (untuk pergeseran, gunakan Cpk).</p>
  <h4>Keterkaitan</h4><p>Mempermudah komunikasi hasil Cp kepada tim produksi.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemakaian toleransi 100% (Cp = 1,0) sudah sangat aman untuk produksi jangka panjang.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Toleransi Terlalu Ketat Menaikkan Biaya Mutu</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lebar USL/LSL terhadap kemampuan proses dan biaya scrap pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kerja sama antara insinyur desain dan kualitas saat mengevaluasi toleransi kritis.</p>
  <h4>Poin bahasan</h4><p>Mempersempit toleransi tanpa kebutuhan fungsional langsung menjatuhkan Cp dan Cpk; Memaksa pabrik melakukan sortir 100%, mengganti mesin mahal, atau menanggung scrap tinggi; Gunakan data kapabilitas historis sebagai umpan balik saat menetapkan toleransi produk baru; Selalu pisahkan fitur fungsional kritis dari fitur bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off lebar toleransi (USL - LSL) terhadap biaya manufaktur dan kemampuan mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tinjauan: bila Cp kurang dari 1,0 terus-menerus pada fitur non-kritis, ajukan evaluasi kelonggaran toleransi ke tim desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melonggarkan toleransi penutup plastik non-kritis dari ±0,05 mm ke ±0,15 mm menaikkan Cpk dari 0,65 ke 1,95 dan memangkas scrap hampir nol. Latihan: siapa yang wajib menyetujui perubahan lebar USL/LSL pada gambar teknik? (Kunci: tim desain/rekayasa produk dan pelanggan terkait). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan biaya toleransi desain (Taguchi loss function) dirujuk pada Bab 16. Subbab ini memberi pengantar intuitif hubungan lebar toleransi dan risiko mutu; analisis biaya manufaktur, scrap/rework, dan tinjauan DFM penuh dibahas pada Bab 16.C–D.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian dasar menuju rumus lengkap kapabilitas Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengubah batas USL/LSL secara sepihak di lembar Excel laporan agar Cpk terlihat lulus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Indeks Kapabilitas Proses Jangka Pendek (Cp dan Cpk)</h2></summary>
<p><strong>Catatan:</strong> Membedah rumus, asumsi stabilitas dan normalitas, serta perbedaan antara potensi sebaran (Cp) dan posisi aktual terhadap batas spesifikasi (Cpk).</p>
  <details>
  <summary><h3>A. Indeks Potensi Proses Cp untuk Spesifikasi Dua Sisi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur perbandingan lebar toleransi terhadap sebaran alami enam sigma dalam kondisi stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan nilai Cp sebagai potensi maksimum proses apabila rata-rata tepat berada di tengah toleransi.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio toleransi terhadap 6 sigma dalam-subgrup; makna nilai Cp kurang dari 1,0, Cp = 1,0, Cp = 1,33, dan Cp = 1,67; syarat asumsi distribusi normal dan stabilitas proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Cp = (USL - LSL) / (6 * sigma_within); USL (Upper Specification Limit); LSL (Lower Specification Limit); sigma_within (estimasi simpangan baku dalam-subgrup, misalnya R-bar / d2 atau S-bar / c4).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan data berada dalam keadaan terkendali statistik dan tidak menyimpang signifikan dari normalitas (Bab 5 dan Bab 7). 2. Hitung sigma_within dari rata-rata rentang (R-bar / d2) atau rata-rata simpangan baku (S-bar / c4). 3. Hitung Cp = (USL - LSL) / (6 * sigma_within). 4. Bandingkan hasil terhadap target industri (umumnya Cp ≥ 1,33 untuk proses berjalan dan ≥ 1,67 untuk proses baru atau karakteristik kritis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diameter poros memiliki LSL = 19,90 mm, USL = 20,10 mm (lebar 0,20 mm), dan sigma_within = 0,025 mm. Maka Cp = 0,20 / (6 * 0,025) = 0,20 / 0,15 = 1,33. Latihan: jika lebar toleransi 0,30 mm dan sigma_within = 0,030 mm, hitung Cp dan nilai potensi ppm cacatnya jika terpusat sempurna. (Kunci: Cp = 1,67; potensi cacat ~0,57 ppm). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan pergeseran rata-rata proses; pembuktian tabel probabilitas normal baku dirujuk ke buku 01 MATEMATIKA — Statistika.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan toleransi Bab 7 menuju indeks Cpk pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan proses pasti bebas cacat hanya karena Cp = 1,50 tanpa memeriksa posisi rata-rata terhadap USL dan LSL.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Kapabilitas Aktual Cpk dan Jarak ke Batas Terdekat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kinerja potensial aktual dengan mempertimbangkan ketidakpusatan rata-rata proses terhadap batas spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Cpu, Cpl, dan Cpk serta menjelaskan arti selisih antara Cp dan Cpk.</p>
  <h4>Poin bahasan</h4><p>Definisi Cpu (sisi atas) dan Cpl (sisi bawah); pengambilan nilai minimum; makna kesenjangan Cp - Cpk sebagai indikasi off-center; konversi Cpk ke perkiraan bagian cacat (Z-score).</p>
  <h4>Definisi &amp; notasi</h4><p>Cpu = (USL - mu_hat) / (3 * sigma_within); Cpl = (mu_hat - LSL) / (3 * sigma_within); Cpk = min(Cpu, Cpl); k = |mu_hat - T| / ((USL - LSL) / 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Estimasi rata-rata proses (mu_hat = X-double-bar). 2. Hitung Cpu = (USL - mu_hat) / (3 * sigma_within). 3. Hitung Cpl = (mu_hat - LSL) / (3 * sigma_within). 4. Tetapkan Cpk = min(Cpu, Cpl). 5. Periksa rasio selisih Cp - Cpk: bila besar, prioritaskan pemusatan rata-rata sebelum menurunkan variansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LSL = 19,90 mm, USL = 20,10 mm, sigma_within = 0,025 mm, tetapi mu_hat = 20,03 mm. Maka Cpu = (20,10 - 20,03) / 0,075 = 0,93 dan Cpl = (20,03 - 19,90) / 0,075 = 1,73, sehingga Cpk = 0,93 meski Cp = 1,33. Latihan: jika mu_hat digeser kembali ke 20,00 mm, berapa nilai Cpk barunya? (Kunci: Cpk = 1,33). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada proses normal dan stabil; kasus proses bergeser secara sistematis atau aus pahat ditangani pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Cp (Subbab A) dengan indeks jangka panjang Pp/Ppk (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika dari Cpu dan Cpl sebagai pengganti fungsi min().</p>
  </details>
  <details>
  <summary><h3>C. Indeks Cpm (Taguchi) untuk Sensitivitas terhadap Target</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan penalti kuadratik penyimpangan rata-rata dari nilai target nominal T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indeks Cpm dan menjelaskan kapan Cpm lebih informatif daripada Cpk.</p>
  <h4>Poin bahasan</h4><p>Konsep kehilangan mutu Taguchi; rumus Cpm dengan penyebut berbasis akar jumlah variansi dan kuadrat bias terhadap target; perbandingan sensitivitas Cpk vs Cpm ketika target tidak berada di tengah toleransi.</p>
  <h4>Definisi &amp; notasi</h4><p>Cpm = (USL - LSL) / (6 * sqrt(sigma_within^2 + (mu_hat - T)^2)); T = nilai target nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan target T ditetapkan oleh desain produk. 2. Hitung kuadrat bias (mu_hat - T)^2. 3. Jumlahkan dengan sigma_within^2 lalu tarik akar kuadrat untuk memperoleh deviasi terhadap target. 4. Bagi lebar toleransi (USL - LSL) dengan 6 kali nilai akar tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LSL = 9,80 mm, USL = 10,20 mm, T = 10,00 mm, sigma_within = 0,04 mm, mu_hat = 10,05 mm. Maka Cp = 1,67, Cpk = 1,25, dan akar(0,0016 + 0,0025) = 0,064 mm, sehingga Cpm = 0,40 / 0,384 = 1,04. Latihan: jika mu_hat = 10,00 mm, buktikan bahwa Cpm sama dengan Cp. (Kunci: bias nol membuat penyebut menjadi 6 * sigma_within sehingga Cpm = Cp = 1,67). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fungsi biaya penuh Taguchi dalam satuan mata uang (dibahas ringkas pada konteks toleransi di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Memperluas Cpk (Subbab B) ke orientasi target nominal.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus Cpm dengan T otomatis dianggap titik tengah toleransi pada spesifikasi asimetris.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Sigma Dalam-Subgrup: R-bar/d2 vs S-bar/c4</h3></summary>
  <p><strong>Catatan:</strong> Memilih estimator simpangan baku jangka pendek sesuai ukuran subgrup rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sigma_within menggunakan faktor d2 untuk subgrup kecil dan c4 untuk subgrup sedang hingga besar.</p>
  <h4>Poin bahasan</h4><p>Alasan statistik penggunaan faktor koreksi bias d2 dan c4; batas keefektifan R-bar/d2 (n ≤ 9) dibanding S-bar/c4 (n ≥ 2); pengaruh ukuran subgrup pada kestabilan estimasi sigma_within.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_within(R) = R-bar / d2 (contoh: n=5, d2=2,326); sigma_within(S) = S-bar / c4 (contoh: n=5, c4=0,9400; n=10, c4=0,9727).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi bahwa data dikelompokkan dalam subgrup rasional yang homogen. 2. Untuk n ≤ 5 hingga 6, hitung rentang tiap subgrup, rata-ratakan menjadi R-bar, lalu bagi dengan d2. 3. Untuk n ≥ 6 hingga 10 atau perhitungan terkomputerisasi, hitung simpangan baku sampel tiap subgrup, rata-ratakan menjadi S-bar, lalu bagi dengan c4. 4. Bandingkan dengan S_overall sebagai uji cepat adanya variasi antar-subgrup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 20 subgrup berukuran n = 5 menghasilkan R-bar = 0,058 mm dan S-bar = 0,0235 mm. Maka sigma_within(R) = 0,058 / 2,326 = 0,0249 mm dan sigma_within(S) = 0,0235 / 0,9400 = 0,0250 mm. Latihan: bila subgrup berukuran n = 10 memiliki S-bar = 0,0486 mm, hitung sigma_within(S). (Kunci: 0,0486 / 0,9727 = 0,0500 mm). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian matematis nilai konstanta d2 dan c4 dirujuk ke buku 01 MATEMATIKA — Statistika; penggunaan peta kendali R dan S dibahas di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menjembatani penghitungan Cp/Cpk (Subbab A–B) dengan variasi subgrup pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus simpangan baku gabungan (STDEV.S seluruh data) untuk menghitung Cp dan Cpk.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Diagnostik Awal dari Nilai Cp dan Cpk</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pasangan angka Cp dan Cpk menjadi tindakan teknik yang konkret di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis kondisi proses ke dalam empat kuadran tindakan berdasarkan pasangan Cp dan Cpk.</p>
  <h4>Poin bahasan</h4><p>Kuadran 1 (Cp tinggi, Cpk tinggi): pantau dan optimalkan; Kuadran 2 (Cp tinggi, Cpk rendah): pusatkan rata-rata; Kuadran 3 (Cp rendah, Cpk rendah, selisih kecil): reduksi variasi; Kuadran 4 (keduanya sangat rendah): hentikan/inspeksi 100% dan desain ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesenjangan pemusatan: delta = Cp - Cpk; Rasio pemusatan: Cpk / Cp.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot atau catat pasangan nilai (Cp, Cpk) berdampingan dengan target pelanggan (mis. 1,33). 2. Periksa terlebih dahulu apakah Cpk / Cp kurang dari 0,85 (indikasi off-center kuat). 3. Bila off-center, koreksi pengaturan offset/setpoint mesin. 4. Bila Cp kurang dari 1,33, lakukan analisis akar masalah variasi atau evaluasi desain toleransi bersama rekayasa produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proses pengeboran mencatat Cp = 1,80 dan Cpk = 0,70 (rasio 0,39). Tindakan tercepat bukan mengganti mesin, melainkan menggeser offset koordinat bor menuju tengah toleransi. Latihan: mesin injeksi menghasilkan Cp = 0,92 dan Cpk = 0,88. Apa prioritas utamanya? (Kunci: menurunkan variasi proses karena posisi rata-rata sudah hampir terpusat). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Tindakan perbaikan mendalam (DMAIC) dibahas pada Buku 55; penentuan tindakan pengendalian real-time dibahas pada Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum membandingkan kinerja jangka panjang Pp/Ppk pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengusulkan pembelian mesin baru ketika Cp sebenarnya sudah tinggi tetapi Cpk rendah akibat kesalahan offset.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Indeks Kinerja Proses Jangka Panjang (Pp dan Ppk)</h2></summary>
<p><strong>Catatan:</strong> Membedakan kapabilitas potensial jangka pendek (Cp/Cpk) dari kinerja aktual jangka panjang (Pp/Ppk) yang mencakup variasi antar-subgrup.</p>
  <details>
  <summary><h3>A. Definisi Simpangan Baku Keseluruhan (sigma_overall)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dispersi total seluruh pengamatan tanpa menghapus pergeseran antar-waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan komponen variansi di dalam sigma_within dan sigma_overall.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi variansi total menjadi variansi dalam-subgrup dan variansi antar-subgrup; rumus simpangan baku sampel keseluruhan (s); alasan s menangkap pergeseran shift, batch material, suhu ruang, dan keausan.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_overall = sqrt(sum((x_i - x_bar)^2) / (N - 1)); N = jumlah total pengamatan seluruh subgrup.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan seluruh N data pengamatan berurutan waktu lintas shift atau batch. 2. Hitung rata-rata global x_bar. 3. Hitung simpangan baku sampel s menggunakan pembagi (N - 1). 4. Bandingkan s terhadap sigma_within untuk menilai besaran kontribusi variasi antar-waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 100 pengukuran dalam 20 subgrup, sigma_within = 0,025 mm sementara s (keseluruhan) = 0,040 mm. Artinya variasi antar-subgrup menyumbang porsi besar (0,040^2 - 0,025^2 = 0,000975 mm^2). Latihan: jika proses benar-benar stabil sempurna, bagaimana hubungan sigma_within dan sigma_overall? (Kunci: keduanya bernilai hampir sama). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan analisis komponen variansi ANOVA formal dibahas pada buku 01 MATEMATIKA — Statistika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan estimator dalam-subgrup Bab 10.D dengan rumus Pp/Ppk pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sigma_overall selalu lebih rendah dari sigma_within pada sampel yang wajar.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Pp, Ppu, Ppl, dan Ppk sesuai ISO 22514-2</h3></summary>
  <p><strong>Catatan:</strong> Menghitung indeks kinerja aktual jangka panjang untuk pelaporan penerimaan pelanggan (PPAP/Ppk).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Pp dan Ppk serta membedakan penamaannya dalam literatur AS (AIAG) dan ISO 22514-2.</p>
  <h4>Poin bahasan</h4><p>Rumus Pp, Ppu, Ppl, Ppk; terminologi ISO 22514-2:2017 yang membedakan Cp/Cpk (kapabilitas) dari Pp/Ppk (kinerja); mengapa studi penerimaan awal proses (Ppk ≥ 1,67) menuntut margin lebih ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pp = (USL - LSL) / (6 * sigma_overall); Ppk = min((USL - x_bar)/(3 * sigma_overall), (x_bar - LSL)/(3 * sigma_overall)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan sampel mencakup minimal 25–30 hari produksi atau representasi penuh kondisi operasi (batch, shift, operator). 2. Hitung x_bar dan sigma_overall = s. 3. Hitung Pp, Ppu, dan Ppl. 4. Tetapkan Ppk = min(Ppu, Ppl). 5. Laporkan nilai bersama jumlah sampel N dan rentang waktu pengambilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LSL = 19,90 mm, USL = 20,10 mm, x_bar = 20,01 mm, dan s = 0,040 mm. Maka Pp = 0,20 / 0,24 = 0,83, Ppu = 0,09 / 0,12 = 0,75, Ppl = 0,11 / 0,12 = 0,92, sehingga Ppk = 0,75. Latihan: sebutkan syarat minimal rasio Ppk untuk validasi awal lini otomotif bila ada ketidaksesuaian distribusi. (Kunci: umumnya Ppk ≥ 1,67 menurut pedoman AIAG PPAP untuk proses baru sebelum studi jangka panjang stabil). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Dokumen hukum kontrak PPAP dan klausul kualitas pemasok berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan metrik jangka panjang dengan Cp/Cpk Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai Cpk ke pelanggan sebagai pengganti Ppk untuk lolos syarat awal PPAP tanpa menjelaskan metode estimator sigma.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Selisih antara Cpk dan Ppk</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan perbandingan rasio Cpk/Ppk sebagai indikator dini ketidakstabilan antar-waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis sumber variasi khusus (common cause vs special cause) dari perbandingan Cp vs Pp dan Cpk vs Ppk.</p>
  <h4>Poin bahasan</h4><p>Arti Cp jauh lebih besar dari  Pp (adanya pergeseran mean, perbedaan shift/mesin/batch); arti Cp ~ Pp dan Cpk ~ Ppk (proses stabil); rasio diagnostic Cp/Pp sebagai saringan awal sebelum membuka peta kendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio stabilitas = Pp / Cp = sigma_within / sigma_overall (mendekati 1,0 menunjukkan proses stabil dalam waktu).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kedua pasangan indeks (Cp, Cpk) dan (Pp, Ppk) dari dataset yang sama. 2. Hitung rasio Pp / Cp. 3. Jika Pp / Cp kurang dari 0,80, curigai adanya variasi antar-subgrup signifikan (drift, pergantian lot, beda operator). 4. Verifikasi dugaan dengan mengurutkan data berdasarkan waktu dan merujuk ke peta kendali (Buku 54).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros bubut mencatat Cp = 1,60, Cpk = 1,50, tetapi Pp = 0,95 dan Ppk = 0,88 (rasio Pp/Cp = 0,59). Hal ini menunjukkan setiap jam mesin presisi tinggi, namun terjadi pergeseran besar antar-shift atau akibat keausan pahat. Latihan: apa makna jika Pp ternyata sedikit lebih besar dari Cp pada sampel terbatas? (Kunci: dapat terjadi karena fluktuasi sampling acak atau subgrup terlalu lebar/tidak rasional sehingga sigma_within terestimasi terlalu tinggi). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pengujian formal aturan pola sinyal seperti Western Electric/Nelson sepenuhnya dibahas pada Buku 54.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis variasi waktu dengan peta kendali pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan nilai Cpk lebih baik dari Ppk berarti kinerja nyata di tangan pelanggan sama baiknya dengan Cpk.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Bagian Cacat (ppm dan DPMO) dari Indeks</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan indeks Cpk/Ppk ke proyeksi jumlah unit di luar spesifikasi per sejuta unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkiraan ppm cacat sisi atas, sisi bawah, dan total menggunakan skor Z dan fungsi distribusi normal kumulatif.</p>
  <h4>Poin bahasan</h4><p>Hubungan Z_upper = 3 * Ppu dan Z_lower = 3 * Ppl; penjumlahan ekor atas dan bawah untuk total ppm; peringatan bahwa konversi ini gagal total apabila data tidak normal.</p>
  <h4>Definisi &amp; notasi</h4><p>ppm_upper = (1 - Phi(3 * Ppu)) * 10^6; ppm_lower = Phi(-3 * Ppl) * 10^6; ppm_total = ppm_upper + ppm_lower.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji normalitas data terlebih dahulu (Bab 7). 2. Hitung Z_upper = 3 * Ppu dan Z_lower = 3 * Ppl. 3. Cari peluang ekor normal baku P(Z lebih dari Z_upper) dan P(Z kurang dari -Z_lower). 4. Kalikan masing-masing dengan 1.000.000 lalu jumlahkan untuk mendapat ppm total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ppu = 1,00 (Z = 3,00 → 1.350 ppm) dan Ppl = 1,33 (Z = 4,00 → 32 ppm). Maka total perkiraan cacat adalah 1.382 ppm (sekitar 0,14% unit di luar spesifikasi). Latihan: jika proses terpusat dengan Ppk = 1,33 di kedua sisi, berapa perkiraan total ppm? (Kunci: ~64 ppm, masing-masing ~32 ppm). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tingkat sigma dan DPMO proyek perbaikan menyeluruh (Six Sigma DMAIC) dibahas di Buku 55.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan interpretasi interval kepercayaan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi Cpk menjadi angka ppm persis dari tabel normal meskipun histogram terlihat jelas miring atau bimodal.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Mini: Membedakan Masalah Mesin vs Masalah Setelan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pembacaan simultan Cp, Cpk, Pp, dan Ppk pada lini stamping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rekomendasi teknik terukur dari satu lembar ringkasan empat indeks mutu.</p>
  <h4>Poin bahasan</h4><p>Data 3 shift mesin stamping selama 5 hari; perbandingan variansi dalam-shift dan antar-shift; penentuan prioritas aksi jangka pendek (setelan) vs jangka panjang (stabilisasi material).</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik evaluasi: Cp, Cpk, Pp, Ppk, ppm aktual (observasi langsung) vs ppm teoritis (estimasi normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan ppm aktual (jumlah unit rusak dibagi total unit dikali 10^6) dengan ppm teoritis dari Ppk. 2. Gunakan rasio Pp/Cp untuk menilai stabilitas antar-shift. 3. Gunakan selisih Cp - Cpk untuk menilai akurasi pemusatan. 4. Susun dua aksi terpisah: perbaikan offset dan pengendalian variasi antar-shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data 200 pelat menunjukkan Cp = 1,45, Cpk = 1,38, Pp = 0,85, Ppk = 0,72, dengan 18 cacat observasi (90.000 ppm) jauh melampaui prediksi Cp. Penyebab ternyata perbedaan ketebalan gulungan baja antar-supplier. Latihan: bila ppm aktual = 0 pada sampel 30 unit namun Ppk = 0,80, mengapa klaim nol cacat tidak valid? (Kunci: ukuran sampel 30 terlalu kecil untuk mendeteksi laju cacat beberapa persen atau di bawahnya). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Investigasi akar masalah teknis mesin press dirujuk ke buku Rekayasa Terapan &amp; Keandalan; tata kelola proyek perbaikan ke Buku 55.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 menuju ketidakpastian sampling pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan angka ppm observasi sampel kecil (n = 30) dengan laju cacat populasi jangka panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Ketidakpastian Sampling dan Interval Kepercayaan Indeks</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa Cp, Cpk, Pp, dan Ppk yang dihitung dari sampel terbatas merupakan estimasi titik yang memiliki rentang ketidakpastian.</p>
  <details>
  <summary><h3>A. Mengapa Sampel Kecil Menghasilkan Indeks yang Menyesatkan</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi lebar ketidakpastian indeks mutu akibat ukuran sampel n yang terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara ukuran sampel n dan lebar interval kepercayaan Cp maupun Cpk.</p>
  <h4>Poin bahasan</h4><p>Variabilitas acak estimasi s dan x_bar pada sampel kecil (n = 15, 30, 50, 100); risiko keputusan keliru (false pass atau false fail); alasan standar industri menuntut n minimal 100–125 untuk klaim Cpk mantap.</p>
  <h4>Definisi &amp; notasi</h4><p>n = ukuran sampel total; CL = tingkat kepercayaan (umumnya 95%); LCB/UCB = batas kepercayaan bawah dan atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa jumlah pengamatan N sebelum menafsirkan angka Cpk. 2. Gunakan faktor lebar interval kepercayaan (mis. pendekatan chi-kuadrat untuk Cp dan pendekatan Bissell/Zhang untuk Cpk). 3. Bila batas kepercayaan bawah (LCB) di bawah target (mis. 1,33), nyatakan bukti belum memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sampel n = 30, nilai hitung Cp = 1,40 memiliki interval kepercayaan 95% kira-kira [1,04 ; 1,76] sehingga bisa saja proses aslinya hanya Cp = 1,04. Pada n = 200, interval menyempit tajam menjadi sekitar [1,26 ; 1,54]. Latihan: mengapa n = 30 sering berbahaya untuk pelepasan produk kritis? (Kunci: interval kepercayaan sangat lebar sehingga proses marginal mudah lolos secara kebetulan). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Derivasi lengkap distribusi chi-kuadrat dan noncentral-t dirujuk ke buku 01 MATEMATIKA — Statistika.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perhitungan titik Bab 10–11 ke evaluasi statistik sampel.</p>
  <h4>Kesalahan umum</h4><p>Menolak atau meloloskan pemasok berdasarkan selisih Cpk = 1,32 vs 1,34 yang dihitung dari hanya 25 sampel.</p>
  </details>
  <details>
  <summary><h3>B. Interval Kepercayaan untuk Cp Menggunakan Chi-Kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas bawah dan batas atas Cp secara analitik pada asumsi distribusi normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus interval kepercayaan dua sisi dan satu sisi bawah untuk Cp.</p>
  <h4>Poin bahasan</h4><p>Asumsi normalitas dan independensi; derajat kebebasan nu = N - 1 (untuk Pp) atau efektif untuk Cp; interpretasi batas kepercayaan bawah Cp_L untuk komitmen ke pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cp_L = Cp * sqrt(chi2_(alpha/2, nu) / nu); Cp_U = Cp * sqrt(chi2_(1-alpha/2, nu) / nu).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan tingkat kepercayaan (1 - alpha), umumnya 95% (alpha = 0,05). 2. Tetapkan derajat kebebasan nu = N - 1. 3. Ambil nilai kritis distribusi chi-kuadrat ekor bawah dan atas. 4. Hitung Cp_L dan Cp_U dari rumus di atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika Cp = 1,50 dari N = 50 (nu = 49) dan alpha = 0,05, nilai chi2_(0,025, 49) = 31,55 dan chi2_(0,975, 49) = 70,22. Maka Cp_L = 1,50 * sqrt(31,55/49) = 1,20 dan Cp_U = 1,50 * sqrt(70,22/49) = 1,80. Latihan: apakah Cp_L memenuhi klaim minimal 1,33 dengan keyakinan 95%? (Kunci: tidak, karena 1,20 kurang dari 1,33). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Rumus chi-kuadrat sangat peka terhadap ketidaknormalan; untuk data tak normal gunakan metode Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pendekatan interval kepercayaan Cpk pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus interval normal sederhana untuk Cp pada ukuran sampel kecil.</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan Interval Kepercayaan untuk Cpk</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ketidakpastian Cpk yang melibatkan variasi bersama rata-rata dan simpangan baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pendekatan Zhang–Stenback–Wardrop (atau Bissell) untuk batas kepercayaan Cpk.</p>
  <h4>Poin bahasan</h4><p>Mengapa Cpk tidak mengikuti distribusi chi-kuadrat murni; rumus pendekatan standar praktis; makna batas kepercayaan bawah satu sisi (LCB) dalam perjanjian mutu.</p>
  <h4>Definisi &amp; notasi</h4><p>SE(Cpk) ~ sqrt(1/(9*N) + Cpk^2/(2*(N-1))); Interval 95% ~ Cpk +/- 1,96 * SE(Cpk).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung estimasi titik Cpk dan catat N. 2. Hitung galat baku SE(Cpk) = sqrt(1/(9*N) + Cpk^2/(2*(N-1))). 3. Kalikan SE dengan nilai kritis z (1,96 untuk dua sisi 95%, atau 1,645 untuk satu sisi bawah 95%). 4. Laporkan rentang [Cpk_L ; Cpk_U] berdampingan dengan estimasi titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cpk = 1,40 dengan N = 100 menghasilkan SE = sqrt(1/900 + 1,96/198) = sqrt(0,00111 + 0,00990) = 0,105. Maka interval 95% dua sisi adalah [1,19 ; 1,61]. Latihan: hitung galat baku Cpk = 1,40 jika N dinaikkan menjadi 400. (Kunci: SE ~ 0,052, menyempit separuhnya). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Untuk sampel sangat kecil (N kurang dari 30), gunakan tabel distribusi noncentral-t atau perangkat lunak statistik tervalidasi.</p>
  <h4>Keterkaitan</h4><p>Memperluas interval Cp (Subbab B) ke metrik keputusan utama pelanggan.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan Cpk hingga empat angka desimal (mis. 1,4287) padahal ketidakpastian samplingnya mencapai +/- 0,20.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Ukuran Sampel Minimum untuk Studi Kapabilitas</h3></summary>
  <p><strong>Catatan:</strong> Merencanakan kebutuhan jumlah sampel sebelum mengumpulkan data agar studi efisien namun kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ukuran sampel N yang sesuai dengan presisi interval kepercayaan yang diinginkan.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan biaya inspeksi vs lebar interval kepercayaan; tabel panduan praktis N = 50, 100, 125, 250; syarat rentang waktu sampling tidak boleh dipadatkan hanya menjadi satu jam produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Target presisi relatif: (Cpk_U - Cpk_L) / 2 ≤ margin kesalahan E yang diterima.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan estimasi awal Cpk yang diharapkan (mis. 1,33) dan margin kesalahan E (mis. +/- 0,15). 2. Gunakan rumus pendekatan SE dan selesaikan untuk N: N ≥ (z/E)^2 * (1/9 + Cpk^2/2). 3. Pastikan N terbagi rata ke minimal 20–25 subgrup lintas waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengestimasi Cpk ~ 1,33 dengan margin E = 0,15 pada kepercayaan 95% (z = 1,96), maka N ≥ (1,96/0,15)^2 * (0,111 + 0,884) ~ 170 sampel. Latihan: bila waktu produksi hanya mengizinkan N = 50 sampel, berapa kira-kira margin kesalahan E untuk Cpk = 1,33? (Kunci: sekitar +/- 0,28). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Rancangan eksperimen terstruktur (DOE) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan perencanaan studi (Bab 12) dengan pelaporan resmi kapabilitas (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengambil 150 potong berturut-turut dalam 5 menit lalu menganggapnya sebagai studi kapabilitas jangka panjang yang sah.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan Dua Periode atau Dua Mesin Secara Jujur</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah tafsir perubahan semu ketika membandingkan Cpk sebelum dan sesudah perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji secara praktis apakah perbedaan dua nilai Cpk mencerminkan perbaikan nyata atau hanya fluktuasi sampling.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan tumpang tindih interval kepercayaan; kewajiban memastikan kondisi sampel sebanding (ukuran subgrup, instrumen ukur sama, rentang waktu sepadan); pencatatan perubahan yang dilakukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria indikasi awal: bandingkan LCB sesudah perbaikan dengan UCB sebelum perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung interval kepercayaan 95% untuk kedua periode (sebelum dan sesudah). 2. Verifikasi bahwa alat ukur dan operator tidak berubah (cek konsistensi MSA Buku 29). 3. Jika kedua interval tumpang tindih lebar, nyatakan belum cukup bukti peningkatan signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum perbaikan Cpk = 1,10 (N = 50, interval [0,84 ; 1,36]); sesudah perbaikan Cpk = 1,28 (N = 50, interval [0,99 ; 1,57]). Karena interval tumpang tindih luas, peningkatan belum dapat dipastikan tanpa sampel tambahan. Latihan: tindakan apa yang tepat dilakukan selain memperbesar N? (Kunci: periksa perubahan rata-rata dan variansi pada peta kendali Buku 54). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Uji hipotesis formal perbedaan variansi (uji F atau Levene) dirujuk ke buku 01 MATEMATIKA — Statistika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 menuju spesifikasi satu sisi dan kasus asimetris pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Merayakan keberhasilan proyek perbaikan hanya karena Cpk naik dari 1,15 menjadi 1,22 pada sampel 30 unit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Spesifikasi Satu Sisi, Batas Asimetris, dan Target Non-Tengah</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan perhitungan kapabilitas untuk karakteristik mutu yang secara fisik hanya memiliki batas atas, batas bawah, atau toleransi tidak simetris.</p>
  <details>
  <summary><h3>A. Kapabilitas untuk Spesifikasi Satu Sisi Atas (USL Saja)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan indeks Cpu/Ppu pada karakteristik tipe 'semakin kecil semakin baik' (smaller-the-better).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan kapabilitas untuk parameter seperti kekasaran permukaan, kebocoran, atau kandungan kontaminan.</p>
  <h4>Poin bahasan</h4><p>Alasan nilai Cp tidak terdefinisi pada spesifikasi satu sisi; fokus penuh pada Cpu atau Ppu; contoh batas fisik alami nol (tidak mungkin negatif) yang sering menimbulkan kemencengan ke kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cpu = (USL - mu_hat) / (3 * sigma_within); Ppu = (USL - x_bar) / (3 * sigma_overall).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konfirmasi pada gambar teknik bahwa LSL memang tidak ada (hanya USL). 2. Periksa bentuk distribusi karena batas alami nol sering membuat data miring ke kanan. 3. Jika normal, hitung Cpu/Ppu. 4. Jika miring kuat, gunakan metode non-normal Bab 14.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas maksimum kekasaran permukaan Ra adalah USL = 1,60 um, dengan x_bar = 1,00 um dan sigma_within = 0,15 um. Maka Cpu = (1,60 - 1,00) / 0,45 = 1,33. Latihan: jika rata-rata turun menjadi 0,80 um dengan distribusi tetap simetris, berapa Cpu barunya? (Kunci: 1,78). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Analisis korelasi kekasaran terhadap umur lelah material berada pada disiplin pengujian material.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan spesifikasi Bab 7 ke kasus satu sisi.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka LSL = 0 secara buatan pada kekasaran permukaan lalu menghitung Cp dan Cpl.</p>
  </details>
  <details>
  <summary><h3>B. Kapabilitas untuk Spesifikasi Satu Sisi Bawah (LSL Saja)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan indeks Cpl/Ppl pada karakteristik tipe 'semakin besar semakin baik' (larger-the-better).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapabilitas untuk parameter seperti kuat tarik, gaya cabut konektor, atau efisiensi pompa.</p>
  <h4>Poin bahasan</h4><p>Rumus Cpl/Ppl; ketiadaan Cp; contoh industri rekayasa mesin dan perakitan; interpretasi jarak aman rata-rata di atas ambang minimum keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cpl = (mu_hat - LSL) / (3 * sigma_within); Ppl = (x_bar - LSL) / (3 * sigma_overall).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi bahwa spesifikasi hanya menetapkan ambang batas bawah LSL. 2. Uji distribusi data terhadap normalitas (Bab 7). 3. Hitung Cpl (jangka pendek) dan Ppl (jangka panjang). 4. Evaluasi risiko ekor kiri karena kegagalan struktural terjadi pada ekor bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kuat tarik baut minimum LSL = 800 MPa, x_bar = 920 MPa, sigma_within = 30 MPa. Maka Cpl = (920 - 800) / 90 = 1,33. Latihan: bila variasi naik sehingga sigma_within = 40 MPa, hitung Cpl baru dan bahas risikonya. (Kunci: Cpl = 1,00; risiko kegagalan naik signifikan). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan faktor keamanan desain mekanik (factor of safety) berada pada disiplin elemen mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab A untuk kasus batas fisik bawah.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus Cpk = min(Cpu, Cpl) dengan mengasumsikan USL tak terhingga tanpa menuliskan keterangan satu sisi pada laporan.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi Asimetris dan Pergeseran Target Desain</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ketika nilai target nominal T tidak terletak di tengah antara LSL dan USL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan Cp/Cpk biasa dan cara memakai Cpmk/ISO 22514 pada toleransi asimetris.</p>
  <h4>Poin bahasan</h4><p>Contoh rekayasa nyata (jarak bebas bantalan, celah katup) di mana toleransi berbentuk T (+a / -b) dengan a != b; kesalahan memusatkan proses di (USL+LSL)/2; konsep penyesuaian target T.</p>
  <h4>Definisi &amp; notasi</h4><p>T != (USL + LSL) / 2; D_u = USL - T; D_l = T - LSL; C_p*(T) = min(D_u, D_l) / (3 * sigma).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa nilai nominal T, batas atas USL, dan batas bawah LSL pada gambar teknik. 2. Hitung jarak atas D_u dan jarak bawah D_l terhadap target T. 3. Jika D_u != D_l, jangan memusatkan rata-rata ke titik tengah aritmetika toleransi melainkan ke target T sesuai izin desain. 4. Hitung indeks berbasis target (Cpk dari sisi terpendek atau indeks ISO 22514).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: celah katup memiliki T = 0,25 mm dengan toleransi +0,10 / -0,05 mm (LSL = 0,20 mm, USL = 0,35 mm). Jika proses disetel pada T = 0,25 mm dengan sigma = 0,015 mm, jarak terdekat D_l = 0,05 mm memberi Cpl = 0,05 / 0,045 = 1,11 meski Cp = 0,15 / 0,09 = 1,67. Latihan: ke mana titik tengah toleransi aritmetika berada? (Kunci: 0,275 mm, yang tidak sama dengan target desain 0,25 mm). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Analisis tumpukan toleransi (tolerance stack-up) multi-komponen berada pada disiplin desain mekanik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan indeks Cpm (Bab 10.C) dengan kasus geometri nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggeser proses menjauh dari target desain T semata-mata agar angka Cpk pada perangkat lunak terlihat lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Spesifikasi Geometrik (GD&amp;T) Satu Sisi dan Posisi</h3></summary>
  <p><strong>Catatan:</strong> Memahami kehati-hatian saat menerapkan statistik mutu pada toleransi posisi, kebulatan, dan konsentrisitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa metrik GD&amp;T berbasis nol umumnya menghasilkan distribusi Rayleigh/miring bukan normal.</p>
  <h4>Poin bahasan</h4><p>Karakteristik GD&amp;T seperti posisi sejati (true position), kebulatan (roundness), dan kerataan (flatness) selalu bernilai ≥ 0; ketidaksesuaian rumus normal standar; pendekatan analisis berbasis komponen sumbu X dan Y terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi = 2 * sqrt((x - x0)^2 + (y - y0)^2) ≥ 0; batas hanya USL (mis. zona toleransi diametral 0,20 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan data pengukuran koordinat (X, Y) bila tersedia daripada hanya memakai nilai radius gabungan. 2. Periksa normalitas masing-masing komponen sumbu X dan Y. 3. Jika hanya nilai skalar GD&amp;T yang tersedia, gunakan metode distribusi non-normal (Bab 14) seperti Weibull atau persentil ISO 22514.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: toleransi posisi lubang 0,20 mm selalu menghasilkan nilai ≥ 0 dengan histogram miring ke kanan. Menghitung Ppu langsung dengan rumus normal dapat memberi angka menyesatkan dibanding menguji simpangan sumbu X dan Y secara terpisah. Latihan: apakah toleransi kebulatan bisa bernilai negatif? (Kunci: tidak, nol adalah batas fisik ideal). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Aturan simbol dan datum GD&amp;T penuh (ASME Y14.5 / ISO 1101) dibahas pada bidang gambar teknik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat batas fisik nol dengan metode non-normal Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Cp atau Ppk dua sisi pada laporan CMM untuk fitur true position dan kerataan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Spesifikasi Sebelum Menghitung Indeks</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan protokol singkat verifikasi tipe spesifikasi sebelum menekan tombol hitung pada perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur verifikasi empat langkah untuk mencegah kesalahan salah-jenis spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Konfirmasi dua sisi vs satu sisi; konfirmasi simetris vs asimetris; konfirmasi satuan dan resolusi alat ukur; konfirmasi apakah batas berasal dari pelanggan/desain atau batas kendali internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tipe spesifikasi: bilateral-simetris, bilateral-asimetris, unilateral-atas, unilateral-bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca gambar teknik resmi terbaru dan catat revisinya. 2. Tentukan tipe spesifikasi (salah satu dari empat tipe). 3. Pastikan satuan data pengukuran identik dengan satuan toleransi. 4. Pilih indeks kapabilitas yang sah (Cp/Cpk/Pp/Ppk vs Cpu/Ppu vs Cpl/Ppl).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang analis menemukan nilai negatif pada Ppl saat menginput USL = 1,6 um dan LSL = 0 untuk kekasaran permukaan karena rata-rata mendekati 0. Setelah dicek, spesifikasi seharusnya unilateral-atas sehingga hanya Ppu yang sah. Latihan: mengapa nomor revisi gambar teknik wajib dicatat pada lembar kapabilitas? (Kunci: mencegah analisis terhadap toleransi usang). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Sistem pengendalian dokumen ISO 9001 tidak dibahas mendalam pada buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 menuju data tak normal pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengisi LSL atau USL dengan angka sembarang demi memaksa menu kapabilitas perangkat lunak berjalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Kapabilitas untuk Data Tidak Normal</h2></summary>
<p><strong>Catatan:</strong> Menangani distribusi miring, berbobot ekor berat, dan batas alami nol menggunakan transformasi data atau pencocokan distribusi non-normal sesuai ISO 22514-2.</p>
  <details>
  <summary><h3>A. Konsekuensi Memakai Rumus Normal pada Data Miring</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan seberapa besar bias estimasi ppm dan Cpk ketika asumsi normalitas dilanggar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tingkat risiko salah keputusan apabila distribusi miring dipaksa memakai rumus 3-sigma normal.</p>
  <h4>Poin bahasan</h4><p>Contoh pergeseran ekor panjang pada waktu tunggu, kekasaran permukaan, atau tingkat kebocoran; overestimation atau underestimation ppm cacat; mengapa Ppk tampak sangat bagus padahal cacat aktual tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemencengan (skewness g1) dan keruncingan berlebih (excess kurtosis g2); uji normalitas ISO 5479.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tampilkan histogram beserta kurva normal teoretis. 2. Jalankan uji formal normalitas (mis. Anderson–Darling atau Shapiro–Wilk) sesuai Bab 7 dan ISO 5479. 3. Bila nilai-p kurang dari 0,05 dan plot probabilitas menunjukkan pola lengkung jelas, hentikan penggunaan rumus normal baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data kebocoran katup sangat miring ke kanan dengan USL = 5,0 mL/mnt; rumus normal memberi Ppu = 1,80 (prediksi kurang dari 1 ppm), padahal 1,5% unit aktual melebihi 5,0 mL/mnt akibat ekor kanan panjang. Latihan: mengapa mengandalkan histogram saja tanpa uji Q-Q/probabilitas bisa keliru? (Kunci: jumlah bin yang buruk dapat menyembunyikan ekor panjang). (Sumber: ISO 5479:1997, Statistical interpretation of data — Tests for departure from the normal distribution).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian matematis statistik uji Anderson–Darling dirujuk ke buku 01 MATEMATIKA — Statistika.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan uji normalitas Bab 7 menuju dua jalur solusi pada Subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Menghapus titik data di ekor kanan sebagai outlier semata-mata agar uji normalitas lulus.</p>
  </details>
  <details>
  <summary><h3>B. Jalur 1: Transformasi Box–Cox dan Johnson</h3></summary>
  <p><strong>Catatan:</strong> Mengubah skala data non-normal positif atau campuran menjadi mendekati normal sebelum menghitung indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan dan memverifikasi hasil transformasi Box–Cox (untuk data positif) dan Johnson.</p>
  <h4>Poin bahasan</h4><p>Bentuk transformasi daya Box–Cox dengan parameter lambda; jenis keluarga Johnson (SU, SL, SB); kewajiban mentransformasi batas spesifikasi USL dan LSL dengan rumus yang identik; pengujian ulang normalitas pasca-transformasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Box–Cox: y = (x^lambda - 1) / lambda (jika lambda != 0); y = ln(x) (jika lambda = 0). Persyaratan: semua x lebih dari 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah seluruh data bernilai positif; jika ada nol atau negatif, pertimbangkan Johnson atau pergeseran lokasi terverifikasi. 2. Cari nilai lambda optimal yang meminimalkan simpangan kuadrat terhadap normalitas (mis. 0, -0,5, atau 0,5). 3. Transformasikan seluruh data DAN batas spesifikasi USL/LSL. 4. Uji ulang normalitas data hasil transformasi; bila lulus, hitung indeks di skala baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data kekasaran Ra positif miring ke kanan memiliki optimal lambda = 0 (logaritma natural). USL = 1,60 um ditransformasikan menjadi ln(1,60) = 0,470; bila y_bar = -0,10 dan s_y = 0,18, maka Ppu = (0,470 - (-0,10)) / (3 * 0,18) = 1,06. Latihan: apa yang terjadi jika lambda = 0,5? (Kunci: transformasi akar kuadrat). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Hindari melaporkan rata-rata skala transformasi kembali ke operator lantai produksi tanpa keterangan jelas.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif terhadap pencocokan distribusi langsung pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mentransformasi data x menjadi ln(x) tetapi lupa mentransformasi batas spesifikasi USL menjadi ln(USL).</p>
  </details>
  <details>
  <summary><h3>C. Jalur 2: Metode Persentil ISO 22514-2 (Weibull, Lognormal, Gamma)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung indeks kapabilitas berbasis kuantil distribusi tanpa mengubah skala fisik asli data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus indeks berbasis persentil X_0,135%, X_50%, dan X_99,865% sesuai standar ISO 22514-2.</p>
  <h4>Poin bahasan</h4><p>Mengapa ISO 22514-2:2017 menyarankan metode kuantil untuk data tak normal; pemilihan keluarga distribusi (Weibull, Lognormal, Gamma) melalui uji kecocokan; keunggulan tetap berada di satuan asli milimeter atau MPa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pp_non = (USL - LSL) / (X_99,865% - X_0,135%); Ppu_non = (USL - X_50%) / (X_99,865% - X_50%); Ppl_non = (X_50% - LSL) / (X_50% - X_0,135%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji kecocokan beberapa kandidat distribusi (Weibull, Lognormal, Gamma) terhadap data menggunakan plot probabilitas dan statistik goodness-of-fit. 2. Ekstrak kuantil X_0,135%, median X_50%, dan X_99,865% dari distribusi terpilih. 3. Hitung indeks kinerja berbasis jarak persentil. 4. Bandingkan proyeksi ppm ekor dengan data aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data gaya putus kawat dicocokkan dengan distribusi Weibull yang memberi X_0,135% = 795 MPa, median X_50% = 910 MPa, dan X_99,865% = 985 MPa. Untuk LSL = 800 MPa, maka Ppl_non = (910 - 800) / (910 - 795) = 110 / 115 = 0,96. Latihan: mengapa kuantil yang dipakai adalah 0,135% dan 99,865%? (Kunci: pada distribusi normal keduanya tepat berada di mu - 3*sigma dan mu + 3*sigma). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Detail estimasi parameter maksimum likelihood (MLE) Weibull dirujuk ke buku 01 MATEMATIKA — Statistika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi jalur transformasi (Subbab B) dengan metode standar internasional terkini.</p>
  <h4>Kesalahan umum</h4><p>Mengambil persentil 0,135% langsung dari data mentah kecil (N = 50) tanpa pencocokan distribusi model.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Distribusi Bimodal dan Campuran Proses</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa distribusi berpuncak ganda TIDAK boleh diselesaikan dengan transformasi Box–Cox maupun Weibull.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan stratifikasi sumber variasi untuk memisahkan distribusi campuran menjadi populasi homogen.</p>
  <h4>Poin bahasan</h4><p>Ciri histogram bimodal atau multimodal (dua rongga cetakan, dua shift, dua lot material); bahaya menyamarkan campuran mesin buruk dan mesin baik ke dalam satu indeks rata-rata; langkah stratifikasi sebelum analisis ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi campuran: f(x) = w_1 * f_1(x) + w_2 * f_2(x), di mana w_1 dan w_2 adalah proporsi sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati jumlah puncak pada histogram dan uji kecocokan. 2. Jika terlihat bimodal, pisahkan data berdasarkan faktor kategoris (mesin, rongga cetakan, operator, batch). 3. Periksa histogram masing-masing sub-populasi. 4. Hitung kapabilitas secara terpisah untuk setiap sumber yang berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan injeksi empat rongga menghasilkan histogram bimodal. Setelah distratifikasi per rongga, rongga 1–3 sangat normal dan terpusat (Cpk = 1,65), sementara rongga 4 bergeser +0,12 mm (Cpk = 0,55). Latihan: mengapa transformasi Box–Cox gagal memperbaiki data bimodal ini? (Kunci: transformasi monotonik tidak mampu menggabungkan dua puncak menjadi satu puncak). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Alat diagram stratifikasi visual lebih lanjut dibahas di Buku 58 (7 QC Tools).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas data awal (Bab 4–5) dengan keputusan pemisahan studi kapabilitas.</p>
  <h4>Kesalahan umum</h4><p>Memaksa perangkat lunak mencari distribusi terbaik dari satu dataset bimodal gabungan tanpa memeriksa label rongga atau shift.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Memilih Metode Analisis Data Tak Normal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur keputusan praktis ketika uji normalitas ditolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih secara tepat antara investigasi penyebab khusus, stratifikasi, transformasi, atau model persentil.</p>
  <h4>Poin bahasan</h4><p>Urutan prioritas: cek kesalahan ketik/outlier nyata → cek stabilitas waktu → cek stratifikasi bimodal → pilih transformasi atau distribusi fisik yang masuk akal secara rekayasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan: stabilitas (ya/tidak), bimodalitas (ya/tidak), domain data (positif/bebas).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi integritas data dan stabilitas peta kendali terlebih dahulu. 2. Jika ada dua puncak, lakukan stratifikasi dan ulangi dari langkah awal. 3. Jika satu puncak dan miring, uji kecocokan distribusi fisik yang sesuai (mis. Weibull untuk kekuatan/umur, Lognormal untuk kekasaran/kontaminan). 4. Laporkan metode, parameter model, dan nilai-p goodness-of-fit secara transparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: waktu siklus perakitan miring ke kanan karena sesekali terjadi kemacetan feeder. Bukan transformasi logaritma yang diperlukan pertama kali, melainkan memisahkan siklus macet (penyebab khusus) dari operasi normal. Latihan: kapan transformasi Box–Cox tidak dapat langsung digunakan? (Kunci: ketika dataset memuat nilai nol atau negatif). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Metode nonparametrik murni bootstrap tidak dibahas mendalam agar tetap selaras dengan tingkat pembaca praktis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 menuju standarisasi pelaporan kapabilitas pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih distribusi yang paling tinggi nilai Ppk-nya di daftar perangkat lunak tanpa mempertimbangkan logika fisika proses.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menyusun Laporan Analisis Kapabilitas yang Terpercaya</h2></summary>
<p><strong>Catatan:</strong> Merancang struktur laporan kapabilitas profesional yang lengkap, dapat diaudit, dan mudah dipahami manajemen maupun pelanggan.</p>
  <details>
  <summary><h3>A. Komponen Wajib Lembar Laporan Kapabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan elemen data minimum agar sebuah angka Cpk atau Ppk dapat dipertanggungjawabkan secara teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar isi wajib laporan kapabilitas sesuai praktik ISO 22514-2.</p>
  <h4>Poin bahasan</h4><p>Identitas komponen dan revisi gambar; nama/status mesin dan alat ukur (termasuk hasil MSA singkat); rentang tanggal dan jumlah sampel N beserta ukuran subgrup; uji stabilitas dan uji normalitas; estimasi titik beserta interval kepercayaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Metadata wajib: ID part, revisi spesifikasi, tipe spesifikasi, metode estimasi sigma, metode distribusi, dan interval kepercayaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan identitas teknis lengkap di kepala laporan. 2. Lampirkan grafik pendukung (run chart/peta kendali ringkas, histogram berspesifikasi, plot probabilitas normal). 3. Sajikan tabel angka utama (mean, sigma_within, sigma_overall, Cp/Cpk/Pp/Ppk, interval 95%). 4. Akhiri dengan kesimpulan status dan rencana tindakan terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan baut M10 mencantumkan revisi B, LSL = 800 MPa, N = 125 (25 subgrup x 5) selama 10 hari, Gage R&amp;R = 12% (Buku 29), uji Anderson–Darling p = 0,42, Ppl = 1,42 (LCB 95% = 1,24), serta aksi tindak lanjut. Latihan: elemen mana yang hilang jika laporan hanya berisi tangkapan layar histogram dan angka 'Cpk = 1,52'? (Kunci: identitas waktu, ukuran subgrup, bukti stabilitas, normalitas, MSA, dan interval kepercayaan). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Format formulir kontrak pelanggan spesifik (seperti format PPAP merek tertentu) tidak dicetak ulang penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan seluruh keluaran teknis Bab 5–14 ke satu format dokumen.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan grafik run chart dari laporan sehingga pembaca tidak dapat mengetahui apakah proses stabil atau sedang bergeser.</p>
  </details>
  <details>
  <summary><h3>B. Menyajikan Visualisasi yang Jujur dan Tidak Menyesatkan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan skala sumbu, lebar bin histogram, dan garis toleransi menampilkan realitas proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit grafik kapabilitas dari manipulasi visual seperti sumbu terpotong atau garis target yang hilang.</p>
  <h4>Poin bahasan</h4><p>Menampilkan garis LSL, Target, dan USL pada satu kanvas histogram; menjaga proporsi lebar bin seragam; menempatkan kurva jangka pendek (within) dan jangka panjang (overall) secara berbeda warna/garis.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva within (garis putus-putus, berbasis sigma_within) vs kurva overall (garis penuh, berbasis sigma_overall).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan batas sumbu mendatar mencakup minimal seluruh rentang dari LSL hingga USL beserta data terjauh. 2. Gunakan jumlah bin yang proporsional (mis. aturan Sturges atau akar N). 3. Beri legenda tegas untuk membedakan kurva within dan overall. 4. Tulis satuan ukuran pada sumbu mendatar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah histogram memperlihatkan puncak sangat rapi di dalam USL/LSL, namun setelah skala sumbu diperluas ternyata dua batang data berada jauh di luar batas atas. Latihan: mengapa kurva within terlihat lebih ramping dibanding kurva overall? (Kunci: sigma_within tidak memasukkan variasi antar-subgrup). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pedoman desain infografis korporasi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kualitas penyajian histogram dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan titik pengamatan di luar spesifikasi dengan memotong sumbu X tepat di garis LSL dan USL.</p>
  </details>
  <details>
  <summary><h3>C. Mengkomunikasikan Angka Statistik ke Manajemen dan Operator</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan indeks abstrak (Ppk, ppm, sigma) menjadi bahasa keputusan bisnis dan operasi lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan eksekutif dua kalimat untuk manajemen dan panduan tindak lanjut praktis untuk operator.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kebutuhan informasi: manajemen (risiko scrap, klaim pelanggan, biaya rework), insinyur (sumber variasi, stabilitas), dan operator (arah pergeseran setelan dan batas kendali).</p>
  <h4>Definisi &amp; notasi</h4><p>Translasi indeks: Ppk → perkiraan persentase cacat → estimasi jumlah unit rusak per 10.000 potong.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah indeks Ppk menjadi estimasi unit cacat per batch produksi (mis. per 10.000 unit). 2. Kaitkan dengan potensi biaya scrap atau pengerjaan ulang jika data biaya tersedia. 3. Nyatakan dalam satu kalimat tindakan jelas: apakah proses boleh berjalan, perlu penyesuaian setpoint, atau wajib ditahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daripada hanya melapor 'Ppk = 0,92', sampaikan 'Proses berisiko menghasilkan sekitar 5.800 komponen cacat per sejuta unit (58 unit per 10.000 produksi); tindakan segera adalah menggeser setpoint -0,02 mm menuju target'. Latihan: mengapa operator lebih terbantu oleh arah penyesuaian dan batas kerja daripada angka desimal Ppk? (Kunci: operator mengendalikan mesin melalui nilai fisik, bukan indeks tak bersatuan). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Analisis finansial Cost of Poor Quality (COPQ) menyeluruh dibahas pada Buku 55.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penerimaan hasil laporan pada tinjauan toleransi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membaca angka Cpk secara kaku sebagai skor ujian tanpa menerjemahkannya ke konsekuensi mutu fisik.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Asumsi, Pengecualian Data, dan Auditabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjamin transparansi ilmiah apabila terdapat titik data yang dikecualikan dari perhitungan kapabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis catatan pengecualian data (data exclusion log) yang dapat diaudit pihak ketiga.</p>
  <h4>Poin bahasan</h4><p>Aturan ketat dilarang membuang data tanpa penyebab khusus terdokumentasi (mis. pemadaman listrik, patah pahat); pencatatan indeks dengan dan tanpa outlier; penyimpanan data mentah terpisah dari lembar olahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Log pengecualian: nomor urut/waktu pengamatan, nilai pengukuran, bukti kejadian khusus, persetujuan peninjau.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai setiap titik ekstrem pada grafik waktu. 2. Investigasi catatan produksi untuk mencari bukti penyebab khusus fisik. 3. Bila bukti sah ditemukan, hitung dan laporkan indeks 'bersih' berdampingan dengan indeks 'mentah'. 4. Simpan berkas data mentah tanpa diedit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1 titik ekstrem bernilai 25,0 mm pada poros 20,0 mm disebabkan operator mencatat salah koma saat listrik padam; dicatat di log pengecualian dengan tanggal dan paraf supervisor. Latihan: bolehkah mengecualikan 3 data tertinggi semata-mata karena 'terlihat aneh secara statistik'? (Kunci: tidak, tanpa verifikasi penyebab fisik khusus). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Prosedur audit eksternal ISO 9001 klausul 9.2 tidak dibahas rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dokumentasi outlier Bab 8 dengan akuntabilitas pelaporan akhir.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris data cacat dari tabel sumber Excel sebelum menghitung ulang agar lolos target Ppk.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Umum Pelaporan yang Wajib Dicegah Auditor Mutu</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan pemeriksaan cepat bagi pembaca laporan sebelum menyetujui rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lima bendera merah (red flags) utama pada laporan kapabilitas pemasok.</p>
  <h4>Poin bahasan</h4><p>Lima red flags: sampel terlalu sedikit tanpa interval kepercayaan; tidak ada grafik urutan waktu; Cp/Cpk dilaporkan untuk data non-normal; ketiadaan status MSA; pencampuran multi-mesin/multi-rongga tanpa stratifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist red flags: N kurang dari 50, absen run chart, p normalitas kurang dari 0,05, absen %GRR, histogram multimodal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa jumlah sampel N dan keberadaan rentang waktu. 2. Cari grafik deret waktu dan uji normalitas. 3. Pastikan status sistem pengukuran (MSA) layak. 4. Periksa bentuk histogram terhadap kemungkinan bimodalitas sebelum menandatangani persetujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasok melampirkan laporan Ppk = 1,75 dengan N = 30 dalam 1 jam tanpa uji normalitas dan tanpa informasi MSA. Auditor mengembalikan laporan dengan status 'belum memadai' dan meminta ulang studi lintas shift. Latihan: red flag mana yang paling berbahaya bila menyangkut keselamatan komponen otomotif? (Kunci: semua saling terkait, tetapi menyembunyikan data tak normal atau tidak stabil berisiko meloloskan cacat nyata). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Pedoman audit internal pemasok secara menyeluruh berada pada domain manajemen mutu pemasok.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 menuju hubungan toleransi dan biaya pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui laporan PPAP hanya berdasarkan satu angka berwarna hijau tanpa memeriksa grafik dan asumsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menghubungkan Statistik Mutu dengan Toleransi Desain dan Biaya</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan interaksi antara lebar toleransi gambar teknik, variasi manufaktur aktual, dan keputusan rekayasa.</p>
  <details>
  <summary><h3>A. Konsep Variasi Alami vs Spesifikasi Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bahasa proses (variasi alami) dari bahasa desain/pelanggan (toleransi USL–LSL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa proses tidak mengenal batas spesifikasi sehingga keselarasan harus dicapai lewat pemantauan dan perbaikan.</p>
  <h4>Poin bahasan</h4><p>Mengapa batas toleransi pada gambar teknik tidak pernah memengaruhi sebaran alami mesin secara otomatis; bahaya pola pikir 'selama masih di dalam toleransi berarti sama bagusnya'; pengantar fungsi kehilangan mutu Taguchi.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar toleransi (Delta_T = USL - LSL) vs sebaran alami proses (6 * sigma).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot batas spesifikasi USL dan LSL secara terpisah dari batas variasi alami proses (mu +/- 3 sigma). 2. Evaluasi apakah sebaran alami jauh lebih sempit, sama lebar, atau lebih lebar daripada toleransi. 3. Identifikasi apakah penyimpangan berasal dari posisi (bias) atau lebar sebaran (variansi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua mesin memasok baut berdiameter 10,00 +/- 0,10 mm. Mesin A tersebar merata antara 9,91–10,09 mm (cacat nol, namun banyak komponen mendekati batas). Mesin B terkonsentrasi di 9,98–10,02 mm (presisi tinggi dan perakitan jauh lebih konsisten). Latihan: mengapa komponen Mesin B lebih disukai meski keduanya 100% lulus batas spesifikasi? (Kunci: variabilitas rendah menghasilkan kecocokan perakitan dan umur pakai yang lebih seragam). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan biaya penalti kuadratik penuh dan optimasi parameter DOE dibahas di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Cp/Cpk (Bab 10) dengan konsep nilai target desain.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua produk yang lolos inspeksi akhir memiliki kinerja lapangan yang identik.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Kemampuan Mesin (Cm dan Cmk) untuk Uji Awal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan studi kapabilitas mesin jangka pendek sekali jalan dari kapabilitas proses menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menggunakan Cm/Cmk saat menerima mesin baru atau setelah perbaikan besar.</p>
  <h4>Poin bahasan</h4><p>Kondisi uji mesin (satu operator, satu lot material, tanpa pergantian shift, n = 50 berturut-turut); rumus Cm/Cmk dengan sigma_overall sampel uji; ambang lebih tinggi (umumnya ≥ 1,67 atau ≥ 2,00) sebelum masuk produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Cm = (USL - LSL) / (6 * s_mesin); Cmk = min((USL - x_bar)/(3 * s_mesin), (x_bar - LSL)/(3 * s_mesin)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isolasi sumber variasi eksternal (gunakan satu batch material seragam dan operator berpengalaman). 2. Ambil minimal 50 potong berturut-turut. 3. Hitung s_mesin dan x_bar. 4. Hitung Cm dan Cmk dan bandingkan dengan target serah terima mesin (umumnya ≥ 1,67).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji serah terima mesin bubut CNC baru menghasilkan 50 poros berturut-turut dengan x_bar = 25,002 mm, s_mesin = 0,008 mm pada toleransi 25,00 +/- 0,05 mm. Maka Cm = 0,10 / 0,048 = 2,08 dan Cmk = 0,048 / 0,024 = 2,00. Latihan: mengapa target Cmk mesin baru harus lebih tinggi dari target Cpk produksi berjalan? (Kunci: produksi berjalan akan menerima tambahan variasi dari material, shift, suhu, dan keausan). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Standar pengujian akurasi geometrik mesin perkakas (ISO 230) tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menempatkan hierarki Cm/Cmk → Cp/Cpk → Pp/Ppk secara jelas.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil Cm/Cmk dari satu uji 50 potong untuk mengklaim kapabilitas proses jangka panjang sepanjang tahun.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Toleransi Terlalu Ketat terhadap Biaya Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi hubungan non-linier antara penyempitan toleransi dan lonjakan biaya manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan tim rekayasa perlu berdiskusi tentang kelonggaran toleransi non-kritis.</p>
  <h4>Poin bahasan</h4><p>Hubungan toleransi ketat → butuh proses sekunder (grinding, lapping) → turunnya Cp/Cpk → naiknya biaya inspeksi dan scrap; contoh diskusi rekayasa desain dan manufaktur (DFM).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep rasio kemampuan biaya: biaya relatif meningkat tajam saat toleransi dipersempit di bawah kemampuan alami mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi fitur dengan Cpk rendah berulang kali. 2. Konfirmasi apakah fitur tersebut bersifat kritis fungsional/keselamatan atau non-kritis. 3. Jika non-kritis dan toleransi diperkirakan terlalu ketat, ajukan tinjauan data Cp/Cpk aktual ke tim desain untuk evaluasi pelebaran toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang pemasangan braket kabel non-kritis diberi toleransi +/- 0,02 mm sehingga hanya menghasilkan Cpk = 0,60 dan butuh proses reaming ekstra. Setelah dikaji, toleransi dilonggarkan ke +/- 0,10 mm, menaikkan Cpk ke 3,00 tanpa mengganggu fungsi perakitan. Latihan: siapa yang berwenang menyetujui pelebaran toleransi? (Kunci: tim rekayasa desain produk dan pelanggan terkait). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan biaya siklus hidup penuh dan DFM rinci dibahas pada mata kuliah desain manufaktur.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan toleransi Bab 9.E menuju perbaikan sistematis.</p>
  <h4>Kesalahan umum</h4><p>Meminta toleransi 'seketat mungkin' untuk semua dimensi pada gambar teknik sebagai tindakan pencegahan.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir Kerugian Scrap dan Rework dari Sebaran Proses</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persentase ekor di luar batas spesifikasi menjadi estimasi volume barang rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi unit scrap dan rework dari probabilitas ekor atas dan bawah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan biaya unit di atas USL (sering kali bisa dirework, mis. poros kebesaran) vs unit di bawah LSL (sering kali scrap, mis. poros kekecilan); implikasi strategis menggeser rata-rata sedikit ke arah sisi rework hanya bila diizinkan secara desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya perkiraan = N_produksi * (p_atas * C_atas + p_bawah * C_bawah).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan probabilitas ekor atas p_atas dan ekor bawah p_bawah dari distribusi yang valid. 2. Estimasi biaya per unit untuk perbaikan/rework (C_rework) dan pembuangan/scrap (C_scrap). 3. Kalikan dengan volume produksi rencana untuk mendapat perkiraan kerugian mutu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 10.000 poros, jika biaya scrap Rp50.000/unit dan biaya bubut ulang (rework) Rp10.000/unit, laju ekor 1% di bawah LSL jauh lebih mahal (Rp5.000.000) dibanding 1% di atas USL (Rp1.000.000). Latihan: mengapa strategi menggeser target ini tidak boleh dilakukan tanpa izin desain pada komponen pasak presisi? (Kunci: dapat mengganggu fungsi perakitan dan melanggar ketentuan desain/pelanggan). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Akuntansi biaya mutu (PAF / COPQ) secara penuh menjadi cakupan Buku 55.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan ppm Bab 11.D dengan dampak operasional nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap biaya semua cacat di atas USL dan di bawah LSL selalu sama besar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Peran Statistik Mutu dalam Pengambilan Keputusan Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hierarki studi (Cm → Cp → Pp) dalam siklus hidup peluncuran produk manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kapan masing-masing indeks wajib dijalankan dari pengadaan mesin hingga produksi massal.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: uji terima mesin (Cm/Cmk); Tahap 2: validasi awal produksi (Pp/Ppk dengan N ≥ 100); Tahap 3: pemantauan rutin dan peningkatan (Cp/Cpk terhubung peta kendali).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan kematangan: Cm/Cmk (mesin) → Pp/Ppk (peluncuran awal) → Cp/Cpk + SPC (produksi rutin).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan jenis studi sesuai fase siklus hidup lini produksi. 2. Jangan memakai indeks jangka pendek untuk mengklaim stabilitas jangka panjang. 3. Perbarui studi kapabilitas setiap terjadi perubahan signifikan (4M: Man, Machine, Material, Method).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah pindah lokasi pabrik dan ganti pemasok baja, perusahaan wajib menjalankan ulang studi Ppk meskipun lini lama sebelumnya memiliki Ppk = 1,80. Latihan: kondisi apa saja yang memicu pengulangan studi kapabilitas wajib? (Kunci: penggantian mesin/tooling besar, ganti pemasok material utama, perubahan desain/toleransi, atau perbaikan proses mayor). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Dokumen manajemen proyek peluncuran produk (APQP) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 menuju integrasi dengan SPC dan MSA pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai hasil studi kapabilitas dari tiga tahun lalu untuk meloloskan pengiriman setelah pergantian cetakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Integrasi dengan Sistem Pengukuran (MSA) dan Peta Kendali (SPC)</h2></summary>
<p><strong>Catatan:</strong> Menegaskan ketergantungan statistik kapabilitas terhadap kelayakan alat ukur (Buku 29) dan kestabilan proses (Buku 54).</p>
  <details>
  <summary><h3>A. Pengaruh Kesalahan Pengukuran terhadap Indeks Kapabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif bagaimana variansi alat ukur menggembungkan simpangan baku pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara variansi sejati proses, variansi pengukuran, dan variansi total yang terukur.</p>
  <h4>Poin bahasan</h4><p>Rumus penjumlahan variansi: sigma_obs^2 = sigma_proses^2 + sigma_ukur^2; bagaimana %GRR tinggi menurunkan Cp/Cpk secara semu atau gagal mendeteksi unit cacat; prasyarat kelayakan MSA sebelum studi kapabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_obs = sqrt(sigma_proses^2 + sigma_GRR^2); %GRR = (6 * sigma_GRR) / (USL - LSL) * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa hasil studi Gage R&amp;R (%GRR dan ndc) sebelum memulai pengumpulan data kapabilitas. 2. Pastikan %GRR kurang dari 10% (ideal) atau minimal kurang dari 30% dengan pertimbangan batas toleransi dan ndc ≥ 5. 3. Jika %GRR lebih dari 30%, perbaiki sistem pengukuran terlebih dahulu sebelum mengestimasi Cpk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika proses sebenarnya memiliki sigma_proses = 0,020 mm dan alat ukur memiliki sigma_GRR = 0,015 mm, maka sigma_obs = sqrt(0,0004 + 0,000225) = 0,025 mm—artinya lebar sebaran tampak 25% lebih besar dan Cp turun dari 1,67 menjadi 1,33 hanya karena alat ukur. Latihan: jika toleransi 0,20 mm dan sigma_GRR = 0,015 mm, berapa %GRR-nya? (Kunci: 6 * 0,015 / 0,20 = 45%, sehingga tidak layak). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Prosedur rinci pelaksanaan Gage R&amp;R ANOVA, bias, stabilitas, dan linearitas sepenuhnya berada pada Buku 29 (MSA).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan prasyarat data Bab 4 dengan integritas seluruh metrik Bab 10–14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Cpk rendah selalu disebabkan mesin rusak padahal alat ukurnya yang tidak mampu membaca toleransi.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Peta Kendali (SPC) Wajib Mendahului Kapabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa indeks Cp/Cpk hanya sah secara prediktif apabila proses berada dalam kendali statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko menghitung Cp/Cpk pada proses yang tidak stabil (out-of-control).</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara fungsi peta kendali (memantau stabilitas terhadap waktu) dan kapabilitas (membandingkan terhadap spesifikasi); mengapa data berpola tren atau lonjakan membuat estimasi distribusi tidak berlaku untuk masa depan.</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas proses = tidak ada sinyal penyebab khusus pada peta kendali (dibahas lengkap pada Buku 54).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot data studi kapabilitas dalam urutan waktu pada peta kendali yang sesuai (mis. X-bar/R atau I-MR). 2. Periksa adanya titik di luar batas kendali atau pola non-acak. 3. Jika ditemukan penyebab khusus, stabilkan proses terlebih dahulu baru hitung ulang kapabilitas yang sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu lini mengalami tren naik konstan akibat keausan pahat. Nilai Pp terhitung 0,85, namun nilai ini tidak dapat memprediksi laju cacat minggu depan karena rata-rata terus bergerak. Latihan: apa yang terjadi jika sebuah perusahaan langsung menghitung Cpk tanpa melihat grafik deret waktu? (Kunci: tidak mampu membedakan proses stabil bervariasi lebar dari proses presisi yang sedang melenceng). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan jenis peta kendali (X-bar/R, X-bar/S, p, np, c, u) dan aturan Western Electric/Nelson sepenuhnya dibahas pada Buku 54.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan eksplisit dari Buku 53 menuju Buku 54.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan estimasi ppm masa depan dari proses yang jelas menunjukkan pola pergeseran tajam di grafik waktu.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Cp dan Ppk Bersama Peta Kendali Secara Rutin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan siklus kendali mutu terpadu antara pemantauan harian dan evaluasi kapabilitas berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang ritme peninjauan bulanan/kuartalan antara sinyal SPC harian dan tren kapabilitas.</p>
  <h4>Poin bahasan</h4><p>Pemantauan harian/shift menggunakan peta kendali (Buku 54) → rangkuman periodik menggunakan Pp/Ppk dan Cp/Cpk → pemicu proyek perbaikan terstruktur DMAIC (Buku 55).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus mutu: Ukur (MSA) → Kendalikan (SPC) → Nilai (Kapabilitas) → Perbaiki (DMAIC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan peta kendali secara waktu-nyata untuk menangkap penyimpangan seketika. 2. Di akhir minggu atau bulan, rekap data stabil ke dalam perhitungan Cp/Cpk dan Pp/Ppk. 3. Bila Ppk turun di bawah ambang sasaran, buka proyek perbaikan formal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini permesinan mempertahankan X-bar/R hijau selama satu bulan dengan Pp = 1,45 dan Ppk = 1,40. Bulan berikutnya Ppk turun menjadi 1,18 karena variasi baru antar-batch material; tinjauan bulanan memicu evaluasi pemasok. Latihan: urutan mana yang benar: ukur → kendalikan → nilai kapabilitas, atau nilai kapabilitas dulu baru cek alat ukur? (Kunci: ukur (MSA) → kendalikan (SPC) → nilai kapabilitas). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Tata kelola proyek DMAIC, charter, dan peran belt dibahas lengkap pada Buku 55.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan peta posisi Buku 53 di dalam rumpun Pengendalian Mutu dan Six Sigma.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ulang Ppk setiap kali satu buah sampel baru keluar tanpa menjaga kontrol proses melalui peta kendali.</p>
  </details>
  <details>
  <summary><h3>D. Batas Integrasi: Kapan Harus Berpindah ke Buku 54, Buku 29, atau Buku 55</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan rujukan cepat bagi pembaca ketika masalah di lapangan melampaui cakupan Buku 53.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi buku pendamping yang tepat sesuai jenis kendala mutu di pabrik.</p>
  <h4>Poin bahasan</h4><p>Alat ukur diragukan → Buku 29 (MSA); butuh aturan deteksi sinyal tren/pergeseran → Buku 54 (SPC); butuh manajemen proyek lintas fungsi &amp; DPMO → Buku 55 (DMAIC); butuh 7 QC tools/diagram fishbone → Buku 58; butuh teori probabilitas/uji formal → 01 MATEMATIKA.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta ekosistem buku rumpun Pengendalian Mutu dan Six Sigma.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Klasifikasikan kendala utama: sistem ukur, stabilitas waktu, perbaikan terstruktur, atau metode visual. 2. Gunakan rujukan buku terkait agar tidak mengulang atau memaksakan alat yang salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang insinyur bingung menentukan apakah lonjakan 7 titik berturut-turut di atas rata-rata pada mesin cetak harus dihentikan atau tidak. Pertanyaan ini dirujuk ke aturan run peta kendali pada Buku 54. Latihan: jika ditemukan perbedaan besar antar dua operator saat membaca mikrometer, buku mana yang menjadi rujukan? (Kunci: Buku 29 — MSA). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan kembali batas cakupan lintas buku tanpa mengambil alih materi buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan studi kasus integratif pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah ketidakkonsistenan operator mikrometer hanya dengan mengubah metode distribusi kapabilitas.</p>
  </details>
  <details>
  <summary><h3>E. Simulasi Alur Terpadu Satu Siklus Evaluasi Mutu</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keterkaitan MSA, SPC, dan kapabilitas dalam satu alur kerja lima langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan tinjauan kesiapan mutu sebelum rilis produksi sebuah fitur kritis baru.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: verifikasi gambar/spesifikasi; Langkah 2: verifikasi %GRR (Buku 29); Langkah 3: kumpulkan data terurut waktu &amp; cek stabilitas (Buku 54); Langkah 4: uji normalitas &amp; outlier (Bab 5 &amp; 9); Langkah 5: hitung &amp; laporkan indeks dengan interval kepercayaan (Bab 10–15).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan gerbang kelulusan studi mutu: Spesifikasi → MSA → Stabilitas → Distribusi → Indeks &amp; CI.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jangan melangkah ke tahap berikutnya jika gerbang sebelumnya belum terpenuhi. 2. Catat hasil setiap gerbang dalam satu lembar ringkasan tunggal untuk mempermudah audit pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum merilis poros transmisi baru, tim memverifikasi %GRR = 8%, peta I-MR terkendali selama 100 unit, uji Anderson–Darling p = 0,31, dan Ppk = 1,55 (LCB 95% = 1,35). Produk lulus penuh. Latihan: bila %GRR gagal (38%), apakah tahap 3–5 tetap dilanjutkan? (Kunci: tidak, perbaiki sistem ukur terlebih dahulu). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen PPAP kontraktual lengkap pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebagai pengantar langsung ke studi kasus menyeluruh Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan perhitungan Cpk terlebih dahulu baru kemudian mengecek apakah proses stabil atau alat ukurnya layak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Menyeluruh dan Daftar Periksa Praktisi</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh konsep distribusi, normalitas, outlier, spesifikasi, indeks, interval kepercayaan, dan pelaporan dalam studi kasus industri serta checklist akhir.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Proses Normal Terpusat vs Off-Center (Poros Bubut CNC)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan alur penuh analisis kapabilitas pada dimensi diameter luar poros transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Cp, Cpk, Pp, Ppk, interval kepercayaan, serta estimasi ppm dari satu kasus permesinan lengkap.</p>
  <h4>Poin bahasan</h4><p>Konteks LSL = 24,95 mm, USL = 25,05 mm; N = 125 (25 subgrup x 5); data lulus normalitas (p = 0,48) dan stabil; evaluasi offset dan rekomendasi pengaturan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan data kasus: x_bar = 25,015 mm, R-bar = 0,031 mm (d2 = 2,326), sigma_overall = 0,0145 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung sigma_within = 0,031 / 2,326 = 0,0133 mm. 2. Hitung Cp = 0,10 / (6 * 0,0133) = 1,25. 3. Hitung Cpu = 0,035 / 0,0399 = 0,88 dan Cpl = 0,065 / 0,0399 = 1,63 sehingga Cpk = 0,88. 4. Hitung Pp = 0,10 / (6 * 0,0145) = 1,15 dan Ppk = 0,035 / 0,0435 = 0,80. 5. Rekomendasikan koreksi offset -0,015 mm ke target 25,000 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil proyeksi: setelah offset dikoreksi ke 25,000 mm tanpa mengubah mesin, Cpk melonjak dari 0,88 ke 1,25 dan Ppk dari 0,80 ke 1,15, memangkas risiko cacat ekor kanan drastis. Latihan: berapa lebar sigma_within maksimum agar Cp mencapai 1,33 pada toleransi 0,10 mm? (Kunci: 0,10 / (6 * 1,33) = 0,0125 mm). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan kompensasi pahat CNC secara mekanis berada pada domain teknik pemesinan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh materi Bab 10, 11, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Mengusulkan perbaikan variansi mahal padahal offset -0,015 mm langsung menyelesaikan separuh lebih masalah.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Data Tidak Normal Satu Sisi (Kekasaran Permukaan Grinding)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode transformasi/persentil pada data batas alami nol dengan distribusi miring ke kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil indeks normal yang keliru dengan hasil metode ISO 22514-2 (Lognormal/Box–Cox).</p>
  <h4>Poin bahasan</h4><p>Konteks USL = 0,80 um (tanpa LSL); N = 100; uji normalitas gagal (p kurang dari 0,005), distribusi Lognormal cocok (p = 0,52); perbandingan prediksi ppm.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantil Lognormal: X_50% = 0,42 um, X_99,865% = 0,76 um; hasil normal keliru memberi Ppu = 1,42 vs metode kuantil Ppu_non.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tolak metode normal karena p kurang dari 0,005 dan batas fisik nol membuat data miring ke kanan. 2. Uji kecocokan Lognormal dan pastikan nilai-p memadai. 3. Ekstrak X_50% dan X_99,865%. 4. Hitung Ppu_non = (0,80 - 0,42) / (0,76 - 0,42) = 0,38 / 0,34 = 1,12. 5. Bandingkan proyeksi cacat ekor kanan dengan observasi aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan normal lama menyatakan proses lulus sangat aman (1,42), tetapi metode persentil Lognormal mengungkap batas margin aktual jauh lebih tipis (1,12) sehingga memerlukan penjadwalan ulang pembalutan batu gerinda (dressing). Latihan: mengapa LSL tidak dipakai pada studi kekasaran permukaan ini? (Kunci: karena spesifikasi hanya menetapkan kekasaran maksimum USL). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Optimasi parameter pemotongan gerinda dirujuk ke bidang teknik manufaktur.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan materi Bab 9, 13, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Tetap melaporkan Ppu normal 1,42 meski plot probabilitas jelas melengkung tajam.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Deteksi Distribusi Bimodal pada Cetakan Multi-Rongga</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penyelamatan studi kapabilitas melalui stratifikasi sederhana sebelum menyimpulkan mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dua populasi tersembunyi dalam dataset gabungan komponen plastik.</p>
  <h4>Poin bahasan</h4><p>Konteks lebar klip LSL = 14,80 mm, USL = 15,20 mm; dataset gabungan N = 200 terlihat gagal (Ppk = 0,72) dengan histogram berpuncak ganda; pemisahan rongga A dan B mengungkap sumber cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rongga A (n = 100): mean = 15,00 mm, s = 0,035 mm; Rongga B (n = 100): mean = 15,12 mm, s = 0,038 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa histogram gabungan dan deteksi pola bimodal. 2. Pisahkan data berdasarkan nomor rongga cetakan. 3. Hitung ulang indeks per rongga: Rongga A Ppk = 0,20 / 0,105 = 1,90; Rongga B Ppu = 0,08 / 0,114 = 0,70. 4. Fokuskan tindakan perbaikan hanya pada dimensi inti rongga B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alih-alih merombak total proses injeksi karena Ppk gabungan 0,72, tim cukup memperbaiki dimensi baja rongga B sebesar -0,12 mm untuk mengangkat kinerja seluruh lot ke Ppk lebih dari 1,70. Latihan: mengapa rata-rata gabungan 15,06 mm menipu pembaca? (Kunci: ia tidak mewakili baik rongga A maupun rongga B secara akurat). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan laju pendinginan cetakan berada pada bidang manufaktur polimer.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan materi Bab 4, 6, dan 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung indeks kapabilitas tunggal pada dataset gabungan lintas rongga cetakan.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa Akhir Praktisi Sebelum Merilis Keputusan Mutu</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 10 poin audit mandiri yang ringkas untuk setiap studi statistik mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi kelengkapan teknis studi kapabilitas dari data mentah hingga kesimpulan manajemen.</p>
  <h4>Poin bahasan</h4><p>Sepuluh poin pemeriksaan: spesifikasi &amp; revisi terbaru; kelayakan MSA (%GRR); ukuran sampel &amp; cakupan waktu; pengelompokan subgrup rasional; audit outlier berbukti; uji stabilitas (SPC); uji normalitas &amp; bimodalitas; pemilihan indeks tepat (Cp/Cpk/Pp/Ppk atau kuantil); interval kepercayaan; komunikasi tindakan konkret.</p>
  <h4>Definisi &amp; notasi</h4><p>Status kelulusan audit mandiri: 10/10 lengkap untuk klaim resmi pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Centang setiap butir checklist secara berurutan pada berkas laporan. 2. Bila ada satu butir yang belum terpenuhi, tulis keterbatasannya secara eksplisit alih-alih menutupinya. 3. Lampirkan checklist ini sebagai halaman pengesahan internal sebelum pengiriman laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum mengirim PPAP ke pelanggan otomotif, insinyur mutu mencentang 10 poin dan menemukan bahwa poin 'interval kepercayaan' belum tercantum; ia menambahkan LCB 95% agar laporan tahan audit. Latihan: butir mana yang menjadi syarat mutlak sebelum semua rumus statistik dijalankan? (Kunci: spesifikasi terbaru, kelayakan MSA, dan validitas data mentah). (Sumber: ISO 22514-2:2017, Statistical methods in process management — Capability and performance — Part 2).</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti audit sistem manajemen mutu ISO 9001 atau IATF 16949 penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian pembelajaran praktis Buku 53.</p>
  <h4>Kesalahan umum</h4><p>Menganggap checklist ini hanya formalitas administratif tanpa benar-benar memeriksa grafik dan angka.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan Langkah Lanjut ke Peta Kendali dan Six Sigma</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca mempraktikkan statistik kapabilitas secara berkesinambungan dan melangkah ke buku lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan roadmap penguasaan lanjutan dalam rumpun Pengendalian Mutu dan Six Sigma.</p>
  <h4>Poin bahasan</h4><p>Ringkasan kompetensi inti yang telah dikuasai (distribusi, normalitas, outlier, spesifikasi, Cp/Cpk/Pp/Ppk, non-normal, interval kepercayaan); jembatan langsung ke Buku 54 (Peta Kendali SPC) dan Buku 55 (Six Sigma DMAIC).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan seri bacaan: Buku 29 (MSA) → Buku 53 (Statistik &amp; Kapabilitas) → Buku 54 (Peta Kendali SPC) → Buku 55 (DMAIC Six Sigma).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan checklist Bab 18.D pada minimal satu karakteristik produk nyata di tempat kerja. 2. Lanjutkan ke Buku 54 untuk membangun pemantauan waktu-nyata dengan peta kendali. 3. Gunakan Buku 55 saat perlu memimpin proyek peningkatan mutu lintas fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh rencana penerapan: minggu 1 audit kelayakan alat ukur dan kumpulkan N = 125 data; minggu 2 buat histogram, uji normalitas, dan hitung indeks; minggu 3 laporkan hasil dengan interval kepercayaan serta siapkan peta kendali dari Buku 54. Latihan: sebutkan perbedaan utama fokus Buku 53 dibanding Buku 54. (Kunci: Buku 53 menilai kesesuaian distribusi terhadap batas spesifikasi; Buku 54 memantau sinyal stabilitas terhadap waktu). (Sumber: NIST/SEMATECH e-Handbook of Statistical Methods (pembaruan 2022), Ch. 6: Process or Product Monitoring and Control).</p>
  <h4>Batas Cakupan</h4><p>Mengakhiri cakupan Buku 53 tanpa mencampuradukkan topik peta kendali mendalam atau proyek DMAIC.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul transisi resmi ke buku-buku lanjutan di rumpun yang sama.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada perhitungan angka kapabilitas sekali waktu tanpa melanjutkan ke pengendalian proses berkelanjutan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>ISO 22514-2:2017. <em>Statistical methods in process management — Capability and performance — Part 2: Process capability and performance of time-dependent process models</em>. Geneva: International Organization for Standardization. Tersedia di: https://cdn.standards.iteh.ai/samples/71617/8152123015e24ae0bf029028cbb8d796/ISO-22514-2-2017.pdf</li>
  <li>ISO 22514-2:2013. <em>Statistical methods in process management — Capability and performance — Part 2: Process capability and performance of time-dependent process models</em> (referensi perbandingan historis). Tersedia di: https://cdn.standards.iteh.ai/samples/46530/052ca2b3befa4c05ab257dbb8678a2da/ISO-22514-2-2013.pdf</li>
  <li>ISO 5479:1997. <em>Statistical interpretation of data — Tests for departure from the normal distribution</em>. Geneva: International Organization for Standardization. Tersedia di: https://cdn.standards.iteh.ai/samples/22506/873ec69ca1b84b4e82191f9721696a9c/ISO-5479-1997.pdf</li>
  <li>NIST/SEMATECH. <em>e-Handbook of Statistical Methods — Chapter 6: Process or Product Monitoring and Control</em>. National Institute of Standards and Technology (diperbarui 27 April 2022). Tersedia di: https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm</li>
</ul>

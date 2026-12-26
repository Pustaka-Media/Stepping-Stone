<h1>Standar dan Data: IEC 60300, ISO 14224, dan OREDA</h1>

<p><strong>Identitas Blueprint:</strong> Bidang 02. TEKNIK MESIN — Cabang 05. Rekayasa Terapan dan Keandalan — Rumpun Teknik Keandalan — Blueprint Buku 10.</p>
<p><strong>Tujuan Buku:</strong> Membekali insinyur keandalan, perancang sistem RAM, dan pengelola pemeliharaan dengan panduan terpadu menerapkan tata kelola dependability <strong>IEC 60300</strong> (khususnya IEC 60300-1:2024 dan IEC 60300-3-2:2004), taksonomi dan kualitas data peralatan <strong>ISO 14224:2016</strong>, serta cara membaca dan membandingkan data generik lapangan dari <strong>OREDA Handbook (6th ed., 2015)</strong> secara akurat.</p>
<p><strong>Pembaca Sasaran &amp; Prasyarat:</strong> Insinyur keandalan, insinyur pemeliharaan/aset, konsultan RAM, dan mahasiswa teknik mesin tingkat akhir. Prasyarat meliputi pemahaman dasar MTBF, laju kegagalan, dan konsep pemeliharaan.</p>
<p><strong>Batas Cakupan Seri:</strong> Buku 10 berfokus pada standar manajemen, taksonomi aset, struktur data kegagalan/perawatan, dan pembacaan sumber data generik. Pemodelan RBD/Markov/RAM berada pada Buku 07, pertumbuhan keandalan TAAF/Crow-AMSAA berada pada Buku 08, tata kelola tiket FRACAS berada pada Buku 09, dan konfigurasi penuh RCM/CMMS berada pada Buku 20. Tidak menyalin tabel angka berhak cipta penuh dari standar berbayar.</p>
<p><strong>Struktur:</strong> 18 bab, 91 subbab (5 subbab pada Bab 1–17; 6 subbab pada Bab 18), masing-masing dilengkapi Brief 7 label wajib dan 1 label opsional <em>Kesalahan umum</em>.</p>

<h2>Daftar Bab Buku 10</h2>

<details>
<summary><h2>Bab 1: Peta Standar Keandalan dan Ekosistem Data Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi saling melengkapi antara kerangka manajemen IEC 60300, standar taksonomi ISO 14224, dan basis data OREDA.</p>
  <details>
  <summary><h3>A. Mengapa standar data keandalan menentukan mutu keputusan rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Memahami risiko menggunakan angka laju gagal tanpa definisi dan batas peralatan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan posisi data sebagai fondasi model RAM, FMEA, dan RCM (ISO 14224, 2016, §1).</p>
  <h4>Poin bahasan</h4><p>Dua pabrik yang menghitung MTBF pompa dengan definisi batas berbeda (satu memasukkan seal luar, satu tidak) akan menghasilkan angka yang mustahil dibandingkan secara adil.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Reliability language</em>; konsistensi batas; keterbandingan lintas pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan satu standar bahasa kegagalan sebelum membangun basis data. 2. Sepakati definisi batas tiap kelas peralatan. 3. Pastikan seluruh tim mencatat kegagalan, waktu operasi, dan perbaikan memakai struktur seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa batas seragam, laju gagal kompresor pabrik A tampak 2× lebih tinggi dari pabrik B padahal hanya karena pabrik A ikut menghitung alarm instrumen luar. Latihan: Mengapa kualitas data disebut sebagai investasi jangka panjang dalam ISO 14224?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan statistik parametrik lanjutan berada pada Bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan hubungan IEC 60300, ISO 14224, dan OREDA pada subbab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan angka MTBF dari tiga pabrik berbeda tanpa mengecek kesamaan definisi batas.</p>
  </details>
  <details>
  <summary><h3>B. Peran berbeda namun komplementer: IEC 60300, ISO 14224, dan OREDA</h3></summary>
  <p><strong>Catatan:</strong> Memilih standar tepat sasaran sesuai pertanyaan bisnis atau teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan standar manajemen (IEC 60300), format data (ISO 14224), dan sumber angka generik (OREDA) (IEC 60300-1, 2024, §1; ISO 14224, 2016, §1).</p>
  <h4>Poin bahasan</h4><p>IEC 60300 memandu tata kelola dependability sepanjang siklus hidup; ISO 14224 membakukan format pencatatan dan pertukaran data peralatan; OREDA menyediakan nilai statistik generik lapangan lepas pantai dan darat.</p>
  <h4>Definisi &amp; notasi</h4><p>IEC 60300-1:2024; ISO 14224:2016; OREDA Handbook (2015).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rujuk seri IEC 60300 saat merancang program dan persyaratan manajemen. 2. Terapkan ISO 14224 saat merancang kolom CMMS/FRACAS. 3. Gunakan OREDA sebagai angka awal ketika data pabrik sendiri belum mencukupi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk studi RAM pabrik petrokimia baru, tim menetapkan kerangka IEC 60300-1, memakai taksonomi ISO 14224 untuk daftar aset, lalu mengisi angka laju gagal awal dari OREDA (2015). Latihan: Standar mana yang Anda buka saat ingin menyusun kode mode gagal pompa sentrifugal?</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin seluruh tabel angka hak cipta OREDA maupun isi standar berbayar IEC/ISO.</p>
  <h4>Keterkaitan</h4><p>Membuka pembahasan rinci seri IEC 60300 di Bab 2–3.</p>
  <h4>Kesalahan umum</h4><p>Mengira ISO 14224 berisi tabel angka laju kegagalan siap pakai seperti OREDA.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan keandalan generik (OREDA) versus data spesifik pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan data lokal sudah cukup kuat menggantikan data buku pegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan dan keterbatasan data generik industri dibanding data historis internal.</p>
  <h4>Poin bahasan</h4><p>Data generik sangat berharga di tahap desain awal saat belum ada jam operasi sendiri; begitu pabrik sudah beroperasi bertahun-tahun, data lokal yang bersih selalu lebih mencerminkan kondisi lingkungan nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Data generik (<em>generic data</em>); data spesifik situs; transisi pembaruan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dengan data generik OREDA pada fase studi kelayakan dan konsep. 2. Kumpulkan data lokal menggunakan format ISO 14224 sejak hari pertama operasi. 3. Ganti atau perbarui angka awal memakai data lokal bila populasi dan jam pakai sudah memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pompa air laut panas memakai angka generik λ = 25 per 10⁶ jam saat desain awal; setelah 3 tahun operasi lokal (200.000 jam armada, 8 gagal), laju gagal nyata terukur 40 per 10⁶ jam sehingga perencanaan suku cadang segera disesuaikan. Latihan: Apa bahaya jika data generik tidak pernah diperbarui oleh pengalaman lokal?</p>
  <h4>Batas Cakupan</h4><p>Metode pembaruan Bayesian formal dibahas pada bidang Statistika lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan batas pemakaian data generik di Bab 12 (ISO 14224, 2016, §1; IEC 60300-1, 2024, §1).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata angka industri lepas pantai tanpa mengoreksi perbedaan lingkungan darat.</p>
  </details>
  <details>
  <summary><h3>D. Istilah dasar dependability dalam ekosistem IEC</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan definisi reliability, availability, maintainability, dan supportability.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merujuk kosakata internasional IEC 60050-192:2015 sebagai jembatan seluruh seri IEC 60300 (IEC 60300-1, 2024, §2).</p>
  <h4>Poin bahasan</h4><p>Di dalam standar IEC, istilah <em>dependability</em> adalah payung besar yang mencakup keandalan (<em>reliability</em>), ketersediaan (<em>availability</em>), keterawatan (<em>maintainability</em>), dan dukungan perawatan (<em>supportability</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Dependability</em>; RAMS; MTBF; MTTF; METBF; MDT.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan istilah MTBF/METBF untuk sistem yang dapat diperbaiki. 2. Gunakan MTTF hanya untuk komponen sekali pakai yang dibuang saat rusak. 3. Pisahkan waktu perbaikan aktif (MART) dari total waktu henti logistik (MDT).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika perbaikan mekanis pompa hanya memakan 4 jam (MART) namun menunggu suku cadang memakan 20 jam, total waktu henti (MDT) adalah 24 jam — membedakan keduanya menghindari salah arah perbaikan. Latihan: Kapan istilah MTTF lebih tepat daripada MTBF?</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat seluruh kamus IEC 60050-192.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 10 dengan Buku 07 (Availability &amp; RAM).</p>
  <h4>Kesalahan umum</h4><p>Menulis MTBF untuk sekring sekali pakai atau mencampur waktu tunggu gudang ke dalam MTTR teknis.</p>
  </details>
  <details>
  <summary><h3>E. Alur siklus umpan balik data keandalan sepanjang umur aset</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana data operasi kembali memperkuat desain generasi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan siklus: Operasi → Pengumpulan Data (ISO 14224) → Analisis → Keputusan Desain/RCM → Kinerja Baru (ISO 14224, 2016, Gambar 1).</p>
  <h4>Poin bahasan</h4><p>Data bukan sekadar arsip kepatuhan; manfaat utamanya terwujud ketika analisisnya mengubah spesifikasi tender mesin baru, interval perawatan, dan jumlah stok suku cadang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Feedback loop</em>; nilai bisnis data; keputusan berbasis bukti.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan keputusan apa yang ingin didukung sebelum mulai mengumpulkan kolom data. 2. Tinjau ringkasan tren setiap kuartal bersama tim operasi dan rekayasa. 3. Tutup lingkaran dengan memperbarui standar desain atau jadwal PM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengumpulkan 3.000 baris catatan pompa namun tidak pernah menyimpulkannya menjadi rekomendasi pengadaan baru membuang seluruh biaya pencatatan. Latihan: Sebutkan 3 keputusan praktis di pabrik yang langsung terbantu oleh data ISO 14224 bersih.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola tiket harian FRACAS berada pada Blueprint Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar ekosistem sebelum membedah seri IEC 60300 (Bab 2–3).</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan puluhan atribut data tambahan yang tidak pernah dipakai oleh satu pun analisis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kerangka Manajemen Dependability IEC 60300-1:2024</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas edisi terbaru standar induk manajemen dependability untuk menyelaraskan target teknis dengan tujuan bisnis.</p>
  <details>
  <summary><h3>A. Evolusi IEC 60300-1 dari edisi 2014 ke edisi ke-4 (2024)</h3></summary>
  <p><strong>Catatan:</strong> Memahami pembaruan fokus bisnis, perangkat lunak, data, dan risiko siklus hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ruang lingkup luas IEC 60300-1:2024 mencakup hardware, software, data, proses, dan personel (IEC 60300-1, 2024, §1).</p>
  <h4>Poin bahasan</h4><p>Edisi ke-4 (Juni 2024) menegaskan bahwa dependability bukan hanya urusan keandalan mekanis, melainkan mencakup layanan, data, faktor manusia, dan keterkaitan langsung dengan nilai finansial organisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>IEC 60300-1:2024 (Edisi 4); elemen sistem menyeluruh; nilai siklus hidup.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi pemangku kepentingan utama dan harapan kinerja sistem mereka. 2. Petakan elemen non-fisik (data, prosedur, software) berdampingan dengan mesin. 3. Terjemahkan target dependability ke indikator bisnis terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kompresor otomatis modern, edisi 2024 menuntut pengelolaan keandalan tidak hanya untuk blok mekanis tetapi juga jaringan sensor, firmware kontroler, dan kompetensi teknisi jaga. Latihan: Sebutkan 2 elemen baru yang ditekankan IEC 60300-1:2024 dibanding sekadar keandalan mekanis.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perbandingan klausul per klausul secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menjadi payung bagi panduan aplikasi seri 3 di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tetap merujuk edisi lama 2014 dalam dokumen spesifikasi tender baru tanpa mengecek revisi 2024.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan tujuan dependability berbasis perspektif bisnis dan risiko</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan target teknis ke keselamatan, kontinuitas layanan, dan biaya siklus hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun sasaran terukur menggunakan kerangka strategis IEC 60300-1 (2024, §4).</p>
  <h4>Poin bahasan</h4><p>Target availability 99,5% sangat mahal dibanding 98,0%; IEC 60300-1 mendorong organisasi menyeimbangkan investasi keandalan terhadap dampak kerugian finansial dan keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Dependability objective</em>; <em>business risk</em>; kompromi biaya–kinerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kaji konsekuensi downtime, keselamatan, dan regulasi pada sistem sasaran. 2. Tetapkan target RAM proporsional (misalnya 99,5% untuk unit utama berisiko tinggi vs 95% untuk utilitas non-kritis). 3. Sahkan target bersama pimpinan operasi dan keuangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan target ketersediaan sistem pemanas cadangan dari 95% ke 99,5% memakan tambahan USD 120.000 padahal kerugian downtime-nya hanya USD 2.000/tahun — keputusan rasional tetap memilih 95%. Latihan: Siapa saja 3 pemangku kepentingan yang wajib sepakat atas target dependability?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail LCC finansial dirujuk ke cabang Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke tata kelola aktivitas teknis siklus hidup (2C).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target seragam 'ketersediaan 99,9%' untuk seluruh peralatan tanpa memandang kekritisan.</p>
  </details>
  <details>
  <summary><h3>C. Aktivitas teknis dependability sepanjang fase siklus hidup aset</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pekerjaan wajib dari konsep, desain, produksi, operasi, hingga pensiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan aktivitas IEC 60300-1:2024 (identifikasi risiko, analisis, verifikasi, perawatan, perbaikan berkelanjutan).</p>
  <h4>Poin bahasan</h4><p>Keandalan paling murah dibentuk pada tahap konsep dan desain; pada tahap operasi, fokus bergeser ke perawatan efektif, pengumpulan data, dan penyesuaian berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus hidup aset; aktivitas teknis; tinjauan bertahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada fase konsep/desain: lakukan identifikasi bahaya, FMEA, dan alokasi target. 2. Pada fase produksi/uji: jalankan verifikasi dan TAAF/FRACAS. 3. Pada fase operasi: kumpulkan data ISO 14224 dan optimalkan strategi perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menerapkan analisis FMEA dan alokasi suku cadang sejak fase desain awal memangkas biaya perubahan hingga 10× dibanding menunggu mesin terpasang di lapangan. Latihan: Aktivitas utama apa yang mendominasi fase operasi dibandingkan fase desain?</p>
  <h4>Batas Cakupan</h4><p>Metode rinci TAAF/FRACAS berada di Blueprint Buku 08 dan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan IEC 60300-1 ke panduan aplikasi spesifik IEC 60300-3 (Bab 3) (IEC 60300-1, 2024, §1–§4).</p>
  <h4>Kesalahan umum</h4><p>Hanya memikirkan program keandalan pada tahun pertama saat mesin masih berstatus garansi.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi bukti, evaluasi kinerja, dan peningkatan berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Membangun keterlacakan keputusan teknis agar siap diaudit dan terus membaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan siklus rencana–laksana–evaluasi–perbaiki untuk tata kelola dependability (IEC 60300-1, 2024).</p>
  <h4>Poin bahasan</h4><p>Bukti terukur (laporan analisis, data lapangan, notulen tinjauan) membentuk kasus jaminan keandalan (<em>dependability case</em>) yang objektif bagi manajemen dan regulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi kinerja; <em>dependability case</em>; peningkatan berkelanjutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dokumentasikan asumsi desain, sumber data, dan batas analisis di tiap laporan. 2. Bandingkan kinerja operasi aktual terhadap target awal tiap tahun. 3. Perbarui prosedur internal apabila ditemukan kesenjangan berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tinjauan tahunan membuktikan asumsi MTBF awal pompa terlalu optimistis sebesar 30%, memicu revisi prosedur seleksi vendor dan pembaruan buku panduan desain internal. Latihan: Mengapa pencatatan asumsi analisis sama pentingnya dengan angka hasil akhir?</p>
  <h4>Batas Cakupan</h4><p>Detail standar <em>dependability case</em> dirujuk ke IEC 62741.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kesiapan dokumentasi untuk audit proyek Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hasil akhir perhitungan RAM tanpa mencantumkan asumsi maupun sumber datanya.</p>
  </details>
  <details>
  <summary><h3>E. Menyesuaikan (tailoring) IEC 60300-1 untuk proyek skala kecil dan besar</h3></summary>
  <p><strong>Catatan:</strong> Mencegah birokrasi berlebih saat menerapkan standar internasional di perusahaan menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan cakupan dan dokumen sesuai tingkat kekritisan, kebaruan teknologi, dan risiko.</p>
  <h4>Poin bahasan</h4><p>IEC 60300-1 bersifat panduan bukan hukum kaku; proyek modifikasi kecil cukup memakai ringkasan risiko 2 halaman, sedangkan kilang baru memerlukan program penuh lintas tahun.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tailoring</em>; proporsionalitas risiko; cakupan minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nilai tiga faktor: konsekuensi keselamatan, kerugian finansial, dan tingkat kebaruan desain. 2. Pilih hanya aktivitas teknis yang relevan dengan profil risiko tersebut. 3. Catat alasan pemilihan dan pengecualian secara transparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek penggantian motor sejenis berdaya sama tidak membutuhkan analisis RBD sistem penuh, cukup pengecekan kompatibilitas beban dan daftar suku cadang. Latihan: Faktor apa yang wajib membuat suatu proyek kecil tetap menjalani kajian ketat?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan klausul hukum perjanjian kerja sama proyek.</p>
  <h4>Keterkaitan</h4><p>Menutup standar induk sebelum masuk rincian seri aplikasi IEC 60300-3 (Bab 3) (IEC 60300-1, 2024, §1–§4).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan seluruh templat proyek kilang besar ke atas pekerjaan perbaikan pompa kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Panduan Aplikasi Seri IEC 60300-3 (Fokus Bagian 3-2 dan Pendukung)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan bagian-bagian kunci seri aplikasi IEC 60300-3 yang paling sering dirujuk insinyur teknik mesin.</p>
  <details>
  <summary><h3>A. Navigasi cepat seri IEC 60300-3 untuk praktisi keandalan mesin</h3></summary>
  <p><strong>Catatan:</strong> Menemukan panduan aplikasi yang tepat tanpa tersesat di puluhan kode IEC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan panduan inti: 3-2 (data lapangan), 3-4 (persyaratan), 3-10 (keterawatan), 3-11 (RCM), dan 3-14 (dukungan) (IEC 60300-3-2, 2004, §2).</p>
  <h4>Poin bahasan</h4><p>Mengetahui peta singkat ini menghemat banyak jam pencarian ketika tim harus menyusun spesifikasi proyek, rencana perawatan, atau kamus pengumpulan data.</p>
  <h4>Definisi &amp; notasi</h4><p>IEC 60300-3-2; 3-4; 3-10; 3-11 (RCM); 3-14 (supportability).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buka 3-4 saat merumuskan target keandalan kontrak baru. 2. Buka 3-2 saat merancang pengumpulan data lapangan. 3. Buka 3-11 untuk metode RCM dan 3-10/3-14 untuk keterawatan serta logistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menyusun panduan pengumpulan data garansi dari pelanggan, rujukan tepatnya adalah IEC 60300-3-2 bukan 3-11. Latihan: Pasangkan kebutuhan 'menulis syarat keterawatan mesin' dengan nomor bagian IEC 60300-3 yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak meringkas penuh isi setiap buku standar IEC yang terpisah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan IEC 60300-1 (Bab 2) ke panduan data spesifik (3B–3E).</p>
  <h4>Kesalahan umum</h4><p>Mengutip nomor 'IEC 60300' secara umum tanpa menyebut nomor bagiannya (-1, -3-2, -3-11).</p>
  </details>
  <details>
  <summary><h3>B. Intisari IEC 60300-3-2: tujuan dan skema pengumpulan data lapangan</h3></summary>
  <p><strong>Catatan:</strong> Memahami sasaran jangka pendek dan jangka panjang pengumpulan pengalaman lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan cepat (RCA, stok darurat) dan tujuan strategis (LCC, uji masa depan, kontrak) (IEC 60300-3-2, 2004, §5).</p>
  <h4>Poin bahasan</h4><p>Standar ini menekankan bahwa pengumpulan data lapangan harus selalu memberi umpan balik bagi desain, perencanaan perawatan, optimasi suku cadang, dan pembuktian kontrak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Return of experience</em>; sasaran jangka pendek vs panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan sasaran utama pengguna data (desain, perawatan, atau komersial). 2. Rancang kolom pengumpulan tepat sesuai sasaran tersebut. 3. Pastikan pihak pemasok dan pengguna menyepakati peran masing-masing dalam kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tujuan jangka pendek memakai data lapangan untuk menyesuaikan stok seal cabang; tujuan jangka panjang memakainya untuk menulis ulang spesifikasi pengadaan pompa 3 tahun mendatang. Latihan: Mengapa IEC 60300-3-2 berlaku lintas hubungan pemasok–pengguna?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola harian tiket FRACAS dibahas di Blueprint Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menjadi pendamping konseptual langsung bagi struktur data ISO 14224 (Bab 4–8).</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan data lapangan tanpa menyepakati siapa pihak yang bertanggung jawab menganalisisnya.</p>
  </details>
  <details>
  <summary><h3>C. Keterkaitan IEC 60300-3-4 dalam merumuskan spesifikasi persyaratan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar angka target keandalan yang ditulis di tender realistis dan teruji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan panduan spesifikasi dependability untuk menyusun metrik, lingkungan, dan kriteria penerimaan.</p>
  <h4>Poin bahasan</h4><p>Persyaratan keandalan yang lemah menghasilkan sengketa saat serah terima proyek; IEC 60300-3-4 membantu menyamakan ekspektasi antara pemilik aset dan kontraktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi dependability; kriteria penerimaan; kondisi operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan batas sistem dan fungsi wajibnya. 2. Nyatakan kondisi lingkungan dan beban acuan secara angka. 3. Tentukan bagaimana kepatuhan akan diverifikasi (data historis, analisis, atau uji).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spesifikasi mewajibkan ketersediaan operasional ≥ 98,5% per tahun pada jam kerja 8.000 jam dengan asumsi pasokan suku cadang kritis siap di lokasi. Latihan: Mengapa asumsi dukungan logistik ikut ditulis di persyaratan ketersediaan?</p>
  <h4>Batas Cakupan</h4><p>Detail perjanjian FAT/SAT berada pada Blueprint Buku 09 Bab 9.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kesiapan kontrak pengadaan pada Bab 15 (IEC 60300-3-2, 2004, §2–§5).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target ketersediaan operasional tinggi tanpa membatasi waktu tunggu logistik eksternal.</p>
  </details>
  <details>
  <summary><h3>D. Sinergi IEC 60300-3-10 (maintainability) dan 3-14 (supportability)</h3></summary>
  <p><strong>Catatan:</strong> Memahami standar pendukung waktu perbaikan dan kesiapan logistik perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan parameter desain keterawatan (MTTR/MART) dengan dukungan suku cadang serta alat kerja.</p>
  <h4>Poin bahasan</h4><p>Edisi pembaruan IEC 60300-3-14 (2024) dan 3-10 (2025) menegaskan bahwa ketersediaan tinggi butuh dua kaki: mesin yang mudah diperbaiki dan sistem logistik yang siap.</p>
  <h4>Definisi &amp; notasi</h4><p>Maintainability; supportability; MART; logistik perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi waktu bongkar pasang dan akses baut sejak desain (3-10). 2. Petakan ketersediaan suku cadang, alat khusus, dan dokumentasi servis (3-14). 3. Ukur keduanya melalui catatan perawatan ISO 14224.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengurangi waktu ganti seal dari 8 jam menjadi 2 jam lewat desain <em>cartridge seal</em> memberi kenaikan ketersediaan yang sama besarnya dengan menaikkan MTBF secara drastis. Latihan: Sebutkan 2 faktor supportability yang memperpanjang downtime di lokasi terpencil.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan optimasi stok suku cadang lengkap berada pada Blueprint Buku 07.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencatatan kategori data perawatan pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung target ketersediaan hanya dari MTBF mesin sambil mengabaikan waktu akses perbaikan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan keterkaitan antara IEC 60300-3-2 dan ISO 14224</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan panduan umum lintas industri IEC dengan skema rinci peralatan ISO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan cukup memakai IEC 60300-3-2 dan kapan wajib menurunkan kode ISO 14224.</p>
  <h4>Poin bahasan</h4><p>IEC 60300-3-2 bersifat generik untuk semua industri (termasuk listrik dan otomasi); ISO 14224 memberi kamus taksonomi fisik rinci khusus peralatan proses, migas, dan petrokimia yang sangat mudah diadaptasi ke manufaktur umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Generik vs spesifik kelas peralatan; adaptasi manufaktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan prinsip pengumpulan dan kerja sama dari IEC 60300-3-2. 2. Adopsi hierarki aset, batas peralatan, dan kode mode gagal dari ISO 14224. 3. Sesuaikan daftar kelas peralatan agar cocok dengan pabrik Anda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik makanan atau semen dapat memakai prinsip IEC 60300-3-2 sambil meminjam kode mode gagal pompa, kompresor, dan motor listrik dari ISO 14224. Latihan: Mengapa adaptasi ISO 14224 lebih hemat waktu dibanding membuat taksonomi baru dari nol?</p>
  <h4>Batas Cakupan</h4><p>Struktur penuh 9 level taksonomi ISO 14224 dibahas mulai Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup blok IEC sebelum masuk mendalam ke ISO 14224 (Bab 4–8) (IEC 60300-3-2, 2004, §2–§5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap standar ISO 14224 tidak bisa diadaptasi untuk industri manufaktur di luar migas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengantar dan Hierarki Taksonomi ISO 14224:2016</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur 9 level hierarki aset agar setiap kegagalan tercatat tepat pada posisi yang benar di dalam pabrik.</p>
  <details>
  <summary><h3>A. Tujuan dan cakupan utama ISO 14224:2016</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa standar industri migas ini menjadi acuan emas data mesin global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tiga kategori data inti: peralatan, kegagalan, dan perawatan (ISO 14224, 2016, §1 &amp; §9).</p>
  <h4>Poin bahasan</h4><p>ISO 14224 lahir dari kebutuhan pertukaran data yang seragam antara operator fasilitas, pembuat peralatan (OEM), dan kontraktor agar pengalaman gagal satu pihak bermanfaat bagi seluruh industri.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Equipment data</em>; <em>failure data</em>; <em>maintenance data</em>; pertukaran RM data.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan standar untuk seluruh unit berputar, statis, listrik, instrumen, dan keselamatan. 2. Catat ketiga kategori data secara terpisah namun terhubung lewat ID peralatan. 3. Jaga format ekspor seragam agar mudah dipertukarkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu catatan kegagalan pompa selalu menunjuk ke data induk pompa (daya, fluida, RPM), data kejadian gagal (mode, mekanisme, penyebab), dan data perawatan (aksi, jam kerja, downtime). Latihan: Sebutkan 3 pihak yang diuntungkan dari standardisasi format ISO 14224.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin Lampiran A kelas peralatan 130 halaman.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke rincian 9 level hierarki taksonomi pada subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat data perbaikan tanpa menghubungkannya dengan atribut spesifikasi mesin.</p>
  </details>
  <details>
  <summary><h3>B. Memahami 9 level hierarki taksonomi peralatan (Level 1 hingga 9)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan pabrik, sistem, unit peralatan, hingga komponen terkecil secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan Level 1–5 (konteks penggunaan) dan Level 6–9 (struktur peralatan) (ISO 14224, 2016, §6 &amp; Tabel 3).</p>
  <h4>Poin bahasan</h4><p>Level 1–5 menjelaskan industri, kategori bisnis, instalasi, pabrik, dan sistem; Level 6 adalah unit peralatan (mis. pompa), Level 7 subunit (mis. sistem pelumasan/seal), Level 8 komponen/maintainable item (mis. bantalan), dan Level 9 bagian terkecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Level 6 (<em>Equipment Unit</em>); Level 7 (<em>Subunit</em>); Level 8 (<em>Maintainable Item</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan setiap tag aset di CMMS berada pada level yang benar (Level 6 sebagai induk pelaporan). 2. Hubungkan kode kegagalan pada subunit (Level 7) dan item yang diganti (Level 8). 3. Hindari mencatat kerusakan satu seal sebagai kerusakan baru di level pabrik tanpa induk Level 6.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa P-101 adalah Level 6; unit seal mekanis adalah Level 7; cincin karbon seal adalah Level 8 — penempatan konsisten memudahkan penjumlahan total gagal pompa maupun seal di seluruh fasilitas. Latihan: Tempatkan 'katup buang tekanan', 'kilang minyak', dan 'bantalan bola' ke level 1–9 yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penomoran sistem tag P&amp;ID khusus perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penentuan batas peralatan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencampur level 6 (pompa utuh) dan level 8 (baut kecil) sejajar dalam satu daftar daftar aset datar.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Level 6 (Equipment Unit) menjadi titik tumpu pengumpulan data</h3></summary>
  <p><strong>Catatan:</strong> Menjamin hitungan populasi dan jam operasi tetap sebanding antar-pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi alasan pengumpulan statistik laju gagal standar berjangkar pada unit peralatan.</p>
  <h4>Poin bahasan</h4><p>Jumlah pompa utuh sangat mudah dihitung dan dibandingkan lintas fasilitas; sebaliknya menghitung ratusan ribu baut kecil per pabrik terlalu mahal dan tidak sebanding.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Equipment class</em>; populasi unit; perbandingan lintas situs.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan seluruh peralatan utama pada Level 6 dengan kelas baku ISO 14224 (mis. PU = pompa, CO = kompresor, GT = turbin gas). 2. Lacak penambahan, perpindahan, dan pensiun unit pada Level 6. 3. Hitung laju gagal utama per unit Level 6 per 10⁶ jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengetahui fasilitas memiliki tepat 48 unit kelas Pompa (PU) memungkinkan penghitungan jam paparan armada tahunan secara akurat dan perbandingan langsung terhadap data OREDA. Latihan: Apa dampak jika dua pompa dipasang paralel tetapi dicatat sebagai satu tag Level 6?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan daftar seluruh 30+ kelas peralatan Lampiran A.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemetaan batas (<em>boundary diagram</em>) pada Bab 5 (ISO 14224, 2016, §6).</p>
  <h4>Kesalahan umum</h4><p>Membuat satu tag aset tunggal untuk gabungan 'motor + kopling + pompa + panel + pipa'.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan hierarki fungsi versus hierarki lokasi fisik</h3></summary>
  <p><strong>Catatan:</strong> Menghindari hilangnya riwayat keandalan saat sebuah mesin dipindahkan ke rak lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan <em>functional location</em> (posisi operasi) dari <em>equipment ID</em> (unit fisik bernomor seri).</p>
  <h4>Poin bahasan</h4><p>Jika pompa #A rusak lalu dilepas dan dipasang ke lini #2, riwayat keandalannya harus mengikuti unit fisik #A sementara catatan stres lingkungannya tercatat pada posisi lokasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Functional location</em>; <em>equipment ID</em>; pertukaran unit (<em>rotable</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri ID lokasi tetap untuk setiap posisi instalasi mesin. 2. Beri ID peralatan unik tetap mengikuti nomor seri barang fisik. 3. Saat unit cadangan ditukar masuk, perbarui tautan antara ID unit dan ID lokasi di CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melacak riwayat nomor seri pompa rotasi mengungkap unit #PU-09 selalu rusak cepat di mana pun dipasang (masalah unit), bukan lokasi lini #2 yang bermasalah. Latihan: Kapan kegagalan lebih tepat diselidiki di level lokasi daripada level nomor seri unit?</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi teknis tabel relasional CMMS berada pada Blueprint Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi pengumpulan data armada multi-unit (ISO 14224, 2016, §6).</p>
  <h4>Kesalahan umum</h4><p>Menempel riwayat perbaikan unit baru di atas catatan unit lama yang sudah dicabut.</p>
  </details>
  <details>
  <summary><h3>E. Adaptasi praktis hierarki ISO 14224 untuk pabrik non-migas</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kekuatan standar global ini pada manufaktur umum, energi, dan pangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan Level 1–5 ke konteks pabrik sendiri sambil mempertahankan struktur Level 6–8.</p>
  <h4>Poin bahasan</h4><p>Anda cukup mengganti Level 1–2 (misalnya dari 'Migas–Upstream' menjadi 'Otomotif–Pengecoran'), sementara konsep Level 6 (mesin), Level 7 (subsistem), dan Level 8 (komponen ganti) tetap 100% berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Adaptasi sektoral; struktur 6–8 universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan nama pabrik, gedung, dan lini ke Level 3–5. 2. Tetapkan mesin utama (CNC, konveyor, kompresor, boiler) sebagai Level 6. 3. Gunakan pembagian Level 7–8 yang konsisten untuk melacak komponen cepat aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik tekstil mengadaptasi ISO 14224 dengan Level 4 = Gedung Tenun, Level 5 = Lini 2, Level 6 = Mesin Tenun, Level 7 = Sistem Penggerak, dan Level 8 = Sabuk/Bantalan. Latihan: Susun contoh hierarki 6–8 untuk sebuah kompresor udara pabrik manufaktur.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah kode resmi ISO untuk pelaporan ke basis data migas internasional.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar hierarki menuju definisi batas peralatan (Bab 5) (ISO 14224, 2016, §6).</p>
  <h4>Kesalahan umum</h4><p>Menolak seluruh ISO 14224 hanya karena judul depannya menyebut industri minyak dan gas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Batas Peralatan (Boundary) dan Atribut Induk ISO 14224</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan aturan menentukan apa yang termasuk 'di dalam' dan 'di luar' suatu mesin agar angka kegagalan tidak terhitung ganda.</p>
  <details>
  <summary><h3>A. Mengapa diagram batas peralatan wajib digambar sebelum pengumpulan data</h3></summary>
  <p><strong>Catatan:</strong> Mencegah satu kerusakan katup luar dihitung merusak dua mesin bertetangga sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan garis batas fisik termasuk antarmuka utilitas, kontrol, dan pelumasan (ISO 14224, 2016, §8.1).</p>
  <h4>Poin bahasan</h4><p>Ketika sensor tekanan di pipa penghubung rusak, apakah itu kegagalan pompa, kegagalan pipa, atau kegagalan sistem instrumen? Diagram batas menjawab pertanyaan itu tanpa perdebatan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Equipment boundary</em>; antarmuka masuk/keluar; kepemilikan gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar kotak batas mengelilingi unit Level 6 yang dianalisis. 2. Cantumkan secara tegas daftar subunit yang masuk ke dalam kotak (misalnya motor penggerak ikut pompa atau terpisah). 3. Dokumentasikan titik potong flens, kabel, dan saluran udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurut batas baku pompa ISO 14224, casing, impeler, poros, bantalan, dan seal berada di dalam batas, sedangkan motor penggerak listrik dan pipa eksternal berada di luar batas kotak pompa (dilacak di kelas tersendiri). Latihan: Di mana batas yang tepat untuk sebuah kopling penghubung motor–pompa?</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin seluruh diagram batas 30 kelas peralatan Lampiran A.</p>
  <h4>Keterkaitan</h4><p>Menjamin kesepadanan data internal dengan nilai OREDA (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menghitung kegagalan satu kabel daya luar sekaligus sebagai kerusakan motor dan kerusakan pompa.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan batas analisis RAM internal vs batas baku OREDA</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan perlu membandingkan 'apel dengan apel' saat memakai angka referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan cakupan komponen di dalam kotak batas internal terhadap kotak batas buku OREDA.</p>
  <h4>Poin bahasan</h4><p>Bila data OREDA memasukkan sistem pelumasan dan instrumen lokal ke dalam satu angka laju gagal kompresor, memakai angka itu sekaligus menambahkan lagi laju gagal sistem pelumasan terpisah akan menghasilkan hitungan ganda.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Double counting</em>; penyesuaian batas; pencocokan OREDA.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buka gambar batas pada bab kelas peralatan OREDA sebelum mengambil angkanya. 2. Cek apakah penggerak (driver), panel kontrol, dan sistem bantu masuk atau tidak. 3. Sesuaikan daftar blok RBD agar tidak ada komponen terhitung dua kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasukkan angka laju gagal pompa OREDA yang sudah mencakup unit penggerak lalu tetap menambahkan blok motor listrik terpisah di model RAM menyebabkan kesalahan estimasi dua kali lipat pada bagian penggerak. Latihan: Apa langkah koreksi teraman bila batas data internal berbeda sedikit dari OREDA?</p>
  <h4>Batas Cakupan</h4><p>Model blok RBD rinci berada pada Blueprint Buku 07.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata cara pemakaian data OREDA pada Bab 9–10 (ISO 14224, 2016, §8.1–§8.3).</p>
  <h4>Kesalahan umum</h4><p>Menyalin angka laju gagal dari tabel OREDA tanpa pernah membuka halaman gambar batasnya.</p>
  </details>
  <details>
  <summary><h3>C. Atribut induk peralatan (equipment attributes) yang wajib disimpan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan konteks teknis yang menjelaskan perbedaan keandalan dua mesin sekelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan atribut umum (pabrikan, daya, tahun) dan atribut spesifik kelas (fluida, RPM, tekanan) (ISO 14224, 2016, §9.4).</p>
  <h4>Poin bahasan</h4><p>Mencatat laju gagal pompa tanpa tahu apakah ia memompa air bersih atau lumpur asam membuat data kehilangan nilai prediktif bagi proyek masa depan.</p>
  <h4>Definisi &amp; notasi</h4><p>Atribut umum; atribut spesifik kelas; data desain vs operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat minimal 5 atribut umum (pabrikan, model, tahun pasang, daya, mode operasi aktif/siaga). 2. Tambahkan 4–6 atribut penentu stres (jenis fluida, tekanan kerja, suhu, kecepatan putar). 3. Perbarui atribut bila mesin dimodifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengelompokkan data pompa berdasarkan atribut 'fluida: air laut vs air tawar' langsung mengungkap laju gagal pompa air laut 2,8× lebih tinggi karena korosi. Latihan: Sebutkan 3 atribut spesifik paling berpengaruh bagi umur bantalan kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan daftar seluruh kolom lembar data mekanis OEM.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan stratifikasi data pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan ratusan kolom kosong dari manual pabrik sambil melewatkan jenis fluida kerja.</p>
  </details>
  <details>
  <summary><h3>D. Mengelola mode operasi: kontinu, intermiten, dan siaga (standby)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan jenis paparan (jam jalan vs jumlah start) cocok dengan tugas mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menandai status operasi tiap unit agar perhitungan laju gagal tidak terdistorsi.</p>
  <h4>Poin bahasan</h4><p>Pompa pemadam kebakaran hanya berjalan beberapa jam per tahun tetapi tetap bisa gagal saat diuji nyala; menilainya hanya memakai jam operasi akan menghasilkan angka laju gagal aneh.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Continuous</em>; <em>intermittent</em>; <em>standby</em>; <em>failure on demand</em> (PFD).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai setiap unit sebagai kontinu, intermiten, atau siaga di data induk. 2. Gunakan laju per 10⁶ jam operasi untuk unit kontinu. 3. Gunakan probabilitas gagal saat diminta (per 1.000 start/permintaan) untuk unit siaga darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup darurat yang gagal 2 kali dari 500 kali uji fungsi memiliki probabilitas gagal per permintaan PFD = 0,004 — jauh lebih bermakna daripada membaginya dengan jam kalender. Latihan: Mengapa pompa cadangan <em>standby</em> sering gagal tepat saat tombol start ditekan?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lengkap sistem keselamatan berpermintaan rendah (SIL) berada pada Blueprint Buku 07.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke aturan garis waktu dan pencatatan downtime pada subbab 5E (ISO 14224, 2016, §8.1–§8.3).</p>
  <h4>Kesalahan umum</h4><p>Membagi kegagalan katup darurat dengan 8.760 jam kalender lalu menyebutnya laju gagal operasi.</p>
  </details>
  <details>
  <summary><h3>E. Aturan garis waktu ISO 14224: total time, operating time, dan downtime</h3></summary>
  <p><strong>Catatan:</strong> Menyusun definisi waktu baku agar MTBF, MTTR, dan availability dapat dihitung konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan waktu operasi aktif, waktu henti terencana, dan waktu henti tak terencana (ISO 14224, 2016, §8.3).</p>
  <h4>Poin bahasan</h4><p>Satu garis waktu jelas menghapus perdebatan lama tentang apakah jam libur pabrik, tunggu izin kerja, atau perawatan terjadwal masuk ke penyebut perhitungan keandalan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Surveillance period</em>; <em>operating time</em>; <em>planned vs unplanned downtime</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan periode pengamatan total (<em>surveillance time</em>, biasanya 8.760 jam/tahun). 2. Pisahkan waktu henti terencana (PM terjadwal, <em>turnaround</em>) dari henti tak terencana (rusak). 3. Catat secara terpisah waktu tunggu suku cadang dari waktu perbaikan aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 1 tahun (8.760 jam), pompa beroperasi 7.900 jam, berhenti terencana 400 jam, siaga 380 jam, dan berhenti rusak 80 jam; perhitungan laju gagal memakai penyebut 7.900 jam operasi aktif (atau 8.760 jam untuk laju kalender). Latihan: Kapan waktu kalender (<em>calendar time</em>) lebih berguna daripada jam operasi aktif?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ketersediaan inherent/achieved/operational dirujuk ke Blueprint Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menutup penyiapan struktur aset sebelum masuk ke inti kode kegagalan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencampur 400 jam perawatan tahunan terencana ke dalam jam kerusakan tak terduga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kode Mode, Mekanisme, dan Penyebab Kegagalan (ISO 14224)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguasai aturan terpenting ISO 14224: memisahkan secara tegas apa yang tampak gagal, bagaimana fisik rusaknya, dan mengapa itu terjadi.</p>
  <details>
  <summary><h3>A. Memisahkan Failure Mode, Failure Mechanism, dan Failure Cause</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan pencampuran konsep paling umum dalam laporan pemeliharaan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan logis: Gejala tampak (Mode) → Proses fisik/kimia (Mekanisme) → Pemicu akar (Penyebab) (ISO 14224, 2016, §9.5).</p>
  <h4>Poin bahasan</h4><p>Mode menjawab 'apa yang dilihat operator' (mis. bocor luar); Mekanisme menjawab 'kerusakan fisik apa yang terjadi' (mis. korosi/aus); Penyebab menjawab 'mengapa mekanisme itu timbul' (mis. salah material/kurang pelumas).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Failure Mode</em>; <em>Failure Mechanism</em>; <em>Failure Cause</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isi Mode berdasarkan pengamatan awal operator saat trip (jangan menunggu bongkar). 2. Isi Mekanisme setelah teknisi memeriksa komponen fisik rusak. 3. Isi Penyebab setelah tim selesai menyelidiki faktor desain, operasi, atau perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa berhenti → Mode: <code>ELU</code> (<em>external leakage – utility/process</em>) atau <code>FTS</code> (<em>fail to start</em>); Mekanisme: <code>2.2</code> (<em>corrosion</em>) atau <code>2.3</code> (<em>wear</em>); Penyebab: <code>3.2</code> (<em>inadequate lubrication</em>). Latihan: Pisahkan Mode, Mekanisme, dan Penyebab untuk kejadian 'poros kipas patah karena getaran resonansi'.</p>
  <h4>Batas Cakupan</h4><p>Teknik laboratorium membuktikan mekanisme fisik berada pada Blueprint Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penulisan kamus kode pada FRACAS (Blueprint Buku 09).</p>
  <h4>Kesalahan umum</h4><p>Menulis kalimat penyebab seperti 'korosi' ke dalam kolom Mode Kegagalan.</p>
  </details>
  <details>
  <summary><h3>B. Memahami kode mode kegagalan normatif per kelas peralatan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan daftar singkat kode 3 huruf yang tajam dan seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kode mode umum ISO 14224 seperti FTS, FTO, FTC, ELP, ELU, VIB, OHE, AIR (ISO 14224, 2016, Lampiran B).</p>
  <h4>Poin bahasan</h4><p>Setiap kelas peralatan memiliki daftar mode gagal khas (mis. katup punya <em>fail to close</em>, pompa punya <em>external leakage</em>), sehingga jumlah pilihan di menu dropdown tetap ringkas 10–18 kode.</p>
  <h4>Definisi &amp; notasi</h4><p>FTS (<em>fail to start</em>); FTC (<em>fail to close</em>); ELP/ELU (<em>external leakage</em>); OHE (<em>overheating</em>); VIB (<em>vibration</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan daftar kode normatif ISO 14224 yang cocok untuk tiap kelas aset di pabrik. 2. Batasi menu pilihan teknisi hanya pada daftar pendek per kelas itu. 3. Wajibkan pemilihan satu mode dominan utama per kejadian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai kode <code>FTS</code> seragam untuk seluruh mesin yang gagal hidup saat start membuat tim langsung melihat seberapa besar masalah start-up lintas pabrik tanpa salah eja. Latihan: Kode mana lebih tepat untuk pompa bocor fluida proses keluar dari rumah seal?</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin seluruh tabel kode Lampiran B berhalaman panjang.</p>
  <h4>Keterkaitan</h4><p>Mempermudah analisis perbandingan langsung ke tabel OREDA Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan puluhan pilihan kode tidak relevan pada menu pompa sehingga teknisi bingung memilih.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi tingkat keparahan: Critical, Degraded, dan Incipient</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kerusakan melumpuhkan produksi dari gejala awal ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tiga definisi keparahan baku ISO 14224 &amp; OREDA (ISO 14224, 2016, §3).</p>
  <h4>Poin bahasan</h4><p><em>Critical</em> menyebabkan penghentian mendadak atau hilangnya fungsi utama; <em>Degraded</em> menurunkan kapasitas di bawah spesifikasi namun masih berjalan; <em>Incipient</em> adalah cacat awal yang bila dibiarkan akan membesar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Critical</em>; <em>Degraded</em>; <em>Incipient</em>; <em>severity class</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah fungsi utama mesin hilang total (<em>Critical</em>), turun kapasitas (<em>Degraded</em>), atau masih normal namun terdeteksi cacat awal (<em>Incipient</em>). 2. Hitung laju gagal <em>Critical</em> secara terpisah dari <em>All Modes</em>. 3. Prioritaskan perbaikan untuk seluruh kejadian <em>Critical</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada OREDA, laju gagal <em>Critical</em> sebuah pompa selalu jauh lebih rendah daripada total semua mode; menggunakan angka <em>All Modes</em> untuk menghitung risiko shutdown total akan menghasilkan taksiran terlalu pesimis. Latihan: Kategorikan temuan 'getaran bantalan naik sedikit dari 2,0 ke 3,8 mm/s tanpa trip'.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan matriks risiko keselamatan K3 pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat pemakaian angka OREDA yang tepat pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan temuan inspeksi ringan <em>Incipient</em> bersama kerusakan total <em>Critical</em> dalam satu angka.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari jebakan 'Unknown' dan 'Other' yang berlebihan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar kode data tetap cukup tajam untuk menggerakkan tindakan teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang maksimal penggunaan kode tidak jelas (&lt; 10–15% total tiket).</p>
  <h4>Poin bahasan</h4><p>Bila 40% tiket diberi kode penyebab 'Other' atau 'Unknown', basis data gagal memberi petunjuk apakah masalah datang dari desain, kualitas suku cadang, atau operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang kode <em>Unknown/Other</em>; audit mutu pengkodean.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung persentase tiket yang memakai kode 'Other' atau 'Unknown' tiap kuartal. 2. Wajibkan catatan teks singkat tiap kali kode 'Other' dipilih. 3. Perbaiki daftar pilihan kode atau lakukan pelatihan singkat jika angka melampaui 15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit kuartalan menemukan 28% tiket pompa berkode 'Other' ternyata semuanya disebabkan 'tersumbat kotoran'; menambahkan satu kode spesifik segera memulihkan kejernihan Pareto. Latihan: Mengapa kode 'Unknown' sementara tetap boleh dipakai pada laporan hari pertama?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma klasifikasi teks otomatis NLP.</p>
  <h4>Keterkaitan</h4><p>Menunjang audit kualitas data pada Bab 8 (ISO 14224, 2016, §9.5).</p>
  <h4>Kesalahan umum</h4><p>Memaksa teknisi menebak penyebab asal-asalan hanya agar angka 'Unknown' terlihat nol persen.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa keterkaitan logis antar-tiga kode (validasi kombinasi)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah entri tidak masuk akal seperti 'Mode: Bocor, Mekanisme: Putus Kabel'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan cek sederhana agar kombinasi Mode–Mekanisme–Penyebab tetap masuk akal secara fisika.</p>
  <h4>Poin bahasan</h4><p>Tinjauan cepat kombinasi tiga kolom menangkap kesalahan input seketika sebelum data masuk ke statistik tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi silang kode; aturan konsistensi fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa sampel laporan bulanan untuk menemukan pasangan kode yang bertentangan secara fisik. 2. Diskusikan kesalahan umum dalam briefing singkat 10 menit bersama tim perawatan. 3. Perbaiki contoh penjelasan pada panduan saku teknisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ditemukannya 4 tiket bertuliskan 'Mode: Tidak Bisa Start (FTS) / Penyebab: Seal Bocor Ringan' langsung dikoreksi setelah verifikasi menunjukkan pemicu sebenarnya adalah tombol start kotor. Latihan: Beri 1 contoh kombinasi Mode dan Mekanisme yang benar untuk sebuah baut patah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan skrip aturan validasi perangkat lunak ERP.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan data kegagalan menuju data perawatan Bab 7 (ISO 14224, 2016, §9.5).</p>
  <h4>Kesalahan umum</h4><p>Menghitung kode secara terpisah tanpa memeriksa apakah rangkaian kisahnya masuk akal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Data Perawatan, Waktu Henti, dan Parameter Keterawatan (ISO 14224)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan pencatatan aksi perbaikan, kategori perawatan, serta pemisahan waktu perbaikan aktif dari waktu tunggu.</p>
  <details>
  <summary><h3>A. Kategori perawatan ISO 14224: Preventif, Korektif, dan Modifikasi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dengan tegas aktivitas pemeliharaan rutin dari perbaikan kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan seluruh catatan pekerjaan sesuai struktur ISO 14224 (2016, §9.6.2).</p>
  <h4>Poin bahasan</h4><p>Preventif (terjadwal, berbasis kondisi, uji fungsi) bertujuan mencegah gagal; korektif memperbaiki setelah gagal terdeteksi; modifikasi mengubah desain dasar agar keandalan naik.</p>
  <h4>Definisi &amp; notasi</h4><p>PM (<em>preventive</em>); CM (<em>corrective</em>); <em>modification</em>; <em>detection test</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajibkan kode kategori perawatan pada setiap perintah kerja (WO). 2. Pisahkan biaya/jam PM dari CM saat menghitung KPI pemeliharaan. 3. Tandai pekerjaan modifikasi agar evaluasi laju gagal sebelum–sesudah dapat dipisahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggantian filter rutin 3 bulanan berkode PM tidak boleh dihitung sebagai kegagalan; sebaliknya penggantian seal akibat bocor mendadak berkode CM wajib masuk statistik gagal. Latihan: Ke kategori mana peningkatan material poros dari S45C ke AISI 4140 masuk?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola perencanaan jadwal CMMS berada pada Blueprint Buku 20.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencatatan data kegagalan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencatat penggantian preventif suku cadang aus ke dalam hitungan kerusakan tak terencana.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan kode aktivitas perawatan (replace, repair, adjust, inspect)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui apakah sebuah perbaikan benar-benar mengganti fisik atau hanya menyetel ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan daftar kode tindakan standar seperti <em>replace</em>, <em>repair</em>, <em>adjust</em>, <em>refill</em>, <em>test</em>.</p>
  <h4>Poin bahasan</h4><p>Kode aktivitas sederhana memungkinkan analisis cepat berapa persen gangguan diselesaikan oleh penyetelan ulang sementara versus penggantian komponen permanen.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Maintenance activity code</em>; <em>item replaced</em> (Level 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih satu kode aktivitas utama untuk setiap WO yang selesai. 2. Cantumkan ID komponen Level 8 yang diganti bila berkode <em>replace</em>. 3. Evaluasi frekuensi aktivitas <em>adjust</em> berulang sebagai sinyal ketidakstabilan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila sebuah katup tercatat 6 kali berkode <em>adjust</em> dalam 3 bulan tanpa pernah diganti, sinyal tersebut langsung mengarahkan insinyur memeriksa keausan dudukan katup. Latihan: Apa bedanya kode <em>repair</em> dan <em>replace</em> untuk analisis suku cadang gudang?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan daftar seluruh subkode aktivitas Lampiran B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aktivitas bengkel ke analisis kebutuhan suku cadang (ISO 14224, 2016, §9.6).</p>
  <h4>Kesalahan umum</h4><p>Menulis kalimat 'sudah ditangani' tanpa menyebut apakah barang disetel, dilas, atau diganti baru.</p>
  </details>
  <details>
  <summary><h3>C. Memisahkan Active Repair Time (MART) dari Total Downtime (MDT)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan hambatan terbesar pemulihan: apakah durasi bongkar atau tunggu gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur waktu teknis perbaikan aktif secara terpisah dari keterlambatan logistik dan izin kerja (ISO 14224, 2016, §8.3.3).</p>
  <h4>Poin bahasan</h4><p>MTTR teknis (MART) hanya mengukur jam kerja tangan aktual di mesin; MDT menambahkan waktu tunggu suku cadang, izin kerja, pendinginan mesin, dan perjalanan teknisi.</p>
  <h4>Definisi &amp; notasi</h4><p>MART (<em>Mean Active Repair Time</em>); MDT (<em>Mean Down Time</em>); <em>LDT</em> (logistik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat 4 stempel waktu: mesin berhenti, teknisi mulai kerja, selesai perbaikan mekanis, dan mesin siap operasi lagi. 2. Hitung selisihnya menjadi waktu tunggu pra-kerja, MART aktif, dan uji pasca-kerja. 3. Arahkan perbaikan ke blok terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin berhenti 26 jam namun teknisi hanya bekerja aktif 4 jam (MART = 4 jam) karena 22 jam terbuang menunggu pengiriman bantalan dari kota lain — solusi tepat adalah stok cadangan lokal, bukan pelatihan mekanik. Latihan: Hitung persentase kontribusi waktu logistik pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ketersediaan inherent vs operational dibahas di Blueprint Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menyambung garis waktu operasi pada Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan MDT 26 jam sebagai MTTR teknis sehingga waktu bongkar tampak 6× lebih lambat dari nyata.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat konsekuensi perawatan: biaya, tenaga kerja, dan dampak produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah data jam kerja teknisi menjadi ukuran prioritas ekonomi yang tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jam-orang (<em>man-hours</em>) dan kehilangan output selama perbaikan berlangsung.</p>
  <h4>Poin bahasan</h4><p>Perbaikan yang memakan 3 jam dengan 4 teknisi (12 jam-orang) plus menghentikan produksi penuh sangat berbeda biayanya dari perbaikan 3 jam pada unit cadangan tanpa kehilangan output.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Man-hours</em>; kehilangan produksi (ton/unit); dampak K3.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat jumlah teknisi × jam kerja aktif untuk mendapatkan total <em>man-hours</em>. 2. Tandai apakah kejadian menurunkan kapasitas produksi (0%, parsial, atau 100%). 3. Rekam kode dampak keselamatan/lingkungan bila ada tumpahan atau cedera.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu perbaikan katup cadangan menghabiskan 6 <em>man-hours</em> (USD 180) dengan 0% kehilangan produksi; katup utama memakan 6 <em>man-hours</em> namun memotong produksi 50% selama 6 jam (kerugian USD 9.000). Latihan: Mengapa kolom dampak produksi penting saat menentukan urutan prioritas Pareto?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model akuntansi biaya pemeliharaan korporat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencatatan dampak pada FRACAS (Blueprint Buku 09) (ISO 14224, 2016, §9.6).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jumlah teknisi yang terlibat sehingga hanya mencatat durasi jam mesin berhenti.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa data perawatan minimum agar siap dihitung di RAM</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada kolom wajib yang kosong saat mengekspor data tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi 6 bidang inti perawatan: ID Aset, Tanggal, Kategori PM/CM, Kode Aktivitas, MART, dan MDT.</p>
  <h4>Poin bahasan</h4><p>Enam kolom bersih sudah cukup untuk menghitung MTBF, MTTR, ketersediaan, dan rasio PM/CM secara akurat tanpa membebani staf bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Minimum viable maintenance dataset</em>; rasio PM/CM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan setiap penutupan WO CM mewajibkan keenam bidang tersebut terisi. 2. Lakukan pemeriksaan acak bulanan 10 WO untuk memastikan kewajaran angka jam. 3. Gunakan rasio PM/CM (target industri sehat sering &gt;70/30 berdasarkan jam) sebagai indikator tren.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memangkas formulir WO dari 28 kolom bebas menjadi 6 kolom wajib terstandar menaikkan kelengkapan catatan MART/MDT dari 42% menjadi 97%. Latihan: Apa konsekuensi jika angka <em>man-hours</em> diisi '0' secara massal agar WO cepat tertutup?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pengaturan antarmuka perangkat lunak CMMS tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup blok pengumpulan data ISO 14224 menuju kontrol mutu data Bab 8 (ISO 14224, 2016, §9.6).</p>
  <h4>Kesalahan umum</h4><p>Menutup WO darurat dengan menyalin estimasi angka jam rencana alih-alih jam kerja nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kualitas Data, Pertukaran Data, dan Arsitektur Basis Data ISO 14224</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menjaga keutuhan data keandalan sepanjang waktu dan menyiapkannya untuk pertukaran antar-sistem atau antar-perusahaan.</p>
  <details>
  <summary><h3>A. Lima dimensi kualitas data menurut ISO 14224:2016 Klausul 7</h3></summary>
  <p><strong>Catatan:</strong> Menilai mutu basis data secara terukur alih-alih sekadar menebak 'sepertinya sudah rapi'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan lima uji: kelengkapan, kepatuhan definisi, akurasi input, kecukupan populasi/periode, dan relevansi (ISO 14224, 2016, §7).</p>
  <h4>Poin bahasan</h4><p>Data yang tampak sangat lengkap tetap tidak layak dipakai menghitung laju gagal bila populasinya hanya 2 mesin yang dipantau selama 1 bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan; kepatuhan; akurasi; kecukupan statistik; relevansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung % sel wajib terisi (kelengkapan). 2. Cek apakah kode cocok dengan daftar ISO (kepatuhan). 3. Periksa anomali nilai angka (akurasi). 4. Pastikan total jam operasi cukup besar (kecukupan). 5. Cek apakah atribut relevan bagi tujuan analisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Basis data memiliki kelengkapan 98% dan kepatuhan kode 95%, tetapi hanya mencakup 3 pompa selama 6 bulan (total 13.000 jam) — lemah pada dimensi kecukupan populasi untuk prediksi jangka panjang. Latihan: Dimensi mana yang paling mudah diperbaiki lewat menu pilihan turun (<em>dropdown</em>)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan metodologi pembersihan big data otomatis.</p>
  <h4>Keterkaitan</h4><p>Menunjang standar keabsahan data sebelum analisis di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira 'banyaknya baris Excel' secara otomatis berarti kualitas data sudah tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Desain struktur basis data logis: relasi Aset, Kejadian, dan Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah duplikasi data spesifikasi mesin di setiap baris laporan rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tiga tabel terpisah yang terhubung lewat kunci ID unik (<em>relational model</em>) (ISO 14224, 2016, §9.3).</p>
  <h4>Poin bahasan</h4><p>Menyimpan tabel Equipment (induk), Failure Event (anak), dan Maintenance Action (cucu) secara terpisah memastikan perubahan atribut mesin hanya perlu diperbarui di satu tempat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Primary key</em> (ID Aset); <em>foreign key</em> (ID FR/WO); relasi 1-ke-banyak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat tabel 1: Daftar Peralatan Level 6 beserta atributnya. 2. Buat tabel 2: Kejadian Kegagalan (mengacu ke ID Aset). 3. Buat tabel 3: Tindakan Perawatan (mengacu ke ID Kejadian atau ID Aset untuk PM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu pompa #PU-104 (1 baris di tabel Aset) memiliki 4 kejadian gagal (4 baris di tabel Kegagalan) dan 12 kegiatan PM/CM (12 baris di tabel Perawatan) tanpa menyalin ulang spesifikasi daya pompa 16 kali. Latihan: Mengapa relasi 1-ke-banyak mencegah kesalahan ketik spesifikasi pompa?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kode skema SQL lengkap.</p>
  <h4>Keterkaitan</h4><p>Memudahkan penyusunan templat praktis pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh data aset, kegagalan, dan perawatan dalam satu tabel datar 80 kolom.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali batasan umum dan bias dalam pengumpulan data lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan data internal cenderung meremehkan atau melebih-lebihkan risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi bias lupa lapor, penggabungan ulang perbaikan gagal, dan kurangnya jam operasi aktual.</p>
  <h4>Poin bahasan</h4><p>Kerusakan kecil yang diperbaiki cepat dalam 15 menit sering tidak pernah dibuatkan WO, menyebabkan tingkat kegagalan <em>Incipient/Degraded</em> tampak lebih rendah dari kenyataan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Under-reporting</em>; bias pencatatan ringan; <em>surveillance gap</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan pemakaian suku cadang gudang (mis. jumlah O-ring keluar) terhadap jumlah WO CM. 2. Periksa apakah jam operasi benar-benar terbaca dari meter bukan tebakan tahunan. 3. Tandai periode transisi di mana pencatatan belum disiplin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gudang mengeluarkan 28 buah kopling fleksibel setahun padahal hanya 11 tiket CM yang tercatat — bukti jelas bias <em>under-reporting</em> sebesar 61%. Latihan: Bagaimana cara memperbaiki bias pelaporan pada perbaikan cepat di bawah 15 menit?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji statistik bias seleksi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan aturan SLA pelaporan FRACAS (Blueprint Buku 09 Bab 2B) (ISO 14224, 2016, §7 &amp; §9.3).</p>
  <h4>Kesalahan umum</h4><p>Memakai data tahun pertama peluncuran CMMS yang belum lengkap untuk mengklaim keandalan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Protokol pertukaran data antar-perusahaan (XML/CSV/JSON terstruktur)</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan data agar bisa dibagikan ke OEM, konsultan RAM, atau basis data bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan format berkas netral beserta lembar penjelasan kode (<em>metadata</em>) (ISO 14224, 2016, §5.5).</p>
  <h4>Poin bahasan</h4><p>Mengirim ekspor PDF berisi gambar tabel membuat penerima harus mengetik ulang ratusan baris; berkas CSV/JSON/XML terstandar memungkinkan pengolahan langsung tanpa salah salin.</p>
  <h4>Definisi &amp; notasi</h4><p>Format terbuka (CSV/JSON/XML); <em>metadata</em>; anonimisasi identitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sepakati nama kolom baku, format tanggal ISO 8601 (YYYY-MM-DD), dan satuan SI (jam, bar, °C). 2. Hapus informasi sensitif komersial/identitas fasilitas bila diperlukan. 3. Sertakan satu halaman <em>data dictionary</em> penjelas seluruh kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai format tanggal baku `2026-12-27` menghapus kebingungan klasik antara format AS (`MM/DD`) dan Eropa/Indonesia (`DD/MM`) saat bertukar data dengan konsultan luar negeri. Latihan: Sebutkan 3 item wajib di dalam berkas <em>metadata</em> pertukaran data.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan keamanan enkripsi transmisi jaringan TI.</p>
  <h4>Keterkaitan</h4><p>Menunjang kerja sama data pemasok di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan data keandalan tahunan dalam bentuk pindaian gambar PDF tidak terbaca mesin.</p>
  </details>
  <details>
  <summary><h3>E. Pelatihan dan motivasi kolektor data di lantai produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengingat bahwa mutu data sebanding dengan pemahaman dan motivasi teknisi yang mengisinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan panduan saku singkat dan umpan balik nyata hasil data yang mereka kumpulkan (ISO 14224, 2016, §7.2.3).</p>
  <h4>Poin bahasan</h4><p>Teknisi lapangan jauh lebih teliti memilih kode ISO 14224 ketika melihat data yang mereka masukkan benar-benar dipakai manajemen untuk membeli alat lebih andal dan mempermudah pekerjaan mereka.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolektor data; panduan saku; umpan balik perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Latih staf perawatan dalam sesi singkat 45 menit memakai contoh foto komponen lokal. 2. Sediakan kartu laminasi saku berisi 15 kode mode gagal utama. 3. Tampilkan hasil Pareto dan perbaikan mesin hasil data mereka tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah teknisi melihat laporan 6 bulan mereka berhasil meyakinkan manajemen mengganti tipe seal bocor kronis, ketelitian pengisian kode mekanisme naik dari 52% menjadi 91%. Latihan: Apa kalimat motivasi terbaik saat memperkenalkan kode ISO 14224 baru kepada tim bengkel?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurikulum pelatihan manajemen SDM umum.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan ISO 14224 sebelum masuk mendalam ke basis data OREDA (Bab 9–10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengisian kode data ISO 14224 hanya tugas tambahan staf administrasi tanpa melibatkan teknisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Mengenal Basis Data OREDA (Offshore and Onshore Reliability Data)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sejarah, struktur organisasi, volume data, serta keselarasan taksonomi OREDA dengan ISO 14224.</p>
  <details>
  <summary><h3>A. Sejarah dan tujuan proyek kolaborasi industri OREDA</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa angka OREDA dipercaya luas oleh insinyur keselamatan dan RAM dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan latar belakang konsorsium operator migas, SINTEF, dan NTNU sejak era 1980-an (OREDA, 2015).</p>
  <h4>Poin bahasan</h4><p>Dibentuk untuk berbagi pengalaman kegagalan peralatan secara anonim dan hemat biaya, proyek OREDA menghasilkan buku pegangan statistik teruji dari operasi lapangan nyata selama puluhan tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>OREDA (<em>Offshore and Onshore Reliability Data</em>); SINTEF/NTNU; data lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa OREDA lahir dari data operasi nyata, bukan sekadar tebakan laboratorium atau klaim brosur vendor. 2. Kenali sifat anonim dan teragregasinya data lintas banyak operator. 3. Gunakan edisi terbaru yang tersedia (seperti edisi ke-6, 2015, atau pembaruan daring resmi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada edisi ke-6 (2015), basis data OREDA memuat puluhan juta jam operasi kumulatif dari ratusan instalasi sehingga mampu menyajikan taksiran laju gagal statistik yang jauh lebih stabil dibanding pengamatan satu pabrik. Latihan: Mengapa kerja sama anonim antar-operator menjadi kunci keberhasilan OREDA?</p>
  <h4>Batas Cakupan</h4><p>Tidak menyediakan akses gratis ke isi angka hak cipta OREDA.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke struktur dua volume buku pegangan OREDA (9B).</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka 'dari OREDA' tanpa menyebut edisi tahun publikasi yang dirujuk.</p>
  </details>
  <details>
  <summary><h3>B. Struktur OREDA Handbook 2015: Volume 1 (Topside) dan Volume 2 (Subsea)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan bagian buku pegangan yang relevan dengan jenis fasilitas industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan cakupan peralatan atas-laut/darat (Vol. 1) dari peralatan bawah-laut (Vol. 2) (OREDA, 2015).</p>
  <h4>Poin bahasan</h4><p>Volume 1 mencakup kompresor, pompa, turbin gas, generator, motor listrik, penukar panas, katup, dan instrumen yang sangat relevan bagi industri darat; Volume 2 khusus peralatan bawah laut.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume 1 (<em>Topside</em>); Volume 2 (<em>Subsea</em>); <em>equipment taxonomy</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buka Volume 1 untuk sebagian besar kajian RAM fasilitas darat, kilang, dan pembangkit. 2. Pilih bab kelas peralatan yang persis cocok (mis. <em>Pumps</em>, <em>Compressors</em>, <em>Electric Motors</em>). 3. Periksa sub-kelas berdasarkan jenis rancangan (mis. sentrifugal vs torak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insinyur pabrik pupuk darat yang mengevaluasi kompresor sentrifugal mengambil rujukan dari OREDA Volume 1 (<em>Topside</em>) bagian kompresor sentrifugal, bukan dari bagian lain. Latihan: Apakah seluruh angka peralatan Volume 1 langsung cocok tanpa penyesuaian untuk pabrik di dataran tinggi kering?</p>
  <h4>Batas Cakupan</h4><p>Detail perancangan sistem subsea berada di luar cakupan Teknik Mesin umum.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk membaca isi tabel OREDA di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengambil data katup bawah laut (Subsea) untuk menganalisis pipa pabrik di darat.</p>
  </details>
  <details>
  <summary><h3>C. Keselarasan penuh antara OREDA dan taksonomi ISO 14224</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana kedua rujukan ini tumbuh bersama memakai bahasa tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kode batas, mode gagal, dan mekanisme OREDA selaras dengan ISO 14224:2016.</p>
  <h4>Poin bahasan</h4><p>Sejak fase proyek pertengahan 2000-an, anggota OREDA turut menyusun dan menyelaraskan struktur datanya dengan ISO 14224 sehingga data lokal Anda dapat langsung disandingkan dengan tabel OREDA.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompatibilitas taksonomi; penyelarasan fase IX–XII; perbandingan langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Adopsi kelas peralatan dan batas yang sama dari ISO 14224 pada CMMS internal. 2. Bandingkan laju gagal lokal Anda per mode (mis. <code>ELU</code> atau <code>FTS</code>) langsung terhadap baris serupa di OREDA. 3. Tandai penyimpangan besar (&gt;3×) untuk investigasi akar masalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena keduanya memakai kode <code>FTS</code> yang sama, laju gagal start pompa pabrik Anda dapat langsung dibandingkan terhadap rata-rata industri OREDA tanpa penerjemahan ulang manual. Latihan: Apa manfaat keselarasan ini saat Anda melakukan audit tolok ukur (<em>benchmarking</em>) pabrik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail keanggotaan komersial konsorsium OREDA.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4–6 (ISO 14224) langsung ke Bab 10 (Membaca OREDA) (OREDA, 2015, Vol. 1).</p>
  <h4>Kesalahan umum</h4><p>Memakai penamaan mode gagal buatan sendiri lalu mencoba membandingkannya dengan tabel OREDA.</p>
  </details>
  <details>
  <summary><h3>D. Cakupan waktu pengamatan, jumlah populasi, dan nilai ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tabel OREDA yang sangat kokoh secara statistik dari tabel bersampel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu membaca tiga kolom pendukung: <em>Population</em>, <em>Installations</em>, dan <em>Aggregated Time</em>.</p>
  <h4>Poin bahasan</h4><p>Satu angka laju gagal yang berasal dari 150 pompa selama 5 juta jam operasi jauh lebih kuat daripada angka dari 2 pompa selama 10.000 jam operasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Population</em>; <em>Installations</em>; <em>Calendar vs Operating Time</em>; <em>SD</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa jumlah unit (<em>population</em>) dan total jam pengamatan sebelum memakai suatu baris angka. 2. Perhatikan lebar rentang <em>Lower</em>, <em>Mean</em>, dan <em>Upper</em> serta deviasi standar (<em>SD</em>). 3. Bila sampel sangat kecil, gunakan analisis sensitivitas batas atas–bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baris pompa yang didasari 48 unit selama 1,8×10⁶ jam memberi keyakinan statistik jauh lebih tinggi dibanding baris khusus pompa eksotis yang hanya memuat 2 unit selama 20.000 jam. Latihan: Mengapa angka <em>SD</em> (simpangan baku) sering lebih besar dari nilai <em>Mean</em> pada tabel OREDA?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan matematis model hierarki Bayesian penyusun OREDA.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan literasi angka sebelum membaca anatomi tabel penuh di Bab 10 (OREDA, 2015, Vol. 1).</p>
  <h4>Kesalahan umum</h4><p>Hanya menyalin angka kolom <em>Mean</em> tanpa pernah melirik jumlah populasi dan jam pengamatannya.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif dan pelengkap sumber data generik di luar OREDA</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui sumber sah lain bila jenis mesin yang dianalisis tidak terdapat di OREDA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran buku pegangan lain seperti IEEE 493 (kelistrikan), EIReDA/CCPS (proses), dan data OEM.</p>
  <h4>Poin bahasan</h4><p>OREDA sangat kuat untuk mesin migas berat tetapi tidak mencakup seluruh motor kecil konsumen, robot industri, atau komponen elektronik papan sirkuit.</p>
  <h4>Definisi &amp; notasi</h4><p>Data generik pelengkap; data OEM; rekaman historis sejenis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan OREDA sebagai acuan utama untuk peralatan proses, berputar, dan katup industri. 2. Cari data IEEE/IEC untuk komponen kelistrikan khusus atau buku data CCPS untuk keselamatan proses. 3. Minta data lapangan historis terverifikasi dari OEM bila peralatan sangat khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menghitung laju gagal panel trafo gedung dan pemutus arus tegangan menengah, insinyur melengkapi data OREDA memakai standar kelistrikan seperti IEEE 493 (Gold Book). Latihan: Pertanyaan kritis apa yang wajib diajukan saat menerima angka MTBF dari brosur penjual?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara mendalam isi standar IEEE atau CCPS.</p>
  <h4>Keterkaitan</h4><p>Menutup pengenalan OREDA menuju pembacaan tabel praktis (Bab 10) (OREDA, 2015, Vol. 1).</p>
  <h4>Kesalahan umum</h4><p>Memakai angka rata-rata pompa migas OREDA untuk memprediksi umur pompa akuarium atau peralatan kantor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Cara Membaca dan Menggunakan Tabel Data OREDA secara Akurat</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan praktis mengambil angka laju gagal, selang ketidakpastian, dan waktu perbaikan dari tabel bergaya OREDA.</p>
  <details>
  <summary><h3>A. Anatomi lengkap satu halaman data OREDA</h3></summary>
  <p><strong>Catatan:</strong> Mengenali setiap blok informasi dari deskripsi batas hingga statistik perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan blok <em>Taxonomy/Boundary</em>, <em>Exposure</em>, <em>Failure Mode Table</em> (Mean/Lower/Upper/SD), dan <em>Active Repair Time</em>.</p>
  <h4>Poin bahasan</h4><p>Satu halaman OREDA selalu memuat konteks batas di atas, tabel laju gagal per keparahan dan per mode di tengah, serta ringkasan waktu perbaikan di bagian bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan standar: per 10⁶ jam (<em>failures per million hours</em>); <em>Lower/Mean/Upper</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca dulu gambar batas di awal bab agar tidak terjadi hitungan ganda. 2. Pastikan apakah tabel memakai <em>Calendar Time</em> atau <em>Operating Time</em>. 3. Ambil baris sesuai kelas keparahan yang tepat (Critical vs Degraded vs All Modes).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila tabel mencatat laju gagal <code>Critical</code> sebesar 12,0 per 10⁶ jam (basis <em>operating time</em>), nilai MTBF rata-ratanya adalah 1.000.000 / 12,0 ≈ 83.333 jam operasi (bukan 83 jam!). Latihan: Hitung laju gagal dalam satuan per tahun (8.760 jam) dari angka 15 per 10⁶ jam.</p>
  <h4>Batas Cakupan</h4><p>Angka pada contoh bersifat ilustratif metode baca, bukan kutipan tabel OREDA berhak cipta.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan konsep keparahan Bab 6C dan batas Bab 5B (OREDA, 2015, Vol. 1).</p>
  <h4>Kesalahan umum</h4><p>Salah mengonversi satuan per 10⁶ jam sehingga hasil MTBF meleset 1.000×.</p>
  </details>
  <details>
  <summary><h3>B. Memilih laju gagal berbasis Operating Time vs Calendar Time</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penyebut waktu OREDA cocok dengan cara kerja mesin di model RAM Anda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan memakai kolom <em>Operating Time</em> (mesin jalan terus) dan kapan <em>Calendar Time</em> (total waktu terpasang).</p>
  <h4>Poin bahasan</h4><p>Untuk pompa yang terus berputar 24 jam sehari, kedua angka hampir sama; untuk pompa cadangan yang hanya jalan 10% waktu kalender, memakai angka yang tertukar akan meleset 10× lipat!</p>
  <h4>Definisi &amp; notasi</h4><p><em>Operating Time</em>; <em>Calendar Time</em>; faktor pemakaian (<em>duty factor</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah model RBD/simulasi Anda menghitung jam hidup aktual atau jam kalender 8.760/tahun. 2. Tarik angka dari kolom waktu yang persis sepadan. 3. Bila terpaksa mengonversi, kalikan rasio faktor pemakaian nyata mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sistem berjalan 50% waktu (4.380 jam operasi/tahun), laju gagal berbasis <em>Operating Time</em> 20 per 10⁶ jam menghasilkan ekspektasi 20 × 0,00438 = 0,0876 gagal/tahun (setara 10 per 10⁶ jam kalender). Latihan: Kolom mana yang tepat bagi unit siaga yang tetap diuji rutin sepanjang tahun?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail model siaga dingin/panas berada di Blueprint Buku 07.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan aturan garis waktu ISO 14224 Bab 5E (OREDA, 2015, Vol. 1).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan laju gagal <em>Operating Time</em> dengan 8.760 jam padahal mesin hanya beroperasi 1 shift (2.500 jam/tahun).</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan nilai Mean, Upper, dan Lower dalam analisis sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Mencegah keputusan desain rapuh yang hanya bergantung pada satu angka titik rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan tiga skenario model RAM: Optimistis (Lower), Harapan (Mean), dan Konservatif (Upper).</p>
  <h4>Poin bahasan</h4><p>Rentang <em>Lower–Upper</em> pada OREDA menangkap keragaman nyata antar-fasilitas; menguji model memakai batas atas (<em>Upper</em>) langsung menunjukkan apakah desain Anda tahan banting.</p>
  <h4>Definisi &amp; notasi</h4><p>Skenario <em>Lower/Mean/Upper</em>; <em>sensitivity analysis</em>; ketidakpastian.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan model awal menggunakan nilai <em>Mean</em> sebagai dasar. 2. Ganti angka komponen paling kritis dengan nilai <em>Upper</em> (lebih pesimis). 3. Bila ketersediaan sistem anjlok di bawah batas aman, pertimbangkan cadangan atau suku cadang ekstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah studi RAM menunjukkan availability rata-rata 98,8% memakai nilai <em>Mean</em>, tetapi turun ke 96,4% saat satu kompresor utama memakai batas <em>Upper</em> — memicu penambahan stok rotor cadangan. Latihan: Kapan nilai <em>Upper</em> lebih bijak dipakai dibanding <em>Mean</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan simulasi distribusi ketidakpastian Monte Carlo penuh (lihat Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menunjang penyajian risiko jujur pada laporan manajemen Bab 15 (OREDA, 2015, Vol. 1).</p>
  <h4>Kesalahan umum</h4><p>Menyajikan satu angka MTBF tunggal dari kolom <em>Mean</em> seolah-olah pasti sama persis di lapangan.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan data Active Repair Time dan Man-Hours dari OREDA</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan durasi perbaikan awal saat merencanakan jadwal dan tenaga teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca nilai rata-rata dan rentang jam perbaikan aktif per mode gagal (ISO 14224, 2016, §9.6).</p>
  <h4>Poin bahasan</h4><p>Ingat bahwa waktu perbaikan di OREDA hanya mencakup jam kerja aktif di fasilitas mereka — belum termasuk waktu tunggu pengiriman suku cadang di lokasi pabrik Anda.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Active repair time</em> (jam); <em>man-hours</em>; penyesuaian logistik lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil nilai <em>Active Repair Time</em> sebagai estimasi dasar MART teknis. 2. Tambahkan estimasi lokal waktu pendinginan, izin kerja, dan tunggu suku cadang untuk memperoleh MDT nyata. 3. Gunakan nilai <em>man-hours</em> untuk menaksir kebutuhan jumlah teknisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila OREDA mencatat <em>active repair</em> 6 jam dan <em>man-hours</em> 12 jam (rata-rata 2 teknisi), tambahkan waktu tunggu izin kerja + suku cadang lokal 10 jam sehingga proyeksi MDT pabrik menjadi 16 jam. Latihan: Mengapa waktu tunggu suku cadang harus dihitung secara lokal bukan diambil dari buku?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan simulasi penjadwalan tenaga kerja bengkel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7C ke estimasi keterawatan awal proyek.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka <em>Active Repair Time</em> buku pegangan langsung sebagai total waktu henti pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa menghindari 5 kesalahan fatal saat memakai angka OREDA</h3></summary>
  <p><strong>Catatan:</strong> Melindungi analisis RAM dari kekeliruan teknis klasik yang paling sering ditemukan auditor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa satuan (10⁶ jam), batas peralatan, kelas keparahan, jenis waktu, dan konteks lingkungan.</p>
  <h4>Poin bahasan</h4><p>Lima detik pemeriksaan ini sering menyelamatkan analisis dari kesalahan satu orde besaran (10×–1.000×) atau duplikasi komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist verifikasi angka OREDA; pencegahan salah skala.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi satuan (per 10⁶ jam). 2. Cek diagram batas agar tak ganda. 3. Pastikan kelas keparahan (<em>Critical</em> vs <em>All</em>). 4. Cocokkan <em>Operating</em> vs <em>Calendar Time</em>. 5. Catat sumber edisi dan asumsi penyesuaian lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan checklist ini segera menangkap kekeliruan tim proyek baru yang menjumlahkan laju gagal <em>All Modes</em> sebagai tingkat penghentian darurat kilang. Latihan: Manakah dari lima kesalahan tersebut yang paling sering mengubah hasil secara ekstrem?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lisensi penggunaan komersial data OREDA.</p>
  <h4>Keterkaitan</h4><p>Menutup blok pengenalan OREDA menuju perhitungan statistik lapangan (Bab 11–12) (OREDA, 2015, Vol. 1).</p>
  <h4>Kesalahan umum</h4><p>Menyalin angka dari tabel lama tanpa mencatat nomor halaman dan edisi sumbernya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Menghitung Parameter Keandalan dari Data Berstandar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perhitungan praktis laju gagal, MTBF, dan selang kepercayaan memakai data bersih berformat ISO 14224.</p>
  <details>
  <summary><h3>A. Menghitung taksiran titik laju gagal λ̂ dan MTBF dengan benar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan angka dasar dari total jam operasi armada dan jumlah kegagalan relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus HPP dasar λ̂ = r / T dan MTBF = T / r (ISO 14224, 2016, Lampiran C).</p>
  <h4>Poin bahasan</h4><p>Rumus sederhana ini sah digunakan selama data tidak menunjukkan tren naik/turun tajam (laju gagal dianggap konstan acak pada masa pakai normal).</p>
  <h4>Definisi &amp; notasi</h4><p>λ̂ = r / T (gagal/jam atau per 10⁶ jam); r = jumlah gagal; T = total jam armada.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan hanya kegagalan relevan pada satu kelas keparahan (mis. <em>Critical</em>) yang dijumlahkan sebagai r. 2. Jumlahkan jam operasi aktif seluruh unit sekelas sebagai T. 3. Hitung λ̂ dan konversi ke satuan per 10⁶ jam agar mudah dibanding OREDA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebanyak 20 pompa beroperasi total T = 160.000 jam setahun dengan r = 4 gagal <em>Critical</em> → λ̂ = 4 / 160.000 = 25 × 10⁻⁶ gagal/jam (25 per 10⁶ jam) dan MTBF = 40.000 jam. Latihan: Berapa MTBF bila r = 0 gagal dalam 160.000 jam (lihat subbab 11C)?</p>
  <h4>Batas Cakupan</h4><p>Pengujian tren pertumbuhan non-konstan dibahas pada Blueprint Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menggunakan data bersih hasil seleksi Bab 5–8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung λ dengan membagi jumlah gagal terhadap jumlah unit bukan terhadap total jam operasi.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung selang kepercayaan chi-square dua sisi untuk MTBF</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan rentang ketidakpastian secara jujur saat jumlah gagal masih sedikit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan faktor distribusi chi-square (2r derajat bebas untuk uji berakhir gagal, 2r+2 untuk batas atas waktu) (IEC 60605-4).</p>
  <h4>Poin bahasan</h4><p>Bila hanya ada 4 kegagalan, MTBF sebenarnya bisa berada jauh di bawah maupun jauh di atas angka rata-rata; selang kepercayaan 90% menampakkan lebar rentang itu secara objektif.</p>
  <h4>Definisi &amp; notasi</h4><p>χ²_(α/2, 2r+2); batas bawah MTBF_L = 2T / χ²_(α/2, 2r+2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tingkat kepercayaan (lazimnya 90% dua sisi, α = 0,10). 2. Ambil nilai chi-square untuk derajat bebas 2r (batas atas) dan 2r+2 (batas bawah). 3. Hitung rentang [MTBF_L, MTBF_U] = [2T/χ²_atas, 2T/χ²_bawah].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk T = 160.000 jam dan r = 4 (estimasi titik 40.000 jam), χ²_(0,05; 10) ≈ 18,31 dan χ²_(0,95; 8) ≈ 2,73 → selang 90% membentang dari 2×160.000/18,31 ≈ 17.477 jam hingga 2×160.000/2,73 ≈ 117.216 jam! Latihan: Mengapa rentang tersebut menyempit tajam saat r naik menjadi 40?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tabel lengkap distribusi chi-square (gunakan fungsi `CHISQ.INV` di Excel).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran sampel ISO 14224 dengan keputusan risiko (ISO 14224, 2016, Lampiran C).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan MTBF = 40.000 jam dari 4 gagal sebagai angka eksak tanpa rentang ketidakpastian.</p>
  </details>
  <details>
  <summary><h3>C. Menangani kasus nol kegagalan (zero failures) secara statistik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas bawah MTBF yang masuk akal meski belum ada satu pun mesin rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus khusus r = 0: MTBF_L = 2T / χ²_(α, 2) = T / (−ln α).</p>
  <h4>Poin bahasan</h4><p>Nol kegagalan tidak berarti MTBF = tak hingga! Menggunakan distribusi chi-square satu sisi memberi batas bawah konservatif yang sah secara ilmiah.</p>
  <h4>Definisi &amp; notasi</h4><p>r = 0; batas bawah satu sisi 90% (α = 0,10) ≈ T / 2,303.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan total jam operasi aktif T benar-benar tercatat bersih tanpa gagal relevan. 2. Pilih tingkat keyakinan (misalnya 90% → pembagi 2,303; 80% → 1,609; 60% → 0,916). 3. Laporkan 'MTBF ≥ hasil' pada tingkat keyakinan yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 20 pompa beroperasi total 160.000 jam dengan 0 gagal <em>Critical</em>, maka dengan keyakinan 90% kita hanya boleh menyatakan MTBF ≥ 160.000 / 2,303 ≈ 69.475 jam (bukan tak hingga!). Latihan: Berapa batas bawah pada keyakinan 60% untuk T = 100.000 jam dengan 0 gagal?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus pengujian umur dipercepat (milik Blueprint Buku 06).</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep zero-failure diskrit pada Blueprint Buku 08 Bab 8C (ISO 14224, 2016, Lampiran C).</p>
  <h4>Kesalahan umum</h4><p>Menulis angka MTBF = '∞' atau 'tidak terhingga' pada laporan keandalan tahunan.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung MTTR dan MDT beserta distribusi waktu perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah rata-rata waktu perbaikan terganggu oleh satu kejadian ekstrem panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rata-rata aritmetika (<em>Mean</em>) terhadap median (<em>P50</em>) dan persentil 90 (<em>P90</em>).</p>
  <h4>Poin bahasan</h4><p>Waktu perbaikan hampir selalu miring ke kanan (lognormal): 9 kasus selesai 3 jam, tetapi 1 kasus butuh 40 jam karena menunggu poros khusus; menampilkan P50 dan P90 jauh lebih informatif.</p>
  <h4>Definisi &amp; notasi</h4><p>MTTR; median P50; persentil P90; distribusi miring kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan seluruh data durasi perbaikan aktif (MART) dan total downtime (MDT). 2. Hitung rata-rata, median (P50), dan P90. 3. Selidiki secara khusus seluruh kejadian di atas P90 sebagai prioritas stok suku cadang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 10 perbaikan berdurasi (jam): 2, 2, 3, 3, 3, 4, 4, 5, 6, 38 → rata-rata = 7,0 jam, namun median (P50) hanya 3,5 jam karena 1 kasus ekstrem 38 jam. Latihan: Mengapa satu nilai ekstrem 38 jam perlu dipisah saat menganalisis efisiensi teknisi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan regresi lognormal lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi data perawatan Bab 7C (ISO 14224, 2016, Lampiran C).</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat angka rata-rata MTTR tanpa menyadari adanya ekor panjang kejadian langka.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa apakah asumsi laju gagal konstan sah sebelum menghitung MTBF</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pemakaian rumus rata-rata pada mesin tua yang laju rusaknya makin cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pemeriksaan tren sederhana (grafik jumlah gagal kumulatif terhadap jam operasi).</p>
  <h4>Poin bahasan</h4><p>Jika 8 dari 10 kerusakan terjadi pada 20% jam terakhir, rata-rata MTBF seluruh periode akan sangat menipu dan terlalu optimistis.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji asumsi HPP; tren naik/turun; pemisahan fase aus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot nomor kegagalan kumulatif i terhadap jam operasi kumulatif t_i. 2. Amati apakah titik-titik membentuk garis lurus (konstan), melengkung landai (tumbuh), atau melengkung menanjak tajam (aus). 3. Bila melengkung tajam, gunakan analisis Crow-AMSAA atau Weibull.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Grafik N(t) yang menanjak curam pada usia mesin tahun ke-9 membuktikan pompa telah memasuki fase aus sehingga perhitungan MTBF wajib memakai hanya data tahun terbaru atau model keausan. Latihan: Apa bentuk kurva N(t) jika mesin benar-benar memiliki laju gagal konstan?</p>
  <h4>Batas Cakupan</h4><p>Metode uji statistik formal Laplace dan Cramér-von Mises berada pada Blueprint Buku 08 Bab 5E.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 10 dengan Buku 08 (Crow-AMSAA) dan Buku 05 (Weibull) (ISO 14224, 2016, Lampiran C).</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu nilai MTBF rata-rata dari usia tahun ke-1 hingga tahun ke-15 pada mesin tua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Menggabungkan Data Lokal dengan Referensi Generik (Benchmarking)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara membandingkan kinerja aset pabrik sendiri terhadap tolok ukur OREDA secara objektif dan adil.</p>
  <details>
  <summary><h3>A. Memastikan perbandingan setara sebelum benchmarking terhadap OREDA</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesimpulan salah akibat beda batas peralatan atau beda kategori waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan 4 cek kesetaraan: batas kotak, jenis keparahan, basis waktu, dan kondisi tugas.</p>
  <h4>Poin bahasan</h4><p>Hanya jika keempat aspek ini sudah setara, selisih antara data pabrik Anda dan data OREDA mencerminkan perbedaan keandalan sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesetaraan batas; perbandingan <em>apples-to-apples</em>; faktor tugas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan keduanya sama-sama memakai batas ISO 14224 Level 6. 2. Samakan kelas keparahan (sama-sama <em>Critical</em>). 3. Samakan basis waktu (sama-sama <em>Operating Time</em>). 4. Catat perbedaan lingkungan (mis. fluida abrasif vs air bersih).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum menyalahkan tim perawatan karena laju gagal pompa lokal 2× di atas OREDA, cek dulu apakah angka lokal ikut menghitung kerusakan motor penggerak sementara angka OREDA tidak. Latihan: Sebutkan 1 perbedaan lingkungan yang secara wajar membuat pabrik kimia darat berbeda dari lepas pantai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail statistik uji kesamaan dua laju Poisson.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin Bab 5B dan Bab 10A (OREDA, 2015; ISO 14224, 2016).</p>
  <h4>Kesalahan umum</h4><p>Langsung membuat grafik perbandingan merah/hijau tanpa memeriksa kesamaan definisi batas.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan hasil benchmarking: lebih baik, setara, atau lebih buruk</h3></summary>
  <p><strong>Catatan:</strong> Mengubah perbandingan angka menjadi daftar investigasi perbaikan terarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan posisi MTBF lokal dan selang kepercayaannya terhadap rentang <em>Lower–Upper</em> OREDA.</p>
  <h4>Poin bahasan</h4><p>Jika selang kepercayaan pabrik Anda masih tumpang tindih lebar dengan rentang OREDA, perbedaan kecil mungkin sekadar variasi statistik acak; bila berada jauh di luar batas atas, pasti ada masalah sistemik.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi terhadap rentang OREDA; sinyal sistemik; prioritas audit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot titik estimasi + selang 90% pabrik Anda sejajar dengan garis <em>Lower–Mean–Upper</em> OREDA. 2. Prioritaskan investigasi untuk kelas peralatan yang laju gagalnya melampaui batas <em>Upper</em>. 3. Pelajari praktik baik dari kelas peralatan yang jauh lebih baik dari <em>Lower</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kelas pompa proses berada jauh di atas batas <em>Upper</em> OREDA (75 vs batas atas 45 per 10⁶ jam) — langsung memicu proyek RCA mendalam yang mengungkap masalah kavitasi desain pipa hisap. Latihan: Apa arti bila data lokal Anda jauh lebih baik dari <em>Lower</em> OREDA tetapi dicurigai bias?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit eksternal KPI perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke alokasi proyek keandalan di pabrik (OREDA, 2015; ISO 14224, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lebar selang kepercayaan lokal saat hanya punya 2 kejadian gagal.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali kapan data lokal belum cukup dan masih butuh angka generik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keandalan historis lokal dengan kebijaksanaan skala besar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan aturan praktis kecukupan sampel (misalnya r &lt; 5 gagal atau T &lt; 50.000 jam).</p>
  <h4>Poin bahasan</h4><p>Saat sebuah mesin baru hanya berjalan 6 bulan tanpa gagal, mengganti angka referensi OREDA sepenuhnya dengan '0 gagal' akan membuat proyeksi ketersediaan tampak sempurna palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang kecukupan sampel; <em>data pooling</em>; bobot konservatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nilai apakah total jam armada dan jumlah gagal lokal sudah memadai. 2. Jika sampel sangat kecil, pertahankan angka generik OREDA sebagai patokan dasar (atau gabungkan secara hati-hati memakai pembaruan bertahap). 3. Perbarui kembali begitu data lokal matang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tahun pertama pabrik baru (12 pompa × 4.000 jam = 48.000 jam, 0 gagal), tim tetap memakai batas atas OREDA untuk perhitungan stok suku cadang pengaman agar tidak kehabisan barang. Latihan: Mengapa memakai '0 gagal lokal' untuk perencanaan stok gudang sangat berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Formula pembaruan distribusi Gamma-Poisson Bayesian dibahas di bidang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1C dengan keputusan praktis tahunan (OREDA, 2015; ISO 14224, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh angka referensi generik pada bulan pertama pabrik baru mulai beroperasi.</p>
  </details>
  <details>
  <summary><h3>D. Menyesuaikan angka OREDA memakai faktor lingkungan (environmental factor)</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi angka buku pegangan agar lebih realistis bagi kondisi berat atau ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor pengali berbasis pengalaman rekayasa secara terdokumentasi dan transparan.</p>
  <h4>Poin bahasan</h4><p>Mesin yang bekerja di lingkungan korosif panas atau debu tambang berat lazimnya memiliki laju gagal lebih tinggi dibanding kondisi moderat standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pengali lingkungan π_E; dokumentasi asumsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dari angka standar OREDA tanpa diubah sebagai garis dasar. 2. Jika memang ada alasan fisik kuat untuk faktor koreksi (mis. π_E = 1,5), cantumkan alasan dan sumber pengalaman historisnya secara terbuka. 3. Uji hasil RAM dengan dan tanpa faktor pengali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Analisis RAM menyajikan dua kolom — dasar OREDA (π_E = 1,0) dan kondisi berdebu berat (π_E = 1,5) — sehingga pengambil keputusan melihat dampak risiko secara transparan. Latihan: Apa bahaya menaikkan atau menurunkan π_E sesuka hati tanpa catatan alasan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tabel faktor MIL-HDBK-217F untuk komponen elektronik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis sensitivitas Bab 10C (OREDA, 2015; ISO 14224, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mengubah angka dasar OREDA secara diam-diam sehingga jejak sumber aslinya hilang.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun laporan tolok ukur satu halaman yang siap dipresentasikan</h3></summary>
  <p><strong>Catatan:</strong> Mengomunikasikan hasil perbandingan data pabrik vs industri secara meyakinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan grafik perbandingan rentang, 3 temuan aset terburuk, dan rencana tindak lanjut.</p>
  <h4>Poin bahasan</h4><p>Laporan yang jernih mendorong manajemen memfokuskan anggaran perawatan tepat pada aset yang paling tertinggal dibanding standar industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan <em>benchmarking</em>; catatan kesetaraan batas; rekomendasi fokus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan kotak ringkas metode dan kesetaraan batas (ISO 14224 / OREDA edisi). 2. Tampilkan grafik perbandingan 5 kelas peralatan utama pabrik. 3. Soroti 1–2 kelas terburuk dan usulan investigasi selanjutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan 1 halaman menyoroti kompresor udara dan pompa kimia sebagai 2 kelas aset berkinerja di bawah rata-rata OREDA, langsung mengamankan persetujuan studi perbaikan tahun depan. Latihan: Item apa yang wajib tertulis di catatan kaki grafik perbandingan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan laporan keberlanjutan ESG korporat.</p>
  <h4>Keterkaitan</h4><p>Menutup blok analisis sebelum masuk ke studi kasus implementasi (Bab 13–15) (OREDA, 2015; ISO 14224, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membuat tabel perbandingan besar berisi 20 kelas mesin tanpa menyoroti mana yang paling butuh tindakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus 1 — Pemetaan Data ISO 14224 di Pabrik Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan cara merapikan daftar aset dan riwayat perawatan pabrik yang semula tidak beraturan ke format ISO 14224.</p>
  <details>
  <summary><h3>A. Audit awal data mentah: 500 aset tanpa hierarki dan catatan teks bebas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kondisi awal yang paling sering ditemui saat proyek standar data dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kelengkapan awal, jumlah duplikat tag, dan proporsi catatan kabur (ISO 14224, 2016, §7).</p>
  <h4>Poin bahasan</h4><p>Di awal proyek, sebuah pabrik proses memiliki 520 baris daftar mesin campuran (unit besar + motor + baut) serta 80% riwayat rusak hanya bertuliskan 'rusak, sudah diperbaiki'.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit baseline data; proporsi kode kosong (80%); duplikasi tag.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekspor seluruh daftar aset dan WO 12 bulan terakhir. 2. Hitung persentase baris yang memiliki kode mode gagal dan jam perbaikan bersih. 3. Pilih 2 kelas mesin kritis (mis. pompa dan kompresor) sebagai perintis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memilah 520 baris acak menghasilkan tepat 180 unit peralatan sejati Level 6, di mana 64 pompa proses menjadi ruang lingkup perintis 90 hari pertama. Latihan: Mengapa memulai perintis dari 2 kelas aset jauh lebih berhasil dibanding merombak 520 aset sekaligus?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan migrasi server CMMS.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4B–4C dan Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengunggah ulang data kotor lama ke sistem baru tanpa tahap pembersihan.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan hierarki Level 6–8 dan gambar batas untuk 64 pompa</h3></summary>
  <p><strong>Catatan:</strong> Membangun struktur seragam sehingga semua teknisi memahami batas kepemilikan gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemisahan pompa Level 6, subunit seal/bantalan Level 7, dan item Level 8.</p>
  <h4>Poin bahasan</h4><p>Gambar batas satu halaman ditempel di ruang bengkel agar saat kabel motor atau kopling rusak, semua orang sepakat mencatatnya tepat pada unit Level 6 yang benar.</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki 6–8; batas kotak pompa; 18 kode mode gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tag Level 6 tunggal per pompa lengkap dengan atribut daya, fluida, dan RPM. 2. Buat daftar subunit baku (<em>driver</em>, <em>seal</em>, <em>bearing</em>, <em>impeller</em>, <em>casing</em>). 3. Sahkan daftar pendek 14 kode mode gagal pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seluruh 64 pompa kini memiliki atribut lengkap 100% termasuk jenis fluida (air proses vs larutan asam) yang sebelumnya kosong di buku catatan lama. Latihan: Di level mana letak bantalan bola pada struktur hierarki pompa tersebut?</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin seluruh daftar Lampiran A ISO 14224.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4B dan Bab 5A–5C (ISO 14224, 2016, §7 &amp; §9).</p>
  <h4>Kesalahan umum</h4><p>Membuat daftar 80 kode mode gagal pada pompa hingga teknisi selalu memilih kode pertama saja.</p>
  </details>
  <details>
  <summary><h3>C. Mengonversi catatan WO lama menjadi tabel Mode–Mekanisme–Penyebab</h3></summary>
  <p><strong>Catatan:</strong> Menyelamatkan pelajaran berharga dari 12 bulan histori sebelum format baru berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring 120 tiket pompa terpenting lalu memberi kode ISO 14224 secara retrospektif.</p>
  <h4>Poin bahasan</h4><p>Tidak semua catatan lama bisa dikodekan sempurna (biarkan 'Unknown' bila memang hilang info); tetap beri prioritas pada tiket mahal atau berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengkodean retrospektif; pemisahan MART vs MDT; jujur atas data hilang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil 120 WO pompa berkategori CM dalam setahun terakhir. 2. Isi kolom Mode, Mekanisme, Penyebab, dan Keparahan sejauh bukti teks mengizinkan. 3. Jangan menebak penyebab bila catatan lama benar-benar kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 120 WO lama, 88 tiket (73%) berhasil dikodekan akurat sehingga langsung terlihat 2 mode terbesar: kebocoran luar (<code>ELU</code>) 41 kasus dan getaran tinggi (<code>VIB</code>) 23 kasus. Latihan: Mengapa membiarkan 27% tiket lama tetap berkode 'Unknown' lebih jujur daripada menebak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas otomatisasi penandaan teks memakai AI.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6A–6D pada data nyata (ISO 14224, 2016, §7 &amp; §9).</p>
  <h4>Kesalahan umum</h4><p>Memaksa mengisi penyebab palsu pada seluruh tiket lama agar grafik terlihat 100% lengkap.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung metrik bersih per subkelompok fluida dan membandingkan ke OREDA</h3></summary>
  <p><strong>Catatan:</strong> Menemukan fokus perbaikan tercepat dari perbandingan yang setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung λ̂ = r/T per 10⁶ jam untuk pompa air bersih vs pompa larutan asam.</p>
  <h4>Poin bahasan</h4><p>Setelah dipisah berdasarkan atribut fluida, pompa air bersih ternyata sangat andal sedangkan pompa asam jauh melampaui batas atas OREDA.</p>
  <h4>Definisi &amp; notasi</h4><p>Stratifikasi fluida; λ̂ lokal vs rentang OREDA.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung total jam operasi aktif masing-masing kelompok (40 pompa air ≈ 320.000 jam; 24 pompa asam ≈ 180.000 jam). 2. Hitung laju gagal <em>Critical</em> keduanya. 3. Bandingkan secara adil terhadap rentang <em>Lower–Mean–Upper</em> OREDA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa air mencatat 12,5 per 10⁶ jam (sehat), sedangkan pompa asam mencatat 83,3 per 10⁶ jam (jauh di atas batas normal) sehingga anggaran perbaikan difokuskan tepat pada 24 pompa asam. Latihan: Mengapa jika kedua kelompok digabung angkanya tampak 'sedang-sedang saja'?</p>
  <h4>Batas Cakupan</h4><p>Angka perbandingan OREDA bersifat ilustratif metode.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 11A dan Bab 12A–12B (ISO 14224, 2016, §7 &amp; §9).</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata tunggal 64 pompa yang menyamarkan masalah parah pada pompa kimia.</p>
  </details>
  <details>
  <summary><h3>E. Dampak bisnis setelah 6 bulan penerapan standar ISO 14224</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan hasil nyata disiplin pengkodean terhadap biaya perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur penurunan waktu henti pompa asam dan kenaikan kelengkapan data bengkel.</p>
  <h4>Poin bahasan</h4><p>Berbekal data terstandar, tim keandalan segera menjustifikasi penggantian material seal dan pelapisan rumah pompa pada 24 unit kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan data 94%; penurunan downtime; kesiapan perluasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan kelengkapan data WO sebelum (20%) vs sesudah (94%). 2. Catat penurunan jumlah kejadian <code>ELU</code> pompa asam selama 6 bulan. 3. Perluas template ISO 14224 yang sudah teruji ke kelas kompresor dan motor listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fokus perbaikan pada 24 pompa asam menurunkan waktu henti pompa pabrik sebesar 52% dalam 6 bulan tanpa menambah jumlah teknisi bengkel. Latihan: Kelas mesin kedua apa yang paling bernilai untuk distandarkan berikutnya di pabrik proses?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit sertifikasi ISO 55001.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus 1 sebelum masuk templat data praktis Bab 14 (ISO 14224, 2016, §7 &amp; §9).</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan pemeliharaan data setelah proyek 90 hari selesai sehingga kualitas kembali turun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 2 & Templat Praktis Spreadsheet Standar Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rancangan tabel siap pakai agar tim langsung dapat menerapkan struktur ISO 14224 dan kalkulasi OREDA tanpa biaya besar.</p>
  <details>
  <summary><h3>A. Merancang 3 tab relasional spreadsheet ISO 14224 (Aset, Gagal, Perawatan)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tata letak kolom rapi yang mencerminkan arsitektur basis data logis Bab 8B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan `Tab_Aset`, `Tab_Kegagalan`, dan `Tab_Perawatan` dengan kunci ID unik.</p>
  <h4>Poin bahasan</h4><p>Tiga tab terhubung menggunakan fitur validasi daftar (<em>Data Validation</em>) mencegah salah ketik kode sekaligus membuat pembaruan data bulanan sangat cepat.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Tab_Aset</code>; <code>Tab_Kegagalan</code>; <code>Tab_Perawatan</code>; <code>Tab_Kamus</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isi `Tab_Aset` dengan ID Unik, Kelas ISO, Subunit, Daya, Fluida, Mode Operasi, dan Jam Meter. 2. Isi `Tab_Kegagalan` mengacu ke ID Unik + Mode/Mekanisme/Penyebab/Keparahan. 3. Isi `Tab_Perawatan` mengacu ke ID Tiket + PM/CM + MART + MDT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai validasi dropdown dari `Tab_Kamus` menghilangkan variasi salah eja seperti 'Bocor', 'bocor luar', dan 'merembes' menjadi satu kode baku `ELU`. Latihan: Kunci kolom apa yang menghubungkan `Tab_Kegagalan` kembali ke `Tab_Aset`?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fitur basis data relasional untuk >10.000 aset.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan Bab 8B secara langsung (ISO 14224, 2016, §9.3).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan daftar kamus kode di dokumen Word terpisah dari file spreadsheet kerja.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun lembar hitung laju gagal, MTBF, dan selang kepercayaan otomatis</h3></summary>
  <p><strong>Catatan:</strong> Mengotomatiskan rumus HPP dan chi-square agar bebas salah hitung manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan fungsi `COUNTIFS`, `SUMIFS`, dan `CHISQ.INV` untuk menghitung per kelas aset (IEC 60605-4).</p>
  <h4>Poin bahasan</h4><p>Begitu teknisi menambahkan baris kejadian gagal atau jam operasi baru, tabel ringkasan laju gagal per 10⁶ jam dan selang kepercayaan 90% langsung diperbarui.</p>
  <h4>Definisi &amp; notasi</h4><p><code>COUNTIFS</code>; <code>SUMIFS</code>; <code>CHISQ.INV</code>; per 10⁶ jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung total jam T per kelas aset memakai `SUMIFS`. 2. Hitung jumlah gagal `Critical` r memakai `COUNTIFS`. 3. Hitung `λ = (r/T)*10^6`, `MTBF = T/r`, serta batas bawah/atas chi-square untuk derajat bebas `2r` dan `2r+2`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu perubahan status tiket dari `Degraded` ke `Critical` otomatis menggeser λ̂ pompa dari 18,7 menjadi 25,0 per 10⁶ jam tanpa menyentuh rumus secara manual. Latihan: Formula apa yang dipakai bila `r = 0` agar tidak muncul galat `#DIV/0!`?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kode makro VBA Excel kompleks.</p>
  <h4>Keterkaitan</h4><p>Mengotomatiskan rumus Bab 11A–11C (ISO 14224, 2016, §9.3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagian langsung `T/r` tanpa menangani skenario nol kegagalan (`IF(r=0,...)`).</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus mini: menghitung ketersediaan awal blok pompa paralel memakai OREDA</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana angka standar diubah menjadi keputusan desain cadangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan angka generik laju gagal dan waktu perbaikan untuk membandingkan 1×100% vs 2×100% pompa.</p>
  <h4>Poin bahasan</h4><p>Pada konfigurasi 1 pompa tunggal, setiap kerusakan langsung menghentikan produksi; konfigurasi 2 pompa paralel (1 jalan + 1 siaga) memangkas waktu henti tak terduga secara drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Skenario 1×100% vs 2×100%; ketersediaan A_i = MTBF/(MTBF+MDT).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil data ilustratif pompa tunggal: λ = 25 per 10⁶ jam (MTBF = 40.000 jam) dan MDT lokal = 24 jam. 2. Hitung A_1 = 40.000 / 40.024 ≈ 99,94% (downtime ≈ 5,3 jam/tahun). 3. Bandingkan bila MDT melonjak menjadi 168 jam karena tanpa stok lokal → A_1 turun ke 99,58% (≈ 36,6 jam/tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Contoh ini membuktikan pada pompa yang sudah andal, memangkas waktu tunggu suku cadang dari 7 hari ke 1 hari memberi dampak ketersediaan 7× lebih cepat dan jauh lebih murah dibanding membeli pompa cadangan kedua penuh. Latihan: Hitung downtime tahunan bila MDT = 72 jam.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan rinci Markov untuk sistem paralel kompleks berada pada Blueprint Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 10 langsung ke penerapan RAM (Blueprint Buku 07) (ISO 14224, 2016, §9.3).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pompa kedua siaga selalu 100% berhasil menyala tanpa mempertimbangkan laju gagal start (FTS).</p>
  </details>
  <details>
  <summary><h3>D. Menambahkan tab perbandingan Benchmarking vs OREDA secara visual</h3></summary>
  <p><strong>Catatan:</strong> Mempermudah presentasi tahunan dengan grafik batang dan garis batas atas–bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan nilai lokal, `Lower`, `Mean`, dan `Upper` pada satu tabel ringkas per kelas aset.</p>
  <h4>Poin bahasan</h4><p>Grafik visual langsung menampakkan aset mana yang butuh perhatian segera tanpa memaksa direksi membaca puluhan angka desimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel benchmarking; indikator warna risiko; catatan edisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan angka referensi <em>Lower/Mean/Upper</em> beserta edisi sumbernya. 2. Hitung rasio `λ_lokal / λ_OREDA_Mean`. 3. Tandai merah bila rasio &gt; 1,5 atau melewati batas <em>Upper</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rasio `λ_lokal / λ_OREDA` pompa asam sebesar 2,4 (merah) langsung menjadi headline utama halaman satu laporan manajemen tahunan. Latihan: Mengapa kolom 'Edisi &amp; Halaman Sumber' wajib dicantumkan di sebelah angka OREDA?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan desain presentasi korporat umum.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan Bab 12E (ISO 14224, 2016, §9.3).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan angka referensi tanpa keterangan tahun publikasi atau basis waktu.</p>
  </details>
  <details>
  <summary><h3>E. Aturan pengendalian versi dan arsip tahunan templat spreadsheet</h3></summary>
  <p><strong>Catatan:</strong> Mencegah hilangnya histori perbandingan dari tahun ke tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengunci satu salinan arsip *snapshot* (<em>read-only</em>) setiap penutupan akhir tahun buku.</p>
  <h4>Poin bahasan</h4><p>Dengan membekukan arsip tahunan (`RM_Data_2026_Final.xlsx`), tren keandalan 5 tahun berturut-turut tetap aman meski rumus atau daftar kode diperbaiki pada tahun berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Annual snapshot</em>; kontrol versi; penamaan berkas baku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan pola penamaan `RM_Data_YYYY_vN.xlsx` yang jelas. 2. Simpan salinan arsip PDF/CSV akhir tahun di folder terkunci. 3. Mulai tahun baru dengan tetap menjaga keseragaman ID peralatan Level 6.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arsip tahunan rapi memungkinkan tim menunjukkan grafik penurunan laju gagal pompa selama 4 tahun berturut-turut (68 → 49 → 34 → 21 per 10⁶ jam) saat audit manajemen. Latihan: Mengapa menimpa terus file tahun sebelumnya tanpa arsip berisiko merusak audit?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem backup cloud enterprise.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kesiapan tata kelola data dan audit Bab 15 (ISO 14224, 2016, §9.3).</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan seluruh staf mengedit angka histori tahun lalu yang sudah disahkan manajemen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Tata Kelola Kontrak, Spesifikasi Proyek, dan Audit Standar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana menuliskan syarat IEC 60300 dan ISO 14224 di dalam dokumen tender serta memeriksanya saat audit.</p>
  <details>
  <summary><h3>A. Menulis klausul penyerahan data ISO 14224 dalam kontrak OEM/EPC</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kontraktor proyek baru menyerahkan daftar aset siap pakai sejak hari pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyertakan kewajiban format data induk (Level 6–8, atribut, gambar batas) di dalam dokumen pengadaan.</p>
  <h4>Poin bahasan</h4><p>Bila syarat ini lupa ditulis saat tender, pemilik pabrik harus mengeluarkan ratusan jam lembur setelah serah terima untuk mengetik ulang seluruh manual peralatan ke dalam CMMS.</p>
  <h4>Definisi &amp; notasi</h4><p>Klausul serah terima data; format CSV/Excel baku; daftar atribut wajib.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lampirkan templat Excel ISO 14224 kosong sebagai bagian dokumen tender (RFQ). 2. Wajibkan kontraktor mengisinya untuk seluruh peralatan Level 6 sebelum gerbang serah terima mekanis. 3. Jadikan kelengkapan data sebagai syarat pembayaran akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mewajibkan kontraktor menyerahkan daftar 450 aset berformat ISO 14224 saat serah terima proyek memangkas waktu penyiapan CMMS pabrik baru dari 6 bulan menjadi 2 minggu. Latihan: Atribut apa yang wajib diminta dari OEM saat membeli pompa baru?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan aspek hukum umum pengadaan proyek EPC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spesifikasi persyaratan IEC 60300-3-4 (Bab 3C) (IEC 60300-1, 2024; ISO 14224, 2016).</p>
  <h4>Kesalahan umum</h4><p>Baru meminta data terstruktur kepada kontraktor setelah seluruh nilai kontrak dilunasi 100%.</p>
  </details>
  <details>
  <summary><h3>B. Menilai mutu studi RAM konsultan luar berbasis kepatuhan standar</h3></summary>
  <p><strong>Catatan:</strong> Menghindari membayar mahal laporan RAM yang angkanya tak bisa ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa 5 kriteria wajib: sumber data jelas, batas tak ganda, basis waktu tepat, analisis sensitivitas, dan transparansi asumsi.</p>
  <h4>Poin bahasan</h4><p>Laporan konsultan yang baik selalu menampilkan tabel masukan lengkap sehingga insinyur internal bisa memverifikasi ulang setiap angkanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjauan laporan konsultan; keterlacakan angka masukan; uji sensitivitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Minta lampiran tabel seluruh nilai λ, MDT, dan sumber halaman OREDA/IEC yang dipakai. 2. Pastikan gambar batas tidak menimbulkan hitungan ganda. 3. Cek apakah skenario <em>Upper/Lower</em> ikut disajikan untuk peralatan kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tinjauan kritis mengungkap laporan konsultan mencampur laju gagal <em>Calendar Time</em> dengan <em>Operating Time</em> dan menyembunyikan asumsi suku cadang — dikembalikan untuk diperbaiki sebelum diterima. Latihan: Mengapa satu tabel lampiran asumsi wajib ada di setiap studi RAM?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengadaan jasa konsultansi teknis secara hukum.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10E pada pemeriksaan pihak ketiga (IEC 60300-1, 2024; ISO 14224, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menerima laporan RAM 100 halaman hanya karena angka akhirnya tampak sesuai harapan manajemen.</p>
  </details>
  <details>
  <summary><h3>C. Kepatuhan lisensi dan etika sitasi standar berhak cipta (IEC, ISO, OREDA)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga profesionalisme dan menghindari pelanggaran hak cipta standar internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami aturan sitasi sah: sebut nomor standar, tahun/edisi, dan pasal tanpa menyalin utuh tabel berbayar.</p>
  <h4>Poin bahasan</h4><p>Standar IEC, ISO, dan buku OREDA adalah karya berhak cipta resmi; organisasi wajib memiliki lisensi legal bila menyalin tabel angka atau menerapkannya secara kontrak formal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sitasi sah; hak cipta standar; versi/edisi terbaru.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selalu tulis edisi dan tahun terbit (mis. `ISO 14224:2016`, `IEC 60300-1:2024`, `OREDA 6th ed. 2015`). 2. Jangan mempublikasikan pindaian tabel OREDA penuh di dokumen terbuka. 3. Simpan daftar standar berlisensi aktif yang dimiliki perusahaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mencantumkan rujukan presisi 'ISO 14224:2016, Klausul 7' dalam laporan internal jauh lebih profesional dan sah daripada menempel tangkapan layar penuh halaman standar berbayar. Latihan: Mengapa menuliskan tahun terbit standar wajib dilakukan di setiap dokumen rekayasa?</p>
  <h4>Batas Cakupan</h4><p>Bukan merupakan nasihat hukum kekayaan intelektual formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar etika penulisan seluruh dokumen keandalan.</p>
  <h4>Kesalahan umum</h4><p>Menyalin angka dari tabel internet tak bertanggal lalu mengklaimnya sebagai angka resmi OREDA terbaru.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan bukti audit kualitas data keandalan secara berkala</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa data yang dipakai menghitung MTBF pabrik benar-benar utuh dan jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan audit tahunan mencakup kelengkapan, kepatuhan kode, dan rekonsiliasi jam meter.</p>
  <h4>Poin bahasan</h4><p>Audit ringan setengah hari per tahun menjaga kepercayaan penuh manajemen puncak terhadap setiap rekomendasi anggaran pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit tahunan; skor kelengkapan; rencana perbaikan data.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil 20 sampel acak tiket CM/FR tahun berjalan. 2. Uji lima dimensi kualitas ISO 14224 Klausul 7 (Bab 8A). 3. Publikasikan skor mutu data dan target peningkatan kecil untuk tahun berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit tahunan menaikkan skor kepatuhan kode ISO 14224 pabrik dari 68% di tahun pertama menjadi 93% di tahun ketiga. Latihan: Sebutkan 2 tanda peringatan yang sering ditemukan saat mengaudit jam operasi meter.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit eksternal sertifikasi ISO 55001.</p>
  <h4>Keterkaitan</h4><p>Menunjang keberlanjutan Bab 8A dan Bab 13E (IEC 60300-1, 2024; ISO 14224, 2016).</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah memeriksa kembali apakah daftar aset dan kode masih cocok dengan kondisi nyata pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Menyelaraskan tata kelola data dengan pembaruan standar masa depan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sistem pabrik tetap mutakhir saat IEC atau ISO menerbitkan edisi revisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau perubahan berkala seperti IEC 60300-1:2024, IEC 60300-3-10:2025, dan draf edisi baru 3-2.</p>
  <h4>Poin bahasan</h4><p>Perubahan standar jarang membuang data lama Anda; struktur hierarki aset dan catatan waktu bersih tetap bernilai lintas dekade selama terdokumentasi rapi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan standar; migrasi ringan; ketahanan data jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau daftar standar acuan internal setiap 2–3 tahun sekali. 2. Petakan perubahan istilah atau kode baru bila ada edisi revisi resmi. 3. Hindari perubahan mendadak struktur data di tengah tahun pelaporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat IEC 60300-1:2024 memperluas fokus ke elemen data dan software, tim cukup menambah kolom kategori terkait tanpa membongkar arsip mekanis 10 tahun sebelumnya. Latihan: Mengapa menyimpan data dalam format terbuka CSV/JSON melindungi data terhadap pergantian standar dan software?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prediksi rincian draf standar belum terbit.</p>
  <h4>Keterkaitan</h4><p>Menutup blok tata kelola menuju sintesis praktis Bab 16–18 (IEC 60300-1, 2024; ISO 14224, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan referensi standar yang sudah ditarik (<em>withdrawn</em>) tetap terpasang di kontrak baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Integrasi Lintas Disiplin dan Kesalahan Umum Standar Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kesalahan paling sering ditemui dalam penerapan IEC 60300, ISO 14224, dan OREDA agar pembaca terhindar dari jebakan mahal.</p>
  <details>
  <summary><h3>A. Salah kaprah: mengira membeli software CMMS otomatis membuat data berstandar</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa standar berada pada disiplin definisi, bukan pada merek aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan alat penyimpan (software) dari aturan klasifikasi (ISO 14224) dan tata kelola (IEC 60300).</p>
  <h4>Poin bahasan</h4><p>Memasukkan data berantakan ke CMMS modern hanya menghasilkan data berantakan yang lebih cepat; aturan batas, kode, dan jam operasi harus disepakati manusia lebih dulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Disiplin data vs perangkat lunak; <em>garbage in garbage out</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bangun taksonomi aset dan kamus kode di atas kertas/Excel sebelum konfigurasi CMMS. 2. Latih tim mengenai arti tiap kode sebelum sistem dibuka. 3. Jalankan audit mutu rutin tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pabrik menghabiskan USD 150.000 membeli CMMS baru namun tetap gagal menghitung MTBF karena tidak satu pun kode mode gagal ISO 14224 dimasukkan ke menu sistem. Latihan: Urutan mana yang benar: desain kamus data dulu atau beli aplikasi dulu?</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi teknis modul CMMS dibahas pada Blueprint Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 1A dan Bab 8B (ISO 14224, 2016, §7–§8).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan perancangan kode kegagalan sepenuhnya kepada vendor TI tanpa melibatkan insinyur mesin.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan mencampur data berbagai pabrik atau tahun tanpa stratifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah rata-rata global menyembunyikan anomali penting di satu lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemeriksaan keseragaman lingkungan, beban, dan umur mesin sebelum menggabungkan data.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan pompa baru tahun ke-1 dengan pompa tua tahun ke-12, atau pabrik iklim kering dengan pabrik pesisir garam, mengaburkan risiko nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Homogenitas data; stratifikasi wajib; bias agregasi (<em>Simpson's paradox</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan data berdasarkan lingkungan, usia, dan konfigurasi sebelum menjumlahkannya. 2. Uji apakah laju gagal tiap kelompok sebanding. 3. Laporkan angka terpisah bila perbedaan antar-kelompok melampaui 2×.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rata-rata gabungan menunjukkan pompa pabrik 'sehat', tetapi setelah dipecah ternyata satu gedung memiliki laju gagal 5× lebih buruk akibat lantai tergenang uap asam. Latihan: Beri 1 contoh risiko jika menggabungkan data 2 generasi desain pompa berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan regresi risiko proporsional Cox penuh.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan atribut induk Bab 5C (ISO 14224, 2016, §7–§8).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan seluruh data 10 tahun sekaligus demi memperoleh angka sampel besar.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan kejadian gagal saat start-up dan shutdown transien</h3></summary>
  <p><strong>Catatan:</strong> Menangkap beban puncak sesaat yang sering memicu persentase kerusakan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kegagalan selama kondisi tunak (<em>steady state</em>) dari transien start/stop.</p>
  <h4>Poin bahasan</h4><p>Banyak pompa, motor, dan turbin rusak tepat saat dinyalakan atau dimatikan karena lonjakan arus, ekspansi termal, atau kavitasi sesaat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan transien; <em>start-stop cycles</em>; <code>FTS</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambahkan kolom kondisi operasi saat kejadian (<em>Running / Starting / Stopping / Standby Test</em>). 2. Lacak jumlah siklus start bagi mesin yang sering hidup-mati. 3. Analisis apakah laju gagal berkorelasi lebih kuat dengan jumlah start daripada jam jalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Analisis membuktikan 60% kegagalan motor kipas bertepatan dengan lonjakan arus saat start-up — mengarahkan solusi ke pemasangan <em>soft starter</em> bukan sekadar mengganti motor. Latihan: Mengapa penyebut 'jumlah start' lebih tajam untuk kasus ini dibanding jam operasi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kelelahan termomekanis rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep <em>exposure data</em> Bab 5D (ISO 14224, 2016, §7–§8).</p>
  <h4>Kesalahan umum</h4><p>Membuang kegagalan saat start-up karena dianggap 'belum masuk jam operasi normal'.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari bias kelangsungan hidup (survivorship bias) pada aset tua</h3></summary>
  <p><strong>Catatan:</strong> Memastikan aset yang sudah dibuang dini tidak hilang dari riwayat statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan data historis unit yang sudah dipensiunkan atau diganti permanen di arsip statistik.</p>
  <h4>Poin bahasan</h4><p>Jika 5 pompa buruk sudah dibuang dan dihapus dari daftar CMMS sehingga tersisa hanya 15 pompa awet, angka keandalan kelas pompa itu akan tampak jauh lebih bagus dari kenyataan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Survivorship bias</em>; status <em>decommissioned</em>; keutuhan sejarah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jangan pernah menghapus permanen record aset yang dipensiunkan — ubah statusnya menjadi <em>Inactive/Decommissioned</em>. 2. Sertakan jam operasi dan kegagalannya saat menghitung histori periode ia masih hidup. 3. Pisahkan hanya untuk pelacakan aset aktif saat ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memulihkan arsip 4 mesin cacat yang pernah dipensiunkan dini mengungkap laju gagal sesungguhnya 35% lebih tinggi dari yang selama ini dilaporkan. Latihan: Bagaimana cara membedakan status 'Non-aktif' untuk pelacakan stok vs statistik historis?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan aturan penghapusan buku akuntansi aset tetap.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi pengumpulan data sepanjang siklus hidup Bab 1E (ISO 14224, 2016, §7–§8).</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh riwayat mesin rusak parah dari sistem begitu unit pengganti dipasang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan 6 prinsip emas membangun sistem data keandalan yang awet</h3></summary>
  <p><strong>Catatan:</strong> Menjadi pengingat singkat bagi tim di setiap tinjauan tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum enam aturan: Mulai kecil, Batas jelas, Pisah Mode/Mekanisme/Penyebab, Catat jam aktif, Selalu sertakan rentang ketidakpastian, dan Tutup loop keputusan.</p>
  <h4>Poin bahasan</h4><p>Enam prinsip sederhana ini cukup untuk membawa pabrik mana pun dari catatan kertas acak menuju sistem data berstandar internasional yang dipercaya.</p>
  <h4>Definisi &amp; notasi</h4><p>6 prinsip emas; disiplin berkelanjutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan prinsip 1–3 pada bulan pertama perancangan. 2. Jaga prinsip 4–5 setiap kali menerbitkan angka laporan. 3. Pastikan prinsip 6 hidup agar tim melihat manfaat nyata data mereka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengaudit setiap laporan tahunan memakai 6 prinsip emas ini menjaga mutu analisis konsisten meski terjadi pergantian insinyur keandalan. Latihan: Prinsip mana dari keenamnya yang paling mendesak diperbaiki di tempat kerja Anda?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang uraian panjang masing-masing standar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju perencanaan penerapan 30 hari di Bab 17 (ISO 14224, 2016, §7–§8).</p>
  <h4>Kesalahan umum</h4><p>Mengejar kelengkapan 100% semua kolom sejak hari pertama hingga tim kelelahan dan menyerah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Peta Jalan Penerapan 90 Hari Standar Data di Organisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun langkah konkret bertahap bagi insinyur atau manajer pemeliharaan untuk menerapkan IEC 60300, ISO 14224, dan OREDA.</p>
  <details>
  <summary><h3>A. Hari 1–30: Menetapkan tujuan, batas perintis, dan kamus kode ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun fondasi konseptual ringan bersama operasi dan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan target bisnis (IEC 60300-1) dan membuat kamus awal 2 kelas peralatan (ISO 14224).</p>
  <h4>Poin bahasan</h4><p>Fokus awal pada 2 kelas peralatan berbiaya downtime terbesar menghasilkan bukti nilai cepat tanpa mengganggu seluruh pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase 1 (30 hari); 2 kelas perintis; gambar batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sepakati 2 kelas mesin kritis bersama manajer pabrik. 2. Gambar diagram batas Level 6 dan susun daftar 15–18 kode mode gagal masing-masing. 3. Siapkan 3 tab spreadsheet perintis beserta daftar dropdown valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 30 hari pertama, pabrik sudah memiliki kamus standar untuk pompa dan kompresor lengkap dengan gambar batas satu halaman yang disetujui tim mekanik dan listrik. Latihan: Apa kriteria memilih 2 kelas peralatan perintis terbaik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penganggaran TI jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2B, Bab 4–6, dan Bab 14A (ISO 14224, 2016, §7; OREDA, 2015).</p>
  <h4>Kesalahan umum</h4><p>Mencoba membakukan 30 kelas mesin sekaligus dalam satu bulan pertama.</p>
  </details>
  <details>
  <summary><h3>B. Hari 31–60: Pelatihan teknisi, pengumpulan aktif, dan audit dini</h3></summary>
  <p><strong>Catatan:</strong> Menghidupkan pencatatan nyata di lapangan sambil memperbaiki hambatan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kolektor data (45 menit) dan meninjau 15 WO pertama untuk meluruskan pemahaman kode.</p>
  <h4>Poin bahasan</h4><p>Umpan balik ramah pada dua minggu pertama mencegah kesalahan pengkodean menjadi kebiasaan permanen.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase 2 (60 hari); tinjauan 15 WO awal; panduan saku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagikan kartu saku laminasi kode mode gagal. 2. Wajibkan pencatatan jam meter, MART/MDT, dan kode mode untuk setiap CM pada 2 kelas perintis. 3. Koreksi bersama kekeliruan awal pada rapat singkat mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tinjauan 15 WO awal menangkap kebingungan kecil antara kode <code>ELU</code> (bocor proses) dan <code>ELP</code> (bocor pelumas) — satu contoh foto langsung menyelesaikan masalah untuk seterusnya. Latihan: Mengapa koreksi ramah di minggu ke-2 jauh lebih efektif dibanding audit ketat di bulan ke-6?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan administrasi penggantian shift pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7 dan Bab 8E (ISO 14224, 2016, §7; OREDA, 2015).</p>
  <h4>Kesalahan umum</h4><p>Meluncurkan sistem baru lalu menghilang selama 2 bulan sebelum mengecek kualitas isian.</p>
  </details>
  <details>
  <summary><h3>C. Hari 61–90: Perhitungan perdana, benchmarking OREDA, dan laporan hasil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan nilai bisnis nyata standar data kepada pimpinan perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju gagal bersih, selang kepercayaan, dan perbandingan awal terhadap tolok ukur OREDA.</p>
  <h4>Poin bahasan</h4><p>Laporan perdana hari ke-90 langsung memperlihatkan kelas mana yang berkinerja sehat dan perbaikan spesifik apa yang layak didanai.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase 3 (90 hari); laporan 1 halaman; rekomendasi anggaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Audit kelengkapan dan bersihkan anomali jam meter. 2. Hitung λ̂, MTBF, selang 90%, dan median/P90 waktu perbaikan. 3. Presentasikan grafik perbandingan OREDA dan 2 rekomendasi perbaikan pada rapat manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan hari ke-90 membuktikan 1 perbaikan seal terarah pada pompa asam sanggup memangkas downtime senilai USD 18.000/tahun — membuka dukungan penuh perluasan standar ke 6 kelas mesin lain. Latihan: Apa isi wajib 1 halaman laporan hari ke-90?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan proyeksi finansial korporat multi-tahun.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 11–12 dan Bab 14D (ISO 14224, 2016, §7; OREDA, 2015).</p>
  <h4>Kesalahan umum</h4><p>Hanya mempresentasikan 'berapa banyak kode telah dibuat' tanpa menunjukkan temuan perbaikan nyata.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga disiplin jangka panjang setelah hari ke-90 lewat tinjauan rutin</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan kualitas data bagian wajar dari budaya pemeliharaan harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan cek mutu data ke rapat bulanan dan audit tahunan sederhana.</p>
  <h4>Poin bahasan</h4><p>Tanpa tinjauan rutin, pengisian kode perlahan kembali melonggar saat teknisi sibuk menghadapi gangguan musiman atau pergantian staf baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Ritme bulanan/tahunan; orientasi staf baru; perbaikan bertahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambahkan 10 menit cek skor kelengkapan data pada rapat pemeliharaan bulanan. 2. Masukkan pengenalan kartu kode ISO 14224 ke daftar orientasi teknisi baru. 3. Perluas bertahap ke kelas peralatan berikutnya setiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rutinitas cek bulanan 10 menit berhasil mempertahankan tingkat kelengkapan data di atas 92% selama lebih dari 3 tahun berturut-turut meski ada pergantian 30% staf. Latihan: Siapa yang paling tepat menjaga ritme cek 10 menit bulanan tersebut?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan audit sertifikasi ISO 55001.</p>
  <h4>Keterkaitan</h4><p>Menutup peta jalan implementasi sebelum sintesis akhir Bab 18 (ISO 14224, 2016, §7; OREDA, 2015).</p>
  <h4>Kesalahan umum</h4><p>Menganggap standar data sebagai proyek sekali selesai tanpa perawatan rutin.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kesiapan perluasan standar ke seluruh pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah proyek perintis sudah cukup matang untuk direplikasi luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa 5 syarat: kelengkapan ≥90%, kode 'Other' &lt;15%, pemilik jelas, panduan ringkas siap, dan dukungan manajemen aktif.</p>
  <h4>Poin bahasan</h4><p>Memperluas sistem yang masih pincang hanya akan memperbanyak kebingungan; pastikan 2 kelas perintis stabil terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat replikasi; stabilitas perintis; perluasan bertahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji kelima syarat pada 2 kelas peralatan perintis. 2. Perbaiki hambatan yang masih tersisa di formulir atau pelatihan. 3. Replikasikan ke kelompok peralatan berikut dengan pola 30–60–90 hari yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menunda perluasan 3 minggu hingga kode 'Other' turun dari 24% ke 9% mencegah penyebaran daftar kode lemah ke seluruh 8 gedung pabrik. Latihan: Syarat mana dari kelima tersebut yang paling penting dipenuhi sebelum pindah ke kelas kompresor?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan strategi implementasi perangkat lunak multi-negara.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju penutup dan pustaka utama Bab 18 (ISO 14224, 2016, §7; OREDA, 2015).</p>
  <h4>Kesalahan umum</h4><p>Memaksa replikasi serentak seluruh pabrik walau proyek perintis belum mencapai 60% kelengkapan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Standar Data dan Pustaka Otoritatif</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum keterkaitan utuh IEC 60300, ISO 14224, dan OREDA sekaligus mengarahkan pembaca ke sumber resmi.</p>
  <details>
  <summary><h3>A. Matriks ringkas: kapan membuka IEC 60300, ISO 14224, atau OREDA</h3></summary>
  <p><strong>Catatan:</strong> Memberi panduan keputusan cepat 10 detik bagi insinyur teknik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan 6 kebutuhan umum proyek langsung ke standar dan bagian yang tepat.</p>
  <h4>Poin bahasan</h4><p>Satu matriks cepat menghapus keraguan saat menyusun tender, membangun CMMS, menjalankan studi RAM, atau melakukan audit internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks rujukan cepat; keselarasan standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rencana/tata kelola program → IEC 60300-1:2024. 2. Skema pengumpulan data umum → IEC 60300-3-2:2004. 3. Hierarki, batas, dan kode peralatan → ISO 14224:2016. 4. Nilai awal laju gagal &amp; repair time → OREDA (2015).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika harus menghitung availability pabrik baru dalam 1 minggu, Anda langsung memakai kerangka IEC 60300-1, batas ISO 14224, dan angka awal OREDA (2015). Latihan: Standar mana yang Anda rujuk jika ingin menstandarkan pencatatan aktivitas perawatan di CMMS?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan isi detail standar berhak cipta.</p>
  <h4>Keterkaitan</h4><p>Menyintesis keseluruhan Blueprint Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari angka laju gagal pompa di dalam IEC 60300-1 atau mencari prinsip bisnis di OREDA.</p>
  </details>
  <details>
  <summary><h3>B. Menghubungkan Buku 10 ke seluruh ekosistem rumpun Teknik Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran data berstandar sebagai urat nadi buku-buku keandalan lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana Buku 10 memasok bahasa dan angka bagi Buku 05–09 serta Buku 18–20.</p>
  <h4>Poin bahasan</h4><p>Buku 07 (RAM) membutuhkan angka λ dan MDT dari Buku 10; Buku 08 (Pertumbuhan) membutuhkan jam aktif bersih; Buku 09 (FRACAS) memakai kode kegagalan baku ISO 14224.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinergi seri Teknik Keandalan; aliran data bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Buku 10 untuk membangun pondasi definisi dan kualitas data. 2. Terapkan pada pencatatan tiket di Buku 09 (FRACAS). 3. Olah angka bersihnya untuk pertumbuhan (Buku 08) dan pemodelan sistem (Buku 07).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu perbaikan kamus kode berbasis Buku 10 sekaligus menaikkan akurasi grafik Crow-AMSAA (Buku 08), FRB (Buku 09), dan optimasi suku cadang RAM (Buku 07). Latihan: Buku mana dalam seri ini yang paling langsung memanfaatkan kolom MART dan MDT dari ISO 14224?</p>
  <h4>Batas Cakupan</h4><p>Isi rinci buku tetangga berada di berkas blueprint masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kohesi seluruh seri Teknik Keandalan (IEC 60300-1, 2024; ISO 14224, 2016; OREDA, 2015).</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan proyek RAM, FRACAS, dan CMMS menggunakan tiga kamus kode berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan rumus dan satuan kunci pengolahan data keandalan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar cepat konversi satuan dan rumus estimasi dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghimpun λ = r/T, MTBF = T/r, konversi per 10⁶ jam vs per tahun, chi-square r = 0, serta A_i.</p>
  <h4>Poin bahasan</h4><p>Kesalahan paling mahal dalam rekayasa data kerap berasal dari salah konversi satuan 10⁶ jam atau salah memilih penyebut jam operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>λ (per 10⁶ jam); 1 tahun = 8.760 jam kalender; r = 0 → T/2,303 (90%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selalu tulis satuan eksplisit di sebelah setiap angka laju gagal. 2. Gunakan `8.760 jam/tahun` untuk basis kalender atau jam jalan aktual untuk basis operasi. 3. Pastikan selang kepercayaan selalu dihitung saat r &lt; 20.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengonversi λ = 20 per 10⁶ jam menjadi tingkat gagal tahunan (operasi penuh 8.760 jam/tahun) memberi 20 × 8.760 / 1.000.000 = 0,175 gagal/tahun. Latihan: Hitung ekspektasi gagal per tahun jika mesin beroperasi hanya 4.000 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat tabel distribusi chi-square panjang.</p>
  <h4>Keterkaitan</h4><p>Menjadi lembar rujukan cepat akhir Blueprint Buku 10 (IEC 60300-1, 2024; ISO 14224, 2016; OREDA, 2015).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konversi satuan saat mencampur data berdimensi per jam dan per tahun.</p>
  </details>
  <details>
  <summary><h3>D. Daftar istilah baku lintas standar (glosarium ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan pemahaman istilah inti dari ketiga rujukan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan secara singkat istilah penting IEC, ISO, dan OREDA.</p>
  <h4>Poin bahasan</h4><p>Glosarium satu halaman ini membantu menyatukan bahasa insinyur mekanik, teknisi perawatan, tim pengadaan, dan konsultan luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Dependability, Taxonomy, Boundary, Failure Mode/Mechanism/Cause, Critical/Degraded/Incipient, MART/MDT, Exposure, PFD.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rujuk glosarium ini saat menulis spesifikasi tender maupun SOP pabrik. 2. Perbarui jika organisasi mengadopsi kelas peralatan baru. 3. Pastikan istilah sama dipakai pada laporan internal dan eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membedakan tegas <em>Failure Mode</em> (apa yang tampak) dari <em>Failure Mechanism</em> (proses fisik) menghilangkan 80% kebingungan pengisian tiket bengkel. Latihan: Jelaskan perbedaan singkat antara MART dan MDT.</p>
  <h4>Batas Cakupan</h4><p>Definisi lengkap resmi mengacu pada IEC 60050-192:2015 dan ISO 14224:2016 Klausul 3.</p>
  <h4>Keterkaitan</h4><p>Mendukung keseragaman komunikasi teknis lintas tim (IEC 60300-1, 2024; ISO 14224, 2016; OREDA, 2015).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan istilah sehari-hari yang berubah-ubah maknanya di tiap departemen.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip etika, keterlacakan, dan keberlanjutan data keandalan</h3></summary>
  <p><strong>Catatan:</strong> Meneguhkan komitmen kejujuran dan keterbukaan dalam pelaporan angka industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip: data jujur, batas jelas, ketidakpastian terlihat, dan hak cipta dihormati.</p>
  <h4>Poin bahasan</h4><p>Kepercayaan terhadap model rekayasa dibangun bertahun-tahun dari konsistensi mencantumkan sumber, edisi, asumsi, dan keterbatasan data secara transparan.</p>
  <h4>Definisi &amp; notasi</h4><p>Etika data; keterlacakan; penghormatan standar berhak cipta.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan selalu sumber, edisi, dan asumsi faktor lingkungan pada setiap laporan RAM. 2. Jangan menghapus catatan kegagalan nyata maupun unit yang dipensiunkan. 3. Hargai lisensi standar resmi IEC, ISO, dan OREDA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan kotak catatan kecil bertuliskan 'Sumber: ISO 14224:2016 + data lokal 2024–2026, n = 6 gagal kritis' menjadikan laporan Anda tahan diuji oleh auditor mana pun. Latihan: Mengapa kejujuran soal lebar selang kepercayaan melindungi karier insinyur?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan aspek hukum umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15C dan Bab 16D (IEC 60300-1, 2024; ISO 14224, 2016; OREDA, 2015).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan catatan sumber angka saat menyalin tabel antar-presentasi proyek.</p>
  </details>
  <details>
  <summary><h3>F. Pustaka rujukan otoritatif untuk pendalaman standar dan data</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh materi buku ke edisi resmi standar internasional terbaru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum peran keempat rujukan di Daftar Pustaka Utama.</p>
  <h4>Poin bahasan</h4><p>Gunakan <strong>IEC 60300-1:2024</strong> untuk tata kelola manajemen dependability terkini; <strong>IEC 60300-3-2:2004</strong> untuk panduan pengumpulan data lapangan; <strong>ISO 14224:2016</strong> untuk hierarki aset, batas, kode kegagalan, dan kualitas data; serta <strong>OREDA Handbook (6th ed., 2015)</strong> untuk rujukan nilai data generik.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar primer; edisi resmi; pembaruan berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa halaman resmi IEC/ISO/OREDA untuk memastikan edisi terbaru yang berlaku. 2. Rujuk klausul asli saat merancang kontrak atau audit formal. 3. Padukan standar global dengan pengalaman lapangan lokal yang terus diperbarui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengombinasikan prinsip manajemen IEC 60300-1:2024 dengan disiplin pengkodean ISO 14224:2016 memberi pabrik kerangka data kelas dunia yang siap tumbuh lintas dekade. Latihan: Sebutkan tahun edisi terbaru IEC 60300-1 yang menjadi acuan utama buku ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan daftar jurnal akademik berbayar.</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 10 dan mengantar ke Daftar Pustaka Utama.</p>
  <h4>Kesalahan umum</h4><p>Merujuk edisi standar usang tanpa memeriksa pembaruan resmi terbaru.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>IEC. (2024).</strong> <em>IEC 60300-1:2024 — Dependability management — Part 1: Managing dependability</em> (4th ed.). Geneva: International Electrotechnical Commission. <a href="https://webstore.iec.ch/en/publication/66489">https://webstore.iec.ch/en/publication/66489</a></li>
  <li><strong>IEC. (2004).</strong> <em>IEC 60300-3-2:2004 — Dependability management — Part 3-2: Application guide — Collection of dependability data from the field</em>. Geneva: International Electrotechnical Commission. <a href="https://webstore.iec.ch/en/publication/1301">https://webstore.iec.ch/en/publication/1301</a></li>
  <li><strong>ISO. (2016).</strong> <em>ISO 14224:2016 — Petroleum, petrochemical and natural gas industries — Collection and exchange of reliability and maintenance data for equipment</em>. Geneva: International Organization for Standardization. <a href="https://standards.iteh.ai/catalog/standards/cen/f764730c-3134-478d-8cc7-073e055d9992/en-iso-14224-2016">https://standards.iteh.ai/catalog/standards/cen/f764730c-3134-478d-8cc7-073e055d9992/en-iso-14224-2016</a></li>
  <li><strong>OREDA Participants / SINTEF &amp; NTNU. (2015).</strong> <em>OREDA: Offshore and Onshore Reliability Data Handbook</em> (6th ed., Vol. 1 &amp; Vol. 2). Trondheim: SINTEF / NTNU. <a href="https://books.google.com/books/about/OREDA.html?id=NuzUsgEACAAJ">https://books.google.com/books/about/OREDA.html?id=NuzUsgEACAAJ</a></li>
</ol>

<h1>Usability Testing: Evaluasi dan Metrics</h1>

<p><strong>Identitas:</strong></p>
<ul>
<li><strong>Nomor &amp; Kode Buku:</strong> Buku 15 — Seri Interaksi Manusia-Komputer dan Desain UX</li>
<li><strong>Bidang:</strong> 08. Ilmu Komputer</li>
<li><strong>Rumpun:</strong> 03. Grafika, Antarmuka, dan Multimedia</li>
<li><strong>Cabang:</strong> Interaksi Manusia-Komputer dan Desain UX</li>
<li><strong>Judul:</strong> Usability Testing: Evaluasi dan Metrics</li>
<li><strong>Jenis Buku:</strong> Panduan Teknis &amp; Praktis (Standalone)</li>
</ul>

<p><strong>Tujuan Buku:</strong> Buku ini membekali desainer produk, peneliti UX, manajer produk, dan pengembang perangkat lunak dengan panduan end-to-end untuk merencanakan, memoderasi, mengukur, menganalisis secara statistik, dan melaporkan evaluasi kegunaan produk digital—mulai dari uji cepat formatif 5 pengguna dan evaluasi heuristik hingga tolok ukur kuantitatif serta eksperimen A/B yang dapat dipercaya di lingkungan startup maupun perusahaan Indonesia.</p>

<p><strong>Batas Cakupan:</strong> Membahas usability testing (evaluasi formatif dan sumatif, perencanaan studi, skenario tugas, moderasi think-aloud, heuristic evaluation dan severity rating, cognitive walkthrough), metrik performa (task success rate, time on task, geometric mean, error rate, lostness, learnability), statistik praktis sampel kecil (Adjusted-Wald CI, Log-Transform CI, uji perbandingan, nilai p dan ukuran efek), metrik persepsi (SUS dan adaptasi Bahasa Indonesia, SEQ, UMUX-Lite, CSAT, NPS), unmoderated remote dan guerrilla testing, pengujian mobile dan konteks lokal Indonesia, benchmarking kompetitif, eksperimen A/B (OEC, guardrail, MDE, SRM, peeking problem, hukum Twyman), serta iterasi produk di startup Indonesia. <strong>TIDAK</strong> membahas riset UX eksploratif, wawancara kebutuhan, persona, atau peta perjalanan pelanggan (dibahas di Buku 12), teori warna/tipografi visual (dibahas di Buku 13), aksesibilitas WCAG dan screen reader (dibahas di Buku 14), maupun arsitektur design system dan komponen Storybook (dibahas di Buku 16).</p>

<p><strong>Target Pembaca:</strong> Desainer UI/UX, peneliti UX, manajer produk, insinyur front-end/mobile, analis produk, serta tim startup dan pengelola layanan digital Indonesia yang ingin memastikan setiap keputusan iterasi antarmuka didukung bukti perilaku dan metrik yang dapat dipertanggungjawabkan.</p>

<h2>Daftar Bab Buku 15</h2>
<p><strong>Catatan:</strong> Blueprint ini tersusun dalam 18 bab dan 93 subbab yang bergerak terstruktur dari fondasi ISO 9241-11, metode pengujian, metrik performa dan persepsi, eksperimen A/B, hingga tata kelola kematangan UX dan jembatan ke design system. Setiap bab dan subbab dilengkapi rincian 8 butir <em>Brief</em> sebagai cetak biru penulisan naskah penuh.</p>

<details>
<summary><h2>Bab 1: Fondasi Usability dan Kerangka Evaluasi ISO 9241-11</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan definisi formal usability, membedakan evaluasi formatif dari sumatif, serta memosisikan buku ini secara tegas di dalam seri Interaksi Manusia-Komputer dan Desain UX.</p>
  <details>
  <summary><h3>A. Definisi Usability: Efektivitas, Efisiensi, dan Kepuasan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tiga dimensi inti kegunaan produk menurut standar internasional serta ketergantungannya pada konteks penggunaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan tujuan evaluasi kegunaan menggunakan tiga dimensi ISO 9241-11 secara operasional.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi usability ISO 9241-11; peran pengguna spesifik, tujuan spesifik, dan konteks penggunaan; hubungan efektivitas (akurasi dan kelengkapan), efisiensi (waktu, langkah, usaha), dan kepuasan (persepsi subjektif); mengapa kegunaan bukan sifat mutlak sebuah antarmuka (ISO 9241-11, 2018; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Usability</em> = sejauh mana pengguna tertentu dapat memakai produk dalam konteks penggunaan tertentu untuk mencapai tujuan secara efektif, efisien, dan memuaskan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Operasionalisasi 4 langkah: (1) tetapkan profil pengguna dan konteks perangkat/lingkungan; (2) rumuskan kriteria keberhasilan untuk efektivitas; (3) pilih satuan sumber daya untuk efisiensi (detik atau jumlah ketukan); (4) pilih kuesioner persepsi untuk kepuasan (ISO 9241-11, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi kasir UMKM, layar dengan 12 tombol kecil mungkin efektif jika transaksi akhirnya selesai, tetapi tidak efisien karena kasir membutuhkan 45 detik per struk alih-alih target 15 detik. Latihan: definisikan tiga metrik operasional untuk fitur pelacakan paket di aplikasi logistik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik wawancara eksploratif atau penyusunan persona awal (cakupan Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual seluruh metrik performa di Bab 6–7 dan metrik persepsi di Bab 8–9 (ISO 9241-11, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kegunaan hanya dari kesan suka atau tidak suka responden tanpa mengukur keberhasilan tugas nyata.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Formatif vs Sumatif dalam Siklus Produk</h3></summary>
  <p><strong>Catatan:</strong> Membedakan studi penemuan masalah saat desain berlangsung dari studi pengukuran tolok ukur menjelang atau sesudah rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis studi usability yang tepat sesuai fase pengembangan fitur dan keputusan bisnis yang harus diambil.</p>
  <h4>Poin bahasan</h4>
  <p>Tujuan evaluasi formatif (menemukan dan memperbaiki hambatan desain sedini mungkin) versus evaluasi sumatif (mengukur kinerja untuk tolok ukur atau perbandingan antar-versi); implikasi ukuran sampel dan kekakuan protokol; kapan mengombinasikan keduanya (Sauro &amp; Lewis, 2016; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Formatif</em> = evaluasi kualitatif/iteratif untuk diagnosis masalah. <em>Sumatif</em> = evaluasi kuantitatif untuk perbandingan atau sertifikasi tolok ukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keputusan: (1) gunakan formatif saat prototipe masih berubah cepat (5–8 partisipan per putaran); (2) gunakan sumatif saat membandingkan rilis lama terhadap baru atau terhadap kompetitor (umumnya 20+ partisipan agar interval kepercayaan cukup sempit) (Sauro &amp; Lewis, 2016; Nielsen, 2000).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim startup menguji purwarupa alur pinjaman baru ke 6 pengguna untuk memperbaiki label form (formatif), lalu setelah rilis stabil mengukur tingkat penyelesaian terhadap versi lama pada 40 pengguna (sumatif). Latihan: klasifikasikan 4 skenario riset tim produk ke formatif atau sumatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas riset pasar makro atau validasi model bisnis pra-produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan strategi siklus uji ke perhitungan ukuran sampel di Bab 2 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil wawancara formatif 5 orang sebagai bukti statistik bahwa tingkat konversi produk naik 20%.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Usability Testing, Riset UX, dan Evaluasi Aksesibilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjaga batas disiplin agar tim tidak mencampuradukkan pertanyaan penemuan kebutuhan dengan pengujian solusi antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu pertanyaan produk harus dijawab lewat riset UX (Buku 12), audit aksesibilitas (Buku 14), atau usability testing (Buku 15).</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan pertanyaan: 'apa masalah pengguna?' (riset UX), 'apakah fitur bisa dioperasikan pembaca layar?' (aksesibilitas), 'berapa cepat pengguna menyelesaikan checkout dan seberapa mudah dirasakan?' (usability testing); sinergi ketiga disiplin dalam rilis produk (Krug, 2014; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Uji kegunaan</em> = observasi perilaku pengguna saat menyelesaikan tugas representatif pada produk atau purwarupa untuk menemukan hambatan dan mengukur kinerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pemilihan metode: (1) belum ada solusi atau hipotesis alur: kembali ke Buku 12; (2) fokus pada kepatuhan WCAG atau keyboard: rujuk Buku 14; (3) fokus pada keberhasilan tugas, waktu, error, SUS, atau perbandingan desain: gunakan panduan buku ini (ISO 9241-11, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim fintech menemukan keluhan gagal bayar. Riset UX mengungkap kecemasan soal biaya tersembunyi, audit aksesibilitas menemukan tombol tidak terbaca NVDA, dan usability testing mengukur bahwa 4 dari 6 pengguna tersesat pada halaman konfirmasi. Latihan: petakan 3 pertanyaan pemangku kepentingan ke metode yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori warna, tipografi, atau komponen design system (Buku 13 dan Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan posisi Buku 15 di antara Buku 12, Buku 14, dan Buku 16 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap survei preferensi estetika sebagai pengganti pengujian tugas langsung.</p>
  </details>
  <details>
  <summary><h3>D. Biaya Perubahan dan Pengembalian Investasi Pengujian Dini</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan ekonomis mengapa uji cepat pada purwarupa jauh lebih hemat dibandingkan perbaikan sesudah produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun argumen berbasis data dan perkiraan biaya-manfaat agar pengujian usability mendapat dukungan manajemen.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan biaya perbaikan cacat pada tahap wireframe, desain visual, staging, dan produksi; dampak langsung kegunaan pada tiket dukungan pelanggan, rasio penyelesaian transaksi, dan retensi pengguna; format ringkasan nilai bisnis bagi eksekutif (Krug, 2014; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Biaya remediasi</em> = total waktu rekayasa, desain, pengujian ulang, dan peluang pendapatan yang hilang akibat kegagalan alur antarmuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi dampak sederhana: kalikan selisih rasio kegagalan tugas dengan volume transaksi bulanan dan nilai rata-rata transaksi, lalu bandingkan dengan biaya pelaksanaan 1 putaran uji (5 partisipan) (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 5.000 pengguna gagal pada tahap verifikasi alamat per bulan dan nilai transaksi bersih Rp25.000, penurunan kegagalan sebesar 4 poin persentase menyelamatkan 200 transaksi (Rp5.000.000/bulan), jauh melampaui biaya sesi uji cepat berdurasi 1 hari. Latihan: hitung estimasi penghematan tiket CS jika kebingungan reset kata sandi turun 30%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas valuasi keuangan perusahaan atau analisis laporan laba rugi.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan dasar komunikasi hasil ke pemangku kepentingan di Bab 17 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda pengujian sampai seluruh kode selesai dibangun sehingga perubahan kecil menjadi sangat mahal.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Etika, Persetujuan Partisipan, dan Privasi Rekaman</h3></summary>
  <p><strong>Catatan:</strong> Menjamin perlindungan hak partisipan selama observasi layar, perekaman suara, dan penyimpanan data evaluasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun formulir persetujuan partisipan (consent) yang jelas, menghormati privasi, dan aman disimpan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip sukarela dan hak berhenti kapan saja; izin terpisah untuk rekaman layar dan wajah; anonimisasi nama dalam laporan (P1, P2); penanganan data transaksi sensitif saat menguji aplikasi perbankan atau kesehatan; retensi dan penghapusan rekaman setelah analisis (ISO 9241-11, 2018; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Informed consent</em> = pernyataan persetujuan sadar partisipan mengenai tujuan sesi, data yang direkam, siapa yang melihat rekaman, serta durasi penyimpanannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perlindungan data: (1) gunakan akun uji atau data dummy agar saldo asli tidak terekspos; (2) minta persetujuan tertulis atau lisan terekam sebelum memulai; (3) sensor wajah atau informasi pribadi pada klip yang dibagikan lintas tim; (4) hapus rekaman mentah sesuai tenggat yang dijanjikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji aplikasi dompet digital, moderator menyediakan akun sandbox berisi saldo simulasi Rp500.000 dan memberi tahu partisipan bahwa hanya interaksi layar serta audio yang direkam. Latihan: buat 5 butir naskah persetujuan pembuka yang ringkas dan ramah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan nasihat hukum formal kepatuhan regulasi privasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib sebelum sesi moderasi pada Bab 4 dan uji daring di Bab 12 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Merekam layar peserta menggunakan rekening atau data identitas asli tanpa prosedur penyamaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Perencanaan Studi, Hipotesis, dan Ukuran Sampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara merancang rencana studi yang terarah, merumuskan pertanyaan uji yang dapat diukur, serta menentukan jumlah partisipan menggunakan pendekatan probabilistik dan statistik.</p>
  <details>
  <summary><h3>A. Merumuskan Pertanyaan Evaluasi dan Hipotesis Terukur</h3></summary>
  <p><strong>Catatan:</strong> Mengubah keluhan abstrak dari tim produk menjadi pertanyaan evaluasi spesifik yang memiliki indikator lulus/gagal jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan sasaran bisnis menjadi minimal 3 hipotesis usability yang dapat diuji.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan pertanyaan eksploratif dan hipotesis konfirmatori; struktur hipotesis yang memuat subjek, tindakan, kondisi, dan ambang batas; mengaitkan pertanyaan uji dengan keputusan rilis (go/no-go) (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Hipotesis usability</em> = pernyataan teruji mengenai performa atau persepsi pengguna yang dapat didukung atau ditolak oleh bukti observasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola perumusan: (1) sebutkan kelompok pengguna; (2) tentukan tugas spesifik; (3) tetapkan ambang batas keberhasilan atau waktu; (4) pastikan ada rencana tindak lanjut jika ambang tidak tercapai (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih bertanya 'apakah halaman bayar sudah bagus?', rumuskan 'minimal 85% pengguna baru menyelesaikan pembayaran dengan QRIS dalam waktu kurang dari 45 detik tanpa bantuan moderator'. Latihan: ubah 3 pernyataan kabur menjadi hipotesis terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik wawancara penemuan masalah bisnis awal (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan tugas skenario pada Bab 3 dan uji hipotesis statistik di Bab 7 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis terlalu banyak pertanyaan sekunder sehingga sesi berlangsung melebihi 60 menit.</p>
  </details>
  <details>
  <summary><h3>B. Model Probabilistik 5 Pengguna (Nielsen dan Landauer)</h3></summary>
  <p><strong>Catatan:</strong> Memahami dasar matematis di balik aturan populer 5 pengguna beserta syarat dan keterbatasannya di dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proporsi masalah yang diperkirakan ditemukan dari n pengguna dan mengetahui kapan 5 pengguna tidak cukup.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus penemuan masalah N(1 - (1 - L)^n); makna nilai L (probabilitas satu pengguna menemukan satu masalah); kurva imbal hasil menurun (diminishing returns); mengapa 3 iterasi x 5 pengguna lebih baik dari 1 uji besar x 15 pengguna (Nielsen, 2000; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>L</em> = peluang rata-rata seorang partisipan mengungkap satu masalah usability tertentu (sering diasumsikan sekitar 0,31 dalam model awal Nielsen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan: P(temu) = 1 - (1 - L)^n. Dengan L = 0,31 dan n = 5, maka 1 - (0,69)^5 = 1 - 0,156 = 0,844 atau sekitar 84,4%. Jika produk memiliki masalah tersembunyi dengan L = 0,10, maka untuk peluang 85% dibutuhkan sekitar 18 pengguna (ln(0,15)/ln(0,90)) (Nielsen, 2000; Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim e-commerce memiliki anggaran untuk 15 partisipan pada alur pencarian produk. Menjalankan 3 putaran masing-masing 5 partisipan memungkinkan perbaikan cepat di antara putaran alih-alih menemukan masalah yang sama berulang kali. Latihan: hitung peluang temuan untuk n = 3 dan n = 8 jika L = 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan ukuran sampel untuk eksperimen A/B skala besar (Bab 14–15).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan sampel studi sumatif di subbab 2.C (Nielsen, 2000).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 5 pengguna selalu cukup untuk semua kasus termasuk studi kuantitatif atau segmen pengguna yang sangat beragam.</p>
  </details>
  <details>
  <summary><h3>C. Ukuran Sampel untuk Studi Sumatif dan Perbandingan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah partisipan yang memadai saat tim ingin melaporkan tingkat keberhasilan atau membandingkan dua desain secara statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan ukuran sampel studi tolok ukur menggunakan target margin of error dan tingkat kepercayaan.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa studi kuantitatif membutuhkan sampel lebih besar dari studi formatif; hubungan margin of error, tingkat kepercayaan (90% atau 95%), dan varians data; aturan praktis 20–40 pengguna untuk estimasi awal metrik tugas (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Margin of error (E)</em> = setengah lebar interval kepercayaan di sekitar estimasi rata-rata atau proporsi sampel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus pendekatan proporsi (p = 0,5, kepercayaan 95%, z = 1,96): n ≈ (z^2 * p * (1 - p)) / E^2. Untuk E = 15%, n ≈ (3,8416 * 0,25) / 0,0225 ≈ 43 pengguna. Dengan E = 20%, n ≈ 24 pengguna (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sekadar mendeteksi perubahan besar skor SUS antara desain lama dan baru, tim riset menargetkan 20–25 pengguna per kelompok; bila perubahan yang dicari kecil (misalnya 3–5 poin), diperlukan jauh lebih banyak partisipan. Latihan: hitung perkiraan n untuk margin of error 10% pada tingkat kepercayaan 95%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan rumus teori probabilitas tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada analisis interval kepercayaan Bab 7 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempublikasikan persentase keberhasilan dari 5 pengguna tanpa menyertakan interval kepercayaan.</p>
  </details>
  <details>
  <summary><h3>D. Penyaringan Partisipan (Screener) dan Segmen Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pertanyaan penyaringan agar partisipan benar-benar mewakili pengguna target tanpa membocorkan jawaban yang dicari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat kuesioner screener 5–8 butir yang bebas pertanyaan mengarahkan (leading questions).</p>
  <h4>Poin bahasan</h4>
  <p>Menetapkan kriteria inklusi dan eksklusi; menghindari pertanyaan ya/tidak yang mudah ditebak pencari insentif; stratifikasi lintas segmen penting (pemula vs mahir, Android vs iOS, kota besar vs daerah); mengantisipasi tingkat ketidakhadiran (no-show) dengan cadangan 1–2 partisipan (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Screener</em> = instrumen seleksi singkat untuk memverifikasi apakah calon partisipan sesuai dengan profil pengguna yang hendak diuji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penyusunan: (1) gunakan pertanyaan pilihan ganda perilaku nyata masa lalu alih-alih niat masa depan; (2) sembunyikan kriteria target di antara opsi pengecoh; (3) batasi pertanyaan agar selesai diisi kurang dari 3 menit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menguji aplikasi tagihan listrik, tanyakan 'Dalam 3 bulan terakhir, saluran mana saja yang pernah Anda gunakan untuk membayar tagihan?' beserta opsi minimarket, ATM, mobile banking, dan belum pernah membayar, bukan 'Apakah Anda pengguna mobile banking?'. Latihan: tulis 3 pertanyaan screener untuk aplikasi booking tiket kereta.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis demografi pasar skala nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke persiapan jadwal dan moderasi sesi di Bab 4 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji fitur pelanggan baru menggunakan karyawan internal perusahaan yang sudah hafal istilah sistem.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan Lingkungan Uji, Alat, dan Dokumen Test Plan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh keputusan perencanaan ke dalam satu lembar rencana uji ringkas yang mudah disetujui tim lintas fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun Test Plan satu halaman lengkap berisi tujuan, metrik, jadwal, peran, dan daftar cadangan teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan lingkungan (lab tatap muka, ruang rapat kantor, daring jarak jauh); pembagian peran moderator, pencatat, dan pengamat; checklist teknis (koneksi, perekam layar, akun uji, prototipe); mitigasi kegagalan perangkat (Krug, 2014; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Test Plan</em> = dokumen operasional singkat yang menyelaraskan ekspektasi tim produk, desain, dan rekayasa sebelum sesi dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur 7 bagian Test Plan: (1) tujuan studi; (2) profil dan jumlah partisipan; (3) daftar skenario tugas; (4) metrik yang dicatat; (5) perangkat dan akun uji; (6) jadwal sesi; (7) rencana cadangan teknis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sesi daring di jaringan seluler terbatas, moderator menyiapkan tautan prototipe versi ringan serta mengarahkan peserta mematikan kamera video selama berbagi layar agar audio dan navigasi tetap lancar. Latihan: susun Test Plan 1 halaman untuk uji fitur pencarian jadwal dokter.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan dokumen spesifikasi rekayasa perangkat lunak penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup persiapan sebelum masuk ke penulisan skenario tugas pada Bab 3 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dokumen rencana uji 20 halaman yang jarang dibaca tim sehingga tidak ada yang siap saat sesi berlangsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Merancang Skenario Tugas dan Purwarupa Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menulis instruksi tugas yang realistis tanpa membocorkan istilah antarmuka serta menyiapkan purwarupa yang cukup meyakinkan untuk menghasilkan perilaku alami.</p>
  <details>
  <summary><h3>A. Prinsip Menulis Skenario Tugas Realistis dan Bebas Bias</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kalimat instruksi yang langsung menyalin label tombol agar pengamatan benar-benar menguji kemampuan pengguna mencari solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah perintah mekanis antarmuka menjadi skenario tugas kontekstual yang mendorong tindakan alami.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri skenario baik: realistis, dapat ditindaklanjuti, tidak memberi petunjuk lokasi/nama menu; menghindari istilah internal produk (jargon); memuat konteks motivasi singkat; menentukan kondisi akhir yang jelas (Krug, 2014; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Tugas bebas bias (non-leading task)</em> = skenario yang menjelaskan tujuan pengguna tanpa menyebutkan label tombol, nama tab, atau urutan klik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teknik penulisan ulang: (1) hapus semua kata yang persis muncul pada menu/tombol; (2) ubah perintah 'klik X lalu Y' menjadi tujuan nyata pengguna; (3) baca keras-keras untuk memastikan tidak memaksa pengguna menebak maksud soal (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buruk: 'Klik menu Pengaturan lalu aktifkan Notifikasi Promo.' Baik: 'Anda ingin berhenti menerima pesan promosi mingguan, tetapi tetap menerima pemberitahuan status pengiriman barang. Bagaimana Anda mengaturnya?' Latihan: perbaiki 3 skenario tugas yang masih membocorkan label tombol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan salinan mikro (UX writing) final untuk antarmuka produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan instruksi tugas untuk pencatatan task success dan time on task di Bab 6 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kalimat yang hanya dipahami pembuat fitur sehingga pengguna gagal bukan karena desain tetapi karena bingung membaca soal.</p>
  </details>
  <details>
  <summary><h3>B. Tugas Eksploratif vs Tugas Terarah dan Penentuan Urutan</h3></summary>
  <p><strong>Catatan:</strong> Mengatur alur dari tugas pemanasan ringan ke tugas kritis, serta mengantisipasi efek belajar ketika pengguna mengerjakan beberapa tugas berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan 4–6 tugas dengan teknik pengacakan (counterbalancing) untuk meminimalkan bias urutan.</p>
  <h4>Poin bahasan</h4>
  <p>Tugas terbuka untuk memahami navigasi awal versus tugas terarah dengan satu jawaban benar; penempatan tugas pemanasan singkat; efek belajar dan kelelahan (order effect); teknik counterbalancing atau Latin square pada studi perbandingan (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Counterbalancing</em> = penukaran urutan penyajian tugas atau varian desain antar-partisipan agar efek belajar terbagi rata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema dua varian (A dan B): (1) partisipan ganjil mengerjakan A lalu B; (2) partisipan genap mengerjakan B lalu A. Untuk 3+ tugas setara, gunakan rotasi siklik sehingga setiap tugas muncul sama sering di posisi awal, tengah, dan akhir (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika semua peserta selalu mencoba desain lama lebih dulu lalu desain baru, desain baru tampak lebih cepat semata-mata karena peserta sudah hafal alur tugasnya. Latihan: susun jadwal rotasi urutan A dan B untuk 8 partisipan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain eksperimen faktorial penuh skala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi bias urutan sebelum perhitungan perbandingan desain di Bab 7 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan tugas paling sulit dan rumit di urutan pertama sehingga kepercayaan diri partisipan langsung turun.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Kelulusan Tugas (Task Success Criteria)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan definisi tegas sebelum sesi dimulai mengenai kondisi apa yang dianggap berhasil, berhasil sebagian, atau gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat rubrik penilaian 3 tingkat untuk setiap tugas agar dua pengamat selalu memberi nilai yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi biner (lulus/gagal) versus bertingkat (lulus tanpa bantuan, lulus dengan kesulitan/bantuan, gagal); penanganan jalan pintas tak terduga yang tetap mencapai tujuan; pencatatan batas waktu penghentian tugas (timeout) (Sauro &amp; Lewis, 2016; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Success criteria</em> = aturan objektif yang menyatakan bukti konkret bahwa tujuan tugas telah tercapai secara akurat dan lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rubrik 3 tingkat: (1) Berhasil penuh (skor 1) = mencapai tujuan benar tanpa bantuan moderator; (2) Berhasil dengan catatan (skor 0,5 pada formatif) = selesai tetapi sempat tersesat atau membutuhkan petunjuk ringan; (3) Gagal (skor 0) = menyerah, berhenti di halaman salah, atau melewati batas waktu (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tugas 'pesan tiket kereta termurah untuk besok pagi', peserta yang memesan tiket paling awal tetapi bukan yang termurah dinilai gagal (atau sebagian bila aturan rubrik membedakan ketepatan filter). Latihan: buat rubrik kelulusan untuk tugas pembatalan pesanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penilaian kinerja karyawan atau ujian akademik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan task completion rate pada Bab 6 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan kriteria sukses sesudah melihat rekaman sehingga penilaian mudah bias memihak desain tim sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Purwarupa Interaktif dan Data Realistis</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat ketelitian (fidelity) purwarupa yang pas agar tidak membuang waktu membangun kode penuh namun tetap memicu reaksi autentik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara sketsa kertas, wireframe klikabel, prototipe Figma interaktif, atau staging build sesuai tujuan uji.</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan dan batas setiap tingkat fidelity; penggunaan data realistis (nama, harga, tanggal nyata) alih-alih teks dummy; menyiapkan jalur bercabang dan pesan error simulasi; menangani klik pada tombol yang tidak aktif (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Fidelity</em> = tingkat kedekatan visual dan interaktivitas purwarupa terhadap produk akhir yang akan dirilis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan: (1) uji konsep struktur navigasi cepat: wireframe klikabel sederhana; (2) uji alur mikro dan label: prototipe high-fidelity dengan data nyata; (3) uji input teks bebas, performa, dan waktu realistis: staging build atau aplikasi uji (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada prototipe aplikasi belanja, mengganti teks 'Nama Produk 1' dan 'Rp 00.000' dengan produk nyata seperti 'Kopi Arabika Gayo 250g — Rp68.000' membuat peserta dapat menilai keterbacaan harga dan deskripsi secara sungguhan. Latihan: identifikasi 3 elemen pada prototipe Anda yang masih terasa palsu dan tentukan perbaikannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak sistem token visual dan library Storybook (Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari artefak purwarupa yang mengacaukan pengukuran time on task di Bab 6 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tombol hanya bisa diklik dari satu titik sempit sehingga waktu tugas membengkak akibat keterbatasan alat prototipe.</p>
  </details>
  <details>
  <summary><h3>E. Sesi Uji Coba (Pilot Test) Sebelum Hari Pelaksanaan</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan satu simulasi penuh bersama rekan di luar tim inti untuk menangkap salah ketik, tautan rusak, dan perkiraan durasi yang meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pilot test 30–45 menit dan memperbaiki cacat protokol sebelum partisipan nyata pertama hadir.</p>
  <h4>Poin bahasan</h4>
  <p>Apa yang diperiksa saat pilot test: durasi total sesi, kejelasan bahasa tugas, kelancaran tautan prototipe, fungsi perekam layar/audio, kesiapan kuesioner pasca-tugas; mengapa data pilot tidak digabungkan ke data analisis akhir (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pilot test</em> = gladi bersih penuh bersama 1–2 partisipan latihan guna memastikan protokol dan perangkat berjalan tanpa hambatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pilot 5 poin: (1) jalankan skenario dengan stopwatch; (2) pastikan semua tautan klikabel sesuai alur; (3) periksa audio rekaman terdengar jernih; (4) pastikan kuesioner bisa dibuka di ponsel peserta; (5) pangkas tugas jika total waktu melewati 85% alokasi sesi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim menemukan saat pilot bahwa tugas nomor 3 langsung terhenti di layar buntu akibat satu frame belum terhubung; memperbaiki koneksi tersebut menyelamatkan seluruh 6 sesi berikutnya. Latihan: susun daftar periksa 10 menit sebelum memulai sesi sungguhan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian regresi otomatis perangkat lunak di lingkungan CI/CD.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fase persiapan sebelum moderasi sesi langsung pada Bab 4 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan hasil pilot yang masih penuh perbaikan protokol ke dalam tabel angka laporan akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Moderasi Sesi Langsung dan Protokol Think-Aloud</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas keterampilan praktis memandu partisipan secara netral, mendorong mereka berpikir lantang tanpa mengganggu fokus, serta mencegah bias moderator selama sesi berlangsung.</p>
  <details>
  <summary><h3>A. Struktur Sesi 45–60 Menit: Pembukaan, Tugas, dan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Membagi alokasi waktu sesi agar transisi berlangsung alami dan partisipan tetap merasa nyaman dari awal hingga akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memandu satu sesi pengujian 45–60 menit lengkap dengan naskah pembukaan yang menenangkan partisipan.</p>
  <h4>Poin bahasan</h4>
  <p>Empat fase sesi: pembukaan dan pemanasan (5–7 menit), pelaksanaan tugas utama (25–35 menit), tanya jawab klarifikasi pasca-tugas (5–10 menit), kuesioner penutup dan apresiasi (5 menit); menegaskan 'kami menguji desain, bukan Anda' (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Naskah moderator</em> = panduan percakapan terstruktur agar setiap partisipan menerima pembukaan, tugas, dan penutupan yang setara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola waktu 50 menit: menit 0–5 perkenalan dan persetujuan; menit 5–10 pertanyaan konteks ringan; menit 10–40 eksekusi 4–5 tugas; menit 40–45 pertanyaan lanjutan; menit 45–50 pengisian SUS/penutupan (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Moderator membuka sesi dengan kalimat: 'Tidak ada jawaban salah di sini. Jika sesuatu terasa membingungkan, itu berarti desain kami yang perlu diperbaiki, bukan kesalahan Anda.' Latihan: tulis naskah pembukaan berdurasi sekitar 1 menit dalam Bahasa Indonesia santun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik wawancara mendalam etnografi berdurasi multi-jam (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan struktur eksekusi untuk teknik think-aloud dan penanganan bias di subbab 4.B–4.E (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Terlalu cepat mengakhiri sesi tanpa memberi jeda bagi partisipan untuk menyampaikan catatan tambahan.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Concurrent vs Retrospective Think-Aloud</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan dan keterbatasan meminta pengguna berbicara sambil bekerja versus berbicara setelah tugas selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih varian think-aloud yang paling sesuai dengan kebutuhan data kualitatif dan ketepatan waktu tugas.</p>
  <h4>Poin bahasan</h4>
  <p>Concurrent think-aloud (CTA) untuk menangkap kebingungan seketika namun dapat memperlambat waktu tugas; Retrospective think-aloud (RTA) sambil memutar ulang rekaman agar pengukuran time on task tetap murni; kombinasi praktis di produk komersial (Sauro &amp; Lewis, 2016; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Think-aloud</em> = teknik di mana partisipan menyuarakan pikiran, ekspektasi, dan keraguannya terkait antarmuka selama atau segera sesudah menjalankan tugas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan: (1) jika tujuan utama adalah diagnosis formatif cepat, gunakan CTA; (2) jika tujuan utama adalah pengukuran sumatif time on task yang akurat, jalankan tugas dalam diam lalu lanjutkan RTA sambil meninjau rekaman layar (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji alur checkout cepat dengan target 30 detik, moderator meminta peserta menyelesaikan tanpa komentar dulu untuk mencatat waktu asli, lalu memutar ulang rekaman selama 3 menit sambil menanyakan alasan keraguan di tombol pengiriman. Latihan: tentukan pilihan CTA atau RTA untuk 3 studi berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknologi eye-tracking laboratorium klinis berbiaya tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga validitas data time on task yang dibahas pada Bab 6 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur peserta yang diminta terus berbicara dengan peserta yang diam saat menghitung rata-rata waktu tugas.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Bertanya Netral dan Menghindari Pertanyaan Mengarahkan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar pertanyaan lanjutan menggali alasan asli pengguna tanpa menanamkan pendapat atau istilah moderator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merespons kebingungan dan komentar partisipan memakai kalimat pemicu netral seperti 'apa yang Anda harapkan terjadi?'.</p>
  <h4>Poin bahasan</h4>
  <p>Jenis pertanyaan mengarahkan (leading), biner (ya/tidak), dan hipotesis masa depan; teknik boomerang (mengembalikan pertanyaan partisipan dengan halus); menjaga jeda diam (pause) beberapa detik sebelum bertanya (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Echo/boomerang prompt</em> = mengulang pertanyaan partisipan secara netral atau mengembalikannya ('Menurut Anda, apa yang sebaiknya ada di sana?') tanpa memberi petunjuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti 3 kebiasaan umum: (1) 'Apakah tombol itu mudah ditemukan?' menjadi 'Bagaimana perasaan Anda saat mencari tombol tersebut?'; (2) 'Coba lihat di pojok atas' menjadi 'Apa yang membuat Anda tertarik ke area ini?'; (3) diam 5 detik setelah peserta berhenti bicara agar mereka melanjutkan sendiri (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika peserta bertanya 'Haruskah saya menekan Simpan dulu?', moderator menjawab netral 'Lakukan saja seperti yang biasa Anda lakukan jika tidak ada saya di sini.' Latihan: ubah 5 pertanyaan mengarahkan menjadi pertanyaan terbuka netral.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik wawancara interogasi atau konseling psikologis.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bias moderator yang dapat merusak validitas hasil laporan Bab 17 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Membela desain ketika partisipan mengkritik atau buru-buru menjelaskan maksud fitur yang sebenarnya membingungkan.</p>
  </details>
  <details>
  <summary><h3>D. Mengelola Bias Konfirmasi, Efek Hawthorne, dan Partisipan Diam</h3></summary>
  <p><strong>Catatan:</strong> Mengenali dinamika sosial ruang uji dan cara menanganinya agar perilaku tetap mendekati penggunaan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan protokol praktis untuk menghadapi partisipan yang terlalu diam, terlalu sungkan memuji, atau terlalu tergesa-gesa.</p>
  <h4>Poin bahasan</h4>
  <p>Bias ingin menyenangkan moderator (social desirability); efek merasa diawasi (Hawthorne effect); strategi menghadapi partisipan pendiam dengan pengingat lembut 'ceritakan apa yang sedang Anda cari'; menenangkan partisipan yang panik saat menemui error (Krug, 2014; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Social desirability bias</em> = kecenderungan partisipan memberi nilai atau komentar lebih positif demi menjaga perasaan moderator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol penanganan: (1) jelaskan bahwa tim lebih terbantu oleh kritik jujur; (2) hindari bereaksi berlebihan (anggukan heboh atau senyum lebar) saat peserta mengambil jalur benar; (3) jika peserta tetap diam setelah 30 detik, ajukan pengingat singkat tanpa menyalahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sesi uji aplikasi pemerintah di Indonesia, peserta sering sungkan mengkritik. Mengatakan 'kami belum merilis ini dan justru sangat butuh tahu bagian mana yang bikin ribet' membantu peserta berbicara jauh lebih lugas. Latihan: tulis respons netral untuk 3 situasi canggung selama sesi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori psikologi sosial klinis di luar konteks evaluasi antarmuka.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keakuratan observasi kualitatif dan skor persepsi di Bab 8–9 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyuruh pengamat atau desainer pembuat fitur duduk di depan partisipan dan ikut menyela sesi.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan Real-Time dan Triangulasi Observasi Tim</h3></summary>
  <p><strong>Catatan:</strong> Membagi tugas mencatat kejadian penting selama sesi sehingga analisis sesudahnya berlangsung cepat dan berbasis bukti video.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat lembar pencatatan (note-taking grid) per partisipan dan tugas dengan penanda waktu (timestamp).</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan peran moderator dan pencatat; struktur tabel catatan (kode partisipan, tugas, lulus/gagal, waktu, hambatan utama, kutipan langsung, timestamp); sesi diskusi cepat (debrief) 15 menit segera setelah sesi terakhir setiap hari (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Note-taking grid</em> = matriks sederhana berbaris tugas dan berkolom partisipan untuk memudahkan pengamatan pola lintas peserta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencatatan efisien: (1) tulis fakta perilaku yang terlihat, pisahkan dari interpretasi; (2) tandai menit/detik kejadian krusial agar klip mudah dipotong; (3) rekap 3 temuan terbesar dalam 15 menit sesudah sesi selesai selagi ingatan masih segar (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih menulis 'P3 benci menu profil', catat 'P3 (04:12): mengklik Pengaturan tiga kali mencari Riwayat Transaksi lalu berkata: kok nggak ada daftar pembelian di sini ya?'. Latihan: rancang templat catatan 1 halaman untuk 5 partisipan dan 4 tugas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak transkripsi AI berbayar spesifik vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk analisis pola masalah dan tingkat keparahan di Bab 11 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu dua minggu setelah seluruh sesi selesai baru mulai mengingat-ingat temuan tanpa bantuan catatan terstruktur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Heuristic Evaluation dan Tinjauan Ahli</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan evaluasi inspeksi tanpa partisipan menggunakan 10 heuristik Nielsen, cara menggabungkan temuan beberapa evaluator, serta prioritisasi keparahan masalah secara sistematis.</p>
  <details>
  <summary><h3>A. Sepuluh Heuristik Usability Nielsen (1–5)</h3></summary>
  <p><strong>Catatan:</strong> Membedah lima prinsip pertama evaluasi heuristik yang berfokus pada umpan balik sistem, bahasa pengguna, kendali, konsistensi, dan pencegahan kesalahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi pelanggaran heuristik 1–5 pada layar aplikasi web maupun seluler dengan bukti spesifik.</p>
  <h4>Poin bahasan</h4>
  <p>1) Visibility of system status; 2) Match between system and the real world; 3) User control and freedom; 4) Consistency and standards; 5) Error prevention; contoh nyata masing-masing pada antarmuka modern (Nielsen, 1994).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Heuristik usability</em> = aturan praktis umum (rule of thumb) untuk menilai kelayakan antarmuka secara cepat oleh evaluator berpengalaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah inspeksi tiap layar: (1) cek apakah status sistem (loading, tersimpan, gagal) terlihat jelas; (2) cek apakah istilah memakai bahasa sehari-hari pengguna; (3) cek adanya tombol Batal/Kembali; (4) bandingkan konsistensi ikon dan tombol antarhalaman; (5) cek adanya konfirmasi atau pembatasan input untuk mencegah salah tekan (Nielsen, 1994).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol 'Hapus Akun' berwarna hijau di sebelah tombol 'Simpan' tanpa kotak konfirmasi melanggar heuristik #4 (Consistency and standards) sekaligus #5 (Error prevention). Latihan: audit 1 layar formulir pendaftaran terhadap heuristik 1–5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan observasi langsung bersama pengguna nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Dilengkapi heuristik 6–10 pada subbab 5.B (Nielsen, 1994).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan temuan kabur seperti 'tampilan kurang rapi' tanpa menunjuk prinsip heuristik mana yang dilanggar.</p>
  </details>
  <details>
  <summary><h3>B. Sepuluh Heuristik Usability Nielsen (6–10)</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi lima prinsip berikutnya yang berfokus pada beban ingatan, efisiensi pengguna mahir, estetika minimalis, pemulihan error, dan bantuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit seluruh alur produk secara menyeluruh menggunakan heuristik 6–10.</p>
  <h4>Poin bahasan</h4>
  <p>6) Recognition rather than recall; 7) Flexibility and efficiency of use; 8) Aesthetic and minimalist design; 9) Help users recognize, diagnose, and recover from errors; 10) Help and documentation; keterkaitan antar-heuristik pada aplikasi kompleks (Nielsen, 1994).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pemulihan error</em> = kualitas pesan kesalahan yang ditulis dengan bahasa biasa, menyebut sebab utama secara tepat, dan menawarkan langkah perbaikan konstruktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan cepat: (1) apakah pengguna harus menghafal kode/nomor dari layar sebelumnya (#6)?; (2) apakah ada pintasan keyboard atau filter cepat (#7)?; (3) apakah informasi sekunder mengalahkan aksi utama (#8)?; (4) apakah pesan error menghindari kode teknis membingungkan (#9)?; (5) apakah bantuan mudah dicari saat buntu (#10)? (Nielsen, 1994).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesan 'Error 422: Invalid payload' melanggar heuristik #9; ubah menjadi 'Nomor telepon harus terdiri dari 10–13 angka tanpa spasi. Contoh: 081234567890.' Latihan: tulis ulang 3 pesan error teknis aplikasi agar memenuhi heuristik #9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak grid dan hierarki tipografi artistik (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar lengkap 10 heuristik sebelum proses penilaian ganda di subbab 5.C (Nielsen, 1994).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap estetika minimalis (#8) berarti menyembunyikan informasi penting seperti ongkos kirim.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Perlu 3–5 Evaluator Independen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara empiris mengapa satu evaluator sering melewatkan banyak masalah dan bagaimana mengoordinasikan inspeksi tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan sesi heuristic evaluation multi-evaluator tanpa saling memengaruhi sebelum tahap agregasi.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan inspeksi paralel independen; kisaran 3–5 evaluator sebagai titik optimal biaya dan cakupan temuan; alur dua lintasan (lintasan pertama untuk memahami alur besar, lintasan kedua untuk mencatat pelanggaran per layar); penggabungan daftar duplikat (Nielsen, 1994; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Agregasi temuan</em> = proses menggabungkan laporan independen semua evaluator, menghapus duplikat, dan memberi penilaian konsensus keparahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 tahap: (1) briefing tujuan dan ruang lingkup bersama; (2) tiap evaluator menguji sendiri secara terpisah selama 1–2 jam; (3) gabungkan seluruh temuan ke satu tabel; (4) diskusikan perbedaan skor keparahan untuk menyepakati prioritas perbaikan (Nielsen, 1994).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada audit 3 halaman checkout, Evaluator A menemukan 7 masalah, B menemukan 8, dan C menemukan 6; setelah digabung terdapat 14 masalah unik karena masing-masing menangkap sudut pandang berbeda. Latihan: rencanakan sesi evaluasi untuk 3 orang rekan dengan ruang lingkup 1 alur kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit kode teknis atau tinjauan keamanan aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan skala keparahan yang sama dengan laporan masalah usability testing di subbab 5.D dan Bab 11 (Nielsen, 1994).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh evaluator menginspeksi bersama dalam satu layar karena pendapat paling senior akan mendominasi.</p>
  </details>
  <details>
  <summary><h3>D. Skala Severity Rating (0–4) dan Prioritisasi Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan peringkat keparahan yang seragam agar tim rekayasa tahu masalah mana yang harus diperbaiki sebelum rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai setiap temuan heuristik menggunakan skala 0–4 berdasarkan frekuensi, dampak, dan kegigihan masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Skala Nielsen 0–4 (0 bukan masalah, 1 kosmetik, 2 minor, 3 mayor, 4 katastrofik); tiga faktor penentu keparahan (frekuensi muncul, dampak pada tugas, ketahanan/kegigihan setelah diketahui); memisahkan tingkat keparahan dari usaha perbaikan (effort) (Nielsen, 1994; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Severity rating</em> = ukuran ringkas tingkat urgensi perbaikan suatu masalah usability pada skala diskrit 0 sampai 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria cepat: (1) blokir total transaksi/data hilang = 4 (harus diperbaiki sebelum rilis); (2) membuat banyak pengguna tersesat atau lambat signifikan = 3 (prioritas tinggi); (3) hambatan kecil yang mudah dilewati = 2; (4) kerapian visual semata = 1 (Nielsen, 1994).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol Bayar yang tertutup keyboard virtual pada ponsel kecil sehingga pengguna tidak dapat menyelesaikan pembelian adalah skor 4 (katastrofik); ikon panah yang bergeser 2 piksel adalah skor 1 (kosmetik). Latihan: beri skor 0–4 beserta alasan pada 5 contoh temuan evaluasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prioritas fitur baru berbasis roadmap bisnis kuartalan.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk menyusun tabel triage perbaikan di Bab 17 (Nielsen, 1994).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi skor 4 pada hampir semua masalah karena ingin cepat dikerjakan tim rekayasa.</p>
  </details>
  <details>
  <summary><h3>E. Cognitive Walkthrough untuk Pengguna Pertama Kali</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah seorang pengguna baru dapat menebak tindakan yang benar langkah demi langkah tanpa pelatihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan cognitive walkthrough memakai 4 pertanyaan klasik pada setiap langkah tugas utama.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus pada kemudahan dipelajari (learnability) pengguna baru; 4 pertanyaan evaluasi per langkah aksi; perbedaan fokus dengan heuristic evaluation; pencatatan cerita keberhasilan atau kegagalan per klik (Wharton et al., 1994; Nielsen, 1994).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cognitive walkthrough</em> = inspeksi berorientasi tugas di mana evaluator menelusuri apakah pengguna baru akan mencoba aksi yang benar dan memahami umpan baliknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat pertanyaan per langkah: (1) apakah pengguna berniat mencapai hasil yang tepat?; (2) apakah mereka melihat bahwa kontrol yang tepat tersedia?; (3) apakah mereka mengaitkan kontrol itu dengan hasil yang diinginkan?; (4) jika sudah ditekan, apakah umpan baliknya jelas bahwa mereka maju ke arah yang benar? (Wharton et al., 1994; Nielsen, 1994).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi akuntansi UMKM, langkah pertama 'mencatat piutang' mungkin gagal di pertanyaan ke-3 apabila tombol diberi label teknis 'Jurnal Debit' alih-alih 'Catat Tagihan Pelanggan'. Latihan: jalankan 4 pertanyaan untuk alur mengaktifkan autentikasi dua faktor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian performa jangka panjang untuk pengguna pakar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode inspeksi sebelum beralih ke pengujian kuantitatif berbasis pengguna di Bab 6 (Nielsen, 1994).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pengguna baru sudah memahami istilah internal yang dipakai tim produk.</p>
  </details>
  <details>
  <summary><h3>F. Kapan Memakai Heuristik, Kapan Memakai Uji Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana memadukan inspeksi ahli yang murah dan cepat dengan pengujian pengguna nyata yang kaya konteks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan kerja 'bersihkan dulu lewat heuristik, lalu uji bersama pengguna' secara hemat waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan heuristik (cepat, murah, tanpa rekrutmen); keterbatasan heuristik (sering menghasilkan false positive, gagal menangkap konteks domain spesifik); strategi komplementer dua tahap (Krug, 2014; Nielsen, 1994).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>False positive</em> = masalah yang diduga evaluator akan menyulitkan pengguna, tetapi ternyata tidak menjadi hambatan berarti saat diuji pada pengguna nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur komplementer 3 langkah: (1) jalankan audit heuristik cepat untuk membuang cacat jelas (skor 3–4); (2) perbaiki temuan besar tersebut; (3) uji versi yang sudah lebih bersih ke 5 pengguna nyata guna menemukan hambatan perilaku sesungguhnya (Krug, 2014; Nielsen, 1994).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan uji pengguna sebelum memperbaiki tautan rusak atau pesan error teknis hanya menyia-nyiakan jam moderator untuk mengamati masalah yang sudah bisa dilihat dalam 15 menit audit heuristik. Latihan: buat jadwal kerja 2 minggu yang memadukan keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses QA fungsional unit test atau end-to-end otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok evaluasi inspeksi sebelum masuk ke metrik performa kuantitatif di Bab 6 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan seluruh evaluasi di tahap heuristik tanpa pernah memvalidasi asumsi ke pengguna sesungguhnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Metrik Performa Tugas: Success, Waktu, dan Error</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi, pencatatan, dan cara meringkas metrik perilaku objektif yang menjawab apakah pengguna berhasil menyelesaikan tugas dan seberapa efisien prosesnya.</p>
  <details>
  <summary><h3>A. Task Success Rate (Completion Rate) dan Variannya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung persentase keberhasilan penyelesaian tugas baik secara biner maupun bertingkat agar jelas dan tidak menyesatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung task success rate biner dan terbobot serta memilih format pelaporan yang jujur untuk manajemen.</p>
  <h4>Poin bahasan</h4>
  <p>Tingkat keberhasilan biner (0 atau 1); keberhasilan dengan bantuan atau sebagian (skor 0,5 atau kategori terpisah); cara menyajikan rata-rata per tugas versus lintas seluruh tugas; bahaya menyembunyikan tugas gagal di balik rata-rata keseluruhan (Sauro &amp; Lewis, 2016; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Task Success Rate (TSR)</em> = rasio jumlah peserta yang mencapai kondisi sukses terhadap total peserta yang mencoba tugas tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus dasar: TSR = (jumlah berhasil / total percobaan) x 100%. Contoh: dari 20 peserta, 14 berhasil penuh, 4 berhasil dengan bantuan ringan, dan 2 gagal. TSR biner ketat = 14/20 = 70%; TSR terbobot (bantuan = 0,5) = (14 + 2)/20 = 80% (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam alur pembayaran kritis, tim wajib melaporkan angka biner ketat tanpa menggabungkan peserta yang dibantu moderator agar tidak menimbulkan rasa aman palsu. Latihan: hitung TSR biner dan terbobot jika dari 25 peserta terdapat 18 lulus penuh, 3 dibantu, dan 4 gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rasio konversi bisnis di analitik produksi (dibahas pada Bab 14–15).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan interval kepercayaan binomial Adjusted-Wald pada Bab 7 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu angka rata-rata global 82% padahal salah satu tugas utama (pembayaran) hanya mencapai 40%.</p>
  </details>
  <details>
  <summary><h3>B. Time on Task dan Penggunaan Geometric Mean</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa distribusi waktu penyelesaian tugas selalu miring ke kanan sehingga rata-rata geometrik atau median lebih akurat dari rata-rata aritmetik biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata aritmetik, median, dan geometric mean untuk sekumpulan data waktu penyelesaian tugas.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa data time on task condong miring positif (skewed right); risiko pencilan (outlier) mendongkrak mean biasa; definisi geometric mean dan kapan memakai median; memisahkan waktu tugas berhasil dari tugas gagal (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Geometric mean</em> = akar ke-n dari hasil kali n angka waktu (setara exp(rata-rata dari ln(t))), digunakan untuk memperkecil pengaruh nilai waktu ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) ambil hanya waktu peserta yang berhasil menyelesaikan tugas; (2) ubah tiap waktu t ke ln(t); (3) hitung rata-rata dari ln(t); (4) eksponensialkan kembali exp(rata-rata). Contoh data (detik): 20, 25, 30, 35, 120. Mean biasa = 46,0 detik; median = 30,0 detik; geometric mean = exp((ln20+ln25+ln30+ln35+ln120)/5) = 36,3 detik (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu peserta yang terganggu panggilan telepon selama 1 menit dapat menggandakan rata-rata waktu biasa pada sampel kecil, sementara median dan geometric mean tetap memberi gambaran realistis. Latihan: hitung mean biasa, median, dan geometric mean untuk waktu (detik): 18, 22, 24, 28, 95.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas latensi respons server atau profil performa kode front-end.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi ukuran utama efisiensi sesuai kerangka ISO 9241-11 pada Bab 1 (Sauro &amp; Lewis, 2016; ISO 9241-11, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan waktu peserta yang gagal atau menyerah ke dalam rata-rata waktu keberhasilan tanpa catatan terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Error Rate, Slip vs Mistake, dan Opportunity for Error</h3></summary>
  <p><strong>Catatan:</strong> Mencatat kesalahan pengguna secara bermakna dengan membedakan salah tekan mekanis dari kesalahpahaman model mental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung error rate per tugas serta mengklasifikasikan kesalahan menjadi slip atau mistake untuk menentukan solusi desain yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan slip (niat benar, tindakan salah — misal salah ketuk tombol berdekatan) dan mistake (model mental keliru — misal memilih menu yang salah konsep); menghitung total kesalahan per tugas dan kesalahan kritis yang menghentikan penyelesaian; konsep peluang kesalahan (error opportunities) (ISO 9241-11, 2018; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Error rate</em> = rata-rata jumlah kesalahan per percobaan tugas, atau persentase percobaan yang mengalami sedikitnya satu kesalahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan: (1) definisikan daftar kejadian yang dihitung sebagai error sebelum sesi; (2) catat jumlah slip dan mistake per peserta; (3) hitung peluang error = total error / (jumlah peserta x peluang error per tugas) bila ingin membandingkan formulir berbeda panjang (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Formulir alamat dengan 12 kolom yang memicu 12 kesalahan dari 10 pengguna (12/120 = 10% per kolom) sebenarnya lebih baik daripada formulir 3 kolom yang memicu 9 kesalahan dari 10 pengguna (9/30 = 30% per kolom). Latihan: pisahkan 4 contoh kesalahan input menjadi slip atau mistake.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencatatan bug backend atau HTTP status error server.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan heuristik pencegahan kesalahan di Bab 5 (ISO 9241-11, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung klik eksplorasi wajar sebagai kesalahan tanpa definisi yang konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Relatif, Jumlah Langkah, dan Lostness Metric</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa jauh rute navigasi aktual pengguna menyimpang dari jalur terpendek yang dirancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio langkah optimal dan indeks lostness untuk mendeteksi masalah arsitektur informasi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan jumlah langkah aktual versus jumlah langkah minimum; indeks lostness Smith (N, S, R); interpretasi batas 0,4 untuk menandai pengguna mulai tersesat; pemanfaatan untuk membandingkan struktur menu (Sauro &amp; Lewis, 2016; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Lostness (L)</em> = sqrt((N/S - 1)^2 + (R/N - 1)^2), dengan N = jumlah halaman unik yang dikunjungi, S = total kunjungan halaman (termasuk berulang), dan R = jumlah halaman minimum jalur optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh hitung: jika jalur optimal butuh R = 3 halaman, namun peserta mengunjungi N = 5 halaman unik dengan total S = 8 kali buka halaman (bolak-balik): N/S - 1 = 0,625 - 1 = -0,375; R/N - 1 = 0,6 - 1 = -0,4. Maka L = sqrt((-0,375)^2 + (-0,4)^2) = sqrt(0,1406 + 0,16) = 0,548 (indikasi tersesat, di atas 0,4) (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika peserta berhasil menyelesaikan tugas namun nilai lostness-nya tinggi (0,55), berarti label menu membingungkan walau akhirnya ketemu. Latihan: hitung nilai lostness untuk R = 4, N = 4, S = 4 dan bandingkan dengan R = 4, N = 6, S = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pencarian graf di sisi backend.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan ketidakefisienan struktural sebelum perbaikan arsitektur navigasi (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat status 'Berhasil' tanpa memeriksa apakah pengguna harus bolak-balik lima kali untuk menemukannya.</p>
  </details>
  <details>
  <summary><h3>E. Learnability: Mengukur Kemudahan Dipelajari Antar-Percobaan</h3></summary>
  <p><strong>Catatan:</strong> Mengamati seberapa cepat performa pengguna meningkat ketika mereka mengulangi tugas serupa pada percobaan ke-2 dan ke-3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang uji pengulangan singkat untuk menilai kurva belajar pada fitur yang dipakai rutin.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kemudahan pertama pakai (discoverability) vs kemudahan setelah terbiasa (learnability); desain percobaan berulang (trial 1, trial 2, trial 3); memvisualisasikan penurunan waktu dan error antar-percobaan; konteks aplikasi produktivitas dan kasir (ISO 9241-11, 2018; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Learnability</em> = peningkatan efektivitas atau efisiensi pengguna pada tugas sejenis dari percobaan awal ke percobaan berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) siapkan 3 tugas setara dengan data berbeda; (2) ukur time on task dan error pada masing-masing percobaan; (3) hitung persentase penghematan waktu dari percobaan 1 ke percobaan 3: ((t1 - t3)/t1) x 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi kasir baru, rata-rata waktu input struk turun dari 58 detik (percobaan 1) menjadi 29 detik (percobaan 2) dan 21 detik (percobaan 3), menunjukkan learnability kuat (turun 63,8%). Latihan: rancang skenario 3 percobaan untuk fitur penjadwalan rapat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan kurva belajar matematis kompleks multi-bulan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi dimensi efisiensi ISO 9241-11 di Bab 1 dan pelaporan ringkas di Bab 17 (ISO 9241-11, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan antarmuka profesional terlalu rumit hanya dari satu percobaan pertama tanpa mengukur adaptasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Analisis Statistik Praktis untuk Data Usability</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan teknik statistik praktis yang tepat untuk ukuran sampel kecil hingga menengah di dunia riset produk, termasuk interval kepercayaan dan perbandingan antar-desain.</p>
  <details>
  <summary><h3>A. Interval Kepercayaan Binomial untuk Sampel Kecil (Adjusted-Wald)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti angka tunggal yang tampak terlalu pasti dengan rentang estimasi jujur untuk tingkat keberhasilan tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rentang Adjusted-Wald pada tingkat kepercayaan 95% untuk data lulus/gagal berukuran kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa rumus Wald biasa meleset pada sampel kecil (n &lt; 30) atau hasil 100% (semua lulus); prinsip penambahan z^2/2 pada pembilang dan z^2 pada penyebut (tambah 2 sukses dan 2 gagal untuk kepercayaan 95%); cara membaca rentang secara komunikatif (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Adjusted-Wald CI</em> = metode interval kepercayaan binomial untuk proporsi yang tetap akurat walau sampel kecil atau proporsi mendekati 0% maupun 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan 95% (z ≈ 1,96, z^2 ≈ 4): p_adj = (x + 2)/(n + 4), lalu margin E = 1,96 * sqrt(p_adj * (1 - p_adj) / (n + 4)). Contoh: 8 dari 10 peserta berhasil. p_adj = 10/14 = 0,714; E = 1,96 * sqrt(0,714*0,286/14) = 0,237. Rentang 95%: 47,7% hingga 95,1% (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meski 8/10 terlihat seperti 80%, rentang sebenarnya cukup lebar (48%–95%) sehingga tim perlu berhati-hati sebelum mengklaim angka pasti. Latihan: hitung rentang Adjusted-Wald 95% jika 10 dari 10 peserta berhasil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inferensi Bayesian atau pemodelan regresi logistik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk melaporkan TSR dari Bab 6 secara bertanggung jawab (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'keberhasilan 100%' dari sampel 5 orang seolah-olah seluruh pengguna dunia pasti berhasil.</p>
  </details>
  <details>
  <summary><h3>B. Interval Kepercayaan untuk Waktu Tugas (Log-Transform)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rentang ketidakpastian waktu penyelesaian tugas dengan tetap menghormati distribusi miring positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan transformasi logaritma natural sebelum menghitung interval kepercayaan t lalu mengembalikannya ke satuan detik.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa interval simetris di atas mean biasa bisa menghasilkan batas bawah negatif yang tidak masuk akal; penggunaan distribusi t Student untuk sampel kecil (df = n - 1); transformasi balik exp() menghasilkan interval asimetris realistis (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Log-transformed CI</em> = interval kepercayaan yang dihitung pada rata-rata dan simpangan baku ln(t), lalu dieksponensialkan kembali ke satuan waktu asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 5 tahap: (1) hitung y_i = ln(t_i); (2) cari rata-rata y_bar dan simpangan baku s_y; (3) ambil nilai kritis t untuk df = n - 1; (4) hitung batas log = y_bar ± t * (s_y / sqrt(n)); (5) eksponensialkan kedua batas untuk memperoleh rentang dalam detik (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila mean log waktu = 3,5 (33,1 detik) dengan batas bawah 3,2 dan atas 3,8, rentang 95% menjadi 24,5 hingga 44,7 detik—menggambarkan variasi waktu asli dengan rapi. Latihan: jelaskan mengapa batas atas selalu lebih jauh dari pusat dibanding batas bawah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji non-parametrik lanjutan di luar kebutuhan praktis produk.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan langsung dari perhitungan geometric mean pada Bab 6 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan 'waktu rata-rata 25 detik ± 30 detik' yang secara matematis menyiratkan waktu negatif.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan Dua Desain: Within-Subjects vs Between-Subjects</h3></summary>
  <p><strong>Catatan:</strong> Memilih rancangan studi perbandingan serta uji statistik yang cocok agar kesimpulan perbedaan dua versi desain sah secara ilmiah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara paired t-test, two-sample t-test, McNemar, atau uji proporsi dua sampel sesuai desain studi.</p>
  <h4>Poin bahasan</h4>
  <p>Within-subjects (peserta sama mencoba A dan B — butuh lebih sedikit sampel, wajib counterbalancing); Between-subjects (kelompok terpisah — tanpa efek belajar, butuh sampel lebih besar); pasangan uji data kontinu (waktu/SUS) dan data biner (lulus/gagal) (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Within-subjects</em> = rancangan berpasangan di mana setiap partisipan menilai kedua kondisi uji. <em>Between-subjects</em> = rancangan independen dengan kelompok berbeda untuk tiap kondisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks pemilihan uji: (1) data biner berpasangan: uji McNemar; (2) data biner independen: uji N-1 Chi-Square atau Fisher Exact (bila sel kecil); (3) data kontinu/rating berpasangan: paired t-test; (4) data kontinu/rating independen: Welch two-sample t-test (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji prototipe halaman utama lama vs baru dengan 20 peserta yang mencoba keduanya (diacak urutannya), gunakan paired t-test untuk skor SUS dan McNemar untuk keberhasilan tugas. Latihan: tentukan uji statistik untuk perbandingan 2 aplikasi kompetitor dengan 2 kelompok masing-masing 30 orang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ANOVA multi-faktor kompleks atau analisis multivariat.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan counterbalancing dari Bab 3 dan menjadi jembatan ke uji A/B pada Bab 14 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji dua sampel independen untuk data berpasangan sehingga daya deteksi statistik turun sia-sia.</p>
  </details>
  <details>
  <summary><h3>D. Uji Tolok Ukur (Benchmark Test) Terhadap Target Bisnis</h3></summary>
  <p><strong>Catatan:</strong> Menjawab apakah produk sudah benar-benar melampaui ambang batas kualitas yang disepakati dengan bukti statistik memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah rata-rata SUS atau tingkat penyelesaian tugas melampaui target minimum secara signifikan.</p>
  <h4>Poin bahasan</h4>
  <p>Perumusan hipotesis nol dan alternatif satu arah (misal TSR &gt; 75% atau SUS &gt; 68); penggunaan uji binomial eksak untuk keberhasilan dan one-sample t-test untuk skor kuesioner; membedakan signifikansi statistik dari relevansi praktis (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>One-sample test</em> = prosedur statistik yang menguji apakah rata-rata atau proporsi sampel berbeda secara bermakna dari suatu nilai acuan tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat: (1) tetapkan nilai target sebelum pengumpulan data (misal SUS = 68); (2) hitung selisih rata-rata sampel terhadap target; (3) periksa apakah batas bawah interval kepercayaan sudah berada di atas target (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skor rata-rata SUS sebesar 71 pada 15 peserta mungkin belum cukup membuktikan secara statistik bahwa produk melampaui tolok ukur industri 68 jika rentang 95%-nya masih 64–78. Latihan: tafsirkan hasil SUS rata-rata 79 dengan rentang 95% (73–85) terhadap target 68.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan KPI keuangan perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan tolok ukur SUS 68 di Bab 8 (Sauro &amp; Lewis, 2016; Bangor et al., 2008).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan produk 'resmi lolos target' hanya karena angka rata-rata melewati batas 0,5 poin.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Nilai p, Ukuran Efek, dan Kesalahan Tipe I/II</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah tafsir nilai p yang kerap terjadi dalam laporan produk serta selalu mendampingkannya dengan besarnya dampak nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti nilai p, effect size, serta konsekuensi false positive dan false negative dalam bahasa sederhana kepada pemangku kepentingan.</p>
  <h4>Poin bahasan</h4>
  <p>Makna p-value secara tepat (bukan peluang hipotesis benar); risiko positif palsu (Tipe I, alpha = 0,05) dan negatif palsu (Tipe II, beta = 0,20); pentingnya ukuran efek (selisih absolut/persentase) untuk keputusan bisnis (Sauro &amp; Lewis, 2016; Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Effect size</em> = besarnya perbedaan nyata antar-kondisi (misal penghematan 18 detik atau kenaikan SUS 12 poin), terlepas dari ukuran sampel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan komunikasi 3 kalimat: (1) laporkan arah dan besar selisih terlebih dulu; (2) sertakan rentang kepercayaan; (3) sebutkan p-value sebagai konteks kehati-hatian terhadap faktor kebetulan (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 10.000 pengguna, perbedaan waktu 0,4 detik bisa menghasilkan p &lt; 0,01 (signifikan secara statistik) namun tidak berarti secara praktis bagi pengalaman manusia. Latihan: tulis ringkasan 2 kalimat untuk manajemen ketika p = 0,03 dan waktu turun dari 45 detik ke 28 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi multiple testing tingkat lanjut (dibahas khusus konteks A/B di Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi interpretasi hasil A/B testing di Bab 14–15 (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut 'p = 0,08 berarti kedua desain terbukti identik' padahal hanya belum cukup bukti kuat untuk membedakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: System Usability Scale (SUS) dan Adaptasi Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas instrumen persepsi kegunaan paling luas di dunia, cara menghitung skor dengan akurat, standar interpretasi industri, serta validasi adaptasi Bahasa Indonesia.</p>
  <details>
  <summary><h3>A. Struktur 10 Pernyataan SUS (John Brooke, 1996)</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan penggunaan pernyataan positif dan negatif berselang-seling serta skala Likert 5 poin pada SUS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kuesioner SUS standar tanpa mengubah makna inti pernyataan maupun urutan selang-selingnya.</p>
  <h4>Poin bahasan</h4>
  <p>Sejarah pengembangan cepat dan ekonomis oleh Brooke (1996); 5 butir positif (ganjil) dan 5 butir negatif (genap); skala 1 (Sangat Tidak Setuju) sampai 5 (Sangat Setuju); mengapa SUS cocok untuk mengukur persepsi kegunaan secara global lintas produk (Brooke, 1996; Bangor et al., 2008).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SUS (System Usability Scale)</em> = kuesioner terstandar 10 butir untuk menilai persepsi kegunaan keseluruhan sistem pada rentang skor 0 hingga 100.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemasangan standar: (1) berikan segera sesudah partisipan selesai mengerjakan seluruh tugas utama sebelum diskusi penutup panjang; (2) instruksikan responden memilih reaksi cepat pertama tanpa terlalu lama berpikir; (3) pastikan setiap butir wajib diisi (Brooke, 1996).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Butir ganjil seperti 'Saya berpikir akan sering menggunakan sistem ini' diimbangi butir genap seperti 'Saya merasa sistem ini terlalu rumit' untuk menekan bias menyetujui semua pernyataan. Latihan: identifikasi alasan mengapa menghapus satu butir SUS merusak perbandingan ke norma industri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan kuesioner psikometri baru dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan skor di subbab 8.B dan interpretasi di subbab 8.C (Brooke, 1996).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti skala 1–5 menjadi 1–4 atau menghapus pernyataan negatif demi mempercepat pengisian.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Perhitungan Skor SUS Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perhitungan skor SUS benar untuk setiap responden serta menghitung rata-rata kelompok tanpa kekeliruan konversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor SUS individual dari 10 jawaban mentah secara manual maupun dengan rumus spreadsheet.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan transformasi butir ganjil (x - 1) dan butir genap (5 - x); penjumlahan kontribusi (rentang 0–40); perkalian faktor 2,5 untuk konversi ke skala 0–100; penanganan jarang satu jawaban kosong (gunakan nilai tengah netral 3 atau eksklusi sesuai kebijakan konsisten) (Brooke, 1996; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Rumus SUS</em> = 2,5 x [ sum_ganjil(x_i - 1) + sum_genap(5 - x_i) ].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh terhitung: misal jawaban responden berturut-turut untuk butir 1–10 adalah [4, 2, 5, 1, 4, 2, 4, 2, 5, 1]. Ganjil (1,3,5,7,9): (4-1)+(5-1)+(4-1)+(4-1)+(5-1) = 3+4+3+3+4 = 17. Genap (2,4,6,8,10): (5-2)+(5-1)+(5-2)+(5-2)+(5-1) = 3+4+3+3+4 = 17. Total = 34. Skor SUS = 34 x 2,5 = 85,0 (Brooke, 1996).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan paling sering adalah lupa mengurangkan 5 untuk butir genap sehingga hasil justru terbalik. Latihan: hitung skor SUS untuk pola jawaban serba netral [3,3,3,3,3,3,3,3,3,3] (hasil wajib 50,0) dan pola [5,1,4,2,5,2,4,1,4,2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik faktor analisis statistik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menyajikan tolok ukur persepsi pada dashboard metrik Bab 17 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap skor SUS adalah persentase seperti nilai ujian 85% benar.</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi Skor SUS: Norma 68, Peringkat Huruf, dan Kata Sifat</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan angka SUS mentah ke dalam kategori kualitas yang mudah dipahami pemangku kepentingan non-teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan skor SUS menggunakan rata-rata norma industri 68, kategori penerimaan, dan skala kata sifat Bangor.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa rata-rata lintas ratusan studi berada di sekitar skor 68 (Bangor et al., 2008; Sauro &amp; Lewis, 2016); rentang penerimaan (Not Acceptable &lt; 50, Marginal 50–70, Acceptable &gt; 70); pemetaan ke kata sifat (Poor, OK, Good, Excellent, Best Imaginable) dan persentil; mengapa skor 70 berbeda dari 'nilai C atau lulus' di sistem sekolah biasa (Bangor et al., 2008).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Norma SUS 68</em> = rata-rata empiris historis dari evaluasi ratusan produk antarmuka sehingga skor di atas 68 berarti di atas rata-rata industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan interpretasi cepat: di bawah 51 (kritis, perlu perbaikan menyeluruh), 51–67 (di bawah rata-rata, prioritas iterasi), 68–73 (cukup/rata-rata baik), 74–84 (baik/memuaskan), 85 ke atas (sangat baik/sangat mudah digunakan) (Bangor et al., 2008; Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skor SUS 72 pada aplikasi layanan pajak daerah sebenarnya sudah sedikit melampaui rata-rata global 68, namun tim tetap menargetkan 80 agar pengalaman pengguna semakin lancar. Latihan: sajikan arti skor 61 dan skor 86 dalam satu kalimat ramah eksekutif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi langsung skor SUS dengan valuasi merek global.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke perbandingan tolok ukur one-sample t-test di Bab 7 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan skor SUS 68 dengan nilai ujian merah lalu memicu kepanikan yang tidak perlu.</p>
  </details>
  <details>
  <summary><h3>D. Adaptasi SUS Bahasa Indonesia (Sharfina dan Santoso, 2016)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan terjemahan yang telah diuji keterpahaman dan keandalannya pada responden Indonesia alih-alih menerjemahkan bebas sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan versi Bahasa Indonesia SUS yang telah diadaptasi secara akademis serta menghindari istilah kaku.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa terjemahan harfiah kata per kata kerap membingungkan responden lokal (misal frasa 'cumbersome' atau 'well integrated'); temuan reliabilitas adaptasi Sharfina dan Santoso (2016); contoh penyesuaian kata 'sistem' menjadi 'aplikasi' atau 'situs' secara konsisten; validasi uji baca ringan sebelum penyebaran besar (Sharfina &amp; Santoso, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Adaptasi lintas budaya</em> = penyesuaian redaksi instrumen agar makna psikometris aslinya tetap terjaga dalam bahasa dan konteks responden setempat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan di Indonesia: (1) rujuk butir adaptasi Sharfina dan Santoso (2016); (2) sesuaikan satu kata benda produk ('aplikasi ini'/'portal ini') secara seragam di seluruh 10 butir; (3) periksa konsistensi internal (Cronbach alpha) bila mengumpulkan data sampel besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei pengguna aplikasi ojek atau belanja di Indonesia, kata 'kompleks' lebih mudah dipahami saat dijelaskan secara lugas sebagai 'rumit' atau 'berbelit-belit' dalam konteks kalimat yang tetap mempertahankan nada aslinya. Latihan: tinjau 10 butir terjemahan tim Anda terhadap versi standar agar konsisten.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas adaptasi instrumen kepribadian psikologi klinis.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung penerapan studi pada startup dan layanan publik Indonesia di Bab 16–18 (Sharfina &amp; Santoso, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti makna butir dengan kalimat slang atau menambahkan dua pernyataan ekstra di tengah daftar SUS.</p>
  </details>
  <details>
  <summary><h3>E. Subskala Usability vs Learnability dan Keterbatasan SUS</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan melihat dua dimensi internal SUS serta memahami apa yang tidak dapat diungkap oleh skor angka tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan skor SUS dengan temuan kualitatif agar rekomendasi perbaikan tetap spesifik.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan historis 8 butir Usability dan 2 butir Learnability (butir 4 dan 10) serta catatan bahwa SUS terutama dirancang sebagai satu ukuran global; mengapa SUS tidak memberi tahu halaman mana yang rusak; pentingnya menggabungkan SUS dengan observasi tugas dan komentar terbuka (Brooke, 1996; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Skor global</em> = ringkasan satu angka persepsi kemudahan sistem yang tidak merinci lokasi spesifik hambatan antarmuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi laporan efektif: (1) tampilkan skor SUS keseluruhan + interval kepercayaan; (2) lampirkan 1 pertanyaan terbuka 'apa satu hal yang paling ingin Anda perbaiki?'; (3) pasangkan dengan daftar 3 masalah teratas dari observasi tugas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim menerima skor SUS 54 namun bingung harus memperbaiki apa; dengan membaca komentar terbuka dan rekaman tugas, langsung terlihat bahwa kebingungan terpusat pada alur unggah dokumen identitas. Latihan: rancang 2 pertanyaan tindak lanjut singkat sesudah kuesioner SUS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evaluasi kualitas fitur teknis atau keamanan data.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani ke kuesioner pasca-tugas dan loyalitas di Bab 9 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan survei SUS semata untuk merancang ulang fitur tanpa pernah melihat rekaman perilaku pengguna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Metrik Persepsi Lain: SEQ, UMUX-Lite, CSAT, dan NPS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kuesioner ringkas untuk tingkat tugas maupun tingkat produk, membandingkan kegunaan praktisnya, serta membahas cara mencegah salah pakai Net Promoter Score (NPS).</p>
  <details>
  <summary><h3>A. Single Ease Question (SEQ) untuk Evaluasi Per Tugas</h3></summary>
  <p><strong>Catatan:</strong> Mengukur persepsi kemudahan langsung di akhir setiap tugas menggunakan satu pertanyaan berskala 7 poin yang sangat ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyisipkan SEQ di akhir setiap skenario tugas dan membandingkan skor antar-tugas untuk menemukan titik terlemah.</p>
  <h4>Poin bahasan</h4>
  <p>Bunyi standar 'Secara keseluruhan, seberapa mudah atau sulit tugas ini?' pada skala 1 (Sangat Sulit) hingga 7 (Sangat Mudah); norma rata-rata sekitar 5,5; mengapa SEQ berkorelasi erat dengan keberhasilan tugas dan waktu (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SEQ (Single Ease Question)</em> = kuesioner pasca-tugas 1 butir berskala 7 poin untuk menangkap tingkat kemudahan yang dirasakan segera sesudah tugas berakhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) sajikan SEQ segera setelah setiap tugas selesai; (2) jangan mengubah rentang 1–7 menjadi 1–5; (3) bandingkan rata-rata tiap tugas terhadap norma 5,5 dan tandai tugas berskor di bawah 5,0 sebagai kandidat perbaikan utama (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji 4 tugas aplikasi perbankan, tugas 'cek saldo' mendapat SEQ 6,6, 'transfer sesama' 6,1, 'bayar BPJS' 4,3, dan 'atur limit kartu' 3,8—langsung menyoroti dua alur yang paling butuh perombakan. Latihan: buat grafik batang perbandingan hipotetis 4 tugas beserta garis norma 5,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan SUS untuk penilaian persepsi produk keseluruhan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metrik perilaku per tugas di Bab 6 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menanyakan SEQ sekali saja di akhir seluruh sesi setelah pengguna lupa tugas mana yang tadi menyulitkan.</p>
  </details>
  <details>
  <summary><h3>B. UMUX-Lite: Alternatif Sangat Ringkas (2 Butir) untuk SUS</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan dua pertanyaan singkat ketika responden berada dalam alur survei dalam aplikasi (in-app) yang sensitif terhadap panjang kuesioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan UMUX-Lite (2 butir), mengonversinya ke skala perkiraan SUS, dan mengetahui batas ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <p>Dua pernyataan inti UMUX-Lite (kemampuan memenuhi kebutuhan dan kemudahan digunakan) pada skala 1–7; korelasi tinggi dengan SUS pada studi besar; kapan memilih UMUX-Lite dibanding SUS penuh (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>UMUX-Lite</em> = kuesioner 2 butir yang dirancang sebagai versi ultra-ringkas untuk memantau persepsi kegunaan produk secara berkala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi umum (skala 1–7): hitung rata-rata persentase skor ((q1 + q2 - 2) / 12) x 100, atau gunakan rumus regresi Sauro-Lewis: 0,65 x [((q1 + q2 - 2)/12) x 100] + 22,9 untuk memperkirakan nilai setara SUS (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengumpulkan umpan balik dari ribuan pengguna aktif melalui pop-up singkat di situs, 2 butir UMUX-Lite menghasilkan tingkat respons jauh lebih tinggi daripada 10 butir SUS. Latihan: hitung skor perkiraan SUS jika responden menjawab q1 = 6 dan q2 = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan indeks psikometri khusus perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pilihan efisien untuk survei berkala pasca-rilis di Bab 17 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka mentah UMUX-Lite tanpa konversi langsung dengan skor SUS 68.</p>
  </details>
  <details>
  <summary><h3>C. CSAT (Customer Satisfaction) untuk Evaluasi Alur Spesifik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kepuasan sesaat setelah interaksi layanan selesai serta membedakannya dari metrik kegunaan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pertanyaan CSAT 5 poin yang tepat waktu serta menghitung persentase skor puas secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Format skala 1–5 (Sangat Tidak Puas hingga Sangat Puas); cara hitung CSAT = jumlah respons 4 dan 5 dibagi total respons dikali 100%; sensitivitas terhadap faktor non-UI (harga, kecepatan pengiriman, keramahan CS); memadukan CSAT dengan alasan pilihan (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>CSAT</em> = persentase responden yang menyatakan puas (skor 4 atau 5 pada skala 5 poin) terhadap sebuah interaksi atau layanan tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan: CSAT (%) = (n4 + n5) / N_total x 100%. Contoh: dari 200 respons pasca-transaksi, terdapat 90 skor 5 dan 62 skor 4; maka CSAT = 152/200 = 76%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika CSAT pembelian turun padahal task success tetap tinggi, cek komentar terbuka karena penurunan mungkin dipicu keterlambatan kurir, bukan antarmuka. Latihan: hitung CSAT dan tulis 1 pertanyaan lanjutan bersyarat untuk responden yang memilih skor 1–3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas riset kepuasan pelanggan makro ritel luring.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metrik persepsi tugas di subbab 9.A dan pelaporan triwulanan di Bab 17 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur skor CSAT pasca-pengiriman dengan CSAT penggunaan layar aplikasi dalam satu angka tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Net Promoter Score (NPS): Perhitungan dan Keterbatasannya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung NPS secara benar sekaligus memahami mengapa NPS adalah metrik loyalitas yang dipengaruhi banyak faktor di luar usability.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung NPS dari distribusi jawaban 0–10 dan menjelaskan secara jujur apa yang bisa dan tidak bisa disimpulkan darinya.</p>
  <h4>Poin bahasan</h4>
  <p>Pertanyaan standar kemungkinan merekomendasikan (0–10); kelompok Detractor (0–6), Passive (7–8), Promoter (9–10); rumus %Promoter - %Detractor (rentang -100 hingga +100); alasan NPS tidak boleh menjadi satu-satunya metrik desain UX karena dipengaruhi harga, merek, dan layanan (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>NPS</em> = selisih persentase responden Promoter (9–10) dikurangi persentase Detractor (0–6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh terhitung: dari 200 responden, Promoter = 100 (50%), Passive = 60 (30%), Detractor = 40 (20%). Maka NPS = 50 - 20 = +30. Perhatikan bahwa perubahan kecil di batas 6 ke 7 atau 8 ke 9 sangat menggeser skor (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah layanan logistik bisa memiliki aplikasi yang sangat mudah dipakai (SUS 82) tetapi NPS hanya +5 karena tarif ongkir naik atau paket sering terlambat. Latihan: hitung NPS untuk data 45 Promoter, 30 Passive, dan 25 Detractor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pemasaran rujukan pelanggan (referral marketing).</p>
  <h4>Keterkaitan</h4>
  <p>Berbeda fungsi dari SUS (Bab 8) dan wajib didampingi metrik perilaku (Bab 6) (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kenaikan NPS otomatis membuktikan perbaikan desain tombol berhasil tanpa mengontrol faktor promo.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Kombinasi Metrik yang Tepat untuk Produk</h3></summary>
  <p><strong>Catatan:</strong> Menyusun paket kecil 3–4 metrik yang saling melengkapi agar tim tidak tenggelam dalam terlalu banyak angka tanpa arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kerangka kombinasi metrik (performa + persepsi + loyalitas) yang ringkas dan siap dipakai setiap kuartal.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip triangulasi metrik (apa yang mereka lakukan vs apa yang mereka rasakan); matriks pemilihan metrik menurut tujuan (perbaikan fitur, tolok ukur rilis, pemantauan kuartalan); menghindari kelelahan survei responden (Sauro &amp; Lewis, 2016; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Paket metrik inti</em> = sekumpulan kecil indikator objektif dan subjektif yang secara bersama-sama mencakup efektivitas, efisiensi, dan kepuasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekomendasi ringkas: (1) uji fitur baru: TSR + Time on Task + SEQ; (2) tolok ukur rilis besar: TSR + Time on Task + SUS; (3) pemantauan produk aktif: CSAT/UMUX-Lite dalam aplikasi + NPS berkala + rasio konversi produksi (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim aplikasi edukasi memilih 3 angka utama untuk setiap peluncuran modul kursus baru: penyelesaian tugas kuis (TSR), skor kemudahan kuis (SEQ), dan skor SUS per kuartal. Latihan: tentukan paket 3 metrik terbaik untuk fitur pengajuan klaim asuransi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orkestrasi data warehouse perusahaan skala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok metrik inti sebelum beralih ke varian pengujian lanjutan (Bab 10–13) (ISO 9241-11, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan semua kuesioner (SUS + UMUX-Lite + CSAT + NPS) sekaligus pada akhir satu sesi 30 menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Unmoderated Remote Testing dan Guerrilla Testing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dua pendekatan pengujian cepat dan hemat biaya: uji jarak jauh tanpa moderator untuk menjangkau lebih banyak sampel secara asinkron, serta uji gerilya di lapangan untuk validasi kilat.</p>
  <details>
  <summary><h3>A. Kapan Memilih Moderated vs Unmoderated Testing</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off kecepatan, kedalaman wawasan kualitatif, biaya, dan risiko salah baca tugas di antara kedua mode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu studi lebih tepat dijalankan secara termoderasi langsung atau tanpa moderator.</p>
  <h4>Poin bahasan</h4>
  <p>Moderated (fleksibel bertanya ulang, cocok untuk purwarupa awal dan tugas rumit) vs Unmoderated (cepat, paralel, hemat biaya per partisipan, cocok untuk tolok ukur besar atau alur sudah jelas); risiko peserta mengklik cepat demi insentif (Sauro &amp; Lewis, 2016; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Unmoderated testing</em> = uji kegunaan jarak jauh di mana partisipan menyelesaikan tugas sendiri mengikuti instruksi tertulis tanpa kehadiran moderator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keputusan: (1) gunakan moderated bila prototipe masih rapuh atau ingin menggali alasan mendalam; (2) gunakan unmoderated bila alur stabil, butuh sampel 20–50 orang dalam 2 hari, atau ingin menghindari bias pewawancara (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Startup memvalidasi dua desain tombol checkout memakai unmoderated test ke 40 pengguna untuk mengukur task success dan waktu dalam 24 jam, lalu menjalankan 5 sesi moderated guna memahami keraguan di halaman biaya admin. Latihan: pilih mode paling cocok untuk 3 skenario pengujian fitur baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi teknis vendor tertentu secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani perencanaan sampel Bab 2 ke eksekusi asinkron di subbab 10.B–10.C (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan unmoderated test pada purwarupa yang penuh tautan buntu sehingga peserta menyerah dan data menjadi tidak berguna.</p>
  </details>
  <details>
  <summary><h3>B. Merancang Tugas dan Pertanyaan Kontrol Kualitas Tanpa Moderator</h3></summary>
  <p><strong>Catatan:</strong> Menulis instruksi super jelas untuk mencegah salah tafsir karena tidak ada moderator yang meluruskan kebingungan secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol unmoderated yang tahan uji lengkap dengan pertanyaan perhatian (attention check).</p>
  <h4>Poin bahasan</h4>
  <p>Kalimat tugas pendek dan bebas istilah internal; batas durasi ideal 10–15 menit agar peserta tidak kelelahan; pertanyaan kontrol kualitas untuk menyaring responden asal klik (speeder/cheater); uji coba dengan 2 rekan sebelum dibuka ke publik (Sauro &amp; Lewis, 2016; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Attention check</em> = pertanyaan verifikasi sederhana untuk memastikan partisipan benar-benar membaca instruksi dan menjalankan tugas dengan serius.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist desain protokol: (1) pecah tugas panjang menjadi 2–3 sub-tugas ringkas; (2) sertakan layar sukses yang jelas agar sistem tahu kapan timer berhenti; (3) sisipkan 1 pertanyaan terbuka singkat sesudah tugas kunci; (4) tinjau ulang 3 hasil pertama secara manual sebelum mengumpulkan sisanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih meminta peserta membaca 1 paragraf cerita 80 kata, tulis dua kalimat langsung: 'Cari sepatu lari ukuran 42 berwarna hitam dengan harga di bawah Rp500.000. Berhenti di halaman detail produk yang Anda pilih.' Latihan: ringkas 1 skenario panjang menjadi maksimal 30 kata.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaturan panel rekrutmen berbayar pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik penulisan skenario di Bab 3 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan semua responden tanpa penyaringan sehingga 30% data diisi bot atau peserta yang tidak membaca instruksi.</p>
  </details>
  <details>
  <summary><h3>C. First-Click Testing dan Pengujian Struktur Menu</h3></summary>
  <p><strong>Catatan:</strong> Mengukur apakah klik pertama pengguna sudah mengarah ke bagian navigasi yang tepat untuk menyelesaikan tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan first-click test dan membaca peta panas (heatmap) klik untuk memperbaiki label navigasi.</p>
  <h4>Poin bahasan</h4>
  <p>Temuan praktis bahwa pengguna yang benar pada klik pertama memiliki peluang berhasil menyelesaikan seluruh tugas jauh lebih tinggi; penggunaan wireframe atau tangkapan layar tunggal; penghitungan persentase klik benar dan waktu ke klik pertama (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>First-click testing</em> = metode cepat yang hanya mencatat titik pertama yang diklik partisipan pada gambar antarmuka ketika diberi suatu tujuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) tampilkan tangkapan layar beranda atau menu utama; (2) ajukan 1 tujuan spesifik (misal 'di mana Anda mencari status pengembalian dana?'); (3) tandai area target benar; (4) hitung persentase peserta yang tepat sasaran dan perbaiki label jika di bawah 70%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada situs layanan kampus, 65% mahasiswa mengklik 'Akademik' saat mencari jadwal ujian ulang padahal halaman tersebut tersembunyi di bawah 'Administrasi'; memindahkan tautan langsung menekan kebingungan secara drastis. Latihan: rancang 3 pertanyaan first-click untuk halaman utama aplikasi belanja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur informasi tree testing lanjutan secara penuh (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat validasi sebelum pengujian alur menyeluruh pada Bab 6 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan klik yang tersebar rata di tiga menu berbeda sebagai 'cukup baik' padahal itu tanda label ambigu.</p>
  </details>
  <details>
  <summary><h3>D. Guerrilla Usability Testing: Uji Kilat 10 Menit di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengadopsi prinsip Krug untuk memperoleh umpan balik nyata secara cepat dan murah di tempat umum atau ruang komunitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan guerrilla testing beretika selama 10–15 menit dengan 3–5 orang dan mencatat temuan terpenting hari itu juga.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan guerrilla testing cocok (alur sederhana, audiens umum, validasi awal cepat) dan kapan tidak cocok (alur B2B khusus, data finansial sensitif); skrip pendekatan sopan; imbalan kecil yang wajar seperti voucher minuman; pencatatan langsung di buku saku (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Guerrilla testing</em> = pengujian informal singkat dengan menghampiri pengguna potensial secara acak di ruang publik untuk mencoba 1–2 tugas cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol 4 langkah: (1) pilih lokasi yang sesuai profil pengguna (misal kafe dekat kampus atau sentra UMKM); (2) perkenalkan diri singkat dan minta izin 10 menit; (3) berikan maksimal 2 tugas singkat pada ponsel uji; (4) ucapkan terima kasih dan segera catat 3 hambatan terbesar sebelum berganti partisipan (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim aplikasi pesan makan melakukan guerrilla test di area makan siang perkantoran selama 1 jam bersama 5 orang pekerja dan menemukan bahwa ikon filter 'Halal' tidak terlihat di bawah banner promo. Latihan: tulis kalimat pembuka sopan 20 detik untuk pendekatan lapangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas survei jalanan riset pasar kuantitatif berskala ratusan orang.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan semangat 'lakukan pengujian kecil secara rutin' dari Krug (2014) ke ritme sprint startup di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa pengguna mencoba alur yang membutuhkan waktu lebih dari 15 menit saat berada di ruang publik.</p>
  </details>
  <details>
  <summary><h3>E. Membersihkan Data Unmoderated dan Deteksi Anomali</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa rekaman serta metrik waktu agar hasil uji tanpa moderator bebas dari peserta yang menyimpang atau tidak valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan eksklusi objektif sebelum menghitung metrik akhir pada studi jarak jauh.</p>
  <h4>Poin bahasan</h4>
  <p>Gejala data bermasalah (durasi terlalu singkat &lt; 10 detik untuk tugas kompleks, tab tidak aktif lama, rekaman kosong, komentar tidak relevan); cara mendokumentasikan jumlah dan alasan data yang dibuang demi transparansi laporan (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Data cleaning</em> = proses penyaringan respons tidak valid memakai kriteria objektif yang ditetapkan sebelum analisis statistik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria verifikasi 4 titik: (1) periksa rekaman layar minimal 10% sampel secara acak dan semua nilai ekstrem; (2) tandai respons yang gagal attention check; (3) buang sesi dengan kendala teknis parah; (4) laporkan jumlah awal dan jumlah akhir yang dianalisis (misal n_awal = 45, n_valid = 39).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi 40 peserta, 3 orang membuka tab lain selama 12 menit di tengah tugas sehingga time on task rata-rata melonjak dua kali lipat; memeriksa rekaman mengungkap bahwa gangguan itu bukan akibat antarmuka. Latihan: susun daftar 3 aturan eksklusi transparan untuk studi unmoderated Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembersihan data gudang analitik big data otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi validitas perhitungan geometric mean dan Adjusted-Wald dari Bab 6–7 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus data peserta yang gagal hanya karena merasa tidak cocok dengan harapan tim desain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sintesis Temuan, Klasifikasi Masalah, dan Prioritisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu mengubah tumpukan catatan dan jam rekaman video menjadi daftar masalah yang jernih, terkelompok, memiliki peringkat keparahan, dan siap diterjemahkan ke tiket perbaikan.</p>
  <details>
  <summary><h3>A. Dari Observasi Mentah ke Pernyataan Masalah yang Jelas</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan gejala perilaku nyata dari opini atau solusi prematur agar akar masalah tidak salah ditangani.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis pernyataan masalah usability yang memuat lokasi, perilaku pengguna, dampak, dan bukti rekaman.</p>
  <h4>Poin bahasan</h4>
  <p>Pola penulisan masalah: Konteks/Layar -> Perilaku yang teramati -> Penyebab yang diduga -> Dampak pada tugas -> Bukti (frekuensi dan kutipan/timestamp); menghindari menulis solusi sebagai masalah ('tidak ada tombol hijau' adalah solusi, bukan masalah) (Krug, 2014; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pernyataan masalah</em> = deskripsi objektif satu hambatan antarmuka berdasarkan bukti observasi tanpa langsung mendikte satu solusi visual tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Templat 4 bagian: (1) Di mana: nama layar/langkah; (2) Apa yang terjadi: berapa dari n peserta mengalami apa; (3) Mengapa penting: dampak pada keberhasilan atau waktu; (4) Bukti: kode partisipan dan timestamp klip video.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buruk: 'Tombol Daftar harus diperbesar.' Baik: 'Pada layar pendaftaran langkah 2, 4 dari 6 peserta menggulir melewati tombol Lanjut karena warna abu-abu pudarnya tampak tidak aktif, menambah waktu tugas rata-rata 19 detik (P1 02:14, P3 03:05).' Latihan: perbaiki 3 catatan mentah menjadi pernyataan masalah tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan dokumen PRD fitur baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bahan utama laporan eksekutif pada Bab 17 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencatat perintah desain pribadi pengamat sebelum memastikan apakah masalahnya benar dialami pengguna.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Masalah Lintas Partisipan (Issue-by-Participant Matrix)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan masalah mana yang muncul berulang pada banyak pengguna versus kejadian langka satu orang saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun matriks partisipan-masalah dan menghitung frekuensi kemunculan tiap isu.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk tabel sederhana (baris = ID masalah, kolom = P1..Pn, sel = tanda terjadi/tidak atau skor dampak); mengidentifikasi masalah sistemik (dialami mayoritas) versus kasus tepi; perhitungan rasio kemunculan (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Issue matrix</em> = tabel silang yang memvisualisasikan sebaran kemunculan setiap masalah usability lintas seluruh partisipan studi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) beri kode unik tiap masalah (M01, M02, ...); (2) isi tanda 1 jika partisipan mengalami masalah tersebut; (3) jumlahkan baris untuk mendapatkan frekuensi; (4) urutkan dari frekuensi dan keparahan tertinggi (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 5 partisipan, M01 (bingung memilih metode kirim) dialami 5/5 peserta, M02 (label kode promo tidak jelas) 3/5 peserta, dan M03 (typo footer) hanya 1/5; urutan fokus perbaikan menjadi sangat transparan. Latihan: susun matriks ringkas untuk 6 masalah dan 5 partisipan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas clustering statistik otomatis teks skala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan catatan real-time Bab 4 dengan peringkat prioritas di subbab 11.C (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Membahas kasus unik satu pengguna selama 30 menit rapat sementara mengabaikan hambatan yang dialami 4 pengguna lain.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Dampak vs Usaha (Impact-Effort Matrix) untuk Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tingkat keparahan masalah usability dengan perkiraan waktu rekayasa agar tim memanen kemenangan cepat terlebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan daftar temuan ke empat kuadran tindakan: Quick Wins, Proyek Besar, Tambalan Kecil, dan Tunda.</p>
  <h4>Poin bahasan</h4>
  <p>Menggabungkan frekuensi dan severity rating (0–4) menjadi skor dampak; melibatkan engineer untuk memperkirakan usaha (jam/hari kerja); mengeksekusi 'Quick Wins' dalam sprint berjalan (Krug, 2014; Nielsen, 1994).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quick Win</em> = perbaikan usability berdaya ungkit tinggi yang hanya membutuhkan waktu pengerjaan singkat (umumnya perubahan teks, urutan, atau visibilitas tombol).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan eksekusi 4 kuadran: (1) Dampak Tinggi + Usaha Rendah = kerjakan segera (sprint ini); (2) Dampak Tinggi + Usaha Tinggi = jadwalkan pada sprint berikutnya; (3) Dampak Rendah + Usaha Rendah = selipkan saat ada jeda; (4) Dampak Rendah + Usaha Tinggi = dokumentasikan lalu tunda (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah label tombol ambigu dari 'Submit' ke 'Konfirmasi Pembayaran' (15 menit kerja, dampak tinggi) selalu didahulukan daripada membangun ulang seluruh arsitektur pencarian (3 minggu kerja). Latihan: tempatkan 6 temuan evaluasi hipotetis ke empat kuadran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik estimasi story point agile mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan skor severity rating dari Bab 5 (Nielsen, 1994) untuk mendorong iterasi produk pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tim desain menaksir usaha rekayasa sendirian tanpa bertanya kepada developer.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Perbaikan Berlebihan (Law of Conservation of Complexity)</h3></summary>
  <p><strong>Catatan:</strong> Mengikuti prinsip Krug bahwa tiap perbaikan masalah harus mengambil perubahan terkecil yang ampuh tanpa merusak alur yang sudah baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih opsi perbaikan paling sederhana dan teruji untuk tiap hambatan utama sebelum merombak layar penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip 'ambil perbaikan paling ringan yang menyelesaikan masalah' (tweak alih-alih redesign total); risiko memunculkan masalah baru saat merombak layar; memverifikasi ulang setelah perbaikan dilakukan (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Perbaikan minimal efektif</em> = modifikasi terkecil pada teks, kontras, posisi, atau umpan balik yang langsung menghilangkan penyebab utama kebingungan pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi opsi: (1) cari 2–3 alternatif solusi; (2) mulai dengan mengevaluasi apakah kejelasan teks atau penempatan tombol sudah cukup; (3) hindari menambah instruksi panjang jika desain visualnya yang membingungkan; (4) uji ulang pada putaran berikutnya (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika pengguna salah mengira total ongkos kirim belum termasuk biaya layanan, menambahkan baris rincian transparan 'Biaya Layanan Rp2.000' langsung menuntaskan masalah tanpa perlu mendesain ulang seluruh halaman keranjang. Latihan: usulkan perbaikan minimal untuk 3 masalah antarmuka umum.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas refaktor kode backend atau pembaruan design token global (Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan filosofi iterasi cepat Krug (2014) di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah jendela pop-up penjelasan panjang setiap kali ada kebingungan alih-alih menyederhanakan alurnya.</p>
  </details>
  <details>
  <summary><h3>E. Menyimpan Repositori Temuan (UX Research Repository) Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pengulangan kesalahan desain dan pengujian yang sama antar-tim dengan pencatatan yang mudah dicari kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang struktur arsip temuan ringan berbasis spreadsheet atau wiki tim dengan penandaan (tag) konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom wajib repositori (tanggal, fitur, metode, jumlah sampel, skor metrik utama, tautan klip, status perbaikan); penandaan per alur produk dan jenis hambatan; peninjauan ulang status perbaikan setiap kuartal (ISO 9241-11, 2018; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Repositori temuan</em> = katalog terpusat yang merekam bukti pengujian, keputusan desain, dan hasil pengukuran ulang lintas rilis produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur minimal: buat satu tabel tunggal dengan filter berdasarkan Fitur, Platform, Keparahan (0–4), dan Status (Baru / Dikerjakan / Terverifikasi Lulus). Pastikan tiap entri menaut ke rekaman atau tangkapan layar asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika desainer baru bergabung dan hendak mengubah halaman checkout, repositori langsung menunjukkan bahwa ikon kupon pernah diuji 4 bulan lalu dan gagal karena tidak terbaca di layar kecil. Latihan: susun skema kolom repositori ringan untuk tim produk beranggotakan 6 orang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan platform repositori enterprise berbayar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus dokumentasi temuan sebelum masuk ke pengujian mobile/konteks khusus di Bab 12 dan pelaporan Bab 17 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan laporan di file presentasi terpisah dengan nama acak yang tidak pernah dibuka kembali oleh siapa pun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Usability Testing pada Aplikasi Mobile dan Konteks Lokal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan khusus menguji aplikasi Android dan iOS di perangkat nyata, layar kecil, koneksi terbatas, serta kebiasaan pengguna di Indonesia.</p>
  <details>
  <summary><h3>A. Menyiapkan Perangkat Uji, Cermin Layar, dan Gestur Tangan</h3></summary>
  <p><strong>Catatan:</strong> Menangkap tidak hanya tampilan layar ponsel, tetapi juga titik sentuh dan gerakan jari partisipan selama sesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan perekaman sesi mobile yang menampilkan sentuhan jari, audio jernih, dan skenario alami tanpa mengganggu genggaman.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa menguji di perangkat asli lebih akurat daripada emulator desktop; menampilkan titik sentuhan (show taps pada opsi pengembang Android); penggunaan mode cermin layar (screen mirroring) atau kamera sekunder di atas bahu; menjaga kenyamanan satu tangan (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Mobile test setup</em> = konfigurasi perekaman yang merekam layar ponsel dan posisi jari secara simultan dengan gangguan minimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist teknis mobile: (1) uji pada ponsel milik partisipan bila memungkinkan atau sediakan unit cadangan; (2) matikan notifikasi pesan pribadi (mode Jangan Ganggu); (3) pastikan baterai minimal 80%; (4) aktifkan perekam layar internal sebagai cadangan bila koneksi mirroring putus (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji aplikasi pemesanan ojek, merekam posisi ibu jari memperlihatkan bahwa tombol 'Ubah Titik Jemput' di sudut kiri atas sulit dijangkau pengguna yang menggenggam ponsel dengan satu tangan. Latihan: siapkan daftar pemeriksaan teknis 5 menit sebelum sesi uji ponsel daring.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian aksesibilitas TalkBack/VoiceOver secara mendalam (cakupan Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas persiapan lingkungan uji Bab 2 ke konteks perangkat genggam (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji aplikasi mobile hanya menggunakan mouse di layar monitor besar 24 inci.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Layar Kecil, Keyboard Virtual, dan Pengisian Formulir</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi hambatan khas perangkat seluler ketika ruang layar terpotong oleh keyboard atau bilah navigasi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skenario tugas mobile yang secara khusus menguji input formulir, pemindaian gambar, dan transisi antar-aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah tombol aksi utama tertutup keyboard virtual; pemilihan jenis keyboard numerik vs teks; kesulitan koreksi salah ketik (typo); kehilangan isi form saat pengguna berpindah aplikasi untuk menyalin kode OTP atau alamat (Krug, 2014; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Context switching</em> = perpindahan sementara pengguna dari aplikasi uji ke aplikasi lain (misal SMS/email) saat menjalankan satu tugas tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa alur formulir mobile: (1) pastikan kolom input aktif terlihat jelas saat keyboard muncul; (2) cek apakah tombol Selanjutnya pada keyboard bergerak ke kolom berikut; (3) uji kembali ke aplikasi sesudah membuka SMS OTP selama 15 detik; (4) ukur error input pada layar 5–6 inci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengguna Android kelas menengah dengan ukuran layar kompak sering gagal menekan tombol 'Kirim' karena terdorong keluar area pandang oleh keyboard virtual 300 dp. Latihan: tulis 2 skenario tugas yang sengaja memicu perpindahan aplikasi untuk menyalin data.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar ukuran target sentuh WCAG 2.2 SC 2.5.8 secara rinci (Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pencatatan error slip di Bab 6 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya dengan perangkat flagship berlayar besar dan memori lega yang jarang mencerminkan mayoritas pengguna.</p>
  </details>
  <details>
  <summary><h3>C. Menguji dalam Kondisi Jaringan Lambat dan Perangkat Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui bagaimana pengalaman pengguna berubah ketika jaringan turun ke 3G/4G tidak stabil atau aplikasi lambat merespons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimulasikan kondisi jaringan lambat secara terkendali dan mengamati apakah status loading serta retry mudah dipahami.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan pembatasan kecepatan jaringan (network throttling) pada dev tools atau proxy; perbedaan persepsi waktu tunggu ketika ada indikator progres vs layar kosong; tombol kirim ganda (double tap) saat koneksi tersendat; mekanisme pemulihan saat gagal memuat (ISO 9241-11, 2018; Nielsen, 1994).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Throttling test</em> = pengujian kegunaan dengan memperlambat kecepatan internet secara sengaja agar perilaku saat koneksi buruk dapat diamati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) jalankan alur utama dengan simulasi koneksi lambat (misal 1–2 Mbps atau latensi 400 ms); (2) amati apakah pengguna menekan tombol 'Bayar' dua kali karena tidak ada feedback; (3) uji skenario koneksi putus sesaat lalu tersambung kembali (Nielsen, 1994).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi kurir di daerah pinggiran kota, tidak adanya pesan jelas saat unggah foto bukti kirim gagal membuat pengguna mengira laporan sudah terkirim padahal data hilang. Latihan: amati 1 layar loading aplikasi Anda dan catat apakah status serta opsi coba ulang sudah jelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi ukuran bundel JavaScript atau arsitektur caching CDN.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan heuristik #1 (Visibility of system status) pada Bab 5 (Nielsen, 1994).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji seluruh alur pada koneksi Wi-Fi kantor berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Konteks Penggunaan Pengguna Indonesia: Bahasa, Pembayaran, dan Kepercayaan</h3></summary>
  <p><strong>Catatan:</strong> Menangkap nuansa perilaku lokal yang sering terlewat dalam panduan pengujian berbahasa Inggris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan skenario uji, pilihan metode pembayaran, dan indikator kepercayaan sesuai konteks pengguna Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan campuran Bahasa Indonesia sehari-hari dan istilah Inggris populer; preferensi metode pembayaran lokal (QRIS, transfer virtual account, COD, dompet digital); kepekaan terhadap transparansi biaya admin dan ongkir; keraguan terhadap tautan verifikasi dan penipuan digital (Krug, 2014; Sharfina &amp; Santoso, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Relevansi kontekstual</em> = kesesuaian skenario, bahasa, mata uang, dan alur transaksi terhadap kebiasaan nyata pengguna sasaran setempat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek lokalisasi uji: (1) gunakan format harga Rupiah lengkap (Rp25.000); (2) hadirkan metode pembayaran yang benar-benar akrab bagi segmen uji; (3) perhatikan kejelasan istilah asing seperti 'Cashback', 'Paylater', atau 'Escrow'; (4) tanyakan singkat tingkat kepercayaan sebelum pengguna menekan tombol konfirmasi akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam uji aplikasi e-commerce dengan pengguna usia 40+ di kota tier-2, istilah 'Checkout' dan 'Redeem Voucher' lebih sering memicu jeda keraguan dibanding 'Lanjut Bayar' dan 'Pakai Kupon'. Latihan: tinjau 1 alur belanja dan identifikasi 4 istilah yang berisiko ambigu bagi pengguna awam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pemasaran regional atau analisis budaya makro.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi adaptasi bahasa instrumen SUS Indonesia di Bab 8 (Sharfina &amp; Santoso, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji aplikasi pasar lokal menggunakan salinan skenario berbahasa Inggris kaku tanpa konteks kebiasaan pembayaran setempat.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Lintas Platform: Web Mobile vs Aplikasi Native</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebiasaan navigasi serta ekspektasi pengguna saat mengakses produk melalui peramban ponsel versus aplikasi terpasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang uji perbandingan lintas platform dengan tugas setara dan metrik efisiensi yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan pola tombol Kembali (Android hardware/gesture vs iOS swipe back); pengaruh banner unduh aplikasi di web mobile terhadap gangguan tugas; sinkronisasi sesi login dan keranjang lintas perangkat (Sauro &amp; Lewis, 2016; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Uji lintas platform</em> = evaluasi paralel terhadap satu tujuan tugas di lebih dari satu sistem operasi atau kanal akses (Android, iOS, web mobile).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan: (1) gunakan skenario tugas yang identik untuk kedua platform; (2) catat metrik TSR, waktu, dan SEQ terpisah untuk Android dan iOS; (3) hindari menyamakan perilaku tombol kembali Android dengan iOS saat menilai jumlah error.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengguna web mobile yang diarahkan untuk membaca artikel sering langsung meninggalkan halaman jika pop-up promosi 'Buka di Aplikasi' menutupi layar penuh dan tombol tutupnya terlalu kecil. Latihan: susun perbandingan 3 aspek navigasi berbeda antara Android dan iOS pada aplikasi Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas panduan desain komponen native Material/Cupertino (Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan sebelum pengujian perbandingan skala besar A/B pada Bab 14 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan seluruh data pengguna Android dan iOS tanpa memeriksa apakah cacat hanya muncul di salah satu platform.</p>
  </details>
  <details>
  <summary><h3>F. Logistik Sesi Jarak Jauh Lintas Zona Waktu dan Koneksi</h3></summary>
  <p><strong>Catatan:</strong> Mengatur sesi daring agar partisipan di luar kota besar tetap mudah bergabung tanpa terkendala teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan panduan bergabung 1 halaman dan rencana cadangan ketika sinyal peserta tidak stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Kejelasan konfirmasi zona waktu (WIB, WITA, WIT); panduan instalasi tautan rapat ringan sebelumnya; pengiriman insentif transparan segera sesudah sesi selesai; etika menghargai waktu peserta (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Buffer teknis</em> = tambahan alokasi waktu 5–10 menit di awal sesi daring untuk menyelesaikan kendala izin berbagi layar atau audio.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist H-1 sesi daring: (1) kirim pengingat lengkap dengan zona waktu yang jelas; (2) minta peserta memilih tempat tenang dan mengisi daya ponsel; (3) sediakan opsi telepon suara apabila audio rapat tersendat; (4) siapkan pengiriman insentif e-wallet maksimal 24 jam pasca-sesi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencantumkan '14:00 WIB (15:00 WITA / 16:00 WIT)' pada undangan mencegah keterlambatan atau ketidakhadiran peserta dari Makassar maupun Jayapura. Latihan: buat templat pesan pengingat WhatsApp H-1 yang ramah dan ringkas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan harga perangkat lunak konferensi video.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keberhasilan pelaksanaan sesi jarak jauh dari Bab 4 dan Bab 10 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak melakukan konfirmasi H-1 sehingga tingkat ketidakhadiran (no-show) melonjak tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengujian Komparatif, Benchmarking, dan Desain Iteratif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membandingkan performa produk terhadap versi sebelumnya atau kompetitor secara adil serta memantau kemajuan kegunaan dari satu rilis ke rilis berikutnya.</p>
  <details>
  <summary><h3>A. Merancang Studi Benchmark Kompetitif yang Adil</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perbandingan antara produk sendiri dan kompetitor tidak memihak secara tidak sengaja akibat pemilihan tugas atau sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun studi benchmarking kompetitif dengan tugas netral, sampel seimbang, dan urutan acak.</p>
  <h4>Poin bahasan</h4>
  <p>Menentukan 2–3 kompetitor utama yang relevan; menulis tugas netral yang tidak memakai istilah unik produk sendiri; memilih rancangan between-subjects atau within-subjects dengan counterbalancing; mencatat baik metrik performa maupun persepsi (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Competitive benchmark</em> = studi evaluasi terstandar yang mengukur efektivitas, efisiensi, dan kepuasan produk sendiri berdampingan dengan produk pesaing pada tugas identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 5 langkah: (1) pilih 4–5 tugas inti industri; (2) rekrut peserta yang mewakili pengguna pasar umum (bukan penggemar berat merek sendiri); (3) acak urutan produk yang dicoba; (4) catat TSR, time on task, dan SUS per produk; (5) laporkan interval kepercayaan bersama selisih angkanya (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membandingkan alur booking hotel antara Aplikasi A dan Aplikasi B, pilih tugas umum seperti 'pesan 1 kamar untuk 2 malam akhir pekan ini dengan sarapan gratis' sehingga tidak menguntungkan filter unik salah satu aplikasi. Latihan: susun 3 tugas netral untuk benchmarking dua aplikasi dompet digital.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis strategi harga atau pangsa pasar kompetitor.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik perbandingan statistik dari Bab 7 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Merekrut pelanggan setia produk sendiri untuk menilai kompetitor sehingga hasilnya langsung bias.</p>
  </details>
  <details>
  <summary><h3>B. Mengukur Kemajuan Antar-Versi (Baseline vs Redesign)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kuantitatif apakah desain baru benar-benar lebih mudah digunakan dibanding desain lama sebelum diluncurkan ke 100% pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan uji baseline sebelum redesign dimulai dan membandingkannya secara konsisten dengan hasil pasca-redesign.</p>
  <h4>Poin bahasan</h4>
  <p>Pentingnya merekam data baseline sebelum tim mulai merombak antarmuka; menjaga konsistensi tugas, rubrik lulus/gagal, dan kuesioner di kedua gelombang uji; menangani efek kebaruan (novelty effect) pada pengguna lama (Sauro &amp; Lewis, 2016; Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Baseline study</em> = pengukuran awal kinerja usability pada versi produk saat ini sebagai pembanding objektif bagi iterasi berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur perbandingan: (1) simpan angka TSR, geometric mean waktu, dan SUS versi lama; (2) setelah prototipe/rilis baru siap, uji ulang memakai protokol persis sama; (3) bandingkan selisih dengan paired t-test (peserta sama) atau two-sample test (peserta baru); (4) verifikasi apakah target bisnis tercapai (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah perombakan alur klaim, waktu penyelesaian turun dari 142 detik (rentang 118–170) menjadi 76 detik (rentang 65–89) dan skor SUS naik dari 59 ke 77—bukti kuat bahwa redesign berhasil. Latihan: tetapkan metrik baseline yang wajib dikunci sebelum merombak halaman profil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses migrasi kode atau manajemen cabang rilis Git.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan siklus uji sumatif Bab 1 ke validasi rilis eksperimen A/B di Bab 14 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah kalimat tugas dan rubrik kelulusan di tengah jalan sehingga data lama dan baru tidak dapat dibandingkan secara adil.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan Metrik ke Skor Komposit (SUM) Secara Hati-Hati</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara meringkas beberapa metrik kegunaan menjadi satu angka pelaporan tunggal untuk manajemen tanpa kehilangan detail diagnostik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun Single Usability Metric (SUM) sederhana yang menstandarkan penyelesaian, waktu, error, dan kepuasan.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep menstandarkan metrik berbeda satuan (persen, detik, jumlah error, skor 1–7) ke skala 0–100 sebelum dirata-rata; kapan skor komposit membantu eksekutif dan kapan justru menyembunyikan kelemahan kritis (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Skor komposit usability</em> = gabungan terbobot dari beberapa indikator performa dan persepsi yang telah distandarkan ke rentang skala yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip penyusunan: (1) tentukan bobot logis (misal efektivitas, efisiensi, dan persepsi masing-masing setara); (2) ubah setiap komponen ke skala 0–100; (3) selalu tampilkan komponen penyusunnya di samping angka komposit agar pembaca tetap bisa melihat metrik mana yang turun (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua tugas dapat memiliki skor komposit sama (75), tetapi tugas pertama lambat walau selalu berhasil, sedangkan tugas kedua cepat namun sering gagal; menampilkan ketiga komponen mencegah keputusan keliru. Latihan: buat tabel ringkasan komponen plus skor komposit untuk 3 tugas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan indeks saham atau pemeringkatan akademik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi paket metrik inti di Bab 9 dan dashboard Bab 17 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan satu skor komposit tunggal tanpa pernah membuka angka keberhasilan tugas di baliknya.</p>
  </details>
  <details>
  <summary><h3>D. Triangulasi Kualitatif, Kuantitatif, dan Data Analitik</h3></summary>
  <p><strong>Catatan:</strong> Memadukan tiga sudut pandang bukti: apa yang dilakukan pengguna di ruang uji, apa yang mereka katakan, dan apa yang terjadi di produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai cerita bukti utuh dengan memadukan data funnel analitik, hasil usability testing, dan suara pelanggan.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi unik tiap sumber data (analitik menunjukkan 'di mana' drop-off terjadi; usability testing menunjukkan 'mengapa' itu terjadi; survei mengukur 'seberapa luas' persepsi); menangani konflik antar-sumber data dengan verifikasi lanjutan (Sauro &amp; Lewis, 2016; Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Triangulasi</em> = penggunaan minimal dua metode atau sumber data berbeda untuk memvalidasi satu kesimpulan tentang perilaku pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sintesis 3 lapis: (1) identifikasi titik jatuh terbesar di funnel produksi (misal 40% keluar di halaman alamat); (2) jalankan uji kegunaan terarah untuk menemukan sebab kebingungan; (3) verifikasi dampak perbaikannya melalui eksperimen A/B atau metrik produksi (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Analitik menunjukkan 38% pengguna meninggalkan halaman pembayaran; uji kegunaan mengungkap pengguna bingung apakah nomor telepon harus memakai +62 atau 08; setelah format diperbaiki dan input menerima keduanya, drop-off turun menjadi 21%. Latihan: hubungkan 1 anomali analitik hipotetis ke rencana verifikasi uji kegunaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi pelacakan event JavaScript atau SQL analitik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari evaluasi lab ke eksperimen daring skala besar di Bab 14 (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap data analitik sudah cukup tanpa pernah mengamati mengapa pengguna berperilaku demikian.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Ulang (Retest) dan Pencegahan Regresi Kegunaan</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus evaluasi dengan memastikan perbaikan yang telah dirilis benar-benar menyelesaikan masalah tanpa menciptakan hambatan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan putaran retest ringkas pasca-perbaikan dan memperbarui status isu di repositori.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan 'dikirim ke produksi' vs 'terverifikasi menyelesaikan masalah pengguna'; retest cepat 3–5 pengguna pada area yang diubah; memantau kemunculan keluhan baru di tiket CS dalam 2 minggu pertama setelah rilis (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Retest</em> = pengujian ulang terfokus setelah perbaikan diterapkan untuk memastikan masalah awal telah hilang dan tidak muncul regresi baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus tutup-simpul: (1) perbaiki 3 masalah teratas; (2) uji ulang alur yang sama dengan 5 peserta baru; (3) bandingkan apakah tingkat kebingungan turun nyata; (4) ubah status di repositori menjadi Terverifikasi Lulus (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim mengganti menu hamburger dengan tab bawah untuk menaikkan keterlihatan fitur utama; uji ulang mengungkap tab kelima terpotong pada ponsel kecil sehingga satu iterasi penyesuaian label segera dilakukan sebelum rilis penuh. Latihan: susun daftar 3 tanda bahwa suatu perbaikan perlu masuk iterasi ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas automated UI regression testing berbasis skrip kode.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok benchmarking sebelum masuk ke topik eksperimen A/B di Bab 14–15 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai masalah sebagai selesai tepat saat kode di-merge tanpa pernah memverifikasi efeknya pada pengguna nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Fondasi Eksperimen A/B untuk Evaluasi Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara merancang eksperimen terkontrol daring (A/B testing) untuk memvalidasi apakah perubahan antarmuka benar-benar meningkatkan metrik pengguna di lalu lintas produksi nyata.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Eksperimen Terkontrol (Control vs Treatment)</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan pengacakan lalu lintas secara bersamaan diperlukan untuk membedakan dampak perubahan desain dari faktor musiman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema A/B test sederhana dengan satu hipotesis jelas, unit pengacakan tepat, dan satu metrik utama.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan perbandingan sebelum-sesudah (rentan faktor hari gajian, promo, musim) versus eksperimen terkontrol paralel (A = kontrol, B = perlakuan); peran pengacakan (randomization); pemilihan unit pengacakan (user ID vs session ID) (Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>OEC (Overall Evaluation Criterion)</em> = metrik utama tunggal atau komposit terarah yang disepakati sebelum eksperimen untuk menentukan menang atau kalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist rancangan A/B: (1) rumuskan hipotesis sebab-akibat berbasis bukti uji kegunaan; (2) pilih satu OEC utama; (3) tetapkan metrik penjaga (guardrail); (4) acak pengguna secara stabil pada tingkat user ID agar pengalaman pengguna tidak berubah-ubah antar-kunjungan (Kohavi et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menguji desain halaman harga baru hanya pada hari Senin–Selasa terhadap minggu lalu dapat tertipu lonjakan promo awal bulan; membagi pengguna secara acak 50/50 pada minggu yang sama mengeliminasi bias kalender. Latihan: susun hipotesis dan OEC untuk uji perubahan teks tombol berlangganan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksperimen multi-armed bandit atau algoritma personalisasi AI.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan validasi perilaku setelah usability testing kualitatif di Bab 13 (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan perbandingan sebelum-sesudah lalu mengklaim kenaikan konversi sepenuhnya berkat warna tombol baru.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Metrik Utama, Sekunder, dan Guardrail Metrics</h3></summary>
  <p><strong>Catatan:</strong> Melindungi produk agar upaya menaikkan satu angka seperti rasio klik tidak merusak metrik jangka panjang seperti retensi atau kecepatan halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun 1 metrik utama, 2–3 metrik diagnostik, dan 2 metrik guardrail untuk setiap eksperimen.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa metrik klik dangkal (CTR) bisa menipu tanpa metrik hilir (penyelesaian transaksi/retensi); peran guardrail metrics (latensi pemuatan, tingkat error, pembatalan pesanan, keluhan CS); keselarasan dengan tujuan bisnis jangka panjang (Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Guardrail metric</em> = metrik pengaman yang tidak boleh memburuk signifikan meskipun metrik utama eksperimen tampak meningkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan paket metrik: (1) OEC: metrik yang langsung mencerminkan tujuan desain (misal rasio penyelesaian checkout); (2) Diagnostik: menjelaskan mekanisme (misal waktu di halaman alamat); (3) Guardrail: menjaga kesehatan produk (misal rasio error pembayaran dan waktu muat halaman) (Kohavi et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Judul notifikasi yang terlalu sensasional mungkin menaikkan klik 18%, tetapi guardrail menunjukkan tingkat pengguna mematikan notifikasi (opt-out) ikut melonjak 45% sehingga varian tersebut harus ditolak. Latihan: tentukan 1 OEC dan 2 guardrail untuk eksperimen pop-up pengingat keranjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur event tracking skala petabyte.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas prinsip keseimbangan metrik dari Bab 9 ke eksperimen produksi (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan jumlah klik semata tanpa mengecek apakah pengguna benar-benar menyelesaikan tugas atau kembali lagi minggu depan.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Ukuran Sampel, Power, dan MDE</h3></summary>
  <p><strong>Catatan:</strong> Memastikan eksperimen memiliki lalu lintas memadai untuk mendeteksi perubahan bermakna sebelum eksperimen dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami hubungan antara baseline conversion, Minimum Detectable Effect (MDE), power (80%), dan durasi pengujian.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep alpha (0,05), statistical power (1 - beta = 0,80), dan MDE (perubahan terkecil yang masih bernilai bisnis); rumus pendekatan cepat untuk dua proporsi; konsekuensi menjalankan A/B test pada startup dengan lalu lintas kecil (Kohavi et al., 2020; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>MDE (Minimum Detectable Effect)</em> = besarnya peningkatan relatif atau absolut minimum yang ingin mampu dideteksi eksperimen secara andal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus pendekatan sampel per varian (alpha = 0,05 dua arah, power = 80%): n ≈ 16 * sigma^2 / delta^2, di mana untuk proporsi baseline p maka sigma^2 = p(1 - p) dan delta = selisih absolut. Contoh: p = 0,10, target naik absolut delta = 0,02 (ke 12%): sigma^2 = 0,09, n ≈ 16 * 0,09 / 0,0004 = 3.600 pengguna per varian (7.200 total) (Kohavi et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu halaman hanya dikunjungi 200 pengguna per hari, mengumpulkan 7.200 pengguna memerlukan 36 hari penuh—menunjukkan bahwa untuk fitur bertrafik kecil, usability testing kualitatif jauh lebih cepat daripada A/B test. Latihan: hitung perkiraan n per varian bila baseline p = 0,20 dan delta = 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan matematis distribusi normal lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep kesalahan Tipe I dan II dari Bab 7 (Sauro &amp; Lewis, 2016; Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan A/B test pada 300 pengunjung lalu berhenti di hari ketiga karena satu varian kebetulan unggul sementara.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Durasi Uji dan Efek Siklus Mingguan</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan eksperimen cukup lama untuk mencakup pola perilaku hari kerja dan akhir pekan secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan durasi minimum 1–2 minggu penuh dan mengenali kapan efek kebaruan (novelty effect) perlu diperiksa.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa menghentikan tes di tengah minggu memicu bias (perilaku Sabtu–Minggu berbeda dari Senin–Jumat); aturan kelipatan 7 hari (minimal 1–2 minggu penuh); memahami novelty effect (pengguna mencoba karena baru) vs primacy effect (pengguna lama kaget perubahan) (Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Novelty effect</em> = lonjakan atau perubahan performa sementara sesudah rilis yang timbul akibat rasa penasaran pengguna terhadap tampilan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penentuan durasi: (1) pastikan durasi minimal >= 7 hari penuh (idealnya 14 hari untuk siklus mingguan stabil); (2) pastikan ukuran sampel target sudah terpenuhi; (3) periksa grafik efek harian apakah selisih stabil atau makin mengecil menjelang akhir periode (Kohavi et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol warna cerah baru pada aplikasi berita meningkatkan klik 12% di hari pertama namun perlahan turun ke 1% di hari ke-10 setelah rasa penasaran mereda. Latihan: jelaskan mengapa menguji halaman pembayaran selama 3 hari saja (Jumat–Minggu) tidak aman untuk ditarik kesimpulannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis deret waktu musiman tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan ukuran sampel di subbab 14.C (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup eksperimen tepat pada jam saat angka terlihat 'hijau' sebelum satu siklus minggu selesai.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Usability Testing, Kapan A/B Testing</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan kedua metode secara cerdas sesuai ukuran trafik, jenis pertanyaan, dan tahap kematangan fitur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kombinasi metode evaluasi terbaik berdasarkan pertanyaan 'mengapa' versus 'seberapa besar'.</p>
  <h4>Poin bahasan</h4>
  <p>Usability testing unggul pada trafik kecil, purwarupa awal, dan memahami akar kebingungan; A/B testing unggul pada perubahan siap rilis dengan trafik tinggi untuk mengukur dampak kuantitatif bersih; alur ideal: usability testing dulu untuk menyempurnakan varian B, lalu A/B test untuk validasi produksi (Kohavi et al., 2020; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Komplementaritas metode</em> = pemakaian uji kegunaan untuk merumuskan dan menyaring kandidat terbaik sebelum diuji skala luas lewat eksperimen daring.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan cepat: (1) belum tahu mengapa pengguna bingung atau fitur belum dibangun: usability testing; (2) sudah punya 2 opsi desain kuat dan trafik ribuan/hari: A/B testing; (3) hasil A/B test mengejutkan atau turun tanpa sebab jelas: lanjutkan sesi usability testing diagnostik (Kohavi et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Startup kecil dengan 1.000 pengguna aktif bulanan akan mendapatkan nilai jauh lebih besar dari 2 putaran usability testing (10 pengguna) per bulan dibanding memaksakan A/B test yang tidak pernah mencapai daya statistik. Latihan: tentukan urutan metode untuk 3 kasus produk berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi teknis feature flag sisi server.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh buku dengan jebakan umum A/B testing di Bab 15 (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap A/B testing membuat usability testing tidak lagi diperlukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menjaga Integritas A/B Testing dan Menghindari Jebakan Statistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kesalahan teknis dan statistik paling sering merusak hasil eksperimen daring beserta pemeriksaan wajib agar angka yang diperoleh benar-benar dapat dipercaya.</p>
  <details>
  <summary><h3>A. Sample Ratio Mismatch (SRM) sebagai Tanda Bahaya Utama</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi ketimpangan rasio lalu lintas aktual terhadap pembagian rencana sebelum mempercayai metrik hasil eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pemeriksaan SRM sederhana dan tahu bahwa eksperimen dengan SRM wajib dihentikan dan diperbaiki terlebih dulu.</p>
  <h4>Poin bahasan</h4>
  <p>Apa itu SRM (rencana 50/50 tetapi aktual tercatat 52/48 pada sampel besar); mengapa selisih kecil pada puluhan ribu pengguna bisa sangat tidak wajar secara statistik; penyebab umum SRM (bug pengalihan halaman, perbedaan kecepatan muat, penyaringan bot tidak merata, cache) (Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SRM (Sample Ratio Mismatch)</em> = ketidakcocokan signifikan antara jumlah pengguna aktual di varian Kontrol dan Perlakuan dibandingkan rasio pembagian yang dirancang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan cepat: lakukan uji Chi-Square goodness-of-fit terhadap rasio rencana (misal 50:50). Jika p-value SRM sangat kecil (Kohavi et al., 2020 menyarankan ambang ketat p &lt; 0,001), jangan percaya hasil OEC dan segera audit implementasi tracking.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rencana 50/50 pada 100.000 pengguna menghasilkan 51.200 di Kontrol dan 48.800 di Perlakuan, selisih 2.400 pengguna jauh melampaui kebetulan statistik (menandakan misalnya bug yang membuat sebagian pengguna Perlakuan gagal memuat kode analitik). Latihan: sebutkan 3 penyebab teknis yang bisa memicu SRM di aplikasi web.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kode middleware pengalihan trafik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang kualitas wajib sebelum membaca hasil eksperimen dari Bab 14 (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan jumlah pengguna 5% antara Kontrol dan Perlakuan lalu langsung mengumumkan varian menang.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya Mengintip Hasil Dini (Peeking Problem) dan p-Hacking</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa memeriksa signifikansi setiap hari dan berhenti saat p &lt; 0,05 melipatgandakan tingkat positif palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menahan penghentian dini dan menjelaskan dengan lugas mengapa rencana ukuran sampel harus dihormati.</p>
  <h4>Poin bahasan</h4>
  <p>Bagaimana fluktuasi acak membuat p-value sering turun sementara di bawah 0,05 pada hari-hari awal; lonjakan false positive dari 5% menjadi jauh lebih tinggi jika mengintip tiap hari; praktik p-hacking (ganti metrik utama sesudah lihat data, buang segmen tertentu tanpa alasan awal) (Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Peeking problem</em> = kebiasaan memantau p-value berulang kali selama eksperimen berjalan dan langsung menghentikannya begitu tampak signifikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan disiplin tim: (1) kunci metrik utama, ukuran sampel, dan tanggal selesai sebelum eksperimen dibuka; (2) pantau hanya metrik kesehatan sistem/guardrail kritis saat tes berjalan; (3) ambil keputusan menang/kalah satu kali di akhir periode yang direncanakan (Kohavi et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim menghentikan uji di hari kedua saat varian B unggul +8% (p = 0,04); ketika dilanjutkan sampai hari ke-14, efeknya justru menyusut menjadi +0,3% (tidak signifikan). Latihan: jelaskan secara sederhana kepada manajer mengapa mengintip setiap pagi bisa membuang waktu rekayasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma sequential testing tingkat lanjut secara matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi ketepatan nilai p yang telah dipelajari pada Bab 7 (Kohavi et al., 2020; Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari-cari satu sub-segmen usia atau kota yang kebetulan hijau lalu mengklaim keseluruhan eksperimen berhasil.</p>
  </details>
  <details>
  <summary><h3>C. Multiple Comparisons Problem (Menguji Terlalu Banyak Metrik atau Varian)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana peluang munculnya temuan kebetulan melonjak tajam ketika satu eksperimen menguji banyak varian atau puluhan metrik sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengendalikan risiko temuan semu memakai pembatasan metrik utama dan konsep koreksi Bonferroni sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus peluang minimal 1 false positive = 1 - (1 - alpha)^k (untuk k = 20 metrik independen dan alpha = 0,05, peluang ≈ 64%); membedakan metrik utama konfirmatori dari metrik eksplorasi; koreksi sederhana alpha_adj = alpha / k (Kohavi et al., 2020; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Multiple comparisons</em> = situasi pengujian banyak hipotesis sekaligus dalam satu studi yang memperbesar peluang salah menyimpulkan kebetulan sebagai dampak nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pencegahan praktis: (1) tetapkan hanya 1 OEC utama untuk keputusan rilis; (2) bila menguji beberapa varian sekaligus (misal A, B, C, D), gunakan ambang lebih ketat seperti Bonferroni (alpha = 0,05 / jumlah perbandingan); (3) perlakukan temuan mengejutkan pada metrik sekunder sebagai hipotesis baru yang wajib diuji ulang (Kohavi et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dashboard menampilkan 20 metrik berbeda pada eksperimen yang sebenarnya tidak berefek apa-apa, rata-rata 1 metrik akan tetap menyala hijau hanya karena faktor kebetulan murni. Latihan: hitung ambang p-value koreksi Bonferroni jika satu eksperimen membandingkan 4 varian baru terhadap Kontrol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur false discovery rate Benjamini-Hochberg secara teknis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan pemilihan OEC tunggal di Bab 14 (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji A/B/C/D/E secara paralel lalu mengumumkan pemenang tanpa memperhitungkan penyesuaian ambang signifikansi.</p>
  </details>
  <details>
  <summary><h3>D. Uji A/A dan Kalibrasi Sistem Eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Memastikan platform pengacakan, pencatatan event, dan rumus statistik tidak mengandung bias bawaan sebelum menguji fitur nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang uji A/A singkat untuk memeriksa keandalan alat eksperimen tim.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip A/A test (dua kelompok identik tanpa perbedaan tampilan); apa yang diharapkan (tidak ada perbedaan signifikan sekitar 95% waktu, tidak ada SRM, distribusi varian seimbang); mendeteksi kebocoran cookie atau perbedaan pencatatan event (Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>A/A test</em> = eksperimen kontrol ganda di mana kedua cabang menerima versi produk yang sama persis guna memverifikasi integritas infrastruktur pengujian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) aktifkan pembagian 50/50 ke dua kode varian identik selama 1 minggu; (2) cek ketiadaan SRM; (3) periksa apakah metrik utama dan guardrail tampak setara secara statistik; (4) jika ditemukan selisih tajam, perbaiki bug sistem sebelum menjalankan A/B test bisnis (Kohavi et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menjalankan uji A/A pertama kali, tim menemukan cabang 'Perlakuan' lebih lambat 150 ms akibat skrip pembungkus eksperimen yang tidak efisien—penemuan yang mencegah bias pada puluhan tes berikutnya. Latihan: tentukan kapan tim perlu mengulang uji A/A (misal setelah migrasi alat analitik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangunan platform eksperimen internal dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perlindungan SRM pada subbab 15.A (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan eksperimen berisiko tinggi di infrastruktur yang belum pernah dikalibrasi.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Twyman dan Penanganan Hasil yang Terlalu Bagus untuk Jadi Nyata</h3></summary>
  <p><strong>Catatan:</strong> Membangun sikap skeptis yang sehat setiap kali melihat lonjakan metrik ekstrem pada eksperimen produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit singkat 4 titik ketika sebuah eksperimen melaporkan hasil sangat mengejutkan.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Twyman ('angka apa pun yang tampak menarik atau terlalu luar biasa biasanya salah'); daftar audit cepat (SRM, duplikasi event, bug tampilan yang menghalangi jalur alternatif, efek musiman); replikasi hasil besar sebelum dipublikasikan ke seluruh organisasi (Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Hukum Twyman</em> = prinsip kehati-hatian eksperimen yang mengingatkan agar setiap angka ekstrem diverifikasi ulang kemungkinan bug-nya sebelum dirayakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit 4 langkah: (1) periksa SRM dan distribusi perangkat; (2) periksa apakah event klik tercatat dua kali di varian baru; (3) buka langsung aplikasi varian B di ponsel dan lakukan transaksi uji; (4) jika masih tampak sangat besar, jalankan tes ulang singkat (holdout) untuk memastikan replikabilitas (Kohavi et al., 2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Klaim 'konversi pendaftaran naik 65%' ternyata disebabkan tombol Batal tersembunyi akibat bug CSS pada varian B, memaksa pengguna menyelesaikan formulir sambil menumpuk keluhan CS. Latihan: sebutkan 3 pertanyaan skeptis yang wajib diajukan saat ada laporan lompatan metrik 40%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas investigasi insiden keamanan sistem produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok eksperimen daring sebelum masuk ke penerapan praktis startup Indonesia di Bab 16 (Kohavi et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung merayakan hasil ekstrem di rapat mingguan tanpa pernah mencoba sendiri varian pemenangnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Iterasi Produk dan Usability Testing di Startup Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengadaptasi seluruh teori evaluasi ke dalam ritme kerja cepat tim produk dan startup di Indonesia yang sering bergerak dengan anggaran ramping, jadwal ketat, dan perangkat beragam.</p>
  <details>
  <summary><h3>A. Ritme Uji Rutin Mingguan (Krug's Monthly/Biweekly Cadence)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pengujian kegunaan dari proyek besar tahunan yang jarang dijalankan menjadi kebiasaan ringan yang terintegrasi dalam sprint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal rutin uji kegunaan 1 hari setiap sprint atau setiap bulan tanpa memperlambat rilis tim rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan 'satu pagi per bulan' dari Krug (2014): 3 partisipan, 30–45 menit per sesi, diskusi tim 1 jam saat makan siang; memprioritaskan 3 masalah paling kritis untuk langsung masuk backlog sprint berikutnya; menjaga momentum belajar bersama (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cadence uji rutin</em> = jadwal tetap yang sudah dipesan di kalender tim untuk menguji produk bersama pengguna secara berkala tanpa menunggu izin proyek khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Agenda 1 hari uji ringan: (1) 09.00–12.00 jalankan 3 sesi uji berurutan dengan jeda 15 menit; (2) 12.00–13.00 makan siang bersama sambil menyepakati 3 masalah teratas; (3) 13.00–14.00 tulis tiket perbaikan ringkas langsung ke papan kerja sprint (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daripada menghabiskan 6 minggu menyusun laporan lengkap 50 halaman yang akhirnya basi karena produk sudah berubah, ritme dua mingguan memastikan temuan selalu segar dan langsung dipakai pada sprint aktif. Latihan: rancang kalender uji rutin 1 kuartal untuk tim sprint dua mingguan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi agile perusahaan multinasional secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan semangat efisiensi praktis Krug (2014) ke manajemen prioritas Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu 'produk benar-benar sempurna' baru mengundang pengguna sehingga tidak pernah ada sesi pengujian.</p>
  </details>
  <details>
  <summary><h3>B. Strategi Evaluasi dengan Anggaran Terbatas (Bootstrapped)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan metode berbiaya rendah tanpa mengorbankan kualitas bukti pada tahap awal startup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rencana pengujian 1 bulan dengan biaya minimal menggunakan alat gratis dan panel komunitas organik.</p>
  <h4>Poin bahasan</h4>
  <p>Rekrutmen organik lewat media sosial komunitas, daftar tunggu pengguna (waitlist), atau pelanggan yang pernah menghubungi CS; pemberian insentif non-tunai yang wajar (voucher saldo, perpanjangan paket gratis); kombinasi audit heuristik internal + 5 sesi guerrilla/daring (Krug, 2014; Sharfina &amp; Santoso, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Evaluasi ramping (lean evaluation)</em> = pendekatan pengujian yang memaksimalkan wawasan per rupiah dan per jam kerja dengan membuang seremoni birokrasi berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan hemat biaya: (1) lakukan 30 menit audit heuristik tim untuk buang masalah kasar; (2) uji purwarupa klikabel ke 5 calon pengguna lewat panggilan layar gratis; (3) pasang kuesioner UMUX-Lite atau SUS Indonesia (Sharfina &amp; Santoso, 2016) pasca-rilis MVP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Startup SaaS B2B tahap awal merekrut 5 pemilik toko daring yang baru mendaftar masa uji coba gratis dengan menawarkan perpanjangan akses 1 bulan sebagai insentif—hasilnya sangat relevan dan hampir tanpa biaya tunai. Latihan: susun anggaran realistis untuk 1 siklus uji 5 partisipan di kota Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi penggalangan dana investor startup.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan guerrilla testing Bab 10 dengan adaptasi instrumen lokal Bab 8 (Krug, 2014; Sharfina &amp; Santoso, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengujian kegunaan wajib memiliki ruang lab cermin satu arah berbiaya ratusan juta rupiah.</p>
  </details>
  <details>
  <summary><h3>C. Menguji Fitur Berisiko Tinggi: Fintech, E-Commerce, dan EdTech</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan fokus evaluasi pada alur yang paling memengaruhi kepercayaan, keamanan finansial, dan retensi pengguna Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tugas kritis dan indikator kewaspadaan spesifik untuk domain fintech, e-commerce, dan pendidikan daring.</p>
  <h4>Poin bahasan</h4>
  <p>Fintech (transparansi bunga/biaya, kejelasan konfirmasi transfer, pencegahan salah ketik nominal); E-commerce (pencarian, perbandingan varian, kupon, ongkos kirim); EdTech (navigasi modul, pengiriman tugas, tampilan skor kuis di ponsel) (ISO 9241-11, 2018; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Alur kritis (critical path)</em> = rangkaian layar dan keputusan utama yang kegagalannya langsung menghentikan pendapatan atau menghilangkan kepercayaan pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritas uji tiap domain: (1) fintech: fokus pada zero-error rate dan kejelasan ringkasan biaya; (2) e-commerce: fokus pada task success checkout dan time on task filter produk; (3) edtech: fokus pada kemudahan belajar (learnability) dan penyelesaian kuis tanpa kehilangan jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi pinjaman resmi, satu baris rincian 'Dana Diterima' dan 'Total Cicilan' yang kurang menonjol langsung memicu ketidakpercayaan pengguna dan pembatalan di layar akhir. Latihan: identifikasi 3 tugas paling kritis untuk satu produk digital lokal yang sering Anda pakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi kepatuhan finansial OJK atau lisensi pendidikan secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metrik performa Bab 6 pada konteks bisnis nyata Indonesia (ISO 9241-11, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu sesi uji pada halaman 'Tentang Kami' sambil melewatkan alur pembayaran utama.</p>
  </details>
  <details>
  <summary><h3>D. Melibatkan Engineer, Product Manager, dan CS sebagai Pengamat</h3></summary>
  <p><strong>Catatan:</strong> Membangun rasa kepemilikan bersama terhadap temuan usability sehingga perbaikan tidak dianggap sekadar keluhan tim desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur ruang pengamatan pasif dan sesi debrief cepat agar semua peran menyepakati masalah langsung dari bukti video.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa menonton 10 menit pengguna asli kesulitan jauh lebih meyakinkan daripada membaca 10 slide; aturan pengamat (kamera/mikrofon mati selama sesi daring, tidak menyela); lembar observasi sederhana 3 catatan utama per pengamat (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Exposure hours</em> = jumlah waktu yang dihabiskan anggota tim produk lintas fungsi untuk mengamati langsung pengguna nyata berinteraksi dengan produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur keterlibatan tim: (1) undang minimal 1 PM dan 1 engineer menonton 1 sesi per sprint; (2) bagikan tautan rapat tanpa akses bicara; (3) sediakan papan catatan bersama untuk menempel kejadian penting; (4) tutup dengan 10 menit debrief segera setelah sesi berakhir (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah melihat langsung 3 pengguna gagal menemukan tombol 'Batalkan Pengiriman', seorang backend engineer langsung menyadari penamaan status di API turut membingungkan antarmuka dan mengusulkan perbaikan di hari yang sama. Latihan: tulis undangan singkat mengajak developer menonton sesi uji selama 30 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen sumber daya manusia atau struktur organisasi korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat efektivitas prioritisasi Impact-Effort Bab 11 dan pelaporan Bab 17 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup pintu proses riset lalu hanya melempar dokumen PDF panjang ke tim rekayasa di akhir proyek.</p>
  </details>
  <details>
  <summary><h3>E. Menyeimbangkan Kecepatan Rilis vs Kualitas Kegunaan</h3></summary>
  <p><strong>Catatan:</strong> Menghadapi tekanan tenggat peluncuran dengan keputusan berbasis risiko yang transparan alih-alih menolak semua rilis atau mengabaikan semua cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kriteria Go/No-Go rilis yang jelas menggunakan skala keparahan masalah (0–4).</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan masalah pemblokir rilis (skor 4 atau TSR alur inti sangat rendah) dari perbaikan lanjutan (skor 1–2); negosiasi ruang lingkup dengan PM memakai bukti dampak pengguna; mencatat utang kegunaan (UX debt) yang ditunda ke sprint berikut (Nielsen, 1994; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>UX debt</em> = kumpulan masalah kegunaan minor hingga sedang yang sengaja ditunda demi tenggat rilis namun harus dicatat dan dijadwalkan ulang untuk dibayar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan Go/No-Go sederhana: (1) jika ada temuan severity 4 pada alur pembayaran/pendaftaran: tahan rilis sampai diperbaiki; (2) jika hanya severity 1–2: rilis aman dengan tiket UX debt terdaftar; (3) jika severity 3: rilis terbatas (staged rollout) sambil memantau metrik dan tiket CS (Nielsen, 1994).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika fitur pelacakan kurir baru siap rilis namun memiliki masalah severity 2 pada penyaringan tanggal lama, tim sepakat meluncurkannya sesuai jadwal sambil memasukkan perbaikan filter ke daftar prioritas sprint depan. Latihan: tentukan keputusan Go/No-Go untuk 3 paket temuan hipotetis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen insiden teknis DevOps atau rollback server.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan skala keparahan Bab 5 dengan keputusan bisnis eksekutif di Bab 17 (Nielsen, 1994).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan rilis besar hanya karena satu masalah kosmetik severity 1 atau justru memaksakan rilis penuh meski tombol bayar buntu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pelaporan, Visualisasi Metrik, dan Komunikasi Pemangku Kepentingan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menyajikan temuan usability testing dan angka statistik dalam format yang jujur, ringkas, mudah dipindai, dan langsung mendorong keputusan perbaikan.</p>
  <details>
  <summary><h3>A. Struktur Laporan Eksekutif Ringkas Satu Halaman</h3></summary>
  <p><strong>Catatan:</strong> Mengganti dokumen panjang yang tidak dibaca dengan ringkasan padat berisi temuan paling berdampak dan rekomendasi tindakan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun executive summary 1 halaman yang dapat dipahami pemangku kepentingan dalam waktu kurang dari 3 menit.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan piramida terbalik (kesimpulan dan tindakan dulu, baru metode dan rincian); komponen wajib 1 halaman (tujuan &amp; konteks, metode &amp; sampel, 3 angka kunci, 3–5 temuan utama beserta keparahan, langkah berikutnya + penanggung jawab) (Krug, 2014; Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Piramida terbalik</em> = gaya pelaporan yang menempatkan keputusan dan temuan terpenting di bagian paling atas sebelum merinci prosedur teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Templat 5 blok: (1) Judul berbentuk kesimpulan ('Alur Checkout Baru Menghemat 24 Detik'); (2) Konteks 2 baris (siapa diuji, kapan, berapa orang); (3) Ringkasan metrik + interval kepercayaan; (4) Tabel 3–5 temuan prioritas; (5) Rencana tindak lanjut &amp; pemilik tugas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih membuka laporan dengan judul datar 'Laporan Uji Kegunaan Q4', gunakan 'Rekomendasi Perbaikan Halaman Pembayaran: 2 Masalah Kritis Ditemukan Sebelum Rilis'. Latihan: ubah 1 paragraf laporan panjang menjadi 3 butir inti yang siap dibaca direktur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain grafis artistik majalah atau branding presentasi (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hasil sintesis Bab 11 dan angka statistik Bab 6–9 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 15 halaman penjelasan metode sebelum menyebutkan satu pun temuan penting yang harus diperbaiki.</p>
  </details>
  <details>
  <summary><h3>B. Visualisasi Metrik Usability yang Jujur dan Jelas</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan grafik tingkat keberhasilan, waktu, dan SUS lengkap dengan error bar agar ketidakpastian sampel tidak disembunyikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis grafik paling tepat untuk TSR, Time on Task, SUS, dan perbandingan A/B tanpa menyesatkan pembaca.</p>
  <h4>Poin bahasan</h4>
  <p>Grafik batang horizontal dengan rentang 95% (error bar) untuk TSR dan waktu; sumbu Y dimulai dari nol pada grafik batang; penanda garis norma (SUS 68, SEQ 5,5) sebagai konteks visual; penandaan warna yang mudah dibaca semua pengguna (Sauro &amp; Lewis, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Error bar</em> = garis rentang di sekitar titik atau batang grafik yang menunjukkan ketidakpastian statistik (seperti interval kepercayaan 95%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain grafik: (1) selalu mulai sumbu grafik batang dari 0 agar perbandingan proporsional; (2) tambahkan label angka langsung di ujung batang; (3) sertakan ukuran sampel (n) pada subjudul grafik; (4) tampilkan garis pembanding norma industri bila relevan (Sauro &amp; Lewis, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memotong sumbu Y grafik SUS dari 60 ke 80 membuat kenaikan 4 poin (dari 66 ke 70) tampak seolah-olah melonjak tiga kali lipat; memulai dari 0 menjaga kejujuran visual. Latihan: pilih jenis grafik terbaik untuk menampilkan TSR, geometric mean waktu, dan skor SEQ 5 tugas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pustaka visualisasi kode D3 atau Chart.js.</p>
  <h4>Keterkaitan</h4>
  <p>Menvisualisasikan perhitungan Adjusted-Wald dan Log-Transform CI dari Bab 7 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan angka rata-rata saja tanpa ukuran sampel (n) atau tanda rentang ketidakpastian.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Klip Video Sorotan (Highlight Reel) 2–3 Menit</h3></summary>
  <p><strong>Catatan:</strong> Menghadirkan suara asli pengguna ke ruang rapat untuk mengubah perdebatan opini menjadi empati bersama yang cepat disepakati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memotong dan merangkai klip video sorotan singkat 2–3 menit yang langsung memperlihatkan 3 hambatan utama.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa video 20 detik jauh lebih kuat daripada kutipan teks panjang; memilih 2–3 contoh paling jelas per masalah utama; menambahkan teks penjelasan singkat (subtitle) untuk kejelasan saat diputar tanpa suara; menjaga anonimitas partisipan (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Highlight reel</em> = kompilasi potongan video singkat yang menampilkan momen kritis pengguna saat berhasil maupun mengalami hambatan nyata pada tugas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuatan cepat: (1) ambil timestamp dari note-taking grid Bab 4; (2) potong masing-masing klip 15–30 detik tepat di momen kebingungan; (3) beri kartu judul masalah singkat di awal klip; (4) pastikan total durasi tetap di bawah 3 menit agar perhatian penonton tidak menurun (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat rapat perencanaan sprint memanas soal perlu tidaknya mengubah label tombol, memutar klip 25 detik dari dua pengguna berbeda yang berulang kali salah menekan tombol tersebut langsung menghentikan debat. Latihan: pilih 3 penanda waktu dari sebuah simulasi catatan untuk dijadikan video sorotan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak penyuntingan video sinematografi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup penggunaan rekaman sesi yang dimulai dari persetujuan privasi Bab 1 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memutar rekaman mentah satu sesi penuh berdurasi 45 menit di depan tim manajemen yang sibuk.</p>
  </details>
  <details>
  <summary><h3>D. Menjelaskan Keterbatasan Studi Secara Transparan</h3></summary>
  <p><strong>Catatan:</strong> Membangun kredibilitas tim riset dengan menyatakan batas sampel, purwarupa, dan asumsi evaluasi secara terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis paragraf 'Keterbatasan &amp; Catatan' yang jujur tanpa merusak kepercayaan tim terhadap temuan valid.</p>
  <h4>Poin bahasan</h4>
  <p>Hal-hal yang wajib diungkap (ukuran sampel kecil pada uji formatif, data dummy atau keterbatasan alat prototipe, segmen yang belum terwakili, pengaruh moderator atau lingkungan); membedakan temuan berkeyakinan tinggi dari sinyal awal yang perlu diuji ulang (Sauro &amp; Lewis, 2016; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Transparansi metodologis</em> = keterbukaan penulis laporan mengenai batas keabsahan temuan agar pemangku kepentingan tidak menarik kesimpulan melampaui bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola 3 poin ringkas: (1) sampel: 'uji dilakukan pada 6 pengguna Android baru di Jabodetabek'; (2) cakupan: 'data harga simulasi dipakai pada tahap purwarupa'; (3) implikasi: 'kuat untuk mengidentifikasi hambatan alur, namun angka keberhasilan belum mewakili estimasi populasi nasional'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menuliskan keterbatasan secara jernih justru membuat eksekutif lebih percaya ketika tim merekomendasikan uji lanjutan atau A/B test sebelum mengambil keputusan besar. Latihan: tulis catatan keterbatasan 2 kalimat untuk studi formatif 5 orang pada prototipe Figma.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan bab metodologi tesis akademik panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan ketelitian pelaporan statistik di Bab 7 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan fakta bahwa sebagian besar peserta berasal dari rekan kantor demi membuat laporan tampak bagus.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Dashboard Pemantauan UX Metrics Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan metrik utama lintas kuartal agar kemajuan kualitas kegunaan produk terlihat dari waktu ke waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang struktur dashboard UX sederhana yang memadukan skor performa rilis, SUS/UMUX-Lite, CSAT, dan metrik produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan laporan proyek satu kali vs dashboard pemantauan berjalan; pemilihan 4–6 indikator stabil agar tren mudah dibandingkan antar-kuartal; menyandingkan anotasi rilis besar (redesign, promo, perubahan harga) di sepanjang garis waktu tren (Sauro &amp; Lewis, 2016; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>UX metrics dashboard</em> = tampilan ringkas berkala yang melacak perubahan kesehatan kegunaan produk dari satu kuartal ke kuartal berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip penyusunan: (1) tampilkan tren kuartalan SUS/UMUX-Lite dan CSAT; (2) lampirkan hasil benchmark TSR terbaru; (3) beri label tanggal pada setiap peluncuran fitur besar; (4) jadwalkan tinjauan 15 menit setiap akhir bulan bersama pemimpin produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Anomali penurunan CSAT di minggu ketiga bulan Oktober menjadi langsung jelas ketika dashboard memperlihatkan catatan rilis pembaruan layar login yang ternyata sempat memutus sesi login otomatis pengguna. Latihan: rancang tata letak 4 kartu utama untuk dashboard UX produk pilihan Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi teknis alat business intelligence enterprise.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar tata kelola dan kematangan UX organisasi pada Bab 18 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 30 metrik berbeda ke satu layar hingga tim tidak tahu mana indikator yang perlu diperhatikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Tata Kelola Evaluasi, Kematangan UX, dan Jembatan ke Design System</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum bagaimana membangun budaya evaluasi berkelanjutan, meningkatkan kematangan UX organisasi, serta mengalirkan temuan usability kembali ke pembaruan komponen design system.</p>
  <details>
  <summary><h3>A. Peta Jalan Kematangan Evaluasi Usability Organisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali posisi tim saat ini — dari tidak pernah menguji hingga memiliki sistem eksperimen dan riset rutin yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tingkat kematangan evaluasi timnya dan merencanakan satu langkah realistis menuju tingkat berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Lima tahap sederhana (ad-hoc/tanpa uji, sesekali menjelang rilis besar, rutin per sprint, terintegrasi dengan metrik &amp; eksperimen A/B, budaya organisasi berbasis bukti); mengapa kemajuan bertahap lebih bertahan lama daripada loncatan mendadak (Krug, 2014; Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Kematangan evaluasi</em> = tingkat konsistensi, dukungan pimpinan, dan keterpaduan pengujian pengguna ke dalam proses pengambilan keputusan produk sehari-hari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah naik kelas 1 tahap: (1) audit seberapa sering tim menguji dalam 6 bulan terakhir; (2) pilih 1 hambatan terbesar (rekrutmen, waktu, atau alat); (3) terapkan satu kebiasaan kecil konsisten selama 1 kuartal sebelum menambah proses baru (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim yang sebelumnya belum pernah menguji langsung menargetkan 1 putaran guerrilla atau daring 5 partisipan setiap akhir bulan sebelum memikirkan dashboard eksperimen A/B otomatis. Latihan: identifikasi tingkat kematangan tim Anda saat ini dan tulis 2 target realistis untuk 3 bulan ke depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi konsultan manajemen korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan semua praktik dari Bab 1 hingga Bab 17 menjadi peta jalan jangka panjang (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyalin struktur tim riset raksasa teknologi ke startup beranggotakan 10 orang.</p>
  </details>
  <details>
  <summary><h3>B. Menjaga Kualitas Panel Partisipan dan Mencegah Peserta Profesional</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan partisipan yang terlalu sering mengikuti tes sehingga respons mereka tidak lagi mewakili pengguna awam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan kebijakan jeda partisipasi (cooling-off period) dan rotasi sumber rekrutmen.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya 'professional tester' yang hafal cara kerja uji kegunaan; aturan masa jeda 3–6 bulan sebelum partisipan sama boleh diundang lagi; memelihara basis data relawan pengguna yang rapi dan menghormati izin berhenti dihubungi (Krug, 2014; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cooling-off period</em> = jeda waktu minimum bagi seorang partisipan sebelum dapat diikutsertakan kembali dalam studi evaluasi yang serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tata kelola panel ringan: (1) simpan tanggal sesi terakhir, produk yang diuji, dan segmen; (2) terapkan filter jeda minimal 90 hari; (3) sediakan tautan/opsi mudah bagi relawan yang ingin keluar dari daftar undangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika tim secara tidak sengaja mengundang kembali dua peserta yang pernah menguji purwarupa lama bulan lalu, skor keberhasilan tampak terlalu tinggi akibat efek ingatan bukan kemudahan desain baru. Latihan: buat aturan rotasi sederhana untuk panel pengguna internal berjumlah 50 orang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akuisisi panel riset komersial skala ratusan ribu orang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga validitas sampel rekrutmen yang dimulai dari Bab 2 (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus-menerus mengandalkan 5 orang pelanggan ramah yang sama setiap kali ada fitur baru.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Temuan Evaluasi ke dalam Komponen Design System</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil usability testing dengan pembaruan pustaka komponen bersama agar satu perbaikan langsung memperbaiki puluhan layar sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah temuan berulang lintas fitur menjadi usulan pembaruan pola komponen menuju cakupan Buku 16.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa memperbaiki komponen inti (form input, modal konfirmasi, filter, toast error) jauh lebih efisien daripada menambal satu halaman demi satu halaman; cara mencatat bukti uji kegunaan di dokumentasi komponen; jembatan langsung ke Storybook dan design token pada Buku 16 (Krug, 2014; ISO 9241-11, 2018).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Umpan balik ke sistem desain</em> = mekanisme menyalurkan temuan usability terverifikasi menjadi pembaruan standar komponen yang dipakai ulang seluruh tim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur jembatan 4 langkah: (1) tandai masalah di repositori yang muncul pada lebih dari satu fitur; (2) cek apakah pola berasal dari komponen bersama; (3) usulkan pembaruan ke pemilik design system lengkap dengan bukti video/metrik; (4) dokumentasikan kapan dan bagaimana komponen itu sebaiknya dipakai (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 3 fitur berbeda gagal pada kolom tanggal karena pemilih kalender membingungkan, memperbaiki satu komponen DatePicker di design system langsung menyelesaikan masalah di seluruh produk. Latihan: sebutkan 2 komponen UI yang sering menimbulkan error serupa di aplikasi Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur teknis token warna, spacing, atau Storybook (cakupan penuh Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan langsung dari Buku 15 (Usability Testing) ke Buku 16 (Design System dan Komponen) (ISO 9241-11, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambal tombol error di satu halaman saja sementara 14 halaman lain terus memakai komponen lama yang bermasalah.</p>
  </details>
  <details>
  <summary><h3>D. Standar Kualitas Dokumentasi dan Audit Mandiri Evaluasi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa akhir sebelum laporan evaluasi atau hasil eksperimen dibagikan ke seluruh perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit mandiri 10 menit terhadap rencana uji, data mentah, statistik, dan rekomendasi agar bebas bias.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist verifikasi: apakah pertanyaan awal terjawab, apakah ukuran sampel dan interval kepercayaan dicantumkan, apakah keterbatasan ditulis jujur, apakah tidak ada SRM atau peeking pada A/B test, dan apakah setiap rekomendasi menaut ke bukti nyata (Sauro &amp; Lewis, 2016; Kohavi et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Peer review riset</em> = peninjauan singkat rencana uji atau laporan oleh satu rekan sebelum dilaksanakan atau dipublikasikan untuk menangkap celah bias sejak dini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek akhir 5 butir: (1) semua angka di teks cocok dengan tabel/grafik; (2) tiap klaim besar disertai n dan rentang ketidakpastian; (3) klip/bukti rekaman berfungsi dan sudah dianonimkan; (4) temuan memiliki prioritas jelas (0–4); (5) pemilik tindak lanjut tertulis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tinjauan 10 menit oleh seorang rekan berhasil menemukan bahwa rata-rata waktu tugas masih menyertakan satu peserta yang gagal sehingga kesimpulan efisiensi sempat meleset 14 detik. Latihan: gunakan checklist 5 butir untuk menilai ulang laporan evaluasi terakhir tim Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit eksternal sertifikasi ISO formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga standar mutu seluruh alur evaluasi dari Bab 1 hingga Bab 17 (Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim hasil evaluasi ke direktur tanpa pernah memeriksa kembali konsistensi perhitungan angka.</p>
  </details>
  <details>
  <summary><h3>E. Membangun Budaya Belajar Tanpa Menyalahkan (Blameless UX Culture)</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan lingkungan aman di mana tim berani memamerkan desain yang gagal saat uji karena kegagalan awal adalah cara tercepat menghasilkan produk hebat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfasilitasi diskusi pasca-uji yang fokus pada perbaikan produk alih-alih menyalahkan desainer atau pengembang.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip bahwa menemukan masalah di ruang uji adalah kemenangan, bukan kegagalan tim; merayakan perubahan positif yang tervalidasi dari bukti; menjaga bahasa komunikasi konstruktif selama presentasi klip video; peran pemimpin produk sebagai teladan keterbukaan (Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Blameless culture</em> = norma kerja yang memperlakukan temuan hambatan pengguna sebagai informasi berharga untuk memperbaiki sistem, bukan kesalahan pribadi pembuat fitur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga kebiasaan tim sehat: (1) ucapkan 'untung kita menemukannya sekarang sebelum rilis' setiap kali masalah besar muncul; (2) pisahkan kritik terhadap antarmuka dari orang yang membuatnya; (3) bagikan cerita 'sebelum vs sesudah' yang sukses agar manfaat uji kegunaan terus terlihat nyata (Krug, 2014).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Desainer yang tidak takut dikritik saat purwarupa awal justru jauh lebih cepat menghadirkan versi kedua yang melampaui ekspektasi pengguna dibanding desainer yang menyembunyikan layar hingga tanggal peluncuran. Latihan: tulis 2 kalimat pembuka rapat debrief agar suasana tetap konstruktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas terapi psikologi organisasi atau restrukturisasi SDM.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek manusiawi dari seluruh praktik evaluasi teknis buku ini (Krug, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai potongan video kegunaan pengguna untuk mempermalukan tim tertentu di depan pimpinan.</p>
  </details>
  <details>
  <summary><h3>F. Penutup: Peta Ringkas Alur Kerja End-to-End dan Daftar Periksa</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh perjalanan buku ini dari perumusan masalah hingga pengukuran ulang dalam satu panduan saku siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi satu siklus lengkap evaluasi kegunaan dari awal hingga akhir tanpa melewatkan tahapan kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Alur 7 tahap terpadu: 1) Tetapkan pertanyaan &amp; hipotesis (Bab 1–2); 2) Susun tugas, purwarupa, &amp; pilot (Bab 3); 3) Jalankan inspeksi cepat/heuristik (Bab 5) lalu sesi uji pengguna (Bab 4/10/12); 4) Hitung metrik performa &amp; persepsi plus CI (Bab 6–9); 5) Sintesis &amp; prioritaskan (Bab 11); 6) Validasi skala besar via benchmark/A/B test bila trafik memadai (Bab 13–15); 7) Laporkan, perbaiki, retest, dan alirkan ke design system (Bab 16–18) (ISO 9241-11, 2018; Sauro &amp; Lewis, 2016; Krug, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Siklus evaluasi utuh</em> = rangkaian tertutup dari perumusan hipotesis, pengumpulan bukti, tindakan perbaikan, hingga verifikasi ulang dampak nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist eksekusi ringkas: (1) pastikan persetujuan privasi beres; (2) jalankan pilot minimal sekali; (3) laporkan metrik dengan rentang kepercayaan; (4) prioritaskan Quick Wins berdasarkan matriks Impact-Effort; (5) verifikasi perbaikan lewat retest atau A/B test bebas SRM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seorang PM baru yang membuka panduan ini sebelum meluncurkan fitur besar dapat langsung memilih jalur sesuai waktu tersedia: jalur kilat (heuristik + 5 guerrilla test dalam 3 hari) atau jalur menyeluruh (sumatif 20+ pengguna + A/B test 14 hari). Latihan: buat peta satu lembar alur evaluasi yang akan menjadi standar kerja tim Anda mulai kuartal depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembahasan detail teknis dari bab-bab sebelumnya maupun materi Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 15 dan menjadi jembatan resmi menuju Blueprint Buku 16 (Desain Sistem: Design System dan Komponen) (ISO 9241-11, 2018; Sauro &amp; Lewis, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap evaluasi kegunaan selesai hanya karena satu putaran laporan telah dikirim tanpa menutup siklus perbaikan.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<p><strong>Catatan:</strong> Seluruh sitasi inline di dalam teks merujuk langsung pada standar internasional, artikel ilmiah, dan buku teks primer berikut.</p>
<ul>
<li>Bangor, A., Kortum, P. T., &amp; Miller, J. T. (2008). <em>An Empirical Evaluation of the System Usability Scale</em>. International Journal of Human-Computer Interaction, 24(6), 574–594. DOI: 10.1080/10447310802205776.</li>
<li>Brooke, J. (1996). <em>SUS—A Quick and Dirty Usability Scale</em>. Dalam P. W. Jordan, B. Thomas, I. L. McClelland, &amp; B. A. Weerdmeester (Ed.), <em>Usability Evaluation in Industry</em> (hlm. 189–194). Taylor &amp; Francis.</li>
<li>ISO 9241-11 (2018). <em>Ergonomics of human-system interaction — Part 11: Usability: Definitions and concepts</em>. International Organization for Standardization.</li>
<li>Kohavi, R., Tang, D., &amp; Xu, Y. (2020). <em>Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing</em>. Cambridge University Press. ISBN 978-1-108-72426-5. DOI: 10.1017/9781108653985.</li>
<li>Krug, S. (2014). <em>Don't Make Me Think, Revisited: A Common Sense Approach to Web Usability</em> (Edisi ke-3). New Riders. ISBN 978-0-321-96551-6.</li>
<li>Nielsen, J. (1994). <em>Enhancing the Explanatory Power of Usability Heuristics</em>. Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '94), hlm. 152–158. DOI: 10.1145/259963.260333.</li>
<li>Nielsen, J. (2000). <em>Why You Only Need to Test with 5 Users</em>. Nielsen Norman Group (https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/).</li>
<li>Sauro, J., &amp; Lewis, J. R. (2016). <em>Quantifying the User Experience: Practical Statistics for User Research</em> (Edisi ke-2). Morgan Kaufmann. ISBN 978-0-12-802308-2.</li>
<li>Sharfina, Z., &amp; Santoso, H. B. (2016). <em>An Indonesian Adaptation of the System Usability Scale (SUS)</em>. International Conference on Advanced Computer Science and Information Systems (ICACSIS 2016), hlm. 145–148.</li>
<li>Wharton, C., Rieman, J., Lewis, C., &amp; Polson, P. (1994). <em>The Cognitive Walkthrough Method: A Practitioner's Guide</em>. Dalam J. Nielsen &amp; R. L. Mack (Ed.), <em>Usability Inspection Methods</em> (hlm. 105–140). John Wiley &amp; Sons.</li>
</ul>
</details>

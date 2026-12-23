<h1>Aksesibilitas: WCAG dan Screen Reader</h1>

<p><strong>Identitas:</strong></p>
<ul>
<li><strong>Nomor &amp; Kode Buku:</strong> Buku 14 — Seri Interaksi Manusia-Komputer dan Desain UX</li>
<li><strong>Bidang:</strong> 08. Ilmu Komputer</li>
<li><strong>Rumpun:</strong> 03. Grafika, Antarmuka, dan Multimedia</li>
<li><strong>Cabang:</strong> Interaksi Manusia-Komputer dan Desain UX</li>
<li><strong>Judul:</strong> Aksesibilitas: WCAG dan Screen Reader</li>
<li><strong>Jenis Buku:</strong> Panduan Teknis &amp; Praktis (Standalone)</li>
</ul>

<p><strong>Tujuan Buku:</strong> Buku ini membekali desainer antarmuka, pengembang web dan aplikasi seluler, penguji kualitas, serta pengelola layanan publik dengan landasan teknis dan alur kerja praktis untuk merancang, mengimplementasikan, mengaudit, dan memelihara produk digital yang patuh pada standar WCAG 2.1 dan WCAG 2.2 (Level A, AA, dan AAA) serta benar-benar nyaman digunakan bersama pembaca layar desktop maupun seluler.</p>

<p><strong>Batas Cakupan:</strong> Membahas aksesibilitas digital secara mendalam: prinsip POUR dan kriteria sukses WCAG 2.1/2.2 (Level A, AA, AAA), HTML semantik, navigasi keyboard dan manajemen fokus, WAI-ARIA 1.2 dan pola ARIA Authoring Practices Guide (APG), teks alternatif (<em>alt text</em>) dan aksesibilitas multimedia, formulir/tabel/widget interaktif, arsitektur dan ekosistem pembaca layar desktop maupun seluler (NVDA, JAWS, VoiceOver, TalkBack, Narrator), aksesibilitas SPA, dokumen PDF, layanan pemerintah elektronik (e-government), CAPTCHA dan autentikasi aksesibel, pengujian otomatis dan manual, serta regulasi Indonesia dan internasional (UU No. 8 Tahun 2016, UU No. 27 Tahun 2022, ISO/IEC 40500, EN 301 549, dan EAA 2025). <strong>TIDAK</strong> membahas riset UX umum, wawancara pengguna, persona, atau peta perjalanan pelanggan (dibahas di Buku 12), teori warna HSL/OKLCH maupun tata letak visual umum (dibahas di Buku 13), serta metodologi evaluasi kegunaan kuantitatif seperti SUS, NPS, atau A/B testing (dibahas di Buku 15).</p>

<p><strong>Target Pembaca:</strong> Pengembang front-end dan aplikasi seluler, desainer UI/UX, insinyur pengujian kualitas (QA), penulis konten digital, manajer produk, serta tim pengelola portal layanan publik dan pendidikan yang ingin memastikan produk digital inklusif, tahan uji, dan siap memenuhi standar kepatuhan nasional maupun global.</p>

<h2>Daftar Bab Buku 14</h2>
<p><strong>Catatan:</strong> Blueprint ini tersusun dalam 18 bab dan 93 subbab yang dikelompokkan dari fondasi konsep hingga tata kelola kepatuhan berkelanjutan. Setiap bab dan subbab dilengkapi rincian 8 butir <em>Brief</em> terstruktur sebagai cetak biru penulisan naskah penuh.</p>

<details>
<summary><h2>Bab 1: Paradigma Aksesibilitas Digital, Disabilitas, dan Desain Inklusif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi konseptual aksesibilitas digital, ragam hambatan pengguna, serta posisinya terhadap riset UX (Buku 12), desain visual (Buku 13), dan pengujian kegunaan umum (Buku 15).</p>

  <details>
  <summary><h3>A. Model Medis vs Model Sosial Disabilitas dalam Produk Digital</h3></summary>
  <p><strong>Catatan:</strong> Memahami pergeseran cara pandang dari keterbatasan individu menuju penghapusan hambatan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan model medis dan model sosial disabilitas serta mengidentifikasi hambatan lingkungan pada antarmuka digital.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi aksesibilitas digital (<code>a11y</code>); model sosial versus model medis; konsep disabilitas permanen, temporer, dan situasional (Horton &amp; Quesenbery, 2014; UU No. 8 Tahun 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>a11y</code> = numeronim aksesibilitas (11 huruf di antara <code>a</code> dan <code>y</code>); <em>hambatan lingkungan</em> = desain antarmuka yang tidak dapat dioperasikan oleh teknologi bantu atau kondisi sensorik tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi hambatan: (1) petakan satu alur tugas inti (misal login atau pembayaran); (2) uji apakah pengguna dengan gangguan penglihatan, pendengaran, motorik, atau kognitif dapat menyelesaikannya; (3) catat komponen penyebab hambatan, bukan kondisi penggunanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengguna dengan lengan patah (temporer), orang tua menggendong bayi (situasional), dan pengguna tanpa lengan (permanen) sama-sama diuntungkan oleh aplikasi yang mendukung kontrol satu tangan dan perintah suara. Latihan: sebutkan contoh hambatan temporer dan situasional untuk kasus gangguan pendengaran pada aplikasi konferensi video.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagnosis medis, rehabilitasi klinis, atau terapi kesehatan individu.</p>
  <h4>Keterkaitan</h4>
  <p>Menetapkan sudut pandang inklusif bagi seluruh Bab 2–18 dan melanjutkan batasan dari Buku 12 (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aksesibilitas hanya ditujukan untuk sekelompok kecil pengguna tunanetra semata.</p>
  </details>

  <details>
  <summary><h3>B. Ragam Disabilitas Sensorik, Motorik, Kognitif, dan Multi-Disabilitas</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kebutuhan interaksi konkret pada keempat spektrum utama disabilitas beserta implikasi teknisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan empat kategori disabilitas utama dengan kebutuhan adaptasi antarmuka dan teknologi bantu terkait.</p>
  <h4>Poin bahasan</h4>
  <p>Penglihatan (buta total, <em>low vision</em>, buta warna); pendengaran (tuli, kurang dengar); motorik (tremor, gerak terbatas, tanpa mouse); kognitif (disleksia, ADHD, memori kerja terbatas); prevalensi multi-disabilitas (16,7% responden pada WebAIM, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Teknologi bantu</em> (<em>assistive technology</em> / <code>AT</code>) = perangkat keras atau lunak seperti pembaca layar, <em>screen magnifier</em>, <em>switch control</em>, dan tampilan Braille segar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan kebutuhan: (1) buat matriks 4 baris (Sensorik-Visual, Sensorik-Audio, Motorik, Kognitif); (2) catat 1 teknologi bantu utama per baris; (3) tuliskan 1 persyaratan desain wajib (misal teks alternatif, takarir/caption, fokus keyboard, bahasa lugas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurut survei WebAIM #10 (<code>n = 1.539</code>), sebanyak <code>76,6%</code> responden melaporkan kebutaan, <code>19,9%</code> <em>low vision</em>, <code>16,7%</code> multi-disabilitas, dan <code>5,3%</code> tuli-buta sekaligus (WebAIM, 2024). Latihan: tentukan tiga persyaratan antarmuka bagi pengguna dengan kombinasi <em>low vision</em> dan tremor tangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup riset persona mendalam atau metode wawancara kualitatif (cakupan Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan teknis langsung bagi WCAG 2.2 (Bab 2) dan penggunaan pembaca layar (Bab 11–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang solusi khusus tunanetra saja lalu mengabaikan kebutuhan takarir bagi pengguna tuli atau jeda waktu bagi disabilitas kognitif.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip Desain Universal dan Progressive Enhancement</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan aksesibilitas sebagai bagian arsitektur sejak hari pertama, bukan tambalan setelah peluncuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pendekatan <em>progressive enhancement</em> sehingga fungsi inti tetap bekerja di lingkungan terbatas.</p>
  <h4>Poin bahasan</h4>
  <p>Tujuh prinsip <em>Universal Design</em>; konsep <em>progressive enhancement</em> (HTML semantik inti → CSS tata letak → JavaScript interaktif); alasan membangun aksesibilitas di awal jauh lebih hemat daripada perbaikan akhir (Horton &amp; Quesenbery, 2014; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Graceful degradation</em> = bangun fitur canggih lalu tambal untuk kondisi terbatas; <em>progressive enhancement</em> = pastikan fondasi semantik berjalan dulu, lalu tambahkan lapisan visual dan interaksi kaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur arsitektur tiga lapis: (1) pastikan konten dan formulir utama dapat dikirim melalui HTML murni; (2) tambahkan CSS responsif yang mendukung zoom 200–400%; (3) lapisi JavaScript dengan manajemen fokus dan atribut status dinamis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Formulir pendaftaran kursus dengan tombol <code>&lt;button type=&quot;submit&quot;&gt;</code> native tetap bekerja dengan keyboard dan pembaca layar meski animasi validasi JavaScript gagal dimuat. Latihan: uraikan tiga lapis <em>progressive enhancement</em> untuk komponen pencarian artikel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konfigurasi server SSR/SSG atau manajemen bundler frontend.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip inklusi Bab 1 ke praktik HTML semantik di Bab 3 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun seluruh aplikasi dari elemen <code>&lt;div&gt;</code> tanpa semantik dengan rencana menambahkan ARIA menjelang tanggal rilis.</p>
  </details>

  <details>
  <summary><h3>D. Batas Cakupan Aksesibilitas terhadap UX, Visual Design, dan Usability</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas posisi buku ini di antara buku tetangga pada rumpun Interaksi Manusia-Komputer dan Desain UX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan temuan aksesibilitas teknis dari preferensi estetika visual maupun metrik kegunaan umum.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan mandat: Buku 12 (riset UX &amp; persona), Buku 13 (tata letak grid, tipografi, teori warna HSL/OKLCH), Buku 14 (kepatuhan WCAG, ARIA, pembaca layar, keyboard, inklusivitas), Buku 15 (<em>task success</em>, SUS, NPS, A/B testing).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Compliance</em> = kepatuhan teknis terhadap kriteria sukses WCAG; <em>usability</em> = efisiensi, efektivitas, dan kepuasan pemakaian oleh pengguna nyata; situs yang patuh otomatis belum tentu nyaman dipakai (WebAIM, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan klasifikasi temuan: (1) jika fitur tidak bisa dicapai dengan keyboard/pembaca layar → isu aksesibilitas (Buku 14); (2) jika spasi kartu tidak seimbang secara optis → isu visual (Buku 13); (3) jika waktu tugas terlalu lambat meski semua tombol berlabel benar → isu usability (Buku 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada survei WebAIM #10, <code>85,9%</code> responden menyatakan perbaikan situs web jauh lebih berdampak terhadap aksesibilitas dibanding peningkatan alat pembaca layar semata (WebAIM, 2024). Latihan: klasifikasikan 4 masalah berikut ke ranah Buku 12, 13, 14, atau 15: font 11 px pucat, modal jebakan keyboard, warna tombol kurang selaras merek, dan skor SUS rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus skala tipografi, teori grid, maupun formula NPS/SUS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keterpisahan buku di rumpun IMK dan Desain UX agar bebas tumpang tindih (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap skor 100 di alat audit otomatis sudah membuktikan sebuah aplikasi nyaman digunakan penyandang disabilitas.</p>
  </details>

  <details>
  <summary><h3>E. Dampak Bisnis, Kepatuhan Hukum, dan Manfaat Bagi Semua Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Menyusun argumen rasional dan etis untuk memprioritaskan anggaran aksesibilitas dalam tim produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat aksesibilitas dari sisi jangkauan pasar, efisiensi SEO, mitigasi risiko hukum, dan pemeliharaan kode.</p>
  <h4>Poin bahasan</h4>
  <p>Efek <em>curb-cut</em> (fitur disabilitas yang bermanfaat massal seperti takarir di tempat umum); keterkaitan HTML semantik dengan indeks mesin pencari; ikhtisar kewajiban layanan publik di Indonesia (UU No. 8 Tahun 2016) dan Uni Eropa (EAA 2025) (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Curb-cut effect</em> = fenomena ketika adaptasi bagi penyandang disabilitas meningkatkan kenyamanan seluruh populasi pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan kasus bisnis: (1) hitung potensi pengguna terdampak (termasuk lansia dan pengguna layar kecil); (2) identifikasi risiko hukum sektor publik/ekspor global; (3) estimasi penghematan biaya perbaikan dini dibanding audit pasca-rilis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Struktur heading <code>&lt;h1&gt;–&lt;h6&gt;</code> yang rapi membantu pembaca layar melompat antar-bagian sekaligus memperkuat pemahaman konteks halaman oleh mesin pencari. Latihan: sebutkan 3 contoh <em>curb-cut effect</em> pada aplikasi seluler yang Anda gunakan sehari-hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan pasal hukum mendalam Indonesia dan Uni Eropa disajikan secara khusus pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar masuk ke struktur teknis WCAG 2.1 dan 2.2 pada Bab 2 (UU No. 8 Tahun 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan aksesibilitas semata sebagai kegiatan amal tanpa mengaitkannya dengan kualitas teknis dan hak warga negara.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Standar WCAG 2.1 dan 2.2: Prinsip POUR dan Tingkat Kepatuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur standar resmi W3C Web Content Accessibility Guidelines (WCAG) 2.1 dan 2.2 beserta hierarki tingkat kepatuhan A, AA, dan AAA.</p>

  <details>
  <summary><h3>A. Empat Prinsip POUR dan Struktur Hierarki Pedoman WCAG</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana seluruh kriteria sukses WCAG dikelompokkan ke dalam empat prinsip dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan masalah aksesibilitas ke prinsip <em>Perceivable, Operable, Understandable</em>, atau <em>Robust</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki 4 lapis WCAG: Prinsip → Pedoman (<em>Guidelines</em>) → Kriteria Sukses (<em>Success Criteria</em>) → Teknik (<em>Sufficient/Advisory/Failures</em>); arti keempat prinsip POUR (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>POUR</code> = <em>Perceivable</em> (dapat dipersepsi), <em>Operable</em> (dapat dioperasikan), <em>Understandable</em> (dapat dipahami), dan <em>Robust</em> (tangguh bagi teknologi bantu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur klasifikasi: (1) tanyakan apakah informasi bisa ditangkap indra (→ P); (2) apakah kontrol bisa digerakkan tanpa mouse dan tidak memicu kejang (→ O); (3) apakah bahasa dan alur error konsisten/jelas (→ U); (4) apakah kode valid dan terbaca oleh AT (→ R).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambar infografis tanpa <code>alt</code> melanggar <em>Perceivable</em>; menu dropdown yang tidak bisa dibuka dengan Enter melanggar <em>Operable</em>; pesan error tanpa penjelasan melanggar <em>Understandable</em>; tombol palsu <code>&lt;div&gt;</code> tanpa role melanggar <em>Robust</em>. Latihan: klasifikasikan 4 masalah aplikasi perbankan ke masing-masing huruf POUR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas panduan desain authoring tool (ATAG) atau browser (UAAG).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta indeks utama bagi Bab 3 sampai Bab 14 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal daftar kode angka kriteria tanpa memahami alasan prinsip POUR di baliknya.</p>
  </details>

  <details>
  <summary><h3>B. Tingkat Kepatuhan A, AA, dan AAA serta Konsekuensi Audit</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan ambang minimum, standar regulasi industri, dan dukungan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cakupan level A, AA, dan AAA serta memilih target kepatuhan realistis untuk jenis layanan tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Level A (hambatan paling kritis/minimum dasar), Level AA (standar hukum global seperti EN 301 549 dan target umum produk), Level AAA (perlindungan tertinggi namun tidak selalu dapat dipenuhi di seluruh jenis konten) (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan bersifat kumulatif: lulus <code>AA</code> berarti memenuhi 100% kriteria <code>A</code> ditambah 100% kriteria <code>AA</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penentuan target: (1) jadikan WCAG 2.2 Level <code>AA</code> sebagai baseline wajib untuk web publik, komersial, dan pemerintahan; (2) terapkan kriteria <code>AAA</code> terpilih bila relevan (misal kontras 7:1 untuk layanan lansia atau transkrip isyarat untuk edukasi kritis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah situs kementerian tidak boleh mengklaim 'Lulus AA' bila seluruh kontras warnanya 4,5:1 tetapi masih memiliki satu formulir inti yang tidak bisa diisi memakai keyboard (pelanggaran Level A 2.1.1). Latihan: tentukan apakah pernyataan 'situs kami lulus 95% kriteria AA' sah sebagai klaim kepatuhan resmi WCAG.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi hukum formal atau biaya jasa auditor eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penyusunan matriks audit di Bab 15 dan laporan VPAT di Bab 18 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim kepatuhan parsial berdasarkan rata-rata skor halaman padahal kegagalan satu kriteria kritis menggugurkan status level.</p>
  </details>

  <details>
  <summary><h3>C. Evolusi WCAG 2.0, 2.1, hingga 2.2 dan Kriteria Baru Penting</h3></summary>
  <p><strong>Catatan:</strong> Mengenali 9 kriteria sukses baru pada WCAG 2.2 dan 1 kriteria yang dihapus (4.1.1 Parsing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kompatibilitas mundur WCAG 2.2 serta manfaat teknis kriteria baru seperti <em>Focus Not Obscured</em> dan <em>Dragging Movements</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Status WCAG 2.2 sebagai W3C Recommendation (Oktober 2023) dan kompatibilitas ke bawah (memenuhi 2.2 otomatis memenuhi 2.1 dan 2.0); penghapusan SC 4.1.1 Parsing; ringkasan kriteria baru: 2.4.11 Focus Not Obscured (AA), 2.4.13 Focus Appearance (AAA), 2.5.7 Dragging Movements (AA), 2.5.8 Target Size Minimum (AA), 3.2.6 Consistent Help (A), 3.3.7 Redundant Entry (A), 3.3.8 Accessible Authentication (AA) (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SC 2.5.8</code> (AA) = target pointer minimum <code>24×24 CSS px</code> (atau punya jarak bebas memadai); <code>SC 3.3.8</code> (AA) = autentikasi tidak boleh memaksa tes fungsi kognitif (seperti menghafal kata sandi tanpa izin <em>paste</em>/pengelola sandi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur migrasi 2.1 → 2.2: (1) pastikan header <em>sticky</em> tidak menutupi elemen fokus (SC 2.4.11); (2) sediakan tombol klik alternatif untuk aksi geser/seret (SC 2.5.7); (3) aktifkan <em>autocomplete</em> dan <em>paste</em> pada kolom kata sandi (SC 3.3.8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Slider pengatur harga yang hanya bisa digeser menggunakan gerakan drag melanggar SC 2.5.7; menambahkan kolom ketik angka minimum-maksimum atau tombol +/- langsung memenuhi kriteria. Latihan: sebutkan dua kriteria baru WCAG 2.2 yang paling sering dilanggar oleh aplikasi e-commerce.</p>
  <h4>Batas Cakupan</h4>
  <p>Draf WCAG 3.0 masih dalam pengembangan awal sehingga tidak dijadikan tolok ukur kepatuhan produksi di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Kriteria autentikasi diuraikan lebih lanjut pada Bab 14 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus memakai referensi lama WCAG 2.0 tahun 2008 yang belum mencakup kebutuhan layar sentuh dan fokus tertutup.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria Kesesuaian Halaman Utuh, Proses, dan Non-Interference</h3></summary>
  <p><strong>Catatan:</strong> Memahami lima persyaratan kepatuhan (<em>Conformance Requirements</em>) agar klaim audit sah secara teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi lima syarat konformansi termasuk alur proses multi-langkah dan prinsip <em>non-interference</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Lima syarat resmi: (1) Level kepatuhan jelas, (2) Halaman utuh (<em>full pages</em>), (3) Proses lengkap (<em>complete processes</em>), (4) Hanya cara yang didukung aksesibilitas, (5) <em>Non-interference</em> (konten tidak menghambat akses halaman lain) (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Non-interference</em> = syarat bahwa elemen hiasan/iklan/skrip tidak boleh menjebak keyboard, memicu kilatan kejang, atau memulai audio otomatis lebih dari 3 detik tanpa kontrol henti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek proses lengkap: (1) identifikasi semua langkah dalam alur belanja (cari → keranjang → alamat → bayar → bukti); (2) audit setiap layar dan status error; (3) jika satu langkah terputus bagi pembaca layar, seluruh proses dinyatakan belum patuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika beranda dan halaman produk sempurna namun widget pembayaran pihak ketiga (<em>iframe</em>) menjebak fokus keyboard pengguna, maka proses checkout gagal memenuhi syarat <em>complete processes</em> dan <em>non-interference</em>. Latihan: periksa satu alur registrasi layanan dan identifikasi potensi komponen pihak ketiga yang rawan mengganggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi kontrak vendor atau klausul pengadaan barang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan penyusunan ruang lingkup audit di Bab 15 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengaudit halaman beranda lalu mengabaikan halaman pembayaran atau unduhan faktur.</p>
  </details>

  <details>
  <summary><h3>E. Pengecualian Kepatuhan dan Batas Klaim Aksesibilitas</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah tafsir mengenai elemen dekoratif, logotype, dan konten arsip lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pengecualian yang sah menurut WCAG dari alasan penghindaran tanggung jawab desain.</p>
  <h4>Poin bahasan</h4>
  <p>Pengecualian sah (gambar dekoratif murni tanpa makna, teks pada logo/merek dagang, komponen UI nonaktif/<em>disabled</em> dalam konteks kontras); kewajiban tetap menyediakan alternatif bila ada fungsi nyata; pernyataan aksesibilitas transparan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Statement of partial conformance</em> = pengungkapan resmi ketika halaman sebagian besar patuh tetapi masih terdapat konten pihak ketiga di luar kendali pengembang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pengecualian: (1) tanyakan apakah elemen menyampaikan informasi atau aksi; (2) jika ya, ia tidak termasuk dekoratif; (3) bila terdapat hambatan pihak ketiga yang belum selesai, catat secara terbuka pada halaman Pernyataan Aksesibilitas beserta kanal bantuan alternatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Logo perusahaan berteks tipis berwarna abu-abu terang dikecualikan dari rasio kontras 4,5:1, tetapi tombol 'Masuk' atau tautan kebijakan privasi di sebelahnya wajib memenuhi kontras penuh. Latihan: tentukan apakah gambar latar tekstur abstrak, grafik penjualan, dan ikon tombol cari termasuk pengecualian atau wajib aksesibel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian hukum nasional pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 sebelum masuk ke fondasi HTML semantik pada Bab 3 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tombol <em>disabled</em> selalu aman tanpa memeriksa apakah alasan tombol tidak aktif dijelaskan kepada pengguna.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: HTML Semantik, Struktur Dokumen, dan Landmarks</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa HTML native yang benar adalah fondasi terkuat bagi pembaca layar, jauh sebelum menambahkan atribut ARIA.</p>

  <details>
  <summary><h3>A. Pohon Aksesibilitas (Accessibility Tree) dan Peran API Platform</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana peramban menerjemahkan DOM HTML menjadi struktur yang dibaca oleh teknologi bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alur DOM → <em>Accessibility Tree</em> → API Aksesibilitas OS → Pembaca Layar serta menginspeksinya di DevTools.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>Accessibility Tree</em>; empat informasi utama setiap simpul (<em>Role, Name, State, Value</em>); cara peramban mengabaikan elemen <code>display: none</code> dan <code>aria-hidden=&quot;true&quot;</code> (W3C, 2023a; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Role</code> = jenis elemen (misal <code>button</code>, <code>heading</code>, <code>link</code>); <code>Name</code> = label terbaca (misal 'Simpan'); <code>State</code> = kondisi aktif (<code>expanded</code>, <code>checked</code>, <code>disabled</code>); <code>Value</code> = isi kontrol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inspeksi DevTools: (1) buka panel Elements di Chrome/Firefox; (2) pindah ke tab Accessibility; (3) periksa computed properties untuk memastikan setiap tombol/input memiliki <code>Role</code> dan <code>Name</code> bermakna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Elemen <code>&lt;button&gt;Beli&lt;/button&gt;</code> otomatis menghasilkan node dengan <code>role=&quot;button&quot;</code> dan <code>name=&quot;Beli&quot;</code> tanpa satu pun atribut tambahan, sedangkan <code>&lt;div&gt;Beli&lt;/div&gt;</code> hanya muncul sebagai teks generik tanpa peran aksi. Latihan: periksa satu komponen header web menggunakan tab Accessibility di peramban Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur internal C++ mesin browser Chromium atau Gecko.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konsep dasar teknis untuk memahami WAI-ARIA pada Bab 6 (W3C, 2023a).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan konten dekoratif menggunakan <code>opacity: 0</code> saja sehingga masih tetap terbaca oleh pembaca layar.</p>
  </details>

  <details>
  <summary><h3>B. Hierarki Heading (h1–h6) sebagai Navigasi Utama Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur judul berjenjang agar pengguna pembaca layar dapat melompat cepat ke bagian yang dicari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kerangka heading valid tanpa lompatan jenjang untuk halaman artikel maupun aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Fakta empiris: <code>71,6%</code> pengguna pembaca layar menavigasi halaman panjang melalui daftar heading (WebAIM, 2024); aturan satu <code>&lt;h1&gt;</code> deskriptif per halaman dan urutan berjenjang tanpa melompati level (misal <code>h2 → h4</code>); memisahkan ukuran visual CSS dari level semantik HTML.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Heading outline</em> = struktur pohon bersarang <code>h1</code> → <code>h2</code> → <code>h3</code> yang meringkas organisasi topik halaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit heading: (1) ekstrak daftar seluruh heading di halaman; (2) pastikan setiap bagian utama memiliki <code>h2</code> dan subbagian di bawahnya memakai <code>h3</code>; (3) jangan memilih tag <code>h4</code> hanya karena ukuran font bawaannya lebih kecil—gunakan kelas CSS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Struktur yang benar: <code>h1</code> Pengaturan Akun → <code>h2</code> Keamanan → <code>h3</code> Kata Sandi → <code>h3</code> Autentikasi Dua Faktor → <code>h2</code> Notifikasi. Latihan: perbaiki urutan heading rusak berikut: <code>h1 → h4 → h2 → h5 → h3</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aturan gaya tipografi ukuran font visual (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan teknik navigasi pembaca layar di Bab 11 (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tag <code>&lt;p&gt;&lt;strong&gt;</code> tebal sebagai pengganti heading sehingga pengguna pembaca layar kehilangan peta struktur halaman.</p>
  </details>

  <details>
  <summary><h3>C. Wilayah Landmark HTML5 dan Tautan Lewati ke Konten (Skip Link)</h3></summary>
  <p><strong>Catatan:</strong> Membantu pengguna berpindah langsung ke area konten utama, navigasi, atau pencarian tanpa menekan Tab puluhan kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membungkus tata letak halaman menggunakan landmark HTML5 dan mengimplementasikan <em>skip link</em> yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan tag semantik ke role landmark: <code>&lt;header&gt;</code> (banner), <code>&lt;nav&gt;</code> (navigation), <code>&lt;main&gt;</code> (main), <code>&lt;aside&gt;</code> (complementary), <code>&lt;footer&gt;</code> (contentinfo); memberi label unik bila ada lebih dari satu <code>&lt;nav&gt;</code>; mekanisme <em>skip link</em> WCAG SC 2.4.1 Bypass Blocks (W3C, 2023/2024; W3C, 2023b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Skip link</code> = tautan pertama pada halaman (umumnya tersembunyi secara visual sampai menerima fokus keyboard) yang melompat ke <code>&lt;main id=&quot;konten-utama&quot;&gt;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemasangan: (1) pastikan tepat satu elemen <code>&lt;main&gt;</code> per halaman; (2) beri <code>aria-label</code> pembeda jika terdapat dua <code>&lt;nav&gt;</code> (misal 'Navigasi Utama' dan 'Navigasi Footer'); (3) tempatkan <em>skip link</em> tepat sebagai elemen fokus pertama setelah <code>&lt;body&gt;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <em>skip link</em> 'Lewati ke konten utama', pengguna keyboard di situs berita yang memiliki 18 menu header dapat langsung meloncat ke judul artikel hanya dengan satu tekanan Enter. Latihan: susun kerangka tag landmark HTML5 lengkap untuk halaman portal layanan publik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak grid visual header atau sidebar (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan navigasi keyboard Bab 5 (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat <em>skip link</em> dengan <code>display: none</code> sehingga tidak pernah dapat menerima fokus dari tombol Tab.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan Semantik Tautan (&lt;a&gt;) versus Tombol (&lt;button&gt;)</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri kesalahan klasik menggunakan tautan untuk aksi atau elemen div untuk kontrol klik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tag <code>&lt;a&gt;</code>, <code>&lt;button&gt;</code>, atau kontrol input secara tepat berdasarkan perilaku dan ekspektasi keyboardnya.</p>
  <h4>Poin bahasan</h4>
  <p>Kaidah emas: tautan (<code>&lt;a href&gt;</code>) untuk navigasi URL/halaman; tombol (<code>&lt;button&gt;</code>) untuk aksi di halaman (submit, buka modal, hapus, toggle); dukungan bawaan Enter vs Space pada masing-masing tag (Pickering, 2019; W3C, 2023b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>&lt;a href=&quot;...&quot;&gt;</code>: teraktivasi oleh tombol <code>Enter</code>, muncul di daftar tautan pembaca layar, dapat dibuka di tab baru; <code>&lt;button type=&quot;button&quot;&gt;</code>: teraktivasi oleh <code>Enter</code> dan <code>Space</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan cepat: (1) apakah klik memindahkan pengguna ke URL baru? Jika ya → <code>&lt;a href&gt;</code>; (2) apakah klik memicu perubahan state, dialog, atau pengiriman formulir? Jika ya → <code>&lt;button&gt;</code>; (3) jika berbentuk tombol di dalam <code>&lt;form&gt;</code> tetapi bukan submit, wajib set <code>type=&quot;button&quot;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol tutup modal berbentuk <code>×</code> wajib memakai <code>&lt;button type=&quot;button&quot; aria-label=&quot;Tutup dialog&quot;&gt;</code>, bukan <code>&lt;a href=&quot;#&quot;&gt;</code> yang menyebabkan halaman melompat ke atas. Latihan: tentukan tag HTML paling tepat untuk lima kontrol: 'Lihat Detail Artikel', 'Tambah ke Keranjang', 'Unduh PDF', 'Buka Menu Filter', dan 'Batal'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik routing SPA pada framework JavaScript tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman peran elemen di Subbab 3.A dan pola ARIA di Bab 6 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>&lt;a onclick=&quot;...&quot;&gt;</code> tanpa atribut <code>href</code> sehingga kontrol tersebut lenyap dari urutan tombol Tab.</p>
  </details>

  <details>
  <summary><h3>E. Atribut Bahasa (lang), Judul Halaman (&lt;title&gt;), dan Daftar</h3></summary>
  <p><strong>Catatan:</strong> Menjamin pengucapan fonetik yang benar oleh pembaca layar serta kejelasan konteks tab peramban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan atribut <code>lang</code> halaman/potongan teks asing serta menyusun <code>&lt;title&gt;</code> unik yang informatif.</p>
  <h4>Poin bahasan</h4>
  <p>Dampak <code>&lt;html lang=&quot;id&quot;&gt;</code> agar pembaca layar melafalkan Bahasa Indonesia dengan logat benar (SC 3.1.1); penandaan istilah/kutipan bahasa asing dengan <code>lang=&quot;en&quot;</code> (SC 3.1.2); keunikan <code>&lt;title&gt;</code> per halaman (SC 2.4.2); penggunaan <code>&lt;ul&gt;/&lt;ol&gt;/&lt;dl&gt;</code> semantik (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>BCP 47</code> = kode bahasa standar (misal <code>id</code> untuk Bahasa Indonesia, <code>en</code> untuk Inggris, <code>jv</code> untuk Jawa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi metadata: (1) pastikan tag <code>&lt;html&gt;</code> selalu membawa <code>lang=&quot;id&quot;</code>; (2) beri format judul tab 'Nama Halaman Spesifik — Nama Situs'; (3) bungkus potongan kalimat bahasa asing dengan <code>&lt;span lang=&quot;en&quot;&gt;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila situs berbahasa Indonesia membiarkan <code>lang=&quot;en&quot;</code> bawaan templat, pembaca layar NVDA akan melafalkan 'Halaman Utama' dengan fonetik Inggris yang nyaris tak terpahami. Latihan: tulis format <code>&lt;title&gt;</code> ideal untuk halaman Riwayat Pesanan pada toko buku daring dan tandai satu istilah asing di dalam paragraf.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi panjang meta description untuk kampanye pemasaran SEO.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebagai dasar semantik sebelum memasuki teks alternatif dan multimedia pada Bab 4 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu judul statis yang sama (misal 'Beranda Aplikasi') untuk semua rute halaman dalam aplikasi satu halaman (SPA).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Teks Alternatif (Alt Text), Ikon, dan Aksesibilitas Multimedia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan penulisan deskripsi alternatif yang bermakna untuk berbagai jenis gambar, ikon interaktif, audio, serta video.</p>

  <details>
  <summary><h3>A. Taksonomi Gambar: Informatif, Dekoratif, Fungsional, dan Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jenis teks alternatif yang tepat berdasarkan fungsi gambar dalam konteks halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan setiap gambar ke empat kategori utama dan memilih penanganan atribut <code>alt</code> yang akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan empat kelas gambar menurut W3C WAI: informatif (deskripsi inti), dekoratif murni (<code>alt=&quot;&quot;</code>), fungsional (jelaskan aksinya, bukan bentuknya), dan kompleks seperti grafik/diagram (ringkasan singkat + deskripsi panjang) (W3C, 2023/2024; Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>alt=&quot;&quot;</code> (atribut kosong) ≠ atribut <code>alt</code> hilang; jika <code>alt</code> dihilangkan sama sekali, pembaca layar sering membacakan nama berkas acak seperti <code>IMG_20261223_FINAL.jpg</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan penulisan <code>alt</code>: (1) apakah gambar ada di dalam tombol/tautan tanpa teks lain? Jika ya → jelaskan tujuan aksi; (2) apakah gambar sekadar hiasan visual? Jika ya → <code>alt=&quot;&quot;</code>; (3) apakah gambar menyampaikan informasi baru? Jika ya → tulis makna esensialnya dalam 1–2 kalimat singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Logo perusahaan di header yang mengarah ke beranda memakai <code>alt=&quot;Beranda Pustaka Media&quot;</code> (fungsional), bukan <code>alt=&quot;Logo kotak biru&quot;</code>. Sebaliknya, garis gelombang hiasan di pembatas seksi diberi <code>alt=&quot;&quot;</code>. Latihan: tentukan atribut <code>alt</code> yang paling tepat untuk empat gambar: foto berita kebakaran, ikon kaca pembesar di tombol cari, ilustrasi dekoratif kartu login, dan grafik batang penjualan kuartalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penyuntingan atau kompresi berkas gambar (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi audit <em>Non-text Content</em> SC 1.1.1 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai setiap teks alternatif dengan kata 'Gambar dari...' atau 'Foto yang menampilkan...' padahal pembaca layar sudah mengumumkan perannya sebagai grafik.</p>
  </details>

  <details>
  <summary><h3>B. Menulis Deskripsi Ringkas untuk Foto, Produk, dan Gambar Berteks</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kalimat <em>alt text</em> yang spesifik, objektif, dan bebas pengulangan dengan keterangan sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis teks alternatif efektif untuk foto produk e-commerce dan memahami larangan gambar berisi teks penting.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip ringkas-tepat (sekitar 80–125 karakter bila memadai); tidak mengulang isi <code>&lt;figcaption&gt;</code>; kepatuhan SC 1.4.5 (<em>Images of Text</em> — gunakan teks HTML asli kecuali logo/penting); hindari kata kunci SEO berlebihan (Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>figcaption</code> = keterangan terlihat di bawah gambar di dalam elemen <code>&lt;figure&gt;</code>; <code>alt</code> melengkapi, bukan menyalin ulang teks tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penulisan: (1) sebutkan subjek utama dan atribut penting yang relevan dengan konteks (warna, model, ekspresi/tindakan utama); (2) pangkas detail latar yang tidak menambah pemahaman; (3) jika gambar memuat teks promo penting, pindahkan teks ke HTML asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk halaman toko sepatu: <code>alt=&quot;Sepatu lari pria warna biru tua dengan sol putih tebal, tampak samping kiri&quot;</code> jauh lebih berguna dibanding <code>alt=&quot;sepatu&quot;</code> atau penumpukan kata kunci <code>alt=&quot;beli sepatu murah diskon jakarta&quot;</code>. Latihan: tulis dua variasi <em>alt text</em> yang baik untuk satu foto produk elektronik dan satu infografis promo.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup generasi teks alternatif otomatis berbasis AI secara pemrograman.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan pemeriksaan media di Bab 15 (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh syarat dan ketentuan diskon di dalam satu berkas banner JPEG tanpa teks HTML pendamping.</p>
  </details>

  <details>
  <summary><h3>C. Aksesibilitas Ikon SVG dan Kontrol Berbasis Ikon Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan ikon vektor agar tidak membacakan kode path mentah atau tampil kosong bagi pembaca layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyematkan atribut yang tepat pada SVG dekoratif (<code>aria-hidden=&quot;true&quot;</code>) dan SVG informatif/interaktif.</p>
  <h4>Poin bahasan</h4>
  <p>Dua kasus SVG: ikon pendamping teks label (sembunyikan dengan <code>aria-hidden=&quot;true&quot; focusable=&quot;false&quot;</code>); tombol ikon tunggal (beri <code>aria-label</code> pada <code>&lt;button&gt;</code> pembungkusnya); pemanfaatan <code>&lt;title&gt;</code> pada SVG grafik mandiri (Pickering, 2019; W3C, 2023a).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>aria-hidden=&quot;true&quot;</code> = memerintahkan peramban menghapus simpul tersebut dari <em>Accessibility Tree</em> sambil tetap menampilkannya secara visual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur standar komponen tombol ikon: (1) gunakan <code>&lt;button type=&quot;button&quot; aria-label=&quot;Hapus item&quot;&gt;</code>; (2) letakkan elemen <code>&lt;svg aria-hidden=&quot;true&quot;&gt;</code> di dalamnya; (3) hindari menggandakan <code>title</code> dan <code>aria-label</code> agar pembaca layar tidak menyebut dua kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol 'Simpan' yang sudah memiliki teks terlihat diikuti ikon disket wajib memberi <code>aria-hidden=&quot;true&quot;</code> pada SVG sehingga pembaca layar cukup membaca 'Simpan, tombol' tanpa suara tambahan 'Simpan grafik, tombol'. Latihan: perbaiki potongan kode tombol ikon lonceng notifikasi tanpa teks agar memiliki nama aksesibel yang jelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain grid dan ketebalan stroke ikon (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan <em>accessible name calculation</em> pada Bab 6.C (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>aria-hidden=&quot;true&quot;</code> pada elemen <code>&lt;button&gt;</code> yang masih bisa menerima fokus keyboard.</p>
  </details>

  <details>
  <summary><h3>D. Deskripsi Panjang untuk Grafik, Diagram, dan Infografis</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan wawasan data visual agar pengguna tunanetra memperoleh kesimpulan dan angka yang setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan ringkasan <code>alt</code> singkat dengan penjelasan panjang terstruktur (tabel data atau elemen lipat HTML5 (<em>details</em>)) bagi grafik kompleks.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan <em>alt text</em> pendek untuk diagram dengan puluhan titik data; teknik <code>aria-describedby</code> yang menunjuk blok ringkasan; menyediakan tabel HTML sederhana sebagai alternatif setara untuk grafik bisnis; deskripsi diagram alur proses (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>aria-describedby</code> = atribut yang menautkan deskripsi tambahan panjang tanpa menimpa nama pendek (<code>alt</code>) sebuah elemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aksesibilitas grafik: (1) tulis <code>alt</code> ringkas berisi jenis grafik, judul, dan tren utama; (2) sediakan blok teks/tabel ringkasan data tepat di bawahnya (boleh di dalam elemen lipat HTML5 (<em>details</em>)); (3) hubungkan dengan <code>aria-describedby</code> bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk grafik garis pertumbuhan pengguna: <code>alt=&quot;Grafik garis pengguna aktif 2024–2026 naik dari 12 ribu menjadi 48 ribu&quot;</code> diikuti tautan atau toggle 'Lihat tabel data' berisi angka tahunan presisi. Latihan: rancang ringkasan <code>alt</code> dan struktur tabel pendamping untuk satu diagram lingkaran pangsa pasar 4 kategori.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman library visualisasi data D3/Chart.js.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan aksesibilitas tabel data di Bab 9 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis seluruh angka 12 bulan berturut-turut sebagai satu paragraf tanpa jeda di dalam atribut <code>alt</code>.</p>
  </details>

  <details>
  <summary><h3>E. Takarir (Captions), Transkrip Audio, dan Deskripsi Audio Video</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konten video dan siniar (<em>podcast</em>) dapat dinikmati oleh pengguna tuli maupun tunanetra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan <em>closed captions</em>, <em>subtitles</em>, transkrip, dan <em>audio description</em> beserta kriteria level A/AA-nya.</p>
  <h4>Poin bahasan</h4>
  <p>WCAG 2.2 Pedoman 1.2 Time-based Media: SC 1.2.1 (transkrip audio-only), SC 1.2.2 (takarir video pra-rekam, Level A), SC 1.2.3/1.2.5 (deskripsi audio untuk informasi visual penting, Level A/AA), SC 1.2.4 (takarir siaran langsung, Level AA); format berkas <code>WebVTT (.vtt)</code> (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Subtitles</em> = terjemahan dialog saja; <em>Captions</em> = dialog + identitas pembicara + efek suara relevan (misal '[musik lembut]', '[pintu diketuk]').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist media: (1) setiap video dengan suara wajib memiliki takarir sinkron yang dapat dinyalakan/dimatikan; (2) siniar/audio wajib disertai transkrip teks lengkap; (3) perbaiki kesalahan takarir otomatis AI (khususnya istilah teknis dan nama lokal Indonesia).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Video tutorial yang menampilkan kalimat 'klik tombol biru di pojok kanan atas' tanpa narasi tertulis akan membingungkan pengguna tunanetra—tambahkan narasi lisan yang eksplisit (<em>built-in audio description</em>) seperti 'klik tombol Simpan di pojok kanan atas formulir'. Latihan: ubah 3 baris dialog sederhana dengan efek suara menjadi format takarir <code>WebVTT</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengeditan video non-linier atau studio rekaman suara.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan kontrol media dan pencegahan suara otomatis SC 1.4.2 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan takarir otomatis bahasa Inggris untuk video Bahasa Indonesia atau mengabaikan nama pembicara saat suara bertumpuk.</p>
  </details>

  <details>
  <summary><h3>F. Kontrol Pemutar Media dan Pencegahan Efek Kilat (Seizure Safety)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pengguna dengan gangguan vestibular, epilepsi fotosensitif, serta kepekaan suara mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kontrol jeda/bisu audio otomatis serta batas aman kilatan visual dan preferensi gerakan.</p>
  <h4>Poin bahasan</h4>
  <p>SC 1.4.2 Audio Control (audio > 3 detik harus bisa dijeda/dibisukan); SC 2.2.2 Pause, Stop, Hide (karusel/animasi bergerak > 5 detik); SC 2.3.1 Three Flashes (maksimal 3 kilatan per detik); dukungan media query <code>prefers-reduced-motion</code> (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SC 2.3.1</code> = konten tidak boleh memuat elemen yang berkedip lebih dari <code>3</code> kali dalam periode <code>1</code> detik kecuali ukurannya sangat kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perlindungan: (1) matikan <em>autoplay</em> suara di semua halaman; (2) berikan tombol Jeda jelas pada karusel otomatis; (3) bungkus transisi berat dengan <code>@media (prefers-reduced-motion: reduce)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karusel banner promo yang otomatis bergeser tiap 4 detik mengganggu pengguna disleksia yang sedang membaca teksnya; menambahkan tombol Jeda/Putar di sudut karusel langsung memenuhi SC 2.2.2. Latihan: audit satu halaman beranda media sosial terhadap aturan audio otomatis dan animasi bergerak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman animasi GPU atau desain video gerak tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum memasuki navigasi keyboard dan fokus pada Bab 5 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan video iklan berputar otomatis tanpa tombol jeda yang tidak bisa dihentikan dengan tombol keyboard.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Navigasi Keyboard, Manajemen Fokus, dan Indikator Visual</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara membangun pengalaman pengoperasian penuh tanpa mouse maupun layar sentuh melalui urutan tab logis, fokus terlihat jelas, serta pencegahan jebakan keyboard.</p>

  <details>
  <summary><h3>A. Pengoperasian Keyboard Penuh dan Pola Tombol Baku</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh kontrol interaktif dapat dicapai, diaktifkan, dan ditutup hanya menggunakan keyboard.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji alur aplikasi menggunakan tombol <code>Tab, Shift+Tab, Enter, Space, Esc</code>, dan tombol panah sesuai ekspektasi SC 2.1.1.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip SC 2.1.1 Keyboard (Level A); perbedaan pola tombol untuk tautan (<code>Enter</code>), tombol (<code>Enter/Space</code>), grup radio/tab (<code>Arrow keys</code>), dan modal/dropdown (<code>Esc</code>); risiko interaksi khusus <em>hover</em> semata (W3C, 2023/2024; W3C, 2023b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Tab</code> = pindah maju ke elemen interaktif berikutnya; <code>Shift+Tab</code> = pindah mundur; <code>Esc</code> = tutup lapisan mengambang atau batalkan menu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji cepat: (1) cabut/lepaskan mouse Anda selama 5 menit; (2) mulai dari bilah alamat peramban dan jalankan satu tugas utama (login → cari → pilih → konfirmasi); (3) catat setiap tombol atau menu yang terlewat atau tidak merespons Enter/Space.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tooltip yang hanya muncul ketika kursor mouse melayang (<code>:hover</code>) tidak bisa dilihat pengguna keyboard; tambahkan pemicu <code>:focus</code> dan tombol <code>Esc</code> untuk menutupnya (memenuhi SC 1.4.13). Latihan: lakukan uji tanpa mouse pada satu situs web layanan publik lalu catat 3 hambatan utama yang ditemukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan pintasan keyboard kompleks khusus IDE pengembang.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pola komponen ARIA di Bab 6 dan modal dialog di Bab 9 (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan event <code>onClick</code> pada elemen <code>&lt;span&gt;</code> atau <code>&lt;div&gt;</code> tanpa dukungan <code>onKeyDown</code> untuk Enter dan Space.</p>
  </details>

  <details>
  <summary><h3>B. Urutan Fokus (Focus Order) dan Penggunaan tabindex yang Benar</h3></summary>
  <p><strong>Catatan:</strong> Menjaga alur perpindahan tombol Tab selaras dengan urutan baca visual dan makna tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan <code>tabindex=&quot;0&quot;</code> dan <code>tabindex=&quot;-1&quot;</code> dengan benar serta memahami bahaya <code>tabindex &gt; 0</code>.</p>
  <h4>Poin bahasan</h4>
  <p>WCAG SC 2.4.3 Focus Order (urutan fokus logis); arti tiga nilai <code>tabindex</code>: <code>0</code> (ikut urutan DOM alami), <code>-1</code> (dapat difokus via skrip JavaScript tetapi dilewati tombol Tab), dan nilai positif <code>&gt; 0</code> (anti-pola yang mengacaukan halaman) (W3C, 2023/2024; W3C, 2023b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>DOM order</code> = urutan fisik elemen dalam dokumen HTML; gunakan CSS untuk tata letak namun jangan membalik urutan tombol aksi penting secara ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain: (1) ikuti urutan kode DOM alami kiri-ke-kanan atas-ke-bawah; (2) jangan pernah memakai <code>tabindex=&quot;1&quot;</code> atau lebih tinggi; (3) gunakan <code>tabindex=&quot;-1&quot;</code> hanya untuk target fokus terprogram (seperti judul modal saat baru dibuka atau target <em>skip link</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan <code>flex-direction: row-reverse</code> dapat membuat tombol 'Batal' tampak di kiri sementara fokus Tab justru melompat ke 'Simpan' di kanan terlebih dahulu sehingga membingungkan. Latihan: jelaskan kapan Anda perlu memakai <code>tabindex=&quot;-1&quot;</code> pada sebuah pesan konfirmasi penghapusan data.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma traversal DOM internal engine browser.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang manajemen fokus modal dialog pada Bab 5.D dan Bab 9 (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>tabindex=&quot;0&quot;</code> pada setiap paragraf dan judul statis sehingga pengguna harus menekan Tab 80 kali untuk mencapai formulir.</p>
  </details>

  <details>
  <summary><h3>C. Indikator Fokus Terlihat (Focus Visible &amp; Focus Not Obscured)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pengguna keyboard selalu tahu posisi kursor aktif di layar setiap saat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan gaya <code>:focus-visible</code> yang memenuhi ambang kontras WCAG 2.2 SC 2.4.7, 2.4.11, dan 2.4.13.</p>
  <h4>Poin bahasan</h4>
  <p>SC 2.4.7 Focus Visible (AA); kriteria baru WCAG 2.2 SC 2.4.11 Focus Not Obscured Minimum (elemen fokus tidak tertutup seluruhnya oleh header sticky/banner cookie) dan SC 2.4.13 Focus Appearance (AAA: ketebalan outline ≥ 2 px, kontras ≥ 3:1); penggunaan <code>scroll-padding-top</code> (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>:focus-visible</code> = pseudo-kelas CSS yang menampilkan cincin fokus jelas saat diakses via keyboard tanpa mengganggu estetika klik mouse.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penerapan aman: (1) jangan pernah menulis <code>outline: none</code> tanpa gaya pengganti kontras ≥ 3:1; (2) gunakan <code>outline: 2px solid</code> dengan <code>outline-offset: 2px</code>; (3) tambahkan <code>scroll-padding-top</code> setinggi header sticky agar elemen yang di-Tab tidak bersembunyi di baliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila header navigasi menempel memiliki tinggi <code>64 px</code>, mengatur <code>scroll-padding-top: 80px</code> pada elemen <code>html</code> memastikan setiap tautan yang difokus keyboard otomatis digulir bersih di bawah header. Latihan: periksa apakah situs belanja favorit Anda memiliki cincin fokus jelas saat menekan tombol Tab berulang kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan matematis rasio kontras warna dibahas secara khusus pada Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip visual Buku 13 dengan kriteria ketat WCAG 2.2 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan seluruh outline bawaan browser semata karena dianggap 'kurang rapi' saat ditinjau dengan mouse.</p>
  </details>

  <details>
  <summary><h3>D. Mencegah Jebakan Keyboard (Keyboard Trap) dan Pengelolaan Modal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pengguna selalu dapat keluar dari widget atau dialog tanpa harus memuat ulang halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan <em>keyboard trap</em> berbahaya (pelanggaran SC 2.1.2) dari <em>focus trapping</em> terkontrol di dalam dialog modal.</p>
  <h4>Poin bahasan</h4>
  <p>SC 2.1.2 No Keyboard Trap (Level A); empat syarat pengelolaan fokus modal dialog: (1) pindahkan fokus ke dalam modal saat dibuka, (2) kunci fokus berputar di dalam modal selama terbuka, (3) tombol <code>Esc</code> menutup modal, (4) kembalikan fokus ke tombol pemicu semula saat modal ditutup (W3C, 2023b; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Focus restoration</em> = pengembalian fokus keyboard ke elemen pemicu tepat setelah sebuah overlay/dialog ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji modal: (1) buka modal via Enter pada tombol pemicu; (2) tekan Tab hingga akhir tombol modal dan pastikan fokus kembali ke elemen pertama modal (tidak bocor ke halaman belakang); (3) tekan Esc; (4) pastikan fokus kembali tepat ke tombol pemicu semula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila fokus tidak dikembalikan ke tombol 'Hapus' setelah dialog konfirmasi ditutup dengan 'Batal', pengguna keyboard akan terlempar kembali ke bagian paling atas halaman dan kehilangan posisinya. Latihan: gambarkan diagram alur fokus 4 tahap untuk komponen modal konfirmasi keluar akun.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail implementasi JavaScript <code>&lt;dialog&gt;</code> element diulas pada pola widget Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan atribut <code>aria-modal</code> pada Bab 6 (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengguna menekan Tab menembus ke tautan latar belakang saat dialog konfirmasi penting masih aktif menutupi layar.</p>
  </details>

  <details>
  <summary><h3>E. Roving tabindex dan Pola Navigasi Komposit Satu Henti</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kelelahan menekan tombol Tab saat menghadapi toolbar, grup tab, atau daftar puluhan menu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pola <em>roving tabindex</em> sehingga seluruh grup kontrol kompleks hanya memakan 1 henti tombol Tab.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kontrol individual vs widget komposit; cara kerja <em>roving tabindex</em> (hanya satu item aktif bernilai <code>0</code>, sisanya <code>-1</code>; tombol panah memindahkan fokus dan menukar nilai <code>0</code>); alternatif <code>aria-activedescendant</code> untuk listbox (W3C, 2023b; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Roving tabindex</em> = teknik pengelolaan fokus yang membuat <code>Tab</code> masuk/keluar grup widget sekali saja, sementara <code>ArrowLeft/Right/Up/Down</code> berpindah antar-item di dalamnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penerapan: (1) inisialisasi item aktif pertama dengan <code>tabindex=&quot;0&quot;</code> dan lainnya <code>-1</code>; (2) dengarkan tombol panah untuk memindahkan fokus ke item sebelah; (3) ubah atribut <code>tabindex</code> item lama ke <code>-1</code> dan item baru ke <code>0</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada komponen Tab dengan 6 panel kategori, <em>roving tabindex</em> membuat pengguna menekan Tab 1 kali untuk masuk ke daftar tab, lalu memakai Panah Kanan/Kiri untuk berpindah kategori, dan Tab 1 kali lagi untuk langsung masuk ke isi panel aktif. Latihan: tentukan apakah deretan 10 tombol ikon editor teks sebaiknya memakai 10 henti Tab atau pola <em>roving tabindex</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penulisan state machine JavaScript penuh untuk komponen grid spreadsheet.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan dasar interaksi untuk pola WAI-ARIA APG di Bab 6 dan Bab 9 (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat pengguna harus menekan Tab 50 kali hanya untuk melewati sebuah kalender pemilih tanggal bulanan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: WAI-ARIA 1.2: Peran, Status, Properti, dan Accessible Name</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan spesifikasi resmi W3C WAI-ARIA 1.2 sebagai jembatan semantik tambahan ketika HTML native tidak mencukupi untuk widget dinamis.</p>

  <details>
  <summary><h3>A. Aturan Pertama ARIA dan Kapan ARIA Benar-Benar Diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penggunaan atribut ARIA berlebihan yang justru merusak semantik native peramban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan lima aturan emas WAI-ARIA dan memilih elemen HTML native sebelum menulis role kustom.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip utama: 'Tidak ada ARIA lebih baik daripada ARIA yang buruk'; lima aturan penggunaan ARIA (gunakan HTML native dulu; jangan ubah semantik asli kecuali terpaksa; semua kontrol ARIA wajib bisa dioperasikan keyboard; jangan sembunyikan elemen fokus; pastikan nama aksesibel ada) (W3C, 2023a; W3C, 2023b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>WAI-ARIA 1.2</code> = <em>Web Accessibility Initiative – Accessible Rich Internet Applications</em>, Rekomendasi W3C 6 Juni 2023.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan sebelum menambah ARIA: (1) apakah ada elemen HTML5 yang sudah memiliki perilaku serupa (<code>&lt;button&gt;</code>, elemen lipat HTML5 (<em>details</em>), <code>&lt;select&gt;</code>, <code>&lt;dialog&gt;</code>)? Jika ya → gunakan HTML tersebut; (2) jika membangun widget kompleks kustom → ikuti pola resmi WAI-ARIA APG.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menulis <code>&lt;button role=&quot;button&quot;&gt;</code> bersifat redundan, sementara menulis <code>&lt;h2 role=&quot;button&quot;&gt;</code> justru menghapus informasi heading dari navigasi pembaca layar; bentuk benarnya adalah <code>&lt;h2&gt;&lt;button&gt;...&lt;/button&gt;&lt;/h2&gt;</code>. Latihan: identifikasi 3 kesalahan penggunaan ARIA paling umum pada cuplikan komponen HTML.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas atribut ARIA 1.3 draft yang belum menjadi standar final.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat fondasi HTML semantik Bab 3 (W3C, 2023a; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan <code>role=&quot;navigation&quot;</code>, <code>role=&quot;main&quot;</code>, atau <code>role=&quot;heading&quot;</code> sembarangan di atas elemen HTML native yang sudah salah.</p>
  </details>

  <details>
  <summary><h3>B. Kategori Roles, States, dan Properties pada WAI-ARIA 1.2</h3></summary>
  <p><strong>Catatan:</strong> Membedakan atribut struktural statis (<em>properties</em>) dari kondisi interaktif yang berubah dinamis (<em>states</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan pasangan atribut <code>aria-expanded</code>, <code>aria-selected</code>, <code>aria-checked</code>, dan <code>aria-controls</code> secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori role utama (<em>widget, composite, document structure, landmark, live region</em>); perbedaan <em>state</em> (dinamis, berubah saat diklik seperti <code>aria-expanded=&quot;false/true&quot;</code>) vs <em>property</em> (relatif tetap seperti <code>aria-labelledby</code>, <code>aria-required</code>) (W3C, 2023a; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>aria-expanded</code> = apakah panel pemicu terbuka; <code>aria-pressed</code> = status tombol toggle aktif; <code>aria-current=&quot;page&quot;</code> = penanda halaman aktif pada menu navigasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi widget toggle: (1) pastikan nilai awal cocok dengan tampilan layar (misal <code>aria-expanded=&quot;false&quot;</code> saat menu tertutup); (2) ubah nilainya menjadi <code>&quot;true&quot;</code> tepat saat pengguna mengklik; (3) periksa perubahannya langsung di panel Accessibility DevTools.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada menu navigasi utama, halaman 'Transaksi' yang sedang dibuka diberi <code>aria-current=&quot;page&quot;</code> sehingga pembaca layar mengucapkannya sebagai 'Transaksi, halaman saat ini, tautan'. Latihan: pasangkan atribut ARIA state paling tepat untuk: akordeon, tombol bisu suara (<em>mute</em>), tab aktif, dan link halaman aktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas seluruh ratusan role ontologi ARIA untuk buku digital (DPUB-ARIA).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kosakata teknis bagi pola komponen Bab 8–9 (W3C, 2023a).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>aria-expanded=&quot;false&quot;</code> tetapi lupa memperbarui nilainya ke <code>&quot;true&quot;</code> lewat JavaScript ketika akordeon dibuka.</p>
  </details>

  <details>
  <summary><h3>C. Algoritma Accessible Name dan Accessible Description</h3></summary>
  <p><strong>Catatan:</strong> Memahami urutan prioritas bagaimana peramban menghitung label yang akan dibacakan pembaca layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi nama akhir suatu kontrol ketika <code>aria-labelledby</code>, <code>aria-label</code>, <code>&lt;label&gt;</code>, dan konten teks saling bertumpuk.</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki perhitungan <em>Accessible Name</em>: <code>aria-labelledby</code> → <code>aria-label</code> → label native/konten teks → <code>placeholder</code>/<code>title</code> (cadangan terakhir); perbedaan fungsi <code>Name</code> (singkat, 'apa ini') versus <code>Description</code> (penjelas, lewat <code>aria-describedby</code>) (W3C, 2023b; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Accessible Name</code> = identitas utama elemen (misal 'Nomor Telepon'); <code>Accessible Description</code> = instruksi pelengkap (misal 'Format: 08xxxxxxxxxx').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman: (1) utamakan teks terlihat (<code>&lt;label&gt;</code> atau <code>aria-labelledby</code>); (2) pakai <code>aria-label</code> hanya jika tidak ada teks terlihat; (3) pastikan kata pada teks terlihat selalu termuat di dalam <code>aria-label</code> agar sesuai SC 2.5.3 Label in Name.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila tombol menampilkan teks visual 'Kirim' tetapi diberi <code>aria-label=&quot;Submit form data&quot;</code>, pengguna kontrol suara yang mengucapkan 'klik Kirim' akan gagal (pelanggaran SC 2.5.3). Latihan: tentukan nama aksesibel akhir yang akan diumumkan pembaca layar jika sebuah tombol memiliki teks 'Simpan' sekaligus <code>aria-label=&quot;Simpan draf artikel&quot;</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail pseudocode W3C AccName 1.2 penuh untuk kasus bersarang ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat aturan penulisan nama kontrol di Bab 4.C dan formulir di Bab 8 (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>aria-label</code> dalam bahasa Inggris pada aplikasi berbahasa Indonesia sehingga membingungkan pengguna lokal.</p>
  </details>

  <details>
  <summary><h3>D. Live Regions: aria-live, role=status, dan role=alert</h3></summary>
  <p><strong>Catatan:</strong> Mengumumkan pembaruan konten dinamis (seperti toast, jumlah keranjang, atau galat validasi) tanpa merampas fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat kesopanan pengumuman (<code>polite</code> vs <code>assertive</code>) secara tepat agar pembaca layar tidak saling memotong.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga nilai <code>aria-live</code>: <code>off</code>, <code>polite</code> (tunggu sampai pembaca layar selesai membaca kalimat berjalan), dan <code>assertive</code> (potong segera, khusus peringatan mendesak); peran singkat: <code>role=&quot;status&quot;</code> (setara polite) dan <code>role=&quot;alert&quot;</code> (setara assertive); peran <code>aria-atomic</code> (W3C, 2023a; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>aria-atomic=&quot;true&quot;</code> = baca ulang seluruh isi wilayah live region saat terjadi perubahan kecil di dalamnya (misal 'Menampilkan 12 hasil' alih-alih hanya '12').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur implementasi aman: (1) render wadah <em>live region</em> kosong di DOM sejak halaman pertama dimuat; (2) suntikkan teks pesan baru ke dalam wadah tersebut saat aksi selesai; (3) gunakan <code>role=&quot;status&quot;</code> untuk konfirmasi sukses dan <code>role=&quot;alert&quot;</code> khusus pesan error kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah menekan 'Tambah ke Keranjang', menyuntikkan kalimat '1 buku ditambahkan ke keranjang' ke dalam wadah <code>role=&quot;status&quot;</code> membuat NVDA/VoiceOver langsung mengumumkannya tanpa memindahkan fokus pengguna dari daftar katalog. Latihan: pilih antara <code>polite</code> atau <code>assertive</code> untuk: hasil filter pencarian berubah, sesi login akan habis 30 detik lagi, dan artikel tersimpan sebagai draf.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik manajemen antrean toast notifikasi di React/Vue.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada umpan balik formulir Bab 8 dan pengujian pembaca layar Bab 11 (W3C, 2023a).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan <code>role=&quot;alert&quot;</code> pada penghitung waktu detik demi detik sehingga pembaca layar terus berteriak tanpa henti.</p>
  </details>

  <details>
  <summary><h3>E. Menghindari Penggunaan Salah aria-hidden, presentation, dan none</h3></summary>
  <p><strong>Catatan:</strong> Memahami dampak penghapusan simpul semantik terhadap navigasi tabel, daftar, dan kontrol interaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penghapusan elemen fokus dari pohon aksesibilitas serta menggunakan <code>role=&quot;presentation&quot;</code> secara sah.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <code>display: none</code> (hilang visual + fokus + AT), <code>aria-hidden=&quot;true&quot;</code> (hilang dari AT saja, masih bisa difokus bila interaktif!), dan <code>role=&quot;none/presentation&quot;</code> (hapus peran semantik wadah tapi pertahankan teks anak) (W3C, 2023a; W3C, 2023b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Pelanggaran fokus tersembunyi</code> = elemen <code>tabindex=&quot;0&quot;</code> atau <code>&lt;button&gt;</code> yang berada di dalam induk ber-<code>aria-hidden=&quot;true&quot;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: (1) jangan pasang <code>aria-hidden=&quot;true&quot;</code> pada induk yang memuat tombol/link aktif tanpa menonaktifkan fokus anaknya (misal memakai atribut HTML <code>inert</code>); (2) gunakan <code>role=&quot;presentation&quot;</code> hanya untuk tabel tata letak warisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika laci navigasi mobile sedang tertutup di luar layar, memberi atribut <code>inert</code> (atau <code>display: none</code>) mencegah fokus Tab nyasar masuk ke tombol-tombol yang tidak terlihat. Latihan: jelaskan perbedaan efek bagi pengguna pembaca layar antara <code>aria-hidden=&quot;true&quot;</code> dan <code>inert</code> pada sebuah modal yang sedang disembunyikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas polyfill browser tua untuk atribut <code>inert</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum masuk ke tipografi, zoom, dan keterbacaan visual inklusif pada Bab 7 (W3C, 2023a; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>aria-hidden=&quot;true&quot;</code> pada elemen <code>&lt;body&gt;</code> atau <code>&lt;main&gt;</code> saat modal dibuka lalu lupa menghapusnya kembali ketika modal ditutup.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Keterbacaan, Reflow, Zoom, dan Mode Kontras Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada aspek visual yang langsung diatur kriteria sukses WCAG 2.2 (kontras, zoom 200%, reflow 400%, spasi teks, dan Forced Colors Mode) tanpa mengulang teori warna HSL/OKLCH dari Buku 13.</p>

  <details>
  <summary><h3>A. Audit Kepatuhan Kontras Teks &amp; Non-Teks WCAG 2.2</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi rasio kontras nyata pada seluruh teks, status hover/focus, dan elemen kontrol aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi halaman terhadap kriteria SC 1.4.1 (<em>Use of Color</em>), SC 1.4.3 (<code>4,5:1</code>), SC 1.4.6 (<code>7:1</code>), dan SC 1.4.11 (<code>3:1</code>).</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan ambang kepatuhan (normal AA <code>4,5:1</code>, besar AA <code>3:1</code>, AAA <code>7:1</code>, komponen UI/grafik <code>3:1</code>); kewajiban uji status <em>hover</em>, <em>active</em>, <em>placeholder</em>, dan teks di atas gradasi; larangan bergantung pada warna saja (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SC 1.4.11</code> = kontras minimum <code>3:1</code> untuk batas input, ikon tombol, dan bagian bermakna pada grafik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit halaman: (1) uji semua kombinasi teks/latar menggunakan pemeriksa kontras; (2) periksa pula teks <em>placeholder</em> dan label tab tidak aktif; (3) pastikan tidak ada status galat yang hanya ditandai warna merah tanpa ikon atau pesan teks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Input pencarian dengan garis batas abu-abu pucat <code>#D1D5DB</code> di atas putih (rasio hanya sekitar <code>1,47:1</code>) gagal memenuhi SC 1.4.11; menggelapkan border menjadi <code>#6B7280</code> atau <code>#767676</code> membuatnya jelas terlihat bagi pengguna <em>low vision</em>. Latihan: audit tiga komponen umum (tombol primer, link teks, dan border input) pada satu halaman web untuk mengecek SC 1.4.3 dan SC 1.4.11.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus linearisasi sRGB, ruang warna HSL/OKLCH, dan teori harmoni warna dibahas tuntas di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil desain visual Buku 13 langsung ke gerbang kepatuhan WCAG (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji teks paragraf utama lalu melupakan warna teks sekunder abu-abu muda dan status tombol saat di-hover.</p>
  </details>

  <details>
  <summary><h3>B. Resize Text 200% (SC 1.4.4) dan Reflow 400% (SC 1.4.10)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tata letak tetap utuh tanpa scroll horizontal ganda saat pengguna memperbesar layar secara ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji halaman pada perbesaran teks 200% dan lebar viewport efektif <code>320 CSS px</code> (zoom 400% dari 1280 px).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan SC 1.4.4 (teks diperbesar 200% tanpa kehilangan konten/fungsi) vs SC 1.4.10 (reflow menjadi 1 kolom pada lebar <code>320 px</code> tanpa scroll 2 arah); pengecualian konten 2D esensial (tabel data luas, peta, diagram) (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>320 CSS px</code> = setara dengan viewport desktop <code>1280 px</code> yang diperbesar <code>400%</code> (<code>1280 / 4 = 320</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji browser: (1) buka jendela Chrome lebar <code>1280 px</code>; (2) perbesar zoom menjadi <code>400%</code>; (3) periksa apakah muncul bilah scroll horizontal; (4) pastikan menu sticky tidak menutupi hampir seluruh tinggi layar yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kartu profil dengan tinggi tetap <code>height: 120px; overflow: hidden</code> akan memotong alamat email dan tombol 'Edit' ketika teks diperbesar 200%; menggantinya menjadi <code>min-height: 120px</code> menyelamatkan seluruh isi. Latihan: uji satu situs berita pada zoom 400% di peramban desktop dan catat elemen yang bertumpuk atau terpotong.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perhitungan skala fluid <code>clamp()</code> atau breakpoint desain grafis (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan pengujian responsif perangkat mobile di Bab 13 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci ukuran font atau tinggi header dengan nilai piksel kaku tanpa mempertimbangkan perluasan vertikal teks.</p>
  </details>

  <details>
  <summary><h3>C. Penyesuaian Spasi Teks (SC 1.4.12 Text Spacing)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pengguna dengan disleksia atau gangguan penglihatan dapat menaikkan spasi tanpa merusak wadah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ketahanan tata letak terhadap 4 parameter penggantian spasi teks resmi WCAG 2.1/2.2.</p>
  <h4>Poin bahasan</h4>
  <p>Empat nilai wajib SC 1.4.12 (Level AA): <code>line-height ≥ 1,5×</code> ukuran font; jarak antar-paragraf <code>≥ 2×</code>; <code>letter-spacing ≥ 0,12×</code>; <code>word-spacing ≥ 0,16×</code> (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SC 1.4.12</code> tidak mewajibkan desainer memakai spasi lebar itu sebagai default, melainkan memastikan tata letak tidak pecah/memotong teks jika pengguna menerapkannya lewat stylesheet bantu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: (1) pasang bookmarklet atau ekstensi CSS Text Spacing pada browser; (2) periksa tombol, kartu, menu navigasi, dan badge; (3) pastikan tidak ada teks bertumpuk atau menghilang ke luar kotak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol 'Daftar Sekarang' dengan <code>width: 140px; white-space: nowrap</code> akan meluap keluar kotak saat <em>letter-spacing</em> ditambah <code>0,12em</code>; memakai <code>padding</code> dan membiarkan lebar menyesuaikan isi mencegah kerusakan. Latihan: sebutkan 4 nilai parameter SC 1.4.12 beserta komponen UI yang paling rawan rusak saat diuji.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aturan spasi huruf estetis untuk judul poster (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi fluiditas UI pada Subbab 7.B (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>white-space: nowrap</code> dan <code>overflow: hidden</code> secara agresif pada label menu navigasi.</p>
  </details>

  <details>
  <summary><h3>D. Forced Colors Mode (Windows High Contrast) dan Dukungan Tema</h3></summary>
  <p><strong>Catatan:</strong> Menjamin ikon, batas tombol, dan indikator aktif tetap terlihat ketika pengguna mengaktifkan mode kontras ekstrem OS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai <em>outline/border transparan</em> agar komponen UI tetap berbatas jelas pada mode <em>Forced Colors</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Cara kerja Windows High Contrast / CSS <code>@media (forced-colors: active)</code> (latar belakang dan bayangan dihapus otomatis oleh sistem operasi); mengapa tombol berbasis <code>box-shadow</code> saja menghilang; penggunaan <code>border: 1px solid transparent</code> dan <code>currentColor</code> pada SVG (Pickering, 2019; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>forced-colors: active</code> = mode sistem operasi yang mengganti seluruh palet warna situs dengan palet kontras sangat tinggi pilihan pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perlindungan: (1) selalu beri <code>border: 1px solid transparent</code> pada tombol dan kartu yang hanya memakai perbedaan warna latar; (2) pastikan SVG ikon menggunakan <code>fill=&quot;currentColor&quot;</code> atau <code>stroke=&quot;currentColor&quot;</code> agar otomatis mengikuti warna teks sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Windows High Contrast, <code>border-color: transparent</code> otomatis diubah menjadi warna teks sistem yang tajam sehingga batas kartu modal dan tombol tetap terbaca meski semua bayangan dihapus. Latihan: jelaskan mengapa indikator tab aktif yang hanya mengandalkan warna latar berbeda berisiko gagal di <em>Forced Colors Mode</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik perancangan palet gelap estetis (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan pemeriksaan lintas platform pada Bab 13 dan Bab 15 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan <code>box-shadow</code> semata untuk menampilkan cincin fokus atau batas tombol tanpa dukungan <code>outline</code>.</p>
  </details>

  <details>
  <summary><h3>E. Keterbacaan Bahasa Lugas dan Dukungan Disabilitas Kognitif</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan struktur kalimat, petunjuk aksi, serta konsistensi tata letak demi pemahaman yang cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kejelasan bahasa dan konsistensi pola bantuan (WCAG 2.2 SC 3.2.6 Consistent Help).</p>
  <h4>Poin bahasan</h4>
  <p>Keterbacaan kalimat singkat dan aktif; hindari idiom ambigu atau singkatan tanpa penjelasan (SC 3.1.4); konsistensi penempatan tombol bantuan/chat (SC 3.2.6); meminimalkan gangguan berkedip/pop-up tak terduga (Horton &amp; Quesenbery, 2014; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SC 3.2.6 Consistent Help</code> (Level A) = mekanisme bantuan (kontak, chat, FAQ) harus muncul di urutan posisi yang konsisten antar-halaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa kognitif: (1) pecah instruksi panjang menjadi langkah bernomor singkat; (2) jelaskan singkatan teknis saat pertama muncul (misal NIK = Nomor Induk Kependudukan); (3) letakkan tautan bantuan di posisi header atau footer yang konsisten di setiap halaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesan kesalahan 'Terjadi kegagalan autentikasi klien (ERR_403)' membingungkan; ubah menjadi 'Kata sandi salah. Silakan coba lagi atau pilih Lupa Kata Sandi.' Latihan: tulis ulang 3 pesan sistem teknis menjadi bahasa Indonesia lugas yang ramah bagi semua pengguna.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode penyusunan copywriting pemasaran merek.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum masuk ke formulir dan pesan error aksesibel pada Bab 8 (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus atau memindahkan posisi tombol Bantuan ke tempat acak di setiap halaman yang berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Formulir Aksesibel, Label, Validasi, dan Pencegahan Kesalahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi teknis formulir yang ramah bagi pengguna pembaca layar dan keyboard, mulai dari asosiasi label eksplisit hingga pengumuman kesalahan dan pencegahan data hilang.</p>

  <details>
  <summary><h3>A. Asosiasi Label Eksplisit, Placeholder, dan Instruksi Format</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan setiap kolom input dengan label permanen yang selalu dapat dibaca oleh manusia maupun teknologi bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan pasangan <code>&lt;label for=&quot;id&quot;&gt;</code>, <code>&lt;input id=&quot;...&quot;&gt;</code>, serta <code>aria-describedby</code> untuk petunjuk format.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa <code>placeholder</code> bukan pengganti label (hilang saat mengetik dan kontras sering gagal); teknik label eksplisit memperbesar area klik untuk pengguna motorik; menghubungkan format isian melalui <code>aria-describedby</code> (Horton &amp; Quesenbery, 2014; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>&lt;label for=&quot;nik&quot;&gt;</code> terhubung ke <code>&lt;input id=&quot;nik&quot;&gt;</code> sehingga mengklik teks label langsung memindahkan fokus ke dalam kotak isian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur baku satu field: (1) <code>&lt;label&gt;</code> singkat tepat di atas input; (2) instruksi format singkat (misal '16 digit angka') dengan <code>id</code> unik; (3) input membawa <code>aria-describedby</code> menuju <code>id</code> instruksi tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kolom tanggal lahir dengan label 'Tanggal Lahir', teks bantuan <code>id=&quot;hint-tgl&quot;</code> berisi 'Contoh: 17-08-1995', dan atribut <code>aria-describedby=&quot;hint-tgl&quot;</code> membuat NVDA mengucapkan 'Tanggal Lahir, edit, Contoh: 17-08-1995'. Latihan: tulis struktur HTML lengkap untuk satu field input nomor rekening bank dengan teks bantuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estetika spasi visual atau grid kolom formulir (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan <em>Accessible Name</em> Bab 6.C ke validasi formulir Subbab 8.C (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai atribut <code>id</code> pada dua kolom input berbeda di satu halaman sehingga klik pada label melompat ke field yang salah.</p>
  </details>

  <details>
  <summary><h3>B. Pengelompokan Radio, Checkbox, dan Autocomplete (SC 1.3.5)</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan konteks grup pertanyaan pada pilihan ganda dan membantu pengisian otomatis bagi pengguna motorik/kognitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membungkus grup pilihan menggunakan <code>&lt;fieldset&gt;</code> + <code>&lt;legend&gt;</code> dan memasang atribut <code>autocomplete</code> standar.</p>
  <h4>Poin bahasan</h4>
  <p>Peran <code>&lt;fieldset&gt;</code> dan <code>&lt;legend&gt;</code> agar pembaca layar membacakan pertanyaan utama sebelum opsi ('Metode Pembayaran, Transfer Bank, tombol radio'); penggunaan token <code>autocomplete</code> HTML (misal <code>name, email, tel, street-address</code>) untuk memenuhi SC 1.3.5 Identify Input Purpose (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>&lt;legend&gt;</code> = judul resmi bagi sekelompok kontrol input di dalam satu <code>&lt;fieldset&gt;</code>; <code>autocomplete</code> = metadata tujuan data pribadi standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pengelompokan: (1) setiap grup radio atau checkbox ≥ 2 opsi wajib dibungkus <code>&lt;fieldset&gt;</code> + <code>&lt;legend&gt;</code>; (2) tambahkan atribut <code>autocomplete</code> relevan pada field profil pribadi, alamat, dan pembayaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa <code>&lt;fieldset&gt;</code>, saat pengguna menekan Tab ke opsi 'Ya' dan 'Tidak', pembaca layar hanya menyebutkan 'Ya, radio' tanpa menginformasikan apakah pertanyaan itu menyangkut 'Setuju syarat?' atau 'Berlangganan promosi?'. Latihan: rancang kode HTML grup radio 'Pilih Pengiriman' (Reguler, Ekspres, Ambil di Toko) yang lengkap dengan <code>&lt;legend&gt;</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perlindungan privasi database saat menyimpan data profil.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung efisiensi pengguna disabilitas kognitif pada Subbab 7.E (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>&lt;h3&gt;</code> atau <code>&lt;p&gt;</code> biasa di atas grup radio alih-alih <code>&lt;legend&gt;</code> di dalam <code>&lt;fieldset&gt;</code>.</p>
  </details>

  <details>
  <summary><h3>C. Validasi, Pesan Error Jelas, dan Ringkasan Kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Memandu pengguna memperbaiki kesalahan pengisian tanpa kebingungan atau pencarian manual yang melelahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan <code>aria-invalid=&quot;true&quot;</code>, pesan error terhubung via <code>aria-describedby</code>, dan ringkasan kesalahan berfokus di atas formulir.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria SC 3.3.1 Error Identification (jelaskan masalah dalam teks) dan SC 3.3.3 Error Suggestion (berikan saran koreksi); kapan memakai ringkasan error (<em>error summary</em>) di atas formulir yang menerima fokus otomatis saat submit gagal (Horton &amp; Quesenbery, 2014; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>aria-invalid=&quot;true&quot;</code> = memberi tahu AT bahwa isi kolom saat ini belum valid; <em>error summary</em> = daftar tautan yang langsung melompatkan fokus ke setiap field bermasalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengiriman formulir gagal: (1) jangan mengosongkan data valid yang sudah diketik pengguna; (2) tampilkan ringkasan kesalahan ber-<code>tabindex=&quot;-1&quot;</code> di atas formulir dan pindahkan fokus ke sana; (3) tandai tiap field bermasalah dengan <code>aria-invalid=&quot;true&quot;</code> + tautan pesan jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila 2 field salah saat submit, ringkasan atas berbunyi 'Terdapat 2 kesalahan pada formulir:' dengan tautan 'Format email belum benar' yang langsung memindahkan fokus ke input email saat diklik. Latihan: susun urutan atribut untuk input kata sandi yang gagal memenuhi syarat minimal 8 karakter.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup validasi keamanan sanitasi backend atau aturan regex kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan <em>live region</em> Bab 6.D untuk validasi seketika (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memberi garis merah pada border input saat validasi gagal tanpa teks penjelasan atau penanda <code>aria-invalid</code>.</p>
  </details>

  <details>
  <summary><h3>D. Pencegahan Kesalahan Kritis dan Pengisian Ulang (SC 3.3.4 &amp; 3.3.7)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pengguna dari transaksi finansial/penghapusan data yang tidak disengaja serta mengurangi beban mengetik ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur konfirmasi aman untuk aksi sensitif dan menerapkan prinsip <em>Redundant Entry</em> WCAG 2.2.</p>
  <h4>Poin bahasan</h4>
  <p>SC 3.3.4 Error Prevention untuk hukum, finansial, dan data (opsi <em>reversible</em>, <em>checked</em>, atau <em>confirmed</em>); kriteria baru WCAG 2.2 SC 3.3.7 Redundant Entry (jangan paksa pengguna mengetik ulang data yang sudah diberikan pada proses yang sama) (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SC 3.3.7</code> (Level A) = informasi yang sudah diisi di langkah sebelumnya harus terisi otomatis atau dapat dipilih kembali (misal checkbox 'Alamat penagihan sama dengan alamat pengiriman').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencegahan: (1) sebelum transaksi finansial atau hapus akun, tampilkan halaman ringkasan atau dialog konfirmasi untuk ditinjau; (2) beri opsi batal/ubah; (3) otomatis isi ulang kolom alamat atau nomor kontak dari langkah sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Formulir pemesanan tiket yang meminta penumpang mengisi nama dan email ulang pada langkah pembayaran melanggar SC 3.3.7; sediakan prefills otomatis atau tombol 'Gunakan data pemesan'. Latihan: sebutkan 3 mekanisme berbeda yang memenuhi SC 3.3.4 untuk transaksi transfer bank.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema enkripsi pembayaran atau OTP perbankan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi kelelahan motorik dan kognitif pengguna (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan tombol 'Hapus Permanen' langsung tanpa konfirmasi atau jendela pemulihan (<em>undo</em>).</p>
  </details>

  <details>
  <summary><h3>E. Status Wajib Diisi (Required) dan Tombol Kirim Nonaktif</h3></summary>
  <p><strong>Catatan:</strong> Mengkomunikasikan syarat pengisian secara tegas dan menghindari kebuntuan tombol submit yang dibekukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai kolom wajib secara aksesibel dan menimbang risiko UX/a11y penggunaan tombol <em>disabled</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan tanda bintang dengan legenda jelas + atribut <code>required</code> atau <code>aria-required=&quot;true&quot;</code>; mengapa tombol submit <code>disabled</code> sering membingungkan pengguna pembaca layar (tidak bisa di-Tab dan tanpa pesan alasan kekurangan) (Pickering, 2019; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>required</code> = validasi native HTML5 yang menghentikan submit jika kosong; <code>aria-required=&quot;true&quot;</code> = pengumuman wajib bagi AT ketika tim memakai validasi kustom JavaScript.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain aman: (1) tulis legenda di atas formulir jika memakai tanda bintang, atau tandai hanya field opsional bila mayoritas wajib; (2) biarkan tombol Kirim tetap aktif dan tampilkan pesan error spesifik bila ada syarat belum lengkap daripada membekukannya tanpa petunjuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pengguna lupa mencentang 'Setuju Kebijakan Privasi', tombol 'Daftar' yang tetap aktif lalu menampilkan peringatan 'Harap centang persetujuan kebijakan privasi' jauh lebih ramah daripada tombol abu-abu mati yang diam saja. Latihan: bandingkan kelebihan dan kekurangan menandai field opsional vs wajib pada formulir 8 kolom dengan 7 kolom wajib.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain visual warna tombol nonaktif (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 sebelum masuk ke pola widget kompleks WAI-ARIA APG pada Bab 9 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai warna merah pucat pada tanda bintang <code>*</code> tanpa penjelasan teks arti bintang tersebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel Data dan Pola Widget Interaktif WAI-ARIA APG</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan pola resmi WAI-ARIA Authoring Practices Guide (APG) pada tabel data, modal dialog, tab, akordeon, combobox, dan menu dropdown.</p>

  <details>
  <summary><h3>A. Tabel Data Semantik: caption, thead, tbody, th, dan scope</h3></summary>
  <p><strong>Catatan:</strong> Memungkinkan pengguna pembaca layar mendengar judul kolom dan baris setiap kali berpindah sel data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun struktur tabel data HTML semantik lengkap untuk tabel sederhana maupun tabel dua sumbu.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen wajib: <code>&lt;caption&gt;</code> (judul tabel), <code>&lt;thead&gt;/&lt;tbody&gt;</code>, <code>&lt;th scope=&quot;col&quot;&gt;</code> (judul kolom), dan <code>&lt;th scope=&quot;row&quot;&gt;</code> (judul baris); kapan memakai <code>id/headers</code> untuk tabel kompleks bersarang; larangan memakai tabel untuk tata letak halaman (W3C, 2023b; Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>scope=&quot;col&quot;</code> = header berlaku untuk kolom di bawahnya; <code>scope=&quot;row&quot;</code> = header berlaku untuk sel baris di sebelah kanannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi tabel: (1) pastikan setiap kolom data memiliki <code>&lt;th scope=&quot;col&quot;&gt;</code>; (2) beri <code>&lt;caption&gt;</code> yang menjelaskan isi tabel; (3) uji navigasi sel demi sel dengan pembaca layar (<code>Ctrl+Alt+Panah</code> pada NVDA).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel jadwal kereta, ketika pengguna bergerak ke sel harga baris 'Bandung', NVDA akan membacakan 'Harga, Bandung, Rp150.000' secara jelas berkat <code>scope=&quot;col&quot;</code> dan <code>scope=&quot;row&quot;</code>. Latihan: tulis struktur HTML tabel 3 baris perbandingan paket langganan lengkap dengan <code>caption</code> dan <code>scope</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gaya visual zebra striping atau angka tabular UI (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alternatif data untuk grafik di Bab 4.D (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun tabel memakai deretan <code>&lt;div class=&quot;row&quot;&gt;</code> atau memakai <code>&lt;td&gt;</code> tebal sebagai pengganti <code>&lt;th&gt;</code>.</p>
  </details>

  <details>
  <summary><h3>B. Modal Dialog dan Alert Dialog Aksesibel</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semantik <code>role=&quot;dialog&quot;</code> atau elemen <code>&lt;dialog&gt;</code> native dengan manajemen fokus penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara <code>dialog</code> (informatif/form) dan <code>alertdialog</code> (konfirmasi kritis) serta merakit perilaku keyboardnya.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan elemen native <code>&lt;dialog&gt;</code> dengan metode <code>.showModal()</code>; atribut <code>aria-modal=&quot;true&quot;</code>, <code>aria-labelledby</code> menuju judul modal; perbedaan <code>role=&quot;dialog&quot;</code> vs <code>role=&quot;alertdialog&quot;</code>; 4 langkah manajemen fokus modal (W3C, 2023b; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>alertdialog</code> = modal interupsi yang menuntut respons segera (misal konfirmasi hapus permanen) dan mengarahkan pembaca layar membaca judul serta pesan ringkasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur komponen modal: (1) pakai <code>&lt;dialog&gt;</code> native bila didukung; (2) hubungkan judul ke <code>aria-labelledby</code>; (3) jadikan tombol <code>Esc</code> selalu menutup dialog; (4) kembalikan fokus ke tombol pembuka setelah tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dialog 'Hapus Akun?' memakai <code>role=&quot;alertdialog&quot;</code> dengan fokus awal ditempatkan pada tombol 'Batal' agar pengguna keyboard tidak tidak sengaja menekan Enter lalu menghapus akunnya. Latihan: susun daftar periksa 5 poin pengujian aksesibilitas untuk modal dialog.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup gaya transisi animasi pembukaan dialog.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan pencegahan jebakan fokus dari Bab 5.D (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dialog hanya berupa lapisan absolut tanpa <code>aria-labelledby</code>, tanpa dukungan tombol Esc, dan tanpa pengembalian fokus.</p>
  </details>

  <details>
  <summary><h3>C. Pola Akordeon dan Disclosure (Show/Hide)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur pengungkapan konten bertingkat agar jelas status terbuka/tertutupnya dan ramah bagi navigasi heading.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun widget <em>disclosure</em> dan akordeon memakai elemen lipat HTML5 (<em>details</em> dan <em>summary</em>) atau pola tombol + <code>aria-expanded</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan native elemen lipat HTML5 (<em>details</em> dan <em>summary</em>) untuk konten sederhana; pola APG akordeon: tombol di dalam heading (<code>&lt;h3&gt;&lt;button aria-expanded=&quot;false&quot; aria-controls=&quot;panel1&quot;&gt;</code>); keyboard Enter/Space membuka/menutup panel (Pickering, 2019; W3C, 2023b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>aria-controls</code> = atribut opsional/penghubung yang merujuk ID panel konten yang dikendalikan oleh tombol pemicu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist akordeon: (1) selalu bungkus pemicu di dalam <code>&lt;button&gt;</code> asli; (2) sinkronkan nilai <code>aria-expanded</code> dengan kondisi visual; (3) sembunyikan isi panel tertutup dengan <code>hidden</code> atau <code>display: none</code> agar fokus Tab melewatinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada halaman FAQ layanan publik, menempatkan <code>&lt;button&gt;</code> di dalam <code>&lt;h3&gt;</code> memungkinkan pengguna pembaca layar melompat antar-pertanyaan dengan tombol pintas heading <code>H</code> sekaligus langsung membuka jawabannya dengan <code>Enter</code>. Latihan: bandingkan kapan cukup memakai elemen lipat HTML5 (<em>details</em>) native vs akordeon ARIA kustom.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik animasi tinggi panel CSS grid-template-rows.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur heading Bab 3.B dan atribut state Bab 6.B (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>&lt;div onClick&gt;</code> dengan ikon panah putar sebagai header akordeon sehingga mustahil dioperasikan lewat keyboard.</p>
  </details>

  <details>
  <summary><h3>D. Pola Tabs (Tabbed Interfaces) dan Panel Konten</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan peran <code>tablist</code>, <code>tab</code>, dan <code>tabpanel</code> lengkap dengan navigasi tombol panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun antarmuka Tab yang mengikuti pola resmi APG sehingga status panel aktif diumumkan secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga peran inti: <code>role=&quot;tablist&quot;</code> (wadah dengan <code>aria-label</code>), <code>role=&quot;tab&quot;</code> (tombol dengan <code>aria-selected=&quot;true/false&quot;</code> dan <code>aria-controls</code>), dan <code>role=&quot;tabpanel&quot;</code> (wadah isi dengan <code>aria-labelledby</code>); pola <em>roving tabindex</em> panah kiri/kanan (W3C, 2023b; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>aria-selected</code> = penanda tab aktif (eksklusif untuk <code>role=&quot;tab&quot;</code>, <code>option</code>, dll.); <code>automatic activation</code> (berpindah saat panah ditekan) vs <code>manual activation</code> (berpindah saat Enter/Space ditekan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengujian Tab: (1) pastikan tombol <code>Tab</code> masuk ke tab aktif satu kali lalu langsung menuju isi <code>tabpanel</code> aktif; (2) tekan Panah Kanan/Kiri untuk berpindah antar-judul tab; (3) pastikan panel tidak aktif disembunyikan dengan <code>hidden</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila panel membutuhkan pemuatan jaringan lambat, gunakan aktivasi manual (panah memindahkan fokus ke judul tab, Enter baru memuat panel) agar tidak memicu request berlebihan saat pengguna sekadar menelusuri daftar tab. Latihan: tuliskan 6 pasangan atribut penghubung antara dua tab ('Profil', 'Keamanan') dan dua panelnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas router URL berbasis hash untuk tab.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik <em>roving tabindex</em> Bab 5.E (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>role=&quot;tab&quot;</code> untuk tautan navigasi halaman penuh yang berpindah URL (seharusnya tetap <code>&lt;nav&gt;&lt;a&gt;</code>).</p>
  </details>

  <details>
  <summary><h3>E. Pola Menu Dropdown, Combobox, dan Tooltip Aksesibel</h3></summary>
  <p><strong>Catatan:</strong> Menangani komponen pilihan pencarian cepat dan info tambahan tanpa mengorbankan orientasi pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan tombol aksi menu vs <code>&lt;select&gt;</code>, fungsi <code>combobox</code> dengan <code>aria-expanded</code>, dan 3 syarat tooltip WCAG.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <em>disclosure navigation menu</em> (daftar tautan) vs <em>application menu</em> (<code>role=&quot;menu&quot;</code> khusus perintah aksi seperti aplikasi desktop); pola <em>combobox</em> pencarian otomatis (<code>aria-autocomplete</code>, <code>aria-activedescendant</code>); tiga syarat SC 1.4.13 untuk <em>tooltip</em> (<em>dismissible, hoverable, persistent</em>) (W3C, 2023b; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SC 1.4.13 Content on Hover or Focus</code> = tooltip harus bisa ditutup via <code>Esc</code> (<em>dismissible</em>), kursor boleh pindah ke atas tooltip tanpa menutupnya (<em>hoverable</em>), dan tidak hilang sendiri sampai pengguna menutup/memindah fokus (<em>persistent</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan komponen: (1) untuk dropdown navigasi situs biasa, cukup pakai daftar <code>&lt;ul&gt;&lt;a&gt;</code> di dalam <code>&lt;nav&gt;</code> dengan tombol pembuka ber-<code>aria-expanded</code>; (2) jangan memakai <code>role=&quot;menu&quot;</code> sembarangan untuk navigasi web; (3) pada input autocomplete, umumkan jumlah hasil lewat <em>live region</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kotak pencarian stasiun kereta api memakai <code>role=&quot;combobox&quot;</code> dan mengumumkan '5 stasiun ditemukan, gunakan panah atas dan bawah untuk memilih' melalui <em>live region</em> <code>polite</code>. Latihan: sebutkan mengapa <code>&lt;select&gt;</code> native masih lebih aman daripada dropdown kustom untuk daftar pilihan sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pustaka komponen Headless UI atau Radix UI tertentu secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar ke fondasi arsitektur pembaca layar pada Bab 10 (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan tooltip informasi penting yang otomatis menghilang dalam 2 detik sehingga tidak sempat dibaca pengguna.</p>
  </details>

  <details>
  <summary><h3>F. Pola Karusel, Notifikasi Toast, dan Infinite Scroll</h3></summary>
  <p><strong>Catatan:</strong> Menjinakkan pola antarmuka web modern yang paling sering membingungkan pengguna keyboard dan pembaca layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat karusel dengan kontrol jeda, toast berbasis <em>live region</em>, dan alternatif aksesibel untuk <em>infinite scroll</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur karusel APG (<code>aria-roledescription=&quot;carousel&quot;</code>, tombol Sebelumnya/Berikutnya, tombol Jeda/Putar); toast tidak pernah mencuri fokus; masalah <em>infinite scroll</em> yang mengunci footer di luar jangkauan dan solusinya (tombol 'Muat Lebih Banyak') (W3C, 2023b; WebAIM, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Footer trap</em> = kondisi ketika konten baru terus dimuat saat pengguna menggulir ke bawah sehingga tautan di footer (misal Kontak, Kebijakan Privasi) nyaris mustahil dicapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbaikan modern: (1) ganti <em>infinite scroll</em> otomatis pada daftar utama dengan paginasi atau tombol eksplisit 'Muat 10 item lagi'; (2) setelah memuat item baru, pindahkan fokus ke item pertama yang baru dimuat; (3) hentikan rotasi otomatis karusel saat pengguna mengarahkan fokus ke dalamnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aplikasi berita yang memindahkan pengguna dari artikel ke tombol 'Muat Berita Lainnya' memungkinkan pembaca layar selalu mencapai tautan Kontak Redaksi di footer dengan mudah. Latihan: identifikasi 3 kelemahan aksesibilitas pada karusel otomatis yang tidak memiliki tombol kontrol jeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manajemen cache paginasi API di sisi klien.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan <em>live region</em> (Bab 6.D) dan kontrol animasi (Bab 4.F) (W3C, 2023b).</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan fokus keyboard ke toast notifikasi sementara di pojok layar lalu membiarkan fokus hilang ke udara saat toast tertutup otomatis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Arsitektur dan Ekosistem Pembaca Layar (Screen Reader)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara kerja pembaca layar, perbedaan mode baca versus mode interaksi, serta peta penggunaan perangkat lunak pembaca layar di tingkat global dan Asia berdasarkan data survei WebAIM #10.</p>

  <details>
  <summary><h3>A. Cara Kerja Pembaca Layar dan Sinkronisasi Browser</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana pembaca layar berkomunikasi dengan mesin browser melalui API sistem operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pasangan browser–pembaca layar yang direkomendasikan agar hasil pengujian tidak bias.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai komunikasi DOM → Accessibility Tree → API OS (UI Automation Windows, NSAccessibility macOS, Accessibility Service Android) → Speech/Braille Engine; mengapa tiap pembaca layar punya kompatibilitas terbaik dengan peramban tertentu (WebAIM, 2024; W3C, 2023a).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Pasangan baku</code> = NVDA + Chrome/Firefox (Windows), JAWS + Chrome/Edge (Windows), VoiceOver + Safari (macOS/iOS), TalkBack + Chrome (Android).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur persiapan uji: (1) pastikan pembaca layar dijalankan pada browser pasangannya yang direkomendasikan; (2) periksa bahasa sintesis suara (TTS) Indonesia sudah terpasang; (3) siapkan tampilan teks ucapan (<em>Speech Viewer</em>) bila menguji secara visual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menguji VoiceOver di Google Chrome pada macOS sering memunculkan bug palsu yang tidak terjadi pada Safari; karena itu kombinasi VoiceOver + Safari wajib menjadi tolok ukur di ekosistem Apple. Latihan: sebutkan 3 pasangan browser–pembaca layar utama yang direkomendasikan untuk pengujian aplikasi web.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengembangan driver perangkat lunak sintesis suara (TTS) tingkat rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep <em>Accessibility Tree</em> dari Bab 3.A (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sebuah situs 'rusak di pembaca layar' setelah hanya mengujinya sekali dengan pasangan browser yang tidak didukung.</p>
  </details>

  <details>
  <summary><h3>B. Mode Jelajah (Browse Mode) vs Mode Fokus (Forms Mode)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan tombol huruf seperti H dan K dapat dipakai untuk bernavigasi sekaligus mengetik di dalam formulir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perilaku pintasan keyboard pada <em>Browse/Virtual Cursor Mode</em> versus <em>Focus/Forms Mode</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <em>Browse Mode</em> (membaca teks statis, tombol <code>H</code> lompat heading, <code>K</code> lompat tautan, <code>F</code> lompat formulir) dengan <em>Focus Mode</em> (seluruh ketikan diteruskan langsung ke elemen input atau widget aplikasi); sinyal bunyi klik saat NVDA berganti mode (WebAIM, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Virtual cursor</em> = kursor pembacaan terpisah yang dimiliki pembaca layar untuk menelusuri seluruh teks halaman, bukan hanya elemen yang dapat di-Tab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur navigasi: (1) gunakan tombol panah Atas/Bawah untuk membaca baris demi baris pada <em>Browse Mode</em>; (2) ketika fokus masuk ke <code>&lt;input&gt;</code>, pembaca layar otomatis berpindah ke <em>Focus Mode</em>; (3) tekan <code>Esc</code> atau <code>NVDA+Space</code> untuk berpindah manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengguna widget <code>role=&quot;application&quot;</code> secara keliru memaksa NVDA masuk <em>Focus Mode</em> penuh sehingga seluruh pintasan navigasi heading dan daftar tautan pengguna mendadak mati. Latihan: jelaskan perbedaan antara menekan tombol <code>Tab</code> versus menekan tombol <code>Panah Bawah</code> saat menggunakan NVDA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail pemetaan skrip add-on NVDA kustom.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar operasional untuk pengujian NVDA/JAWS di Bab 11 (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>role=&quot;application&quot;</code> pada seluruh pembungkus halaman web hanya karena ingin menangkap satu tombol panah.</p>
  </details>

  <details>
  <summary><h3>C. Peta Pasar Screen Reader Global dan Kawasan Asia</h3></summary>
  <p><strong>Catatan:</strong> Memilih prioritas alat pengujian berdasarkan bukti empiris pengguna nyata, bukan asumsi lokal semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan statistik penggunaan pembaca layar WebAIM #10 untuk menentukan prioritas cakupan uji di Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Data WebAIM Survey #10 (Desember 2023–Januari 2024, <code>n = 1.539</code>): penggunaan utama desktop global adalah JAWS (<code>40,5%</code>), NVDA (<code>37,7%</code>), dan VoiceOver (<code>9,7%</code>); secara keseluruhan paling sering dipakai NVDA (<code>65,6%</code>) mengungguli JAWS (<code>60,5%</code>); di kawasan Asia, NVDA mendominasi jauh (<code>70,8%</code> vs JAWS <code>22,9%</code>); tingkat kepuasan tinggi: NVDA <code>97,6%</code>, JAWS <code>95,6%</code>, VoiceOver <code>92,4%</code>, Narrator <code>88,9%</code> (WebAIM, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>NVDA</code> (<em>NonVisual Desktop Access</em>) = pembaca layar gratis dan sumber terbuka untuk Windows yang sangat populer di negara berkembang dan Asia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi alokasi pengujian tim di Indonesia: (1) prioritaskan NVDA + Chrome/Firefox di Windows sebagai uji desktop wajib; (2) tambahkan TalkBack di Android (dominan ponsel lokal) dan VoiceOver di iOS; (3) lengkapi dengan JAWS atau VoiceOver macOS bila melayani pengguna enterprise/global.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena pangsa NVDA di Asia mencapai <code>70,8%</code> (lebih dari tiga kali lipat JAWS yang <code>22,9%</code>), tim layanan publik Indonesia wajib memastikan seluruh formulir online lolos uji di NVDA sebelum rilis. Latihan: berdasarkan data tersebut, urutkan 3 kombinasi perangkat uji paling penting untuk aplikasi mobile-web pemerintah Indonesia.</p>
  <h4>Batas Cakupan</h4>
  <p>Survei WebAIM bersifat non-terkendali (<em>convenience sample</em>) sehingga digunakan sebagai indikator tren kuat, bukan sensus resmi populasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi justifikasi pemilihan alat uji manual pada Bab 11–12 dan Bab 15 (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji VoiceOver di MacBook milik tim desain lalu mengabaikan NVDA dan TalkBack yang dipakai mayoritas pengguna.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan Bicara, Verbosity, dan Pembacaan Tanda Baca</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana pengguna berpengalaman mempercepat pembacaan halaman dan mengabaikan informasi redundan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis label yang ringkas, menaruh kata kunci penting di awal, dan menghindari dekorasi teks yang dibaca berisik.</p>
  <h4>Poin bahasan</h4>
  <p>Kebiasaan pengguna mahir (63% pengguna dengan disabilitas menilai dirinya <em>Advanced</em> pada WebAIM, 2024) yang memakai kecepatan bicara tinggi; masalah emoji berulang, simbol ASCII dekoratif (garis pemisah dekoratif berulang), dan singkatan tidak baku; perbedaan tingkat <em>verbosity</em> (ringkas vs lengkap).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Front-loading</em> = menaruh kata paling bermakna di awal teks tautan/label (misal 'Unduh Panduan Pajak' dibanding 'Klik tautan ini untuk mengunduh Panduan Pajak').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penulisan ramah TTS: (1) hindari deretan tanda baca dekoratif dan emoji beruntun (dibaca satu per satu secara lengkap!); (2) letakkan pembeda unik di depan pada daftar tautan berulang; (3) uji cara pembaca layar mengeja singkatan dan format angka Rupiah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Teks 'Promo 🔥🔥🔥!!!' akan dibacakan 'Promo api api api tanda seru tanda seru tanda seru', membuang waktu pengguna pembaca layar. Memakai satu emoji dekoratif yang disembunyikan dengan <code>aria-hidden=&quot;true&quot;</code> membuat pengalaman jauh lebih tenang. Latihan: perbaiki 3 kalimat promosi penuh simbol agar nyaman dibacakan pembaca layar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas linguistik fonetik otomatis di balik mesin TTS.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik penulisan label pada Bab 4 dan Bab 6.C (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis label 10 tautan di beranda dengan kata identik 'Baca Selengkapnya' tanpa konteks unik.</p>
  </details>

  <details>
  <summary><h3>E. Tampilan Braille Segar (Refreshable Braille Display) dan Magnifier</h3></summary>
  <p><strong>Catatan:</strong> Memastikan antarmuka juga tetap efisien bagi pengguna tuli-buta dan pengguna <em>low vision</em> yang memperbesar layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertimbangkan keterbatasan lebar sel Braille serta jarak pandang <em>screen magnifier</em> dalam tata letak pesan.</p>
  <h4>Poin bahasan</h4>
  <p>Tren penggunaan tampilan Braille: <code>38%</code> pada responden penyandang disabilitas WebAIM #10 (naik dari <code>33,3%</code> di 2017 dan <code>27,7%</code> di 2012; <code>54,2%</code> di pengguna VoiceOver, <code>42,4%</code> NVDA, <code>35,1%</code> JAWS); cara kerja <em>screen magnifier</em> (ZoomText/macOS Zoom) yang hanya melihat potongan kecil layar pada satu waktu (WebAIM, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Refreshable Braille Display</em> = perangkat keras baris pin mekanis (biasanya 20–40 atau 80 sel karakter) yang menerjemahkan output pembaca layar ke huruf Braille rabaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ramah Braille &amp; pembesar: (1) letakkan pesan error dan notifikasi langsung di dekat kontrol pemicunya (bukan jauh di pojok atas); (2) pastikan teks berpola logis saat dilihat melalui jendela kecil 300×200 px; (3) hindari penggunaan spasi kosong untuk memisahkan teks di dalam satu baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila pesan kesalahan 'Nominal melebihi saldo' muncul di sudut kanan atas layar sementara kursor pengguna magnifier berada di tombol Transfer bawah, pengguna pembesar 400% mungkin tidak pernah melihat pesan tersebut. Latihan: identifikasi dua tata letak di aplikasi desktop yang paling menyulitkan pengguna <em>screen magnifier</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas protokol komunikasi USB/Bluetooth perangkat keras Braille.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum memasuki panduan praktis pembaca layar desktop di Bab 11 (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan label formulir di sisi paling kiri layar dan kotak inputnya di sisi paling kanan selebar 1000 px.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pengujian Praktis Pembaca Layar Desktop (NVDA, JAWS, VoiceOver)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur operasional terstruktur untuk menjalankan pengujian mandiri menggunakan pembaca layar desktop paling umum di Windows dan macOS.</p>

  <details>
  <summary><h3>A. Menyiapkan dan Menjalankan Pengujian Cepat dengan NVDA</h3></summary>
  <p><strong>Catatan:</strong> Menguasai pintasan inti NVDA di Windows agar tim produk dapat mengaudit setiap fitur sebelum rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyalakan NVDA, membuka <em>Speech Viewer</em>, dan menguji daftar heading, tautan, serta elemen formulir.</p>
  <h4>Poin bahasan</h4>
  <p>Pintasan esensial NVDA: <code>Insert+N</code> (menu), <code>Ctrl</code> (diam seketika), <code>H</code> (heading), <code>K</code> (link), <code>B</code> (button), <code>F</code> (form field), <code>D</code> (landmark), <code>T</code> (table), dan <code>Insert+F7</code> (<em>Elements List</em>) (WebAIM, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>NVDA Key</code> = tombol pengubah utama (secara default tombol <code>Insert</code>, atau <code>CapsLock</code> pada tata letak laptop).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji 10 menit: (1) jalankan NVDA bersama Firefox/Chrome dan aktifkan <em>Speech Viewer</em>; (2) buka <code>Insert+F7</code> untuk meninjau daftar heading, tautan, dan landmark; (3) jalankan satu alur utama hanya memakai keyboard sambil mendengarkan dan membaca log ucapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tab 'Tautan' di <em>Elements List</em> (<code>Insert+F7</code>) dipenuhi enam entri bertuliskan 'Klik di sini', pengguna pembaca layar kehilangan konteks tujuan masing-masing tautan. Latihan: jalankan pemeriksaan <em>Elements List</em> pada satu halaman web artikel dan catat apakah semua heading dan tautan bermakna.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan ekstensi Python khusus NVDA.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan statistik prioritas NVDA Asia pada Subbab 10.C (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji halaman sambil melihat layar dengan mata terbuka lalu mengira tombol sudah jelas padahal label teksnya tidak pernah dibacakan NVDA.</p>
  </details>

  <details>
  <summary><h3>B. Karakteristik JAWS dan Narrator pada Lingkungan Enterprise</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan perilaku halus antara NVDA, JAWS, dan Windows Narrator dalam membaca ARIA serta tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji alur kunci pada Windows Narrator (bawaan OS) serta mengenali fitur navigasi penting pada JAWS.</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan JAWS pada lingkungan korporasi/Amerika Utara (<code>55,5%</code> pengguna utama di Amerika Utara pada WebAIM, 2024); peran Narrator sebagai alat bantu gratis bawaan Windows (dipakai umum oleh <code>37,3%</code> responden); perbedaan kecil penanganan <code>aria-describedby</code> dan tabel kompleks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Virtual PC Cursor</em> = mode jelajah bawaan JAWS; <em>Scan Mode</em> = mode jelajah bawaan Windows Narrator (aktif via <code>CapsLock+Space</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek lintas alat Windows: (1) setelah lulus di NVDA, jalankan uji verifikasi cepat pada alur pembayaran/formulir utama memakai Windows Narrator (<code>Win+Ctrl+Enter</code>); (2) pastikan perbedaan suara antar-alat tidak mengubah pemahaman instruksi atau status error.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Widget combobox yang bergantung pada perilaku tidak standar dapat bekerja mulus di satu versi NVDA namun diam di JAWS atau Narrator—mengikuti pola resmi WAI-ARIA APG menjaga kompatibilitas lintas pembaca layar. Latihan: bandingkan cara mengaktifkan daftar heading pada NVDA (<code>Insert+F7</code>) dan Narrator (<code>CapsLock+F6</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi lisensi jaringan JAWS untuk institusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil pengujian Bab 11.A dengan standar enterprise Bab 15 (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan kode ARIA secara spesifik untuk menambal satu bug NVDA sehingga justru rusak di JAWS dan VoiceOver.</p>
  </details>

  <details>
  <summary><h3>C. Pengujian VoiceOver di macOS dan Safari</h3></summary>
  <p><strong>Catatan:</strong> Menguasai pintasan inti VoiceOver macOS (<code>Cmd+F5</code>) beserta <em>Rotor</em> navigasi web.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaktifkan VoiceOver di macOS, membuka <em>Web Rotor</em>, dan menelusuri elemen formulir serta tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Pintasan inti VoiceOver macOS: <code>Cmd+F5</code> (nyalakan/matikan), <code>VO = Control+Option</code>, <code>VO+Panah Kanan/Kiri</code> (baca berikutnya/sebelumnya), <code>VO+U</code> (buka <em>Web Rotor</em>), <code>VO+Space</code> (klik kontrol), dan <code>Control</code> (hentikan suara) (WebAIM, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Web Rotor</code> = menu melayang interaktif di VoiceOver (<code>VO+U</code>) yang mengelompokkan heading, tautan, kontrol formulir, landmark, dan tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji Safari: (1) aktifkan 'Press Tab to highlight each item' di pengaturan Safari agar tombol Tab menjangkau semua tautan; (2) nyalakan VoiceOver; (3) buka <code>VO+U</code> untuk memeriksa susunan landmark dan formulir; (4) uji navigasi modal dialog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Secara bawaan, Safari di macOS melewatkan tautan saat menekan tombol Tab kecuali opsi aksesibilitas keyboard diaktifkan—pengembang pemula sering salah mengira webnya rusak di macOS sebelum memeriksa pengaturan ini. Latihan: sebutkan 3 perbedaan utama antara tombol pintas VoiceOver macOS dan NVDA Windows.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi Braille fisik pada macOS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi padanan desktop bagi pengujian VoiceOver iOS di Bab 12 (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji VoiceOver di peramban selain Safari lalu melaporkan cacat kompatibilitas yang sebenarnya berasal dari dukungan browser.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat dan Memverifikasi Bug Pembaca Layar Secara Akurat</h3></summary>
  <p><strong>Catatan:</strong> Menulis laporan bug aksesibilitas yang jelas, dapat direproduksi, dan mudah diperbaiki oleh pengembang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tiket bug berisi kombinasi OS/browser/AT, langkah reproduksi, ucapan aktual, dan ucapan yang diharapkan.</p>
  <h4>Poin bahasan</h4>
  <p>Anatomi laporan bug pembaca layar berkualitas: lingkungan uji (OS, versi browser, versi AT), kondisi fokus awal, tombol yang ditekan, kutipan verbatim ucapan aktual vs yang diharapkan, kriteria WCAG yang dilanggar, serta tingkat keparahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Verbatim announcement</code> = salinan persis kalimat yang diucapkan atau ditampilkan oleh <em>Speech Viewer</em> pembaca layar (misal 'tanpa label, tombol').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Templat singkat laporan: (1) Judul ringkas + kode SC (misal '[SC 4.1.2] Tombol tutup modal tidak bernama'); (2) Lingkungan (Windows 11 + Chrome 130 + NVDA 2024); (3) Langkah reproduksi; (4) Aktual vs Diharapkan; (5) Usulan kode perbaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melaporkan 'Menu navigasi aneh di NVDA' tidak bisa ditindaklanjuti; laporan yang baik berbunyi: 'Saat menekan Tab ke tombol ikon keranjang, NVDA hanya membaca "tombol" tanpa jumlah item maupun nama aksi. Tambahkan <code>aria-label="Keranjang belanja, 2 item"</code>.' Latihan: tulis satu tiket bug lengkap untuk masalah <em>live region</em> notifikasi yang tidak terbaca.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas alur kerja manajemen proyek Jira/Linear tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke prioritisasi perbaikan audit di Bab 15.E (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melampirkan screenshot visual tanpa menyalin transkrip kalimat yang diucapkan pembaca layar.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Skenario Kritis pada Aplikasi Web Modern</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan waktu pengujian pembaca layar ke lima titik yang paling sering gagal di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi 5 skenario verifikasi kritis berdasarkan temuan hambatan terbanyak survei WebAIM #10.</p>
  <h4>Poin bahasan</h4>
  <p>Lima titik gagal teratas menurut WebAIM #10 (2024): (1) CAPTCHA, (2) widget interaktif tak terduga (menu/tab/dialog), (3) tautan/tombol tanpa nama bermakna, (4) perubahan layar mendadak, (5) ketiadaan akses keyboard dan gambar tanpa <code>alt</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Smoke test a11y</em> = rangkaian pemeriksaan singkat terhadap 5 alur berisiko tinggi sebelum setiap rilis mingguan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan uji 15 menit pra-rilis: (1) login &amp; autentikasi; (2) pencarian + filter + pengumuman jumlah hasil; (3) formulir utama + simulasi error; (4) modal dialog + pengembalian fokus; (5) konfirmasi akhir transaksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada situs e-commerce, menguji lima alur tersebut di NVDA menangkap hampir seluruh hambatan kritis (<em>blocker</em>) yang menghalangi penyelesaian transaksi pengguna tunanetra. Latihan: sesuaikan 5 skenario <em>smoke test</em> tersebut untuk aplikasi pembelajaran daring (LMS).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pengujian kegunaan langsung bersama pengguna disabilitas nyata (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum beralih ke pembaca layar mobile pada Bab 12 (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu 1 jam mengecek footer statis sambil melewatkan pengujian modal pembayaran dan formulir error.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Aksesibilitas Mobile: TalkBack (Android) dan VoiceOver (iOS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengujian dan implementasi aksesibilitas pada aplikasi seluler serta web mobile mengingat 91,3% pengguna pembaca layar mengakses layanan lewat perangkat mobile.</p>

  <details>
  <summary><h3>A. Pola Gestur Dasar TalkBack dan VoiceOver Mobile</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana navigasi geser dan ketuk ganda menggantikan tombol Tab dan Enter di layar sentuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan navigasi dasar menggunakan TalkBack di Android dan VoiceOver di iOS pada layar web maupun aplikasi native.</p>
  <h4>Poin bahasan</h4>
  <p>Data WebAIM #10: <code>91,3%</code> responden memakai pembaca layar mobile (<code>93,6%</code> pada responden penyandang disabilitas); gestur universal: geser kanan/kiri (pindah fokus item), ketuk dua kali (aktivasi), jelajah dengan sentuhan (<em>explore by touch</em>), geser 3 jari (gulir halaman) (WebAIM, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Linear swipe order</em> = urutan perpindahan fokus saat pengguna menggeser jari ke kanan di layar mobile, yang harus selaras dengan struktur visual dan logika baca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji cepat mobile: (1) aktifkan TalkBack/VoiceOver; (2) tutup atau redupkan layar (<em>screen curtain</em>) bila ingin merasakan navigasi murni audio; (3) geser kanan dari atas ke bawah layar untuk memeriksa urutan elemen dan kualitas pengumuman label.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika harga diskon dan tombol Beli pada kartu produk di layar mobile terpecah menjadi 6 pemberhentian geser terpisah, pengguna harus menggeser 30 kali hanya untuk melewati 5 kartu—menggabungkan teks deskriptif ke satu fokus kartu yang logis membuat penjelajahan jauh lebih cepat. Latihan: sebutkan 3 perbedaan utama navigasi keyboard desktop versus gestur layar sentuh mobile.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi fisik tombol volume shortcut khusus masing-masing merek ponsel.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman ekosistem mobile pada Bab 10.C (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun aplikasi web responsif tanpa pernah mengujinya dengan VoiceOver iOS atau TalkBack Android.</p>
  </details>

  <details>
  <summary><h3>B. Aksesibilitas Aplikasi Native Android (TalkBack &amp; Jetpack Compose)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan label konten, peran, dan pengelompokan yang benar untuk kontrol native Android.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan <code>contentDescription</code>, <code>importantForAccessibility</code>, dan pengelompokan container di aplikasi Android.</p>
  <h4>Poin bahasan</h4>
  <p>Atribut kunci Android Views &amp; Compose: <code>contentDescription</code> (pengganti <code>alt/aria-label</code> untuk ikon/gambar), <code>importantForAccessibility=&quot;no&quot;</code> (gambar dekoratif), <code>heading</code> semantics, dan target sentuh minimum <code>48×48 dp</code> (Horton &amp; Quesenbery, 2014; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Accessibility Scanner</code> = aplikasi resmi Google untuk mendeteksi label hilang, ukuran target kecil, dan masalah kontras pada layar aplikasi Android nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan Android: (1) jalankan Google Accessibility Scanner di ponsel uji; (2) perbaiki seluruh ikon tanpa label dan tombol lebih kecil dari <code>48×48 dp</code>; (3) verifikasi pengumuman peran dan status dengan TalkBack.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kartu riwayat transaksi Android, mengatur container baris sebagai satu kelompok semantik membuat TalkBack mengucapkan 'Transfer ke Budi, Rp250.000, Berhasil, 20 Desember 2026' dalam satu geseran bersih. Latihan: sebutkan 4 item pemeriksaan utama sebelum merilis layar baru aplikasi Android.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sintaks lengkap pemrograman Kotlin/Compose di luar atribut semantik aksesibilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan pedoman ukuran target sentuh pada Buku 13 (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis nama file ikon di dalam <code>contentDescription</code> seperti <code>ic_arrow_right_24</code> atau menambahkan kata 'button' secara manual.</p>
  </details>

  <details>
  <summary><h3>C. Aksesibilitas Aplikasi Native iOS (VoiceOver &amp; SwiftUI)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan properti <code>accessibilityLabel</code>, <code>Traits</code>, <code>Hint</code>, dan <code>Dynamic Type</code> di ekosistem Apple.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi label, nilai, petunjuk, serta traits pada kontrol iOS agar selaras dengan ekspektasi VoiceOver.</p>
  <h4>Poin bahasan</h4>
  <p>Empat properti inti Apple: <code>accessibilityLabel</code> (apa ini), <code>accessibilityValue</code> (kondisi saat ini), <code>accessibilityTraits</code> (peran seperti <code>.isButton</code>, <code>.isHeader</code>, <code>.isSelected</code>), dan <code>accessibilityHint</code> (dampak opsional saat diklik); dukungan <em>Dynamic Type</em> (Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Rotor Actions</code> = aksi kustom di VoiceOver iOS yang muncul saat pengguna menggeser atas/bawah di atas item daftar (misal 'Hapus' atau 'Sematkan').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist iOS: (1) aktifkan <code>isHeader</code> pada judul seksi agar muncul di Rotor; (2) sembunyikan ikon dekoratif dengan <code>accessibilityHidden(true)</code>; (3) uji tata letak di ukuran font <em>Larger Accessibility Sizes</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol bintang favorit di iOS diberi label 'Favorit', trait <code>.isButton</code>, dan value 'Aktif' atau 'Tidak aktif' sehingga VoiceOver langsung mengumumkan statusnya dengan jelas. Latihan: pasangkan keempat properti VoiceOver iOS untuk komponen slider pengatur volume.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail implementasi Objective-C atau SwiftUI state management.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan panduan VoiceOver desktop pada Subbab 11.C (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kalimat panjang ke dalam <code>accessibilityHint</code> untuk setiap tombol standar hingga memperlambat navigasi pengguna.</p>
  </details>

  <details>
  <summary><h3>D. Gestur Kompleks, Target Sentuh (SC 2.5.8), dan Orientasi Layar</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alternatif klik sederhana bagi aksi geser, cubit, atau goyang perangkat (<em>Motion Actuation</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kepatuhan SC 2.5.1 (<em>Pointer Gestures</em>), SC 2.5.4 (<em>Motion Actuation</em>), SC 2.5.7 (<em>Dragging</em>), dan SC 1.3.4 (<em>Orientation</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria mobile WCAG 2.1/2.2: jangan kunci layar ke potret saja kecuali esensial (SC 1.3.4); sediakan tombol alternatif untuk gestur multi-jari/cubit peta (SC 2.5.1) dan <em>swipe-to-delete</em> (SC 2.5.7); sediakan alternatif untuk goyang HP (<em>shake to undo</em>) (SC 2.5.4); ukuran target minimum <code>24×24 CSS px</code> di web (SC 2.5.8) (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Single-pointer alternative</code> = cara mengaktifkan suatu fungsi hanya dengan 1 ketukan sederhana tanpa harus menyeret, mencubit, atau menggoyangkan perangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa alternatif gestur: (1) peta interaktif wajib punya tombol <code>+</code> dan <code>−</code>; (2) item yang bisa digeser untuk dihapus wajib punya tombol 'Hapus' di dalam menu atau detail; (3) uji layar tetap berfungsi baik pada orientasi potret maupun lanskap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aplikasi pesan yang hanya menyediakan aksi 'goyang ponsel untuk membatalkan kirim' melanggar SC 2.5.4 bagi pengguna yang meletakkan ponselnya di penyangga kursi roda; tambahkan tombol 'Urungkan' di layar. Latihan: identifikasi dua gestur kompleks pada aplikasi pemesanan tiket dan rancang alternatif satu ketukannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain visual penataan ruang bawah layar (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kriteria baru WCAG 2.2 Bab 2.C ke perangkat seluler nyata (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci rotasi aplikasi ke mode potret saja dengan alasan 'lebih mudah didesain' padahal pengguna tablet sering memasang keyboard lanskap.</p>
  </details>

  <details>
  <summary><h3>E. Web Mobile, WebView, dan Perangkap Fokus di Layar Sentuh</h3></summary>
  <p><strong>Catatan:</strong> Menangani tantangan khusus halaman web yang dibuka di dalam aplikasi seluler (<em>in-app browser / WebView</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kehilangan fokus saat tombol virtual (<em>on-screen keyboard</em>) muncul serta saat modal mobile ditutup.</p>
  <h4>Poin bahasan</h4>
  <p>Dampak munculnya keyboard virtual terhadap visibilitas input dan tombol kirim (SC 2.4.11); jebakan gestur di dalam <code>WebView</code> atau peta tertanam; penanganan status pemuatan dan <em>bottom sheet</em> mobile bagi pembaca layar (WebAIM, 2024; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Virtual keyboard viewport shift</code> = penyusutan tinggi area pandang yang terjadi ketika keyboard perangkat lunak muncul di separuh bawah layar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengujian: (1) buka formulir web di Safari iOS dan Chrome Android dengan pembaca layar aktif; (2) pastikan fokus tidak tertelan ke luar layar saat modal/sheet dibuka; (3) cek bahwa tombol aksi utama tetap dapat dicapai setelah keyboard virtual tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pengguna membuka <em>bottom sheet</em> filter produk di web mobile, menyetel <code>inert</code> pada halaman belakang mencegah TalkBack terus menggeser ke kartu produk yang tertutup sheet di belakangnya. Latihan: tulis 3 skenario pengujian khusus untuk halaman checkout web yang dibuka di dalam <em>WebView</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manajemen jembatan JavaScript-ke-native (JS Bridge).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum membahas dokumen digital dan SPA pada Bab 13 (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup seluruh halaman web mobile dengan banner promosi mengambang tanpa tombol tutup yang jelas di urutan fokus awal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Aksesibilitas pada SPA, Dokumen PDF, dan Layanan Pemerintahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan nyata pada aplikasi satu halaman modern (SPA), arsip dokumen PDF publik, serta portal layanan digital pemerintahan.</p>

  <details>
  <summary><h3>A. Navigasi Rute dan Manajemen Fokus pada Single Page Application (SPA)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kelemahan utama SPA yang mengganti isi layar secara diam-diam tanpa pemberitahuan ke pembaca layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pembaruan <code>&lt;title&gt;</code>, fokus otomatis terarah, dan pengumuman rute pada setiap pergantian halaman SPA.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa navigasi halaman web tradisional otomatis dibacakan ulang oleh AT sedangkan SPA tidak; tiga elemen wajib saat rute berubah: perbarui <code>document.title</code>, pindahkan fokus ke <code>&lt;h1 tabindex=&quot;-1&quot;&gt;</code> atau <code>&lt;main&gt;</code>, dan umumkan nama halaman baru lewat <em>live region</em> <code>polite</code> (Pickering, 2019; W3C, 2023a).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Route announcement</code> = pemberitahuan singkat kepada pengguna pembaca layar ketika tampilan aplikasi berubah tanpa muat ulang penuh browser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perpindahan rute: (1) dengarkan perubahan path router; (2) ubah <code>document.title</code> menjadi 'Judul Halaman Baru — Nama Aplikasi'; (3) pindahkan fokus ke heading utama halaman baru atau umumkan lewat wadah <code>role=&quot;status&quot;</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika pengguna mengklik menu 'Riwayat Transaksi' pada aplikasi React/Vue dan fokus tetap tertinggal di sidebar tanpa perubahan suara, pengguna tunanetra mengira kliknya gagal. Menambahkan pengumuman rute menyelesaikan kebingungan seketika. Latihan: jelaskan dua risiko bila Anda memindahkan fokus secara paksa ke <code>&lt;h1&gt;</code> ketika pengguna hanya membuka filter di halaman yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pustaka router tertentu (React Router, Vue Router) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan <em>live region</em> Bab 6.D dan <code>&lt;title&gt;</code> Bab 3.E (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>focus()</code> pada elemen input pencarian yang tersembunyi di setiap perpindahan halaman.</p>
  </details>

  <details>
  <summary><h3>B. Dokumen PDF Aksesibel (Tagged PDF) dan Standar PDF/UA</h3></summary>
  <p><strong>Catatan:</strong> Menjamin pengumuman resmi, formulir negara, dan buku digital tetap dapat dibaca pembaca layar secara berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi elemen kunci <em>Tagged PDF</em> (urutan baca, tag heading, teks alternatif, metadata bahasa, bookmark).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan PDF berbasis gambar hasil pindai (tidak terbaca!) vs PDF berteks vs <em>Tagged PDF</em> berstandar <code>PDF/UA</code> (ISO 14289); penandaan struktur heading, tabel, daftar, serta teks alternatif gambar langsung dari dokumen sumber (Word/Google Docs/InDesign); pemeriksaan urutan baca (<em>reading order</em>) (Horton &amp; Quesenbery, 2014; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Tagged PDF</code> = berkas PDF yang membawa pohon struktur semantik mirip HTML (<code>H1, P, Table, L, Figure</code>) sehingga pembaca layar dapat menavigasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist ekspor PDF aksesibel: (1) gunakan gaya Heading asli di dokumen sumber; (2) isi teks alternatif pada setiap gambar; (3) set judul dokumen dan bahasa (<code>id</code>); (4) ekspor dengan opsi 'Create tagged PDF' dan bookmark aktif; (5) uji cepat pakai Adobe Read Out Loud atau NVDA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengumuman seleksi ASN atau edaran pemerintah yang diunggah sebagai hasil pindaian foto JPEG ke dalam PDF sepenuhnya bisu bagi pembaca layar—solusinya selalu terbitkan dalam format HTML web terlebih dahulu atau PDF berteks yang sudah di-tag. Latihan: daftarkan 5 langkah pengecekan sebelum mengunggah formulir PDF layanan masyarakat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyuntingan manual tag internal tingkat lanjut menggunakan Adobe Acrobat Pro Preflight.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep struktur heading dan tabel dari Bab 3 dan Bab 9 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak dokumen Word menggunakan 'Print to PDF' karena proses tersebut membuang seluruh tag semantik dan teks alternatif.</p>
  </details>

  <details>
  <summary><h3>C. Aksesibilitas Portal Layanan Publik dan E-Government</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan standar keandalan aksesibilitas untuk portal yang wajib melayani seluruh warga negara tanpa diskriminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan prioritas pada layanan kependudukan, pajak, kesehatan, dan pendidikan publik.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik pengguna layanan pemerintah yang sangat beragam (termasuk lansia, pengguna komputer sekolah/kantor lama, koneksi lambat); prioritas HTML bersih dibandingkan efek animasi berat; kewajiban menyediakan saluran alternatif luring/bantuan telepon jika ada kendala digital (UU No. 8 Tahun 2016; EN 301 549).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Universal service parity</em> = prinsip bahwa warga negara dengan disabilitas harus memperoleh kemudahan layanan setara tanpa biaya tambahan (UU No. 8 Tahun 2016, Pasal 19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritas desain portal publik: (1) pastikan informasi utama, formulir pendaftaran, dan pengumuman tersedia sebagai HTML ringan (bukan banner gambar); (2) gunakan bahasa Indonesia baku lugas; (3) sediakan nomor kontak/pusat bantuan yang jelas dan konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Formulir pendaftaran layanan kesehatan publik yang menyertakan CAPTCHA gambar miring dan batas waktu sesi 2 menit tanpa opsi perpanjangan menutup akses bagi warga tunanetra dan lansia. Latihan: evaluasi satu alur portal layanan publik dan susun 3 rekomendasi perbaikan paling mendesak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas arsitektur keamanan pusat data nasional atau SPBE secara infrastruktur.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknis Bab 2–12 dengan landasan hukum Indonesia pada Bab 17 (UU No. 8 Tahun 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai efek latar belakang video besar yang memperlambat muat halaman sekaligus menghilangkan fokus tombol daftar utama.</p>
  </details>

  <details>
  <summary><h3>D. Komponen Pihak Ketiga: Iframe, Peta Tertanam, dan Live Chat</h3></summary>
  <p><strong>Catatan:</strong> Mengelola risiko aksesibilitas yang dibawa oleh skrip eksternal seperti widget pembayaran, peta, dan obrolan pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi atribut <code>title</code> deskriptif pada <code>&lt;iframe&gt;</code> dan mengevaluasi keamanan aksesibilitas vendor.</p>
  <h4>Poin bahasan</h4>
  <p>Kewajiban <code>&lt;iframe title=&quot;...&quot;&gt;</code> yang menjelaskan isi bingkai (SC 4.1.2); risiko jebakan keyboard dari widget live chat mengambang; cara meminta dokumentasi kepatuhan (VPAT/ACR) kepada vendor sebelum integrasi (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>VPAT</code> (<em>Voluntary Product Accessibility Template</em>) = dokumen resmi laporan tingkat kepatuhan aksesibilitas suatu produk perangkat lunak vendor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi vendor pihak ketiga: (1) periksa apakah tersedia laporan VPAT/ACR terbaru; (2) jalankan uji keyboard cepat (Tab + Esc) pada demo widget; (3) pastikan widget obrolan tidak menutupi tombol CTA di zoom 400% (SC 2.4.11).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Widget peta tertanam dengan <code>&lt;iframe src=&quot;...&quot; title=&quot;Peta lokasi kantor layanan Jakarta Pusat&quot;&gt;</code> dan teks alamat lengkap di bawahnya menjamin pengguna pembaca layar tetap memperoleh alamat meskipun peta sulit dioperasikan. Latihan: tuliskan 3 pertanyaan verifikasi aksesibilitas untuk calon vendor gerbang pembayaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausul ganti rugi hukum perdata dengan pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan prinsip <em>non-interference</em> Bab 2.D (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyematkan <code>&lt;iframe&gt;</code> tanpa atribut <code>title</code> sehingga pembaca layar hanya membacakan URL kode panjang.</p>
  </details>

  <details>
  <summary><h3>E. Status Pemuatan (Skeleton/Spinner) dan Pembaruan Konten Asinkron</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan status 'sedang memuat' dan 'selesai' tanpa memicu keheningan panjang atau kebisingan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan <code>aria-busy=&quot;true&quot;</code>, teks tersembunyi (<em>visually hidden</em>), dan <em>live region</em> saat mengambil data API.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan indikator pemuatan visual (<em>spinner</em>/<em>skeleton</em>) yang sering bisu bagi AT; cara mengumumkan status mulai memuat dan selesai memuat; menjaga fokus tetap aman ketika baris data diperbarui secara asinkron (Pickering, 2019; W3C, 2023a).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>aria-busy=&quot;true&quot;</code> = memberi sinyal pada AT bahwa suatu wilayah sedang diperbarui sehingga sebaiknya menunggu sebelum membacakan isinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman komponen pemuatan: (1) beri <code>aria-busy=&quot;true&quot;</code> pada kontainer hasil selama fetch aktif; (2) umumkan 'Memuat hasil pencarian...' secara sopan bila proses lebih dari 1 detik; (3) ubah ke <code>aria-busy=&quot;false&quot;</code> dan umumkan 'Menampilkan 12 hasil' saat data siap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pengguna mengganti filter harga di lokapasar, pengumuman singkat <code>polite</code> ('14 produk cocok ditemukan') langsung mengonfirmasi bahwa klik berhasil tanpa memaksa pengguna menyisir ulang seluruh daftar. Latihan: susun urutan pengumuman status untuk proses unggah berkas KTP dari mulai hingga berhasil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi caching SWR atau React Query.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum masuk ke CAPTCHA dan autentikasi aksesibel pada Bab 14 (W3C, 2023a).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai animasi titik berputar kosong tanpa teks alternatif atau pengumuman status bagi pembaca layar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: CAPTCHA, Autentikasi Aksesibel, dan Batas Waktu Sesi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani hambatan nomor satu menurut responden WebAIM #10—yaitu CAPTCHA—serta persyaratan baru autentikasi aksesibel WCAG 2.2 SC 3.3.8 dan batas waktu sesi.</p>

  <details>
  <summary><h3>A. Mengapa CAPTCHA Visual Menjadi Hambatan Utama Pembaca Layar</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan CAPTCHA gambar buram dan teka-teki visual memblokir jutaan pengguna disabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kelemahan CAPTCHA visual dan audio klasik serta memetakan alternatif ramah aksesibilitas.</p>
  <h4>Poin bahasan</h4>
  <p>Temuan WebAIM #10 (2024): CAPTCHA adalah hambatan nomor 1 paling bermasalah bagi pengguna pembaca layar; kesulitan CAPTCHA audio bagi pengguna tuli-buta maupun gangguan pendengaran; keterbatasan pilihan lampu lalu lintas/sepeda motor bagi pengguna tunanetra dan kognitif (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SC 1.1.1 Non-text Content (CAPTCHA)</code> = bila memakai CAPTCHA, wajib menjelaskan tujuannya dalam teks dan menyediakan bentuk alternatif untuk moda indra berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi keamanan-aksesibilitas: (1) periksa apakah CAPTCHA benar-benar diperlukan pada setiap langkah atau cukup deteksi bot di sisi server; (2) bila dibutuhkan, pilih solusi berbasis analisis perilaku tanpa teka-teki atau opsi autentikasi alternatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Situs layanan yang mewajibkan pengguna memilih 3 kotak berisi 'jembatan' untuk sekadar mengunduh brosur PDF gratis memutus akses pengguna tunanetra tanpa alasan keamanan sepadan. Latihan: identifikasi dua formulir di aplikasi yang sering Anda pakai dan nilai apakah perlindungan CAPTCHA di sana memiliki alternatif non-visual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur kriptografi anti-DDoS tingkat jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan kepatuhan SC 3.3.8 pada Subbab 14.B (WebAIM, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap CAPTCHA audio berbahasa Inggris sudah menyelesaikan masalah aksesibilitas bagi seluruh pengguna Indonesia.</p>
  </details>

  <details>
  <summary><h3>B. Accessible Authentication (WCAG 2.2 SC 3.3.8 &amp; 3.3.9)</h3></summary>
  <p><strong>Catatan:</strong> Merancang alur masuk (login) yang aman sekaligus tidak memaksa tes kognitif menghafal sandi atau menyalin kode rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengimplementasikan persyaratan SC 3.3.8 (AA) agar pengelola sandi, <em>paste</em>, dan tautan ajaib (<em>magic link</em>) bekerja mulus.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria baru WCAG 2.2 SC 3.3.8 (AA): tes fungsi kognitif (menghafal sandi, memecahkan teka-teki) tidak boleh menjadi satu-satunya syarat login kecuali ada mekanisme bantu (izinkan <em>paste</em>, dukung <em>password manager</em>, <em>passkey</em>/WebAuthn, tautan email sekali pakai, atau autentikasi pihak ketiga) (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Password manager compatibility</code> = menggunakan <code>type=&quot;password&quot;</code>, <code>autocomplete=&quot;current-password&quot;</code>, dan tidak memblokir peristiwa <code>onPaste</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist login aksesibel: (1) jangan pernah memblokir fitur tempel (<em>copy-paste</em>) pada kolom sandi atau OTP; (2) dukung atribut <code>autocomplete</code> standar; (3) sediakan tombol 'Tampilkan Kata Sandi' yang aksesibel; (4) pertimbangkan dukungan <em>passkey</em>/OAuth.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memblokir <code>paste</code> pada kolom 'Konfirmasi Kata Sandi' atau memaksa pengguna memecahkan soal penjumlahan <code>14 + 27</code> saat masuk akun melanggar semangat SC 3.3.8 dan memberatkan pengguna disabilitas kognitif. Latihan: periksa satu halaman login layanan finansial terhadap 4 poin checklist di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi server OAuth2/SAML atau keamanan penyimpanan hash bcrypt.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembaruan kriteria WCAG 2.2 dari Bab 2.C (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan input 6 kotak OTP terpisah yang otomatis memindahkan fokus secara tak terduga sehingga sulit dikoreksi oleh pengguna pembaca layar.</p>
  </details>

  <details>
  <summary><h3>C. Mengelola Batas Waktu Sesi (SC 2.2.1 Timing Adjustable)</h3></summary>
  <p><strong>Catatan:</strong> Memberi waktu cukup bagi pengguna yang mengetik lambat atau membaca lewat teknologi bantu agar datanya tidak hangus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang mekanisme peringatan sebelum sesi berakhir dan opsi perpanjangan waktu yang ramah keyboard.</p>
  <h4>Poin bahasan</h4>
  <p>SC 2.2.1 Timing Adjustable (Level A): pengguna wajib bisa mematikan, menyesuaikan (minimal 10× batas awal), atau memperpanjang waktu (peringatan minimal 20 detik sebelum habis dengan satu aksi sederhana seperti menekan tombol); pengecualian acara <em>real-time</em> seperti lelang (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Session timeout warning</em> = dialog peringatan berfokus yang mengumumkan sisa waktu dan menyediakan tombol 'Perpanjang Sesi'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penanganan timeout: (1) tampilkan dialog peringatan minimal 20–60 detik sebelum sesi kedaluwarsa; (2) pastikan pengumuman terbaca via <code>role=&quot;alertdialog&quot;</code>; (3) simpan draf formulir lokal bila waktu tetap habis agar data panjang tidak lenyap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengisi formulir pengajuan beasiswa sepanjang 6 bagian, pengguna tunanetra membutuhkan waktu lebih lama; dialog 'Sesi akan berakhir dalam 60 detik. Tekan Perpanjang untuk melanjutkan.' mencegah hilangnya seluruh isian. Latihan: sebutkan 3 situasi di mana batas waktu tidak boleh dihentikan secara mutlak (pengecualian resmi SC 2.2.1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaturan token kedaluwarsa JWT di backend.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan pencegahan kesalahan Bab 8.D (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan pengguna secara otomatis ke halaman login tepat di menit ke-5 tanpa peringatan sama sekali.</p>
  </details>

  <details>
  <summary><h3>D. Autentikasi Dua Faktor (2FA / OTP) yang Ramah Semua Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Memastikan lapisan keamanan ekstra tidak mengunci pengguna dengan keterbatasan penglihatan atau motorik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang input kode OTP tunggal yang mudah ditempel serta opsi pengiriman multi-kanal.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan satu kolom input teks OTP (<code>autocomplete=&quot;one-time-code&quot; inputmode=&quot;numeric&quot;</code>) dibanding 6 kotak terpisah; dukungan tempel 6 digit sekaligus; menyediakan opsi cadangan SMS/email/aplikasi autentikator bila panggilan suara atau token fisik tidak tersedia (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>inputmode=&quot;numeric&quot;</code> = menampilkan papan ketik angka di mobile tanpa memicu bug gulir/format koma milik <code>type=&quot;number&quot;</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perancangan OTP: (1) gunakan satu <code>&lt;input type=&quot;text&quot; inputmode=&quot;numeric&quot; autocomplete=&quot;one-time-code&quot;&gt;</code>; (2) izinkan tempel (<em>paste</em>) string dengan atau tanpa spasi; (3) beri label jelas batas waktu kode berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika pengguna menerima kode OTP '482910' melalui SMS, fitur <em>autofill</em> dan dukungan tempel pada satu kolom tunggal menyelamatkan pengguna motorik dari kewajiban berpindah fokus antar-6 kotak kecil. Latihan: jelaskan mengapa <code>type=&quot;text&quot;</code> lebih baik daripada <code>type=&quot;number&quot;</code> untuk kode OTP maupun NIK.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keamanan jaringan telekomunikasi SS7 pada pengiriman SMS.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keamanan login Bab 14.B (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>type=&quot;number&quot;</code> untuk kode OTP sehingga angka nol di depan (misal <code>048219</code>) berpotensi terpotong atau berubah saat pengguna menggulir roda mouse.</p>
  </details>

  <details>
  <summary><h3>E. Alternatif Tanpa Bot-Puzzle: Rate Limiting, Honeypot, dan Passkey</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pendekatan keamanan modern yang menjaga aksesibilitas tetap utuh bagi seluruh pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan strategi pencegahan spam sisi server terhadap dampak aksesibilitasnya di sisi antarmuka.</p>
  <h4>Poin bahasan</h4>
  <p>Teknik sisi server bebas hambatan visual: <em>rate limiting</em>, <em>behavioral heuristics</em>, kolom <em>honeypot</em> (disembunyikan dengan benar termasuk <code>aria-hidden=&quot;true&quot; tabindex=&quot;-1&quot;</code>!), dan <em>passkey/WebAuthn</em> untuk login biometrik/PIN perangkat (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Honeypot field</code> = kolom jebakan tak terlihat untuk menangkap bot spam; wajib diberi <code>tabindex=&quot;-1&quot;</code>, <code>aria-hidden=&quot;true&quot;</code>, dan <code>autocomplete=&quot;off&quot;</code> agar pengguna manusia tidak ikut mengisinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi anti-spam: (1) mulai dari proteksi tak terlihat di backend (<em>rate limiting</em> dan validasi token CSRF); (2) pastikan kolom <em>honeypot</em> benar-benar tersembunyi dari pembaca layar; (3) sediakan kontak bantuan manusia bagi pengguna yang tetap terblokir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila sebuah formulir kontak memakai kolom <em>honeypot</em> tanpa <code>aria-hidden=&quot;true&quot;</code>, pengguna pembaca layar akan mengisinya sebagai field biasa lalu pengirimannya ditolak sistem sebagai bot. Latihan: sebutkan 3 lapis pertahanan anti-bot yang tidak membebani kemampuan kognitif atau visual pengguna.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail implementasi WAF atau konfigurasi firewall cloud.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum memasuki strategi audit dan pengujian sistematis pada Bab 15 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan pertanyaan trivia matematika acak di setiap formulir komentar sebagai satu-satunya proteksi spam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Audit Aksesibilitas: Pengujian Otomatis dan Manual</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun metodologi audit end-to-end dengan memadukan kecepatan alat otomatis (axe-core, Lighthouse, WAVE) dan kedalaman pemeriksaan manual manusia.</p>

  <details>
  <summary><h3>A. Batas Kemampuan Alat Audit Otomatis (Sekitar 30–40% Masalah)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari rasa aman semu dari skor 100 di alat otomatis dengan memahami apa yang tidak bisa dideteksi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kriteria WCAG yang dapat diuji otomatis vs kriteria yang mutlak membutuhkan penilaian manusia.</p>
  <h4>Poin bahasan</h4>
  <p>Kekuatan alat otomatis (deteksi <code>alt</code> hilang, kontras warna dasar, <code>id</code> duplikat, <code>label</code> input hilang, role ARIA salah ketik); kelemahan alat otomatis (apakah teks <code>alt</code> bermakna? apakah urutan Tab logis? apakah fokus terjebak di modal? apakah video punya takarir akurat?) (Horton &amp; Quesenbery, 2014; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>False positive</em> = laporan error dari alat yang sebenarnya tidak bermasalah; <em>false negative</em> = hambatan nyata yang luput tidak dilaporkan alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi pengujian hibrida: (1) jalankan alat otomatis terlebih dahulu untuk membersihkan kesalahan mekanis cepat; (2) lanjutkan dengan pengujian manual keyboard; (3) selesaikan dengan pengujian pembaca layar dan tinjauan konten visual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gambar gedung diberi <code>alt=&quot;gambar123.jpg&quot;</code> dapat lolos pemeriksaan otomatis 'atribut alt tersedia', padahal bagi pengguna tunanetra deskripsi tersebut sama sekali tidak bermakna. Latihan: kelompokkan 6 kriteria berikut ke 'bisa otomatis' atau 'wajib manual': ID duplikat, makna <em>alt text</em>, urutan heading logis, bebas jebakan keyboard, bahasa halaman valid, dan kualitas takarir video.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengembangan aturan lint ESLint kustom.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prinsip pemandu bagi Bab 15.B–15.F (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim produk telah lulus WCAG 2.2 AA hanya karena skor Lighthouse Accessibility menunjukkan angka 100.</p>
  </details>

  <details>
  <summary><h3>B. Menggunakan axe DevTools, WAVE, dan Google Lighthouse</h3></summary>
  <p><strong>Catatan:</strong> Mengoperasikan tiga alat audit browser gratis paling populer untuk pemeriksaan halaman secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan memanfaatkan fungsi spesifik axe DevTools, WAVE, dan Lighthouse sesuai tahap pengujian.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan alat: <code>axe DevTools</code> (minim <em>false positive</em>, siap integrasi CI/CD melalui <code>axe-core</code>), <code>WAVE</code> (visualisasi overlay langsung pada halaman untuk heading, landmark, dan kontras), dan <code>Lighthouse</code> (ringkasan cepat terintegrasi di Chrome DevTools).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>axe-core</code> = mesin aturan aksesibilitas sumber terbuka yang banyak dipakai pada pengujian otomatis CI/CD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur audit cepat 10 menit per halaman: (1) jalankan WAVE untuk memindai peta heading dan landmark secara visual; (2) jalankan axe DevTools untuk mendapatkan daftar isu terstruktur beserta saran kode; (3) verifikasi ulang temuan secara manual sebelum membuat tiket.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tampilan overlay WAVE, pengembang langsung melihat lompatan heading dari <code>h1</code> ke <code>h4</code> dan ikon tautan kosong langsung di posisi visualnya di layar. Latihan: pasang atau buka salah satu alat audit di atas pada halaman web kerja Anda lalu catat 3 jenis temuan yang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas langganan paket audit enterprise berbayar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan dasar audit otomatis sebelum uji manual di Subbab 15.C–15.D (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan alat audit hanya di halaman awal saat belum login sehingga halaman dasbor dan formulir inti luput dipindai.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur Pengujian Manual Lima Lapis per Halaman</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan verifikasi menyeluruh yang konsisten untuk setiap halaman atau komponen baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi alur audit manual lima lapis: struktur, keyboard, zoom/spasi, multimedia/warna, dan pembaca layar.</p>
  <h4>Poin bahasan</h4>
  <p>Lima lapis pemeriksaan sistematis: (1) Struktur HTML semantik, heading, landmark, <code>lang</code>; (2) Keyboard penuh (Tab, Enter, Space, Esc, fokus terlihat); (3) Perbesaran 200%, reflow 400% (<code>320 px</code>), text spacing; (4) Warna/kontras &amp; teks alternatif/media; (5) Uji pembaca layar (NVDA/VoiceOver/TalkBack) (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>WCAG-EM</code> = <em>Website Accessibility Conformance Evaluation Methodology</em>, kerangka resmi W3C untuk merencanakan dan melaporkan evaluasi situs web.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pelaksanaan: (1) pilih sampel halaman representatif (beranda, pencarian, detail, formulir, checkout, bantuan); (2) jalankan lima lapis pemeriksaan pada tiap sampel; (3) dokumentasikan hasil 'Lulus / Gagal / Tidak Berlaku' per kriteria sukses.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada audit halaman detail produk, lapis ke-2 (keyboard) menemukan bahwa tombol pilih ukuran baju tidak bisa dipilih dengan Enter, dan lapis ke-3 (zoom 400%) menemukan tombol Beli tertutup banner sticky—keduanya tidak terdeteksi alat otomatis. Latihan: susun daftar periksa 10 baris gabungan lima lapis untuk halaman formulir pendaftaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian kegunaan umum non-disabilitas (cakupan Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh materi teknis Bab 3 sampai Bab 14 ke dalam satu SOP audit (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati uji pada status interaktif (modal terbuka, pesan error muncul, dropdown diperluas).</p>
  </details>

  <details>
  <summary><h3>D. Integrasi Pengujian Aksesibilitas ke Pipeline CI/CD</h3></summary>
  <p><strong>Catatan:</strong> Mencegah regresi aksesibilitas baru masuk ke cabang utama kode secara otomatis pada setiap perubahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan pengecekan <code>eslint-plugin-jsx-a11y</code> dan <code>axe-core</code> (Playwright/Cypress) pada alur pengembangan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian berlapis (<em>shift-left testing</em>): saat menulis kode (linter editor), saat <em>pull request</em> (unit/E2E test otomatis dengan <code>axe-core</code>), dan audit manual sebelum rilis besar; batasan otomatis tetap membutuhkan tinjauan manusia berkala (Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Shift-left</code> = memindahkan deteksi bug aksesibilitas sedini mungkin ke tahap desain dan penulisan kode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) aktifkan aturan linter a11y pada editor dan repositori; (2) tambahkan satu skrip E2E Playwright + <code>@axe-core/playwright</code> pada halaman kritis; (3) blokir penggabungan kode jika muncul pelanggaran baru berlevel <em>critical/serious</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan linter saat pengembangan langsung memberi garis merah di bawah <code>&lt;img src=&quot;logo.png&quot;&gt;</code> yang lupa diberi atribut <code>alt</code>, menghemat waktu perbaikan di tahap QA. Latihan: jelaskan dua alasan mengapa pengujian E2E aksesibilitas saja tetap belum boleh menggantikan sesi uji pembaca layar manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks konfigurasi YAML spesifik GitHub Actions/GitLab CI.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan tata kelola mutu berkelanjutan pada Bab 18 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan pengecekan otomatis terlalu ketat pada repositori warisan tanpa rencana bertahap sehingga tim akhirnya mematikan seluruh tes.</p>
  </details>

  <details>
  <summary><h3>E. Prioritisasi dan Triage Temuan Audit (Critical hingga Minor)</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan daftar puluhan temuan agar tim segera memperbaiki hambatan yang paling melumpuhkan pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan temuan audit ke empat tingkat dampak (<em>Blocker/Critical, Serious, Moderate, Minor</em>) berdasarkan beban tugas.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks prioritas: <code>Blocker/Critical</code> (tugas inti mustahil diselesaikan: jebakan keyboard, tombol tanpa nama, CAPTCHA tanpa alternatif), <code>Serious</code> (sangat menyulitkan: kontras teks utama gagal, label formulir hilang), <code>Moderate</code> (mengurangi efisiensi: lompatan heading), <code>Minor</code> (ketidakrapian kecil: redundansi aria-label) (Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Triage dampak</em> = menilai seberapa banyak pengguna terdampak dan apakah tersedia jalan keluar alternatif di alur yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengurutan tiket: (1) selesaikan seluruh <em>Blocker</em> sebelum tanggal rilis; (2) jadwalkan perbaikan <em>Serious</em> pada sprint terdekat; (3) satukan perbaikan <em>Moderate/Minor</em> ke pemeliharaan sistem desain agar sekali diperbaiki tuntas di banyak halaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jebakan keyboard pada tombol 'Bayar' adalah prioritas <em>Critical</em> (harus segera diperbaiki hari ini), sementara urutan heading <code>h2 → h4</code> pada artikel arsip tahun 2021 adalah prioritas <em>Moderate</em>. Latihan: urutkan 4 temuan berikut dari prioritas tertinggi ke terendah: alt kosong pada gambar dekoratif salah sintaks, modal pembayaran tidak bisa ditutup tanpa mouse, lompatan heading h2-h4, dan kontras teks isi 3,2:1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis risiko hukum oleh penasihat hukum perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil pelaporan bug Subbab 11.D dengan perencanaan sprint tim (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbaiki 20 isu kecil <em>Minor</em> terlebih dahulu demi menaikkan skor angka sambil membiarkan 2 isu <em>Blocker</em> tetap aktif.</p>
  </details>

  <details>
  <summary><h3>F. Pengujian Partisipatif Bersama Pengguna Penyandang Disabilitas</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi audit teknis dengan wawasan nyata dari pengguna asli teknologi bantu di konteks lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan sesi uji aksesibilitas partisipatif yang etis, mudah diakses, dan menghasilkan temuan praktis.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa pengujian oleh desainer yang menutup mata tidak menggantikan pengguna penyandang disabilitas berpengalaman; etika kompensasi setara, formulir persetujuan aksesibel, pemilihan alat pribadi pengguna sendiri (<em>BYO AT</em>), serta jadwal istirahat memadai (Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>BYO AT</code> (<em>Bring Your Own Assistive Technology</em>) = membiarkan partisipan menggunakan perangkat, kecepatan bicara, dan pengaturan pembaca layar miliknya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah persiapan singkat: (1) kirim tautan rapat dan materi persetujuan dalam format teks aksesibel sebelum sesi; (2) izinkan partisipan memakai perangkat pribadinya; (3) fokus amati hambatan alur nyata, bukan melatih cara memakai aplikasi; (4) berikan kompensasi yang layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat diuji oleh pengguna tunanetra berpengalaman dengan NVDA, tim sering terkejut melihat bahwa cara terbaik mempercepat pengisian alamat bukan menambahkan instruksi panjang, melainkan memperbaiki urutan fokus tab dan label kota. Latihan: susun daftar 4 persiapan teknis sebelum mengundang partisipan pengguna TalkBack untuk sesi uji jarak jauh.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode analisis statistik metrik kegunaan (SUS, NPS, waktu tugas) dibahas lengkap di Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 14 menuju evaluasi produk terukur di Buku 15 (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Melibatkan partisipan penyandang disabilitas hanya sebagai 'penguji akhir' sehari sebelum peluncuran ketika desain sudah terkunci.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Desain Konten, Komunikasi Inklusif, dan Bahasa Indonesia Ramah Akses</h2></summary>
<p><strong>Catatan:</strong> Bab ini menekankan peran penulis konten (UX writer, editor, humas) dalam mewujudkan aksesibilitas melalui penulisan tautan, tanggal, singkatan, dan formulir yang lugas.</p>

  <details>
  <summary><h3>A. Penulisan Tautan Bermakna dan Pencegahan Frasa Generik</h3></summary>
  <p><strong>Catatan:</strong> Menghapus tautan kabur seperti 'klik di sini' atau 'selengkapnya' yang membingungkan di daftar tautan pembaca layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis teks tautan mandiri yang tetap jelas maknanya meskipun dibaca terpisah dari kalimat di sekitarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria SC 2.4.4 Link Purpose in Context (A) dan SC 2.4.9 Link Purpose Link Only (AAA); alasan tautan harus bermakna mandiri ketika ditelusuri melalui daftar tautan (<code>Insert+F7</code> NVDA atau Rotor VoiceOver); penandaan tautan yang membuka tab baru atau mengunduh berkas besar (misal '(PDF, 2,4 MB)') (Horton &amp; Quesenbery, 2014; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Self-describing link</em> = tautan yang menyebutkan tujuan halaman/berkas secara spesifik di dalam teks tautannya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penulisan tautan: (1) hindari 'klik di sini', 'di sini', atau 'lihat'; (2) gunakan kata benda spesifik (misal 'Unduh Panduan Pajak 2026 (PDF, 1,2 MB)'); (3) bila terdapat banyak tombol 'Detail' berulang di kartu produk, tambahkan konteks tersembunyi (<code>aria-label</code>) seperti 'Lihat detail Sepatu Lari Biru'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kalimat 'Untuk melihat jadwal kereta silakan <em>klik di sini</em>' diubah menjadi 'Lihat <em>jadwal kereta api antar-kota</em>'. Latihan: perbaiki tiga tautan kabur pada halaman berita agar bermakna saat dibaca di luar konteks paragraf.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi jangkar teks backlink SEO.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pengujian <em>Elements List</em> di Bab 11.A (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan seluruh kalimat panjang 25 kata sebagai satu tautan aktif yang melelahkan didengar pembaca layar.</p>
  </details>

  <details>
  <summary><h3>B. Format Angka, Tanggal, Mata Uang, dan Singkatan yang Jelas</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembaca layar salah melafalkan tanggal numerik, simbol mata uang, atau akronim lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih format penulisan tanggal, harga, dan singkatan yang terdengar alami saat dibacakan TTS Bahasa Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan penulisan tanggal penuh ('23 Desember 2026') vs numerik ambigu ('05/06/26'); cara TTS melafalkan singkatan tanpa spasi vs huruf kapital; menuliskan kepanjangan akronim pada kemunculan pertama (Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>TTS ambiguity</code> = salah tafsir mesin pembaca teks terhadap format singkat (misal '1/2' dibaca 'satu garis miring dua' atau '23/12' dibaca tanggal berbeda tergantung lokal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan editorial: (1) tulis nama bulan penuh atau singkat baku pada teks publik ('23 Des 2026'); (2) tulis 'Rp250.000' tanpa titik sesudah 'Rp' sesuai PUEBI/EYD V; (3) jelaskan singkatan teknis atau instansi saat pertama kali muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penulisan rentang '08.00–16.00 WIB' dengan kata penghubung alternatif 'sampai' pada layar penting (misal '08.00 sampai 16.00 WIB') jauh lebih aman dibacakan oleh seluruh mesin pembaca layar dibanding simbol tanda hubung pendek. Latihan: periksa 4 singkatan atau format angka di halaman pembayaran lalu tulis ulang agar jelas saat diucapkan TTS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pedoman ejaan bahasa Indonesia resmi (EYD V).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan atribut bahasa di Bab 3.E (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai singkatan gaul atau pemotongan kata ekstrem (misal 'yg', 'dgn', 'tgl') pada antarmuka layanan publik resmi.</p>
  </details>

  <details>
  <summary><h3>C. Struktur Paragraf Ringkas dan Tata Letak Ramah Disleksia</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kelelahan membaca bagi pengguna disleksia, gangguan atensi, serta pembaca dengan kemampuan literasi beragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyunting teks panjang menjadi blok-blok informasi terstruktur yang mudah dipindai.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip satu ide per paragraf; pemanfaatan daftar berbutir/bernomor untuk syarat berjumlah ≥ 3; subjudul bermakna tiap 2–4 paragraf; hindari dinding teks tebal dan blok huruf kapital semua (<em>all-caps</em>) panjang (Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Chunking</em> = pemecahan informasi kompleks menjadi unit-unit kecil bermakna yang ringan bagi memori kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyuntingan: (1) potong kalimat yang melampaui 20–25 kata menjadi dua kalimat aktif; (2) ubah deretan syarat di dalam satu paragraf menjadi daftar bullet; (3) mulai setiap poin dengan kata kunci terpenting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Paragraf syarat pengembalian barang sepanjang 120 kata diubah menjadi 3 butir singkat (Batas Waktu: 7 hari; Kondisi Barang: segel utuh; Proses Dana: 3 hari kerja). Latihan: sunting satu paragraf syarat dan ketentuan aplikasi menjadi daftar terstruktur yang lugas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aturan pemilihan jenis font untuk disleksia (ranah tipografi Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kriteria keterbacaan kognitif pada Bab 7.E (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis instruksi keamanan penting dalam bentuk blok paragraf kecil rapat di kaki halaman.</p>
  </details>

  <details>
  <summary><h3>D. Etika Bahasa Disabilitas (People-First vs Identity-First)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga penghormatan martabat manusia dalam setiap komunikasi produk, formulir, dan layanan bantuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan terminologi disabilitas yang tepat dan menghargai preferensi komunitas dalam teks Bahasa Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Terminologi baku Indonesia sesuai UU No. 8 Tahun 2016 ('penyandang disabilitas', bukan istilah peyoratif/lama); pembedaan konteks <em>people-first</em> ('pengguna dengan disabilitas netra') dan penghindaran ungkapan berbasis belas kasihan; hanya meminta data kondisi disabilitas bila benar-benar relevan untuk layanan (UU No. 8 Tahun 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Non-stigmatizing language</em> = pilihan kata netral yang menekankan hak dan kemandirian, bukan label kekurangan atau penderitaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penulisan produk: (1) gunakan istilah resmi 'penyandang disabilitas' atau sebut langsung kebutuhan akses ('butuh juru bahasa isyarat'); (2) hindari metafora 'buta arah' atau 'lumpuh total' pada pesan error teknis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih menulis pertanyaan formulir 'Apakah Anda cacat?', gunakan opsi netral yang langsung berorientasi solusi: 'Apakah Anda memerlukan dukungan aksesibilitas tambahan? (misal: pembaca layar, teks besar, atau juru bahasa isyarat)'. Latihan: ubah tiga kalimat lama yang bernada stigma menjadi kalimat inklusif dan profesional.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas debat sosiolinguistik lintas negara secara akademis panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan hak bebas stigma Pasal 7 UU No. 8 Tahun 2016 di Bab 17 (UU No. 8 Tahun 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mewajibkan pengisian kategori disabilitas medis secara paksa pada formulir pendaftaran yang tidak membutuhkan informasi tersebut.</p>
  </details>

  <details>
  <summary><h3>E. Aksesibilitas Email, Notifikasi, dan Dokumen Pendukung</h3></summary>
  <p><strong>Catatan:</strong> Memperluas standar inklusivitas keluar dari situs web utama ke setiap titik komunikasi pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan struktur heading, kontras, dan teks alternatif pada email HTML transaksional dan notifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa email transaksi (konfirmasi bayar, resep, tiket) tidak boleh berupa satu gambar tunggal; penggunaan tabel tata letak email dengan <code>role=&quot;presentation&quot;</code>; pentingnya teks <em>subject</em> dan <em>preview</em> yang lugas; alternatif teks pada pesan push mobile (Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Multipart email</em> = format email yang menyertakan versi HTML sekaligus versi teks polos (<code>plain text</code>) sebagai cadangan aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist email aksesibel: (1) pastikan teks utama dapat dibaca tanpa mengunduh gambar; (2) beri <code>alt</code> pada logo/ikon penting; (3) gunakan rasio kontras ≥ 4,5:1; (4) jaga tautan berhenti langganan jelas dan mudah diklik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Email e-tiket yang menaruh kode booking dan jam keberangkatan hanya di dalam satu berkas banner PNG akan gagal terbaca bagi pengguna pembaca layar maupun pengguna yang mematikan unduhan gambar otomatis. Latihan: audit satu email notifikasi tagihan yang pernah Anda terima terhadap 4 poin checklist di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi protokol pengiriman email SPF/DKIM/DMARC.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum memasuki aspek hukum, regulasi, dan privasi pada Bab 17 (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan newsletter penuh 10 potongan gambar bertumpuk tanpa teks HTML maupun atribut <code>alt</code>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Regulasi Global, Konteks Indonesia, dan Pelindungan Data Pribadi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan praktik teknis aksesibilitas dengan kerangka hukum nasional Indonesia (UU No. 8 Tahun 2016 dan UU PDP No. 27 Tahun 2022) serta standar internasional seperti EN 301 549 dan European Accessibility Act.</p>

  <details>
  <summary><h3>A. Hak Aksesibilitas dan Layanan Publik di Indonesia (UU No. 8/2016)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mandat hukum nasional yang mendasari kewajiban penyediaan aksesibilitas dan akomodasi yang layak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merujuk pasal-pasal kunci UU No. 8 Tahun 2016 tentang Penyandang Disabilitas dalam konteks layanan digital.</p>
  <h4>Poin bahasan</h4>
  <p>Perubahan paradigma dari belas kasihan ke hak asasi (ratifikasi CRPD via UU 19/2011 dan UU No. 8 Tahun 2016); Pasal 18 (Hak Aksesibilitas dan Akomodasi yang Layak); Pasal 19 (Hak Pelayanan Publik tanpa diskriminasi dan tanpa biaya tambahan); Pasal 7 (Hak bebas dari stigma) (UU No. 8 Tahun 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Akomodasi yang Layak</code> = modifikasi dan penyesuaian yang tepat dan diperlukan untuk menjamin penikmatan atau pelaksanaan hak asasi penyandang disabilitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penerjemahan regulasi ke checklist tim: (1) pastikan layanan digital publik menyediakan akses setara lintas perangkat; (2) sediakan kanal pendampingan alternatif tanpa biaya ekstra bila alur digital mengalami kendala teknis; (3) hindari desain/bahasa yang menimbulkan stigma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Berdasarkan Pasal 19 UU No. 8 Tahun 2016, instansi publik wajib menyediakan fasilitas layanan yang mudah diakses tanpa tambahan biaya bagi penyandang disabilitas—sehingga membebankan biaya tambahan untuk pengurusan formulir luring akibat portal web tidak aksesibel bertentangan dengan prinsip tersebut. Latihan: kaitkan dua pasal UU No. 8/2016 dengan fitur konkret pada aplikasi layanan publik digital.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan merupakan nasihat hukum litigasi; untuk penafsiran hukum spesifik selalu rujuk penasihat hukum atau peraturan pelaksana terbaru.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konteks lokal pada Bab 1.E dan Bab 13.C (UU No. 8 Tahun 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kewajiban aksesibilitas hanya berlaku untuk ramp/lift gedung fisik dan mengabaikan portal digitalnya.</p>
  </details>

  <details>
  <summary><h3>B. Privasi Data Disabilitas dan Pelindungan Data Pribadi (UU PDP)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi data kesehatan/disabilitas sebagai data pribadi spesifik yang membutuhkan pengamanan dan persetujuan ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip minimisasi data dan persetujuan eksplisit ketika merancang formulir terkait kebutuhan aksesibilitas.</p>
  <h4>Poin bahasan</h4>
  <p>Relevansi UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP): klasifikasi data kondisi kesehatan/disabilitas sebagai data pribadi spesifik; kewajiban minimisasi data (hanya kumpulkan jika diperlukan untuk memberi akomodasi); bahaya 'mendeteksi diam-diam' penggunaan pembaca layar atau ukuran font sistem untuk profil pengguna (UU No. 27 Tahun 2022).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Data pribadi spesifik</code> = kategori data sensitif (termasuk data dan informasi kesehatan) yang menuntut tingkat perlindungan dan persetujuan eksplisit lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain privasi-inklusif: (1) jangan pernah melacak apakah seorang pengunjung memakai NVDA/VoiceOver atau memperbesar layar tanpa persetujuan sah; (2) tanyakan kebutuhan bantuan (misal 'Butuh juru bahasa isyarat?') alih-alih meminta surat keterangan diagnosis medis jika tidak wajib; (3) lindungi aksesibilitas formulir persetujuan privasi itu sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang skrip analitik yang diam-diam mengunggah informasi ukuran teks aksesibilitas sistem pengguna untuk penargetan iklan melanggar etika privasi sekaligus prinsip hak privasi Pasal 8 UU No. 8/2016. Latihan: sebutkan 3 langkah menjaga privasi data saat menyelenggarakan sesi uji partisipatif bersama penyandang disabilitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konsultasi kepatuhan hukum PDP secara menyeluruh atau rancangan DPO korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan etika bahasa formulir di Bab 16.D dan pengujian partisipatif di Bab 15.F (UU No. 27 Tahun 2022).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan pilihan persetujuan cookie/privasi di dalam banner yang tidak dapat ditutup menggunakan keyboard.</p>
  </details>

  <details>
  <summary><h3>C. Standar Internasional: ISO/IEC 40500, EN 301 549, dan EAA 2025</h3></summary>
  <p><strong>Catatan:</strong> Memahami lanskap standar global bagi produk digital Indonesia yang melayani pasar internasional atau ekspor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan hubungan teknis antara WCAG 2.1/2.2, ISO/IEC 40500, EN 301 549, dan European Accessibility Act.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi <code>EN 301 549</code> sebagai standar harmonisasi teknis Uni Eropa (mengadopsi WCAG 2.1/2.2 AA sebagai dasar untuk web dan aplikasi mobile); pemberlakuan <em>European Accessibility Act</em> (EAA, Directive 2019/882) sejak 28 Juni 2025 yang mencakup sektor swasta (e-commerce, perbankan, e-book) termasuk perusahaan luar UE yang menjual ke pasar UE (W3C, 2023/2024; ETSI EN 301 549).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>ISO/IEC 40500</code> = pengadopsian standar WCAG oleh organisasi standarisasi internasional ISO/IEC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kesiapan ekspor digital: (1) pastikan produk memenuhi minimal WCAG 2.2 Level AA; (2) dokumentasikan status kepatuhan melalui laporan evaluasi formal (ACR/VPAT); (3) perbarui pernyataan aksesibilitas publik secara berkala setiap rilis mayor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aplikasi pembaca e-book atau toko daring asal Indonesia yang menjual produk kepada konsumen di negara anggota Uni Eropa terdampak ketentuan EAA sejak Juni 2025 sehingga kepatuhan EN 301 549 / WCAG AA menjadi syarat akses pasar. Latihan: jelaskan mengapa memenuhi WCAG 2.2 AA sekaligus memenuhi tuntutan baseline WCAG 2.1 AA dan 2.0 AA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis hukum lintas negara (misal ADA AS atau AODA Kanada) oleh kuasa hukum bersertifikat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi cakupan standar pada Bab 2 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aturan internasional hanya berlaku bagi lembaga pemerintah tanpa menyadari cakupan sektor swasta pada EAA 2025.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun Pernyataan Aksesibilitas Publik (Accessibility Statement)</h3></summary>
  <p><strong>Catatan:</strong> Mengkomunikasikan komitmen, status kepatuhan terkini, keterbatasan yang diketahui, dan kanal laporan pengguna secara jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis satu halaman Pernyataan Aksesibilitas yang transparan, berbatas jelas, dan menyediakan jalur umpan balik aktif.</p>
  <h4>Poin bahasan</h4>
  <p>Lima komponen baku menurut W3C WAI: (1) komitmen dan standar target (misal WCAG 2.2 AA), (2) status kepatuhan jujur (penuh/sebagian), (3) daftar keterbatasan yang diketahui beserta jadwal perbaikan/alternatifnya, (4) metode evaluasi &amp; tanggal tinjauan terakhir, (5) kanal kontak/SLA tanggapan jika pengguna menemukan hambatan (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Statement of Accessibility</code> = halaman informasi publik yang ditautkan secara konsisten di footer situs web atau menu Tentang Aplikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) hindari klaim '100% aksesibel tanpa cacat' jika audit belum tuntas; (2) sebutkan tanggal audit terakhir; (3) sediakan minimal dua kanal laporan (email dan formulir/telepon) dengan janji waktu tanggapan jelas (misal 3–5 hari kerja).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bagian keterbatasan dapat berbunyi jujur: 'Arsip lampiran PDF sebelum Januari 2025 mungkin belum seluruhnya ber-tag; silakan hubungi akses@contoh.go.id untuk meminta versi teks ramah pembaca layar.' Latihan: buat kerangka 5 bagian Pernyataan Aksesibilitas untuk sebuah portal kampus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format pelaporan resmi kementerian di negara tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok regulasi Bab 17 sebelum membahas tata kelola tim di Bab 18 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin templat Pernyataan Aksesibilitas dari situs lain tanpa menyesuaikan keterbatasan nyata maupun alamat kontak yang aktif.</p>
  </details>

  <details>
  <summary><h3>E. Aksesibilitas Layanan Sektor Swasta, Pengadaan, dan Kepatuhan Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani standar regulasi ke dalam kontrak pengadaan perangkat lunak, layanan keuangan, pendidikan, serta evaluasi pemasok pihak ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan klausul aksesibilitas berbasis WCAG 2.2 AA dan EN 301 549 ke dalam dokumen pengadaan serta memverifikasi klaim kepatuhan vendor secara objektif.</p>
  <h4>Poin bahasan</h4>
  <p>Peran persyaratan aksesibilitas dalam tender teknologi pemerintah, perbankan, e-commerce, dan kampus; penyelarasan dengan ISO/IEC 40500 dan EAA 2025 untuk produk yang menembus pasar ekspor; teknik verifikasi sampel laporan VPAT atau ACR vendor melalui uji keyboard dan pembaca layar mandiri; pengelolaan tenggat remediasi dalam kontrak layanan (ETSI EN 301 549; W3C, 2023/2024; UU No. 8 Tahun 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Klausul aksesibilitas pengadaan</em> = syarat teknis mengikat dalam perjanjian kerja yang menetapkan tingkat kepatuhan target, cakupan uji, serta mekanisme perbaikan cacat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi vendor: (1) tetapkan target WCAG 2.2 Level AA sebagai syarat dasar dalam kerangka acuan kerja; (2) minta laporan uji kepatuhan terbaru beserta daftar pengecualian yang diketahui; (3) uji langsung 3 alur kritis (masuk, pencarian, transaksi atau unduh dokumen) dengan keyboard dan NVDA; (4) cantumkan jadwal remediasi tertulis untuk setiap temuan mayor sebelum serah terima akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah universitas membeli platform manajemen pembelajaran dari vendor luar dan mensyaratkan kepatuhan WCAG 2.2 AA. Saat verifikasi mandiri, tim menemukan tombol kuis tidak dapat dijangkau dengan tombol Tab sehingga serah terima ditunda hingga vendor memperbaiki fokus. Latihan: susun 4 butir syarat teknis aksesibilitas singkat untuk pengadaan situs layanan kesehatan publik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas nasihat hukum sengketa kontrak atau denda administratif spesifik antar yurisdiksi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi cakupan regulasi Bab 17 sebelum masuk ke tata kelola internal tim di Bab 18 (ETSI EN 301 549; Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima pernyataan lisan vendor bahwa produk sudah aksesibel tanpa meminta laporan tertulis maupun menjalankan uji fungsi cepat sendiri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Tata Kelola Aksesibilitas Tim, Dokumentasi, dan Pemeliharaan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengubah pengetahuan teknis menjadi budaya kerja lintas peran (produk, desain, rekayasa, QA, dan penulis) agar aksesibilitas bertahan lama dari rilis ke rilis.</p>

  <details>
  <summary><h3>A. Pembagian Tanggung Jawab Lintas Peran (Aksesibilitas Bersama)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sindrom 'itu tugas QA saja' dengan memetakan mandat jelas bagi setiap peran dalam tim produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks tanggung jawab aksesibilitas ringkas untuk Product Manager, Desainer, Developer, QA, dan Penulis.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi peran: PM (prioritas backlog &amp; syarat penerimaan), Desainer (kontras, urutan fokus anotasi, target sentuh, teks alternatif), Developer (HTML semantik, ARIA tepat, manajemen fokus, tes CI), QA (uji keyboard &amp; pembaca layar), UX Writer (label jelas, bahasa lugas) (Horton &amp; Quesenbery, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Accessibility Annotation</code> = catatan kecil langsung di berkas Figma yang menjelaskan level heading, landmark, teks <code>alt</code>, urutan Tab, dan perilaku <em>live region</em> sebelum koding dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur serah terima desain: (1) tambahkan anotasi heading dan fokus di atas frame final; (2) cantumkan teks <code>alt</code> dan status <code>aria-label</code> pada ikon tunggal; (3) bahas skenario keyboard dalam sesi kickoff developer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika desainer menandai 'Ikon X: tombol tutup modal, kembalikan fokus ke tombol pemicu' langsung di spesifikasi Figma, developer tidak perlu menebak dan QA punya tolok ukur pengujian yang jelas. Latihan: susun satu tanggung jawab utama tiap peran untuk komponen 'Kartu Promo Berbatas Waktu'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur organisasi korporat atau penggajian spesialis aksesibilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan alur kerja Bab 1–17 ke dalam operasi tim sehari-hari (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh masalah aksesibilitas hanya tanggung jawab tim frontend pada pekan terakhir sebelum peluncuran.</p>
  </details>

  <details>
  <summary><h3>B. Menulis Acceptance Criteria dan Definition of Done (DoD) Aksesibel</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan aksesibilitas bagian resmi dari syarat penyelesaian setiap tiket fitur baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan <em>acceptance criteria</em> aksesibilitas yang dapat diuji secara biner (lulus/gagal) di setiap user story.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh kriteria penerimaan terukur: dapat dioperasikan penuh via keyboard (Tab/Enter/Space/Esc); seluruh input berlabel eksplisit; rasio kontras ≥ 4,5:1 (AA); lulus pemindaian <code>axe-core</code> tanpa isu kritis; diuji singkat dengan NVDA/VoiceOver/TalkBack (Pickering, 2019; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Definition of Done</code> (DoD) = daftar syarat baku yang harus dipenuhi oleh semua tiket sebelum dapat ditutup sebagai selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) tambahkan 4–5 butir DoD aksesibilitas pada templat tiket tim; (2) khusus komponen interaktif kompleks, wajibkan tautan ke pola WAI-ARIA APG yang diacu; (3) tolak penutupan tiket jika ada isu <em>Blocker</em> keyboard.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>User story 'Pengguna dapat memfilter katalog berdasarkan kategori' dilengkapi AC: 'Panel filter dapat dibuka/tutup dengan Enter/Space, mengumumkan status <code>aria-expanded</code>, dan mengembalikan fokus ke tombol Filter saat ditutup dengan Esc.' Latihan: tulis 4 butir <em>acceptance criteria</em> aksesibilitas untuk fitur 'Dialog Konfirmasi Hapus Komentar'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metodologi Scrum/Kanban secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan triage bug dan pipeline CI di Bab 15 (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kriteria kabur seperti 'fitur harus aksesibel' tanpa menjelaskan perilaku keyboard dan pembaca layar yang diharapkan.</p>
  </details>

  <details>
  <summary><h3>C. Membangun Pustaka Komponen Aksesibel (Accessible Design System)</h3></summary>
  <p><strong>Catatan:</strong> Menggandakan dampak perbaikan dengan menyematkan semantik dan aksesibilitas tepat di tingkat komponen pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan persyaratan aksesibilitas langsung di dalam panduan komponen sistem desain.</p>
  <h4>Poin bahasan</h4>
  <p>Keuntungan memusatkan kualitas pada komponen bersama (tombol, input, modal, tab, toast); sekali pola fokus dan ARIA benar di pustaka utama, seluruh puluhan halaman yang memakainya ikut menjadi aksesibel (Pickering, 2019; W3C, 2023b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Component a11y contract</code> = jaminan dokumentasi tentang peran, keyboard shortcut, status ARIA, dan batasan pemakaian sebuah komponen pustaka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dokumentasi: (1) cantumkan peta tombol keyboard (Tab, Enter, Space, Arrows, Esc) di dokumentasi komponen; (2) tulis properti wajib (misal <code>label</code> wajib diisi pada tombol ikon); (3) sertakan unit test aksesibilitas otomatis di pustaka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika komponen <code>&lt;Modal&gt;</code> di pustaka tim sudah mengunci fokus, menutup dengan Esc, dan mengembalikan fokus secara otomatis, setiap fitur baru yang memanggil <code>&lt;Modal&gt;</code> otomatis terbebas dari bug jebakan fokus. Latihan: tuliskan <em>a11y contract</em> singkat untuk komponen <code>&lt;AlertBanner&gt;</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konsep <em>Atomic Design</em> dan token visual dari Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan kualitas antara sistem desain Buku 13 dan kepatuhan Buku 14 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan setiap pengembang membuat komponen modal dan dropdown sendiri-sendiri di proyek berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun Laporan Evaluasi (ACR/VPAT) dan Peta Jalan Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Melaporkan posisi kepatuhan produk secara jujur, terukur, dan berorientasi rencana aksi bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan status <em>Supports, Partially Supports, Does Not Support</em>, dan <em>Not Applicable</em> dalam dokumen ACR sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Empat status resmi pelaporan pada templat VPAT/ACR (<em>Accessibility Conformance Report</em>); penyusunan peta jalan perbaikan 30-60-90 hari berdasarkan prioritas dampak (<em>Critical → Serious → Moderate</em>); pelibatan pemangku kepentingan produk (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>ACR</code> = laporan hasil evaluasi kepatuhan yang diisi menggunakan kerangka templat <code>VPAT</code> terhadap standar WCAG 2.2 dan EN 301 549.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan peta jalan: (1) rangkum jumlah kriteria Gagal per level A/AA; (2) jadwalkan perbaikan hambatan <em>Blocker</em> (hari 1–30), komponen inti &amp; kontras (hari 31–60), serta dokumentasi &amp; audit ulang (hari 61–90); (3) catat setiap kemajuan secara transparan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim dapat mencatat status 'Partially Supports' untuk SC 1.1.1 dengan penjelasan spesifik: 'Seluruh ikon kontrol memiliki nama aksesibel; 12 artikel arsip lama sedang dilengkapi teks alternatif hingga Maret 2027.' Latihan: tentukan status VPAT paling tepat untuk kriteria SC 2.1.1 bila 9 dari 10 halaman dapat dioperasikan dengan keyboard namun halaman pembayaran macet.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit pihak ketiga independen bila diwajibkan kontrak pengadaan besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil audit Bab 15 dan Pernyataan Aksesibilitas Bab 17.D (W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Supports' pada seluruh baris laporan hanya karena belum pernah menemukan keluhan pengguna.</p>
  </details>

  <details>
  <summary><h3>E. Pemeliharaan Berkelanjutan, Regresi, dan Budaya Belajar Tim</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar kualitas aksesibilitas tidak merosot seiring pergantian anggota tim dan peluncuran fitur cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang ritme peninjauan aksesibilitas triwulanan serta program pelatihan praktis singkat bagi tim baru.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab umum regresi (pustaka komponen pihak ketiga diperbarui, anggota baru tidak mengenal ARIA, konten editor lupa <em>alt text</em>); ritual audit cepat triwulanan; pelatihan empati dan praktik NVDA/VoiceOver 30 menit untuk onboarding anggota baru; tindak lanjut ke evaluasi metrik di Buku 15 (Horton &amp; Quesenbery, 2014; WebAIM, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Accessibility champion</em> = anggota tim lintas peran yang menjadi rujukan awal dan pengingat praktik aksesibilitas dalam rapat perencanaan fitur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ritual berkelanjutan: (1) jadwalkan <em>smoke test</em> keyboard + NVDA tiap rilis mayor; (2) jalankan pelatihan onboarding 30 menit (memakai NVDA/TalkBack sekali pada produk sendiri); (3) tinjau ulang laporan umpan balik pengguna disabilitas setiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengadakan sesi 30 menit tiap bulan bernama 'Coba Tanpa Mouse' di mana seluruh anggota tim menyelesaikan 1 tugas pada fitur terbaru hanya dengan keyboard membangun empati dan kepekaan desain jauh lebih efektif daripada membaca dokumen tebal. Latihan: susun rencana ritme pemeliharaan aksesibilitas satu tahun untuk tim produk beranggotakan 8 orang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian statistik kegunaan produk umum seperti A/B testing atau NPS (cakupan Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 14 dan membuka jalan ke evaluasi metrik kegunaan pada Buku 15 (Horton &amp; Quesenbery, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap audit aksesibilitas adalah proyek satu kali selesai lalu tidak pernah memverifikasi ulang setelah redesign besar.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<p><strong>Catatan:</strong> Seluruh sitasi inline dalam teks merujuk langsung pada sumber primer, standar resmi, dan buku teks rujukan berikut.</p>
<ul>
<li>ETSI EN 301 549 — <em>Accessibility requirements for ICT products and services</em>, serta <em>European Accessibility Act</em> (EAA, Directive (EU) 2019/882, efektif 28 Juni 2025). Standar teknis Eropa yang menetapkan WCAG 2.1/2.2 Level AA sebagai acuan dasar produk dan layanan TIK.</li>
<li>Horton, S., &amp; Quesenbery, W. (2014). <em>A Web for Everyone: Designing Accessible User Experiences</em>. Rosenfeld Media. ISBN 978-1-933820-97-2.</li>
<li>Pickering, H. (2019). <em>Inclusive Components</em>. Smashing Media AG. ISBN 978-3-945749-82-1.</li>
<li>UU No. 8 Tahun 2016 — Undang-Undang Republik Indonesia Nomor 8 Tahun 2016 tentang Penyandang Disabilitas (https://peraturan.bpk.go.id/Download/26352/UU%20Nomor%208%20Tahun%202016.pdf), khususnya Pasal 7, Pasal 8, Pasal 18, dan Pasal 19 mengenai aksesibilitas dan akomodasi yang layak.</li>
<li>UU No. 27 Tahun 2022 — Undang-Undang Republik Indonesia Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP), mengenai klasifikasi data kesehatan dan informasi disabilitas sebagai data pribadi spesifik.</li>
<li>W3C (2023/2024). <em>Web Content Accessibility Guidelines (WCAG) 2.2</em>. W3C Recommendation, Oktober 2023 (https://www.w3.org/TR/WCAG22/). Kompatibel mundur dengan WCAG 2.1 dan 2.0, memuat 9 kriteria sukses baru dan menghapus kriteria 4.1.1.</li>
<li>W3C (2023a). <em>Accessible Rich Internet Applications (WAI-ARIA) 1.2</em>. W3C Recommendation, 6 Juni 2023 (https://www.w3.org/TR/wai-aria-1.2/).</li>
<li>W3C (2023b). <em>ARIA Authoring Practices Guide (APG)</em>. W3C Web Accessibility Initiative (https://www.w3.org/WAI/ARIA/apg/).</li>
<li>WebAIM (2024). <em>Screen Reader User Survey #10 Results</em> (Desember 2023–Januari 2024, n = 1.539 responden). Center for Persons with Disabilities, Utah State University (https://webaim.org/projects/screenreadersurvey10/).</li>
</ul>
</details>

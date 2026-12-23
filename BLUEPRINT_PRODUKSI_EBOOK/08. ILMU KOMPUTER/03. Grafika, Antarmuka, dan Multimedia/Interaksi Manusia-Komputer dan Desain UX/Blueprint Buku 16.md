<h1>Desain Sistem: Design System dan Komponen</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Design system (component library: Storybook; design token: color, typography, spacing; pattern library; documentation); aplikasi (skala produk); aplikasi di industri (Tokopedia, Gojek). TIDAK membahas visual design detail (dibahas di Buku 13).</p>

<p><strong>Ringkasan Arsitektur:</strong> Blueprint ini terdiri atas 18 bab dan 92 subbab yang disusun secara bertahap dari fondasi sistem desain, metodologi Atomic Design, design token, arsitektur komponen, aksesibilitas, Storybook, pattern library, dokumentasi hidup, lokalisasi, pengujian kualitas, versioning, tata kelola, metrik adopsi, studi kasus industri Indonesia, hingga peta jalan implementasi 90 hari.</p>

<p><strong>Daftar Pustaka dan Sumber Kunci:</strong></p>
<ul>
<li>Frost, B. (2016). <em>Atomic Design</em>. Brad Frost Web. ISBN 978-0-9982966-0-9. Tersedia di https://bradfrost.com/blog/post/atomic-web-design/</li>
<li>Kholmatova, A. (2017). <em>Design Systems: A Practical Guide for Creating Design Languages for Digital Products</em>. Smashing Media AG. ISBN 978-3-945749-58-6. Tersedia di https://www.smashingmagazine.com/printed-books/design-systems/</li>
<li>Mall, D. (2023). <em>Design That Scales: Creating a Sustainable Design System Practice</em>. Rosenfeld Media. ISBN 978-1-959029-21-2. Tersedia di https://rosenfeldmedia.com/books/design-that-scales/</li>
<li>Nielsen, J. (1994). <em>10 Usability Heuristics for User Interface Design</em>. Nielsen Norman Group. Tersedia di https://www.nngroup.com/articles/ten-usability-heuristics/</li>
<li>Norman, D. A. (2013). <em>The Design of Everyday Things: Revised and Expanded Edition</em>. Basic Books. ISBN 978-0-465-05065-9.</li>
<li>Pickering, H. (2019). <em>Inclusive Components</em>. Smashing Media AG. ISBN 978-3-945749-82-1.</li>
<li>W3C (2023). <em>Web Content Accessibility Guidelines (WCAG) 2.2</em>. World Wide Web Consortium. Tersedia di https://www.w3.org/TR/WCAG22/</li>
</ul>

<details>
<summary><h2>Bab 1: Fondasi Design System dan Cara Kerja Skala Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan design system secara tegas, membedakannya dari style guide maupun UI kit statis, serta menjelaskan mengapa organisasi dengan multi-produk membutuhkan sistem desain bersama.</p>
  <details>
  <summary><h3>A. Pengertian Design System vs Style Guide vs UI Kit</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan istilah yang kerap tertukar agar tim memiliki ekspektasi lingkup kerja yang sama sejak hari pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cakupan brand guideline, style guide, UI kit, pattern library, dan design system secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Style guide (aturan visual dasar), UI kit (berkas aset Figma/Sketch statis), component library (kode komponen teruji), pattern library (pola interaksi berulang), dan design system (keseluruhan bahasa desain + token + kode + dokumentasi + tata kelola) (Kholmatova, 2017; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design system</em> = ekosistem hidup yang menyatukan prinsip desain, design token, komponen kode, pola interaksi, dokumentasi, dan tata kelola untuk membangun produk konsisten dalam skala besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi cepat 4 lapis: (1) hanya PDF logo dan warna = brand guide; (2) file Figma berisi tombol = UI kit; (3) paket kode React/Flutter = component library; (4) seluruhnya terhubung ke prinsip dan proses rilis = design system (Kholmatova, 2017).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim produk yang hanya menyalin file Figma tanpa menyamakan komponen kode tetap mengalami ketidaksinkronan antara desain dan produksi. Latihan: klasifikasikan 4 aset desain yang dimiliki tim Anda saat ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik ilustrasi merek atau teori tipografi artistik (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi arsitektur token di Bab 3–4 dan komponen di Bab 6 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut satu berkas komponen Figma sebagai design system lengkap padahal belum ada kode maupun dokumentasi.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Organisasi Benar-Benar Membutuhkan Design System</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tanda kematangan produk agar startup kecil tidak membangun sistem raksasa terlalu dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah produknya sudah membutuhkan design system penuh, sistem ringan, atau cukup pustaka dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda kebutuhan: dua atau lebih produk/platform digital, inkonsistensi UI lintas squad, duplikasi kerja rekayasa tombol/form berulang; pendekatan bertahap sesuai ukuran tim (Mall, 2023; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Duplikasi UI</em> = pengerjaan ulang elemen antarmuka identik (misal tombol primer atau kolom input) di banyak repositori tanpa berbagi sumber tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Heuristik kesiapan: (1) tim &lt; 5 orang dengan 1 MVP: cukup UI kit rapi + token warna dasar; (2) tim 10–30 orang dengan web + mobile: bangun komponen inti terpakai ulang; (3) multi-produk &gt; 30 orang: bentuk tim pengelola khusus (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Startup dengan dua produk (aplikasi pelanggan dan portal mitra) segera menghemat puluhan jam rekayasa per bulan ketika berbagi satu paket token warna dan tombol. Latihan: nilai kesiapan tim Anda dengan 3 indikator di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan bisnis atau struktur anggaran korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke model tata kelola tim di Bab 15 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan 6 bulan membangun 80 komponen sebelum produk memiliki pengguna aktif.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Bisnis, Konsistensi, dan Kecepatan Rilis</h3></summary>
  <p><strong>Catatan:</strong> Mengukur manfaat nyata design system dengan bahasa kecepatan pengembangan, konsistensi pengalaman, dan pengurangan cacat antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun argumen berbasis perhitungan penghematan waktu untuk memperoleh dukungan manajemen.</p>
  <h4>Poin bahasan</h4>
  <p>Manfaat terukur: percepatan perakitan layar baru, penurunan bug tampilan dan aksesibilitas, peningkatan konsistensi alur pengguna, kemudahan onboarding desainer dan developer baru (Mall, 2023; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>ROI design system</em> = selisih waktu dan biaya cacat yang dihemat oleh pemakaian komponen bersama dibanding biaya pembuatan dan pemeliharaannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus ROI komponen tunggal tahun pertama: Penghematan Bersih = (N x T_ulang x F_kuartal x 4) - T_bangun, dengan N jumlah tim, T_ulang waktu bangun ulang, F_kuartal frekuensi per kuartal, dan T_bangun usaha membangun satu komponen bersama (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: jika 10 tim masing-masing menghabiskan 4 jam per kuartal untuk membangun ulang modal dialog (40 jam per kuartal, atau 160 jam per tahun) dan membangun satu komponen modal bersama membutuhkan 16 jam, penghematan kotor tahun pertama adalah 4 x 40 - 16 = 144 jam untuk 1 komponen saja. Latihan: hitung perkiraan jam yang dihemat dari 3 komponen paling sering dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas valuasi saham atau proyeksi pendapatan pemasaran.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan metrik adopsi sistem pada Bab 16 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjual design system ke manajemen hanya dengan alasan 'agar tampilan terlihat lebih rapi' tanpa angka efisiensi.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Desain dan Bahasa Desain Bersama</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan 3–5 prinsip tajam yang membimbing keputusan desain ketika dokumentasi komponen tidak menyebut kasus spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis prinsip desain yang konkret dan mampu menolak opsi buruk, bukan sekadar slogan kosong.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan prinsip kosong ('mudah digunakan', 'modern') vs prinsip operasional ('kejelasan mengalahkan hiasan', 'aksi utama selalu satu klik'); keterkaitan nilai produk dengan nada suara (voice and tone) (Kholmatova, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Prinsip desain</em> = pernyataan keputusan yang sengaja memprioritaskan satu nilai di atas nilai lain saat terjadi trade-off dalam desain antarmuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketajaman prinsip: (1) balik kalimat prinsip tersebut; (2) jika kebalikannya terdengar konyol (misal 'tidak ramah'), prinsip terlalu klise; (3) prinsip kuat memiliki lawan yang masuk akal (misal 'padat data' vs 'lega dan minimalis') (Kholmatova, 2017).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi kasir UMKM, prinsip 'Kecepatan Transaksi di Atas Estetika Dekoratif' membantu desainer memilih tabel padat terbaca dibanding kartu bergambar besar. Latihan: tulis 3 prinsip berpasangan untuk aplikasi layanan publik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan identitas logo dan branding cetak.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pemilihan varian komponen di Bab 6 dan pola interaksi di Bab 10 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 10 prinsip generik yang bisa dipasang di situs perusahaan mana pun tanpa membedakan karakter produk.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Ekosistem Industri: Tokopedia (Unify) dan Gojek (Asphalt)</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari bagaimana perusahaan teknologi besar Indonesia merancang dan merawat design system untuk menopang puluhan produk paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi pola arsitektur bersama dari praktik ekosistem multi-produk berskala besar di Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Tantangan super-app Indonesia: keberagaman lini layanan (transportasi, pesan-antar, finansial, marketplace), konsistensi lintas Android/iOS/Web, dukungan perangkat kelas menengah, serta kebutuhan lokalisasi teks panjang Bahasa Indonesia (Kholmatova, 2017; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Multi-product system</em> = design system yang menyediakan fondasi token dan komponen inti seragam sambil tetap memberi ruang karakter bagi tiap sub-produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola umum adaptasi super-app: (1) pisahkan fondasi token netral dari tema merek tiap layanan; (2) bangun komponen inti lintas platform dengan spesifikasi perilaku setara; (3) dokumentasikan panduan pemakaian nyata lengkap dengan contoh boleh/tidak boleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat satu komponen tombol atau kartu dipakai baik di layanan belanja maupun tagihan, pembaruan kontras atau target sentuh cukup dilakukan sekali di tingkat token inti dan langsung menyebar ke seluruh layar. Latihan: identifikasi 3 tantangan khusus saat menyatukan web dan mobile di produk Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail rahasia kode internal perusahaan tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka bahasan strategi token multi-tema di Bab 4 dan studi kasus industri di Bab 17 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin mentah tampilan visual sistem perusahaan besar tanpa menyesuaikannya dengan kebutuhan produk sendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Metodologi Atomic Design dan Inventaris Antarmuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metodologi Atomic Design dari Brad Frost untuk memecah antarmuka kompleks menjadi unit modular yang dapat disusun ulang, serta cara mengaudit UI yang sudah ada.</p>
  <details>
  <summary><h3>A. Lima Tahap Atomic Design: Atom, Molekul, Organisme, Template, Halaman</h3></summary>
  <p><strong>Catatan:</strong> Memahami hierarki komposisi antarmuka dari elemen terkecil hingga layar akhir berisi data nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan setiap elemen pada tangkapan layar aplikasi ke dalam 5 tingkatan Atomic Design secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Atoms (label, input, tombol, ikon); Molecules (gabungan atom untuk satu fungsi seperti form pencarian); Organisms (bagian halaman utuh seperti header atau grid produk); Templates (kerangka tata letak tanpa data final); Pages (instance nyata dengan konten riil) (Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Atomic Design</em> = metodologi mental untuk membangun sistem antarmuka secara bersamaan pada tingkat komponen terkecil maupun tingkat halaman utuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dekomposisi: (1) cetak atau kumpulkan layar kunci; (2) lingkari blok bagian besar (organisme); (3) pecah ke kelompok fungsional kecil (molekul); (4) pisahkan elemen dasar HTML/UI (atom); (5) petakan ke kerangka template (Frost, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kolom pencarian header terdiri dari atom label, input teks, dan tombol ikon kaca pembesar yang bergabung menjadi molekul search bar, lalu masuk ke organisme navbar. Latihan: pecah halaman detail produk e-commerce ke 5 tingkat Atomic Design.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan struktur folder kode harus bernama atoms/molecules/organisms secara kaku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka penamaan struktur komponen pada Bab 6 dan Storybook di Bab 9 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Berdebat berjam-jam apakah sebuah kartu produk itu molekul atau organisme alih-alih fokus pada kegunaan ulangnya.</p>
  </details>
  <details>
  <summary><h3>B. Melakukan UI Audit dan Interface Inventory</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan seluruh variasi tombol, input, warna, dan ikon yang saat ini tersebar di produk untuk membuktikan inkonsistensi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan interface inventory 1 hari dan merangkum duplikasi komponen menjadi peta prioritas.</p>
  <h4>Poin bahasan</h4>
  <p>Cara mengumpulkan tangkapan layar per kategori (tombol, formulir, navigasi, modal, kartu, warna, ukuran teks); mengelompokkan varian yang nyaris sama; mempresentasikan hasil audit visual kepada pemangku kepentingan (Frost, 2016; Kholmatova, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Interface inventory</em> = katalog visual seluruh potongan UI yang saat ini hidup di produk produksi guna mengungkap duplikasi dan ketidakkonsistenan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 langkah: (1) tentukan 5–8 alur produk utama; (2) tangkap setiap elemen berdasarkan jenisnya ke papan visual bersama; (3) hitung jumlah variasi duplikat (misal 11 gaya tombol berbeda); (4) pilih 5–8 komponen teratas yang paling mendesak diseragamkan (Frost, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah audit pada portal web menemukan 14 nuansa warna abu-abu dan 9 gaya ukuran sudut kartu yang nyaris tak terbedakan; meringkasnya menjadi 5 abu-abu dan 2 radius langsung mempermudah desain dan CSS. Latihan: kumpulkan semua gaya tombol yang ada di satu situs pilihan Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit performa bundel CSS/JS teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan daftar komponen MVP yang akan dibangun di Bab 6 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mulai mendesain komponen baru dari nol tanpa pernah memeriksa apa yang sudah dipakai di produksi.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Single Responsibility dan Komposisi Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar setiap komponen kecil mengerjakan satu tugas dengan baik sehingga mudah digabungkan tanpa menimbulkan kerumitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang API komponen modular menggunakan komposisi (slot/children) alih-alih puluhan prop kaku.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah komponen monolitik dengan 30 prop boolean; kelebihan pola komposisi (Header, Body, Footer terpisah); batas abstraksi agar kode tetap mudah dibaca pengembang baru (Frost, 2016; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Komposisi komponen</em> = strategi merakit komponen kompleks dari potongan kecil yang saling disisipkan secara fleksibel daripada mengonfigurasi semua variasi lewat flag boolean.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji modularitas: (1) jika sebuah komponen membutuhkan lebih dari 8–10 prop boolean untuk berbagai kasus, pecah menjadi sub-komponen; (2) sediakan slot konten bebas untuk bagian dinamis; (3) pastikan perubahan satu varian tidak merusak varian lain (Frost, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih satu komponen Card dengan prop hasImage, hasBadge, hasFooterButton, dan isHorizontal, sediakan struktur terkomposisi CardMedia, CardContent, dan CardActions. Latihan: sederhanakan 1 komponen kartu penuh prop menjadi 3 sub-komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pola manajemen state framework backend.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari perancangan prop dan varian komponen pada Bab 7 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat satu komponen serba bisa raksasa yang sulit diuji dan menakutkan untuk diubah.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Over-Abstraction: Rule of Three</h3></summary>
  <p><strong>Catatan:</strong> Mencegah tim buru-buru memasukkan komponen satu kali pakai ke dalam design system inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan suatu pola layak masuk ke sistem inti versus tetap menjadi komponen lokal fitur.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep Rule of Three (baru abstraksikan ke sistem pusat bila pola dibutuhkan minimal 2–3 konteks berbeda); biaya pemeliharaan jangka panjang tiap komponen bersama; konsep lapisan komponen lokal (product-specific) vs inti (core) (Mall, 2023; Kholmatova, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Rule of Three</em> = pedoman praktis untuk menunda generalisasi komponen hingga pola serupa benar-benar muncul dan dibutuhkan di sedikitnya tiga tempat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga pertanyaan saring: (1) apakah komponen ini dipakai oleh minimal 2 squad atau 3 layar?; (2) apakah perilakunya stabil dan tidak sering berubah tiap minggu?; (3) siapa yang bersedia merawatnya? Jika tidak, simpan di tingkat fitur lokal (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kalender jadwal kampanye khusus promo tahunan cukup hidup di repositori tim pemasaran, bukan dipaksakan menjadi komponen global yang membebani semua aplikasi. Latihan: evaluasi 3 komponen baru apakah layak masuk sistem inti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur microservices.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan tata kelola kontribusi komponen di Bab 15 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Memenuhi pustaka inti dengan komponen eksperimen sekali pakai yang kemudian terbengkalai.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Kolaboratif Paralel: Desain dan Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri proses serah terima satu arah (waterfall) dengan membangun token dan komponen bersama sejak awal sprint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur kerja terpadu antara Figma dan repositori kode sehingga perubahan tersinkronisasi cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Peran desainer dan engineer dalam sesi pasangan (pairing); verifikasi pada perangkat dan browser nyata sedini mungkin; menghindari pembaruan hanya di Figma tanpa pembaruan di kode (Frost, 2016; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Sinkronisasi desain-kode</em> = praktik menjaga nama token, nama komponen, dan properti varian di alat desain selalu identik dengan kode produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus 4 langkah: (1) sepakati nama komponen dan varian bersama sebelum menggambar detail; (2) bangun token dasar bersama di kode dan Figma; (3) uji langsung komponen di Storybook atau aplikasi uji; (4) terbitkan rilis serentak dengan catatan perubahan (Frost, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyamakan nama prop 'variant: primary | secondary | ghost' antara Figma dan React menghapus kebingungan saat developer membaca spesifikasi halaman. Latihan: petakan nama 3 prop tombol agar identik di desain dan kode.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas administrasi alat manajemen proyek Jira/Linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju pengelolaan design token di Bab 3–4 dan Storybook di Bab 9 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan desain Figma tampak berbeda jauh dari komponen yang benar-benar tayang di produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Design Token: Konsep, Hirarki, dan Konvensi Penamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas unit terkecil keputusan visual dalam design system—design token—mulai dari arsitektur tiga lapis hingga konvensi penamaan yang tahan perubahan merek dan tema.</p>
  <details>
  <summary><h3>A. Apa Itu Design Token dan Mengapa Lebih Kuat dari Nilai Hardcoded</h3></summary>
  <p><strong>Catatan:</strong> Mengganti angka warna dan jarak mentah yang tersebar di kode dengan nama bermakna yang dapat diubah dari satu sumber tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat design token lintas platform (CSS, Android XML/Compose, iOS Swift) dibanding variabel statis biasa.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi design token sebagai pasangan nama-nilai agnostik platform; perbedaan kode hardcoded (#2563EB) vs token semantik (color.action.primary); kemudahan pembaruan serentak lintas web, Android, dan iOS dari satu file sumber JSON (Frost, 2016; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design token</em> = representasi atomik keputusan desain visual (warna, spasi, tipografi, radius, elevasi) yang disimpan dalam format terstruktur lintas platform.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format konseptual JSON sederhana: nama token, nilai asli, tipe (color/dimension/fontSize), dan deskripsi pemakaian. Satu sumber ini dikompilasi menjadi variabel CSS, konstanta Kotlin, dan properti Swift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika warna merek utama berubah sedikit untuk memenuhi kontras WCAG 2.2 AA, tim cukup memperbarui satu nilai token dan seluruh 400 layar web serta mobile ikut berubah tanpa pencarian manual. Latihan: ubah 3 nilai CSS mentah menjadi nama token bermakna.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori harmoni warna HSL/OKLCH secara mendalam (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan baku kategori token di Bab 4 dan pipeline distribusi di Bab 5 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis nilai heksadesimal langsung di dalam file komponen sambil mengklaim sudah memakai design token.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Tiga Lapis: Primitive, Semantic, dan Component Token</h3></summary>
  <p><strong>Catatan:</strong> Menyusun lapisan abstraksi agar perubahan tema gelap (dark mode) atau rebranding dapat dilakukan tanpa menyentuh komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang struktur token tiga lapis yang memisahkan palet mentah dari tujuan penggunaannya.</p>
  <h4>Poin bahasan</h4>
  <p>Primitive/Global tokens (blue-600 = #2563EB); Semantic/Alias tokens (color-bg-action = referensi blue-600); Component tokens (button-primary-bg = referensi color-bg-action); kapan cukup 2 lapis untuk tim kecil (Kholmatova, 2017; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Semantic token</em> = token perantara yang menamai fungsi atau maksud suatu nilai visual (seperti teks sekunder atau latar error), bukan rupa warnanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola pemetaan: (1) definisikan skala primitive netral dan merek; (2) petakan primitive ke peran semantik (background, surface, border, text, feedback); (3) gunakan token komponen hanya bila satu komponen benar-benar butuh kontrol override terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan memakai color-surface-card alih-alih white-100, peralihan ke mode gelap cukup memetakan ulang lapisan semantik ke warna abu-abu tua tanpa mengubah satu pun tombol atau kartu. Latihan: susun pemetaan 3 lapis untuk status pesan error.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan compiler build custom dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk multi-theme dan dark mode pada Bab 5 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nama primitive seperti color-blue-500 langsung di dalam komponen sehingga dark mode menjadi mustahil dikelola.</p>
  </details>
  <details>
  <summary><h3>C. Konvensi Penamaan Token yang Jelas dan Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tata nama yang dapat ditebak oleh desainer maupun pengembang baru tanpa harus selalu membuka kamus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema penamaan token berpola kategori-properti-peran-status.</p>
  <h4>Poin bahasan</h4>
  <p>Pola penamaan umum (namespace.category.role.variant.state); menghindari nama warna literal pada lapis semantik; konsistensi huruf kecil, pemisah tanda hubung atau titik, dan urutan kata (Kholmatova, 2017; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Taksonomi token</em> = tata aturan penamaan berjenjang agar setiap token unik, deskriptif, dan mudah dicari lewat autocomplete editor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur 4–5 bagian: kategori (color/space/font) + peran (text/bg/border) + konteks (primary/subtle/danger) + status (default/hover/disabled). Contoh: color-bg-danger-subtle dan space-inset-md.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nama color-text-muted jauh lebih tahan masa depan daripada color-gray-light-v2 ketika warna berubah menjadi sedikit kebiruan di tema baru. Latihan: rapikan 5 nama variabel CSS acak menjadi pola taksonomi konsisten.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar penamaan variabel bahasa pemrograman backend.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kejelasan spesifikasi di dokumentasi Figma dan Storybook Bab 9 dan Bab 11 (subbab D) (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nama berdasarkan rupa (btn-green), posisi (header-red), dan versi (blue-new-final).</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Skala Terbatas dan Mencegah Inflasi Token</h3></summary>
  <p><strong>Catatan:</strong> Menghindari munculnya ratusan token yang terlalu mirip sehingga manfaat sistem justru hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas daftar token duplikat dan menentukan kapan penambahan token baru benar-benar sah.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda inflasi token (ada 12 ukuran spasi dari 11 px sampai 22 px); strategi menggabungkan nilai berdekatan ke skala 4 px/8 px; pemeriksaan berkala token yang tidak lagi terpakai (Mall, 2023; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Inflasi token</em> = pertumbuhan jumlah token tak terkendali yang membuat pilihan menjadi membingungkan dan mengurangi konsistensi visual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemangkasan: (1) periksa selisih nilai berdekatan di bawah 2 px pada spasi atau radius; (2) gabungkan ke skala standar terdekat; (3) wajibkan persetujuan peninjau sebelum menambah token global baru (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti nilai spasi liar 14 px, 15 px, dan 17 px menjadi satu token space-4 (16 px) menciptakan ritme layar yang lebih rapi dan mengurangi beban memilih bagi desainer. Latihan: pangkas daftar 10 nilai radius sudut acak menjadi skala 4 token bersih.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi ukuran berkas gambar atau font web.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung tata kelola pemeliharaan sistem di Bab 15 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan token baru setiap kali ada satu layar unik yang sedikit melenceng dari grid.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Penggunaan Token: Kapan Dipakai dan Kapan Tidak</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi tabel nama dan nilai token dengan panduan singkat konteks penggunaan agar tim tidak salah memilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis deskripsi pemakaian token yang langsung menjawab kebingungan umum developer.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen entri dokumentasi token (nama, pratinjau nilai, peran yang dianjurkan, pasangan kontras yang aman, contoh salah pakai); menampilkan nama token di tampilan inspeksi desain (Kholmatova, 2017; W3C, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Deskripsi semantik</em> = kalimat singkat pada metadata token yang menjelaskan situasi antarmuka tempat token tersebut boleh diterapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Templat 2 baris per token: (1) Gunakan untuk: peran spesifik (misal latar kartu di atas kanvas utama); (2) Hindari untuk: peran yang mirip tetapi salah (misal jangan pakai untuk latar tombol utama) (Kholmatova, 2017).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencantumkan catatan 'pasangan teks wajib: color-text-on-primary agar rasio kontras memenuhi WCAG 2.2 AA minimal 4,5:1' mencegah developer menaruh teks gelap di atas tombol biru tua. Latihan: tulis catatan penggunaan untuk 3 token status (success, warning, danger).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus perhitungan luminansi relatif WCAG (Buku 13 dan 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem token dengan aksesibilitas di Bab 8 dan dokumentasi Bab 11 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan daftar puluhan kode warna tanpa penjelasan perbedaan antara border-subtle dan border-default.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kategori Token Inti: Warna, Tipografi, Spasi, dan Elevasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci cara menyusun empat kategori token paling penting—warna, tipografi, spasi/grid, serta radius dan elevasi—untuk kebutuhan web dan aplikasi seluler.</p>
  <details>
  <summary><h3>A. Token Warna Semantik dan Status Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kelompok warna netral, aksen merek, serta status umpan balik yang otomatis menjamin keterbacaan kontras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang palet token warna semantik lengkap untuk latar, teks, garis tepi, dan status sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Empat keluarga warna semantik: Netral (canvas, surface, border, text), Merek/Aksi (primary, secondary), Status (success, warning, danger, info), serta Pasangan Kontras (on-primary, on-surface); status interaksi (hover, pressed, disabled) (W3C, 2023; Kholmatova, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pasangan token kontras</em> = penetapan dua token warna yang sengaja dirancang berpasangan (latar dan teks di atasnya) agar selalu memenuhi minimal 4,5:1 untuk teks normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) mulai dari skala netral 10–12 tingkat; (2) buat pasangan solid + subtle untuk masing-masing status (misal danger-solid dan danger-subtle); (3) uji rasio kontras tiap pasangan teks terhadap latarnya (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih menebak warna teks di atas badge peringatan kuning, sediakan pasangan color-bg-warning-subtle dengan color-text-warning-strong agar tetap terbaca tajam. Latihan: susun pasangan warna latar dan teks untuk 4 status umpan balik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori pencampuran warna HSL/OKLCH artistik (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kepatuhan aksesibilitas warna pada Bab 8 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih warna teks abu-abu terlalu muda untuk placeholder atau status nonaktif hingga nyaris tak terbaca.</p>
  </details>
  <details>
  <summary><h3>B. Token Tipografi Komposit: Ukuran, Berat, Line-Height, dan Tracking</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sifat huruf ke dalam gaya teks terstruktur yang mudah diterapkan seragam lintas halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun 6–10 token tipografi (heading, body, label, caption) dengan hierarki jelas dan nyaman dibaca di ponsel maupun desktop.</p>
  <h4>Poin bahasan</h4>
  <p>Token atomik tipografi (fontFamily, fontSize, fontWeight, lineHeight, letterSpacing) dan gaya komposit (display, heading-lg/md/sm, body-md/sm, label, caption); penggunaan satuan relatif rem di web dan sp di Android agar menghormati zoom pengguna (W3C, 2023; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Token komposit tipografi</em> = satu nama gaya teks yang sekaligus membungkus keluarga huruf, ukuran, berat, dan tinggi baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan proporsi cepat: (1) body dasar web 16 px (1 rem) dengan line-height 1,5 (24 px); (2) judul besar menggunakan line-height lebih rapat (1,2–1,25); (3) batasi jumlah ukuran teks inti agar hierarki tetap tegas (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mendefinisikan text-style-body-md (16 px / 24 px) dan text-style-label-sm (12 px / 16 px, medium) mencegah munculnya teks 13 px atau 15 px yang acak di berbagai modul. Latihan: buat tabel 7 token tipografi komposit lengkap dengan ukuran dan line-height.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sejarah jenis huruf serif dan sans-serif (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem tipografi ke adaptasi teks panjang Bahasa Indonesia di Bab 12 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ukuran piksel tetap yang mengabaikan pengaturan ukuran huruf besar dari sistem operasi pengguna.</p>
  </details>
  <details>
  <summary><h3>C. Token Spasi, Padding, Gap, dan Layout Grid</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan ritme visual harmonis dan mempermudah penyesuaian antar-layar menggunakan kelipatan spasi konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun skala token spasi berbasis 4 px/8 px serta membedakan token jarak dalam (inset) dan jarak antar-elemen (gap).</p>
  <h4>Poin bahasan</h4>
  <p>Skala dasar 4 px (4, 8, 12, 16, 24, 32, 48, 64 px); penamaan t-shirt (xs, sm, md, lg, xl) vs numerik (space-100, space-200); token breakpoint responsif untuk ponsel, tablet, dan desktop (Frost, 2016; Kholmatova, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Skala spasi 4 px</em> = deret ukuran jarak yang berakar pada kelipatan 4 piksel sehingga selaras dengan kerapatan layar web dan mobile modern.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan praktis: (1) gunakan 4–8 px untuk elemen berkerabat erat (ikon + teks); (2) gunakan 12–16 px untuk jarak dalam kartu dan antar-kolom form; (3) gunakan 24–48 px untuk memisahkan blok bagian besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menetapkan padding kartu space-md (16 px) dan jarak antar-bagian space-xl (32 px) membuat halaman terasa lapang teratur tanpa desainer perlu menebak angka piksel baru. Latihan: petakan jarak pada 1 layar daftar artikel ke skala 4 px.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori komposisi grid cetak editorial (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari aturan tata letak responsif komponen di Bab 6 dan Bab 12 (subbab E) (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur jarak ganjil seperti 13 px, 17 px, dan 23 px yang membuat tampilan tampak tidak sejajar.</p>
  </details>
  <details>
  <summary><h3>D. Token Radius Sudut, Border Width, dan Elevasi (Bayangan)</h3></summary>
  <p><strong>Catatan:</strong> Memberi karakter konsisten dan menandakan lapisan kedalaman antar-elemen seperti kartu, dropdown, dan modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan skala radius, ketebalan garis, serta 3–4 tingkat elevasi/bayangan yang jelas dan seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Token radius (none, sm, md, lg, full/pill); ketebalan border (thin 1 px, thick 2 px); tingkat elevasi (flat, raised/card, floating/dropdown, overlay/modal); cara menyesuaikan elevasi pada mode gelap memakai perbedaan kecerahan latar (Kholmatova, 2017; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Elevasi</em> = hierarki kedalaman visual untuk memisahkan elemen yang menempel di latar (kartu) dari elemen yang melayang di atasnya (modal atau menu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema 4 lapis: (1) elevasi 0 = kanvas datar; (2) elevasi 1 = kartu/container; (3) elevasi 2 = popover/dropdown/sticky bar; (4) elevasi 3 = dialog modal. Pada dark mode, naikkan tingkat terang permukaan alih-alih hanya menebalkan bayangan hitam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan radius-md (8 px) untuk input dan tombol, serta radius-lg (12 px) untuk kartu menjaga kesatuan bentuk visual tanpa sudut terlalu lancip atau terlalu bulat acak. Latihan: susun daftar 4 token elevasi beserta contoh komponen pemakainya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencahayaan 3D atau shader grafis komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan lapisan z-index pada komponen overlay di Bab 6 dan Bab 10 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi bayangan gelap tebal pada semua kotak di halaman sehingga hierarki kedalaman menjadi kabur.</p>
  </details>
  <details>
  <summary><h3>E. Token Gerak (Motion): Durasi dan Kurva Easing</h3></summary>
  <p><strong>Catatan:</strong> Menjaga animasi transisi tetap cepat, halus, responsif, dan menghormati preferensi pengurangan gerak pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan token durasi dan kurva easing sederhana untuk mikro-interaksi serta menghormati prefers-reduced-motion.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga rentang durasi (fast 100–150 ms untuk hover/toggle, normal 200–300 ms untuk modal/drawer, slow 300–500 ms untuk transisi halaman); kurva easing masuk/keluar; menonaktifkan atau memendekkan gerak saat reduced motion aktif (W3C, 2023; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Motion token</em> = konstanta waktu dan kurva percepatan animasi yang mencegah transisi antarmuka terasa tersentak atau terlalu lambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan ringkas: (1) gunakan durasi pendek untuk elemen kecil yang sering ditekan; (2) gunakan ease-out saat elemen muncul dan ease-in saat menghilang; (3) sediakan pemetaan durasi 0 ms untuk pengguna yang mengaktifkan pengurangan gerak sistem (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dropdown yang muncul dengan motion-duration-fast (120 ms) terasa gesit dibanding animasi 600 ms yang membuat pengguna menunggu. Latihan: tetapkan durasi dan kurva untuk 3 interaksi (tooltip, accordion, modal dialog).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas animasi karakter 3D atau motion graphics video.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kepatuhan aksesibilitas gerak WCAG di Bab 8 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat animasi berlama-lama pada setiap pergantian tab hingga memperlambat tugas pengguna rutin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Otomasi, Tema Ganda (Dark Mode), dan Distribusi Token</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengubah satu file definisi token JSON menjadi kode siap pakai bagi web, Android, dan iOS serta mengelola tema gelap dan multi-merek.</p>
  <details>
  <summary><h3>A. Alur Kerja Single Source of Truth dari JSON ke Multi-Platform</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan penyalinan nilai warna manual antara desainer, web developer, dan mobile engineer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur transformasi otomatis dari berkas token JSON menuju keluaran CSS, Kotlin/XML, dan Swift.</p>
  <h4>Poin bahasan</h4>
  <p>Format token agnostik platform (mengacu pola JSON terstruktur); alat transformasi seperti Style Dictionary; menghasilkan variabel CSS (:root custom properties), resource XML/Compose Android, dan ekstensi Swift iOS dalam satu pipeline CI (Mall, 2023; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pipeline token</em> = rangkaian proses otomatis yang membaca sumber JSON, memvalidasi format, dan mengompilasinya menjadi berkas siap pakai tiap platform.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lima langkah pipeline: (1) ekspor atau perbarui file tokens.json di repositori Git; (2) jalankan validasi skema dan kontras otomatis; (3) kompilasi menjadi CSS, Android, dan iOS; (4) terbitkan versi paket baru; (5) informasikan perubahan ke tim produk (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika tim desain memperbarui warna aksen di Figma lalu mengirim pull request JSON, script otomatis menghasilkan ulang berkas untuk web dan mobile tanpa salah ketik kode heksadesimal. Latihan: gambar diagram alur 5 langkah pipeline token untuk tim Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi mendalam server Jenkins atau GitLab Runner.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi token Bab 3–4 ke distribusi paket komponen Bab 14 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai token secara manual dari Figma ke tiga repositori berbeda setiap kali ada pembaruan.</p>
  </details>
  <details>
  <summary><h3>B. Merancang Tema Gelap (Dark Mode) Menggunakan Pemetaan Semantik</h3></summary>
  <p><strong>Catatan:</strong> Membuat mode gelap yang tetap nyaman dibaca tanpa sekadar membalik warna putih menjadi hitam pekat secara mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan ulang token semantik untuk tema gelap sambil menjaga rasio kontras teks dan kedalaman permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa hitam murni (#000000) dan putih murni (#FFFFFF) dapat terasa menyilaukan; pemakaian abu-abu gelap bertingkat untuk elevasi; menurunkan kejenuhan warna status agar tidak menusuk mata; uji kontras ulang di mode gelap (W3C, 2023; Kholmatova, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Theme switching</em> = penggantian kumpulan nilai pada lapisan token semantik tanpa mengubah struktur markup maupun kode komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan: (1) siapkan dua kelompok nilai semantik (light dan dark) yang mengacu skala primitive yang sama; (2) atur latar kanvas paling gelap, kartu sedikit lebih terang, modal lebih terang lagi; (3) verifikasi ulang semua pasangan teks minimal 4,5:1 (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada mode terang, kartu putih memiliki bayangan lembut di atas kanvas abu-abu muda; pada mode gelap, kartu #1E293B diletakkan di atas kanvas #0F172A sehingga kedalaman tetap terbaca jernih. Latihan: buat tabel pemetaan 5 token semantik untuk light vs dark mode.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori fisiologi retina mata secara klinis.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan arsitektur tiga lapis token Bab 3 dalam praktik nyata (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan CSS filter invert() otomatis yang justru merusak warna foto, ikon, dan kontras.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Multi-Brand dan White-Label Theming</h3></summary>
  <p><strong>Catatan:</strong> Melayani beberapa merek atau lini produk berbeda dari satu pustaka komponen inti yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan token inti bersama dari berkas tema spesifik tiap merek tanpa menggandakan kode komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Pola super-app atau platform SaaS white-label; pemisahan variabel merek (warna aksen, font heading, radius tombol) vs struktur interaksi tetap; pengujian visual lintas seluruh tema sebelum rilis (Mall, 2023; Kholmatova, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>White-label theming</em> = kemampuan mengganti identitas visual seluruh aplikasi hanya dengan menukar paket token merek pada satu basis kode komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah arsitektur: (1) identifikasi atribut mana yang boleh berbeda antar-merek (biasanya warna primer, radius, huruf); (2) kunci tata letak, ukuran target sentuh, dan pola aksesibilitas agar tetap seragam; (3) jalankan pratinjau Storybook dengan pemilih tema (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua lini produk—layanan logistik biru dan layanan makanan hijau—tetap berbagi 100% kode tombol, form, dan tabel dengan menukar hanya berkas tema masing-masing. Latihan: tentukan 4 token yang boleh berbeda dan 3 aspek yang harus dikunci lintas merek.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi hukum merek dagang.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan studi kasus ekosistem Tokopedia dan Gojek di Bab 1 dan 17 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat percabangan repositori (fork) penuh untuk tiap merek baru hingga pemeliharaan menjadi dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Otomatis dan Deteksi Token Usang (Deprecation)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kebersihan basis kode saat nama token diubah atau dihentikan tanpa mendadak merusak layar tim produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur penghentian token secara bertahap dengan alias sementara dan peringatan konsol.</p>
  <h4>Poin bahasan</h4>
  <p>Menghindari penghapusan mendadak (breaking change); penggunaan metadata deprecated dengan petunjuk token pengganti; pelacakan otomatis pemakaian token lama di repositori produk (Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Deprecation</em> = penandaan bahwa suatu token atau komponen masih berjalan sementara tetapi akan dihapus pada rilis mayor berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi skema JSON 3 langkah: (1) periksa tipe data dan kelengkapan properti value serta type; (2) verifikasi seluruh referensi alias menuju token aktif yang benar-benar ada; (3) tandai properti metadata deprecated berisi pointer ke nama token pengganti sebelum dikompilasi (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah nama color-btn-blue menjadi color-bg-action-primary dengan menyimpan alias sementara selama 2 rilis mencegah layar checkout tim lain tiba-tiba kehilangan warna. Latihan: tulis catatan migrasi 3 baris untuk satu token yang diganti namanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat migrasi codemod AST tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kebijakan versioning semantik pada Bab 14 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti nama 50 token sekaligus dalam satu rilis minor tanpa pemberitahuan.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Kepadatan Informasi (Density Modes): Compact vs Comfortable</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pilihan kerapatan tampilan bagi aplikasi enterprise padat tabel versus aplikasi konsumen santai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun varian kepadatan (compact, default, spacious) hanya melalui pengubahan token spasi dan tinggi baris.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan density mode dibutuhkan (dashboard admin, kasir, analitik data vs aplikasi mobile konsumen); token yang berubah (padding tabel, tinggi baris, gap form); menjaga ukuran target sentuh minimum tetap aman di perangkat layar sentuh (Frost, 2016; W3C, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Density mode</em> = kumpulan nilai token spasi alternatif yang membuat antarmuka lebih padat data atau lebih lapang tanpa mengubah komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skala praktis: (1) Comfortable: tinggi kontrol 44–48 px untuk layar sentuh mobile; (2) Default: tinggi kontrol 40 px untuk web umum; (3) Compact: tinggi kontrol 32 px hanya untuk desktop mouse padat tabel (tetap jaga keterbacaan huruf) (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dashboard operasional gudang menyediakan mode Compact agar operator bisa memindai 20 baris pesanan sekaligus tanpa menggulir panjang di layar laptop. Latihan: tentukan nilai tinggi tombol dan padding baris tabel untuk mode Default vs Compact.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompresi data jaringan atau virtual scrolling DOM.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi token spasi di Bab 4 dan pola tabel data di Bab 10 (subbab E) (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai mode Compact super sempit pada layar ponsel sehingga pengguna sering salah ketuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Arsitektur Komponen Inti: Dari Tombol hingga Formulir</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas anatomi, status interaksi, dan praktik terbaik merancang komponen paling sering dipakai di seluruh produk digital.</p>
  <details>
  <summary><h3>A. Anatomi Komponen: Container, Label, Ikon, dan Slot</h3></summary>
  <p><strong>Catatan:</strong> Memecah struktur internal setiap komponen agar ukuran, jarak, dan perilakunya dapat dijelaskan tanpa ambiguitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan anatomi komponen secara visual dengan penanda nomor bagian yang jelas.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian wajib anatomi (container luar, ikon awal/akhir, label utama, teks bantu/subteks, indikator status); batasan panjang teks dan perilaku pemotongan (truncation vs wrapping); keselarasan vertikal elemen (Frost, 2016; Kholmatova, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Anatomi komponen</em> = diagram dan daftar terstruktur seluruh elemen internal pembentuk sebuah komponen beserta aturan opsional atau wajibnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dokumentasi: (1) gambar komponen besar dengan nomor 1, 2, 3 pada tiap elemen; (2) jelaskan mana bagian wajib dan mana opsional; (3) tuliskan aturan saat teks label melampaui lebar maksimum (wrapping 2 baris atau elipsis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada anatomi komponen Text Input: (1) Label wajib di atas, (2) Container input, (3) Ikon awal opsional, (4) Nilai/placeholder, (5) Ikon aksi akhir opsional, dan (6) Helper/error text di bawah. Latihan: buat daftar anatomi 5 bagian untuk komponen Alert Banner.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan SVG ikon artistik dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi spesifikasi komponen di Bab 7 dan dokumentasi Bab 11 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan bagian ikon dan label tanpa jarak tetap sehingga tampilan berubah-ubah di setiap halaman.</p>
  </details>
  <details>
  <summary><h3>B. Komponen Aksi: Button, Icon Button, dan Link</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hierarki aksi di layar selalu tegas sehingga pengguna langsung mengenali tindakan utama versus tindakan pendukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang varian tombol (primary, secondary, tertiary/ghost, destructive) dan membedakan pemakaian button versus link.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan satu aksi utama per area pandang; pemakaian button untuk menjalankan aksi/kirim data vs link untuk berpindah halaman; ukuran (sm, md, lg); status loading dan pencegahan klik ganda; icon-only button wajib memiliki label aksesibel (Pickering, 2019; Kholmatova, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Hierarki tombol</em> = pembedaan bobot visual tombol guna membantu pengguna memprioritaskan tindakan terpenting tanpa ragu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan: (1) Primary solid untuk aksi utama tunggal; (2) Secondary outline/subtle untuk aksi pendamping; (3) Ghost/text untuk aksi ringan; (4) Destructive merah hanya untuk hapus/batal permanen (Pickering, 2019).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada dialog konfirmasi hapus berkas, tombol Batal memakai varian secondary dan Hapus Permanen memakai destructive agar pengguna terhindar dari salah tekan. Latihan: tentukan varian button atau link untuk 5 elemen aksi pada halaman keranjang belanja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi microcopy tombol untuk A/B testing konversi (Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan aturan fokus dan aksesibilitas di Bab 8 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh tiga tombol solid berwarna menyala berdampingan dalam satu kartu sehingga tidak ada fokus utama.</p>
  </details>
  <details>
  <summary><h3>C. Komponen Input Formulir: Text, Select, Checkbox, Radio, dan Toggle</h3></summary>
  <p><strong>Catatan:</strong> Merancang elemen pengumpulan data pengguna yang jelas, mudah dipindai, dan tahan kesalahan input.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kontrol formulir yang tepat berdasarkan jumlah pilihan dan kebutuhan umpan balik seketika.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan memakai radio (2–5 opsi saling eksklusif) vs select dropdown (&gt; 5 opsi) vs checkbox (multi-pilihan) vs toggle switch (pengaturan instan aktif/nonaktif); label selalu terlihat di atas kolom (bukan menggantung hanya pada placeholder); format helper text dan error (Pickering, 2019; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Kontrol input</em> = komponen interaktif untuk menerima, memilih, atau mengubah nilai data dari pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: (1) 1 opsi on/off instan = toggle; (2) 2–5 pilihan tunggal = radio; (3) pilihan ganda = checkbox; (4) &gt; 6–7 pilihan tunggal = dropdown atau combobox dengan pencarian (Pickering, 2019).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyembunyikan pilihan 'Metode Pembayaran' (QRIS, Transfer, COD) di dalam dropdown memaksa 1 klik ekstra; menampilkannya sebagai radio card langsung mempercepat pemindaian. Latihan: tentukan kontrol input paling tepat untuk 4 kolom formulir registrasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pustaka validasi form spesifik seperti Zod/Yup.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pola formulir kompleks pada Bab 10 (subbab C) (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai placeholder sebagai pengganti label sehingga pengguna lupa apa isi kolom begitu mulai mengetik.</p>
  </details>
  <details>
  <summary><h3>D. Komponen Umpan Balik: Alert, Banner, Toast, Badge, dan Skeleton</h3></summary>
  <p><strong>Catatan:</strong> Memberi informasi status sistem yang proporsional tanpa memutus konsentrasi atau menutupi aksi penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih komponen feedback yang pas berdasarkan urgensi pesan dan apakah pesan perlu ditindaklanjuti.</p>
  <h4>Poin bahasan</h4>
  <p>Toast sementara (konfirmasi ringan non-kritis), Banner/Alert inline (peringatan penting yang tetap terlihat hingga selesai), Modal Dialog (keputusan kritis yang memblokir), Badge/Tag (label status ringkas), Skeleton loader (antisipasi tata letak saat memuat) (Kholmatova, 2017; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Feedback component</em> = elemen antarmuka yang memberi tahu pengguna mengenai perubahan status, hasil tindakan, atau kondisi pemuatan data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks urgensi: (1) info ringan berhasil = toast 3–5 detik; (2) error validasi/gangguan layanan = alert banner statis di halaman; (3) aksi permanen berisiko tinggi = dialog konfirmasi (Pickering, 2019).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jangan taruh pesan error transaksi gagal pembayaran ke dalam toast 3 detik yang keburu menghilang sebelum pengguna sempat membaca alasan kegagalan. Latihan: pilih komponen umpan balik terbaik untuk 4 situasi aplikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas push notification tingkat sistem operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kejelasan status sistem sesuai prinsip evaluasi heuristik (Buku 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk empat toast sekaligus di sudut layar hingga menutupi tombol navigasi utama.</p>
  </details>
  <details>
  <summary><h3>E. Status Interaksi Lengkap: Default, Hover, Focus, Active, Disabled, Loading</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan semua keadaan komponen secara tuntas agar tidak ada celah tampilan yang harus ditebak oleh developer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi matriks 6–7 status interaksi dasar untuk komponen interaktif sebelum diserahkan ke rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Default, Hover (mouse melintas), Focus-visible (fokus keyboard jelas), Active/Pressed (saat ditekan), Disabled (tidak dapat dipakai sementara), Loading (sedang memproses), Error/Invalid (input tidak sah); mengapa fokus keyboard tidak boleh dihapus (W3C, 2023; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>State matrix</em> = daftar menyeluruh perubahan visual dan perilaku komponen terhadap berbagai interaksi pengguna maupun kondisi sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist sebelum handoff: (1) pastikan focus ring kontras terhadap latar; (2) pastikan hover hanya memberi petunjuk halus tanpa menggeser ukuran elemen; (3) pada loading, cegah klik berulang tetapi pertahankan lebar tombol agar tidak melompat (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjaga lebar tombol tetap stabil saat label 'Bayar Sekarang' berganti menjadi spinner loading mencegah tata letak bergeser mendadak. Latihan: lengkapi 6 status visual untuk komponen Checkbox dan Select.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas state machine XState di sisi kode.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai dalam spesifikasi prop Bab 7 dan pengujian visual Bab 13 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menggambar status Default di Figma lalu membiarkan status Hover, Focus, dan Error tidak terdefinisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Varian, Prop API, dan Kompatibilitas Desain-Kode</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu merancang antarmuka pemrograman (API) komponen yang rapi, konsisten di seluruh pustaka, dan selaras antara Figma Variants dengan prop React/Flutter/Swift.</p>
  <details>
  <summary><h3>A. Merancang Prop API yang Konsisten Lintas Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penamaan prop berbeda-beda pada komponen serupa (misal size vs dimension atau disabled vs isDisabled).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan kamus konvensi nama prop standar untuk seluruh pustaka komponen tim.</p>
  <h4>Poin bahasan</h4>
  <p>Keseragaman nilai enum (size: sm | md | lg; tone: neutral | info | success | warning | danger); pola boolean konsisten (isDisabled, isLoading); penanganan nilai default yang aman agar komponen langsung berjalan dengan sedikit konfigurasi (Frost, 2016; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Component API</em> = kontrak publik berupa nama prop, tipe nilai, dan perilaku bawaan yang dipakai pengembang untuk mengonfigurasi sebuah komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat aturan kontrak: (1) satu konsep, satu nama di seluruh komponen; (2) gunakan tipe union/enum ketat alih-alih string bebas; (3) dokumentasikan nilai default secara eksplisit; (4) hindari mengganti arti prop yang sudah ada (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika Button memakai size='sm'|'md'|'lg' dan Input memakai size='small'|'medium'|'large', developer akan terus melakukan salah ketik; menyeragamkannya ke sm/md/lg mempercepat kerja. Latihan: seragamkan penamaan prop 3 komponen berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan REST API atau GraphQL backend.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan keterbacaan tabel prop di dokumentasi Storybook Bab 9 dan Bab 11 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah dua prop berbeda yang mengatur hal sama pada satu komponen.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Figma Variants dan Component Properties dengan Efisien</h3></summary>
  <p><strong>Catatan:</strong> Mencegah ledakan jumlah varian (ratusan kotak tombol duplikat) dengan memanfaatkan fitur properti teks, boolean, dan instance swap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas ukuran file library Figma secara drastis sambil tetap memudahkan desainer memakai komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan Variants (mengubah gaya dasar/status) vs Boolean properties (tampilkan/sembunyikan ikon) vs Text properties (ubah label langsung) vs Instance swap (ganti ikon); batas matriks varian yang masih sehat (Frost, 2016; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ledakan varian</em> = kondisi di mana kombinasi semua prop menghasilkan ratusan hingga ribuan frame dalam satu komponen Figma sehingga lambat dibuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teknik perampingan: (1) gunakan Variants hanya untuk dimensi yang benar-benar mengubah struktur/warna utama; (2) pindah toggle ikon opsional ke Boolean property; (3) pindah variasi teks ke Text property agar tidak membuat varian baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan memindahkan status ikon kiri/kanan ke Boolean dan Instance swap, satu set tombol 240 varian dapat dipangkas menjadi hanya 36 varian yang jauh lebih ringan dan mudah dirawat. Latihan: identifikasi properti mana yang sebaiknya jadi Boolean pada komponen Card.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur tutorial pemula menggambar vektor di Figma.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga sinkronisasi Figma dan kode sejak Bab 2 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menduplikasi seluruh set tombol hanya karena ingin mengubah warna ikon di dalamnya.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Slot Konten Dinamis dan Sub-Komponen</h3></summary>
  <p><strong>Catatan:</strong> Memberi keleluasaan bagi desainer dan pengembang menyusun konten bervariasi tanpa mematahkan komponen induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pola slot terstruktur untuk header, body, dan footer pada komponen kontainer seperti Modal dan Card.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep slot/children (area fleksibel dalam komponen); keuntungan dibanding mengunci konten teks kaku; menandai area slot secara jelas pada Figma dan contoh kode; menghindari detach instance di tim produk (Frost, 2016; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Slot</em> = ruang penampung yang disediakan komponen induk agar tim produk dapat menyisipkan komponen lain yang relevan tanpa mengubah kode inti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pola slot: (1) pisahkan bingkai stabil (padding, border, radius, tombol tutup) dari konten dinamis; (2) izinkan komponen anak masuk ke slot body; (3) tulis panduan batasan isi agar tata letak tidak pecah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah komponen Modal Dialog dengan slot body fleksibel bisa menampung formulir login, rincian transaksi, maupun pilihan alamat tanpa perlu membuat tiga komponen modal terpisah. Latihan: rancang 3 slot pada komponen Drawer samping.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manipulasi DOM tingkat rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan prinsip komposisi di Bab 2 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa desainer melakukan detach instance setiap kali ingin memasukkan baris info tambahan ke dalam kartu.</p>
  </details>
  <details>
  <summary><h3>D. Konten Ekstrem: Teks Panjang, Tanpa Data, dan Responsivitas</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan desain komponen pada kondisi nyata yang jauh dari teks contoh ideal 'teks contoh tiruan'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa setiap komponen terhadap 5 kasus batas konten sebelum komponen dinyatakan siap produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Teks label sangat panjang (umum pada terjemahan Bahasa Indonesia/Jerman), nilai angka besar (harga jutaan/miliaran Rupiah), gambar berasio aneh, kondisi kosong (empty state), serta layar ponsel sempit 320–360 px (Frost, 2016; W3C, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Stress test komponen</em> = pengujian visual dengan konten ekstrem guna menemukan titik patah tata letak lebih awal di ruang desain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lima kasus uji wajib: (1) teks 2x lebih panjang dari perkiraan; (2) harga Rp999.999.999; (3) teks 1 kata sangat pendek; (4) data kosong atau gagal muat gambar; (5) lebar kontainer 320 px (Frost, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol 'Simpan' terlihat pas di desain, tetapi ketika dipakai sebagai 'Konfirmasi dan Lanjutkan Pembayaran' di ponsel 360 px, teksnya meluap keluar batas; menetapkan aturan wrapping atau min-height memperbaiki cacat itu sejak awal. Latihan: stress test 1 kartu produk dengan harga miliaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji beban server backend (stress testing jaringan).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung persiapan lokalisasi dan aksesibilitas reflow di Bab 8 dan 12 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui komponen hanya dengan nama contoh 'Budi' dan harga 'Rp10.000'.</p>
  </details>
  <details>
  <summary><h3>E. Penulisan Spesifikasi Handoff dan Kontrak Perilaku</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan interaksi keyboard, transisi, dan respons layar yang tidak tampak dari gambar statis semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis lembar spesifikasi singkat 1 halaman yang menjawab seluruh pertanyaan developer saat implementasi.</p>
  <h4>Poin bahasan</h4>
  <p>Lima komponen spesifikasi perilaku: anatomi &amp; token, matriks varian/prop, perilaku keyboard/fokus, transisi/responsivitas, serta edge cases (overflow/error) (Kholmatova, 2017; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Spesifikasi perilaku</em> = uraian tertulis mengenai bagaimana komponen merespons klik, ketukan, tombol keyboard, perubahan ukuran layar, dan data ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Templat ringkas: (1) tautan Figma + daftar token yang dipakai; (2) perilaku tiap status; (3) interaksi keyboard (Tab, Enter, Space, Escape); (4) aturan pemotongan teks; (5) daftar kasus batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menulis 'saat dibuka, fokus pindah ke judul dialog; menekan Escape menutup modal dan mengembalikan fokus ke tombol pemicu' mencegah 3 bug aksesibilitas sebelum kode pertama ditulis. Latihan: buat spesifikasi perilaku 5 butir untuk komponen Dropdown Menu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail implementasi framework CSS tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan komponen agar siap diuji aksesibilitasnya di Bab 8 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gambar layar statis di Figma sudah cukup menjelaskan semua interaksi dinamis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aksesibilitas Terintegrasi di Tingkat Design System</h2></summary>
<p><strong>Catatan:</strong> Bab ini menekankan keuntungan strategis membangun kepatuhan aksesibilitas sekali di dalam komponen inti sehingga ratusan halaman produk otomatis menjadi lebih inklusif.</p>
  <details>
  <summary><h3>A. Mengapa Aksesibilitas Harus Dibangun di Komponen Inti</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi beban tim fitur dengan menyelesaikan sebagian besar kriteria WCAG dasar langsung pada fondasi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pembagian tanggung jawab aksesibilitas antara tim design system dan tim produk pemakai.</p>
  <h4>Poin bahasan</h4>
  <p>Manfaat 'built-in accessibility': fokus ring otomatis, kontras token teruji, ARIA dasar benar, target sentuh aman; hal yang tetap menjadi tanggung jawab tim produk (urutan heading halaman, alt text gambar spesifik, alur tugas keseluruhan) (Pickering, 2019; W3C, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Aksesibilitas bawaan</em> = kepatuhan teknis yang dikemas di dalam komponen bersama sehingga pemakai komponen tidak perlu merakit ulang dari nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembagian peran 2 lapis: (1) Tim Sistem menjamin kontras token, fokus keyboard, semantik HTML, dan ukuran sentuh; (2) Tim Produk menjamin label bermakna, urutan baca logis, dan teks alternatif kontekstual (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika komponen Button sudah memakai elemen native button dengan target sentuh 44x44 px dan focus ring jelas, 50 tim fitur otomatis terlindungi dari cacat tersebut. Latihan: pisahkan 4 isu aksesibilitas ke tanggung jawab Tim Sistem atau Tim Produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh daftar kriteria sukses WCAG 2.2 secara penuh (cakupan Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 14 (Aksesibilitas) ke dalam implementasi nyata pustaka komponen Buku 16 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan memakai design system aksesibel berarti halaman akhir otomatis 100% bebas cacat tanpa uji.</p>
  </details>
  <details>
  <summary><h3>B. Menjamin Kontras Token dan Dukungan High Contrast</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi rasio kontras pada tingkat token agar kombinasi teks dan latar yang tidak aman tidak pernah lolos ke rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pengujian kontras otomatis pada pasangan token warna untuk mode terang dan gelap.</p>
  <h4>Poin bahasan</h4>
  <p>Standar dasar 4,5:1 teks normal dan 3:1 teks besar/batas UI sesuai WCAG 2.2 AA; memelihara pasangan token eksplisit; menguji tampilan Windows Forced Colors agar garis batas komponen tetap tampak (W3C, 2023; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Guardrail kontras</em> = aturan validasi otomatis yang menolak perubahan nilai token warna bila pasangan teks-latarnya turun di bawah ambang rasio minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist token warna: (1) uji semua pasangan text + background; (2) uji ikon kontrol dan border input (minimal 3:1); (3) jangan hilangkan border transparan yang dibutuhkan mode kontras tinggi (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan kecerahan warna abu-abu teks bantuan dari #94A3B8 ke #64748B di atas latar putih langsung menaikkan keterbacaan di seluruh formulir produk sekaligus memenuhi standar AA. Latihan: periksa 3 pasangan warna tombol di desain Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus matematika luminansi relatif secara penuh (Buku 13 dan 14).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi token warna semantik Bab 4 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai warna teks lembut demi kesan minimalis hingga gagal terbaca di luar ruangan atau layar redup.</p>
  </details>
  <details>
  <summary><h3>C. Navigasi Keyboard, Focus Ring, dan Target Sentuh Aman</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap komponen interaktif memiliki indikator fokus seragam dan ukuran area ketuk nyaman di perangkat seluler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan spesifikasi ukuran minimum target sentuh dan gaya focus-visible seragam untuk seluruh sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Pemakaian focus-visible agar ring fokus tajam bagi pengguna keyboard tanpa mengganggu pengguna mouse; target minimum WCAG 2.2 SC 2.5.8 (24x24 CSS px) dan rekomendasi praktis mobile (44x44 pt / 48x48 dp); navigasi tombol panah pada widget komposit (W3C, 2023; Pickering, 2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Focus-visible token</em> = gaya garis tepi luar standar (biasanya 2 px solid dengan offset 2 px) yang seragam pada semua komponen interaktif sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan implementasi: (1) sediakan token outline-focus terpisah dari warna merek bila perlu kontras tinggi; (2) jaga ruang aman (hit area) di sekitar ikon kecil agar mudah diketuk jari; (3) uji alur Tab dan Escape pada semua overlay (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ikon tutup (X) modal berukuran visual 16 px dibungkus tombol transparan 44x44 px sehingga tetap terlihat rapi namun mudah ditekan jari tanpa meleset. Latihan: rancang spesifikasi token fokus untuk latar terang dan gelap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas panduan pembaca layar secara teknis rinci per OS (Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi status interaksi Bab 6 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus outline fokus bawaan browser di reset CSS global tanpa menggantinya.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Semantik HTML dan Dukungan Pembaca Layar</h3></summary>
  <p><strong>Catatan:</strong> Membangun komponen di atas elemen HTML native yang benar sebelum menambahkan atribut ARIA tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan komponen inti seperti Button, Input, Dialog, dan Table memakai elemen semantik tepat dan atribut label yang tidak hilang.</p>
  <h4>Poin bahasan</h4>
  <p>Wajibkan label terhubung pada setiap Input; gunakan elemen native button, nav, dialog; beri prop ariaLabel wajib pada komponen IconButton; pastikan pesan error form terhubung via aria-describedby (Pickering, 2019; W3C, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Semantik bawaan</em> = penggunaan tag HTML asli sesuai perannya sehingga keyboard dan pembaca layar bekerja otomatis tanpa skrip tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist komponen inti: (1) Button menggunakan tag button bukan div; (2) IconButton menolak kompilasi/peringatan jika label teks kosong; (3) Alert dan Toast memakai role yang sesuai (status/alert) (Pickering, 2019).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjadikan properti label wajib di TypeScript pada komponen IconButton mencegah developer lupa memberi nama aksesibel bagi tombol ikon keranjang atau hapus. Latihan: tulis 3 aturan semantik wajib untuk komponen Accordion.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh algoritma Accessible Name W3C (Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan spesifikasi perilaku Bab 7 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat komponen tab atau dropdown murni dari tag div tanpa dukungan keyboard maupun peran ARIA.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Aksesibilitas Otomatis di Pipeline Komponen</h3></summary>
  <p><strong>Catatan:</strong> Memasang pemeriksaan otomatis pada setiap komponen di Storybook agar regresi aksesibilitas tertangkap sebelum rilis paket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan pengujian aksesibilitas dasar (axe) ke dalam alur tinjauan pull request pustaka komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Peran addon aksesibilitas di Storybook (misal addon-a11y berbasis axe-core); batas alat otomatis (menangkap sekitar 30–40% masalah teknis, sisanya tetap butuh uji keyboard dan pembaca layar manual); menjadikan nol pelanggaran kritis sebagai syarat merge (W3C, 2023; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>A11y CI gate</em> = pemeriksaan otomatis dalam repositori yang memberi peringatan atau memblokir perubahan komponen bila ditemukan pelanggaran aksesibilitas dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur panel addon-a11y di Storybook: (1) buka panel Accessibility pada setiap varian cerita komponen; (2) periksa temuan kontras, label kosong, dan peran ARIA yang gagal di tab Violations; (3) perbaiki langsung di kode komponen hingga tab Violations bersih sebelum membuka pull request (W3C, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat seorang kontributor mengganti kontras teks label input menjadi terlalu pudar, panel aksesibilitas langsung memberi tanda merah sebelum perubahan sempat diterbitkan ke seluruh produk. Latihan: susun daftar 4 cek manual wajib untuk setiap PR komponen baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi detail runner CI cloud spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke penggunaan Storybook pada Bab 9 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lampu hijau tes otomatis menjamin komponen sudah nyaman digunakan penyandang disabilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Component Library dan Ekosistem Storybook</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara membangun ruang kerja pengembangan komponen yang terisolasi menggunakan Storybook untuk menguji, mendokumentasikan, dan membagikan komponen kepada seluruh tim.</p>
  <details>
  <summary><h3>A. Mengapa Mengembangkan Komponen Secara Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri kebiasaan mengetes komponen hanya di dalam halaman produksi yang penuh ketergantungan API dan state bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat lingkungan workbench terisolasi bagi kecepatan pembuatan, debugging, dan peninjauan desain.</p>
  <h4>Poin bahasan</h4>
  <p>Kesulitan meniru kondisi error atau loading di dalam aplikasi penuh; keunggulan workbench (fokus satu komponen, mudah melihat semua varian berdampingan, menjadi ruang tinjauan bersama desainer-developer) (Frost, 2016; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Component workbench</em> = lingkungan terpisah dari aplikasi utama tempat setiap komponen UI dirender, diuji, dan didokumentasikan secara mandiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah adopsi: (1) mulai dari 3 komponen inti paling sering dipakai (Button, Input, Card); (2) buat satu halaman per komponen yang menampilkan seluruh varian dan status; (3) bagikan tautan pratinjau ke tim desain untuk ulasan cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daripada harus login dan mengisi 5 langkah keranjang belanja hanya untuk melihat tampilan state Error pada modal pembayaran, Storybook menampilkannya dalam satu klik. Latihan: sebutkan 3 kondisi komponen yang sulit direproduksi di aplikasi utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan mendalam framework React, Vue, atau Angular.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan filosofi Pattern Lab dari Brad Frost (2016) ke praktik industri modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pemanggilan API database langsung ke dalam komponen tombol atau kartu presentasi.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Story yang Baik dan Pola CSF</h3></summary>
  <p><strong>Catatan:</strong> Menulis skenario tampilan (stories) yang tidak hanya memamerkan kasus sempurna, tetapi juga kondisi batas dan error.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun 4–6 story esensial untuk sebuah komponen dengan kontrol interaktif yang jelas.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur meta + export story; story wajib (Default, Semua Varian, Loading, Disabled, Error, Teks Panjang); pemanfaatan Controls/Args agar desainer dan PM bisa mencoba nilai prop langsung di browser (Frost, 2016; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Story</em> = satu rekaman skenario tampilan komponen pada kombinasi nilai prop tertentu yang dapat dibuka ulang kapan saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekomendasi daftar story: (1) Default (penggunaan umum); (2) Variants (primary/secondary/dst.); (3) Sizes; (4) States (loading/disabled/error); (5) ExtremeContent (teks panjang Bahasa Indonesia) (Frost, 2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan story 'LongIndonesianLabel' pada komponen Tab memastikan teks seperti 'Riwayat Pembayaran Tagihan' tidak memotong tata letak sebelum rilis. Latihan: tulis daftar 5 story wajib untuk komponen Alert Banner.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks konfigurasi lanjutan bundler Vite atau Webpack.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengujian visual dan interaksi pada Bab 13 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menulis satu story 'Default' tanpa pernah mendokumentasikan status error atau teks panjang.</p>
  </details>
  <details>
  <summary><h3>C. Dokumentasi Otomatis Props, JSDoc, dan MDX di Storybook</h3></summary>
  <p><strong>Catatan:</strong> Membuat dokumentasi hidup yang otomatis mengikuti perubahan kode sehingga tidak cepat usang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun halaman docs komponen gabungan antara tabel prop otomatis dan panduan naratif singkat.</p>
  <h4>Poin bahasan</h4>
  <p>Mengambil deskripsi prop dan tipe data langsung dari komentar kode/TypeScript (autodocs); menambahkan narasi kapan pakai/jangan pakai lewat MDX; menyediakan tombol salin potongan kode siap pakai (Mall, 2023; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Living documentation</em> = dokumentasi komponen yang dihasilkan dan diperbarui langsung dari basis kode sumber yang sama dengan produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur autodocs teknis di Storybook: (1) lengkapi komentar JSDoc pada tiap antarmuka TypeScript props termasuk nilai default; (2) aktifkan tag autodocs pada berkas cerita utama; (3) sematkan blok ArgTypes dan Source agar pengembang langsung melihat tanda tangan API dan cuplikan impor terbaru (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika developer menambahkan prop baru 'isCompact' disertai komentar JSDoc singkat, tabel dokumentasi Storybook langsung terbarui otomatis tanpa harus menyunting wiki terpisah. Latihan: susun kerangka 5 bagian halaman Docs untuk komponen Badge.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penerbitan situs dokumentasi statis khusus pemasaran.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan strategi portal dokumentasi di Bab 11 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Memelihara dua tabel prop terpisah di kode dan Notion sehingga isinya cepat berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan Pratinjau Desain Figma dengan Storybook</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kedua dunia sehingga desainer memeriksa implementasi asli tanpa pindah banyak tab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menautkan tautan Figma ke Storybook dan memanfaatkan tinjauan desain visual sebelum kode di-merge.</p>
  <h4>Poin bahasan</h4>
  <p>Menyematkan tautan frame Figma di halaman story; membandingkan jarak token, ukuran font, dan warna aktual di browser terhadap spesifikasi desain; review PR visual berbasis tautan preview (Mall, 2023; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design review preview</em> = situs pratinjau sementara yang otomatis terbit untuk setiap pull request komponen agar desainer dapat mengecek hasil nyata di browser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur verifikasi 3 langkah: (1) developer membuka PR komponen beserta tautan Storybook preview; (2) desainer menguji semua varian, hover, dan tampilan mobile langsung di browser; (3) berikan umpan balik spesifik pada jarak/warna sebelum merge (Mall, 2023).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan bahwa garis bawah tab aktif bergeser 2 px terlalu tinggi saat tinjauan Storybook PR jauh lebih mudah diperbaiki daripada menemukannya sesudah masuk ke 12 halaman produksi. Latihan: buat daftar 4 poin tinjauan cepat desainer di Storybook.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya langganan cloud hosting pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kolaborasi paralel desain-rekayasa dari Bab 2 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu sampai akhir kuartal baru memeriksa apakah tampilan komponen di kode sesuai dengan desain.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Interaksi dan Play Function Dasar</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perilaku klik, buka-tutup dropdown, dan perpindahan fokus benar-benar bekerja di dalam komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skenario uji interaksi singkat pada story (misal klik tombol -> dialog muncul -> tekan Escape -> tertutup).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan tampilan statis vs interaksi dinamis; simulasi tindakan pengguna (click, type, press Tab/Escape); menangkap regresi interaksi penting sejak awal sebelum komponen masuk aplikasi utama (Pickering, 2019; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Interaction test</em> = skrip verifikasi otomatis yang menjalankan tindakan pengguna nyata di atas komponen terisolasi lalu memeriksa hasil DOM yang diharapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur play function Storybook: (1) tangkap elemen kanvas menggunakan kueri berbasis peran aksesibel seperti getByRole; (2) jalankan simulasi aksi dengan utilitas userEvent secara berurutan; (3) verifikasi perubahan atribut DOM melalui assertion eksplisit agar tiap cerita langsung teruji saat dirender (Pickering, 2019).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada cerita InputPencarian, play function mengetik kata kunci meja, memverifikasi tombol hapus teks muncul, lalu mengekliknya dan memastikan nilai kolom kembali kosong. Latihan: susun urutan kueri, aksi userEvent, dan assertion untuk cerita ToggleSwitch.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian end-to-end penuh transaksi backend.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi pengujian menyeluruh pada Bab 13 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya apakah komponen berhasil dirender tanpa error tanpa pernah mengecek apakah tombolnya berfungsi.</p>
  </details>
  <details>
  <summary><h3>F. Alternatif &amp; Konteks Mobile (Widgetbook/Preview Native)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa konsep workbench komponen berlaku pula untuk aplikasi native Android, iOS, dan Flutter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pola katalog komponen terisolasi di platform non-web dengan prinsip yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip serupa di ekosistem mobile (aplikasi katalog/showcase internal, Flutter Widgetbook, SwiftUI Previews, Compose Previews); menjaga kesetaraan varian dan token antara Storybook web dan katalog mobile (Frost, 2016; Mall, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Component catalog mobile</em> = aplikasi internal atau fitur pratinjau IDE yang merender seluruh komponen native lintas ukuran layar dan tema.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelarasan lintas platform: (1) gunakan daftar nama komponen dan varian identik sebagai panduan utama; (2) sediakan pratinjau light/dark mode dan font besar (accessibility scaling); (3) perbarui katalog tiap kali komponen native dirilis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim mobile memakai aplikasi showcase kecil yang memungkinkan PM mengetuk tombol dan mencoba mode font besar di ponsel asli tanpa harus menembus alur transaksi rumit. Latihan: buat daftar 4 komponen prioritas untuk katalog mobile tim Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks coding spesifik Jetpack Compose atau SwiftUI.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi multi-platform dari Bab 5 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dokumentasi hidup hanya untuk web sementara tim Android dan iOS dibiarkan tanpa rujukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pattern Library dan Pola Interaksi Lintas Halaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas komponen atomik menjadi pattern library yang menangkap pola interaksi berulang seperti navigasi, pencarian, formulir multi-langkah, dan penanganan status kosong.</p>
  <details>
  <summary><h3>A. Perbedaan Component Library dan Pattern Library</h3></summary>
  <p><strong>Catatan:</strong> Membedakan komponen antarmuka terisolasi dari pola solusi untuk masalah interaksi pengguna yang berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan aset desain ke dalam component library atau pattern library secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi pola interaksi; peran konteks tugas pengguna; relasi komposisi antara beberapa komponen; kapan sebuah pola layak didokumentasikan sebagai standar global.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Component library memuat blok pembangun tunggal seperti tombol atau input, sedangkan pattern library mendokumentasikan kombinasi komponen dan aturan perilaku untuk tujuan pengguna tertentu (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi masalah interaksi yang muncul di minimal tiga fitur berbeda. 2. Petakan komponen penyusun pola. 3. Tetapkan aturan perilaku, urutan fokus, dan teks mikro standar. 4. Publikasikan contoh baik dan contoh salah berdampingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alur verifikasi kode OTP menggabungkan input numerik, penghitung waktu mundur, tombol kirim ulang, dan pesan kesalahan. Latihan: pilih dua alur di aplikasi favorit Anda lalu klasifikasikan mana komponen dan mana pola.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak estetika mikro atau teori warna (dibahas di Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan inventaris Atomic Design di Bab 2 dengan dokumentasi sistem di Bab 11 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan setiap halaman fitur unik ke dalam pattern library sehingga dokumentasi kehilangan fokus.</p>
  </details>
  <details>
  <summary><h3>B. Pola Navigasi, Breadcrumb, dan Pencarian</h3></summary>
  <p><strong>Catatan:</strong> Standarisasi pola orientasi pengguna agar perpindahan antarhalaman tetap konsisten pada aplikasi berskala besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pedoman navigasi atas, navigasi samping, tab, breadcrumb, dan bilah pencarian yang seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki informasi maksimal tiga tingkat; perilaku sticky header saat gulir; status aktif yang jelas; pencarian dengan saran otomatis dan filter bertingkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola navigasi adalah struktur kontrol yang menjawab posisi pengguna saat ini, tujuan yang tersedia, dan cara kembali ke tingkat sebelumnya (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan batas maksimum item navigasi utama. 2. Tetapkan aturan pemotongan teks atau pengelompokan ke menu lainnya. 3. Pastikan semua item navigasi mendukung navigasi papan ketik. 4. Sinkronkan label navigasi dengan judul halaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada portal e-dagang, breadcrumb menampilkan Beranda, Elektronik, Audio, lalu Earphone Nirkabel. Latihan: evaluasi sebuah situs dengan menu lebih dari sembilan item dan usulkan pengelompokan ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma peringkat mesin pencari sisi peladen.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kepatuhan aksesibilitas navigasi pada Bab 8 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai label navigasi berbeda untuk tujuan halaman yang sama di menu web dan menu seluler.</p>
  </details>
  <details>
  <summary><h3>C. Pola Formulir Kompleks dan Validasi Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi beban kognitif dan tingkat kesalahan pengguna pada formulir panjang seperti pendaftaran dan pembayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pola formulir satu kolom, validasi sebaris, dan langkah wizard dengan umpan balik yang konstruktif.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan kolom logis; penempatan label di atas input; validasi saat kehilangan fokus vs saat kirim; preservasi data saat terjadi kesalahan peladen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi sebaris adalah mekanisme umpan balik yang memeriksa nilai kolom tepat setelah pengguna menyelesaikan interaksi pada kolom tersebut tanpa menunggu seluruh formulir dikirim (Pickering, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah formulir lebih dari delapan kolom menjadi langkah tematik. 2. Tampilkan indikator progres langkah yang jelas. 3. Gunakan pesan kesalahan yang menyebut kolom, sebab, dan langkah perbaikan. 4. Nonaktifkan pembersihan otomatis input yang sudah benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesan kesalahan yang baik berbunyi: Nomor ponsel harus diawali 08 dan terdiri dari 10 hingga 13 digit. Latihan: ubah tiga pesan kesalahan generik menjadi pesan perbaikan yang spesifik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi keamanan autentikasi backend atau enkripsi basis data.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan komponen input dan prop API dari Bab 6 dan Bab 7 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan kesalahan hanya melalui warna merah tanpa ikon atau teks penjelas sehingga sulit dipahami pengguna buta warna.</p>
  </details>
  <details>
  <summary><h3>D. Status Kosong, Status Muat, dan Pemulihan Kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Menangani kondisi tepi antarmuka agar pengguna tidak pernah menemui layar buntu tanpa panduan tindak lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan pola empty state, skeleton loading, dan layar galat sistem yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kosong awal vs hasil pencarian nihil; skeleton screen vs spinner; tombol muat ulang dan jalur kembali; nada bahasa yang menenangkan dan jujur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status kosong adalah tampilan antarmuka yang muncul ketika suatu wadah data belum memiliki rekaman untuk ditampilkan dan harus menawarkan tindakan berikutnya yang relevan (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi seluruh kondisi tepi komponen data. 2. Tetapkan batas waktu tampilan skeleton sebelum menampilkan tombol coba lagi. 3. Sertakan satu tindakan utama pada setiap empty state. 4. Catat kode galat teknis secara halus untuk dukungan pelanggan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Halaman riwayat pesanan baru menampilkan ilustrasi ringkas, kalimat Belum ada pesanan selesai, dan tombol Jelajahi Produk. Latihan: rancang teks dan tindakan untuk tiga kondisi nihil pada aplikasi keuangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan ilustrasi artistik detail (dibahas di Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat keandalan pengujian interaksi pada Bab 13 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan layar putih kosong saat API mengembalikan larik data kosong.</p>
  </details>
  <details>
  <summary><h3>E. Pola Tabel Data, Filter, dan Aksi Massal</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan penyajian kumpulan data besar untuk dasbor operasional dan alat internal perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan pola pengurutan kolom, filter multi-kriteria, paginasi, dan bilah aksi massal yang efisien.</p>
  <h4>Poin bahasan</h4>
  <p>Perataan teks kiri untuk kategori dan kanan untuk angka; penempelan kolom identitas saat gulir horizontal; pemilihan baris dengan kotak centang; umpan balik jumlah baris terpilih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksi massal adalah pola operasi yang memungkinkan pengguna menerapkan satu perubahan status atau ekspor ke beberapa baris tabel sekaligus setelah seleksi eksplisit (Pickering, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kolom wajib tampil dan kolom sekunder tersembunyi. 2. Terapkan filter aktif sebagai chip yang mudah dihapus satuan. 3. Berikan konfirmasi tambahan untuk aksi massal destruktif. 4. Pastikan paginasi menampilkan rentang baris dan total rekaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel 1.240 transaksi dengan 25 baris per halaman, terdapat 50 halaman (1240 dibagi 25 sama dengan 49,6 dibulatkan ke atas menjadi 50). Latihan: rancang perilaku bilah aksi massal untuk penghapusan 15 item sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kueri SQL atau indeks basis data untuk paginasi sisi peladen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan dokumentasi lintas produk di Bab 11 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Memungkinkan pengguna menyeleksi semua baris di halaman tanpa kejelasan apakah seleksi berlaku untuk satu halaman atau seluruh 1.240 rekaman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Dokumentasi Sistem Desain yang Hidup dan Dapat Dicari</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang arsitektur dokumentasi agar desainer, pengembang, dan penulis konten dapat menemukan pedoman komponen secara cepat tanpa mengandalkan tanya jawab manual.</p>
  <details>
  <summary><h3>A. Anatomi Halaman Dokumentasi Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan templat halaman seragam agar setiap komponen memiliki kelengkapan informasi yang setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun struktur halaman dokumentasi yang memuat ringkasan, anatomi, varian, pedoman pakai, aksesibilitas, dan tautan kode.</p>
  <h4>Poin bahasan</h4>
  <p>Blok ringkasan singkat; pratinjau interaktif; daftar anatomi bernomor; panduan lakukan dan jangan lakukan; catatan perubahan terbaru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi hidup adalah portal rujukan yang tersinkronisasi langsung dengan token dan kode produksi sehingga perubahan teknis tercermin otomatis di halaman panduan (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan templat Markdown atau MDX baku di seluruh halaman komponen. 2. Wajibkan minimal dua pasangan contoh benar dan salah. 3. Sertakan tautan Figma dan repositori kode di bagian atas. 4. Cantumkan pemilik komponen dan status kematangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Status kematangan dapat dibagi menjadi Eksperimental, Beta, Stabil, dan Dihentikan. Latihan: audit satu halaman dokumentasi internal lalu lengkapi bagian yang hilang dari templat baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi infrastruktur peladen hosting situs dokumentasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Storybook pada Bab 9 dengan tata kelola rilis pada Bab 14 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis dokumentasi panjang tanpa pratinjau visual atau contoh kode siap salin.</p>
  </details>
  <details>
  <summary><h3>B. Panduan Konten, Nada Bahasa, dan UX Writing</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan suara merek dan istilah antarmuka agar teks mikro di seluruh produk terasa ditulis oleh satu tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan glosarium antarmuka, aturan kapitalisasi, format tanggal, dan panduan pesan sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip suara merek; penulisan kata kerja aktif pada tombol; konsistensi istilah teknis; aturan lokalisasi mata uang dan bilangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panduan konten sistem desain adalah himpunan standar bahasa, istilah, dan nada komunikasi antarmuka yang menjamin konsistensi makna lintas fitur (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun daftar istilah resmi beserta istilah yang dilarang. 2. Tentukan aturan kapitalisasi kalimat untuk judul dan tombol. 3. Buat templat kalimat untuk konfirmasi, peringatan, dan galat. 4. Tinjau ulang istilah setiap kuartal bersama tim produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh konsistensi: gunakan Simpan perubahan bukan OK pada tombol konfirmasi formulir profil. Latihan: buat glosarium sepuluh istilah antarmuka untuk aplikasi layanan pengiriman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi penulisan artikel pemasaran atau kampanye media sosial.</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja berdampingan dengan pola formulir dan status kosong pada Bab 10 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tim berbeda memakai istilah Masuk, Log in, dan Sign in di layar yang saling terhubung.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Informasi dan Pencarian Portal Dokumentasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pengguna dokumentasi menemukan jawaban dalam hitungan detik meskipun katalog komponen mencapai ratusan item.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang taksonomi menu, alias pencarian, dan navigasi silang pada situs dokumentasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan berbasis tugas vs berbasis komponen; indeks kata kunci sinonim; penandaan versi aktif; navigasi cepat lewat pintasan papan ketik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alias pencarian adalah kata kunci alternatif yang dipetakan ke satu nama komponen resmi agar pengguna tetap menemukan hasil yang tepat walau memakai istilah berbeda (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat kueri pencarian tanpa hasil dari analitik bulanan. 2. Tambahkan sinonim populer ke metadata komponen. 3. Pisahkan kategori Fondasi, Komponen, Pola, dan Konten. 4. Tampilkan tautan komponen terkait di akhir setiap halaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Komponen Snackbar diberi alias toast, notifikasi singkat, dan pemberitahuan bawah. Latihan: susun daftar alias untuk lima komponen inti di tim Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pengindeksan mesin pencari komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung metrik efektivitas adopsi sistem pada Bab 16 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan dokumentasi berdasarkan struktur folder kode internal yang tidak dipahami desainer.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Desain di Figma dan Sinkronisasi Handoff</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar perpustakaan Figma selaras dengan panduan portal dan tidak menimbulkan ambiguitas saat serah terima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menata struktur halaman Figma, properti komponen, dan deskripsi pemakaian untuk kolaborasi desain ke kode.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi penamaan lapisan; pemetaan nama variabel ke token; catatan perilaku responsif; tautan langsung ke halaman dokumentasi web.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Handoff berbasis sistem adalah proses serah terima desain di mana pengembang membaca nama komponen dan token resmi alih-alih menyalin nilai piksel dan warna secara manual (Frost, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Samakan nama komponen Figma dengan nama ekspor kode secara persis. 2. Isi kolom deskripsi komponen Figma dengan ringkasan fungsi dan tautan portal. 3. Gunakan tanda visual untuk komponen yang sudah usang. 4. Jadwalkan audit paritas Figma dan kode setiap rilis minor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol utama memakai nama Button dengan varian primary dan ukuran medium di kedua alat. Latihan: periksa satu berkas Figma proyek lalu tandai tiga ketidaksesuaian nama prop terhadap kode.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik ilustrasi vektor atau manipulasi foto di Figma (dibahas di Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prop API pada Bab 7 dengan tata kelola pembaruan di Bab 15 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan catatan teks bebas di samping kanvas Figma yang segera usang saat komponen diperbarui.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pemeliharaan dan Audit Dokumentasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembusukan dokumentasi dengan siklus peninjauan terjadwal dan metrik kesegaran halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa audit triwulanan dan indikator kesehatan dokumentasi.</p>
  <h4>Poin bahasan</h4>
  <p>Deteksi tautan rusak; pencocokan tanggal pembaruan terakhir; penghapusan cuplikan kode usang; mekanisme umpan balik pembaca di setiap halaman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesegaran dokumentasi adalah tingkat kesesuaian antara panduan tertulis, aset desain aktif, dan implementasi kode di versi produksi terkini (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan tanggal tinjauan terakhir pada footer setiap halaman. 2. Jalankan pemeriksaan tautan mati secara otomatis di pipeline CI. 3. Beri formulir umpan balik singkat apakah halaman membantu. 4. Arsipkan komponen dihentikan dengan panduan migrasi yang jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 18 dari 24 halaman komponen telah diperbarui dalam 90 hari terakhir, skor kesegaran dokumentasi adalah 75 persen. Latihan: buat jadwal tinjauan rotasi empat pekan untuk 40 halaman dokumentasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan retensi arsip hukum perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi operasional bagi tata kelola kontribusi di Bab 15 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis dokumentasi sekali saat peluncuran awal lalu membiarkannya tidak tersentuh selama lebih dari satu tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Lokalisasi, Internasionalisasi, dan Kesiapan Multi-Platform</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan komponen dan token sistem desain tetap rapi ketika produk berkembang ke berbagai bahasa, arah penulisan, perangkat, dan ukuran layar.</p>
  <details>
  <summary><h3>A. Desain Komponen Tahan Ekspansi Teks Bahasa</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pemotongan teks atau kerusakan tata letak saat label antarmuka diterjemahkan antarbahasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang wadah tombol, tab, dan kartu yang fleksibel terhadap variasi panjang string terjemahan.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio ekspansi teks Inggris ke Indonesia dan Jerman; larangan lebar tetap kaku pada tombol; aturan pemenggalan baris dan tooltip; pengujian pseudo-localization.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi teks adalah pertambahan panjang karakter dan lebar visual ketika sebuah pesan antarmuka diterjemahkan dari bahasa sumber ke bahasa sasaran (W3C, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan lebar minimum alih-alih lebar tetap pada tombol dan lencana. 2. Uji komponen dengan string buatan sepanjang 35 persen lebih panjang. 3. Pastikan tinggi baris kartu menyesuaikan otomatis bila teks menjadi dua baris. 4. Hindari menggabungkan teks dinamis ke dalam gambar statis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kata Inggris Save (4 huruf) menjadi Simpan (6 huruf) dan pada bahasa Jerman menjadi Speichern (9 huruf), yaitu ekspansi 125 persen dibanding Inggris. Latihan: uji satu kartu produk dengan label bahasa Indonesia yang 40 persen lebih panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses penerjemahan dokumen hukum atau alur kerja penerjemah profesional.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat arsitektur komponen fleksibel dari Bab 6 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang lebar tombol tepat seukuran teks Inggris sehingga terpotong dengan elipsis saat dilokalkan.</p>
  </details>
  <details>
  <summary><h3>B. Dukungan Arah Penulisan Kiri-ke-Kanan dan Kanan-ke-Kiri</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan properti logis CSS dan pembalikan ikon arah agar sistem siap mendukung bahasa Arab atau Ibrani.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti properti fisik kiri dan kanan dengan properti logis awal dan akhir di seluruh token spasi.</p>
  <h4>Poin bahasan</h4>
  <p>Properti logis start dan end; daftar ikon yang wajib dibalik vs tidak boleh dibalik; perataan teks dinamis; pengujian atribut dir rtl.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Properti logis tata letak adalah pendefinisian margin, padding, dan batas yang mengikuti arah aliran teks dokumen bukan sisi fisik layar (W3C, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti padding-left dan margin-right dengan padding-inline-start dan margin-inline-end. 2. Tandai ikon panah navigasi sebagai ikon yang dicerminkan pada mode RTL. 3. Pertahankan ikon jam, tanda centang, dan logo merek tanpa dicerminkan. 4. Jalankan tangkapan layar otomatis pada mode LTR dan RTL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tombol lanjut dengan ikon panah kanan di mode LTR, ikon berpindah ke kiri teks dan menghadap ke kiri saat mode RTL aktif. Latihan: petakan delapan properti CSS fisik menjadi padanan logisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kaidah kaligrafi atau tipografi tradisional aksara Arab (dibahas di Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan token spasi dan distribusi CSS pada Bab 4 dan Bab 5 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencerminkan ikon pemutar video atau grafik deret waktu padahal urutan kronologis internasional tidak selalu dibalik.</p>
  </details>
  <details>
  <summary><h3>C. Format Lokal Bilangan, Mata Uang, dan Tanggal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kejelasan informasi transaksi pada produk regional dengan pemisah ribuan, simbol mata uang, dan kalender lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun aturan pemformatan data lokal di tingkat komponen input dan tampilan tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisah desimal koma vs titik; penulisan Rupiah tanpa desimal berlebih; format tanggal ambigu seperti 03/04/2026; dukungan zona waktu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemformatan lokal adalah penyesuaian representasi visual angka, mata uang, dan waktu berdasarkan konvensi wilayah pengguna tanpa mengubah nilai data mentah (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan angka dan waktu dalam format standar netral di lapisan data. 2. Gunakan nama bulan singkat seperti 23 Des 2026 alih-alih angka ambigu. 3. Terapkan rata kanan dan angka tabular pada kolom mata uang. 4. Cantumkan zona waktu eksplisit untuk jadwal lintas wilayah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nilai transaksi seratus lima puluh ribu rupiah ditampilkan sebagai Rp150.000 pada lokal Indonesia dengan pemisah ribuan titik. Latihan: standarkan format tampilan tiga metrik harga, diskon persen, dan tanggal jatuh tempo.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan kurs valuta asing atau regulasi perpajakan lintas negara.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pola tabel data pada Bab 10 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan format tanggal bulan-hari-tahun AS kepada pengguna Indonesia sehingga tanggal 04/07 disalahartikan sebagai 4 Juli.</p>
  </details>
  <details>
  <summary><h3>D. Paritas Komponen di Web, Android, iOS, dan Mobile Web</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan konsistensi merek dengan kenyamanan kebiasaan sistem operasi masing-masing platform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan bagian mana yang harus identik lintas platform dan bagian mana yang boleh mengikuti pola bawaan OS.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas bersama pada warna dan tipografi; pola bawaan OS untuk pemilih tanggal dan sheet bawah; perbedaan ukuran target sentuh; tata kelola rilis multi-platform.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paritas konseptual adalah keselarasan tujuan, terminologi, dan token desain lintas platform tanpa memaksa tiruan visual mentah yang melanggar konvensi OS (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Samakan nama token semantik di web, Android, dan iOS. 2. Hormati pola navigasi kembali bawaan Android dan gestur geser iOS. 3. Dokumentasikan perbedaan perilaku yang disengaja pada halaman komponen. 4. Jaga ukuran target sentuh minimal 44 hingga 48 piksel logis di perangkat seluler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Komponen Date Picker dapat memakai dialog kalender native di Android dan roda gulir atau kalender ringkas di iOS sementara token warna aktif tetap sama. Latihan: pilih lima komponen dan tentukan mana yang wajib seragam penuh dan mana yang adaptif OS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tutorial sintaks Flutter, SwiftUI, atau Kotlin.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan strategi distribusi token multi-platform pada Bab 5 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa tombol dan dialog bergaya iOS tampil identik di Android sehingga pengguna merasa asing saat berinteraksi.</p>
  </details>
  <details>
  <summary><h3>E. Adaptasi Responsif untuk Layar Lebar, Tablet, dan Ponsel</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan titik henti dan perilaku adaptasi komponen dari layar ponsel sempit hingga monitor lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang matriks responsif untuk grid, tipografi fluida, dan perubahan varian komponen berdasarkan ruang tersedia.</p>
  <h4>Poin bahasan</h4>
  <p>Titik henti standar; container queries vs media queries; konversi tabel menjadi kartu di layar kecil; skala tipografi antarukuran layar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Adaptasi komponen berbasis wadah adalah kemampuan komponen mengubah tata letaknya sesuai lebar wadah induk tempat komponen dipasang, bukan semata lebar jendela peramban (Frost, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang tampilan mulai dari layar ponsel terkecil lalu tingkatkan bertahap. 2. Tetapkan aturan perubahan jumlah kolom grid pada tiap titik henti. 3. Pastikan komponen di dalam panel samping tetap terbaca pada lebar 320 piksel. 4. Uji transisi orientasi potret dan lanskap pada tablet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Grid empat kolom pada desktop 1440 piksel berubah menjadi dua kolom pada tablet 768 piksel dan satu kolom penuh pada ponsel 360 piksel. Latihan: buat matriks responsif untuk komponen kartu katalog.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi gambar jaringan CDN atau kompresi aset video.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem grid token pada Bab 4 dengan pengujian visual di Bab 13 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan fitur penting secara sepihak di tampilan ponsel tanpa menyediakan akses alternatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengujian Visual, Interaksi, dan Kualitas Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan setiap pembaruan token atau komponen tidak merusak ratusan layar produk yang sudah berjalan melalui strategi pengujian berlapis.</p>
  <details>
  <summary><h3>A. Pengujian Regresi Visual Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pergeseran piksel, perubahan warna, dan pemotongan teks yang luput dari pengujian unit fungsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur tangkapan layar perbandingan sebelum dan sesudah perubahan kode komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Baseline tangkapan layar; ambang toleransi perbedaan piksel; peninjauan diff oleh desainer dan pengembang; stabilisasi animasi saat perekaman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian regresi visual adalah perbandingan otomatis citra hasil render komponen baru terhadap citra acuan stabil untuk menemukan perubahan tampilan yang tidak disengaja (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bekukan animasi dan waktu sistem saat tangkapan layar diambil. 2. Rekam setiap varian utama termasuk kondisi kesalahan dan mode gelap. 3. Wajibkan persetujuan manusia sebelum memperbarui baseline yang berubah. 4. Integrasikan pemeriksaan ini pada setiap permintaan penggabungan kode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu perubahan token jarak memicu diff pada 14 dari 120 cerita komponen, tim harus memverifikasi apakah ke-14 perubahan itu disengaja sebelum digabung. Latihan: buat daftar 6 kondisi tombol yang wajib masuk baseline visual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail instalasi server CI atau pengaturan kontainer Docker.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan katalog cerita terisolasi Storybook dari Bab 9 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui semua perubahan baseline secara massal tanpa meninjau satu per satu tangkapan layar yang bergeser.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian Interaksi dan Perilaku Papan Ketik</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi alur klik, fokus tab, pintasan Escape, dan pembaruan status dinamis komponen secara terotomasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun skenario pengujian interaksi untuk komponen interaktif seperti modal, menu turun, dan tab.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan fokus logis; perangkap fokus dalam dialog; pemulihan fokus ke pemicu saat dialog ditutup; navigasi tombol panah pada daftar pilihan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian interaksi adalah simulasi langkah pengguna nyata terhadap komponen untuk memastikan perubahan status DOM dan fokus sesuai spesifikasi perilaku (Pickering, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis daftar peristiwa input yang harus didukung komponen. 2. Verifikasi nilai atribut ARIA berubah seiring status aktif atau terbuka. 3. Pastikan tombol Escape menutup lapisan melayang dan mengembalikan fokus. 4. Uji skenario ketukan ganda agar tidak memicu pengiriman ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat pengguna menekan Tab tiga kali di dalam modal konfirmasi, fokus berputar dari tombol Batal ke tombol Hapus lalu kembali ke ikon Tutup tanpa keluar ke latar belakang. Latihan: susun 5 skenario uji untuk komponen akordeon.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kode tes end-to-end backend atau pengujian beban API.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kepatuhan aksesibilitas WCAG pada Bab 8 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji komponen hanya dengan klik tetikus sehingga jebakan papan ketik baru terdeteksi oleh pengguna akhir.</p>
  </details>
  <details>
  <summary><h3>C. Audit Aksesibilitas Otomatis vs Manual</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas pemeriksaan mesin agar tim tetap menjalankan evaluasi pembaca layar dan kontras nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan pemindaian otomatis untuk masalah struktural dengan daftar periksa manual untuk kualitas pengalaman.</p>
  <h4>Poin bahasan</h4>
  <p>Jenis galat yang tertangkap mesin seperti label kosong dan kontras rendah; masalah yang butuh manusia seperti kejelasan teks alternatif; frekuensi audit rilis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit hibrida aksesibilitas adalah pendekatan pengujian gabungan yang memakai alat otomatis sebagai gerbang awal lalu evaluasi manusia untuk menilai konteks makna dan alur kerja (W3C, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan pemeriksa otomatis pada setiap cerita komponen di pipeline. 2. Tolak penggabungan kode jika muncul pelanggaran tingkat kritis. 3. Lakukan uji pembaca layar manual pada setiap komponen baru atau perombakan besar. 4. Catat temuan manual dalam tiket perbaikan dengan prioritas jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksa otomatis mampu memastikan gambar memiliki atribut alt, tetapi hanya peninjau manusia yang tahu apakah alt berbunyi gambar123 cukup bermakna atau tidak. Latihan: pilah delapan kriteria aksesibilitas ke kelompok otomatis atau manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengujian penetrasi keamanan aplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun di atas fondasi WCAG 2.2 pada Bab 8 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim sistem desain sepenuhnya aksesibel hanya karena alat otomatis menunjukkan nol peringatan.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Kinerja Render dan Ukuran Bundel</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar adopsi pustaka komponen tidak memperlambat waktu muat halaman produk pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan anggaran ukuran bundel per komponen dan strategi tree-shaking pada paket desain.</p>
  <h4>Poin bahasan</h4>
  <p>Impor terpisah per komponen; pemantauan ukuran terkompresi; deteksi ketergantungan berat yang tidak perlu; dampak ulang render berlebih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran bundel komponen adalah batas maksimum ukuran kode JavaScript dan CSS terkompresi yang diizinkan untuk satu komponen atau keseluruhan paket sistem desain (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur ukuran paket sebelum dan sesudah menambah ketergantungan pihak ketiga. 2. Pastikan ekspor modul mendukung tree-shaking sehingga komponen tak terpakai tidak ikut dimuat. 3. Hindari membundel seluruh pustaka ikon ke dalam satu impor utama. 4. Tampilkan peringatan CI jika ukuran melonjak melewati ambang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika anggaran paket inti adalah 40 kilobyte terkompresi dan penambahan komponen grafik menaikkan ukuran menjadi 68 kilobyte, pisahkan komponen grafik ke paket opsional tersendiri. Latihan: identifikasi tiga ketergantungan yang layak dipisahkan dari paket inti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi CDN jaringan global atau penyetelan mesin basis data.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keandalan distribusi token dan komponen pada Bab 5 dan Bab 14 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengimpor satu komponen tombol tetapi ikut memuat pustaka tanggal dan pembuat grafik di halaman utama.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kesiapan Rilis Komponen (Definition of Done)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan standar kualitas desain, kode, aksesibilitas, dokumentasi, dan pengujian dalam satu gerbang rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa Definition of Done yang dapat diaudit sebelum komponen berstatus stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar periksa lintas disiplin; penanggung jawab tanda tangan; pelacakan utang desain; pengecualian darurat dengan tenggat perbaikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Definition of Done komponen adalah kesepakatan tertulis mengenai seluruh syarat kualitas yang wajib dipenuhi sebelum sebuah komponen boleh dipakai luas di produk produksi (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi paritas visual Figma dan Storybook selesai. 2. Pastikan pengujian visual, interaksi, dan aksesibilitas lulus. 3. Lengkapi halaman dokumentasi dan contoh lakukan serta jangan lakukan. 4. Tetapkan nomor versi SemVer dan catatan rilis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah komponen baru yang lulus 8 dari 10 syarat tetap berstatus Beta hingga dua syarat tersisa dipenuhi penuh. Latihan: adaptasi daftar periksa 10 poin untuk kondisi tim produk berukuran kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen rilis infrastruktur peladen backend.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung langsung menuju Bab 14 mengenai versioning dan migrasi (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai komponen sebagai Stabil padahal dokumentasi pemakaian dan panduan aksesibilitasnya belum ditulis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Versioning, SemVer, Changelog, dan Strategi Migrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara merilis pembaruan sistem desain secara aman tanpa mematahkan puluhan aplikasi konsumen yang memiliki jadwal rilis berbeda.</p>
  <details>
  <summary><h3>A. Penerapan Semantic Versioning pada Sistem Desain</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan nomor versi yang bermakna untuk mengomunikasikan skala dampak setiap perubahan kepada tim konsumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan perubahan token dan komponen ke dalam rilis patch, minor, atau major.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan MAJOR.MINOR.PATCH; perbedaan perubahan visual halus vs perubahan API yang memutus; penomoran rilis pra-stabil seperti beta dan rc.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semantic Versioning adalah konvensi tiga angka versi di mana patch memperbaiki galat tanpa ubah API, minor menambah fitur kompatibel mundur, dan major memuat perubahan yang memutus kompatibilitas (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kaji apakah konsumen harus mengubah kode saat memperbarui versi. 2. Naikkan angka patch untuk perbaikan kontras kecil atau bug interaksi. 3. Naikkan angka minor untuk varian atau komponen baru yang opsional. 4. Naikkan angka major bila menghapus prop atau mengganti perilaku inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah nama prop tombol dari isDisabled menjadi disabled wajib menjadi rilis major seperti 3.0.0 karena kode lama akan gagal. Latihan: tentukan jenis kenaikan versi untuk enam skenario perubahan token dan komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur manajemen paket bahasa pemrograman tertentu secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prop API pada Bab 7 dengan komunikasi rilis pada Bab 14 subbab B (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelipkan perubahan visual besar atau penghapusan prop ke dalam rilis patch sehingga mengejutkan tim produk.</p>
  </details>
  <details>
  <summary><h3>B. Menulis Changelog dan Catatan Rilis yang Jelas</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan apa yang berubah, mengapa berubah, dan tindakan yang diperlukan konsumen dalam format yang mudah dipindai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun catatan rilis dwiperspektif untuk desainer sekaligus pengembang.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan Ditambahkan, Diubah, Dihentikan, dan Diperbaiki; tautan pratinjau visual; estimasi usaha migrasi; saluran pengumuman internal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Changelog sistem desain adalah catatan kronologis perubahan tiap versi yang menyoroti dampak produk, alasan desain, dan panduan penyesuaian bagi tim pengguna (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ringkasan dampak dalam satu kalimat pembuka. 2. Pisahkan perubahan token, komponen, dan dokumentasi. 3. Sertakan contoh perbandingan sebelum dan sesudah untuk perubahan major. 4. Publikasikan catatan serentak di portal dokumentasi dan kanal komunikasi tim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Catatan rilis major ideal mencantumkan tingkat dampak, tautan panduan migrasi, dan tanggal berakhir dukungan versi lama. Latihan: sunting satu log komit teknis menjadi catatan rilis yang ramah bagi desainer.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan materi siaran pers eksternal untuk pelanggan akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kejelasan tata kelola komunikasi pada Bab 15 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalinkan log komit mentah seperti fix typo atau update css sebagai catatan rilis resmi.</p>
  </details>
  <details>
  <summary><h3>C. Siklus Deprecation yang Beradab</h3></summary>
  <p><strong>Catatan:</strong> Memberi ruang waktu yang adil bagi tim produk untuk berpindah dari komponen lama ke komponen baru tanpa tekanan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kebijakan masa transisi, peringatan konsol, dan jadwal penghentian dukungan.</p>
  <h4>Poin bahasan</h4>
  <p>Penandaan di Figma dan kode; durasi masa tenggang yang realistis; komunikasi berjenjang kepada pemilik produk; pencabutan bersih setelah adopsi nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deprecation adalah penandaan resmi bahwa sebuah komponen atau token masih berjalan sementara tetapi akan dihapus pada versi major mendatang karena digantikan solusi yang lebih baik (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Umumkan alasan penghentian dan padanan penggantinya. 2. Pasang tanda usang di nama komponen Figma dan peringatan tidak mengganggu di mode pengembangan. 3. Berikan masa transisi minimal satu hingga dua kuartal untuk perubahan luas. 4. Hapus aset lama hanya setelah pemakaian di produksi turun di bawah ambang aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika komponen BannerLama masih dipakai di 40 halaman pada akhir kuartal, perpanjang masa transisi atau bantu migrasi tim dengan beban tertinggi sebelum menghapusnya. Latihan: susun linimasa deprecation tiga bulan untuk komponen dropdown lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemensiunan layanan peladen backend atau basis data.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pemantauan adopsi pada Bab 16 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus komponen lama langsung pada rilis berikutnya tanpa pemberitahuan atau padanan pengganti.</p>
  </details>
  <details>
  <summary><h3>D. Panduan Migrasi dan Otomasi Pembaruan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan biaya peningkatan versi dengan menyediakan langkah migrasi konkret dan alat bantu otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun panduan migrasi langkah demi langkah serta mengidentifikasi pola yang aman diotomatisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel pemetaan prop lama ke baru; urutan peningkatan bertahap; konsep codemod untuk substitusi sintaks massal; pengujian asap pascamigrasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Codemod adalah skrip transformasi kode otomatis yang memperbarui pemakaian komponen atau nama token lama menjadi format baru secara konsisten di banyak berkas (Frost, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan seluruh perubahan API dalam tabel dua kolom. 2. Pisahkan perubahan mekanis yang aman diotomatisasi dari perubahan desain yang butuh tinjauan manusia. 3. Uji panduan migrasi pada satu aplikasi percontohan terlebih dahulu. 4. Catat masalah umum dan solusi cepat di bagian tanya jawab migrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perubahan 300 impor nama token warna lama ke nama semantik baru dapat dipangkas dari tiga hari kerja manual menjadi kurang dari satu jam dengan skrip substitusi terverifikasi. Latihan: buat tabel pemetaan migrasi untuk lima perubahan prop.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tutorial penulisan skrip parser AST secara teknis mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi hambatan pembaruan yang diukur dalam metrik adopsi Bab 16 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerbitkan versi major tanpa panduan migrasi sehingga tim produk memilih menunda pembaruan selama berbulan-bulan.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Paket Monorepo vs Multi-Paket</h3></summary>
  <p><strong>Catatan:</strong> Memilih cara pengemasan komponen yang menyeimbangkan kemudahan pemeliharaan dengan fleksibilitas pembaruan konsumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keuntungan dan risiko satu paket gabungan terhadap paket terpisah per komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Satu paket versi tunggal; paket modular per domain; pengelolaan ketergantungan token; beban perawatan rilis dan matriks kompatibilitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengemasan modular adalah strategi memisahkan komponen berat atau jarang dipakai ke dalam paket tersendiri agar tim dapat memperbarui bagian tertentu tanpa menaikkan seluruh sistem (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan satu paket inti saat jumlah komponen masih di bawah tiga puluh. 2. Pisahkan komponen khusus seperti grafik atau editor teks ketika ukuran bundel membengkak. 3. Jaga paket token selalu berdiri sendiri agar mudah dikonsumsi lintas platform. 4. Dokumentasikan tabel kompatibilitas versi antar paket.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Organisasi dengan 12 tim produk sering memakai satu paket token terpisah dan satu paket komponen inti agar perubahan warna tidak memaksa pembaruan logika interaksi. Latihan: rekomendasikan struktur paket untuk tim rintisan berisi enam pengembang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi registri paket internal atau manajemen keamanan rantai pasok perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan kinerja ukuran bundel pada Bab 13 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah setiap tombol dan ikon menjadi puluhan paket terpisah terlalu dini sehingga menyebabkan konflik versi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Tata Kelola, Model Tim, dan Alur Kontribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aspek organisasi yang sering menentukan keberhasilan atau kegagalan sistem desain: siapa yang mengambil keputusan, siapa yang memelihara, dan bagaimana tim produk ikut berkontribusi.</p>
  <details>
  <summary><h3>A. Model Organisasi: Terpusat, Terfederasi, dan Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Memilih struktur kepemilikan sistem desain yang sesuai dengan ukuran perusahaan dan jumlah produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga model tata kelola tim beserta kelebihan, risiko, dan titik transisinya.</p>
  <h4>Poin bahasan</h4>
  <p>Model terpusat dengan tim inti khusus; model terfederasi dengan perwakilan tiap produk; model hibrida yang menggabungkan kurator inti dan kontributor produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model tata kelola hibrida adalah struktur tim di mana satu kelompok inti menjaga arsitektur, token, dan kualitas sistem sementara tim produk menyumbang komponen baru sesuai standar bersama (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan jumlah desainer, pengembang antarmuka, dan produk aktif. 2. Gunakan model terfederasi ringan saat baru memulai. 3. Bentuk tim inti atau hibrida ketika konsistensi mulai terpecah di atas tiga produk. 4. Tetapkan hak suara keputusan akhir agar tidak terjadi kebuntuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada perusahaan dengan lima suku produk dan total 35 desainer, model hibrida dengan 3 orang tim inti dan 1 perwakilan per suku mencegah hambatan antrean. Latihan: tentukan model yang paling cocok untuk perusahaan Anda beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur organisasi sumber daya manusia di luar lingkup tim produk digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan arah adopsi lintas tim yang diukur pada Bab 16 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Membentuk tim inti yang sepenuhnya terpisah dari kebutuhan produk nyata sehingga menghasilkan komponen menara gading.</p>
  </details>
  <details>
  <summary><h3>B. Alur Pengajuan dan Kontribusi Komponen Baru</h3></summary>
  <p><strong>Catatan:</strong> Membangun jalur terbuka namun terkontrol agar tim produk dapat mengajukan perbaikan atau komponen baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan alur usulan dari identifikasi kebutuhan, tinjauan kelayakan, perancangan, hingga penggabungan.</p>
  <h4>Poin bahasan</h4>
  <p>Formulir usulan komponen; kriteria masuk sistem global vs lokal produk; sesi tinjauan mingguan; pendampingan kontributor pertama kali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kontribusi sistem adalah prosedur terstruktur yang memandu tim di luar tim inti untuk mengusulkan, merancang, mengodekan, dan mendokumentasikan aset bersama secara setara mutunya (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Minta pengaju menjelaskan masalah pengguna dan bukti bahwa komponen dibutuhkan minimal dua produk. 2. Saring apakah kebutuhan cukup dijawab lewat varian komponen yang ada. 3. Jadwalkan sesi pasangan kerja bersama kurator sistem. 4. Berikan kredit kontributor pada catatan rilis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah fitur baru membutuhkan kartu perbandingan paket khusus; jika baru dipakai satu tim selama dua bulan, simpan di repositori produk lokal dulu sebelum dipromosikan ke sistem global. Latihan: gambar diagram alir kontribusi lima tahap di catatan tim.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses pengadaan vendor eksternal atau kontrak pengembangan lepas.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan standar Definition of Done pada Bab 13 selalu dipatuhi oleh kontributor baru (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tim produk menunggu berbulan-bulan tanpa kepastian sehingga mereka akhirnya membuat salinan komponen sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Pengambilan Keputusan dan Penyelesaian Konflik</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi perdebatan selera pribadi dengan menjadikan prinsip sistem, data pengguna, dan aksesibilitas sebagai wasit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kerangka RFC singkat dan aturan konsensus untuk perubahan kontroversial.</p>
  <h4>Poin bahasan</h4>
  <p>Dokumen permintaan komentar RFC; batas waktu diskusi; kriteria objektif penilai seperti kontras dan kemudahan pakai; eskalasi saat buntu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Request for Comments atau RFC adalah dokumen usulan ringkas yang dibuka bagi seluruh pemangku kepentingan untuk memberi masukan berbasis bukti sebelum keputusan arsitektur disahkan (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis masalah, opsi solusi, dan konsekuensi masing-masing opsi. 2. Buka masa tanggapan tiga hingga lima hari kerja. 3. Evaluasi masukan berdasarkan prinsip desain, data uji pengguna, dan biaya perawatan. 4. Catat keputusan akhir beserta alasannya sebagai arsip sejarah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat terjadi perdebatan antara modal tengah dan sheet bawah untuk filter seluler, tim merujuk bukti jangkauan ibu jari dan uji kegunaan singkat alih-alih selera pribadi. Latihan: susun templat RFC satu halaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur hukum korporat atau tata kelola dewan direksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan prinsip sistem desain dari Bab 1 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan perubahan besar hanya lewat obrolan singkat yang tidak terdokumentasi.</p>
  </details>
  <details>
  <summary><h3>D. Dukungan Komunitas Internal, Office Hours, dan Edukasi</h3></summary>
  <p><strong>Catatan:</strong> Menumbuhkan rasa memiliki agar tim produk melihat sistem desain sebagai mitra kerja, bukan polisi desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang jadwal office hours, kanal tanya jawab, dan materi orientasi anggota baru.</p>
  <h4>Poin bahasan</h4>
  <p>Sesi klinik desain mingguan; templat pertanyaan agar diagnosis cepat; orientasi desainer dan insinyur baru; perayaan kemenangan adopsi bersama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Office hours sistem desain adalah sesi konsultasi terjadwal tempat tim produk membawa masalah antarmuka nyata untuk mendapat bantuan langsung dari kurator sistem (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan jadwal tetap mingguan berdurasi 45 hingga 60 menit. 2. Minta peserta mengirim tautan Figma atau halaman terkait sebelum sesi. 3. Rangkum pertanyaan yang sering muncul menjadi pembaruan FAQ portal. 4. Sediakan modul orientasi ringkas untuk karyawan baru pada pekan pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tiga tim berbeda menanyakan hal serupa mengenai token elevasi dalam sebulan, ubah jawaban tersebut menjadi panduan visual permanen di portal dokumentasi. Latihan: rancang agenda orientasi 60 menit untuk anggota baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelatihan pemasaran atau manajemen layanan pelanggan eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung peningkatan kepuasan pengguna internal pada Bab 16 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab pertanyaan hanya lewat pesan pribadi sehingga pengetahuan tidak dapat ditemukan ulang oleh rekan lain.</p>
  </details>
  <details>
  <summary><h3>E. Pendanaan Berkelanjutan dan Dukungan Pimpinan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan nilai bisnis sistem desain agar anggaran pemeliharaan tetap terlindungi di tengah tekanan target fitur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan investasi sistem desain dengan efisiensi rekayasa, konsistensi merek, dan pengurangan cacat antarmuka.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya membangun ulang komponen duplikat; kecepatan peluncuran eksperimen; pengurangan utang desain; laporan dampak berkala kepada pimpinan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus bisnis sistem desain adalah argumentasi kuantitatif yang menerjemahkan penghematan waktu desain dan kode serta penurunan cacat visual menjadi nilai strategis bagi perusahaan (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu rata-rata merancang dan membangun satu halaman fitur sebelum dan sesudah ada sistem. 2. Dokumentasikan pengurangan tiket ketidakkonsistenan visual tiap kuartal. 3. Tunjukkan bagaimana tema ulang atau rebranding berjalan jauh lebih cepat berkat token. 4. Sampaikan laporan ringkas satu halaman setiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh laporan triwulanan: pembaruan identitas visual pada 14 produk yang sebelumnya diperkirakan memakan enam pekan dapat dirampungkan dalam lima hari kerja karena perubahan warna hanya dilakukan di lapisan token inti, dengan biaya pemeliharaan tim inti tetap terkendali. Latihan: susun ringkasan satu halaman dampak kuartalan untuk pimpinan produk Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akuntansi keuangan perusahaan atau valuasi saham.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan data metrik nyata yang dijelaskan pada Bab 16 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan keberhasilan sistem hanya dari jumlah komponen dibuat tanpa menunjukkan penghematan waktu atau dampak mutu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metrik Adopsi, Kesehatan Sistem, dan Dampak Bisnis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeser fokus dari sekadar membangun komponen menjadi mengukur sejauh mana sistem desain benar-benar dipakai, mempermudah kerja, dan meningkatkan kualitas produk.</p>
  <details>
  <summary><h3>A. Mengukur Persentase Adopsi Komponen dan Token</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui bagian mana dari produk yang sudah memakai sistem resmi dan bagian mana yang masih memakai kode khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan metrik cakupan adopsi di repositori kode dan berkas Figma secara terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio impor komponen resmi vs kustom; cakupan penggunaan design token alih-alih nilai heksa mentah; perbandingan antarproduk; tren per kuartal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat adopsi sistem desain adalah persentase elemen antarmuka aktif di produk produksi yang dirender menggunakan komponen atau token resmi dibanding implementasi kustom (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai berkas antarmuka untuk menghitung jumlah impor resmi dan nilai keras manual. 2. Hitung rasio adopsi tiap repositori produk. 3. Kelompokkan halaman prioritas bertraffic tinggi untuk sasaran migrasi awal. 4. Tampilkan tren bulanan alih-alih hanya satu angka sesaat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah aplikasi memakai 184 instans komponen resmi dari total 230 instans antarmuka, tingkat adopsinya adalah 80 persen. Latihan: tentukan tiga token atau komponen yang paling sering diabaikan dan cari tahu penyebabnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik penjualan produk akhir atau akuisisi pemasaran.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemantauan deprecation dari Bab 14 dengan laporan bisnis Bab 15 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa angka adopsi 100 persen dengan melarang pengecualian kreatif yang sah pada fitur eksperimental.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan Kerja dan Efisiensi Tim Produk</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah sistem desain benar-benar mempercepat siklus ide menuju rilis atau justru memperlambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak waktu tunggu desain, frekuensi pengulangan kerja, dan survei produktivitas internal.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu pembuatan prototipe layar baru; penurunan revisi gaya saat QA; skor kemudahan pemakaian sistem oleh desainer dan pengembang; identifikasi hambatan ulasan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi siklus antarmuka adalah pengurangan durasi dan pengulangan kerja yang diperlukan tim untuk merancang, mengimplementasikan, dan memverifikasi sebuah layar baru (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil data dasar waktu pengerjaan dua fitur serupa sebelum adopsi. 2. Lakukan survei singkat triwulanan menggunakan skala Likert 1 hingga 5. 3. Catat berapa persen tiket revisi QA yang terkait inkonsistensi visual. 4. Bandingkan waktu tunggu peninjauan komponen antarbulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apabila waktu pembuatan prototipe alur checkout turun dari 16 jam menjadi 6 jam, terjadi penghematan sebesar 62,5 persen. Latihan: susun lima pertanyaan survei kepuasan internal yang dapat dijawab dalam dua menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evaluasi kinerja individu karyawan atau penilaian bonus.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung argumentasi pendanaan berkelanjutan pada Bab 15 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kecepatan hanya dari jumlah permintaan penggabungan kode tanpa menilai mutu hasil rilis.</p>
  </details>
  <details>
  <summary><h3>C. Pelacakan Deviasi (Detach) dan Utang Desain</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kapan tim produk terpaksa melepas komponen dari sistem sebagai sinyal adanya kekurangan varian atau fleksibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan peristiwa detach komponen di Figma dan penulisan ulang CSS sebagai umpan balik berharga.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan umum detach; pembedaan antara salah pakai vs kekurangan komponen asli; pencatatan utang desain; prioritas perbaikan berdasarkan frekuensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deviasi komponen atau detach adalah tindakan memutus tautan sebuah instans dari pustaka sistem desain untuk mengubah struktur atau gayanya secara manual (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau komponen yang paling sering di-detach dalam satu kuartal. 2. Wawancarai tiga desainer yang melakukannya untuk memahami kebutuhan nyata. 3. Pilih antara menambah prop resmi, memperjelas panduan, atau membuat varian baru. 4. Tutup celah tersebut agar detach serupa tidak terulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 50 peristiwa detach pada komponen Card dalam sebulan, 32 di antaranya terjadi karena kebutuhan slot lencana diskon di sudut atas. Itu menandakan perlunya slot lencana resmi. Latihan: analisis lima contoh override manual di proyek Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sanksi disipliner bagi desainer yang melepas komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan evaluasi prop API pada Bab 7 dan alur kontribusi Bab 15 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua detach sebagai kelalaian tim produk tanpa memeriksa apakah komponen inti memang terlalu kaku.</p>
  </details>
  <details>
  <summary><h3>D. Kualitas Pengalaman Pengguna Akhir dan Aksesibilitas</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi sistem juga menghasilkan produk yang lebih mudah dipelajari dan inklusif bagi pengguna akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan perbaikan sistem desain dengan metrik kegunaan dan skor kepatuhan aksesibilitas.</p>
  <h4>Poin bahasan</h4>
  <p>Laju penyelesaian tugas; penurunan kesalahan pengisian formulir; jumlah pelanggaran kontras dan fokus lintas halaman; kepuasan pengguna terhadap konsistensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak pengguna akhir adalah perubahan terukur pada kemudahan belajar, kecepatan penyelesaian tugas, dan aksesibilitas produk yang dipicu oleh standarisasi pola antarmuka (Nielsen, 1994).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit pelanggaran aksesibilitas kritis di tiga alur utama sebelum dan sesudah pembaruan sistem. 2. Bandingkan waktu penyelesaian formulir pasca-penerapan pola validasi baru. 3. Pantau penurunan tiket keluhan pengguna terkait tombol membingungkan atau teks sulit dibaca. 4. Hubungkan setiap angka perbaikan ke rilis versi tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah menaikkan kontras teks sekunder dari 3,1:1 menjadi 4,8:1 di tingkat token, perbaikan tersebut otomatis terdistribusi ke 45 layar tanpa menyunting layar satu per satu. Latihan: petakan dua token ke dampak langsung bagi kenyamanan pengguna.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode riset pengguna mendalam seperti wawancara etnografi (dibahas di buku riset UX terkait).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan bukti nilai standar WCAG 2.2 dari Bab 8 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada metrik internal tim tanpa pernah memantau apakah pengalaman pengguna akhir membaik.</p>
  </details>
  <details>
  <summary><h3>E. Dasbor Kesehatan Sistem Desain</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan metrik adopsi, stabilitas, dokumentasi, dan kepuasan menjadi satu ringkasan visual berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tata letak dasbor satu halaman yang ringkas dan dapat langsung memicu tindakan.</p>
  <h4>Poin bahasan</h4>
  <p>Empat pilar skor kesehatan; ambang hijau kuning merah; ritme pembaruan bulanan; audiens laporan dari pimpinan hingga insinyur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dasbor kesehatan sistem desain adalah ringkasan metrik inti lintas adopsi, kualitas teknis, kesegaran dokumentasi, dan sentimen pengguna internal dalam satu pandangan terpadu (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih tidak lebih dari dua metrik untuk tiap pilar kesehatan. 2. Tetapkan target realistis per kuartal beserta warna ambang. 3. Tambahkan satu kotak catatan tindakan prioritas untuk bulan berikutnya. 4. Bagikan tautan ringkasan secara rutin pada rapat tinjauan produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh empat indikator: Adopsi kode 82 persen, Cacat aksesibilitas kritis 0, Kesegaran dokumentasi 88 persen, dan Kepuasan internal 4,2 dari 5. Latihan: rancang rancangan dasbor kesehatan satu halaman untuk tim Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan perangkat lunak BI atau integrasi gudang data perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat pantau utama pada fase kematangan di Bab 18 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk puluhan grafik mentah tanpa kejelasan keputusan apa yang harus diambil bila angka menurun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Industri: Tokopedia, Gojek, dan Skala Ekosistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji penerapan nyata prinsip design system pada ekosistem teknologi berskala besar di Indonesia, dengan fokus pada arsitektur token, lintas platform, dan tata kelola tim.</p>
  <details>
  <summary><h3>A. Konteks Skala Ekosistem Super-App di Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Memahami tantangan unik produk digital Indonesia yang melayani beragam kelas perangkat, konektivitas, dan lini bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi tekanan teknis dan organisasi yang mendorong lahirnya sistem desain di ekosistem multi-layanan.</p>
  <h4>Poin bahasan</h4>
  <p>Puluhan lini bisnis dalam satu aplikasi; variasi ukuran layar dan performa ponsel kelas pemula; kebutuhan konsistensi lintas tim besar; kecepatan eksperimen harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekosistem super-app adalah platform terpadu yang menggabungkan banyak layanan berbeda seperti belanja, transportasi, dan pembayaran di bawah satu payung identitas antarmuka (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan tantangan perangkat berlayar kecil dan jaringan fluktuatif. 2. Identifikasi komponen transaksi berisiko tinggi yang wajib seragam. 3. Pisahkan elemen merek bersama dari kebutuhan promosi musiman. 4. Dokumentasikan pelajaran adaptasi untuk tim skala menengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ekosistem multi-layanan, pembaruan satu warna aksi utama di lapisan token menghindarkan pengembang menyunting ratusan halaman secara terpisah. Latihan: bandingkan tantangan desain aplikasi satu fitur dengan platform lima layanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas data rahasia internal perusahaan yang tidak dipublikasikan secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip skala produk dari Bab 1 dan multi-platform dari Bab 12 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin arsitektur raksasa super-app secara mentah ke tim rintisan berisi lima orang sehingga memicu kompleksitas berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Pelajaran Arsitektur dari Unify (Tokopedia)</h3></summary>
  <p><strong>Catatan:</strong> Menelaah bagaimana sistem desain Unify menyatukan bahasa antarmuka e-dagang besar pada web, Android, dan iOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil praktik terbaik penataan token, katalog komponen, dan kolaborasi desainer-pengembang dari studi publik Unify.</p>
  <h4>Poin bahasan</h4>
  <p>Penyatuan katalog komponen e-dagang; konsistensi pola harga, label promo, dan tombol beli; dukungan lintas platform; penyusunan panduan pemakaian terpusat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur sistem e-dagang terpadu adalah kerangka token dan komponen khusus yang menjaga kejelasan katalog produk, harga, dan alur pembayaran di berbagai kanal belanja (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Prioritaskan komponen paling padat transaksi seperti kartu produk dan bilah checkout. 2. Standarkan hirarki angka harga asli, diskon, dan harga akhir. 3. Dokumentasikan batas panjang judul produk agar tata letak grid tetap rata. 4. Selaraskan nama varian komponen antara desain dan kode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada halaman katalog belanja, penyeragaman komponen kartu produk memastikan pengguna langsung mengenali lokasi harga, rating, dan label pengiriman di setiap kategori. Latihan: identifikasi lima komponen wajib pada sistem desain toko daring.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur microservices backend atau sistem logistik gudang.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pola tabel dan lokalisasi mata uang pada Bab 10 dan Bab 12 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan setiap kampanye diskon bulanan alasan untuk mengabaikan standar kontras dan keterbacaan komponen.</p>
  </details>
  <details>
  <summary><h3>C. Pelajaran Sistem Multi-Merek dari Asphalt (Gojek)</h3></summary>
  <p><strong>Catatan:</strong> Menelaah pendekatan sistem desain Asphalt yang dirancang melayani banyak produk layanan on-demand dan mitra dalam satu ekosistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pemisahan antara token fondasi dan lapisan merek untuk produk konsumen maupun mitra pengemudi atau pedagang.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan keterbacaan luar ruang untuk aplikasi mitra; pemisahan warna aksen antarlayanan; katalog komponen responsif; tata kelola lintas suku produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem desain multi-merek adalah arsitektur berbasis token yang memungkinkan satu fondasi komponen melayani beberapa identitas visual atau sub-produk berbeda tanpa menulis ulang logika antarmuka (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan token struktural seperti jarak dan tipografi dari token aksen merek. 2. Optimalkan kontras dan ukuran target sentuh untuk penggunaan satu tangan di luar ruangan. 3. Dokumentasikan kapan sebuah layanan boleh memakai warna identitasnya sendiri. 4. Uji tema setiap sub-merek pada komponen inti secara otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan arsitektur tema, aplikasi konsumen dan aplikasi mitra dapat berbagi logika tombol, formulir, serta dialog sembari mempertahankan kontras dan aksen yang sesuai konteks masing-masing. Latihan: rancang pemetaan token untuk dua sub-merek produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi bisnis operasional transportasi atau regulasi kemitraan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep tema ganda dan token semantik pada Bab 3 hingga Bab 5 (W3C, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat salinan repositori komponen terpisah untuk setiap sub-merek sehingga perbaikan bug tidak tersebar serentak.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Kecepatan Kampanye tanpa Mengorbankan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi ketegangan klasik antara tim pemasaran yang butuh visual segar cepat dan tim sistem yang menjaga ketertiban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang zona fleksibel atau slot kampanye yang aman di dalam kerangka komponen baku.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan lapisan struktural dan lapisan ekspresif; komponen spanduk promosi terkendali; aturan kontras minimum pada latar gambar; pengarsipan aset musiman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Slot ekspresif terkendali adalah area khusus pada komponen sistem yang mengizinkan variasi ilustrasi atau tema musiman sementara tombol aksi, teks inti, dan navigasi tetap mengikuti standar aksesibilitas (Kholmatova, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan zona mana yang boleh berganti tema musiman dan mana yang terkunci. 2. Gunakan lapisan latar gelap otomatis di balik teks putih pada spanduk foto. 3. Sediakan komponen promosi dengan beberapa templat baku. 4. Bersihkan gaya sementara segera setelah kampanye berakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama festival belanja musiman, warna latar tajuk dapat berganti sementara ukuran font harga dan kontras tombol Bayar tetap terkunci minimal 4,5:1. Latihan: definisikan tiga aturan main bagi tim pemasaran saat memakai sistem desain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan materi iklan cetak atau video kampanye.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan tata kelola konflik pada Bab 15 (Norman, 2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak semua permintaan ekspresi kreatif sehingga tim pemasaran bekerja di luar sistem sepenuhnya.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Adopsi Bertahap untuk Tim Kecil dan Menengah</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pelajaran perusahaan besar ke skala realistis bagi studio produk dan tim rintisan di Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun strategi sistem desain ramping yang memberi nilai nyata sejak bulan pertama tanpa tim khusus penuh waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus pada 20 persen komponen yang dipakai 80 persen layar; memanfaatkan fondasi open source yang disesuaikan tokennya; jadwal pemeliharaan ringan mingguan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem desain ramping adalah implementasi bertahap yang memprioritaskan token inti, komponen paling sering dipakai, dan dokumentasi singkat agar tim kecil cepat menuai efisiensi (Frost, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih lima komponen paling sering dipakai: tombol, input, kartu, modal, dan navigasi. 2. Definisikan palet warna semantik dan skala spasi dasar terlebih dahulu. 3. Dokumentasikan hanya aturan pakai penting di halaman ringkas. 4. Perluas katalog hanya ketika komponen dibutuhkan minimal dua fitur berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim berisi 8 orang lebih efektif merawat 12 komponen solid dengan adopsi 90 persen daripada membangun 80 komponen setengah matang. Latihan: susun daftar komponen fase satu untuk produk MVP Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendanaan modal ventura atau strategi akuisisi pasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju peta jalan implementasi 90 hari pada Bab 18 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan tiga bulan membangun sistem desain lengkap sebelum meluncurkan satu pun fitur kepada pengguna.</p>
  </details>
  <details>
  <summary><h3>F. Etika Data, Privasi, dan Inklusi pada Komponen Produk Digital</h3></summary>
  <p><strong>Catatan:</strong> Memastikan standar antarmuka skala besar tidak mendorong pola manipulatif atau mengecualikan kelompok pengguna tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menanamkan pagar pengaman etis pada komponen persetujuan, harga, dan pembatalan layanan.</p>
  <h4>Poin bahasan</h4>
  <p>Kesetaraan visual tombol terima dan tolak; kejelasan rincian biaya sebelum konfirmasi; kemudahan pembatalan langganan; keterbacaan bagi pengguna lanjut usia.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pagar pengaman etis komponen adalah aturan baku desain yang mencegah komponen sistem dipakai untuk mengaburkan biaya, memaksa persetujuan, atau mempersulit pembatalan (W3C, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan tombol batal dan tombol lanjut memiliki kejelasan ukuran dan posisi yang seimbang. 2. Tampilkan total akhir termasuk pajak dan biaya layanan di ringkasan konfirmasi. 3. Hindari kotak centang tambahan yang aktif secara bawaan tanpa persetujuan sadar. 4. Uji keterbacaan teks kecil pada layar ponsel beresolusi rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Komponen kotak centang persetujuan pemasaran selalu dalam status tidak tercentang secara bawaan dan teks labelnya tertulis jelas tanpa kalimat ganda negatif. Latihan: audit dua alur pembayaran populer untuk menemukan satu pola yang dapat dibuat lebih transparan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit kepatuhan hukum perlindungan data secara yuridis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kualitas interaksi manusiawi dan aksesibilitas dari Bab 8 (Pickering, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan tombol penolakan berstatus teks abu-abu pudar berkontras rendah agar sulit ditemukan pengguna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Jalan Implementasi, Evolusi, dan Masa Depan Design System</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum langkah praktis membangun sistem desain dari nol hingga matang dalam peta jalan 90 hari serta menyiapkan arsitektur terhadap perubahan teknologi antarmuka.</p>
  <details>
  <summary><h3>A. Tahapan Kematangan Sistem Desain</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perjalanan organisasi dari kumpulan gaya tidak terstruktur menuju bahasa desain lintas produk yang otonom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis posisi kematangan sistem desain timnya saat ini dan langkah naik tingkat berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap awal tanpa standar; tahap katalog komponen dasar; tahap sistem terkelola dengan token dan CI; tahap ekosistem matang dengan tata kelola dan metrik dampak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model kematangan sistem desain adalah kerangka bertingkat yang menggambarkan sejauh mana token, komponen, dokumentasi, pengujian, dan tata kelola telah tertanam dalam budaya kerja produk (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai lima dimensi: token, komponen, dokumentasi, pengujian, dan tata kelola. 2. Identifikasi dimensi paling lemah sebagai prioritas kuartal ini. 3. Hindari melompat ke otomasi rumit sebelum kesepakatan penamaan selesai. 4. Tinjau ulang skor kematangan setiap enam bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim yang sudah memiliki 30 komponen Figma tetapi belum memiliki dokumentasi atau pengujian visual berada di tahap transisi menuju sistem terkelola. Latihan: beri skor 1 sampai 4 pada kelima dimensi untuk tim Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penilaian sertifikasi kematangan manajemen TI eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum keseluruhan bab teknis dari Bab 1 hingga Bab 17 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kematangan hanya dari kecanggihan alat otomatis sementara tim masih berdebat soal nama warna dasar.</p>
  </details>
  <details>
  <summary><h3>B. Rencana Peluncuran 90 Hari Pertama</h3></summary>
  <p><strong>Catatan:</strong> Memberikan cetak biru bertahap yang realistis untuk memulai atau merapikan sistem desain tanpa menghentikan pengiriman fitur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal bulanan berisi hasil nyata, pemilik tugas, dan tolok ukur keberhasilan.</p>
  <h4>Poin bahasan</h4>
  <p>Hari 1 sampai 30 audit inventaris dan token inti; Hari 31 sampai 60 lima komponen prioritas dan portal awal; Hari 61 sampai 90 pengujian, proyek percontohan, dan tata kelola ringan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyek percontohan sistem desain adalah penerapan awal komponen dan token pada satu alur produk nyata untuk memvalidasi kelancaran kerja sebelum disebarkan ke seluruh organisasi (Frost, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan audit antarmuka dan sepakati skala token warna serta spasi pada bulan pertama. 2. Bangun komponen paling berdampak lengkap dengan cerita Storybook pada bulan kedua. 3. Uji coba pada satu fitur aktif dan kumpulkan masukan pengembang pada bulan ketiga. 4. Publikasikan laporan hasil dan rencana kuartal berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada akhir hari ke-90, tim menargetkan minimal satu halaman produksi berjalan penuh memakai token semantik dan lima komponen inti lulus pengujian aksesibilitas. Latihan: sesuaikan jadwal 90 hari ini dengan kapasitas jam kerja tim Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan anggaran belanja modal perangkat keras perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan praktik Atomic Design Bab 2 dan tata kelola Bab 15 (Mall, 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merombak seluruh produk lama sekaligus pada bulan pertama sehingga memicu penolakan dari tim bisnis.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Migrasi Sistem Lama (Legacy) ke Sistem Baru</h3></summary>
  <p><strong>Catatan:</strong> Menghadapi realitas bahwa mayoritas tim tidak memulai dari layar kosong melainkan dari kode dan desain warisan bertahun-tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan strategi strangler fig secara bertahap untuk mengganti komponen lama tanpa downtime.</p>
  <h4>Poin bahasan</h4>
  <p>Pembekuan fitur baru pada komponen lama; pemetaan pengganti bertahap; pembaruan halaman paling sering diakses lebih dulu; pemantauan penurunan berkas usang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Migrasi bertahap strangler fig adalah pendekatan pembaruan di mana layar dan fitur baru selalu dibangun dengan sistem baru sementara bagian lama diganti sedikit demi sedikit saat tersentuh perbaikan (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan semua fitur baru wajib memakai sistem desain baru. 2. Prioritaskan halaman bernilai bisnis tinggi untuk migrasi terjadwal. 3. Bungkus atau alihkan warna lama ke token baru sebagai langkah jembatan. 4. Rayakan setiap pencapaian penghapusan blok kode usang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 10 persen halaman baru dibuat setiap bulan menggunakan sistem baru dan 5 halaman lama dimigrasikan per sprint, porsi kode warisan terus menyusut tanpa menghentikan rilis fitur. Latihan: buat urutan prioritas migrasi untuk lima halaman aplikasi Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik refaktorisasi basis data relasional warisan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan strategi deprecation dan codemod dari Bab 14 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pengembangan fitur bisnis selama berbulan-bulan demi menulis ulang seluruh antarmuka dalam satu kali lompatan besar.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Arsitektur Menghadapi Evolusi Teknologi Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar investasi sistem desain tidak terikat mati pada satu kerangka kerja atau tren visual sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertahankan pemisahan lapisan token netral, spesifikasi perilaku, dan implementasi kerangka kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Format token terbuka W3C; kontrak perilaku komponen independen kerangka kerja; pemanfaatan Web Components atau adaptor; adaptasi antarmuka berbasis suara dan AI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Portabilitas sistem desain adalah kemampuan mentransfer definisi token, prinsip aksesibilitas, dan kontrak interaksi lintas teknologi tanpa merancang ulang identitas produk dari nol (W3C, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan sumber kebenaran token dalam format data netral seperti JSON. 2. Dokumentasikan perilaku komponen dalam bahasa spesifikasi umum bukan nama hook kerangka kerja tertentu. 3. Jaga konsistensi istilah dan hirarki informasi agar mudah diterjemahkan ke antarmuka percakapan. 4. Evaluasi teknologi baru melalui uji coba terisolasi sebelum adopsi luas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat tim bermigrasi dari pustaka tampilan lama ke versi baru, seluruh nilai warna, spasi, tipografi, dan pedoman aksesibilitas tetap utuh karena tersimpan terpisah dari kode tampilan. Latihan: cek satu komponen inti Anda dan tandai bagian mana yang masih terikat pada satu kerangka kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelatihan model kecerdasan buatan atau rekayasa prompt kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran pembahasan distribusi token pada Bab 5 dan dokumentasi Bab 11 (Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menanam seluruh keputusan desain langsung di dalam kode spesifik satu kerangka kerja tanpa berkas token netral.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akhir, Portofolio Sistem, dan Langkah Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan panduan menyusun dokumentasi studi kasus sistem desain yang terukur serta arah pengembangan keterampilan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hasil pembangunan sistem desain menjadi studi kasus profesional dan menentukan bacaan lanjutan sesuai bidang.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur studi kasus masalah-proses-dampak; penyimpanan artefak tanpa data sensitif; penghubung menuju psikologi desain dan visual lanjutan; komitmen perbaikan berkelanjutan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus sistem desain adalah narasi terukur yang menjelaskan tantangan skala, keputusan arsitektur token serta komponen, hambatan organisasi, dan dampak akhir bagi tim serta pengguna (Mall, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun latar belakang skala tim dan masalah konsistensi awal. 2. Jelaskan dua keputusan tersulit beserta alternatif yang dipertimbangkan. 3. Lampirkan metrik nyata seperti kenaikan adopsi atau penurunan cacat aksesibilitas. 4. Tutup dengan refleksi pembelajaran yang dapat diulang pada proyek berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Format ringkasan efektif: satu paragraf konteks, tiga poin keputusan arsitektur token dan komponen, serta dua angka dampak terukur pasca-peluncuran. Latihan: susun draf kerangka studi kasus satu halaman dari proyek desain Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembahasan detail psikologi kognitif antarmuka (dibahas di Buku 17) maupun estetika visual detail (dibahas di Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup yang menghubungkan seluruh rangkaian Interaksi Manusia-Komputer menuju Buku 17 (Kholmatova, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem desain sebagai proyek yang selesai selamanya padahal produk dan kebutuhan pengguna terus berevolusi.</p>
  </details>
</details>

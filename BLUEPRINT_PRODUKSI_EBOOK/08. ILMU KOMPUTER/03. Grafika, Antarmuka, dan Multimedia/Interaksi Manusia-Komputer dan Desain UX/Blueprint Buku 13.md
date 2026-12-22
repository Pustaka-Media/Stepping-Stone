<h1>Visual Design: Layout, Tipografi, dan Warna</h1>

<p><strong>Identitas Buku:</strong> Bidang 08 — Ilmu Komputer | Cabang: Grafika, Antarmuka, dan Multimedia | Kelompok: Interaksi Manusia-Komputer dan Desain UX | Nomor Buku: 13 | Bahasa: Bahasa Indonesia baku.</p>
<p><strong>Tujuan Buku:</strong> Memberikan cetak biru komprehensif mengenai perancangan visual antarmuka digital—mencakup persepsi Gestalt, hierarki visual, ruang kosong, sistem grid klasik dan responsif, tipografi terukur, ruang warna sRGB/HSL/OKLCH, perhitungan kontras WCAG, ikonografi, elevasi, penerapan web serta mobile, identitas merek berbasis design tokens, dan prosedur audit serta serah terima ke tim rekayasa.</p>
<p><strong>Batas Cakupan:</strong> Visual design (layout grid, hierarchy, whitespace, tipografi, color theory: HSL/OKLCH, kontras matematis; gestalt); aplikasi (web, mobile, branding, dan design tokens). <strong>TIDAK</strong> membahas riset pengguna, wawancara, persona, atau pengujian kegunaan (dibahas di Buku 12). Perhitungan luminansi dan rasio kontras warna dibahas sebagai bagian dari desain palet visual, sedangkan audit kepatuhan WCAG menyeluruh (A/AA/AAA), navigasi keyboard, ARIA, dan pembaca layar diserahkan ke Buku 14.</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Desainer UI/UX pemula hingga menengah, pengembang frontend, manajer produk, dan mahasiswa ilmu komputer/desain yang memahami alur produk dasar dan satuan layar digital.</p>

<h2>Daftar Bab Buku 13</h2>
<p>Buku ini tersusun atas 18 bab (93 subbab dengan rincian 5–6 subbab per bab) beserta satu blok penutup <em>Daftar Pustaka dan Sumber Kunci</em>.</p>

<details>
<summary><h2>Bab 1: Fondasi Desain Visual dan Peranannya dalam Produk Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan kedudukan desain visual sebagai lapisan komunikasi terstruktur di atas arsitektur informasi dan hasil riset UX, tanpa mengulang metode riset pengguna dari Buku 12 maupun audit teknologi bantu layar dari Buku 14.</p>

  <details>
  <summary><h3>A. Posisi Desain Visual dalam Rantai Produk Digital</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mandat visual design dari riset pengalaman pengguna dan rekayasa frontend.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tanggung jawab desain visual secara tepat di antara artefak riset UX, kerangka wireframe, spesifikasi komponen, dan implementasi CSS.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi disiplin desain visual; pembedaan fungsi estetika-komunikatif versus riset pengguna; titik serah terima dari wireframe ke antarmuka final; hubungan timbal balik antara keterbacaan visual dan kepercayaan pengguna.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>UI</code> (<em>user interface</em>) = permukaan visual dan kontrol interaktif; <code>UX</code> (<em>user experience</em>) = keseluruhan pengalaman lintas titik sentuh; <em>wireframe</em> = rangka struktural tanpa gaya visual akhir; <em>mock-up</em> = representasi visual statis berfidelitas tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: (1) terima alur tugas dan prioritas konten terverifikasi; (2) tetapkan tata letak grid, tipografi, dan palet dasar; (3) terjemahkan komponen ke token visual; (4) validasi keterbacaan terhadap kontras dan ukuran layar target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada layar checkout e-commerce, struktur urutan alamat dan metode bayar ditentukan dari alur UX, sedangkan kontras tombol Bayar (teks gelap <code>#1F2937</code> di atas putih menghasilkan rasio 14.68:1) dan jarak antar field adalah tugas desain visual. Latihan: ambil satu layar aplikasi perbankan digital lalu pisahkan 4 keputusan yang termasuk struktur UX dan 4 keputusan visual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik wawancara, persona, atau pengujian kegunaan (cakupan Buku 12), dan tidak membahas penulisan kode ARIA atau pembaca layar (cakupan Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual bagi seluruh Bab 2 sampai Bab 18 dan merangkum batas serah terima dari Buku 12 (Tidwell et al., 2020; Williams, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap desain visual sekadar dekorasi warna di tahap akhir sehingga hierarki informasi gagal terbaca saat fitur bertambah.</p>
  </details>

  <details>
  <summary><h3>B. Empat Prinsip Dasar Komposisi Visual (CRAP)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kerangka kontras, pengulangan, perataan, dan kedekatan sebagai daftar periksa cepat komposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis cacat komposisi layar dengan empat prinsip dasar CRAP (<em>Contrast, Repetition, Alignment, Proximity</em>) secara terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>Contrast</em> untuk penekanan elemen primer; <em>Repetition</em> untuk konsistensi pola visual; <em>Alignment</em> untuk keteraturan sumbu optis; <em>Proximity</em> untuk pengelompokan makna (Williams, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>CRAP</code> = akronim pedagogis empat prinsip tata letak halaman menurut Williams (2014); <em>sumbu perataan</em> = garis vertikal/horizontal imajiner yang menyatukan tepi elemen; <em>delta jarak</em> = selisih ruang antar-grup versus intra-grup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi layar: (1) tandai elemen paling penting dan uji apakah kontras ukuran/warnanya jelas berbeda; (2) inventarisasi gaya tombol dan kartu untuk mengecek pengulangan; (3) tarik garis bantu vertikal guna mendeteksi tepi meleset; (4) ukur rasio jarak luar terhadap jarak dalam kelompok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kartu produk lokapasar dengan padding dalam <code>16 px</code>, jarak judul ke harga <code>4 px</code>, dan jarak antar-kartu <code>24 px</code>, prinsip kedekatan jelas memisahkan tiap item. Latihan: audit satu halaman beranda portal berita dan catat minimal satu pelanggaran untuk setiap huruf CRAP.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip komposisi dua dimensi dasar; teori persepsi neurologis yang lebih mendalam diuraikan pada Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi visual sebelum memasuki hukum pengelompokan Gestalt di Bab 2 dan sistem grid di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh teks rata tengah sehingga sumbu perataan kiri hilang dan mata pembaca kesulitan memindai daftar panjang.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip Desain Universal dan Efek Estetika-Kegunaan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kualitas visual dengan persepsi kemudahan penggunaan berdasarkan bukti literatur desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas dan implikasi efek estetika-kegunaan dalam keputusan tata letak antarmuka profesional.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>aesthetic-usability effect</em>; keseimbangan antara keindahan dan kejelasan fungsional; fenomena beban kognitif ekstrinsik akibat ornamen berlebih; prioritas efisiensi tugas (Lidwell et al., 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Aesthetic-usability effect</em> = kecenderungan pengguna menilai antarmuka yang menarik secara visual sebagai lebih mudah digunakan; <em>cognitive load</em> = beban memori kerja akibat elemen tidak relevan; <em>signal-to-noise ratio</em> (<code>SNR</code>) = proporsi elemen informatif terhadap ornamen dekoratif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dua langkah: (1) hitung rasio elemen informatif (judul, nilai data, aksi utama) terhadap elemen dekoratif (garis pembatas ganda, latar berpola); (2) pangkas hiasan yang tidak membantu pembedaan status atau pengelompokan data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dashboard laporan pajak yang menampilkan 12 kartu tanpa border tebal, hanya pemisahan ruang putih dan aksen satu warna utama, memiliki kejelasan visual jauh lebih tinggi dibanding tabel penuh garis kisi gelap. Latihan: identifikasi 5 elemen dekoratif tidak perlu pada tangkapan layar aplikasi favorit lalu rancang versi minimalisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian statistik persepsi pengguna atau survei SUS (dibahas di Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman peran visual dari Subbab 1.A–1.B sebelum membahas beban persepsi Gestalt di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan tampilan cantik untuk menutupi alur navigasi atau label tombol yang membingungkan.</p>
  </details>

  <details>
  <summary><h3>D. Peran Komunikasi Visual dalam Kepercayaan dan Keterbacaan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana konsistensi tipografi, warna, dan tata letak membangun kredibilitas layanan digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi indikator visual yang menumbuhkan atau merusak rasa aman pengguna pada antarmuka sensitif.</p>
  <h4>Poin bahasan</h4>
  <p>Konsistensi identitas visual pada alur finansial dan pemerintahan; kejelasan penanda status (sukses, peringatan, galat); keseragaman proporsi elemen pada berbagai resolusi; menghindari pola visual manipulatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Affordance visual</em> = isyarat rupa yang menandakan fungsi suatu kontrol (misalnya bayangan halus atau garis bawah tautan); <em>konsistensi internal</em> = keseragaman gaya antar-halaman dalam satu produk; <em>pola visual gelap</em> = manipulasi kontras untuk mengarahkan klik tidak diinginkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa kredibilitas visual: (1) pastikan tombol utama selalu memiliki gaya dan warna aksi konsisten; (2) periksa seluruh teks hukum dan biaya memiliki kontras terbaca minimal 4,5:1; (3) seragamkan keluarga ikon dan ketebalan garis (<code>1,5 px</code> atau <code>2 px</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aplikasi pembayaran QRIS, nominal transaksi ditampilkan lebih besar dan kontras daripada iklan promo di bagian bawah; bila tombol Batal dibuat terlalu redup (<code>#6B7280</code> di atas putih hanya 4.83:1 namun lebih kecil dari 12 px), keterpercayaan antarmuka menurun. Latihan: bandingkan dua layar konfirmasi transfer dari dua aplikasi berbeda berdasarkan kejelasan nominal dan aksi pembatalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengupas aspek hukum perlindungan data pribadi atau sanksi regulasi (cakupan buku hukum/UX Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan Subbab 12.B (kontras WCAG) dan Bab 17 (identitas merek dan token desain) (Tidwell et al., 2020; Williams, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai warna abu-abu sangat pucat untuk label biaya layanan sehingga terlihat seperti disembunyikan dan merusak kepercayaan.</p>
  </details>

  <details>
  <summary><h3>E. Ruang Lingkup, Alat Kerja, dan Alur Dokumentasi Visual</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar satuan piksel logis, kepadatan layar, dan format serah terima aset dalam buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi satuan ukuran desain digital (<code>px</code>, <code>pt</code>, <code>dp</code>, <code>rem</code>) dan menyusun spesifikasi layar yang siap diimplementasikan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan piksel fisik versus piksel logis (<code>CSS px</code>); skala kepadatan layar <code>@1x</code>, <code>@2x</code>, <code>@3x</code>; satuan tipografi relatif <code>rem</code> dan <code>em</code>; struktur berkas Figma/spesifikasi token dasar (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>CSS px</code> = piksel referensi independen perangkat; <code>dp</code> (<em>density-independent pixel</em>) = satuan Android setara <code>1 px</code> pada <code>160 dpi</code>; <code>1 rem</code> = ukuran huruf elemen akar HTML (umumnya <code>16 px</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus konversi: <code>px_fisik = px_logis × faktor_skala</code>; <code>nilai_rem = nilai_px / 16</code>. Langkah kerja: (1) rancang pada kanvas <code>@1x</code> (misal <code>390×844</code> mobile atau <code>1440×900</code> desktop); (2) ekspor aset bitmap ke <code>@2x</code>/<code>@3x</code> dan utamakan vektor <code>SVG</code> untuk ikon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ikon berukuran <code>24×24 dp</code> harus diekspor sebagai PNG <code>48×48 px</code> (<code>@2x</code>) dan <code>72×72 px</code> (<code>@3x</code>) atau satu berkas <code>SVG</code>. Jarak <code>24 px</code> sama dengan <code>24 / 16 = 1,5 rem</code>. Latihan: konversi lima ukuran <code>8, 12, 20, 32, 48 px</code> ke <code>rem</code> dan ke dimensi piksel fisik <code>@3x</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pipeline build frontend, optimasi bundler JavaScript, atau pengaturan CI/CD.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konvensi satuan bersama yang dipakai konsisten mulai Bab 3 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang langsung pada kanvas <code>@3x</code> (<code>1170 px</code> lebar) lalu menulis angka ukuran font <code>48 px</code> di spesifikasi tanpa membagi faktor skala.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Persepsi Visual dan Hukum Pengelompokan Gestalt</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mekanisme pengorganisasian visual manusia menurut literatur psikologi Gestalt klasik dan modern sebagai dasar pengelompokan elemen antarmuka.</p>

  <details>
  <summary><h3>A. Pengorganisasian Persepsi: Sosok dan Latar (Figure–Ground)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara sistem visual memisahkan objek aktif dari latar belakang pada layar datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pemisahan sosok-latar (<em>figure–ground</em>) yang tegas pada modal dialog, kartu konten, dan peta navigasi.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>figure–ground</em>; isyarat kontras kecerahan, ketajaman tepi, ukuran relatif, dan simetri; efek lapisan kabur (<em>scrim</em>/<em>backdrop</em>) untuk fokus sementara (Wagemans et al., 2012a; Ware, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Figure</em> = elemen fokus utama yang dikenali sebagai objek utuh; <em>ground</em> = permukaan belakang kontinyu; <em>scrim</em> = lapisan semitransparan gelap (misalnya <code>rgba(0,0,0,0.45)</code>) di belakang dialog.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemisahan: (1) pastikan elemen dialog memiliki luas lebih kecil daripada latar; (2) tambahkan batas tepi kontras atau bayangan tipis; (3) turunkan kecerahan latar belakang 40–60% ketika modal aktif agar fokus optis tidak bercabang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika pengguna menekan Hapus Akun, modal putih lebar <code>400 px</code> di atas <em>scrim</em> hitam <code>45%</code> langsung terbaca sebagai <em>figure</em>. Latihan: sketsa dua kartu notifikasi dan jelaskan isyarat mana yang membuat teks terbaca sebagai objek depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas neuroanatomi retina secara klinis atau kelainan penglihatan patologis.</p>
  <h4>Keterkaitan</h4>
  <p>Mendahului hukum pengelompokan di Subbab 2.B–2.E dan menjadi dasar elevasi visual pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai warna kartu dan latar halaman yang hampir identik (misal <code>#F8F8F8</code> di atas <code>#F5F5F5</code>) tanpa garis tepi atau bayangan sehingga batas objek kabur.</p>
  </details>

  <details>
  <summary><h3>B. Hukum Kedekatan (Proximity) dan Pengelompokan Semantik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kekuatan jarak fisik dalam menyatukan elemen terkait tanpa menambah garis kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proporsi jarak intra-grup terhadap inter-grup untuk menyederhanakan formulir dan daftar data.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>proximity</em> sebagai isyarat pengelompokan terkuat dalam tata letak UI; rasio jarak dalam versus jarak luar; substitusi border dekoratif dengan ruang kosong (Wagemans et al., 2012a; Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>d_in</code> = jarak antara label dengan kolom isian pasangannya; <code>d_out</code> = jarak antar-pasangan field yang berbeda; <em>rasio kedekatan</em> <code>R = d_out / d_in</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain operasional: pertahankan <code>R ≥ 2,0</code> (idealnya <code>2,5–3,0</code>) agar otak mengelompokkan label ke field miliknya secara otomatis tanpa memerlukan kotak pembungkus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Formulir pendaftaran dengan jarak label-ke-input <code>d_in = 6 px</code> dan jarak antar-field <code>d_out = 20 px</code> memiliki rasio <code>R = 20 / 6 = 3,33</code> (jelas terkelompok). Jika <code>d_in = 16 px</code> dan <code>d_out = 20 px</code> (<code>R = 1,25</code>), pengguna rawan mengisi kotak di atasnya. Latihan: perbaiki spasi formulir 5 kolom agar <code>R ≥ 2,5</code> pada skala kelipatan <code>4 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran berlaku untuk spasi vertikal/horizontal statis; interaksi validasi isian formulir dibahas pada pola desain UX.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 4 (ruang kosong) dan Subbab 15.B (formulir web) (Wagemans et al., 2012a; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua jarak vertikal menjadi <code>16 px</code> secara merata sehingga mata tidak mampu membedakan mana label milik field mana.</p>
  </details>

  <details>
  <summary><h3>C. Hukum Kesamaan (Similarity) dan Konsistensi Kontrol</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan keseragaman bentuk, warna, ukuran, dan orientasi untuk menandai fungsi setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sistem atribut visual yang membuat elemen sejenis langsung dikenali tanpa teks instruksi tambahan.</p>
  <h4>Poin bahasan</h4>
  <p>Dimensi kesamaan (warna, bentuk, ukuran, bobot huruf); pengkodean visual tautan, tombol, dan lencana status; bahaya menyamakan tampilan elemen interaktif dengan statis (Wagemans et al., 2012a; Ware, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Atribut preatentif</em> = ciri visual (hue, ukuran, bentuk) yang diproses paralel oleh sistem visual dalam kurang dari <code>200 ms</code> (Ware, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembedaan kelas: (1) tetapkan satu kombinasi unik warna + bentuk untuk tombol primer; (2) seragamkan lencana kategori sebagai pil non-klik berlatar lembut; (3) uji apakah elemen non-klik terlihat berbeda dari tombol yang dapat diklik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila semua tautan navigasi berwarna biru <code>#1D4ED8</code>, tetapi sebuah subjudul informasi non-klik juga diwarnai biru yang sama, pengguna akan mengkliknya berulang kali. Latihan: kelompokkan 8 komponen layar beranda menjadi tombol aksi, tautan teks, dan label pasif dengan pembeda visual non-warna.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas interaksi suara atau navigasi keyboard (fokus Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju hierarki visual di Bab 3 dan token komponen di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat <em>chip</em> filter yang bisa diklik berwujud identik dengan <em>badge</em> status pesanan yang tidak bisa diklik.</p>
  </details>

  <details>
  <summary><h3>D. Kesinambungan (Continuity), Penutupan (Closure), dan Area Umum</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan arah pandang pada karusel, alur langkah (stepper), dan batas konten terpotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai prinsip kesinambungan dan penutupan untuk menandakan konten tergulir serta ikon minimalis yang efisien.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>good continuation</em> untuk jalur pandang lurus/lengkung; <em>closure</em> untuk menyederhanakan bentuk ikon dan grafik; <em>common region</em> sebagai batas kelompok berbasis wadah; <em>common fate</em> untuk elemen bergerak serempak (Wagemans et al., 2012b; Ware, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Common region</em> = pengelompokan akibat bingkai atau bidang latar tertutup; <em>peek card</em> = potongan kartu berikutnya (sekitar <code>16–32 px</code>) pada tepi layar yang mengisyaratkan kemampuan geser horizontal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) tampilkan 10–15% lebar kartu berikutnya pada karusel horizontal untuk memicu prinsip <em>closure</em>; (2) pakai garis penghubung horizontal tipis pada indikator langkah (<em>stepper</em>) agar kontinuitas progres terbaca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada layar ponsel <code>390 px</code> dengan margin kiri-kanan <code>16 px</code> dan gap <code>12 px</code>, jika lebar kartu <code>300 px</code> maka kartu kedua mengintip sebesar <code>390 - 16 - 300 - 12 = 62 px</code> sehingga pengguna otomatis paham bahwa baris dapat digeser. Latihan: hitung lebar kartu agar kartu kedua mengintip <code>28 px</code> pada kanvas <code>360 px</code> dengan margin <code>16 px</code> dan gap <code>12 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik animasi fisika pegas atau shader grafis 3D (dibahas pada modul animasi dan grafika lain).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari komponen kartu dan karusel mobile di Bab 16 serta perancangan ikon di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat karusel horizontal dengan satu kartu penuh selebar layar tanpa potongan tepi kartu berikutnya dan tanpa indikator titik, sehingga konten tersembunyi.</p>
  </details>

  <details>
  <summary><h3>E. Hierarki Kekuatan Sinyal Persepsi dan Resolusi Konflik Gestalt</h3></summary>
  <p><strong>Catatan:</strong> Menentukan aturan prioritas ketika dua prinsip Gestalt saling bertentangan di dalam satu layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan konflik pengelompokan visual dengan menimbang kekuatan relatif <em>common region</em>, <em>proximity</em>, dan <em>similarity</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan kekuatan pengelompokan pada UI modern; metode penyusunan ulang saat warna menabrak kedekatan; bukti riset persepsi pola (Wagemans et al., 2012b; Ware, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Konflik isyarat</em> = situasi ketika satu elemen tampak dekat dengan kelompok A tetapi memiliki warna atau bingkai kelompok B; <em>nesting depth</em> = tingkat kedalaman kotak di dalam kotak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penyelesaian: (1) hindari pembungkus berlapis lebih dari 2 tingkat (<em>card inside card</em>); (2) selaraskan minimal dua isyarat (misal kedekatan + area umum) untuk batas penting; (3) uji tampilan dalam skala abu-abu untuk melihat apakah struktur tetap utuh tanpa warna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel transaksi dengan baris selang-seling abu-abu tipis (<em>zebra striping</em>), garis pembatas vertikal yang tebal justru memicu konflik pengelompokan horizontal vs vertikal. Menghapus garis vertikal membuat pemindaian baris lebih cepat. Latihan: ambil satu desain dashboard yang terasa penuh lalu hapus minimal 30% garis batas dengan menggantinya menggunakan ruang kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup eksperimen psikofisika laboratorium maupun model matematis teori informasi struktural penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan mempersiapkan transisi langsung ke Bab 3 (Hierarki Visual) (Wagemans et al., 2012a; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan border tebal, bayangan berat, warna latar berbeda, dan spasi lebar sekaligus untuk memisahkan satu grup sederhana.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Hierarki Visual, Kontras Ukuran, dan Pola Pemindaian Layar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mengatur urutan perhatian pembaca melalui skala ukuran, bobot, warna, posisi, serta karakteristik pemindaian layar digital.</p>

  <details>
  <summary><h3>A. Pengertian Hierarki Visual dan Tiga Tingkat Prioritas Informasi</h3></summary>
  <p><strong>Catatan:</strong> Membagi setiap elemen antarmuka ke dalam tingkat primer, sekunder, dan tersier secara disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan komponen pada satu layar ke tiga tingkat prioritas visual tanpa membuat semua elemen saling berteriak.</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki primer (aksi/pesan inti), sekunder (konteks pendukung), dan tersier (metadata/tindakan jarang); fungsi <em>focal point</em> tunggal per area layar (Lidwell et al., 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Focal point</em> = elemen pertama yang menarik fiksasi mata dalam <code>50–200 ms</code>; <code>L1 / L2 / L3</code> = pelabelan tingkat prioritas informasi (primer, sekunder, tersier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan: (1) tulis seluruh elemen di layar dalam daftar datar; (2) beri tepat satu label <code>L1</code> untuk inti halaman; (3) tempatkan metadata waktu/kategori pada <code>L3</code> dengan ukuran lebih kecil atau warna netral lebih lembut yang tetap terbaca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kartu artikel: judul berita adalah <code>L1</code> (<code>20 px</code>, bobot 700), ringkasan dua baris adalah <code>L2</code> (<code>14 px</code>, bobot 400), dan nama penulis/tanggal adalah <code>L3</code> (<code>12 px</code>, netral gelap). Latihan: lakukan pelabelan <code>L1/L2/L3</code> terhadap seluruh elemen pada satu layar detail produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan arsitektur navigasi situs secara keseluruhan (ranah Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Berakar pada kontras prinsip CRAP (Bab 1) dan digunakan langsung dalam skala tipografi Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan bobot <code>bold</code>, ukuran besar, dan warna cerah kepada tiga hingga empat elemen berbeda sekaligus sehingga tidak ada titik fokus yang menang.</p>
  </details>

  <details>
  <summary><h3>B. Variabel Preatentif dalam Penentuan Prioritas Mata</h3></summary>
  <p><strong>Catatan:</strong> Memetakan saluran visual mana yang paling cepat dikenali otak untuk membedakan elemen penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi variabel preatentif (ukuran, kecerahan, hue, bobot, posisi) yang hemat dan efektif.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep pemrosesan preatentif Ware (2020); perbedaan efektivitas ukuran/nilai kecerahan dibandingkan rotasi atau bentuk kompleks; risiko interferensi konjungsi (mencampur terlalu banyak variabel).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Saluran preatentif</em> = properti optis yang memunculkan efek menonjol (<em>pop-out</em>) secara instan; <em>conjunction search</em> = pencarian lambat saat target hanya berbeda karena kombinasi dua properti sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur alokasi sinyal: (1) gunakan maksimal dua dimensi kontras sekaligus untuk satu elemen <code>L1</code> (misal ukuran + bobot); (2) cadangkan warna aksen jenuh khusus untuk satu status atau CTA utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menonjolkan satu tombol Simpan di antara empat tombol aksi sekunder, warna aksen primer + ukuran bidang penuh cukup menciptakan <em>pop-out</em> instan tanpa animasi berkedip. Latihan: rancang variasi tombol primer, sekunder, dan tersier menggunakan tepat dua variabel preatentif berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada tampilan antarmuka umum, bukan desain grafik statistik kompleks atau pemetaan spasial.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 2.C (<em>similarity</em>) dan menjadi dasar perancangan palet aksen di Bab 11 (Lidwell et al., 2023; Tidwell et al., 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lima warna aksen berbeda untuk lima kategori menu utama hingga mata kehilangan isyarat aksi terpenting.</p>
  </details>

  <details>
  <summary><h3>C. Pola Pemindaian Layar: F-Pattern, Z-Pattern, dan Layer-Cake</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana pembaca memindai halaman padat teks versus halaman pendaratan ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan penempatan judul, CTA, dan konten penting terhadap pola pemindaian yang relevan dengan jenis halamannya.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik F-pattern pada halaman padat teks tanpa subjudul; Z-pattern pada halaman hero minimalis; <em>layer-cake pattern</em> ketika subjudul jelas membentuk jangkar pandang (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>F-pattern</em> = pemindaian berat di baris atas kiri lalu menurun menyusuri tepi kiri; <em>Z-pattern</em> = jalur diagonal dari kiri atas ke kanan atas, turun ke kiri bawah, berakhir di kanan bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan layout: (1) pada artikel panjang, pecah paragraf dan gunakan subjudul tegas agar memicu <em>layer-cake</em>; (2) pada hero ringkas, letakkan logo kiri atas, navigasi kanan atas, pesan utama tengah/kiri, dan CTA di titik akhir jalur Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Halaman bantuan pelanggan dengan 6 blok FAQ terstruktur memakai <code>H3</code> tebal setiap 4–5 baris menghemat waktu pencarian pengguna dibanding satu dinding teks 400 kata. Latihan: gambar jalur mata untuk satu halaman pendaratan kursus daring dan tentukan posisi CTA paling logis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan metodologi perekaman <em>eye-tracking</em> atau analisis <em>heatmap</em> laboratorium (ranah riset Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan psikologi pemindaian dengan sistem grid di Bab 5–6 dan tipografi tajuk di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap F-pattern sebagai pola ideal yang harus ditiru, padahal ia justru gejala halaman teks kurang terstruktur.</p>
  </details>

  <details>
  <summary><h3>D. Bobot Visual, Keseimbangan Asimetris, dan Titik Berat</h3></summary>
  <p><strong>Catatan:</strong> Mengukur berat relatif elemen berdasarkan luas, intensitas warna, tekstur, dan posisi terhadap sumbu kanvas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan blok foto, teks, dan ruang kosong pada tata letak dua kolom tanpa terlihat miring atau timpang.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor penentu bobot visual (luas, kegelapan, saturasi, kepadatan detail); perbedaan keseimbangan simetris (formal) vs asimetris (dinamis); prinsip pengungkit optis di sekitar garis tengah (Lidwell et al., 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Optical weight</em> = besar daya tarik suatu elemen terhadap mata; <em>fulcrum</em> = titik tumpu atau garis sumbu tengah vertikal kanvas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur koreksi keseimbangan: (1) blok kecil berwarna gelap jenuh dapat mengimbangi blok besar berwarna terang lembut; (2) bila sisi kiri berisi foto besar, beri ruang kosong cukup di sekitar judul kanan agar kedua sisi terasa stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tata letak hero 12 kolom dengan judul teks di kolom 1–6 (latar putih bersih) dan foto produk di kolom 7–12 (kontras tinggi) dapat diseimbangkan dengan memperlebar margin atas-bawah blok judul sehingga bobot bidang bernapas setara. Latihan: uji keseimbangan tiga layout majalah digital dengan membaliknya secara vertikal (<em>upside-down test</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keseimbangan dua dimensi antarmuka, bukan komposisi fotografi seni atau sinematografi.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan Bab 4 (ruang kosong) dan Bab 13 (penggunaan foto dan ilustrasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan ukuran piksel dua blok lalu mengasumsikan keduanya seimbang padahal satu blok hitam pekat dan lainnya abu-abu tipis.</p>
  </details>

  <details>
  <summary><h3>E. Teknik Squint Test dan Audit Blur untuk Menguji Hierarki</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metode verifikasi cepat untuk menguji kejelasan struktur informasi tanpa terganggu bacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji kabur (<em>squint test</em> / Gaussian blur) guna memastikan urutan baca layar tetap sesuai prioritas.</p>
  <h4>Poin bahasan</h4>
  <p>Prosedur <em>squint test</em>; simulasi Gaussian blur <code>6–12 px</code> di Figma; identifikasi elemen yang hilang atau mendominasi secara keliru; kalibrasi skala ulang (Lupton, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Squint test</em> = teknik menyipitkan mata atau menerapkan filter kabur untuk memaksa persepsi hanya menangkap massa ukuran dan kontras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) duplikasi layar menjadi frame uji; (2) terapkan efek <em>layer blur</em> radius <code>8 px</code>; (3) catat 3 area tergelap/terbesar yang pertama terlihat; (4) jika CTA atau judul utama tidak termasuk 3 area itu, naikkan kontras ukuran atau kecerahannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah diberi blur <code>8 px</code>, jika header navigasi dan banner iklan lebih gelap daripada judul artikel dan tombol Daftar, hierarki layar gagal. Latihan: terapkan blur <code>8 px</code> pada tangkapan layar satu laman toko daring lalu urutkan 3 titik fokus dominannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan uji inspeksi visual desainer, bukan pengganti pengujian tugas dengan pengguna nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali sebagai salah satu tahapan dalam audit kualitas visual di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai hierarki semata dari ketajaman detail ikon dan font <code>11 px</code> yang justru menghilang saat dilihat sekilas.</p>
  </details>

  <details>
  <summary><h3>F. Hierarki pada Layar Padat Data dan Pengungkapan Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keterbacaan tabel keuangan, panel kontrol, dan layar konfigurasi melalui <em>progressive disclosure</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas kekacauan visual pada layar padat dengan menyembunyikan opsi sekunder ke lapisan akordeon, laci, atau tampilan detail.</p>
  <h4>Poin bahasan</h4>
  <p>Pola <em>progressive disclosure</em> (Tidwell et al., 2020); pembedaan ringkasan KPI versus rincian baris; penggunaan <em>tabular numerals</em> dan perataan kanan angka untuk keterbacaan cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Progressive disclosure</em> = penyajian informasi bertahap mulai dari ringkasan esensial menuju rincian atas permintaan pengguna; <em>tabular numerals</em> = angka dengan lebar karakter sama agar kolom nominal lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perapian: (1) tampilkan 3–5 metrik inti di baris atas; (2) pindahkan filter lanjutan ke panel lipat; (3) ratakan teks ke kiri dan angka moneter ke kanan menggunakan fitur OpenType <code>tnum</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel saldo berisi 8 kolom dapat diringkas menjadi 4 kolom utama (Tanggal, Deskripsi, Kategori, Nominal) dengan klik baris membuka laci detail nomor referensi dan biaya admin. Latihan: pilih satu layar pengaturan yang rumit dan pecah elemennya menjadi lapisan utama dan lapisan lanjutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas desain query SQL, agregasi data, atau arsitektur BI (dibahas pada buku sains data).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi Bab 15 (aplikasi enterprise dan dashboard).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 15 kolom tabel sekaligus ke layar <code>1280 px</code> dan mengecilkan font hingga <code>10 px</code> agar muat tanpa scroll.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Ruang Kosong (Whitespace), Kepadatan Informasi, dan Keseimbangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlakukan ruang kosong sebagai elemen struktural aktif untuk memisahkan makna, mengendalikan tempo baca, dan mengatur kepadatan layar sesuai konteks produk.</p>

  <details>
  <summary><h3>A. Ruang Kosong Aktif versus Pasif (Makro dan Mikro)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ruang yang dirancang secara sengaja dari sisa ruang akibat tata letak yang tidak terisi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang penggunaan ruang kosong makro (margin dan jeda seksi) serta mikro (spasi antar-huruf, baris, dan padding komponen).</p>
  <h4>Poin bahasan</h4>
  <p>Taksonomi <em>whitespace</em> makro dan mikro; <em>active whitespace</em> sebagai pemisah struktur vs <em>passive whitespace</em> bawaan bingkai; korelasi ruang lega dengan persepsi kejelasan dan kualitas merek (Lupton, 2024; Williams, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Macro whitespace</em> = ruang kosong luas di antara seksi utama atau margin tepi layar; <em>micro whitespace</em> = jarak kecil antar-elemen seperti <code>line-height</code>, padding tombol, dan <em>gutter</em> grid.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: (1) periksa konsistensi jarak makro antar-seksi (misal <code>64–96 px</code> desktop, <code>40–56 px</code> mobile); (2) pastikan padding mikro dalam kartu minimal sama dengan setengah ukuran font judul kartu; (3) cegah ruang kosong terperangkap (<em>trapped white space</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika seksi hero dan fitur dipisahkan <code>80 px</code> di desktop namun dua elemen di dalam satu kartu hanya diberi <code>4 px</code>, proporsi makro-mikro tetap nyaman dibaca karena perbedaan skala jelas. Latihan: beri warna merah pada ruang makro dan biru pada ruang mikro di satu tangkapan layar halaman pendaratan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas biaya ruang cetak kertas atau tata letak buku fisik cetak penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat prinsip kedekatan dari Bab 2 dan menjadi input skala spasi pada Bab 5–6 (Lupton, 2024; Williams, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi setiap sudut kosong dengan banner atau ikon pengisi karena mengira ruang kosong berarti ruang terbuang.</p>
  </details>

  <details>
  <summary><h3>B. Sistem Skala Spasi Berbasis Kelipatan 4 px dan 8 px</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan keputusan jarak acak dengan membangun tangga nilai spasi terukur dan terulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan skala spasi (<em>spacing scale</em>) terstandar berbasis kelipatan <code>4 px</code> atau <code>8 px</code> untuk web dan mobile.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan teknis kelipatan <code>8 px</code> (habis dibagi pada skala layar <code>@1x</code>, <code>@2x</code>, <code>@3x</code>, <code>1,5x</code>); penggunaan sub-kelipatan <code>4 px</code> untuk penyesuaian mikro; penamaan token semantik spasi (Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>space-1 = 4 px</code> (<code>0,25 rem</code>), <code>space-2 = 8 px</code> (<code>0,5 rem</code>), <code>space-3 = 12 px</code>, <code>space-4 = 16 px</code>, <code>space-6 = 24 px</code>, <code>space-8 = 32 px</code>, <code>space-12 = 48 px</code>, <code>space-16 = 64 px</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penetapan: (1) kunci seluruh padding, margin, dan gap ke nilai dalam tangga spasi; (2) pakai <code>4–12 px</code> untuk relasi erat dalam komponen, <code>16–32 px</code> antar-komponen dalam kartu, dan <code>48–96 px</code> antar-seksi halaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kartu ringkasan dengan padding <code>24 px</code> (<code>space-6</code>), jarak judul-ke-deskripsi <code>8 px</code> (<code>space-2</code>), dan jarak deskripsi-ke-tombol <code>20 px</code> (atau dibulatkan ke <code>24 px</code>) menghasilkan ritme konsisten tanpa angka ganjil seperti <code>17 px</code> atau <code>23 px</code>. Latihan: rapikan 10 nilai jarak acak (<code>7, 13, 19, 27, 35, ... px</code>) ke skala kelipatan <code>4 px</code>/<code>8 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sintaks CSS custom properties kompleks selain notasi penamaan token.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam sistem grid Bab 6 dan token desain Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur jarak acak <code>13 px</code>, <code>15 px</code>, dan <code>17 px</code> di komponen berbeda sehingga layar tampak tidak rapi secara halus.</p>
  </details>

  <details>
  <summary><h3>C. Spektrum Kepadatan Informasi: Nyaman, Seimbang, dan Padat</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan jumlah ruang kosong dengan tujuan penggunaan produk, bukan sekadar mengikuti tren minimalis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat kepadatan (<em>comfortable</em>, <em>default</em>, <em>compact</em>) yang tepat untuk aplikasi konsumen, SaaS produktivitas, dan konsol operasional.</p>
  <h4>Poin bahasan</h4>
  <p>Keseimbangan antara kemudahan pemindaian dan efisiensi data per layar; profil kepadatan tinggi pada alat kerja harian (IDE, spreadsheet, dashboard trading) versus rendah pada halaman pemasaran (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Density mode</em> = varian skala spasi dan tinggi baris (misal baris tabel <code>56 px</code> lega, <code>44 px</code> standar, <code>32 px</code> padat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan: (1) gunakan mode lega untuk pengguna pemula/pembacaan santai; (2) gunakan mode standar untuk aplikasi produktivitas harian; (3) sediakan opsi mode padat untuk pengguna ahli yang membandingkan puluhan baris sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel <code>560 px</code> tinggi efektif viewport: mode lega (<code>56 px/baris</code>) memuat <code>10</code> baris; mode standar (<code>40 px/baris</code>) memuat <code>14</code> baris; mode padat (<code>32 px/baris</code>) memuat <code>17</code> baris penuh. Latihan: tentukan mode kepadatan optimal untuk tiga aplikasi berbeda (majalah resep, aplikasi pemesanan tiket, dan panel pemantauan server) beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompresi data jaringan atau virtualisasi DOM untuk ribuan baris.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung desain layar enterprise di Bab 15 dan ergonomi mobile di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan gaya pendaratan mewah penuh ruang kosong ke panel operator logistik sehingga operator harus menggulir berlebihan.</p>
  </details>

  <details>
  <summary><h3>D. Perataan Optik versus Perataan Geometris</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi ilusi optis agar objek berbentuk tidak persegi tampak benar-benar seimbang dan sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan penyesuaian optis (<em>optical alignment</em>) pada ikon segitiga, lingkaran, huruf besar, dan tombol pil.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa pusat geometris sebuah ikon Play (segitiga) terlihat condong ke kiri; kompensasi <em>overshoot</em> pada huruf dan bentuk bulat; penyesuaian padding horizontal lebih lebar pada tombol berbentuk pil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Overshoot</em> = perluasan kecil (<code>1–3%</code> dari tinggi) pada bentuk bulat/lancip melewati garis batas persegi agar tampak sama tinggi; <em>optical center</em> = pusat massa visual elemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kalibrasi: (1) geser ikon segitiga arah kanan sebesar <code>1–2 px</code> ke kanan di dalam lingkaran tombol <code>40–48 px</code>; (2) pada tombol teks, jadikan padding horizontal <code>1,5–2×</code> padding vertikal (misal <code>12 px</code> atas-bawah, <code>24 px</code> kiri-kanan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol pil dengan tinggi <code>44 px</code>, ukuran teks <code>16 px</code>, padding atas-bawah <code>12 px</code>, dan padding kiri-kanan <code>24 px</code> tampak jauh lebih proporsional dibanding padding seragam <code>12 px</code> di semua sisi. Latihan: buat tiga ikon geometris (lingkaran, persegi, segitiga) sejajar horizontal dan hitung penyesuaian optisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi spline Bézier atau konstruksi kurva tipe huruf tingkat lanjut (domain font engineering).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman grid geometris pada Bab 5 dan perancangan ikonografi pada Bab 13 (Lupton, 2024; Williams, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan seluruh perataan semata ke fungsi otomatis perangkat lunak tanpa memeriksa hasil secara visual pada ukuran sebenarnya.</p>
  </details>

  <details>
  <summary><h3>E. Ruang Kosong Terperangkap dan Ritme Vertikal Halaman</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi serta memperbaiki celah kosong canggung di tengah komposisi agar aliran baca tetap mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi <em>trapped whitespace</em> dan mengatur ritme vertikal konsisten dari bagian atas hingga footer.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab ruang kosong terperangkap (tinggi kartu tidak seimbang, teks terlalu pendek di samping foto tinggi); keseragaman irama vertikal; penanganan ujung konten asimetris (Williams, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Trapped whitespace</em> = kantong ruang kosong tertutup di antara elemen yang memutus alur pandang dan memberi kesan elemen tercecer; <em>vertical rhythm</em> = keteraturan pengulangan jarak vertikal di sepanjang halaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga opsi perbaikan: (1) dorong ruang kosong ke sisi luar kanvas (margin); (2) samakan tinggi grid kartu menggunakan pola flex/stretch dengan isi terarah; (3) batasi variasi panjang ringkasan teks (misal 2–3 baris dengan pemotongan rapi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam grid 3 kartu produk di desktop, bila kartu ke-2 punya judul 3 baris sementara kartu ke-1 dan ke-3 hanya 1 baris, gunakan <code>margin-top: auto</code> pada baris harga/tombol sehingga seluruh tombol Beli sejajar lurus di dasar kartu. Latihan: perbaiki sketsa tata letak 3 kolom dengan panjang deskripsi tidak seragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas detail kode CSS Flexbox/Grid lintas peramban lama.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 langsung ke konstruksi sistem grid di Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tombol CTA di dalam baris kartu melayang di ketinggian vertikal berbeda-beda mengikuti panjang kalimat deskripsi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Sistem Grid Klasik, Proporsi Halaman, dan Baseline Grid</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan teori grid klasik gaya Swiss karya Müller-Brockmann serta matematika proporsi halaman dan grid garis dasar sebagai pondasi tata letak terstruktur.</p>

  <details>
  <summary><h3>A. Filosofi Grid Tipografi dan Konstruksi Medan Visual</h3></summary>
  <p><strong>Catatan:</strong> Memahami grid sebagai alat pembawa keteraturan dan kecepatan pengambilan keputusan, bukan sangkar kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi pembagian bidang 2D menjadi kolom, baris, margin, dan gutter berdasarkan tradisi desain Swiss.</p>
  <h4>Poin bahasan</h4>
  <p>Sejarah singkat grid tipografi pascaperang; komponen grid (kolom, baris, modul, <em>gutter</em>, margin, <em>flowline</em>); keseimbangan antara disiplin struktur dan fleksibilitas kreatif (Müller-Brockmann, 1981/1996).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Kolom</code> = jalur vertikal penopang konten; <code>Gutter</code> = celah pemisah antar-kolom; <code>Margin</code> = batas ruang kosong di tepi halaman; <code>Modul</code> = perpotongan kolom dan baris membentuk bidang persegi panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip konstruksi: (1) tentukan ukuran konten dan unit teks dasar terlebih dahulu; (2) bagi bidang cetak/layar menjadi modul teratur (umumnya 4, 8, 12, atau 16 modul); (3) jaga agar seluruh gambar dan blok teks menempel pada batas modul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada buku panduan berkolom 2 dengan lebar area teks <code>38 pc</code> dan gutter <code>2 pc</code>, setiap kolom memiliki lebar <code>(38 - 2) / 2 = 18 pc</code> sehingga gambar bisa direntangkan 1 kolom (<code>18 pc</code>) atau penuh 2 kolom (<code>38 pc</code>). Latihan: gambarkan skema grid 6 kolom dengan margin, gutter, dan dua modul gabungan berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konstruksi grid grafis dan editorial; tata letak fluid berbasis breakpoint CSS dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan historis dan konseptual bagi seluruh Bab 6 (grid responsif web) (Müller-Brockmann, 1981/1996; Bringhurst, 2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan elemen tepat di tengah <em>gutter</em> alih-alih di tepi kolom sehingga struktur grid kehilangan kegunaannya.</p>
  </details>

  <details>
  <summary><h3>B. Jenis Grid: Manuscript, Column, Modular, dan Hierarchical</h3></summary>
  <p><strong>Catatan:</strong> Memilih arsitektur grid yang selaras dengan jenis informasi yang ditampilkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis grid paling cocok untuk artikel panjang, katalog produk, majalah digital, atau aplikasi dasbor.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan empat arsitektur grid klasik; kelebihan dan keterbatasan masing-masing untuk konten linier, perbandingan banyak objek, atau tata letak ekspresif (Lupton, 2024; Müller-Brockmann, 1981/1996).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Manuscript grid</em> = satu kolom blok besar dominan; <em>column grid</em> = beberapa kolom vertikal; <em>modular grid</em> = kolom + baris horizontal teratur; <em>hierarchical grid</em> = pembagian ruang bebas berbasis prioritas konten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan: gunakan <em>manuscript</em> untuk esai/e-book linier; <em>column</em> untuk berita dan halaman artikel; <em>modular</em> untuk katalog/galeri dengan banyak unit setara; <em>hierarchical</em> untuk halaman beranda kurasi editorial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Katalog e-commerce dengan 24 item berdimensi seragam lebih efektif memakai <em>modular grid</em> 4×6 dibanding <em>hierarchical grid</em> yang membuat pengguna kesulitan membandingkan harga secara cepat. Latihan: tentukan jenis grid ideal untuk kamus daring, blog pribadi, portofolio fotografer, dan situs berita.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik rendering tata letak kanvas PDF/LaTeX secara pemrograman.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar penerapan langsung pada grid 12-kolom web responsif di Bab 6 (Müller-Brockmann, 1981/1996; Bringhurst, 2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>modular grid</em> super rumit (16×12) untuk halaman teks sederhana sehingga menyulitkan pemeliharaan.</p>
  </details>

  <details>
  <summary><h3>C. Rasio Proporsi Klasik: Emas, Akar Dua, dan Skala Geometri</h3></summary>
  <p><strong>Catatan:</strong> Mengeksplorasi rasio matematis harmonis untuk membagi lebar area utama terhadap panel samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi kolom utama dan sidebar menggunakan rasio emas, rasio kertas ISO, dan perbandingan bilangan bulat sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio emas (<code>φ ≈ 1,618</code>); rasio ISO 216 (<code>1 : √2 ≈ 1,414</code>); perbandingan praktis <code>2:3</code>, <code>3:4</code>, dan <code>1:2</code>; alasan tidak memaksakan desimal ekstrem ke layar digital (Bringhurst, 2013).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>φ = (1 + √5) / 2 ≈ 1,618</code>; pembagian lebar total <code>W</code> menurut rasio emas menghasilkan <code>W_besar = W / φ ≈ 0,618 W</code> dan <code>W_kecil = W - W_besar ≈ 0,382 W</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) tentukan lebar konten bersih <code>W</code> (tanpa margin); (2) bagi dengan <code>1,618</code> untuk panel utama; (3) bulatkan ke kelipatan <code>8 px</code> atau sesuaikan dengan jumlah kolom terdekat pada grid 12-kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kontainer <code>1200 px</code>, rasio emas membagi area menjadi <code>1200 / 1,618 ≈ 741,6 px</code> (dibulatkan ke <code>744 px</code>) dan <code>456 px</code>. Pada grid 12-kolom, pembagian <code>8 : 4</code> (<code>66,7% : 33,3%</code>) atau <code>7 : 5</code> (<code>58,3% : 41,7%</code>) mendekati rasio tersebut dengan jauh lebih rapi. Latihan: hitung pembagian lebar <code>960 px</code> menurut rasio <code>2:3</code>, <code>1:√2</code>, dan <code>φ</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio dianggap alat bantu awal komposisi, bukan dogma estetika mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan rasio aspek gambar di Bab 13 dan skala tipografi modular di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan lebar sidebar sebagai <code>381,96 px</code> di spesifikasi CSS hanya demi mengejar kesempurnaan rasio emas.</p>
  </details>

  <details>
  <summary><h3>D. Konstruksi Baseline Grid dan Sinkronisasi Tinggi Baris</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan garis dasar teks lintas kolom agar tidak terlihat bergeser atau naik-turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun <em>baseline grid</em> berbasis <code>4 px</code> atau <code>8 px</code> serta menyelaraskan ukuran huruf dan tinggi baris ke dalamnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian <em>baseline</em> dan <em>leading</em>; pemilihan interval <code>4 px</code> (fleksibel untuk UI) vs <code>8 px</code> (ketat untuk editorial); penyesuaian margin atas/bawah judul dan gambar agar kelipatan baseline terjaga (Müller-Brockmann, 1981/1996).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Baseline grid step</code> = <code>g_b</code> (misal <code>4 px</code>); syarat sinkronisasi teks: tinggi baris total <code>L = font_size × line_height</code> merupakan kelipatan bilangan bulat dari <code>g_b</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan: (1) tetapkan teks isi <code>16 px</code> dengan tinggi baris <code>24 px</code> (rasio <code>1,5</code>); (2) gunakan <code>g_b = 4 px</code> sebagai langkah terkecil; (3) pastikan judul, label, dan jarak elemen memiliki total tinggi kelipatan <code>4 px</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pasangan sinkron pada <code>g_b = 4 px</code>: teks isi <code>16/24 px</code> (<code>6×4</code>), teks kecil <code>12/16 px</code> (<code>4×4</code>), subjudul <code>20/28 px</code> (<code>7×4</code>), dan judul utama <code>32/40 px</code> (<code>10×4</code>). Latihan: perbaiki pasangan <code>14/21 px</code> dan <code>18/27 px</code> agar tepat jatuh pada baseline <code>4 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada aplikasi web dinamis, metrik internal font (<em>half-leading</em>) dapat sedikit menggeser teks optis; buku ini membatasi pada perancangan grid desain.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan skala spasi (Subbab 4.B) dan tipografi (Bab 8) (Müller-Brockmann, 1981/1996; Bringhurst, 2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <em>baseline grid</em> kaku <code>8 px</code> untuk seluruh teks UI mikro sehingga jarak label dan ikon terasa terlalu jauh atau terlalu rapat.</p>
  </details>

  <details>
  <summary><h3>E. Memecahkan Grid Secara Sengaja untuk Penekanan Visual</h3></summary>
  <p><strong>Catatan:</strong> Memahami kapan dan bagaimana sebuah elemen boleh keluar dari garis kolom tanpa merusak keteraturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai teknik <em>grid breaking</em> terkontrol (seperti <em>full-bleed hero</em> atau <em>pull quote</em>) guna memecah kejenuhan halaman.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>breaking the grid deliberately</em> (Bringhurst, 2013); perbedaan pelanggaran terencana versus ketidaksengajaan; menjaga minimal satu sumbu utama tetap terkunci saat satu elemen melintasi kolom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Full-bleed</em> = elemen visual membentang penuh 100% lebar viewport menembus margin samping; <em>offset overlap</em> = penumpukan terkontrol dua bidang di batas kolom.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman: (1) pastikan 80–90% struktur halaman tetap patuh pada grid; (2) pecah grid hanya pada 1–2 momen kunci (banner utama, kutipan sorotan, atau gambar transisi); (3) kembalikan teks isi tepat ke kolom grid pada blok berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah artikel fitur menaruh foto lanskap lebar <em>full-bleed</em> <code>1440 px</code> sebagai pembuka, tetapi tetap mengunci lebar kolom paragraf di <code>680 px</code> di bawahnya agar keterbacaan tetap nyaman. Latihan: rancang satu penekanan kutipan sorotan (<em>pull quote</em>) yang memotong batas kolom pada halaman artikel 2 kolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup eksperimen poster seni avant-garde atau layout majalah cetak non-standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup teori klasik Bab 5 dan menyiapkan transisi menuju sistem grid digital di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanggar grid di hampir semua seksi dengan dalih ekspresif sehingga halaman tampak berantakan tanpa irama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Layout Grid Responsif untuk Web dan Layar Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori grid klasik menjadi rumus perhitungan kolom fluid, breakpoint standar, dan adaptasi tata letak lintas perangkat ponsel, tablet, hingga desktop lebar.</p>

  <details>
  <summary><h3>A. Arsitektur Grid 4, 8, dan 12 Kolom pada Layar Digital</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lebar kolom bersih secara presisi dari lebar viewport, margin luar, dan lebar gutter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lebar kolom aktual untuk sistem 4 kolom (mobile), 8 kolom (tablet), dan 12 kolom (desktop).</p>
  <h4>Poin bahasan</h4>
  <p>Alasan matematis memilih <code>12</code> kolom (habis dibagi <code>2, 3, 4, 6</code>); perbedaan <em>fixed grid</em> vs <em>fluid grid</em> vs <em>hybrid grid</em> (kontainer bermaksimum lebar); pemetaan kolom ke span kartu (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>W_col = (W_container − 2 × M − (K − 1) × G) / K</code>, di mana <code>W_container</code> = lebar kontainer, <code>M</code> = margin kiri/kanan, <code>G</code> = lebar gutter, dan <code>K</code> = jumlah kolom.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) tentukan <code>W_container</code> (atau viewport penuh), <code>M</code>, <code>G</code>, dan <code>K</code>; (2) kurangkan total margin dan total gutter; (3) bagi rata dengan <code>K</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada desktop <code>1440 px</code> dengan kontainer maksimum <code>1200 px</code>, <code>K = 12</code>, <code>M = 0</code> (karena sudah terpusat), dan <code>G = 24 px</code>: total gutter = <code>11 × 24 = 264 px</code>, sehingga <code>W_col = (1200 − 264) / 12 = 78 px</code>. Pada mobile <code>390 px</code> dengan <code>K = 4</code>, <code>M = 16 px</code>, <code>G = 12 px</code>: <code>W_col = (390 − 32 − 36) / 4 = 80.5 px</code>. Latihan: hitung lebar kolom untuk tablet <code>768 px</code> (<code>K = 8</code>, <code>M = 24 px</code>, <code>G = 16 px</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri perancangan; implementasi sintaks <code>grid-template-columns</code> dibahas singkat hanya sebagai konteks.</p>
  <h4>Keterkaitan</h4>
  <p>Mengadaptasi prinsip grid Bab 5 langsung ke perangkat digital yang dipakai di Bab 15–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan lebar kolom tetap <code>78 px</code> pada mobile sehingga muncul scroll horizontal yang merusak layar.</p>
  </details>

  <details>
  <summary><h3>B. Breakpoint Standar dan Pendekatan Mobile-First</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik patah perubahan tata letak berdasarkan konten dan keterbacaan, bukan merek ponsel tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel <em>breakpoint</em> standar yang memindahkan susunan kartu dan navigasi secara mulus dari layar kecil ke layar besar.</p>
  <h4>Poin bahasan</h4>
  <p>Filosofi <em>mobile-first</em>; kisaran lebar perangkat umum (<code>360–430 px</code>, <code>768 px</code>, <code>1024 px</code>, <code>1280–1440 px</code>, <code>1920 px</code>); kapan menambah atau menurunkan jumlah kolom konten.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Breakpoint</em> = ambang lebar viewport tempat aturan tata letak berubah (misal <code>sm: 640 px</code>, <code>md: 768 px</code>, <code>lg: 1024 px</code>, <code>xl: 1280 px</code>, <code>2xl: 1536 px</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan: (1) susun seluruh elemen dalam 1 kolom penuh di layar mobile; (2) perlebar secara bertahap dan pecah menjadi 2, 3, lalu 4 kolom tepat saat baris teks atau kartu mulai terlihat terlalu melar; (3) batasi lebar baca kontainer utama pada monitor ultra-wide.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daftar berita berubah dari 1 kolom di <code>360 px</code> menjadi 2 kolom di <code>768 px</code>, 3 kolom di <code>1024 px</code>, dan 4 kolom di <code>1280 px</code>, lalu berhenti melebar dengan <code>max-width: 1280 px</code> di monitor <code>1920 px</code>. Latihan: rancang matriks transformasi span untuk halaman katalog yang terdiri atas sidebar filter, daftar produk, dan footer.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian kompatibilitas peramban lama atau konfigurasi CSS build tool.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi adaptasi web (Bab 15) dan mobile (Bab 16) (Tidwell et al., 2020; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat 12 breakpoint khusus berdasarkan daftar nama model ponsel tertentu sehingga desain rapuh ketika perangkat baru keluar.</p>
  </details>

  <details>
  <summary><h3>C. Adaptasi Navigasi, Sidebar, dan Konten pada Lebar Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Mengatur nasib kolom pendukung ketika ruang horizontal menyempit pada tablet dan ponsel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pola transformasi (<em>reflow, collapse, stack, hide</em>) yang tepat bagi setiap wilayah layar.</p>
  <h4>Poin bahasan</h4>
  <p>Empat pola transformasi responsif; perubahan sidebar kiri desktop menjadi laci (<em>drawer</em>) atau bilah bawah di mobile; penempatan ulang urutan visual agar CTA tetap mudah dijangkau (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Mostly fluid</em> = grid tetap menyempit lalu menumpuk di bawah ambang batas; <em>off-canvas drawer</em> = panel samping tersembunyi di luar viewport hingga dipanggil tombol menu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perencanaan: (1) petakan semua region halaman (header, filter, konten utama, detail samping, footer); (2) beri satu keputusan transformasi per region untuk tablet dan mobile; (3) verifikasi konten terpenting tidak terdorong terlalu jauh ke bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada halaman toko daring, sidebar filter kiri selebar 3 kolom di desktop ditransformasikan menjadi tombol Filter yang membuka <em>bottom sheet</em> di layar <code>390 px</code> agar daftar produk langsung terlihat di paruh atas layar. Latihan: tentukan transformasi mobile untuk layout 3 panel aplikasi email.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen state React/Flutter untuk membuka atau menutup drawer.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan ergonomi jangkauan jempol mobile di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk sidebar filter 12 opsi di bagian atas halaman mobile sehingga pengguna harus menggulir dua layar penuh sebelum melihat produk pertama.</p>
  </details>

  <details>
  <summary><h3>D. Tata Letak Responsif Berbasis Komponen (Container Queries)</h3></summary>
  <p><strong>Catatan:</strong> Merancang komponen mandiri yang menyesuaikan tata letak berdasarkan lebar wadahnya, bukan lebar jendela browser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan harus menggunakan <em>media query</em> (tingkat halaman) versus <em>container query</em> (tingkat komponen).</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan <em>viewport-based breakpoints</em> untuk komponen dapat pakai ulang; konsep <em>container query</em>; varian kartu vertikal vs horizontal tergantung ruang kolom yang ditempatinya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Media query</em> = aturan berbasis lebar total layar; <em>container query</em> = aturan berbasis lebar elemen induk pembungkus komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain: (1) pakai <em>media query</em> untuk struktur makro halaman (navigasi, sidebar, jumlah kolom); (2) pakai <em>container query</em> agar satu komponen kartu dapat tampil horizontal ketika dipasang di kolom lebar (<code>≥ 520 px</code>) dan vertikal ketika ditaruh di kolom sempit (<code>&lt; 520 px</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kartu artikel yang sama diletakkan di area sorotan 8 kolom (<code>~792 px</code>) akan berwujud horizontal (thumbnail kiri, teks kanan), sementara di sidebar 4 kolom (<code>~384 px</code>) otomatis berubah menjadi vertikal (thumbnail atas, teks bawah). Latihan: gambarkan dua varian ukuran untuk komponen kartu profil anggota tim beserta titik alih lebar kontainernya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fallback polyfill untuk browser jadul.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep komponen modular pada <em>Atomic Design</em> di Bab 17 (Tidwell et al., 2020; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat 4 komponen kartu terpisah di sistem desain hanya karena dipasang di 4 lebar kolom berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan Layar Ultra-Wide, Split-Screen, dan Orientasi Lanskap</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keterbacaan dan proporsi ketika jendela aplikasi dilebarkan di luar batas biasa atau diputar miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas lebar maksimum (<code>max-width</code>), perilaku latar belakang, dan adaptasi tinggi layar rendah pada ponsel lanskap.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya teks melar di monitor <code>2560 px</code> atau <code>3440 px</code>; batas aman kontainer baca (<code>65–75 ch</code>); dampak tinggi vertikal pendek (<code>~360 px</code>) ketika ponsel diputar lanskap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>max-width</code> = batas lebar maksimum kontainer konten; <code>safe-area-inset</code> = jarak aman dari potongan kamera/<em>notch</em> dan bilah gestur sistem operasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist layar ekstrem: (1) kunci blok teks panjang maksimal <code>680–760 px</code>; (2) biarkan warna latar seksi melebar penuh sementara konten tetap terpusat; (3) pastikan dialog modal dapat digulir vertikal jika tinggi viewport lebih pendek daripada tinggi modal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Monitor <code>2560×1440 px</code> menampilkan latar belakang header penuh, namun kontainer konten terkunci pada <code>1280 px</code> di tengah sehingga margin kiri-kanan masing-masing bernilai <code>(2560 − 1280) / 2 = 640 px</code>. Latihan: uji tata letak satu modal konfirmasi pada ukuran viewport lanskap <code>844×390 px</code> dan catat elemen yang terpotong.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain antarmuka TV 10-foot atau perangkat realitas virtual (XR).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok Bab 5–6 (tata letak dan grid) sebelum memasuki tipografi pada Bab 7 (Tidwell et al., 2020; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur lebar paragraf <code>100%</code> tanpa batas maksimum sehingga satu baris kalimat membentang 220 karakter di monitor lebar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Anatomi Huruf, Klasifikasi Typeface, dan Karakter Visual</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pemahaman tentang anatomi mikroskopis bentuk huruf dan klasifikasi typeface sebagai dasar pemilihan huruf yang fungsional bagi antarmuka dan identitas merek.</p>

  <details>
  <summary><h3>A. Anatomi Huruf dan Metrik Pembentuk Keterbacaan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali komponen struktural huruf yang secara langsung memengaruhi keterbacaan di layar resolusi beragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi <em>x-height</em>, <em>aperture</em>, <em>counter</em>, <em>ascender</em>, <em>descender</em>, dan ketebalan goresan sebagai kriteria teknis pemilihan font.</p>
  <h4>Poin bahasan</h4>
  <p>Anatomi inti huruf Latin; pengaruh rasio <em>x-height</em> tinggi pada keterbacaan teks ukuran kecil (<code>12–14 px</code>); peran bukaan <em>aperture</em> lebar dalam membedakan huruf <code>c, e, s, a</code> di layar (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>x-height</code> = tinggi huruf kecil seperti <code>x</code> tanpa tangkai; <code>cap height</code> = tinggi huruf kapital; <code>ratio x</code> = <code>x-height / cap height</code> (umumnya <code>0,65–0,78</code> untuk font UI optimal); <em>aperture</em> = celah bukaan pada huruf seperti <code>c, e, a</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi keterbacaan cepat (<em>Il1 test</em>): bandingkan tiga karakter rawan tertukar yaitu huruf kapital <code>I</code>, huruf kecil <code>l</code>, dan angka <code>1</code>, serta kombinasi <code>rn</code> vs <code>m</code>. Font UI yang baik membedakan ketiganya secara tegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ukuran <code>13 px</code>, font dengan <em>x-height</em> besar dan <em>aperture</em> terbuka jauh lebih mudah dibaca pada kode OTP atau nomor rekening dibanding font geometris ber-<em>x-height</em> rendah dan <em>aperture</em> sempit. Latihan: uji dua typeface populer menggunakan string <code>Il1O0 rn m c e s</code> pada ukuran <code>12 px</code> dan <code>16 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain kurva huruf (<em>hinting</em>/<em>kerning table</em>) atau sejarah aksara non-Latin secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan teknis bagi pengaturan skala tipografi di Bab 8 dan <em>font pairing</em> di Bab 9 (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih font UI semata berdasarkan kesan elegan di ukuran <code>48 px</code> tanpa pernah menguji string angka dan kode pada ukuran <code>12–14 px</code>.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi Typeface: Serif, Sans-Serif, Monospace, dan Display</h3></summary>
  <p><strong>Catatan:</strong> Membedakan karakter fungsional serta konteks pemakaian yang tepat bagi setiap keluarga huruf utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kategori typeface yang tepat untuk teks panjang editorial, kontrol UI padat, kode/data tabular, dan tajuk promosi.</p>
  <h4>Poin bahasan</h4>
  <p>Empat kelas besar typeface (Serif, Sans-Serif, Monospace, Display/Script) beserta subkategori populer (Humanist, Grotesque, Neo-Grotesque, Geometric sans; Old-Style, Transitional, Slab serif) (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Typeface</em> = rancangan keluarga huruf secara menyeluruh (misal Inter, Merriweather); <em>font</em> = varian spesifik ukuran/bobot/gaya dari typeface tersebut (misal Inter Bold 16 px); <em>monospace</em> = setiap glif menempati lebar horizontal sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan: (1) gunakan <em>humanist</em> atau <em>neo-grotesque sans-serif</em> untuk antarmuka produk; (2) pakai <em>serif</em> ber-<em>x-height</em> memadai untuk artikel panjang atau nada editorial formal; (3) batasi <em>display</em> khusus judul utama besar; (4) gunakan <em>monospace</em> untuk blok kode, alamat token, atau perbandingan karakter presisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aplikasi perbankan memakai <em>sans-serif</em> bersih untuk menu dan tombol, namun memilih fitur angka <em>tabular lining</em> (lebar angka seragam) pada riwayat mutasi agar kolom rupiah lurus ke bawah. Latihan: pilih satu kelas typeface optimal untuk masing-masing: dashboard keuangan, buku sastra digital, IDE pemrograman, dan poster festival musik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kajian paleografi aksara kuno atau kaligrafi tradisional tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prinsip kontras kelas untuk pemasangan huruf (<em>font pairing</em>) di Bab 9 (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai font <em>display</em> atau <em>script</em> berdekorasi rumit untuk paragraf isi atau label input formulir.</p>
  </details>

  <details>
  <summary><h3>C. Keluarga Huruf Lengkap, Bobot, dan Fitur OpenType untuk UI</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkapan varian bobot, gaya miring sejati, serta fitur OpenType yang membantu ketepatan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ketersediaan varian bobot (<code>400–700</code>), <em>italic</em> asli, dan fitur angka <em>tabular</em> sebelum mengadopsi typeface ke proyek.</p>
  <h4>Poin bahasan</h4>
  <p>Skala bobot standar CSS (<code>100</code>–<code>900</code>); perbedaan <em>true italic</em> vs <em>oblique</em> sintetis; fitur OpenType esensial UI: <code>tnum</code> (<em>tabular numbers</em>), <code>lnum</code> (<em>lining numbers</em>), <code>case</code>, dan <code>ss01</code> (<em>stylistic alternates</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>tnum</code> = angka berlebar seragam untuk tabel/jam/harga; <code>pnum</code> = angka proporsional untuk teks naratif; <code>faux bold</code> = penebalan sintetis peramban yang merusak ketajaman goresan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa sebelum mengadopsi font: (1) pastikan tersedia minimal bobot <code>400</code> (Regular), <code>500</code> (Medium), <code>600</code> (SemiBold), dan <code>700</code> (Bold); (2) uji tampilan diakritik dan tanda baca Bahasa Indonesia (<code>é, Rp, ‰, —</code>); (3) periksa dukungan <code>tnum</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada penghitung waktu mundur lelang (<code>00:59</code> ke <code>00:58</code>), mengaktifkan <code>tnum</code> mencegah digit bergoyang ke kiri-kanan setiap detik ketika angka <code>1</code> berganti menjadi <code>8</code>. Latihan: bandingkan lebar string <code>Rp111.111</code> dan <code>Rp888.888</code> dengan mode <code>pnum</code> vs <code>tnum</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan tata cara mengkompilasi tabel binari OpenType di perangkat lunak pembuat font.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pengaturan kinerja <em>web font</em> pada Bab 9 dan tabel data enterprise di Bab 15 (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan peramban mensintesis <em>faux bold</em> atau <em>faux italic</em> akibat lupa memuat berkas varian bobot yang dipakai.</p>
  </details>

  <details>
  <summary><h3>D. Kepribadian Tipografi dan Kesesuaian dengan Nada Merek</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani struktur geometris huruf dengan persepsi emosional dan posisi produk di benak audiens.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih typeface yang mencerminkan karakter merek (formal, hangat, presisi teknis, atau ramah) tanpa mengorbankan keterbacaan.</p>
  <h4>Poin bahasan</h4>
  <p>Asosiasi visual kelas huruf (kontras goresan tinggi = editorial/mewah; geometris murni = modern/arsitektural; humanis = ramah/mudah didekati); menghindari klise tipografi yang terlalu sering dipakai; uji kecocokan lintas media.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Stroke contrast</em> = perbandingan ketebalan goresan vertikal (<em>stem</em>) terhadap goresan horizontal (<em>crossbar</em>); <em>voice of type</em> = kesan karakter yang dipancarkan oleh bentuk huruf bahkan sebelum kata dibaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) tetapkan 3 kata sifat kepribadian produk (misal: lugas, tepercaya, hangat); (2) kumpulkan 3 kandidat typeface; (3) uji ketiganya pada satu layar representatif penuh teks Bahasa Indonesia; (4) evaluasi konsistensi nada dan keterbacaan ukuran kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Layanan kesehatan masyarakat lebih selaras dengan <em>humanist sans-serif</em> terbuka yang terasa ramah dan sangat jelas pada ukuran teks kecil dibandingkan <em>geometric sans</em> tajam yang terkesan kaku dan dingin. Latihan: pilih satu kata sifat merek dan rekomendasikan dua kandidat typeface dengan justifikasi anatomi goresan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas strategi pemasaran, positioning harga, atau penulisan copywriting merek.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 17 (identitas <em>branding</em> visual) (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar typeface utama hanya karena tren sesaat tanpa mempertimbangkan apakah bobot dan nadanya cocok bagi produk.</p>
  </details>

  <details>
  <summary><h3>E. Dukungan Multiskrip, Bahasa Indonesia, dan Glif Khusus</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keandalan tampilan karakter, simbol mata uang, serta tanda baca baku dalam konteks lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi cakupan subset glif (<em>Latin Extended</em>, tanda kutip tipografi, simbol Rupiah/matematika) dan menghindari <em>missing glyph tofu</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Standar tanda baca tipografi yang benar (tanda hubung <code>-</code>, <em>en-dash</em> <code>–</code>, <em>em-dash</em> <code>—</code>, tanda kutip kurawal <code>“ ”</code>); simbol mata uang dan penulisan angka baku Indonesia (titik pemisah ribuan, koma desimal); risiko glif pengganti (<em>fallback font</em>) yang terlihat janggal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Tofu</em> (<code>□</code>) = kotak kosong yang muncul ketika kode Unicode karakter tidak tersedia di berkas font; <em>font stack</em> = daftar typeface cadangan berurutan di CSS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi glif: uji paragraf contoh yang memuat <code>Rp1.250.000,50</code>, rentang angka <code>2020–2026</code>, simbol derajat <code>32°C</code>, persen, tanda kutip melengkung, serta nama orang dengan aksara beraksen (<code>é, ñ, ö</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penulisan rentang jam yang benar memakai <em>en-dash</em> tanpa spasi (<code>09.00–17.00</code>), bukan tanda hubung pendek (<code>-</code>). Jika font utama tidak memuat simbol <code>→</code> atau <code>✓</code>, gunakan ikon SVG daripada bergantung pada font sistem acak. Latihan: siapkan satu <em>glyph test sheet</em> 10 baris untuk memvalidasi font baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skrip kompleks RTL (Arab/Ibrani) atau vertikal CJK secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan konsistensi ejaan dan presentasi data lokal pada Bab 15 dan 17 (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda kutip lurus (<code>" "</code>) pada teks editorial serta mengabaikan ketidakselarasan tinggi simbol mata uang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Skala Tipografi, Leading, Tracking, dan Keterbacaan Panjang Baris</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aspek matematis dan ergonomis tipografi—mulai dari skala ukuran modular, tinggi baris, panjang karakter optimal, hingga spasi huruf untuk judul maupun teks isi.</p>

  <details>
  <summary><h3>A. Skala Tipografi Modular untuk Hierarki Ukuran Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Membangun tangga ukuran huruf berbasis rasio geometris agar lompatan visual terasa proporsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala tipografi lengkap dari teks keterangan kecil hingga judul utama menggunakan rasio modular standar.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio skala umum: <em>Major Second</em> (<code>1,125</code>), <em>Minor Third</em> (<code>1,200</code>), <em>Major Third</em> (<code>1,250</code>), <em>Perfect Fourth</em> (<code>1,333</code>); pemilihan rasio berbeda antara mobile (sempit) dan desktop (lega) (Lupton, 2024; Bringhurst, 2013).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>s_n = s_0 × r^n</code>, dengan <code>s_0</code> = ukuran dasar teks isi (umumnya <code>16 px</code>), <code>r</code> = rasio skala, dan <code>n</code> = tingkat langkah (positif untuk judul, negatif untuk label kecil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan: (1) kunci <code>s_0 = 16 px</code>; (2) pilih <code>r = 1,200</code> untuk aplikasi padat atau <code>r = 1,250</code> untuk halaman editorial/web; (3) hitung <code>n = -1</code> sampai <code>n = 4</code> lalu bulatkan ke bilangan bulat terdekat yang ramah terhadap baseline grid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <code>s_0 = 16 px</code> dan <em>Major Third</em> (<code>r = 1,25</code>): <code>n=-1</code> → <code>16 / 1,25 = 12.8 px</code> (dibulatkan <code>13 px</code>/<code>12 px</code>); <code>n=0</code> → <code>16 px</code>; <code>n=1</code> → <code>20 px</code>; <code>n=2</code> → <code>25 px</code>; <code>n=3</code> → <code>31.2 px</code> (<code>31</code>/<code>32 px</code>); <code>n=4</code> → <code>39.1 px</code> (<code>39</code>/<code>40 px</code>). Latihan: hitung skala <code>n = -1</code> sampai <code>n = 4</code> untuk rasio <em>Minor Third</em> (<code>1,200</code>) dari basis <code>16 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembulatan dianjurkan ke bilangan bulat piksel agar rendering tetap tajam di layar kepadatan standar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hierarki Bab 3 dan menyelaraskan baseline Bab 5.D (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih 12 ukuran huruf acak berbeda yang hanya berselisih <code>1–2 px</code> (misal <code>15, 16, 17, 18 px</code>) sehingga hierarki gagal terbaca.</p>
  </details>

  <details>
  <summary><h3>B. Tipografi Fluid dengan clamp() Lintas Ukuran Layar</h3></summary>
  <p><strong>Catatan:</strong> Menjaga skala tajuk proporsional tanpa lompatan mendadak saat layar berubah dari ponsel ke desktop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang ekspresi ukuran huruf fluid berbasis nilai minimum, ideal relatif viewport, dan maksimum.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <em>stepped responsive type</em> vs <em>fluid type</em>; menjaga agar tajuk besar desktop (<code>48 px</code>) tidak memenuhi seluruh layar ponsel (<code>390 px</code>); menjaga aksesibilitas zoom browser (tidak mengunci ukuran dengan <code>vw</code> murni).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>font-size: clamp(min, preferred, max)</code>; agar tetap dapat diperbesar 200% oleh pengguna browser, komponen <code>preferred</code> harus menggabungkan unit <code>rem</code> dan <code>vw</code> (misal <code>a rem + b vw</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus interpolasi linier antara titik <code>(v_min, s_min)</code> dan <code>(v_max, s_max)</code>: kemiringan <code>m = (s_max − s_min) / (v_max − v_min)</code>; koefisien <code>vw = m × 100</code>; perpotongan <code>rem = (s_min − m × v_min) / 16</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <code>H1</code> yang tumbuh dari <code>28 px</code> di viewport <code>360 px</code> menjadi <code>48 px</code> di viewport <code>1360 px</code>: <code>m = (48 − 28) / (1360 − 360) = 20 / 1000 = 0,02</code>. Jadi bagian <code>vw = 2vw</code>, dan bagian <code>px = 28 − 0,02 × 360 = 20,8 px = 1.30 rem</code>. Hasilnya: <code>clamp(1.75rem, 1.3rem + 2vw, 3rem)</code>. Cek di <code>860 px</code>: <code>20,8 + 0,02×860 = 38 px</code>. Latihan: hitung ekspresi <code>clamp()</code> untuk <code>H2</code> dari <code>24 px</code> (pada <code>400 px</code>) ke <code>36 px</code> (pada <code>1200 px</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi PostCSS/Tailwind; fokus pada pemodelan matematika ukuran huruf.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan breakpoint fluid Bab 6.B (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>font-size: 5vw</code> murni tanpa <code>clamp()</code> sehingga teks menjadi raksasa di layar lebar dan sangat kecil di layar sempit.</p>
  </details>

  <details>
  <summary><h3>C. Tinggi Baris (Line-Height / Leading) Adaptif Menurut Ukuran dan Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan kerapatan vertikal antar-baris agar mata mudah melompat dari akhir satu baris ke awal baris berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pengali <em>line-height</em> optimal bagi judul besar, teks isi paragraf, dan teks keterangan mikro.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip inversi <em>line-height</em>: semakin besar huruf semakin rapat pengalinya; semakin panjang baris teks semakin longgar pengalinya; perbedaan tinggi baris teks tombol satu baris vs paragraf (Bringhurst, 2013).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>line-height</code> = rasio tanpa satuan terhadap ukuran huruf (misal <code>1,5</code> berarti <code>1,5 × font_size</code>); <em>leading negatif</em> = jarak baris lebih sempit dari tinggi huruf (khusus display).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang patokan operasional: judul display besar (<code>36–64 px</code>) gunakan <code>1,05–1,20</code>; subjudul (<code>20–32 px</code>) gunakan <code>1,20–1,35</code>; teks isi (<code>15–18 px</code>) gunakan <code>1,45–1,65</code>; label mikro UI gunakan <code>1,30–1,40</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Paragraf isi <code>16 px</code> dengan <code>line-height: 1,5</code> memiliki tinggi baris <code>24 px</code> (tepat pada baseline <code>4 px</code>). Bila judul <code>48 px</code> diberi <code>line-height: 1,5</code> (<code>72 px</code>), dua baris judul tampak terpisah jauh seolah dua kalimat berbeda; menurunkannya ke <code>1,15</code> (<code>55 px</code> → dibulatkan <code>56 px</code>) menyatukan judul. Latihan: tentukan tinggi baris optimal dan nilainya dalam piksel untuk <code>12 px</code>, <code>16 px</code>, <code>24 px</code>, dan <code>48 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pengaturan bahasa berbaris vertikal atau font skrip beraksen bertumpuk tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Tersinkronisasi langsung dengan <em>baseline grid</em> di Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu nilai <code>line-height: 1,5</code> seragam untuk seluruh ukuran huruf dari <code>12 px</code> hingga <code>64 px</code>.</p>
  </details>

  <details>
  <summary><h3>D. Panjang Baris Optimal (Measure) dan Tata Letak Paragraf</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kelelahan mata akibat baris teks terlalu lebar atau pemotongan kalimat yang patah-patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi lebar kolom teks editorial dalam rentang karakter optimal di desktop maupun mobile.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang panjang baris nyaman Bringhurst (2013): <code>45–75</code> karakter per baris (ideal ~<code>66 ch</code>) untuk satu kolom; penyesuaian lebih sempit (<code>35–50 ch</code>) untuk multi-kolom atau mobile; pemakaian spasi antar-paragraf vs indentasi baris pertama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>1 ch</code> = lebar karakter angka <code>0</code> pada font dan ukuran aktif; <em>measure</em> = jumlah rata-rata karakter termasuk spasi dalam satu baris teks penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kontrol: (1) tetapkan <code>max-width: 65ch</code> (sekitar <code>600–700 px</code> pada teks <code>16 px</code>) pada kolom artikel; (2) beri jarak bawah antar-paragraf <code>0,75–1,25 em</code> agar batas ide terlihat jelas tanpa enter ganda manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada font <code>16 px</code> dengan lebar rata-rata karakter <code>~8,5 px</code>, baris <code>65</code> karakter membutuhkan lebar <code>65 × 8,5 ≈ 553 px</code>. Pada layar desktop <code>1440 px</code>, kolom artikel harus tetap dibatasi sekitar <code>600–680 px</code> meski sisa layar lebar. Latihan: hitung perkiraan jumlah karakter per baris pada kontainer <code>960 px</code> dengan font <code>16 px</code> (rata-rata <code>8,5 px/karakter</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterbacaan paragraf naratif; bukan tabel atau daftar log kode.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan batas lebar ultra-wide di Bab 6.E (Bringhurst, 2013; Lupton, 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan artikel blog membentang penuh <code>1100 px</code> (~130 karakter/baris) sehingga mata sering salah melompat ke baris sebelumnya.</p>
  </details>

  <details>
  <summary><h3>E. Tracking (Letter-Spacing), Kerning, dan Kapitalisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatur kerapatan horizontal antar-huruf secara halus untuk meningkatkan ketajaman display dan label kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan penyesuaian <em>tracking</em> berbeda untuk huruf kapital semua (<em>all-caps</em>), judul besar, dan teks isi normal.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <em>kerning</em> (pasangan huruf spesifik seperti <code>AV</code>, <code>To</code>) versus <em>tracking</em> (spasi seragam seluruh kata/kalimat); aturan merenggangkan <em>all-caps</em> kecil; aturan merapatkan tajuk besar (Lupton, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Tracking</code> dinyatakan dalam <code>em</code> (misal <code>+0,05em</code> atau <code>-0,02em</code>); <em>optical kerning</em> = penyesuaian celah berdasarkan bentuk optis huruf; <code>letter-spacing: normal</code> = <code>0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan standar: (1) teks isi normal biarkan di <code>0</code>; (2) judul besar (<code>≥ 32 px</code>) dapat dirapatkan sedikit (<code>-0,01em</code> s.d. <code>-0,03em</code>); (3) label huruf kapital kecil (<code>11–13 px</code>, <em>all-caps</em>) wajib dilonggarkan (<code>+0,05em</code> s.d. <code>+0,10em</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada label tabel <code>STATUS PESANAN</code> berukuran <code>11 px</code> kapital semua, memberi <code>letter-spacing: 0.08em</code> (<code>0,88 px</code>) memisahkan bentuk huruf yang padat sehingga jauh lebih cepat terbaca. Sebaliknya, kalimat panjang tidak pernah diberi <em>all-caps</em>. Latihan: tentukan nilai <em>tracking</em> aman untuk <code>H1 48 px</code>, teks isi <code>16 px</code>, dan lencana kategori <code>11 px all-caps</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan tabel kerning manual di FontForge/Glyphs.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketajaman komponen label dan tombol pada Bab 15–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan <em>tracking</em> negatif agresif (<code>-0,08em</code>) pada teks kecil atau membiarkan paragraf panjang ditulis huruf kapital semua.</p>
  </details>

  <details>
  <summary><h3>F. Perataan Teks, Pemotongan Baris, dan Pencegahan Widow/Orphan</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan batas kiri-kanan blok teks agar ritme baca nyaman dan bebas lubang spasi putih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih perataan teks yang tepat (<em>flush left</em> vs <em>center</em> vs <em>justify</em>) serta menghindari <em>widow</em> dan <em>orphan</em> pada tajuk maupun paragraf.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan <em>flush left / ragged right</em> pada layar web tanpa pemenggalan kata (<em>hyphenation</em>); bahaya <em>rivers of white</em> pada teks rata kiri-kanan (<em>justify</em>) di kolom sempit; pembatasan teks rata tengah maksimal 2–3 baris; kontrol <em>text-wrap balance</em> untuk judul (Bringhurst, 2013).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Widow</em> = satu kata/baris terakhir paragraf yang terisolasi sendiri; <em>river</em> = celah putih panjang berkelok vertikal di dalam teks <em>justify</em>; <em>rag</em> = tepi kanan tidak rata pada teks rata kiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan operasional: (1) gunakan rata kiri sebagai default untuk paragraf dan UI; (2) pakai rata kanan khusus kolom angka tabel; (3) batasi rata tengah hanya untuk hero/kartu singkat; (4) terapkan pembagian baris seimbang pada judul agar tidak tersisa 1 kata di baris akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Judul <code>Membangun Sistem Desain Visual Skala Enterprise</code> yang terpotong menjadi 5 kata di baris 1 dan 1 kata (<code>Enterprise</code>) di baris 2 terlihat timpang; menyeimbangkannya menjadi 3 kata + 3 kata membuat blok tajuk stabil. Latihan: identifikasi alasan mengapa kolom selebar <code>320 px</code> di mobile tidak cocok diberi perataan <em>justify</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemenggalan suku kata otomatis khusus bahasa daerah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok parameter mikro tipografi di Bab 8 sebelum memasuki <em>pairing</em> dan performa di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Meratakan tengah (<em>center align</em>) seluruh paragraf penjelasan sepanjang 6–8 baris pada halaman fitur.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Pemasangan Huruf (Font Pairing), Variable Fonts, dan Kinerja Web</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi memadukan dua keluarga huruf secara harmonis, memanfaatkan efisiensi variable fonts, serta mengelola pemuatan font agar tidak mengorbankan kecepatan layar.</p>

  <details>
  <summary><h3>A. Strategi Font Pairing: Kontras Terkontrol vs Satu Superfamily</h3></summary>
  <p><strong>Catatan:</strong> Memadukan dua typeface dengan perbedaan jelas atau memakai satu keluarga multi-gaya yang dijamin selaras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pasangan huruf (<em>font pairing</em>) untuk judul dan isi dengan batas maksimal dua keluarga huruf dalam satu produk.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pendekatan aman: (1) satu <em>sans-serif</em> serbaguna dengan variasi bobot/ukuran; (2) pasangan <em>superfamily</em> (misal Serif + Sans dari perancang sama); (3) kontras kelas jelas (Serif untuk judul + Sans untuk isi UI) dengan <em>x-height</em> sebanding (Lupton, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Superfamily</em> = sekumpulan typeface berbeda kelas (serif, sans, mono) yang dirancang berbagi proporsi, <em>x-height</em>, dan nada visual yang harmonis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi pasangan: (1) batasi maksimal 2 keluarga huruf (+ 1 monospace jika ada kode); (2) pastikan kedua kandidat memiliki rasio <em>x-height</em> berdekatan agar teks sebaris tidak terlihat melompat; (3) bedakan fungsi kedua font secara tegas dan konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Blog teknologi memakai <em>Display/Serif</em> untuk <code>H1–H2</code>, <em>Sans-serif</em> bersih untuk isi/UI, dan <em>Monospace</em> khusus potongan kode—sehingga setiap font punya satu mandat jelas. Latihan: pilih dua skenario produk (portal hukum dan aplikasi belajar anak) lalu tentukan pasangan font paling tepat disertai alasan kontrasnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan logo tipografi kustom (<em>wordmark lettering</em>) dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pilihan kreatif dari Bab 7–8 menuju pengemasan teknis di Subbab 9.B–9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memadukan dua <em>sans-serif</em> yang hampir mirip (misal Arial dan Inter) sehingga tampak seperti ketidaksengajaan, bukan kontras terencana.</p>
  </details>

  <details>
  <summary><h3>B. Variable Fonts dan Sumbu Ukuran Optik (Optical Sizing)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan satu berkas font fleksibel untuk menggantikan banyak berkas statis sekaligus menjaga ketajaman ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja sumbu standar <em>variable font</em> (<code>wght</code>, <code>wdth</code>, <code>opsz</code>, <code>slnt</code>) dan keuntungan ukurannya.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep sumbu variasi kontinu (<em>variation axes</em>); peran <code>opsz</code> dalam menebalkan goresan tipis pada ukuran kecil dan menajamkan detail pada ukuran display; pengurangan jumlah permintaan HTTP berkas font (Lupton, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>wght</code> = sumbu bobot (misal <code>100–900</code>); <code>opsz</code> = sumbu ukuran optis (misal <code>14–32</code>); <code>wdth</code> = lebar karakter; <code>slnt</code> = kemiringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemanfaatan: (1) periksa apakah typeface target menyediakan versi <em>variable</em> (WOFF2); (2) bandingkan ukuran berkas 1 variable font terhadap 4–5 berkas bobot statis (Regular, Medium, SemiBold, Bold); (3) aktifkan <code>font-optical-sizing: auto</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daripada mengunduh 4 berkas statis terpisah (masing-masing ~<code>35 KB</code>, total <code>140 KB</code> dan 4 request), satu berkas <em>variable font</em> WOFF2 ~<code>75–95 KB</code> mencakup seluruh rentang bobot <code>400–700</code> dalam 1 permintaan. Latihan: buat daftar perbandingan kelebihan dan kekurangan variable font vs font statis untuk aplikasi yang hanya membutuhkan 2 bobot.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan sumbu kustom di editor font.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pengoptimalan pemuatan font pada Subbab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>variable font</em> selalu lebih kecil bahkan ketika proyek hanya membutuhkan satu bobot tunggal (<code>400</code>).</p>
  </details>

  <details>
  <summary><h3>C. Format Berkas WOFF2, Subsetting, dan Lisensi Tipografi</h3></summary>
  <p><strong>Catatan:</strong> Menjamin legalitas komersial serta menekan ukuran unduhan font untuk jaringan seluler Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lisensi font (<em>open source</em> OFL vs komersial) dan menentukan subset karakter minimum yang aman.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan kompresi Brotli pada <code>WOFF2</code> dibandingkan <code>TTF</code>/<code>OTF</code>; pengurangan ukuran berkas melalui <em>subsetting</em> Latin + tanda baca lokal; kategori lisensi (SIL OFL, desktop, webfont per pageview, app embed).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>WOFF2</code> (<em>Web Open Font Format 2</em>) = format font web terkompresi standar; <em>subsetting</em> = proses membuang glif bahasa yang tidak dipakai dari berkas font; <em>SIL OFL</em> = lisensi font terbuka untuk pemakaian komersial bebas royalti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pengadaan font: (1) verifikasi hak distribusi (desktop, web, aplikasi mobile, atau embedding e-book); (2) simpan berkas sebagai <code>WOFF2</code>; (3) batasi subset hanya pada <code>latin</code> dan tanda baca/simbol yang benar-benar diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Berkas <code>TTF</code> utuh multibahasa berukuran <code>320 KB</code> sering menyusut menjadi <code>28–45 KB</code> setelah dikonversi ke <code>WOFF2</code> dan di-subset khusus karakter Latin dasar. Latihan: susun daftar periksa 4 poin sebelum menyetujui pemakaian typeface berbayar untuk aplikasi web dan mobile sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan nasihat hukum pengadilan atas sengketa lisensi; rujuk dokumen resmi pemegang lisensi.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan kinerja pemuatan mobile di Subbab 9.D dan panduan merek Bab 17 (Lupton, 2024; Bringhurst, 2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin berkas <code>.ttf</code> lokal dari komputer desainer dan mengunggahnya langsung ke server web tanpa memeriksa lisensi webfont.</p>
  </details>

  <details>
  <summary><h3>D. Strategi Pemuatan Font dan Pencegahan Layout Shift (CLS)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola perilaku tampilan saat berkas font masih diunduh agar teks tetap terbaca dan tata letak tidak meloncat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan strategi <code>swap</code>, <code>optional</code>, dan <code>fallback</code> serta merancang metrik <em>fallback font</em> yang mendekati font utama.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah <em>FOIT</em> (teks tak terlihat) versus <em>FOUT</em> (perubahan font sekilas); dampak loncatan ukuran baris terhadap <em>Cumulative Layout Shift</em> (<code>CLS</code>); penggunaan <code>size-adjust</code> dan font cadangan sistem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>FOIT</code> = <em>Flash of Invisible Text</em>; <code>FOUT</code> = <em>Flash of Unstyled Text</em>; <code>font-display: swap</code> = tampilkan fallback instan lalu tukar saat siap; <code>CLS</code> = metrik pergeseran visual tak terduga saat halaman dimuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur minimisasi loncatan: (1) gunakan <code>font-display: swap</code> untuk teks konten utama; (2) <em>preload</em> hanya 1–2 varian paling kritis (misal Regular dan Bold di atas lipatan); (3) pilih font sistem cadangan dengan rasio lebar/<em>x-height</em> paling dekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan seluler 3G/4G lambat, halaman tanpa strategi fallback bisa menampilkan area kosong selama 1,5–2 detik (FOIT); memakai <code>swap</code> membuat headline langsung terbaca dalam milidetik. Latihan: urutkan prioritas 3 varian font untuk di-preload pada sebuah halaman artikel berita.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konfigurasi CDN, HTTP/3, atau caching header sisi server.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan kepatuhan performa mobile (Bab 16) dan daftar periksa handoff (Bab 18) (Lupton, 2024; Bringhurst, 2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang <code>preload</code> pada 8 berkas font sekaligus sehingga justru memblokir pengunduhan gambar hero dan CSS inti.</p>
  </details>

  <details>
  <summary><h3>E. Tipografi untuk Antarmuka Gelap (Dark Mode) dan Layar OLED</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan bobot huruf, warna teks, dan spasi agar tidak berpendar (<em>halation</em>) pada latar belakang gelap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkalibrasi warna dan bobot tipografi agar tetap tajam dan nyaman dibaca pada antarmuka mode gelap.</p>
  <h4>Poin bahasan</h4>
  <p>Fenomena <em>halation</em> (efek pendar teks putih murni <code>#FFFFFF</code> di atas hitam murni <code>#000000</code>); penyesuaian bobot font sedikit lebih tipis atau lebih longgar pada teks terang di atas gelap; uji astigmatisme ringan (Ware, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Halation</em> = persepsi pendar cahaya tipis di sekitar huruf kontras ekstrem pada latar gelap yang membuat teks terasa buram; <em>off-white text</em> = putih sedikit diredupkan (misal <code>#E5E7EB</code> atau <code>#F1F5F9</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kalibrasi dark mode: (1) hindari pasangan ekstrem <code>#FFFFFF</code> di atas <code>#000000</code> untuk paragraf panjang; (2) gunakan latar abu-abu gelap <code>#121212</code>–<code>#18181B</code> dengan teks <code>#E4E4E7</code>; (3) perhatikan bahwa font bobot <code>400</code> terasa sedikit lebih tebal di latar gelap, tambahkan sedikit <code>letter-spacing</code> bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Teks putih lembut <code>#E5E7EB</code> di atas latar gelap <code>#121826</code> mengurangi efek silau pendar dibanding putih murni di atas hitam pekat sambil tetap memberikan kontras sangat nyaman (lebih dari 14:1). Latihan: rancang tiga tingkat warna teks dark mode (primer, sekunder, tersier) untuk latar <code>#111827</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rumus luminansi dan perhitungan kontras matematis dark mode diuraikan tuntas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari tipografi (Bab 7–9) ke kelompok teori warna (Bab 10–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membalik warna putih menjadi hitam pekat <code>#000000</code> dan teks hitam menjadi <code>#FFFFFF</code> secara otomatis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Fisika Warna, Ruang Warna sRGB, HSL, dan OKLCH</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan dasar ilmiah representasi warna digital, kelemahan perseptual model HSL klasik, serta keunggulan ruang warna OKLCH menurut spesifikasi W3C CSS Color Module Level 4.</p>

  <details>
  <summary><h3>A. Cahaya, Persepsi Warna Manusia, dan Gamut Layar</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana warna layar dihasilkan secara aditif dan dibatasi oleh gamut perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pencampuran aditif RGB dari subtraktif CMYK serta menjelaskan arti gamut sRGB dan Display P3.</p>
  <h4>Poin bahasan</h4>
  <p>Pencampuran cahaya aditif (layar) vs pigmen subtraktif (cetak); kepekaan sel kerucut L, M, S di retina; perbedaan gamut standar <code>sRGB</code>, lebar <code>Display P3</code>, dan batas warna <em>out-of-gamut</em> (Ware, 2020; W3C, 2026).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Gamut</code> = himpunan warna yang dapat direproduksi suatu perangkat; <code>sRGB</code> = ruang warna standar web sejak 1996; <code>Display P3</code> = gamut lebih luas (~25% lebih luas dari sRGB) yang umum di layar OLED dan perangkat modern.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain lintas perangkat: (1) pastikan warna merek utama dan teks antarmuka selalu aman dalam gamut <code>sRGB</code>; (2) pakai warna gamut lebar (<em>Display P3</em>) hanya sebagai penyempurnaan progresif dengan fallback otomatis ke <code>sRGB</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Logo hijau neon di monitor P3 dapat tampak kusam saat dibuka di laptop kantor berlayar sRGB jika tidak diuji lintas gamut. Latihan: identifikasi tiga konteks produk digital yang wajib memprioritaskan akurasi warna sRGB dibanding warna P3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manajemen profil ICC cetak offset atau fisika spektrofotometri industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual bagi model numerik HSL (Subbab 10.C) dan OKLCH (Subbab 10.D) (W3C, 2026; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang seluruh UI pada monitor gamut lebar tanpa mengecek tampilan pada layar laptop sRGB kelas menengah.</p>
  </details>

  <details>
  <summary><h3>B. Model Warna RGB, Notasi Heksadesimal, dan Kanal Alfa</h3></summary>
  <p><strong>Catatan:</strong> Membaca dan mengonversi nilai warna 8-bit layar serta memahami perilaku transparansi di atas latar berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kode warna heksadesimal 6-digit dan 8-digit serta memprediksi tampilan lapisan semitransparan.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur kanal <code>R, G, B</code> rentang <code>0–255</code> (<code>256^3 = 16.777.216</code> warna); notasi heksadesimal <code>#RRGGBB</code>; kanal alfa (<code>opacity</code> vs <code>rgba</code>) dan rumus pencampuran alfa di atas warna latar (W3C, 2026).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Hex = #RRGGBB</code> (tiap pasang digit basis 16 bernilai <code>0–255</code>); <em>alpha compositing</em>: <code>C_out = α × C_fg + (1 − α) × C_bg</code> untuk masing-masing kanal linier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi hex ke desimal: pisah pasangan byte, lalu hitung <code>16 × digit_pertama + digit_kedua</code>. Untuk transparansi, jangan mengandalkan kontras warna teks sebelum dicampur dengan latar aktualnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kode biru aksi <code>#2563EB</code> memiliki <code>R = 2×16+5 = 37</code>, <code>G = 6×16+3 = 99</code>, dan <code>B = 14×16+11 = 235</code>. Jika teks putih (<code>255</code>) diberi <code>opacity: 0.6</code> di atas latar hitam (<code>0</code>) dalam perhitungan sRGB sederhana, kecerahannya turun mendekati <code>153</code> (abu-abu). Latihan: konversi kode <code>#10B981</code> dan <code>#F59E0B</code> ke triplet desimal <code>(R, G, B)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format HDR 10-bit/16-bit atau algoritma kompresi citra JPEG/WebP.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk perhitungan luminansi relatif pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan <code>opacity</code> seluruh tombol atau teks sekunder tanpa menguji apakah rasio kontras hasilnya jatuh di bawah batas baca.</p>
  </details>

  <details>
  <summary><h3>C. Model HSL: Intuisi Hue, Saturation, Lightness dan Keterbatasannya</h3></summary>
  <p><strong>Catatan:</strong> Memakai model HSL untuk memanipulasi palet dasar sekaligus mengenali ketidakseragaman kecerahan perseptualnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun variasi warna (<em>tint/shade</em>) menggunakan HSL dan menjelaskan mengapa dua warna dengan <code>L</code> sama tidak tampak sama terang.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga parameter HSL (<code>H: 0–360°</code>, <code>S: 0–100%</code>, <code>L: 0–100%</code>); konversi RGB ke HSL; kelemahan utama HSL: kuning <code>hsl(60, 100%, 50%)</code> tampak jauh lebih terang daripada biru <code>hsl(240, 100%, 50%)</code> meskipun keduanya memiliki <code>L = 50%</code> (Ware, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>L = (max(r,g,b) + min(r,g,b)) / 2</code> di mana <code>r, g, b ∈ [0, 1]</code>; <code>S</code> mengukur kejenuhan relatif terhadap rentang kecerahan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembentukan skala netral/aksen cepat di HSL: kunci <code>H</code> tetap sama, turunkan <code>S</code> pada warna sangat terang/gelap (sekitar <code>10–30%</code>) agar tidak terlihat neon, lalu naikkan <code>L</code> bertahap dari <code>10%</code> ke <code>96%</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Warna <code>#2563EB</code> (<code>RGB: 37, 99, 235</code>) setara dengan <code>hsl(221°, 83%, 53%)</code>. Untuk membuat latar peringatan lembut sekeluarga, ubah <code>L</code> menjadi <code>95%</code> dan <code>S</code> menjadi <code>80%</code>. Namun jangan asumsikan warna kuning dengan <code>L = 50%</code> punya kontras sama terhadap putih seperti biru dengan <code>L = 50%</code>. Latihan: hitung nilai <code>L</code> (lightness HSL) untuk <code>#F59E0B</code> (<code>245, 158, 11</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas model HSB/HSV secara mendalam karena fokus web berada pada HSL dan OKLCH.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan motivasi kuat beralih ke ruang warna perseptual OKLCH pada Subbab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun lencana status berwarna biru, hijau, merah, dan kuning memakai <code>L = 50%</code> seragam lalu heran mengapa teks putih tidak terbaca di atas kuning.</p>
  </details>

  <details>
  <summary><h3>D. Ruang Warna Perseptual OKLCH dan Spesifikasi CSS Color Level 4</h3></summary>
  <p><strong>Catatan:</strong> Memahami standar warna modern yang menyelaraskan angka kecerahan numerik dengan persepsi mata manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan sintaks <code>oklch(L C H)</code> untuk merancang palet warna multi-merek dengan kontras konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan ruang silinder geometris (HSL) versus ruang perseptual (OKLCH); makna <em>Lightness</em> (<code>L: 0–1</code> atau <code>0–100%</code>), <em>Chroma</em> (<code>C: 0–~0,4</code>), dan <em>Hue</em> (<code>H: 0–360°</code>); dukungan gamut P3 dan pemetaan gamut (W3C, 2026).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>oklch(L C H)</code>: <code>L</code> = kecerahan perseptual seragam (<code>0</code> hitam, <code>1</code> putih); <code>C</code> = intensitas warna murni; <code>H</code> = sudut rona warna (misal merah ~<code>25°</code>, hijau ~<code>145°</code>, biru ~<code>260°</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan palet setara kontras: (1) kunci nilai <code>L</code> (misal <code>0,55</code> untuk tombol aksi primer atau <code>0,94</code> untuk latar lencana lembut); (2) ubah hanya sudut <code>H</code> (misal biru, hijau, ungu) sambil menjaga <code>C</code> di batas gamut aman; (3) verifikasi ulang rasio kontras sRGB akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima warna lencana kategori dengan <code>L = 0,92</code> dan <code>C = 0,04</code> pada sudut <code>H = 25°, 90°, 150°, 250°, 310°</code> akan tampak memiliki kecerahan latar yang seragam sehingga teks gelap <code>L = 0,25</code> konsisten terbaca di semua kategori. Latihan: jelaskan dua keuntungan utama OKLCH dibanding HSL saat membuat sistem desain multi-tema.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan matriks transformasi CIE XYZ ke LMS ke Oklab secara aljabar penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perancangan sistem palet terstruktur pada Bab 11 dan token semantik pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai <em>Chroma</em> ekstrem (<code>C = 0,38</code>) tanpa memeriksa pemotongan gamut (<em>clipping</em>) di layar sRGB biasa.</p>
  </details>

  <details>
  <summary><h3>E. Interaksi Warna, Kontras Simultan, dan Ilusi Kecerahan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan temuan klasik Josef Albers agar persepsi warna tidak menipu saat dipasang di atas latar berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi bagaimana warna latar menggeser persepsi rona dan kecerahan elemen di atasnya serta mengkompensasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Efek <em>simultaneous contrast</em> menurut Albers (2013); bagaimana abu-abu netral tampak hangat di atas latar biru dingin dan tampak sejuk di atas latar jingga; pengaruh ukuran bidang terhadap persepsi saturasi (area kecil tampak lebih kusam).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Kontras simultan</em> = perubahan persepsi kecerahan atau rona suatu warna akibat warna latar di sekelilingnya; <em>tint bias</em> = penambahan sedikit rona merek (1–5% chroma) ke skala abu-abu agar terasa terpadu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengujian: (1) letakkan token warna teks/ikon yang sama pada latar putih, abu-abu muda, dan gelap; (2) periksa apakah abu-abu murni terlihat pucat mati di samping warna aksen jenuh; (3) jika perlu, beri sedikit rona dingin/hangat ke palet netral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu tombol merah yang sama akan tampak jauh lebih terang saat dikelilingi latar hitam pekat dibanding saat dikelilingi latar putih bersih—itulah sebabnya palet <em>dark mode</em> sering memerlukan penurunan saturasi sekitar 10–20% (Albers, 2013). Latihan: uji satu warna teks abu-abu <code>#64748B</code> di atas tiga latar berbeda (putih, krem hangat, biru sangat muda) dan catat pergeseran kesannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori warna lukisan cat minyak atau pigmen tradisional.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori warna Bab 10 ke desain palet Bab 11 dan kalibrasi mode gelap Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kode hex yang sama persis akan selalu terasa identik ketika dipindahkan dari kartu putih ke panel berwarna.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Harmoni Warna, Psikologi Kontekstual, dan Perancangan Palet</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode praktis membangun palet antarmuka yang fungsional, proporsi distribusi 60-30-10, serta pemetaan warna semantik untuk status sistem.</p>

  <details>
  <summary><h3>A. Aturan Proporsi 60-30-10 dan Dominasi Netral dalam UI</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan porsi penggunaan warna primer, sekunder, dan aksen agar antarmuka tetap tenang dan fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi luas permukaan layar ke proporsi 60% warna dominan netral, 30% warna sekunder/struktural, dan 10% warna aksen.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi warna ruang layar (60-30-10); mengapa 80–90% aplikasi produktivitas modern didominasi skala netral (putih/abu-abu); cadangan warna aksen khusus untuk aksi primer dan sinyal penting (Lidwell et al., 2023; Williams, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>60%</code> = latar kanvas/permukaan utama (biasanya netral); <code>30%</code> = elemen struktural (teks, sidebar, kartu, batas tipis); <code>10%</code> = warna merek dan tombol CTA utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit proporsi: (1) potret layar aplikasi lalu perkirakan persentase luas bidang warna; (2) jika warna merek jenuh mengisi lebih dari 25% layar, pindahkan sebagian ke variasi sangat pucat atau netral; (3) pastikan tombol CTA tetap menjadi satu-satunya titik aksen paling terang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada dashboard e-commerce, latar abu-abu sangat pucat <code>#F8FAFC</code> + kartu putih menempati ~65% area, teks gelap + navigasi samping menempati ~27%, sementara biru aksi <code>#2563EB</code> hanya ~8% pada tombol Tambah Produk dan tab aktif. Latihan: evaluasi proporsi warna pada satu tangkapan layar aplikasi mobile favorit Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Proporsi 60-30-10 adalah heuristik komposisi, bukan rumus kaku yang mengikat poster promosi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hierarki visual Bab 3 dan diterapkan langsung dalam token desain Bab 17 (Albers, 2013; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mewarnai header, sidebar, latar kartu, dan tombol seluruhnya dengan warna merek cerah hingga mata kelelahan.</p>
  </details>

  <details>
  <summary><h3>B. Skema Harmoni Roda Warna: Monokromatik, Analog, dan Komplementer</h3></summary>
  <p><strong>Catatan:</strong> Memilih hubungan sudut rona warna yang serasi untuk kebutuhan ilustrasi, kategori, dan aksen merek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun palet berbasis sudut rona terukur pada roda warna HSL/OKLCH untuk tiga skema harmoni utama.</p>
  <h4>Poin bahasan</h4>
  <p>Skema <em>monochromatic</em> (satu <code>H</code>, variasi <code>L/S</code>), <em>analogous</em> (<code>H ± 30°</code>), <em>complementary</em> (<code>H + 180°</code>), dan <em>split-complementary</em> (<code>H ± 150°</code>); kapan menghindari warna komplementer murni berdampingan (getaran kromatik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>ΔH</code> = selisih sudut rona pada lingkaran <code>360°</code>: analog ≈ <code>25–45°</code>; triadik = <code>120°</code>; komplementer = <code>180°</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembentukan: (1) pilih satu warna utama <code>H_0</code>; (2) tentukan apakah produk butuh kesan tenang (monokromatik/analog) atau kontras tinggi (split-komplementer); (3) turunkan saturasi warna sekunder agar tidak bersaing dengan CTA utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika merek utama menggunakan biru <code>H = 221°</code>, skema analognya mengambil <code>191°</code> (sian) dan <code>251°</code> (indigo) untuk grafik dan ilustrasi pendukung, sementara warna peringatan komplementer hangat berada di sekitar <code>41°</code> (kuning-oranye) dengan saturasi terkendali. Latihan: hitung sudut rona analog dan split-komplementer untuk warna hijau primer <code>H = 155°</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas harmoni pigmen tradisional RYB pelukis secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan baku penyusunan skala warna 50–950 pada Subbab 11.C (Albers, 2013; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh teks merah terang tepat di atas latar hijau terang (komplementer penuh sama luminansi) sehingga menimbulkan efek getar optis.</p>
  </details>

  <details>
  <summary><h3>C. Membangun Skala Warna 10–11 Langkah (50 sampai 950)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tangga kecerahan terstruktur dari sangat terang hingga sangat gelap untuk setiap peran warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tangga warna <code>50–950</code> untuk palet netral dan warna merek agar semua kebutuhan latar, batas, teks, dan kondisi hover tercukupi.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi penomoran <code>50, 100, 200, ..., 900, 950</code>; pemetaan praktis langkah (<code>50–100</code> untuk latar lembut, <code>200–300</code> untuk border, <code>500–600</code> untuk tombol/ikon, <code>700–950</code> untuk teks); penggunaan OKLCH untuk langkah merata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Scale ramp</em> = deret terurut kecerahan dari <code>50</code> (<code>L ≈ 0,97</code>) hingga <code>950</code> (<code>L ≈ 0,15</code>) pada satu keluarga rona warna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) letakkan warna merek utama pada posisi <code>500</code> atau <code>600</code>; (2) tentukan <code>50</code> sangat terang untuk latar <em>badge/alert</em>; (3) pastikan <code>700–900</code> cukup gelap untuk teks di atas <code>50–100</code> (rasio kontras ≥ 4,5:1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada skala netral Slate: <code>50</code> (<code>#F8FAFC</code>) dipakai untuk latar halaman, <code>200</code> (<code>#E2E8F0</code>) untuk garis pemisah kartu, <code>600</code> (<code>#475569</code>) untuk teks sekunder, dan <code>900</code> (<code>#0F172A</code>) untuk teks utama (rasio kontras terhadap putih <code>17.85:1</code>). Latihan: petakan kegunaan UI yang tepat untuk langkah <code>100</code>, <code>300</code>, <code>600</code>, dan <code>800</code> dari sebuah skala biru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan kode generator skema JSON otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi sistem token semantik di Bab 17.B (Albers, 2013; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan warna <em>hover</em> tombol dengan cara asal menggelapkan <code>brightness</code> tanpa tangga skala yang terdokumentasi.</p>
  </details>

  <details>
  <summary><h3>D. Warna Semantik Status Sistem dan Pengkodean Non-Warna</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan warna informasi, sukses, peringatan, dan bahaya yang konsisten serta tidak bergantung pada warna semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang empat paket warna status sistem lengkap dengan penanda teks/ikon pendamping agar aman bagi pengguna buta warna.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi warna semantik (biru = info, hijau = sukses, kuning/amber = peringatan, merah = galat/bahaya); pemisahan tegas warna merek dari warna semantik jika merek berwarna merah/hijau; kewajiban isyarat ganda WCAG 2.2 SC 1.4.1 (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SC 1.4.1 Use of Color</code> (Level A) = warna tidak boleh menjadi satu-satunya penanda informasi, aksi, atau status elemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur paket status: (1) definisikan 3 token per status: latar lembut (<code>50</code>), batas/ikon (<code>500/600</code>), dan teks gelap (<code>700/800</code>); (2) selalu pasangkan ikon unik (centang, segitiga seru, silang) + teks jelas; (3) uji simulasi buta warna merah-hijau (<em>deuteranopia</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika aplikasi pesan-antar makanan memiliki warna merek merah terang, tombol galat/hapus harus dibedakan dengan ikon tempat sampah + label tegas atau memakai corak merah lebih gelap agar tidak tertukar dengan tombol Pesan Sekarang. Latihan: rancang pesan validasi formulir untuk tiga status (berhasil, peringatan stok menipis, gagal koneksi) menggunakan kombinasi warna + ikon + label teks.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit teknologi bantu menyeluruh dan rincian kriteria aksesibilitas penuh dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan token semantik yang diuji kontras matematisnya pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan titik merah dan titik hijau berukuran <code>8 px</code> tanpa teks atau bentuk berbeda untuk membedakan status server aktif dan mati.</p>
  </details>

  <details>
  <summary><h3>E. Konteks Budaya dan Psikologi Warna Terapan di Pasar Global dan Lokal</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana makna warna bergeser antar-industri dan konteks budaya sehingga terhindar dari asosiasi keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pilihan warna merek terhadap konvensi sektor industri dan norma budaya audiens sasaran.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa makna warna bersifat kontekstual (tidak mutlak universal); perbedaan asosiasi di sektor finansial, kesehatan, edukasi, dan ritel Indonesia; keterbatasan klaim psikologi warna populer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Asosiasi kontekstual</em> = makna budaya atau sektor yang melekat pada suatu warna berdasarkan pengalaman kolektif audiens, misalnya merah pada laporan pasar saham Asia Timur (naik) vs Amerika/Eropa (turun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) identifikasi norma warna kompetitor utama di kategori produk; (2) tentukan apakah ingin selaras dengan ekspektasi sektor atau tampil berbeda secara terukur; (3) validasi tidak ada konflik makna terhadap status peringatan/keamanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada antarmuka bursa saham internasional, warna hijau berarti naik dan merah berarti turun, tetapi pada beberapa pasar Asia Timur konvensi warnanya terbalik—sehingga penambahan panah <code>▲</code> / <code>▼</code> dan tanda <code>+</code> / <code>−</code> menjadi wajib. Latihan: bandingkan dua pilihan warna utama untuk aplikasi kesehatan ibu dan anak serta jelaskan kesesuaian kontekstualnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori psikoanalisis warna atau terapi kromatik medis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan membuka jalan ke perhitungan kontras objektif di Bab 12 (Albers, 2013; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip klaim umum tanpa konteks seperti 'biru pasti meningkatkan konversi 20%' untuk membenarkan perubahan warna produk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Luminansi Relatif, Rasio Kontras WCAG, dan Desain Dark Mode</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan matematis luminansi relatif dan rasio kontras WCAG 2.2 (SC 1.4.3 & 1.4.6) secara tepat serta penerapannya pada perancangan mode gelap. Audit kepatuhan WCAG menyeluruh (keyboard, ARIA, screen reader) tetap berada di Buku 14.</p>

  <details>
  <summary><h3>A. Linearisasi sRGB dan Rumus Luminansi Relatif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecerahan fisik relatif suatu warna digital berdasarkan sensitivitas spektral mata manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan linearisasi gamma kanal sRGB dan menghitung nilai luminansi relatif <code>L</code> secara manual maupun dengan skrip.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa kanal hijau menyumbang bobot terbesar (<code>71,52%</code>), merah menengah (<code>21,26%</code>), dan biru terkecil (<code>7,22%</code>); ambang linearisasi sRGB <code>0,04045</code>; rentang nilai <code>L ∈ [0, 1]</code> (W3C, 2023/2024; W3C, 2026).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>c = C_8bit / 255</code>; jika <code>c ≤ 0,04045</code> maka <code>c_lin = c / 12,92</code>, selain itu <code>c_lin = ((c + 0,055) / 1,055)^2,4</code>; luminansi relatif <code>L = 0,2126 × R_lin + 0,7152 × G_lin + 0,0722 × B_lin</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) bagi tiap nilai R, G, B dengan 255; (2) linearisasi masing-masing kanal menggunakan rumus piecewise di atas; (3) kalikan dengan bobot <code>0,2126</code>, <code>0,7152</code>, dan <code>0,0722</code> lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk warna putih <code>#FFFFFF</code>, <code>L = 1.0000</code>. Untuk warna abu-abu teks <code>#475569</code>, <code>L = 0.0886</code>. Untuk biru tombol <code>#2563EB</code>, <code>L = 0.1532</code>. Sementara warna kuning-amber <code>#F59E0B</code> memiliki luminansi jauh lebih tinggi, yaitu <code>L = 0.4389</code> karena komponen hijau dan merahnya dominan. Latihan: hitung nilai luminansi relatif untuk warna abu-abu netral murni <code>#808080</code> (<code>R=G=B=128</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rumus resmi WCAG 2.x; tidak membahas detail kalibrasi monitor fisik atau kolorimetri laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi rumus rasio kontras di Subbab 12.B (W3C, 2023/2024; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan bobot luminansi langsung ke nilai <code>R, G, B</code> yang belum dilinearisasi sehingga hasilnya meleset tajam.</p>
  </details>

  <details>
  <summary><h3>B. Rasio Kontras WCAG 2.2: Level AA, AAA, dan Teks Besar</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keterbacaan pasangan warna teks dan latar terhadap ambang standar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kontras <code>CR</code> serta menentukan apakah pasangan warna lulus batas minimum AA teks normal (<code>4,5:1</code>), teks besar/UI (<code>3:1</code>), atau AAA (<code>7:1</code>).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus rasio kontras WCAG 2.2 SC 1.4.3 (AA) dan SC 1.4.6 (AAA); definisi teks besar (<code>≥ 18 pt ≈ 24 px</code> normal atau <code>≥ 14 pt ≈ 18,66 px</code> bold); pengecualian logo/dekoratif murni (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>CR = (L_terang + 0,05) / (L_gelap + 0,05)</code>, rentang nilai dari <code>1:1</code> (identik) hingga <code>21:1</code> (hitam di atas putih).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) hitung <code>L_1</code> dan <code>L_2</code>; (2) tempatkan nilai lebih besar sebagai pembilang; (3) bandingkan hasil dengan ambang: teks normal ≥ <code>4,5:1</code> (AA) atau <code>7,0:1</code> (AAA); teks besar dan komponen UI aktif ≥ <code>3,0:1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengujian pasangan nyata di atas putih (<code>L = 1,0000</code>): teks sekunder <code>#475569</code> (<code>L = 0.0886</code>) menghasilkan <code>CR = 7.58:1</code> (Lulus AA &amp; AAA); teks <code>#64748B</code> (<code>L = 0.1706</code>) menghasilkan <code>CR = 4.76:1</code> (Lulus AA tipis); tombol biru <code>#2563EB</code> (<code>L = 0.1532</code>) dengan teks putih menghasilkan <code>CR = 5.17:1</code> (Lulus AA). Sebaliknya, teks putih di atas amber <code>#F59E0B</code> hanya <code>CR = 2.15:1</code> (Gagal!), sehingga wajib diganti teks gelap <code>#0F172A</code> yang menghasilkan <code>CR = 8.31:1</code>. Latihan: tentukan apakah pasangan <code>#94A3B8</code> di atas <code>#FFFFFF</code> memenuhi syarat AA untuk teks paragraf.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria fokus keyboard, <em>alt text</em>, dan audit layar pembaca lengkap diserahkan ke Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai sebagai standar wajib dalam perancangan tombol (Bab 15–16) dan audit akhir (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan rasio <code>4,46:1</code> menjadi <code>4,5:1</code> padahal secara teknis gagal memenuhi batas minimum WCAG SC 1.4.3.</p>
  </details>

  <details>
  <summary><h3>C. Kontras Non-Teks, Indikator Fokus, dan Garis Batas Input</h3></summary>
  <p><strong>Catatan:</strong> Memastikan batas kolom formulir, ikon fungsional, dan cincin fokus keyboard terlihat jelas tanpa menebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih warna batas kontrol interaktif dan indikator fokus yang melampaui ambang kontras <code>3:1</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Cakupan kontras non-teks (batas field input, ikon tombol tunggal, grafik status); standar cincin fokus WCAG 2.2 SC 2.4.13 (perimeter outline ≥ <code>2 px</code> dan kontras <code>3:1</code> terhadap warna bersebelahan); keseimbangan estetika minimalis versus kejelasan batas (W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>UI Component Contrast ≥ 3,0:1</code> terhadap bidang di sekelilingnya; <em>focus ring</em> = penanda visual aktif saat elemen dipilih melalui keyboard.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbaikan field input: (1) pastikan garis border input bukan abu-abu pucat tak terlihat (misal <code>#E2E8F0</code> di atas putih hanya ~1,3:1); (2) gunakan abu-abu menengah lebih tegas atau tambahkan kontras latar yang jelas antara field dan kanvas; (3) sediakan cincin fokus <code>2 px</code> ber-offset <code>2 px</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ikon tutup (<code>×</code>) abu-abu pucat di pojok modal tanpa border harus digelapkan hingga minimal <code>3:1</code> agar jelas dikenali sebagai tombol interaktif oleh pengguna penglihatan rendah. Latihan: periksa satu formulir masuk di web dan catat apakah garis batas kotak isian memiliki kontras memadai terhadap latar halaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen urutan <em>tab index</em> atau kode ARIA (fokus Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan gaya komponen formulir web di Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus <code>outline: none</code> pada CSS tanpa menyediakan gaya fokus pengganti yang memiliki kontras jelas.</p>
  </details>

  <details>
  <summary><h3>D. Simulasi Defisiensi Penglihatan Warna (Color Blindness)</h3></summary>
  <p><strong>Catatan:</strong> Menguji desain antarmuka terhadap tiga jenis buta warna paling umum agar informasi penting tidak lenyap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pemeriksaan visual terhadap <em>deuteranopia</em>, <em>protanopia</em>, dan <em>tritanopia</em> serta menyesuaikan palet grafik dan status.</p>
  <h4>Poin bahasan</h4>
  <p>Prevalensi defisiensi merah-hijau (<em>deuteranopia/protanopia</em>) dan biru-kuning (<em>tritanopia</em>); mengapa grafik garis dan peta panas rawan gagal dibaca; teknik substitusi pola garis putus-putus, tekstur, atau label langsung (Ware, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Deuteranopia</em> = berkurangnya sensitivitas kerucut hijau; <em>Protanopia</em> = berkurangnya sensitivitas kerucut merah; <em>Tritanopia</em> = berkurangnya sensitivitas kerucut biru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) aktifkan filter simulasi buta warna pada Figma/DevTools; (2) periksa seluruh lencana status, grafik batang, dan tombol aksi; (3) pastikan elemen yang bermakna berbeda tetap dapat dibedakan melalui label, bentuk ikon, atau variasi kecerahan (<em>value</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada grafik perbandingan dua garis (Target vs Realisasi), gunakan satu garis solid biru gelap dan satu garis putus-putus oranye terang (kontras luminansi tinggi + perbedaan pola), bukan pasangan merah dan hijau setara kecerahan. Latihan: evaluasi satu tangkapan layar diagram atau peta status menggunakan simulasi skala abu-abu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aspek medis genetika penglihatan atau standar alat bantu optik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat aturan pengkodean non-warna dari Subbab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji rasio kontras hitam-putih namun lupa bahwa dua warna berbeda (merah dan hijau) dapat memiliki luminansi identik.</p>
  </details>

  <details>
  <summary><h3>E. Arsitektur Palet Mode Gelap (Dark Mode) yang Sehat dan Terukur</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan palet terang menjadi mode gelap yang terstruktur menggunakan lapisan elevasi tonal, bukan inversi naif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun token permukaan, teks, dan warna aksen khusus untuk mode gelap yang memenuhi kontras AA.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa mode gelap memakai lapisan abu-abu gelap bertingkat (<em>surface elevation</em>) daripada bayangan hitam; penurunan saturasi warna aksen agar tidak menyilaukan; pemetaan ulang token semantik antara mode terang dan gelap (W3C, 2023/2024; Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Surface-0</code> (kanvas dasar) = paling gelap (misal <code>#0B1120</code> atau <code>#121826</code>); <code>Surface-1</code> (kartu) = sedikit lebih terang (<code>#1E293B</code>); <code>Surface-2</code> (modal/popover) = lebih terang lagi (<code>#334155</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi: (1) ganti latar dasar menjadi gelap bernuansa dingin/netral tipis (hindari hitam pekat <code>#000000</code> untuk UI padat); (2) nyatakan kedalaman kartu dengan menaikkan luminansi permukaan sekitar 3–6% per tingkat; (3) turunkan saturasi aksen merek lalu cek ulang rasio kontras terhadap <code>Surface-1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada latar gelap <code>#121826</code> (<code>L = 0.0092</code>), teks utama <code>#E5E7EB</code> (<code>L = 0.7981</code>) menghasilkan rasio <code>CR = 14.32:1</code>, dan teks sekunder <code>#94A3B8</code> (<code>L = 0.3595</code>) menghasilkan <code>CR = 6.92:1</code>—keduanya sangat nyaman dan jauh melampaui batas AA 4,5:1. Latihan: petakan 5 token semantik (<code>bg-canvas</code>, <code>bg-surface</code>, <code>border-subtle</code>, <code>text-primary</code>, <code>text-muted</code>) untuk tema terang dan tema gelap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi skrip JavaScript pengubah tema atau penyimpanan preferensi di <code>localStorage</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan tipografi mode gelap dari Subbab 9.E dan token multi-tema di Bab 17.B (W3C, 2023/2024; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang bayangan hitam lembut (<code>box-shadow: 0 4px 12px rgba(0,0,0,0.15)</code>) pada kartu mode gelap yang sama sekali tidak terlihat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Ikonografi, Citra, Ilustrasi, dan Rasio Aspek Media</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengatur standar visual untuk elemen non-teks: konsistensi geometri ikon, penggunaan foto produk, gaya ilustrasi sistem, serta perhitungan rasio aspek responsif.</p>

  <details>
  <summary><h3>A. Konstruksi Grid Ikon, Ketebalan Garis, dan Keselarasan Gaya</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar seluruh ikon dalam satu aplikasi terlihat berasal dari satu tangan desainer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dan menyusun spesifikasi keluarga ikon (ukuran kanvas, <em>live area</em>, ketebalan garis, gaya ujung sudut).</p>
  <h4>Poin bahasan</h4>
  <p>Grid kanvas ikon standar (<code>16, 20, 24 px</code>); area aman (<em>padding</em> dalam) ikon agar ukuran visual seragam; perbedaan gaya <em>outline</em> vs <em>filled</em> vs <em>duotone</em>; penggunaan ikon <em>filled</em> untuk menandai status aktif di bilah navigasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Live area</code> = area kerja aktif di dalam kotak kanvas ikon (misal <code>20×20 px</code> di dalam kanvas <code>24×24 px</code> dengan padding <code>2 px</code> per sisi); <code>stroke-width</code> = ketebalan garis vektor (umumnya <code>1,5 px</code> atau <code>2 px</code> pada ukuran <code>24 px</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist konsistensi paket ikon: (1) kunci satu ketebalan garis seragam di seluruh aplikasi; (2) samakan gaya ujung (<em>linecap round</em> atau <em>square</em>) dan sudut (<em>linejoin round</em> atau <em>miter</em>); (3) jangan mencampur dua pustaka ikon berbeda gaya tanpa penyesuaian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kotak <code>24×24 px</code> dengan <em>padding</em> <code>2 px</code>, ikon lingkaran boleh menyentuh <code>20 px</code> penuh sedangkan ikon persegi pekat dikecilkan ke <code>18×18 px</code> agar bobot visualnya setara (prinsip keseimbangan optis Subbab 4.D). Latihan: audit 6 ikon pada satu layar navigasi aplikasi untuk mengecek keseragaman ketebalan garis dan gaya sudut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik menggambar path Bézier dari awal di Illustrator.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan konsistensi hukum <em>similarity</em> dari Bab 2.C (Tidwell et al., 2020; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang ikon tipis <code>1 px</code> di sebelah ikon tebal <code>3 px</code> lalu menempelkannya tepat tanpa <em>padding</em> di dalam kotak tombol.</p>
  </details>

  <details>
  <summary><h3>B. Kapan Memakai Ikon Saja vs Ikon + Label Teks</h3></summary>
  <p><strong>Catatan:</strong> Menghindari ambiguitas visual akibat ikon abstrak yang dipaksa berdiri sendiri tanpa penjelasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan ikon mana yang cukup dikenal secara universal dan mana yang wajib disertai label teks pendamping.</p>
  <h4>Poin bahasan</h4>
  <p>Ikon universal terbatas (Cari, Tutup, Rumah, Keranjang, Tambah, Kembali); bahaya ikon metafora samar pada fitur baru; manfaat label pendek 1–2 kata untuk meningkatkan kecepatan pindai dan akurasi klik (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Icon-only control</em> = tombol yang tidak menampilkan teks terlihat; <em>ambiguous signifier</em> = simbol yang maknanya membutuhkan tebakan pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keputusan: (1) gunakan ikon tanpa teks hanya bila sudah sangat baku dan ruang benar-benar terbatas (misal tombol <code>×</code> di sudut dialog); (2) wajibkan ikon + label teks singkat pada navigasi utama (<em>bottom bar/sidebar</em>) dan aksi kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bilah navigasi bawah mobile dengan 4 menu (Beranda, Cari, Pesanan, Akun) akan jauh lebih jelas bila setiap ikon <code>24 px</code> disertai label <code>11 px</code> di bawahnya dibandingkan deretan ikon tanpa teks. Latihan: pilih 5 ikon umum dan tulis label teks singkat paling lugas bagi masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan atribut teknis <code>aria-label</code> bagi ikon tombol berada pada cakupan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan desain bilah navigasi mobile pada Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat ikon bintang, hati, dan pita berdampingan tanpa label sehingga pengguna bingung membedakan Favorit, Suka, dan Simpan.</p>
  </details>

  <details>
  <summary><h3>C. Rasio Aspek Media, Pemotongan Responsif, dan Pencegahan Distorsi</h3></summary>
  <p><strong>Catatan:</strong> Mengunci proporsi gambar agar tidak gepeng atau memotong subjek utama di berbagai ukuran kartu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi gambar responsif untuk rasio aspek standar dan menetapkan titik fokus pemotongan (<em>focal point</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Rasio aspek umum: <code>16:9</code> (video/hero), <code>4:3</code> (presentasi/katalog), <code>3:2</code> (fotografi), <code>1:1</code> (avatar/produk), <code>4:5</code> (umpan vertikal); perilaku pemotongan <code>cover</code> vs <code>contain</code> (TIDAK pernah meregangkan gambar secara bebas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Tinggi = Lebar × (R_t / R_l)</code> untuk rasio <code>R_l : R_t</code>; <code>object-fit: cover</code> = penuhi wadah sambil memotong tepi; <code>object-fit: contain</code> = tampilkan seluruh gambar tanpa terpotong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol media: (1) kunci rasio wadah kartu dengan <code>aspect-ratio</code> agar tinggi kanvas sudah dipesan sebelum gambar selesai dimuat (mencegah CLS); (2) gunakan <code>object-position: center top</code> untuk foto potret manusia agar kepala tidak terpotong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kartu artikel dengan lebar <code>360 px</code> dan rasio <code>16:9</code> memiliki tinggi <code>360 × (9 / 16) = 202.5 px</code> (dibulatkan <code>202</code> atau <code>203 px</code>). Pada wadah katalog produk <code>1:1</code> berukuran <code>240×240 px</code>, foto botol tinggi sebaiknya memakai <code>contain</code> dengan latar seragam agar tutup botol tidak terpotong. Latihan: hitung tinggi gambar untuk lebar <code>480 px</code> pada rasio <code>16:9</code>, <code>4:3</code>, dan <code>4:5</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kompresi codec video H.265/AV1 atau streaming adaptif HLS.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi loncatan tata letak (CLS) bersama strategi pemuatan font Bab 9.D (Tidwell et al., 2020; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur lebar <code>100%</code> dan tinggi tetap <code>200 px</code> tanpa <code>object-fit: cover</code> sehingga wajah pada foto menjadi gepeng melebar.</p>
  </details>

  <details>
  <summary><h3>D. Fotografi Produk, Arahan Seni, dan Overlay Teks di Atas Gambar</h3></summary>
  <p><strong>Catatan:</strong> Menjamin teks judul tetap terbaca jernih ketika ditumpuk di atas foto latar yang penuh detail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih foto berkualitas serta merancang lapisan gradasi (<em>scrim</em>) untuk melindungi kontras teks di atas citra.</p>
  <h4>Poin bahasan</h4>
  <p>Konsistensi pencahayaan, arah kamera, dan suhu warna pada foto katalog; teknik melindungi keterbacaan teks di atas foto: <em>gradient scrim</em>, <em>solid tint overlay</em>, atau memindahkan teks keluar dari area foto; menghindari foto stok klise.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Linear gradient scrim</em> = lapisan gradasi halus dari transparan (<code>rgba(0,0,0,0)</code>) di tengah foto menuju gelap (<code>rgba(0,0,0,0.65)</code>) di area penempatan teks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemasangan teks di atas foto: (1) periksa area paling terang di belakang teks pada foto; (2) tambahkan gradasi gelap atau kotak latar semitransparan hingga rasio kontras teks terburuk mencapai ≥ <code>4,5:1</code>; (3) uji kembali dengan foto berbeda bila konten bersifat dinamis dari pengguna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kartu berita memiliki judul putih di pojok kiri bawah foto; tanpa lapisan gradasi bawah <code>0% → 70%</code> hitam, kata-kata yang kebetulan jatuh di atas baju putih subjek akan hilang seluruhnya. Latihan: sebutkan tiga teknik alternatif agar judul tetap terbaca tanpa menggelapkan seluruh foto.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teknik penyuntingan RAW kamera atau color grading sinema.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan aturan kontras WCAG di Bab 12.B dan sosok-latar di Bab 2.A (Tidwell et al., 2020; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan teks putih langsung di atas foto ramai hanya bermodal bayangan huruf tipis (<em>drop shadow</em> buram).</p>
  </details>

  <details>
  <summary><h3>E. Gaya Ilustrasi, Keadaan Kosong (Empty State), dan Konsistensi Visual</h3></summary>
  <p><strong>Catatan:</strong> Memakai ilustrasi untuk memperjelas keadaan layar kosong, panduan awal, dan pesan kesalahan dengan tetap selaras terhadap palet merek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pedoman gaya ilustrasi singkat (palet, ketebalan garis, tingkat abstraksi) agar layar tidak terkesan campur aduk.</p>
  <h4>Poin bahasan</h4>
  <p>Peran fungsional ilustrasi (memandu tindakan di <em>empty state</em>, meredam ketegangan saat error); aturan tidak menumpuk ilustrasi dekoratif berlebihan di layar kerja harian; penyelarasan warna ilustrasi ke token merek.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Empty state</em> = tampilan layar saat pengguna belum memiliki data atau hasil pencarian nihil; biasanya terdiri atas ilustrasi ringan + pesan penyebab + satu tombol aksi berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi gaya: (1) batasi ilustrasi pada 2–4 warna dari palet merek dan skala netral; (2) kunci satu tingkat kedetailan (misal datar geometris atau garis minimalis); (3) jaga agar ilustrasi tidak mengalahkan ukuran tombol aksi utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Halaman Keranjang Kosong menampilkan ilustrasi tas belanja sederhana berdiameter <code>120 px</code> dalam dua warna netral dan satu aksen merek, kalimat 'Keranjang Anda masih kosong', dan satu tombol Jelajahi Produk. Latihan: tuliskan spesifikasi singkat gaya ilustrasi (palet, rasio detail, ketebalan stroke) untuk aplikasi edukasi remaja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik menggambar ilustrasi karakter digital atau rigging 2D.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan identitas merek pada Bab 17.A (Tidwell et al., 2020; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ilustrasi 3D mengilap di halaman login, kartun garis di empty state, dan foto stok di halaman checkout.</p>
  </details>

  <details>
  <summary><h3>F. Format Aset Grafis Web: SVG, WebP, AVIF, dan Optimasi</h3></summary>
  <p><strong>Catatan:</strong> Memilih format berkas grafis yang paling tepat agar ketajaman visual tinggi sekaligus beban unduhan ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih format optimal bagi ikon/logo (<code>SVG</code>), fotografi (<code>WebP/AVIF</code>), dan tangkapan layar grafis tajam.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan vektor (<code>SVG</code>) vs raster (<code>PNG, JPEG, WebP, AVIF</code>); kapan transparansi membutuhkan <code>WebP/PNG</code>; pentingnya menyediakan dimensi <code>width</code> dan <code>height</code> pada aset agar tata letak stabil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SVG</code> = format grafis vektor berbasis XML yang tetap tajam di semua skala; <code>WebP/AVIF</code> = format raster modern dengan kompresi lebih efisien daripada JPEG/PNG klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel keputusan cepat: logo/ikon/diagram sederhana → <code>SVG</code>; foto dan banner bergradasi → <code>WebP</code> atau <code>AVIF</code> (dengan fallback JPEG bila diperlukan); grafis antarmuka berteks tajam butuh transparansi → <code>WebP lossless</code> atau <code>PNG</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah banner foto <code>1200×675 px</code> yang semula <code>420 KB</code> sebagai PNG dapat menyusut drastis menjadi sekitar <code>55–90 KB</code> dalam format WebP berkualitas 80% tanpa kehilangan ketajaman kasat mata. Latihan: tentukan format ekspor terbaik untuk empat aset: logo vektor, foto profil, ikon notifikasi 24 px, dan grafik tabel rumit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi pipeline CDN pengubah ukuran gambar otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi optimasi aset performa dari Bab 9.C–9.D sebelum audit handoff Bab 18 (Tidwell et al., 2020; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekspor logo dan ikon antarmuka sebagai berkas <code>PNG @1x</code> sehingga pecah kabur di layar Retina atau <em>zoom</em> peramban.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kedalaman Visual, Elevasi, Bayangan, dan Micro-Detailing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik membangun kedalaman ruang berlapis di atas layar datar melalui bayangan realistis, garis batas halus, sudut melengkung konsentris, dan status interaktif.</p>

  <details>
  <summary><h3>A. Sistem Elevasi dan Hirearki Bidang Lapisan (Z-Axis)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat ketinggian logis setiap komponen agar elemen mengambang tidak tampak berbaur dengan kanvas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan komponen UI ke dalam 4–5 tingkat elevasi (<code>z0</code> hingga <code>z4</code>) yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Metafora kertas bertumpuk pada cahaya vertikal lembut; hierarki lapisan: kanvas dasar (<code>z0</code>), kartu (<code>z1</code>), sticky bar/menu melayang (<code>z2</code>), laci samping/bottom sheet (<code>z3</code>), dialog modal/toast (<code>z4</code>) (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Elevasi</code> = jarak virtual suatu permukaan terhadap kanvas dasar; semakin tinggi elevasi, semakin lebar sebaran bayangan (<em>blur radius</em>) dan semakin lembut intensitas tepinya (pada mode terang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur definisi sistem: (1) kunci maksimal 4–5 token elevasi (<code>shadow-xs</code> hingga <code>shadow-xl</code>); (2) pastikan elemen yang menimpa elemen lain selalu memakai tingkat elevasi lebih tinggi; (3) di mode gelap, kombinasikan perubahan kecerahan latar permukaan dengan border tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dropdown menu yang muncul dari tombol di dalam kartu <code>z1</code> wajib berada pada tingkat <code>z2</code> sehingga sebaran bayangannya jelas melayang di atas teks kartu di bawahnya. Latihan: urutkan lima komponen (kanvas utama, toast notifikasi, kartu katalog, modal konfirmasi, navbar menempel) dari elevasi terendah ke tertinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencahayaan grafis 3D seperti <em>ray tracing</em> atau <em>ambient occlusion</em> shader.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan konsep <em>figure–ground</em> dari Bab 2.A dan elevasi mode gelap dari Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan bayangan tebal pekat setara modal dialog kepada setiap kartu kecil dalam daftar 20 item.</p>
  </details>

  <details>
  <summary><h3>B. Anatomi Bayangan Realistis (Layered Box-Shadows)</h3></summary>
  <p><strong>Catatan:</strong> Merancang bayangan lembut yang menyerupai cahaya alami, bukan noda hitam kotor di sekeliling kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bayangan berlapis (<em>ambient shadow</em> + <em>key shadow</em>) dengan parameter <code>offset-y</code>, <code>blur</code>, <code>spread</code>, dan <code>alpha</code> terkontrol.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa satu bayangan hitam pekat (<code>rgba(0,0,0,0.4)</code>) tampak kuno; manfaat menggabungkan satu bayangan kecil tegas (kontak langsung) dengan satu bayangan lebar tipis (cahaya sebar); penggunaan rona bayangan sedikit bernuansa biru/slate gelap dibanding hitam murni.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>box-shadow: x y blur spread color</code>; <em>key shadow</em> = bayangan terarah dari sumber cahaya atas; <em>ambient shadow</em> = bayangan menyebar lembut di sekeliling alas objek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Resep bayangan kartu rapi: <code>0 1px 2px rgba(15,23,42,0.06), 0 8px 20px -4px rgba(15,23,42,0.08)</code>. Semakin tinggi elevasi, naikkan <code>y</code> dan <code>blur</code> secara proporsional sambil menjaga nilai <code>alpha</code> tetap rendah (<code>0,04–0,14</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kartu putih berlatar <code>#F8FAFC</code> dengan bayangan dua lapis tipis tersebut tampak terangkat secara alami tanpa terlihat kotor. Jika batas masih terasa kurang jelas, tambahkan border <code>1 px</code> sangat lembut (<code>rgba(15,23,42,0.06)</code>). Latihan: tulis dua token bayangan berlapis untuk tingkat elevasi kartu (<code>z1</code>) dan modal (<code>z4</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek <em>neumorphism</em> ekstrem karena masalah kontras aksesibilitasnya yang rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam pendefinisian token elevasi di Bab 17.B (Tidwell et al., 2020; Lidwell et al., 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur <code>offset-x</code> acak pada komponen berbeda seolah setiap kartu di satu halaman disinari lampu dari arah berlainan.</p>
  </details>

  <details>
  <summary><h3>C. Garis Batas (Border), Hairline Divider, dan Radius Sudut Konsentris</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar lengkungan sudut wadah luar dan objek di dalamnya selalu paralel dan tidak terlihat terjepit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung radius sudut elemen dalam secara tepat berdasarkan radius wadah luar dan jarak paddingnya.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan memakai border <code>1 px</code> vs bayangan vs ruang kosong; hubungan antara kepribadian merek dengan radius sudut (tajam <code>0–2 px</code> = teknis/formal, lembut <code>6–12 px</code> = modern seimbang, pil <code>9999 px</code> = ramah); rumus konsentrisitas sudut bersarang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>R_dalam = max(0, R_luar − P)</code>, di mana <code>R_luar</code> = <em>border-radius</em> wadah luar dan <code>P</code> = padding di antara batas wadah luar dan elemen dalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) tetapkan skala radius global (misal <code>sm: 4 px, md: 8 px, lg: 12 px, xl: 16 px</code>); (2) saat meletakkan gambar atau tombol di dalam kartu ber-padding <code>P</code>, kurangi radius luar dengan <code>P</code> agar celah lengkung tetap seragam di keempat sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kartu memiliki <code>R_luar = 16 px</code> dan <code>padding = 8 px</code>, maka foto di dalam kartu harus memakai <code>R_dalam = 16 − 8 = 8 px</code>. Jika foto dipaksa memakai <code>16 px</code> yang sama, celah di sudut diagonal akan terlihat menggembung canggung. Latihan: hitung <code>R_dalam</code> untuk wadah luar <code>24 px</code> dengan padding <code>12 px</code>, dan untuk wadah <code>20 px</code> dengan padding <code>16 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kurva <em>squircle</em> kontinu matematis (<em>superellipse</em>) iOS tingkat rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kerapian kartu produk web (Bab 15) dan mobile (Bab 16) (Tidwell et al., 2020; Lidwell et al., 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan <code>border-radius: 16 px</code> seragam pada kartu, gambar di dalamnya, tombol kecil, dan lencana tag sekaligus.</p>
  </details>

  <details>
  <summary><h3>D. Desain Status Interaktif: Default, Hover, Focus, Active, dan Disabled</h3></summary>
  <p><strong>Catatan:</strong> Merancang umpan balik visual yang terduga untuk setiap kondisi interaksi sebuah kontrol antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan kelima status visual komponen tombol dan input tanpa merusak tata letak (tidak terjadi pergeseran ukuran).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan visual <em>default</em>, <em>hover</em> (pointer di atas elemen), <em>focus-visible</em> (keyboard), <em>active/pressed</em> (saat diklik), dan <em>disabled</em> (nonaktif); menjaga dimensi kotak tetap konstan saat status berubah (misal saat border menebal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>State matrix</code> = tabel spesifikasi perubahan token warna latar, border, teks, dan bayangan untuk setiap status kontrol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur definisi: (1) gelapkan/terangkan latar 1 langkah skala pada <em>hover</em> dan 2 langkah pada <em>active</em>; (2) pakai <code>outline</code> (bukan menambah lebar <code>border</code>) untuk <em>focus-visible</em> agar teks tidak bergeser 1–2 px; (3) pastikan status <em>disabled</em> jelas terlihat nonaktif sekaligus kursor berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol primer <code>#2563EB</code> (<em>default</em>) berubah menjadi <code>#1D4ED8</code> (<em>hover</em>), <code>#1E40AF</code> (<em>active</em>), dan tetap dilengkapi cincin fokus biru muda <code>2 px</code> dengan offset <code>2 px</code> saat dipilih dengan tombol Tab. Latihan: susun tabel <em>state matrix</em> lengkap untuk satu komponen kolom teks (<code>input</code>) dalam 5 kondisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penanganan logika validasi formulir asinkron di sisi server.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat indikator fokus dari Bab 12.C dan spesifikasi komponen Bab 17.C (Tidwell et al., 2020; Lidwell et al., 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menebalkan garis border dari <code>1 px</code> ke <code>2 px</code> saat status fokus aktif sehingga seluruh field di bawahnya bergetar turun <code>2 px</code>.</p>
  </details>

  <details>
  <summary><h3>E. Efek Permukaan Modern: Transparansi Kaca (Glassmorphism) secara Terukur</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas aman pemakaian efek kabur latar agar keindahan visual tidak mengorbankan keterbacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan efek tembus pandang berkabur (<em>backdrop blur</em>) layak digunakan dan bagaimana menjaga kontras teks di atasnya.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>frosted glass</em> (latar semitransparan + <code>backdrop-filter: blur</code> + garis tepi terang tipis 1 px); risiko keterbacaan anjlok ketika elemen melayang di atas foto atau teks ramai; beban GPU pada ponsel berspesifikasi rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>backdrop-filter: blur(12px)</code> = efek kabur latar di belakang elemen; <em>fallback solid</em> = warna latar solid untuk browser/mode hemat daya yang tidak mendukung blur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pakai aman: (1) gunakan hanya pada lapisan mengambang kecil seperti bilah navigasi sticky atau tab bar; (2) jaga opasitas latar putih/gelap minimal <code>70–85%</code> agar teks di atasnya tetap lolos kontras AA; (3) selalu sediakan fallback warna solid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Header sticky dengan latar <code>rgba(255,255,255,0.82)</code>, <code>blur(12px)</code>, dan garis bawah tipis <code>rgba(15,23,42,0.08)</code> memberi kesan kedalaman halus saat halaman digulir tanpa mengganggu keterbacaan menu navigasi. Latihan: tentukan tiga kondisi di mana efek transparan kaca sebaiknya dihindari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pemrograman shader GPU atau optimasi grafis 60 fps tingkat kernel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok fondasi visual Bab 1–14 sebelum masuk ke penerapan platform di Bab 15–18 (Tidwell et al., 2020; Lidwell et al., 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai latar transparan <code>20%</code> di atas foto berwarna-warni sehingga teks navigasi nyaris tidak terlihat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Desain Visual untuk Antarmuka Web dan Aplikasi Enterprise</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh prinsip grid, tipografi, warna, dan elevasi pada komponen web berproduktivitas tinggi seperti navigasi kompleks, formulir, tabel data, dan dashboard.</p>

  <details>
  <summary><h3>A. Arsitektur Visual Header, Sidebar, dan Area Kerja Utama</h3></summary>
  <p><strong>Catatan:</strong> Menata struktur bingkai aplikasi web agar area konten utama tetap luas, fokus, dan mudah dipindai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan proporsi lebar sidebar, tinggi bilah atas, serta pemisahan visual yang bersih pada aplikasi web SaaS.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan navigasi atas (<em>horizontal top bar</em>) vs bilah samping kiri (<em>collapsible sidebar</em>); lebar standar sidebar (<code>240–260 px</code> penuh, <code>64–72 px</code> diciutkan menjadi ikon); tinggi header ergonomis (<code>56–64 px</code>) (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>App shell</em> = kerangka statis aplikasi (header, sidebar, area kerja utama) yang tetap hadir saat pengguna berpindah halaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tata letak: (1) batasi maksimal 6–8 item primer di bilah atas atau kelompokkan item sidebar dengan judul kategori mikro (<em>all-caps</em> <code>11 px</code>); (2) gunakan satu latar sedikit kontras (misal <code>#F8FAFC</code>) dan garis <code>1 px</code> tipis untuk memisahkan sidebar dari kanvas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada viewport desktop <code>1280×720 px</code> dengan sidebar <code>240 px</code> dan header <code>60 px</code>, area kerja utama memiliki ruang bersih <code>1040×660 px</code>. Menambahkan <em>padding</em> <code>24 px</code> di sekeliling menyisakan lebar konten <code>992 px</code>. Latihan: rancang proporsi <em>app shell</em> untuk platform manajemen inventaris gudang pada layar <code>1440×900 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain interaksi drag-and-drop menu atau perutean SPA.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sistem grid Bab 6 dan skala spasi Bab 4.B pada aplikasi web nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat sidebar sangat lebar (<code>360 px</code>) di laptop <code>1280 px</code> sehingga area kerja utama menjadi sempit terjepit.</p>
  </details>

  <details>
  <summary><h3>B. Desain Visual Formulir, Input, dan Pesan Validasi</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan kejelasan label, keselarasan kolom, serta pengelompokan field untuk menekan kesalahan pengisian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tata letak formulir satu kolom yang rapi lengkap dengan ukuran input konsisten dan penempatan pesan galat yang mudah terbaca.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan tata letak satu kolom dibanding dua kolom sejajar; posisi label di atas field (tercepat dipindai); tinggi input seragam (<code>40–44 px</code>); perbedaan visual pesan bantuan, peringatan, dan galat tepat di bawah field (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Field stack</code> = susunan vertikal label → kontrol input → teks bantuan/error; <em>required marker</em> = penanda tegas field wajib (tanda bintang merah + teks legenda atau tandai field opsional saja).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain formulir: (1) kunci lebar field sesuai perkiraan panjang data (misal kode pos tidak selebar alamat penuh); (2) patuhi rasio jarak Gestalt <code>d_out / d_in ≥ 2,5</code>; (3) batasi teks lebar baris formulir sekitar <code>400–560 px</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Formulir profil dengan tinggi input <code>44 px</code>, radius <code>8 px</code>, border abu-abu tegas (kontras ≥ 3:1), jarak label ke input <code>6 px</code>, dan jarak antar-field <code>20 px</code> menghasilkan alur pengisian cepat tanpa kotak pembungkus berlebihan. Latihan: desain ulang formulir 6 field acak menjadi tata letak satu kolom dengan skala spasi <code>4 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema validasi regex sisi server atau sanitasi keamanan SQL injection.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan hukum kedekatan Bab 2.B dan kontras non-teks Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teks <em>placeholder</em> sebagai satu-satunya label field sehingga pengguna lupa apa yang sedang diisi setelah mulai mengetik.</p>
  </details>

  <details>
  <summary><h3>C. Tipografi dan Tata Letak Tabel Data Berdensity Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan tabel ratusan baris tetap cepat dipindai secara horizontal maupun vertikal tanpa membuat mata lelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun spesifikasi perataan kolom, tinggi baris, pemisah visual, dan fitur angka <em>tabular</em> untuk tabel enterprise.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan perataan baku: teks rata kiri, angka moneter/kuantitas rata kanan, status badge rata kiri/tengah konsisten; penggunaan <code>font-variant-numeric: tabular-nums</code>; membuang garis vertikal; penanganan <em>sticky header</em> dan efek <em>hover</em> baris (Ware, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>tnum</code> = fitur OpenType angka berlebar identik; <em>zebra striping</em> = pewarnaan latar tipis selang-seling pada baris tabel sangat lebar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perapian tabel: (1) hapus semua garis kisi vertikal dan gunakan garis horizontal <code>1 px</code> tipis saja; (2) pakai huruf header sedikit lebih kecil (<code>12 px</code> semi-bold, warna netral gelap); (3) beri latar highlight sangat lembut saat kursor melewati baris agar pembacaan lintas kolom akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kolom nominal <code>Rp1.250.000</code> dan <code>Rp85.000</code> yang diratakan kanan dengan <code>tnum</code>, digit ribuan dan satuan lurus sejajar vertikal sehingga pengguna seketika tahu nilai pertama lebih besar satu orde magnitudo. Latihan: tentukan perataan, format angka, dan tinggi baris untuk tabel berisi 5 kolom (No. Invoice, Pelanggan, Tanggal, Status, Total Tagihan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas library paginasi data atau ekspor CSV sisi backend.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan fitur OpenType Bab 7.C dan mode kepadatan Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Meratakan tengah (<em>center align</em>) seluruh kolom angka dan nama pelanggan sehingga susunan digit berantakan.</p>
  </details>

  <details>
  <summary><h3>D. Kartu KPI, Ringkasan Dashboard, dan Hierarki Grafik</h3></summary>
  <p><strong>Catatan:</strong> Mengorganisasi metrik utama dan visualisasi pendamping sehingga cerita kinerja bisnis terbaca dalam lima detik pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun hierarki internal kartu KPI (label, angka utama, delta perubahan, pembanding) secara ringkas dan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Anatomi kartu KPI standar; membatasi jumlah metrik sejajar agar tidak melampaui 3–4 kartu per baris; konsistensi skala sumbu nol pada diagram batang; penggunaan warna netral untuk grafik latar dan aksen untuk seri fokus (Ware, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>KPI</code> = <em>Key Performance Indicator</em>; <em>delta badge</em> = indikator persentase/nilai perubahan lengkap dengan periode pembanding (misal '+12,4% vs bulan lalu') dan ikon arah <code>▲</code>/<code>▼</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tata letak: (1) letakkan label pendek di atas (<code>13–14 px</code>, netral sekunder); (2) tampilkan angka KPI paling besar (<code>28–36 px</code>, <code>tnum</code>, bobot 700); (3) sertakan delta + konteks periode di bawah; (4) pisahkan rincian grafik di baris Grid berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu baris 4 kartu KPI di kontainer <code>1200 px</code> dengan gap <code>24 px</code> memberi lebar tiap kartu <code>(1200 − 72) / 4 = 282 px</code>—cukup lapang untuk angka <code>Rp48,2 jt</code> tanpa terpotong di laptop standar. Latihan: rancang susunan konten dalam kartu KPI 'Tingkat Konversi Checkout' beserta warna delta yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pemodelan statistik deret waktu atau rumus BI lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hierarki Bab 3.F dan aturan warna buta warna Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur diagram lingkaran 3D penuh 9 warna neon dengan teks persentase bertumpuk di atas potongan tipis.</p>
  </details>

  <details>
  <summary><h3>E. Halaman Pendaratan (Landing Page) dan Ritme Visual Konversi</h3></summary>
  <p><strong>Catatan:</strong> Mengatur alur visual dari tajuk hero hingga bagian bukti sosial agar pesan utama jelas dan terpercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan seksi visual halaman pendaratan web dengan kontras ritme latar belakang dan hierarki CTA yang tegas.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur visual <em>above-the-fold</em>; pergantian ritme latar (putih → abu-abu sangat lembut → putih → blok aksen akhir) untuk memandu mata menuruni halaman; pembedaan jelas tombol primer dan sekunder; kejelasan batas visual tiap fitur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Above-the-fold</em> = bagian atas halaman yang langsung terlihat di layar pertama (misal tinggi <code>720–900 px</code> di desktop) tanpa menggulir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan: (1) pastikan dalam layar pertama tampak nilai utama (<code>H1</code>), penjelas singkat, 1 CTA primer jelas, dan 1 visual relevan; (2) jaga jeda antar-seksi konsisten (<code>80–112 px</code> desktop); (3) tutup halaman dengan pengulangan CTA utama berlatar kontras tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tinggi viewport laptop <code>720 px</code> dan tinggi header <code>64 px</code>, ruang hero bersih tersisa <code>656 px</code>; pastikan headline, deskripsi, dan tombol utama berada nyaman di atas posisi <code>y = 600 px</code> agar tidak terpotong lipatan bawah. Latihan: gambar skema blok 5 seksi halaman pendaratan beserta pergantian warna latar dan alokasi spasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas eksperimen A/B testing statistik atau penulisan kalimat persuasif pemasaran.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan pola Z-pattern (Bab 3.C), tipografi fluid (Bab 8.B), dan proporsi 60-30-10 (Bab 11.A) (Tidwell et al., 2020; Ware, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh banner cookie besar, pop-up newsletter, dan video otomatis sekaligus di area <em>above-the-fold</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Desain Visual untuk Aplikasi Mobile dan Ergonomi Sentuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengadaptasi desain visual khusus perangkat genggam dengan mempertimbangkan ukuran jempol, area aman layar modern, perbedaan bahasa visual iOS dan Android, serta visibilitas luar ruangan.</p>

  <details>
  <summary><h3>A. Target Sentuh Minimum dan Zona Jangkauan Jempol</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan kontrol aksi penting di area layar yang mudah dijangkau satu tangan tanpa salah tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ukuran minimum bidang sentuh serta jarak aman antar-tombol menurut pedoman platform.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang target sentuh minimum (<code>44×44 pt</code> Apple HIG, <code>48×48 dp</code> Material Design Android, serta <code>24×24 CSS px</code> minimum absolut WCAG 2.2 SC 2.5.8); peta zona jangkauan jempol satu tangan (nyaman di sepertiga bawah, sulit di sudut atas) (Tidwell et al., 2020; W3C, 2023/2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Touch target</em> = luas area responsif yang menerima ketukan jari (boleh lebih besar daripada ikon visual di dalamnya); <em>padding target</em> = ruang transparan di sekitar ikon <code>24 px</code> sehingga area klik menjadi <code>48×48 dp</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist ergonomi: (1) pastikan semua tombol utama dan ikon interaktif memiliki area ketuk ≥ <code>44–48 px</code>; (2) beri jarak antar-target minimal <code>8 px</code> agar tidak memicu salah tekan; (3) tempatkan CTA utama di paruh bawah layar (misal <em>sticky bottom bar</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ikon hati berukuran visual <code>20×20 dp</code> tetap harus dibungkus kotak interaktif <code>48×48 dp</code> (tambahan padding <code>14 dp</code> di keempat sisi). Pada layar tinggi <code>844 px</code>, tombol Lanjutkan Bayar ditempelkan di dasar layar tepat di atas indikator gestur sistem agar terjangkau jempol kanan maupun kiri. Latihan: audit empat tombol pada satu tangkapan layar aplikasi mobile terhadap ukuran target minimum <code>44–48 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman pengenal gestur multi-jari.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran fisik layar dari Bab 1.E dengan transformasi responsif mobile di Bab 6.C (Tidwell et al., 2020; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat tautan teks Hapus berukuran <code>12 px</code> tepat <code>4 px</code> di sebelah tombol Simpan sehingga pengguna sering salah ketuk.</p>
  </details>

  <details>
  <summary><h3>B. Pola Navigasi Mobile: Bottom Tab Bar, App Bar, dan Bottom Sheet</h3></summary>
  <p><strong>Catatan:</strong> Merancang struktur visual elemen navigasi mobile yang jelas, ringkas, dan tidak memakan ruang baca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah item, proporsi tinggi, serta pembeda status aktif pada navigasi bawah dan lembar bawah (<em>bottom sheet</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Batas ideal 3–5 tab pada <em>bottom navigation bar</em>; kombinasi ikon terisi (<em>filled</em>) + label tegas + indikator aktif; keuntungan <em>bottom sheet</em> dibanding modal tengah layar di ponsel; penanganan <em>safe area</em> bawah (<code>34 px</code> iOS home indicator).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Bottom sheet</em> = panel yang muncul meluncur dari tepi bawah layar lengkap dengan garis pegangan (<em>grabber handle</em>) berukuran ~<code>36×4 px</code> di tengah atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan spesifikasi: (1) tinggi area inti <em>bottom bar</em> <code>56–64 px</code> ditambah padding <em>safe area</em> bawah perangkat; (2) jangan tampilkan lebih dari 5 tab sejajar agar label Bahasa Indonesia (yang cenderung lebih panjang) tidak terpotong; (3) tampilkan latar <em>scrim</em> di belakang <em>bottom sheet</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tab bar memiliki 5 item di layar <code>360 px</code>, setiap kolom hanya mendapat lebar <code>360 / 5 = 72 px</code>—batas ketat bagi label Bahasa Indonesia seperti 'Notifikasi' (yang lebih baik diringkas menjadi 'Pesan' atau 'Info'). Latihan: rancang proporsi 4 tab navigasi mobile untuk aplikasi transportasi daring beserta lebar per tab di layar <code>390 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur tumpukan rute (<em>navigation stack</em>) di Flutter atau SwiftUI.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip ikon + label dari Bab 13.B dan lapisan elevasi dari Bab 14.A (Tidwell et al., 2020; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjejalkan 6 ikon tanpa label di bilah bawah layar <code>360 px</code> dan lupa memberi ruang aman untuk bilah gestur sistem.</p>
  </details>

  <details>
  <summary><h3>C. Adaptasi Konvensi Visual iOS dan Android</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan bahasa visual bawaan kedua ekosistem tanpa kehilangan identitas merek produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan elemen yang sebaiknya mengikuti konvensi native OS versus elemen yang boleh dikustomisasi sesuai identitas merek.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan garis besar antara pedoman gaya iOS (SF Pro, bilah atas rata tengah, navigasi geser kiri) dan Android (Roboto, bilah atas rata kiri, elevasi tonal, tombol kembali sistem); pilihan strategi konsistensi lintas platform vs native.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Native convention</em> = pola visual bawaan sistem operasi yang sudah melekat dalam memori otot penggunanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip adaptasi pragmatis: (1) pertahankan warna merek, tipografi karakter, dan gaya kartu produk seragam; (2) ikuti konvensi sistem untuk dialog izin, pemilih tanggal (<em>date picker</em>), notifikasi, dan bilah status (<em>status bar</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iOS, tombol Tutup umumnya berbentuk teks atau ikon di pojok kiri/kanan atas dengan judul tengah, sedangkan dialog konfirmasi Android menyusun tombol aksi sejajar di pojok kanan bawah. Menggunakan kontrol sistem bawaan untuk pemilih jam menghemat usaha belajar pengguna. Latihan: daftarkan 4 komponen yang sebaiknya dipertahankan seragam sebagai identitas merek dan 4 komponen yang lebih baik mengikuti konvensi sistem operasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan API native UIKit, SwiftUI, atau Jetpack Compose.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan desain token multi-platform di Bab 17.B (Tidwell et al., 2020; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Meniru bilah navigasi bawah gaya iOS ke dalam desain Android termasuk menempatkan indikator garis hitam palsu milik iPhone.</p>
  </details>

  <details>
  <summary><h3>D. Tipografi Layar Kecil, Dynamic Type, dan Ruang Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keterbacaan teks pada layar ponsel <code>360–390 px</code> termasuk saat pengguna memperbesar ukuran huruf sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas bawah ukuran font mobile dan memastikan kartu tetap fleksibel saat teks diperbesar hingga 130–200%.</p>
  <h4>Poin bahasan</h4>
  <p>Batas aman teks isi mobile (<code>15–16 px</code>) dan label sekunder/tab (<code>11–12 px</code>); risiko pemotongan teks (<em>truncation ellipsis</em>) pada kata Bahasa Indonesia yang panjang; dukungan penskalaan huruf sistem (<em>Dynamic Type</em> / <em>font scaling</em>) (Lupton, 2024).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Truncation</em> = pemotongan kalimat yang melampaui lebar kontainer dengan tanda elipsis (<code>…</code>); <em>text scaling</em> = pembesaran ukuran font dari pengaturan aksesibilitas perangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji fleksibilitas: (1) hindari mengunci tinggi kartu (<code>fixed height</code>) bila memuat teks dinamis; (2) izinkan label membungkus ke 2 baris daripada langsung terpotong; (3) uji layar pada lebar terkecil <code>360 px</code> dengan skala teks sistem <code>130%</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Judul produk e-commerce di kartu 2-kolom (lebar kartu <code>158 px</code> di layar <code>360 px</code>) diberi ruang maksimal 2 baris tinggi dinamis agar harga dan tombol Keranjang di bawahnya tetap terlihat sejajar tanpa saling menimpa saat ukuran teks membesar. Latihan: identifikasi tiga komponen yang paling rawan rusak saat pengguna mengaktifkan pembesaran teks sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian lengkap teknologi pembaca layar dibahas terpisah di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas skala tipografi fluid Bab 8.B ke batasan nyata ponsel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan ukuran font paragraf <code>12 px</code> di mobile agar seluruh ringkasan muat di satu kartu tanpa menggulir.</p>
  </details>

  <details>
  <summary><h3>E. Keterbacaan Luar Ruangan dan Layar Android Entry-Level</h3></summary>
  <p><strong>Catatan:</strong> Merancang kontras dan ketebalan garis yang tetap tahan uji di bawah sinar matahari serta layar LCD beresolusi sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pilihan warna teks abu-abu, garis pembatas tipis, dan bayangan halus khusus konteks layar terjangkau di Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan kontras efektif akibat pantulan sinar matahari; kelemahan layar LCD ber-gamut sempit dalam menampilkan warna sangat pucat (misal <code>#F5F5F5</code> vs <code>#FFFFFF</code> yang tampak menyatu); strategi memakai kontras lebih tegas untuk aplikasi ojek, kurir, dan pembayaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ambient glare</em> = pantulan cahaya lingkungan kuat yang menaikkan tingkat hitam layar sehingga memangkas rasio kontras efektif yang dilihat mata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi: (1) pada aplikasi lapangan/luar ruangan (pengemudi, pembayaran kasir), utamakan kontras teks primer ≥ <code>7:1</code> (mendekati AAA); (2) gunakan garis border <code>1 px</code> nyata dibanding bayangan sangat tipis yang lenyap di layar LCD murah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aplikasi pengemudi pesan-antar dengan teks alamat hitam pekat <code>#0F172A</code> di atas kartu putih dan border <code>#CBD5E1</code> jauh lebih mudah dibaca di bawah terik matahari siang dibanding desain abu-abu tipis bergaya minimalis ekstrem. Latihan: pilih satu aplikasi layanan publik/transportasi lalu jelaskan perbaikan visual apa yang membantu keterbacaan luar ruangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi perangkat keras kecerahan otomatis panel layar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok penerapan platform (Bab 15–16) sebelum memasuki <em>branding</em> dan sistem desain di Bab 17 (Tidwell et al., 2020; W3C, 2023/2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan kartu putih di atas latar <code>#FAFAFA</code> tanpa garis tepi yang di layar monitor OLED mahal tampak cantik namun menghilang total di ponsel terjangkau.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Identitas Branding Visual, Design Tokens, dan Atomic Design</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menerjemahkan identitas merek visual menjadi arsitektur desain berskala besar yang terstruktur melalui metodologi Atomic Design dan token desain terstandar.</p>

  <details>
  <summary><h3>A. Menerjemahkan Identitas Merek ke Bahasa Visual Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan elemen merek (logo, warna, tipografi, fotografi, nada sudut) ke dalam aturan antarmuka digital yang kohesif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun satu lembar panduan identitas visual ringkas (<em>brand-to-UI sheet</em>) yang menghubungkan karakter merek dengan parameter teknis UI.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan aset merek statis (logo, maskot, pola grafis) dari bahasa visual produk harian; menerjemahkan sifat merek menjadi keputusan konkret (sudut membulat vs tajam, skala kontras tipografi, ketebalan ikon, palet aksen).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Brand guidelines</em> = aturan pemakaian identitas merek secara umum; <em>UI expression</em> = bagaimana elemen merek hadir secukupnya di dalam produk tanpa mengganggu fungsi tugas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur translasi: (1) tetapkan 3 pilar karakter merek; (2) petakan tiap pilar ke 3 keputusan visual (warna, font, radius/elevasi); (3) pastikan logo merek memiliki ruang aman (<em>clear space</em>) minimum sebesar setengah tinggi ikon logo.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Merek 'Cepat, Ringkas, Terpercaya' diterjemahkan ke <em>neo-grotesque sans-serif</em> tegas, radius sudut <code>8 px</code>, proporsi 60-30-10 dominan netral bersih, dan satu warna biru aksi berkejelasan tinggi—bukan pola dekoratif penuh layar. Latihan: susun tabel translasi 3 karakter merek ke keputusan warna, tipografi, dan sudut komponen untuk satu startup fiktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain kemasan cetak, papan reklame fisik, atau hak kekayaan intelektual merek dagang.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum benang merah pilihan gaya dari Bab 7 (tipografi), Bab 11 (warna), dan Bab 14 (elevasi) (Frost, 2016; Lidwell et al., 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan logo besar dan warna mencolok merek di setiap sudut layar kerja hingga mengganggu fokus pengguna.</p>
  </details>

  <details>
  <summary><h3>B. Arsitektur Design Tokens Tiga Tingkat: Primitive, Semantic, Component</h3></summary>
  <p><strong>Catatan:</strong> Menghapus nilai warna dan angka ukuran statis dengan menamainya berdasarkan fungsi, bukan wujudnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun struktur penamaan <em>design tokens</em> tiga lapis yang memudahkan pembaruan merek dan mode gelap.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa nama berbasis tampilan (<code>blue-600</code>) rapuh saat warna merek berubah; lapisan <em>primitive</em> (nilai mentah), <em>semantic</em> (peran konteks seperti <code>color.bg.canvas</code>, <code>color.text.primary</code>), dan <em>component</em> (<code>button.primary.bg</code>) (Frost, 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Primitive token</code> = nilai dasar tanpa konteks (misal <code>slate.900 = #0F172A</code>); <code>Semantic token</code> = penugasan makna yang menunjuk primitive (misal <code>text.primary → slate.900</code>); <code>Component token</code> = pengikatan khusus pada satu komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) daftarkan seluruh warna, ukuran spasi, radius, dan bayangan di lapisan <em>primitive</em>; (2) buat lapisan <em>semantic</em> untuk memetakan mode terang dan mode gelap secara terpisah; (3) arahkan komponen antarmuka hanya ke token <em>semantic</em> atau <em>component</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika merek berubah dari biru ke hijau tua, tim hanya perlu mengubah satu rujukan <code>action.primary → green.600</code> tanpa menyunting ratusan layar tombol satu per satu. Latihan: buat peta token tiga lapis untuk tiga elemen: latar kartu, teks error, dan padding tombol utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks alat konversi otomatis seperti Style Dictionary CI pipeline.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh keputusan angka dari Bab 4 (spasi), Bab 8 (tipografi), dan Bab 12 (warna terang/gelap).</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai token warna sebagai <code>color-dark-blue-button-2</code> sehingga kehilangan makna ketika tema diganti.</p>
  </details>

  <details>
  <summary><h3>C. Metodologi Atomic Design: Atom, Molekul, Organisme, Template, Halaman</h3></summary>
  <p><strong>Catatan:</strong> Membangun antarmuka secara bertingkat dari bagian terkecil hingga layar utuh agar mudah digunakan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah satu halaman produk menjadi hierarki <em>atoms, molecules, organisms, templates</em>, dan <em>pages</em> sesuai konsep Brad Frost.</p>
  <h4>Poin bahasan</h4>
  <p>Lima tingkat <em>Atomic Design</em> Frost (2016): atom (label, input, tombol, ikon), molekul (grup pencarian = label + input + tombol), organisme (header penuh atau grid kartu produk), template (kerangka tata letak), dan halaman (konten nyata terpasang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Component composition</em> = teknik merakit komponen kompleks dari komponen sederhana tanpa membuat duplikasi gaya lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dekomposisi: (1) bongkar satu layar aplikasi menjadi unit terkecil (atom); (2) gabungkan pasangan unit yang saling bergantung fungsi (molekul); (3) susun blok besar mandiri (organisme); (4) tempatkan organisme di dalam rangka grid (template).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada layar katalog toko daring: tombol Beli dan lencana Diskon adalah <em>atom</em>; bar pencarian adalah <em>molekul</em>; kartu produk utuh atau header navigasi adalah <em>organisme</em>; susunan grid 4 kolom tanpa foto asli adalah <em>template</em>; layar promo akhir tahun berisi data asli adalah <em>halaman</em>. Latihan: pecah satu layar login lengkap ke dalam lima tingkatan Atomic Design.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pola arsitektur state management frontend (seperti Redux/Context).</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja beriringan dengan komponen responsif (<em>container queries</em>) pada Bab 6.D (Frost, 2016; Lidwell et al., 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun satu komponen raksasa 'SuperCard' berisi 25 opsi tombol sembunyi-muncul daripada memecahnya ke bagian modular.</p>
  </details>

  <details>
  <summary><h3>D. Dokumentasi Komponen Visual dan Aturan Penggunaan (Do's & Don'ts)</h3></summary>
  <p><strong>Catatan:</strong> Menulis panduan pemakaian singkat agar anggota tim lain tidak menyalahgunakan komponen yang sudah dibangun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dokumentasi satu komponen inti lengkap dengan varian, status, dan contoh pemakaian benar versus salah.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur minimum dokumentasi komponen (nama &amp; tujuan, anatomi bagian, daftar varian &amp; ukuran, <em>state matrix</em>, panduan Do/Don't); membedakan kapan membuat varian baru vs komponen baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Variant matrix</em> = kombinasi properti terstruktur suatu komponen (misal <code>type: primary/secondary/ghost</code> × <code>size: sm/md/lg</code> × <code>state: default/hover/disabled</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penulisan: (1) batasi penjelasan tiap aturan satu kalimat ringkas; (2) tampilkan satu contoh visual 'Benar' dan satu contoh 'Hindari' secara berdampingan (misal jangan menaruh 3 tombol primer berdampingan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dokumentasi komponen Tombol mencatat: gunakan maksimal 1 tombol <em>Primary</em> per bagian layar; label maksimal 2–3 kata kerja aktif ('Simpan Perubahan', bukan 'Klik di Sini untuk Menyimpan'). Latihan: susun daftar 4 pasang aturan 'Lakukan / Hindari' untuk komponen kartu notifikasi (<em>alert banner</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penulisan Storybook kode otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan utama proses serah terima ke insinyur pada Bab 18.D (Frost, 2016; Lidwell et al., 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat pustaka Figma berisi ratusan komponen cantik namun tanpa satu baris panduan kapan masing-masing harus dipakai.</p>
  </details>

  <details>
  <summary><h3>E. Tata Kelola Evolusi Sistem Desain dan Pencegahan Drift Visual</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar konsistensi visual tidak perlahan runtuh seiring bertambahnya fitur dan anggota tim baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan siklus pembaruan ringan untuk mengevaluasi usulan perubahan token atau komponen tanpa menghambat laju produk.</p>
  <h4>Poin bahasan</h4>
  <p>Fenomena <em>visual drift</em> (munculnya 7 variasi abu-abu dan 4 gaya tombol setelah setahun); peninjauan perubahan komponen (<em>detach component check</em>); penggunaan penomoran versi semantik (<em>major.minor.patch</em>) untuk sistem desain.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Visual drift</em> = pergeseran tampilan produk secara bertahap akibat penyimpangan kecil lokal yang tidak disinkronkan ke pustaka utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ritual pemeliharaan: (1) lakukan audit inventaris komponen (<em>interface inventory</em>) setiap kuartal; (2) gabungkan komponen kembar yang beda tipis; (3) dokumentasikan alasan perubahan ketika memperbarui token global.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila tim menemukan 3 jenis radius sudut modal berbeda (<code>8, 12, 16 px</code>) akibat fitur yang dikerjakan tim berbeda, tetapkan satu keputusan baku (<code>12 px</code>) lalu perbarui token global agar seluruh halaman otomatis seragam. Latihan: susun daftar periksa 5 poin saat seorang desainer mengusulkan penambahan warna baru ke palet sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata kelola organisasi HR atau struktur gaji tim platform.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke proses evaluasi akhir dan kritik desain di Bab 18 (Frost, 2016; Lidwell et al., 2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin-tempel dan melepas tautan (<em>detach</em>) komponen pustaka utama pada setiap proyek baru demi perbaikan cepat satu kali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Audit Kualitas Visual, Design Critique, dan Handoff ke Rekayasa</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum cara memeriksa mutu visual secara objektif, menjalankan ulasan desain yang konstruktif, serta menyerahkan spesifikasi teknis secara presisi kepada tim pengembang.</p>

  <details>
  <summary><h3>A. Daftar Periksa Audit Visual Menyeluruh (Layout, Tipe, Warna, Media)</h3></summary>
  <p><strong>Catatan:</strong> Menguji satu layar lengkap secara sistematis menggunakan tolok ukur terukur dari Bab 1 hingga Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan audit mandiri pra-rilis untuk mendeteksi cacat spasi, kontras, tipografi, dan media sebelum diserahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi seluruh kriteria inti: konsistensi sumbu &amp; grid (Bab 5–6), skala spasi <code>4/8 px</code> (Bab 4), hierarki &amp; <em>squint test</em> (Bab 3), panjang baris &amp; rasio font (Bab 8), kontras WCAG 2.2 AA (Bab 12), dan rasio aspek serta radius konsentris (Bab 13–14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Visual QA checklist</em> = daftar periksa biner (lulus/revisi) untuk memeriksa kepatuhan teknis sebuah rancangan sebelum masuk pengembangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan audit cepat 15 menit: (1) jalankan <em>squint test</em> untuk menguji titik fokus utama; (2) periksa semua jarak berada pada skala <code>4/8 px</code>; (3) uji rasio kontras teks dan border input; (4) verifikasi tampilan pada ukuran <code>360 px</code> dan <code>1440 px</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu temuan audit yang terukur berbunyi: 'Label harga sekunder <code>#94A3B8</code> di atas putih hanya memiliki rasio kontras 2,56:1 (gagal AA 4,5:1); ubah ke token <code>text.muted</code> (<code>#475569</code>, rasio 7,58:1).' Latihan: lakukan audit 6 poin terhadap satu tangkapan layar aplikasi lokal dan tulis minimal 3 rekomendasi terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit aksesibilitas menyeluruh menggunakan pembaca layar (cakupan Buku 14) atau pengujian kegunaan pengguna (cakupan Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh hasil pembelajaran dari Bab 1 sampai Bab 17 ke dalam satu prosedur pemeriksaan akhir (Tidwell et al., 2020; Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi komentar audit kabur seperti 'kurang pop' atau 'terlihat agak sumpek' tanpa menunjuk metrik spasi atau kontrasnya.</p>
  </details>

  <details>
  <summary><h3>B. Menjalankan Design Critique yang Objektif dan Produktif</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan diskusi ulasan tim pada tujuan pengguna dan prinsip visual, bukan selera pribadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfasilitasi atau memberi umpan balik dalam sesi <em>design critique</em> dengan struktur konteks, tujuan, dan bukti prinsip.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kritik konstruktif vs opini subjektif ('saya tidak suka biru'); cara penyaji membuka sesi (sebutkan masalah, batasan, dan umpan balik yang diminta); aturan mengaitkan komentar ke prinsip desain (Gestalt, hierarki, kontras).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Critique framing</em> = penyusunan konteks singkat sebelum meminta masukan agar tim tidak memberi saran di luar ruang lingkup masalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur sesi 20 menit: (1) 3 menit konteks &amp; sasaran; (2) 2 menit diam mengamati rancangan; (3) 10 menit umpan balik berbasis prinsip (pola 'Saya melihat..., dampaknya terhadap..., saran opsional...'); (4) 5 menit rangkuman keputusan aksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih berkata 'judulnya terlalu kecil', umpan balik konstruktif berbunyi: 'Pada ukuran mobile <code>360 px</code>, judul <code>16 px</code> hampir identik dengan paragraf isi <code>15 px</code> sehingga hierarki <code>L1–L2</code> kabur; menaikkan judul ke <code>20 px</code> bold akan memperjelas pemindaian.' Latihan: ubah tiga kalimat opini subjektif menjadi umpan balik berbasis prinsip visual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas dinamika psikologi manajemen konflik sumber daya manusia.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kemampuan evaluasi teknis pada Subbab 18.A (Tidwell et al., 2020; Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung mengkritik pilihan warna sebelum memahami siapa audiens dan apa batasan layar proyeknya.</p>
  </details>

  <details>
  <summary><h3>C. Uji Kasus Ekstrem (Edge Cases) pada Antarmuka Visual</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa ketahanan desain saat menghadapi data nyata yang jauh dari sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi tata letak terhadap string nama panjang, angka nominal raksasa, layar kosong, gambar gagal muat, dan status pemuatan.</p>
  <h4>Poin bahasan</h4>
  <p>Lima kasus tepi wajib: teks sangat panjang (<em>overflow/wrapping</em>), data nol/kosong (<em>empty state</em>), kondisi memuat (<em>skeleton screen</em>), kegagalan jaringan (<em>error state</em>), dan gambar hilang/rusak (<em>broken image fallback</em>) (Tidwell et al., 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Skeleton screen</em> = kerangka placeholder abu-abu berdenyut lembut yang meniru bentuk konten asli saat data sedang dimuat; <em>stress testing</em> = pengujian rancangan dengan teks/angka paling ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji stres: (1) ganti nama dummy 'Budi' dengan nama panjang 40+ karakter; (2) ganti harga 'Rp10.000' menjadi 'Rp1.250.000.000'; (3) rancang 1 frame khusus untuk kondisi kosong dan kondisi memuat agar tata letak tidak mendadak loncat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di kartu pesanan mobile, bila nomor invoice 24 karakter tidak diberi batas <code>break-word</code> atau ruang memadai, teksnya akan mendorong tombol Lacak keluar dari tepi kanan layar. Latihan: pilih satu desain kartu profil dan tulis 4 skenario uji kasus ekstrem untuk diperiksa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup unit testing fungsional otomatis backend.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep <em>empty state</em> (Bab 13.E) dan stabilitas tata letak (Bab 9.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memamerkan desain memakai foto model studio sempurna dan nama pendek 5 huruf.</p>
  </details>

  <details>
  <summary><h3>D. Spesifikasi Handoff yang Jelas untuk Tim Pengembang</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani berkas desain dan kode produksi agar hasil implementasi tidak melenceng jauh dari rancangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun paket <em>handoff</em> lengkap meliputi token, spesifikasi responsif, status interaktif, aset teroptimasi, dan catatan perilaku tepi.</p>
  <h4>Poin bahasan</h4>
  <p>Isi wajib berkas <em>handoff</em>: tautan frame bersih tanpa versi duplikat, tabel pemetaan token semantik, contoh tampilan di breakpoint utama (<code>360, 768, 1440 px</code>), paket status (default/hover/focus/active/disabled), serta aset SVG/WebP bernama rapi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Redline</em> / <em>Dev Mode</em> = anotasi jarak, tipografi, dan nilai token yang dapat dibaca langsung oleh insinyur frontend; <em>single source of truth</em> = satu sumber berkas final yang disepakati bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur serah terima: (1) bersihkan layer dan arsipkan eksplorasi lama ke halaman terpisah; (2) pastikan semua gaya memakai token resmi; (3) cantumkan catatan perilaku saat layar mengecil/membesar dan teks memanjang; (4) lakukan diskusi singkat 15 menit (<em>kickoff walkthrough</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penamaan aset bersih <code>icon-arrow-right-24.svg</code> dan <code>hero-dashboard-desktop.webp</code> jauh lebih aman daripada <code>Group 42 Copy Final (2).png</code>. Latihan: susun daftar periksa 6 item yang harus ada sebelum menandai sebuah halaman 'Siap Dikembangkan'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengoperasian tool CI/CD atau alur Git branching pengembang.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan token Bab 17.B dan aturan status Bab 14.D diterjemahkan akurat ke layar produksi (Tidwell et al., 2020; Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim tautan berkas desain penuh 15 halaman draft bercampur aduk tanpa memberi tahu frame mana yang sudah final.</p>
  </details>

  <details>
  <summary><h3>E. Visual QA Pasca-Implementasi dan Penyempurnaan Iteratif</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa hasil produk jadi di peramban serta perangkat fisik nyata untuk menutup kesenjangan piksel terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan <em>visual QA</em> (perbandingan berdampingan desain vs produksi) dan memprioritaskan perbaikan visual berdasarkan dampak keterbacaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pentingnya menguji langsung di browser dan ponsel asli (bukan sekadar preview Figma); daftar cacat implementasi tersering (font belum terload/fallback, margin ganda, rasio gambar terpotong, kontras warna berbeda); pengelompokan temuan P0 (kritis) hingga P2 (polesan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>P0</code> = cacat yang menghalangi fungsi/keterbacaan (teks terpotong, kontras gagal, tombol tidak bisa diklik); <code>P1</code> = ketidakrapian jelas pada hierarki atau perataan; <code>P2</code> = perbedaan mikro 1–2 px yang tidak mengganggu tugas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur peninjauan: (1) buka hasil build di layar desktop dan satu ponsel kelas menengah; (2) tangkap layar lalu bandingkan berdampingan dengan spesifikasi; (3) laporkan tiap temuan lengkap dengan screenshot, lokasi pasti, nilai saat ini, dan nilai perbaikan yang diharapkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laporan Visual QA yang baik menulis: '[P0] Halaman Checkout 360 px — tombol Bayar tertutup sebagian oleh bilah gestur bawah karena belum menerapkan <code>safe-area-inset-bottom</code>.' Pengembang bisa langsung memperbaikinya tanpa bolak-balik bertanya. Latihan: kategorikan 4 temuan fiktif (font fallback, teks tumpang tindih, ikon miring 1 px, dan rasio kontras 2,8:1) ke prioritas P0, P1, atau P2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian beban performa server atau uji penetrasi keamanan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 13 sebagai penghubung akhir ke produksi perangkat lunak dan referensi audit di Buku 14 (Tidwell et al., 2020; Frost, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda perbaikan visual sampai hari rilis akhir lalu membiarkan cacat P0 lolos ke pengguna nyata.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah ini dirujuk secara langsung pada bagian Brief bab-bab yang relevan dan diverifikasi terhadap edisi serta dokumen standar resmi.</p>
<ul>
  <li>Albers, J. (2013). <em>Interaction of Color: 50th Anniversary Edition</em>. New Haven &amp; London: Yale University Press. ISBN 978-0-300-17935-4. (Edisi asli 1963).</li>
  <li>Bringhurst, R. (2013). <em>The Elements of Typographic Style</em> (Version 4.0). Point Roberts &amp; Vancouver: Hartley &amp; Marks Publishers. ISBN 978-0-88179-212-6.</li>
  <li>Frost, B. (2016). <em>Atomic Design</em>. Pittsburgh: Brad Frost. ISBN 978-0-9982966-0-9.</li>
  <li>Lidwell, W., Holden, K., &amp; Butler, J. (2023). <em>Universal Principles of Design</em> (3rd ed., Updated and Expanded). Beverly, MA: Rockport Publishers. ISBN 978-0-7603-7517-4.</li>
  <li>Lupton, E. (2024). <em>Thinking with Type: A Critical Guide for Designers, Writers, Editors, and Students</em> (3rd ed., Revised and Expanded). New York: Princeton Architectural Press. ISBN 978-1-7972-2682-8.</li>
  <li>Müller-Brockmann, J. (1981/1996). <em>Grid Systems in Graphic Design / Raster Systeme für die Visuelle Gestaltung</em>. Teufen: Niggli Verlag. ISBN 978-3-7212-0145-1.</li>
  <li>Tidwell, J., Brewer, C., &amp; Valencia, A. (2020). <em>Designing Interfaces: Patterns for Effective Interaction Design</em> (3rd ed.). Sebastopol, CA: O'Reilly Media. ISBN 978-1-4920-5196-1.</li>
  <li>W3C (2023/2024). <em>Web Content Accessibility Guidelines (WCAG) 2.2</em>. W3C Recommendation. https://www.w3.org/TR/WCAG22/</li>
  <li>W3C (2026). <em>CSS Color Module Level 4</em>. W3C Candidate Recommendation Draft. https://www.w3.org/TR/css-color-4/</li>
  <li>Wagemans, J., Elder, J. H., Kubovy, M., Palmer, S. E., Peterson, M. A., Singh, M., &amp; von der Heydt, R. (2012a). A century of Gestalt psychology in visual perception: I. Perceptual grouping and figure–ground organization. <em>Psychological Bulletin</em>, 138(6), 1172–1217. https://doi.org/10.1037/a0029333</li>
  <li>Wagemans, J., Feldman, J., Gepshtein, S., Kimchi, R., Pomerantz, J. R., van der Helm, P. A., &amp; van Leeuwen, C. (2012b). A century of Gestalt psychology in visual perception: II. Conceptual and theoretical foundations. <em>Psychological Bulletin</em>, 138(6), 1218–1252. https://doi.org/10.1037/a0029334</li>
  <li>Ware, C. (2020). <em>Information Visualization: Perception for Design</em> (4th ed.). Cambridge, MA: Morgan Kaufmann. ISBN 978-0-12-812875-6.</li>
  <li>Williams, R. (2014). <em>The Non-Designer's Design Book</em> (4th ed.). San Francisco: Peachpit Press.</li>
</ul>
</details>

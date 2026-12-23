<h1>Blueprint Produksi Buku 21: Game Mobile: Monetisasi dan Store</h1>

<p><strong>Bidang:</strong> 08. Ilmu Komputer — 03. Grafika, Antarmuka, dan Multimedia — Pengembangan Game</p>
<p><strong>Nomor / Identitas Berkas:</strong> Buku 21 (Tab 08, Baris 82 / No. 75)</p>
<p><strong>Judul Kerja:</strong> Game Mobile: Monetisasi dan Store — Strategi Ekonomi Virtual, Pembelian Dalam Aplikasi, Iklan, Kepatuhan Toko, dan Pertumbuhan Berkelanjutan</p>
<p><strong>Target Pembaca:</strong> Pengembang game mobile independen, manajer produk gim, desainer ekonomi, insinyur integrasi pembayaran Android/iOS, serta mahasiswa ilmu komputer yang mempelajari ekosistem bisnis aplikasi mobile.</p>
<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan kerangka terukur untuk merancang model monetisasi yang etis, mengintegrasikan Google Play Billing Library 8 dan Apple StoreKit 2 secara aman, memenuhi kepatuhan privasi lintas toko, mengoptimalkan iklan dan ASO, serta mengelola pertumbuhan jangka panjang berbasis data.</p>
<p><strong>Batas Cakupan Buku:</strong> Buku ini berfokus pada monetisasi, ekonomi virtual, integrasi billing Android/iOS, struktur biaya toko, privasi, pencegahan penipuan transaksi, analitik LTV/ROAS, LiveOps, pengujian A/B, dan ASO pada Google Play serta Apple App Store. Buku ini tidak mengulas penulisan kode mesin gim Unity (Buku 19) maupun Unreal Engine (Buku 20), teori dasar desain mekanika gim (Buku 18), serta bukan merupakan nasihat hukum atau pajak resmi.</p>
<p><strong>Catatan:</strong> Seluruh cetak biru disusun dalam Bahasa Indonesia baku dengan mempertahankan istilah teknis resmi platform Google Play dan Apple App Store. Setiap bab dan subbab dilengkapi batas cakupan eksplisit, rujukan sumber primer terverifikasi, serta contoh numerik terhitung.</p>

<h2>Daftar Bab Buku 21</h2>
<ol>
<li>Bab 1: Ekosistem Pasar dan Model Bisnis Game Mobile (6 subbab)</li>
<li>Bab 2: Psikologi Pemain, Segmentasi, dan Etika Monetisasi (5 subbab)</li>
<li>Bab 3: Arsitektur Ekonomi Virtual dan Mata Uang Dalam Gim (5 subbab)</li>
<li>Bab 4: Desain Pembelian Dalam Aplikasi (In-App Purchase) (5 subbab)</li>
<li>Bab 5: Model Langganan, Battle Pass, dan Penawaran Berulang (5 subbab)</li>
<li>Bab 6: Monetisasi Iklan: Format, Penempatan, dan Pengalaman Pemain (5 subbab)</li>
<li>Bab 7: Mediasi Iklan, Waterfall, In-App Bidding, dan Optimasi eCPM (5 subbab)</li>
<li>Bab 8: Google Play Billing Library 8 dan Integrasi Pembayaran Android (5 subbab)</li>
<li>Bab 9: Apple StoreKit 2, App Store Connect, dan Validasi Server iOS (5 subbab)</li>
<li>Bab 10: Struktur Biaya Store, Pajak, dan Harga Regional Global (5 subbab)</li>
<li>Bab 11: Kepatuhan Privasi, ATT, GDPR, dan Kebijakan Keluarga (5 subbab)</li>
<li>Bab 12: Pencegahan Penipuan Pembayaran, Refund, dan Keamanan Transaksi (5 subbab)</li>
<li>Bab 13: Analitik Retensi, Corong Konversi, dan Metrik Pendapatan (5 subbab)</li>
<li>Bab 14: Nilai Seumur Hidup (LTV), Akuisisi Pengguna, dan ROAS (5 subbab)</li>
<li>Bab 15: LiveOps, Kalender Acara, dan Pengelolaan Penawaran Dinamis (5 subbab)</li>
<li>Bab 16: Pengujian A/B, Eksperimen Harga, dan Evaluasi Statistik (5 subbab)</li>
<li>Bab 17: App Store Optimization (ASO) untuk Google Play dan App Store (5 subbab)</li>
<li>Bab 18: Peluncuran Lunak, Operasional Rilis Global, dan Audit Kinerja (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Ekosistem Pasar dan Model Bisnis Game Mobile</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan lanskap industri game mobile pada Google Play dan Apple App Store, mulai dari perbedaan model bisnis hingga struktur pendapatan dasar studio independen dan penerbit.</p>
  <details>
  <summary><h3>A. Peta Distribusi Game Mobile Global</h3></summary>
  <p><strong>Catatan:</strong> Mengenali karakter toko aplikasi utama, segmen genre, dan perilaku unduh pemain lintas perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik distribusi Google Play Store dan Apple App Store untuk menyusun strategi rilis game mobile yang realistis.</p>
  <h4>Poin bahasan</h4><p>Pangsa distribusi Android dan iOS; perbedaan harga perangkat rata-rata di pasar tier-1 versus pasar berkembang; kategori hyper-casual, hybrid-casual, mid-core, dan hardcore; peran toko alternatif pada yurisdiksi tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Tier-1 merujuk pasar berdaya beli tinggi seperti Amerika Serikat, Jepang, dan Eropa Barat. ARPU (Average Revenue Per User) adalah rata-rata pendapatan per pemain aktif dalam periode tertentu (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan pasar: (1) pilih genre inti dan platform target; (2) petakan rasio perangkat Android versus iOS pada tiga negara sasaran; (3) bandingkan dominasi IAP terhadap iklan pada genre sejenis; (4) tetapkan proporsi fokus sumber daya produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah studio di Indonesia merilis gim teka-teki santai. Riset awal menunjukkan unduhan terbesar berasal dari Android Asia Tenggara, sementara pendapatan IAP per pengguna tertinggi berasal dari iOS Jepang. Latihan: susun tabel segmentasi tiga negara target berdasarkan rasio OS dan sumber pendapatan utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode mesin gim Unity (Buku 19) maupun Unreal Engine (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi strategis sebelum membahas pemilihan model bisnis pada subbab B dan struktur biaya toko pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan perilaku pembayaran seluruh wilayah sehingga harga bundel starter terlalu tinggi untuk pasar berkembang dan terlalu rendah untuk tier-1.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Model Bisnis Premium, Freemium, dan Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelebihan dan risiko finansial model berbayar di muka, gratis dimainkan, serta kombinasi keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model bisnis yang selaras dengan biaya produksi, siklus retensi, dan ekspektasi pemain target.</p>
  <h4>Poin bahasan</h4><p>Model premium (pay-to-download); model freemium berbasis IAP; model gratis berbasis iklan; model hibrida (IAP plus iklan reward); risiko hambatan akuisisi pada gim berbayar tanpa merek kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Freemium adalah model distribusi gratis dengan pendapatan opsional dari barang digital atau iklan (Seufert, 2014). Paywall adalah batas akses fitur atau konten yang mensyaratkan pembayaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi model: (1) hitung estimasi biaya produksi dan pemeliharaan bulanan; (2) ukur potensi durasi bermain rata-rata; (3) cocokkan dengan rasio konversi realistis (1% sampai 4% untuk F2P umum); (4) tetapkan satu model utama dan satu saluran sekunder.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20.000 unduhan, gim naratif berdurasi empat jam tanpa fitur LiveOps bermodel premium USD 4,99 menghasilkan pendapatan kotor USD 99.800 (atau USD 84.830 bersih pascakomisi 15%), sedangkan model freemium dengan konversi 2,5% (500 pembeli) dan belanja rata-rata USD 12,00 menghasilkan USD 6.000 kotor ditambah pendapatan iklan. Latihan: bandingkan proyeksi pendapatan kotor 50.000 unduhan antara model premium USD 3,99 dan freemium berkonversi 3,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas detail teknis integrasi StoreKit 2 (Bab 9) maupun Google Play Billing (Bab 8).</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab A dan menjadi prasyarat bagi perancangan katalog IAP pada Bab 4 serta penempatan iklan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan sistem stamina dan gacha ke dalam gim naratif sekali tamat sehingga merusak ritme cerita dan memicu ulasan negatif.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Pendapatan F2P dan Ketergantungan Retensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa retensi jangka pendek dan menengah menentukan keberlanjutan pendapatan F2P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan hubungan kausal antara retensi hari ke-1, ke-7, dan ke-30 terhadap akumulasi nilai pemain.</p>
  <h4>Poin bahasan</h4><p>Kurva retensi cohort; hubungan antara jumlah hari aktif rata-rata dengan eksposur penawaran; konsep core loop yang menjaga pemain kembali; perbedaan monetisasi awal versus monetisasi jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Retensi D1, D7, dan D30 adalah persentase pemain baru yang kembali pada hari ke-1, ke-7, dan ke-30 pascainstalasi (Ovans, 2023). Cohort adalah kelompok pemain yang mulai bermain pada hari atau minggu yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus DAU kondisi tunak sederhana: DAU ≈ Instalasi Harian x Rata-rata Masa Aktif (hari). Contoh ilustratif: 10.000 instalasi/hari dengan masa aktif rata-rata 6 hari menghasilkan sekitar 60.000 DAU.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika retensi D1 sebesar 40%, D7 sebesar 15%, dan D30 sebesar 5%, kampanye langganan bulanan lebih efektif menyasar pemain yang melampaui minggu kedua; pada laju 8.000 instalasi/hari dengan rata-rata masa aktif 5 hari, basis pemain aktif kondisi tunak mencapai sekitar 40.000 DAU. Latihan: hitung DAU kondisi tunak untuk 12.000 instalasi/hari dan masa aktif 7 hari, lalu catat tiga penyebab pemain berhenti sebelum hari ke-3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus statistik pengujian A/B (Bab 16) maupun atribusi berbayar SKAdNetwork (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar konseptual untuk metrik retensi dan pendapatan harian mendalam pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan frekuensi penawaran toko sebelum tutorial selesai sehingga retensi D1 anjlok drastis.</p>
  </details>
  <details>
  <summary><h3>D. Peran Penerbit, Self-Publishing, dan Pembagian Hasil</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan konsekuensi finansial dan operasional antara menerbitkan sendiri atau bekerja sama dengan penerbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi struktur kontrak penerbitan game mobile, pembiayaan akuisisi pengguna, dan kendali kekayaan intelektual.</p>
  <h4>Poin bahasan</h4><p>Skema self-publishing; skema publishing dengan pendanaan UA (User Acquisition); pembagian laba bersih (revenue share) setelah biaya toko dan UA; kepemilikan IP dan akun toko.</p>
  <h4>Definisi &amp; notasi</h4><p>Revenue share adalah persentase pembagian pendapatan bersih antara pengembang dan penerbit setelah dipotong komisi store, pajak, dan biaya pemasaran yang disepakati (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kontrak: (1) periksa basis perhitungan bagi hasil (gross vs net revenue); (2) pastikan batas biaya pemasaran yang dapat dikembalikan (recoupable); (3) tinjau klausul pengembalian hak IP bila target KPI tidak tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gim dengan pendapatan kotor USD 240.000 dikenai komisi store 15% (USD 36.000) menjadi USD 204.000 bersih; setelah penerbit memotong recoup biaya UA sebesar USD 60.000, sisa yang dibagi adalah USD 144.000, sehingga skema 60:40 menghasilkan USD 86.400 untuk studio dan USD 57.600 untuk penerbit. Latihan: hitung pembagian hasil skema 50:50 dan 70:30 dari sisa USD 144.000 tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak merupakan nasihat hukum kontrak profesional; hanya memberikan kerangka evaluasi komersial dasar.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 10 mengenai struktur komisi resmi Google Play dan Apple App Store serta Bab 14 tentang anggaran UA.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui perjanjian bagi hasil tanpa memeriksa definisi pendapatan bersih dan siapa pemegang akun Google Play Console atau App Store Connect.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Kolaborasi Tim Produk, Ekonomi, dan Toko</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pembagian tanggung jawab teknis dan bisnis dalam pengelolaan monetisasi harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur kerja lintas fungsi antara desainer ekonomi, insinyur klien-server, analis data, dan manajer toko.</p>
  <h4>Poin bahasan</h4><p>Pemetaan peran dalam siklus LiveOps; dokumentasi katalog SKU tunggal (single source of truth); prosedur persetujuan perubahan harga dan penjadwalan rilis server.</p>
  <h4>Definisi &amp; notasi</h4><p>SKU (Stock Keeping Unit) adalah pengenal unik produk digital yang disinkronkan di klien gim, server backend, Google Play Console, dan App Store Connect (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tata kelola SKU: (1) tetapkan konvensi penamaan id produk tanpa spasi; (2) catat tipe produk, harga dasar USD, dan hadiah; (3) uji pada lingkungan sandbox; (4) arsipkan riwayat perubahan versi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penamaan SKU yang rapi: com.studio.nama.gem_pack_100 untuk paket 100 permata yang sama maknanya di iOS dan Android. Latihan: rancang daftar periksa lima item sebelum mengubah harga bundel aktif di toko.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek perangkat lunak umum atau SCRUM dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan koordinasi untuk Bab 4 (desain IAP), Bab 8 (Google Play Billing), dan Bab 9 (StoreKit 2).</p>
  <h4>Kesalahan umum</h4><p>Menulis ID produk langsung di kode klien tanpa pemetaan konfigurasi jarak jauh sehingga koreksi harga memaksa pembaruan aplikasi.</p>
  </details>
  <details>
  <summary><h3>F. Kerangka Perhitungan Unit Ekonomi Dasar Game Mobile</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan komponen pendapatan IAP, iklan, dan biaya toko ke dalam persamaan unit ekonomi sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ARPDAU, tingkat konversi pembeli, ARPPU, dan margin bersih pascakomisi store secara tepat.</p>
  <h4>Poin bahasan</h4><p>Definisi dan hubungan ARPDAU, ARPPU, dan Conversion Rate; perbandingan pendapatan iklan versus IAP; dampak potongan komisi 15% dibandingkan 30% terhadap pendapatan bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>ARPDAU adalah total pendapatan harian dibagi DAU. ARPPU adalah rata-rata pendapatan per pemain berbayar. Conversion Rate (CVR) adalah persentase DAU yang bertransaksi (Seufert, 2014; Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti: ARPDAU = Total Pendapatan Harian / DAU; CVR = Pembeli Harian / DAU; ARPPU = Pendapatan IAP / Pembeli Harian. Verifikasi numerik: dengan 50.000 DAU, IAP USD 4.200, iklan USD 1.800, dan 1.500 pembeli, maka ARPDAU = USD 0,1200 (IAP USD 0,0840 + Iklan USD 0,0360), CVR = 3,00%, dan ARPPU = USD 2,80.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan dua skenario: Skenario A (50.000 DAU, IAP USD 4.200, iklan USD 1.800) menghasilkan ARPDAU USD 0,1200; Skenario B (80.000 DAU, IAP USD 5.600, iklan USD 2.800) menghasilkan ARPDAU USD 0,1050 (IAP USD 0,0700 + iklan USD 0,0350), sehingga meski DAU lebih besar, kualitas monetisasi per pemain Skenario A lebih tinggi. Latihan: hitung ARPDAU apabila pada Skenario B jumlah IAP naik menjadi USD 6.400 dan iklan tetap USD 2.800.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan potongan pajak pertambahan nilai per negara (dijelaskan terpisah di Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menjadi jangkar numerik untuk analisis LTV dan ROAS pada Bab 14 serta simulasi kalender penawaran pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan ARPPU langsung dengan pendapatan iklan per DAU tanpa menormalkan penyebut terhadap jumlah seluruh pemain aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Psikologi Pemain, Segmentasi, dan Etika Monetisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas motivasi pembelian pemain game mobile, segmentasi perilaku belanja yang sehat, serta batas etis untuk mencegah praktik manipulatif.</p>
  <details>
  <summary><h3>A. Motivasi Utama Pembelian Barang Virtual</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi dorongan fungsional, emosional, sosial, dan efisiensi waktu yang mendorong transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkategorikan alasan pemain membeli barang virtual agar penawaran relevan dengan nilai permainan.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan efisiensi waktu (skip wait); ekspresi identitas dan kosmetik; keunggulan kompetitif yang adil; rasa kepemilikan koleksi; dukungan moral kepada pengembang independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai yang dirasakan (perceived value) adalah selisih antara manfaat fungsional atau emosional yang dialami pemain dan pengorbanan uang atau waktu yang diminta (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan motivasi: (1) wawancarai atau survei 20 pemain aktif; (2) kelompokkan komentar ke empat motif (progres, kosmetik, sosial, kenyamanan); (3) selaraskan etalase toko agar setiap motif punya opsi harga jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemain gim RPG taktis sering membeli paket kostum karakter favorit untuk ekspresi sosial di guild, bukan hanya ramuan peningkat kekuatan. Latihan: petakan tiga item dalam toko gim ke motivasi utama masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas neurosains klinis maupun diagnosis psikologis.</p>
  <h4>Keterkaitan</h4><p>Melandasi perancangan katalog IAP pada Bab 4 dan penempatan penawaran kontekstual pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pemain hanya terdorong oleh peningkatan statistik kekuatan sehingga mengabaikan segmen pembeli kosmetik.</p>
  </details>
  <details>
  <summary><h3>B. Segmentasi Pemain Berdasarkan Perilaku Belanja</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan pemain secara analitis dari tidak berbayar hingga pembelanja bernilai tinggi tanpa merendahkan segmen mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat segmentasi RFM dan tingkat kontribusi pendapatan untuk menyesuaikan penawaran toko secara terukur.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan non-payer, minnow (pembelanja ringan), dolphin (menengah), dan whale (bernilai tinggi); kerangka RFM (Recency, Frequency, Monetary); peran penting pemain gratis bagi ekosistem multipemain.</p>
  <h4>Definisi &amp; notasi</h4><p>RFM mengukur kebaruan transaksi terakhir (Recency), kekerapan transaksi (Frequency), dan total nilai transaksi (Monetary) dalam jendela waktu tertentu (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur segmentasi: (1) tarik log transaksi 90 hari; (2) beri skor 1 sampai 5 untuk R, F, dan M; (3) pisahkan pemain berstatus aktif-non-payer untuk target iklan reward; (4) jaga agar segmen bernilai tinggi tidak menerima penawaran duplikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 95% pemain tidak bertransaksi langsung tetapi menonton 3 iklan reward per hari, mereka tetap menyumbang pendapatan iklan sekaligus menjaga waktu antre laga multipemain tetap singkat. Latihan: susun tiga segmen penawaran berbeda memakai ambang belanja USD 0, USD 1 sampai 20, dan di atas USD 20.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengiklanan personalisasi lintas aplikasi yang diatur ATT (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar eksperimen segmentasi penawaran pada Bab 15 dan evaluasi kohort pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan istilah internal yang merendahkan pemain atau mengabaikan kenyamanan pengguna gratis hingga komunitas menyusut.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Desain Toko yang Transparan dan Adil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun standar etis antarmuka toko guna menghindari pola desain manipulatif atau dark patterns.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tata letak toko game mobile agar harga, isi paket, dan peluang hadiah mudah dipahami pemain.</p>
  <h4>Poin bahasan</h4><p>Pengungkapan harga dalam mata uang lokal sebelum klik konfirmasi; penghapusan hitung mundur palsu; transparansi isi bundel acak (loot box); tombol tutup iklan dan penawaran yang mudah dijangkau.</p>
  <h4>Definisi &amp; notasi</h4><p>Dark pattern adalah pola antarmuka yang sengaja dirancang untuk mengecoh pengguna agar melakukan tindakan pembelian atau berlangganan tanpa niat jelas (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit etika toko: (1) periksa kejelasan tombol batal dan tutup; (2) cocokkan teks manfaat dengan item yang benar-benar masuk inventaris; (3) pastikan tidak ada pop-up beruntun yang menimpa tombol aksi utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Bundel starter dengan label diskon 80% harus menampilkan nilai pembanding yang benar-benar dapat dihitung dari harga satuan katalog aktif di toko yang sama. Latihan: tinjau satu layar toko gim populer dan catat dua contoh desain transparan serta satu potensi jebakan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian hukum perlindungan konsumen lintas negara.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan aturan kepatuhan privasi dan kebijakan anak pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan tombol pembelian tepat di lokasi tombol navigasi sebelumnya sehingga pemain tak sengaja mengetuk konfirmasi.</p>
  </details>
  <details>
  <summary><h3>D. Transparansi Peluang Loot Box dan Regulasi Regional</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi kewajiban pengungkapan probabilitas pada mekanisme hadiah acak sesuai kebijakan store.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tampilan tabel peluang item acak (drop rate) yang jelas dan sesuai aturan Apple App Store serta Google Play.</p>
  <h4>Poin bahasan</h4><p>Kewajiban pengungkapan rasio peluang per tingkatan kelangkaan; sistem jaminan hadiah (pity timer) untuk membatasi risiko kerugian ekstrem; larangan klaim nilai uang nyata pada item virtual acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Drop rate adalah probabilitas matematis seorang pemain memperoleh item tertentu dari satu kali pembukaan paket acak. Pity system adalah batas maksimum percobaan gagal sebelum hadiah tertentu dijamin muncul (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengungkapan peluang: (1) hitung total bobot seluruh item agar berjumlah tepat 100,00%; (2) sajikan tombol informasi peluang tepat di layar pembelian; (3) perbarui tabel peluang otomatis dari server setiap kali rotasi acara berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah peti berisi tiga tingkatan item (Common 70%, Rare 25%, Epic 5%), total probabilitasnya wajib 100% dan teks pengungkapan wajib terlihat sebelum tombol beli ditekan. Latihan: rancang tabel drop rate empat tingkat yang menyertakan aturan pity pada percobaan ke-20.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kepatuhan hukum perjudian spesifik di luar persyaratan umum toko aplikasi.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke desain item IAP Bab 4 dan audit kepatuhan kebijakan toko Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan persentase peluang yang hanya berlaku pada percobaan pertama atau tidak menyinkronkan angka dengan tabel konfigurasi server.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan Kepuasan Pemain dan Risiko Pay-to-Win</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan antara potensi pendapatan dengan keadilan mekanika kompetitif jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi titik rawan pay-to-win pada gim kompetitif dan merancang alternatif monetisasi yang lebih berkelanjutan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pay-to-progress versus pay-to-win; dampak ketidakadilan kompetitif terhadap ulasan bintang satu dan churn; peran pencocokan lawan (matchmaking) yang mempertimbangkan tingkat kekuatan item.</p>
  <h4>Definisi &amp; notasi</h4><p>Pay-to-win adalah kondisi saat keunggulan kompetitif penentu kemenangan hanya dapat dicapai lewat pembayaran uang nyata dalam jumlah tidak wajar bagi pemain gratis (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penilaian risiko: (1) ukur selisih win-rate pemain berbayar versus gratis pada tingkat peringkat yang sama; (2) periksa rasio ulasan negatif yang menyebut kata curang atau mahal; (3) geser hadiah eksklusif ke jalur kosmetik atau percepatan waktu terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim arena multipemain, menjual skin senjata tanpa tambahan stat damage menghasilkan pendapatan stabil sambil menjaga reputasi kompetitif turnamen. Latihan: klasifikasikan lima item gim kompetitif ke kategori aman, perlu dibatasi, atau berisiko tinggi pay-to-win.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan algoritma matchmaking terperinci di luar dampaknya pada monetisasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan penting saat menyeimbangkan mata uang lunak dan keras pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membuka akses perlengkapan berstat tertinggi eksklusif untuk bundel berbayar sehingga pemain gratis meninggalkan mode kompetitif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur Ekonomi Virtual dan Mata Uang Dalam Gim</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang arus masuk dan keluar mata uang virtual (faucet dan sink) agar ekonomi gim stabil dan mendukung monetisasi yang sehat.</p>
  <details>
  <summary><h3>A. Desain Dual Currency: Soft Currency dan Hard Currency</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemisahan fungsi mata uang hasil bermain dan mata uang premium dalam ekonomi game mobile.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan peran, sumber perolehan, dan aturan konversi antara soft currency dan hard currency.</p>
  <h4>Poin bahasan</h4><p>Kegunaan soft currency (emas, koin) untuk aktivitas berulang harian; fungsi hard currency (permata, kristal) sebagai jembatan nilai tukar uang nyata; larangan konversi balik ke uang tunai.</p>
  <h4>Definisi &amp; notasi</h4><p>Soft currency adalah mata uang yang dihasilkan melimpah dari gameplay inti. Hard currency adalah mata uang langka yang terutama diperoleh lewat IAP dan pencapaian tonggak besar (Clark, 2014; Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan: (1) tetapkan satu soft currency utama dan satu hard currency; (2) pastikan tiap mata uang memiliki minimal tiga fungsi pengeluaran jelas; (3) hindari kurs pertukaran yang terlalu rumit agar pemain cepat memahami nilai barang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemain memperoleh koin dari menyelesaikan level untuk meningkatkan kartu karakter, sementara permata dipakai untuk membuka slot antrean instan atau bundel kosmetik terbatas. Latihan: petakan tabel perbedaan fungsi koin dan permata dalam satu gim simulasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem blockchain atau aset mata uang kripto di luar toko aplikasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sebelum menyusun keseimbangan faucet dan sink pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan lima jenis mata uang berbeda di hari pertama sehingga layar inventaris membingungkan pemain baru.</p>
  </details>
  <details>
  <summary><h3>B. Keseimbangan Faucet, Sink, dan Pengendalian Inflasi</h3></summary>
  <p><strong>Catatan:</strong> Mengontrol jumlah uang beredar dalam gim agar harga item tetap bermakna sepanjang siklus hidup pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih harian faucet dan sink untuk mendeteksi potensi inflasi ekonomi sebelum rilis global.</p>
  <h4>Poin bahasan</h4><p>Definisi faucet (sumber masuk) dan sink (pengeluaran permanen); gejala penimbunan mata uang oleh pemain veteran; penyesuaian skala hadiah misi harian.</p>
  <h4>Definisi &amp; notasi</h4><p>Faucet adalah semua mekanisme yang menambah pasokan mata uang virtual. Sink adalah semua mekanisme yang menghapus mata uang secara permanen dari inventaris pemain (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus neraca harian: Surplus Harian = Total Faucet - Total Sink. Verifikasi numerik: jika faucet harian 1.200 koin dan sink harian 950 koin, maka muncul surplus +250 koin/hari atau 7.500 koin dalam 30 hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Akibat surplus 7.500 koin dalam sebulan, pemain lama berhenti merasa butuh membeli paket koin di toko kecuali pengembang menambahkan sink baru seperti dekorasi musiman atau biaya peningkatan bertingkat. Latihan: hitung ulang sink yang dibutuhkan agar surplus turun ke +50 koin/hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan makroekonomi dunia nyata atau suku bunga bank sentral.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan pemantauan metrik ekonomi pada Bab 13 dan kalender LiveOps pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan hadiah masuk harian terus meningkat tanpa menambahkan sink permanen yang proporsional.</p>
  </details>
  <details>
  <summary><h3>C. Penetapan Jangkar Nilai dan Kurs Mata Uang Virtual</h3></summary>
  <p><strong>Catatan:</strong> Membangun acuan nilai yang konsisten antara satu unit mata uang premium dengan harga uang nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel konversi mata uang premium ke USD sehingga bundel dan diskon tetap rasional secara matematis.</p>
  <h4>Poin bahasan</h4><p>Anchor pricing (misalnya 100 permata = USD 1,00); diskon volume bertingkat pada paket besar (bonus 10% sampai 30%); konsistensi nilai tukar antaritem di toko.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai nominal dasar (base rate) adalah jumlah unit mata uang premium yang diterima per satu dolar AS pada paket terkecil tanpa bonus promosi (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penetapan kurs: (1) pilih kurs dasar yang mudah dihitung di luar kepala (misal 1 USD = 100 permata); (2) beri bonus bertahap pada paket USD 4,99 hingga USD 99,99; (3) uji agar tidak ada paket mahal yang justru lebih merugikan per permata.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika USD 0,99 memberi 100 permata, paket USD 9,99 idealnya memberi sekitar 1.150 sampai 1.200 permata (bonus 15% sampai 20%), bukan 950 permata. Latihan: susun enam tingkatan paket permata dari USD 0,99 sampai USD 99,99 lengkap dengan rasio permata per dolar.</p>
  <h4>Batas Cakupan</h4><p>Penyesuaian kurs mata uang lokal (IDR, JPY, EUR) dibahas khusus pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman penetapan harga katalog IAP pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengubah kurs dasar permata di tengah berjalannya gim sehingga melukai kepercayaan pembeli paket awal.</p>
  </details>
  <details>
  <summary><h3>D. Mekanika Energi, Timer, dan Nilai Waktu Pemain</h3></summary>
  <p><strong>Catatan:</strong> Merancang sistem pembatas sesi yang memandu ritme bermain tanpa menghentikan kesenangan secara tiba-tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan durasi pengisian energi, batas penyimpanan maksimum, dan opsi pemulihan yang wajar melalui iklan atau permata.</p>
  <h4>Poin bahasan</h4><p>Kapasitas energi maksimum versus durasi sesi ideal; jeda pengisian otomatis; alternatif pemulihan memakai iklan reward sebelum meminta mata uang keras.</p>
  <h4>Definisi &amp; notasi</h4><p>Pinch point adalah titik hambatan kemajuan dalam gim saat pemain kehabisan sumber daya atau waktu dan ditawarkan opsi percepatan (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kalibrasi energi: (1) ukur rata-rata durasi sesi ideal (misal 12 menit); (2) atur energi agar pemain baru dapat menyelesaikan 4 sampai 6 babak berturut-turut; (3) beri pemulihan penuh saat naik level pada awal permainan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu babak memakan 10 energi dari batas 60 energi dan pulih 1 poin per 5 menit, pemain memperoleh 12 energi/jam atau pemulihan penuh dalam 5 jam. Latihan: hitung berapa jam waktu tunggu penuh jika kapasitas dinaikkan menjadi 100 energi.</p>
  <h4>Batas Cakupan</h4><p>Tidak memaksa penggunaan mekanika energi pada genre hiper-kasual yang mengandalkan sesi tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan penempatan iklan reward pada Bab 6 dan manajemen retensi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membuat pemain baru kehabisan energi di menit ketiga tutorial sehingga tidak sempat merasakan keseruan core loop.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan Ekonomi Lintas Versi dan Server Config</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan parameter harga dan hadiah ekonomi dari biner aplikasi agar penyeimbangan dapat dilakukan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan tabel harga item, drop rate, dan hadiah misi dalam konfigurasi JSON sisi server yang memiliki nomor versi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan remote config dan versioned economy tables; pengujian regresif sebelum publikasi konfigurasi; prosedur rollback cepat bila muncul eksploitasi duplikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Remote configuration adalah mekanisme pembaruan parameter gim dari server tanpa memaksa pengguna mengunduh pembaruan biner melalui toko aplikasi (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur publikasi konfigurasi: (1) validasi skema JSON dan batas numerik minimum-maksimum; (2) uji pada server staging bersama klien terbaru; (3) aktifkan secara bertahap (10% lalu 100% pemain); (4) pantau saldo mata uang 2 jam pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan kesalahan ketik hadiah 10.000 permata alih-alih 100 permata harus bisa dibatalkan dalam hitungan menit lewat pengalihan versi config. Latihan: tulis lima aturan validasi otomatis untuk berkas tabel ekonomi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data terdistribusi tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengujian A/B pada Bab 16 dan pembaruan acara LiveOps pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan seluruh nilai hadiah dan harga item secara statis di memori klien lokal sehingga mudah dimanipulasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Desain Pembelian Dalam Aplikasi (In-App Purchase)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah jenis produk digital IAP, rancangan starter pack, bundel musiman, serta prinsip penyajian etalase toko dalam gim.</p>
  <details>
  <summary><h3>A. Jenis Produk IAP: Consumable, Non-Consumable, dan Durable</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kategori produk IAP di Google Play dan Apple App Store beserta aturan pemulihannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan setiap item toko ke tipe yang benar agar tidak melanggar kebijakan restore purchase.</p>
  <h4>Poin bahasan</h4><p>Consumable (habis pakai seperti koin/permata); Non-consumable (permanen seperti hapus iklan atau buka karakter); kewajiban tombol Restore Purchases untuk non-consumable di iOS; perbedaan one-time product di Google Play Billing 8.</p>
  <h4>Definisi &amp; notasi</h4><p>Restore purchase adalah mekanisme sinkronisasi ulang hak milik produk permanen ketika pemain memasang ulang gim atau berganti perangkat (Apple Developer, 2026; Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) identifikasi apakah item dapat dibeli berulang kali; (2) pilih consumable untuk mata uang/ramuan dan non-consumable untuk unlock permanen; (3) pastikan server mencatat token pembelian agar hak milik konsisten lintas perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Fitur Hapus Iklan Interstitial seharga USD 2,99 wajib diklasifikasikan sebagai non-consumable agar pemain yang berganti ponsel tidak dipaksa membeli dua kali. Latihan: tentukan tipe produk untuk delapan item toko gim aksi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan langganan berulang dipisahkan khusus ke Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi implementasi teknis Bab 8 (Google Play) dan Bab 9 (Apple StoreKit 2).</p>
  <h4>Kesalahan umum</h4><p>Mengatur item permanen sebagai consumable sehingga pemain kehilangan aksesnya setelah menghapus dan memasang ulang gim.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan Starter Pack dan Konversi Pembeli Pertama</h3></summary>
  <p><strong>Catatan:</strong> Merancang penawaran perdana bernilai tinggi untuk menurunkan hambatan psikologis transaksi pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat paket perkenalan (starter pack) yang relevan, berharga terjangkau, dan mendorong kebiasaan bermain.</p>
  <h4>Poin bahasan</h4><p>Rentang harga USD 0,99 sampai USD 4,99; kombinasi item fungsional plus sedikit permata dan kosmetik unik; waktu kemunculan setelah pemain mengalami kemenangan awal; batas pembelian satu kali per akun.</p>
  <h4>Definisi &amp; notasi</h4><p>First-time buyer conversion adalah peralihan pemain gratis menjadi pembeli melalui transaksi pertama, yang secara historis menaikkan peluang pembelian ulang berikutnya (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan: (1) pilih titik pemicu setelah level 3 sampai 5; (2) berikan rasio nilai 2,5x sampai 4x dibanding paket permata biasa; (3) tampilkan penawaran secara singkat di lobi tanpa menghalangi gameplay utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Starter pack USD 1,99 berisi 300 permata, 1 pedang langka, dan 1 kostum pembuka memberi nilai lebih nyata ketimbang sekadar 200 permata polos. Latihan: hitung rasio penghematan starter pack Anda terhadap harga eceran katalog.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup diskon musiman massal yang dijelaskan pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Membangun jembatan dari segmen non-payer Bab 2 menuju katalog reguler subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan starter pack tepat saat layar pembuka pertama sebelum pemain mengerti manfaat item yang ditawarkan.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Bundel Bertingkat dan Katalog Reguler</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur harga bertingkat agar toko mampu melayani pembeli hemat maupun pembeli bernilai tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang matriks etalase toko dengan variasi ukuran paket, bundel harian, dan paket progresi.</p>
  <h4>Poin bahasan</h4><p>Efek kontras harga (good-better-best); bundel mingguan yang menyelaraskan kebutuhan sumber daya terbaru; pencegahan penumpukan daftar produk agar tidak memicu kelelahan memilih (choice overload).</p>
  <h4>Definisi &amp; notasi</h4><p>Price laddering adalah penyusunan beberapa tingkatan harga produk dengan jarak nilai yang terukur sehingga tiap segmen belanja menemukan titik masuk nyaman (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan etalase: (1) batasi setiap tab toko pada 4 sampai 6 kartu utama; (2) tempatkan paket termurah dan terpopuler di area atas; (3) tandai satu opsi Paling Populer berdasarkan data transaksi aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Katalog permata umum memakai enam tingkat: USD 0,99, USD 4,99, USD 9,99, USD 19,99, USD 49,99, dan USD 99,99. Latihan: rancang tiga pilihan bundel Good-Better-Best untuk peningkatan karakter minggu pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penetapan harga berbasis daya beli regional per negara (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip anchor pricing pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 25 kartu paket berbeda dalam satu halaman gulir panjang sehingga pemain kesulitan membandingkan nilai.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Piggy Bank dan Penawaran Progresif</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan rasa pencapaian pemain untuk menciptakan tabungan bonus berbayar yang transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur kapasitas celengan virtual, rasio pengisian, dan harga buka yang menguntungkan bagi pemain aktif.</p>
  <h4>Poin bahasan</h4><p>Akumulasi bonus permata setiap kali memenangkan level; ambang penuh sebelum opsi buka muncul; perbandingan nilai buka celengan terhadap paket toko reguler.</p>
  <h4>Definisi &amp; notasi</h4><p>Piggy bank adalah mekanika penawaran di mana sebagian hadiah virtual terkumpul terpisah saat pemain menyelesaikan tujuan dan dapat dicairkan lewat satu transaksi IAP tetap (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kalibrasi: (1) tetapkan harga buka tetap misalnya USD 2,99; (2) atur ambang kapasitas penuh misalnya 600 permata; (3) pastikan rasio nilai minimal 2x lipat harga reguler agar terasa sebagai apresiasi bermain.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pemain biasa membeli 300 permata seharga USD 2,99, membuka piggy bank berisi 600 permata seharga USD 2,99 setelah 15 kemenangan memberi rasio nilai 2x lipat. Latihan: hitung berapa hari rata-rata pemain kasual butuh mengisi penuh celengan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika kasino atau judi uang nyata.</p>
  <h4>Keterkaitan</h4><p>Melengkapi katalog reguler pada subbab C dan penawaran musiman di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan biaya uang nyata di balik ikon celengan sehingga pemain mengira tabungan dapat diklaim gratis.</p>
  </details>
  <details>
  <summary><h3>E. Optimasi Tampilan UI Etalase dan Aksesibilitas Toko</h3></summary>
  <p><strong>Catatan:</strong> Merancang antarmuka toko yang jernih, responsif di berbagai rasio layar ponsel, dan nyaman diakses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hierarki visual harga, kontras teks, dan kejelasan ikon hadiah pada layar toko game mobile.</p>
  <h4>Poin bahasan</h4><p>Kejelasan jumlah dan nama item; penggunaan zona aman layar (safe area) agar tombol tidak terpotong poni kamera; format mata uang lokal otomatis dari SDK toko; konfirmasi pembelian yang bebas lag.</p>
  <h4>Definisi &amp; notasi</h4><p>Safe area adalah wilayah layar bebas halangan fisik seperti notch, dynamic island, atau bilah navigasi gestur yang wajib menampung seluruh tombol interaktif (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan UI toko: (1) uji pada layar kecil 16:9 dan layar panjang 20:9; (2) pastikan string harga diambil langsung dari localizedPriceString SDK; (3) sediakan indikator loading selama transaksi berlangsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Menuliskan simbol USD secara manual di tekstur gambar membuat pemain di Indonesia keliru mengira harga dolar adalah rupiah atau gagal melihat nominal pajak. Latihan: buat daftar periksa lima poin keterbacaan visual layar toko.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sistem desain web umum (sudah dicakup pada buku IMK/UX).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup desain IAP sebelum masuk ke langganan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan tombol beli tanpa umpan balik visual saat SDK billing sedang mengambil data harga sehingga pengguna mengira gim macet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Model Langganan, Battle Pass, dan Penawaran Berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas desain monetisasi berulang berbasis langganan otomatis dan tiket musiman (battle pass) yang menstabilkan arus kas bulanan.</p>
  <details>
  <summary><h3>A. Jenis Langganan Game Mobile dan Siklus Perpanjangan</h3></summary>
  <p><strong>Catatan:</strong> Memahami struktur langganan mingguan, bulanan, dan tahunan beserta aturan perpanjangan otomatis toko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih periode langganan yang proporsional dengan manfaat harian yang diterima pemain.</p>
  <h4>Poin bahasan</h4><p>Kartu bulanan (monthly pass) dengan klaim permata harian; langganan VIP bebas iklan plus bonus sumber daya; uji coba gratis (free trial) dan penawaran perkenalan; aturan pemberitahuan perpanjangan otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Auto-renewable subscription adalah produk berulang yang ditagihkan otomatis oleh toko di awal tiap periode sampai dibatalkan oleh pengguna (Apple Developer, 2026; Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus LTV langganan sederhana: Rata-rata Durasi = 1 / Churn Bulanan. Verifikasi numerik: pada harga USD 4,99/bulan dan churn bulanan 25%, rata-rata durasi adalah 4,0 bulan, sehingga LTV kotor = USD 19,96 dan LTV bersih pascakomisi 15% = USD 16,97.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kartu bulanan USD 4,99 memberi 30 permata per hari selama 30 hari (total 900 permata), pemain terdorong login tiap hari sekaligus mendapat nilai tinggi. Latihan: hitung LTV bersih apabila churn bulanan berhasil ditekan menjadi 20%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi API server notifikasi perpanjangan (dibahas di Bab 8 dan Bab 9).</p>
  <h4>Keterkaitan</h4><p>Melengkapi katalog IAP sekali beli pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menawarkan langganan mingguan mahal USD 9,99/minggu untuk fitur kosmetik tipis sehingga memicu keluhan dan pembatalan cepat.</p>
  </details>
  <details>
  <summary><h3>B. Desain Battle Pass: Jalur Gratis dan Jalur Premium</h3></summary>
  <p><strong>Catatan:</strong> Merancang tiket musiman yang menyeimbangkan motivasi progresi harian pemain gratis dan berbayar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan durasi musim, jumlah tingkatan hadiah, kurva XP, dan nilai bonus jalur premium.</p>
  <h4>Poin bahasan</h4><p>Struktur 30 sampai 50 tingkatan (tier); jalur gratis yang tetap memberi hadiah bermakna; jalur premium berharga USD 4,99 sampai USD 9,99; opsi pembelian bundel lewati tingkat (tier skip).</p>
  <h4>Definisi &amp; notasi</h4><p>Battle pass adalah sistem progresi berwaktu terbatas di mana pemain mengumpulkan poin aktivitas untuk membuka hadiah bertingkat pada jalur gratis dan berbayar (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyeimbangan: (1) tetapkan durasi musim 28 atau 30 hari; (2) ukur rata-rata XP harian pemain aktif; (3) atur agar pemain yang login 4 hari/minggu masih mampu menyelesaikan minimal 80% jalur; (4) letakkan hadiah ikon unik di tier akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 30 tier dan kebutuhan 100 XP per tier (total 3.000 XP), misi harian senilai 120 XP memungkinkan pemain menuntaskan seluruh musim dalam 25 hari aktif. Latihan: rancang susunan hadiah kunci pada tier 1, 10, 20, dan 30 untuk jalur gratis dan premium.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penulisan cerita naratif tema musiman.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan kalender acara LiveOps pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang target XP terlalu berat sehingga mayoritas pembeli jalur premium gagal meraih hadiah puncak dan enggan membeli musim berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Masa Tenggang, Penangguhan, dan Pembatalan</h3></summary>
  <p><strong>Catatan:</strong> Menangani siklus hidup kegagalan pembayaran langganan secara ramah agar tidak kehilangan pelanggan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang alur Grace Period, Account Hold, dan pemulihan hak milik sesuai standar Google Play dan Apple.</p>
  <h4>Poin bahasan</h4><p>Billing retry dan grace period; penangguhan sementara hak VIP saat pembayaran tertunda; pesan dalam aplikasi yang membantu pengguna memperbarui metode bayar tanpa nada memaksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Grace period adalah rentang waktu singkat setelah gagal perpanjangan di mana pengguna masih mempertahankan manfaat langganan sambil toko mencoba menagih ulang metode bayar (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penanganan status: (1) dengarkan notifikasi real-time dari server toko; (2) tetap aktifkan akses selama masa grace period; (3) tampilkan banner pengingat sopan; (4) cabut hak VIP hanya saat status berubah menjadi Account Hold atau Expired.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kartu debit pelanggan kedaluwarsa, grace period 7 hari memberi waktu bagi pemain memperbarui kartu tanpa kehilangan bonus login harian beruntun. Latihan: gambar diagram alur lima status siklus langganan dari Active hingga Expired.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan kode webhook teknis diuraikan pada Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjaga retensi pendapatan berulang yang diukur pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengunci akun atau menghapus hadiah historis begitu satu percobaan penagihan perpanjangan otomatis gagal.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Retensi Pelanggan dan Pencegahan Churn Langganan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga manfaat terasa nyata setiap minggu agar pelanggan aktif memperpanjang secara sukarela.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang fitur kenyamanan berkelanjutan dan komunikasi nilai sebelum tanggal perpanjangan tiba.</p>
  <h4>Poin bahasan</h4><p>Pelaporan ringkasan manfaat bulanan (misal total permata dan waktu yang dihemat); rotasi hadiah kosmetik eksklusif; opsi jeda langganan (pause) di Google Play.</p>
  <h4>Definisi &amp; notasi</h4><p>Churn langganan adalah persentase pelanggan berbayar aktif yang tidak melanjutkan pembayaran pada siklus penagihan berikutnya (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencegahan churn: (1) lacak alasan pembatalan dari konsol toko; (2) ukur hari terakhir pemain menggunakan fitur VIP sebelum berhenti; (3) perkuat manfaat yang paling jarang terpakai; (4) tawarkan fitur jeda bila pemain sedang jarang bermain.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika data menunjukkan 40% pembatalan terjadi karena pemain sudah menyelesaikan seluruh level, penambahan pembaruan konten rutin tiap bulan menjadi prioritas utama. Latihan: usulkan dua manfaat berulang berbiaya server rendah untuk pelanggan VIP.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kebijakan pengembalian dana paksa (dibahas di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan proyeksi LTV langganan pada subbab A dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyulitkan pengguna menemukan menu kelola langganan sehingga memicu keluhan ke layanan pelanggan dan chargeback.</p>
  </details>
  <details>
  <summary><h3>E. Kepatuhan Pengungkapan Syarat Langganan di Store</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi syarat teks hukum wajib pada layar langganan Apple App Store dan Google Play.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun blok informasi transparan mengenai harga, durasi siklus, perpanjangan otomatis, dan tautan syarat layanan.</p>
  <h4>Poin bahasan</h4><p>Syarat pengungkapan harga dan periode tagih; pernyataan perpanjangan otomatis 24 jam sebelum berakhir; tautan Kebijakan Privasi dan Ketentuan Layanan yang aktif langsung dari paywall.</p>
  <h4>Definisi &amp; notasi</h4><p>Paywall compliance adalah pemenuhan persyaratan editorial dan keterbukaan informasi pada layar tawaran langganan guna lulus peninjauan toko aplikasi (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi pra-rilis: (1) tampilkan nominal tagihan pasca-trial dengan ukuran huruf jelas; (2) sertakan tombol Restore Purchases di iOS; (3) uji seluruh tautan web syarat layanan agar tidak menghasilkan galat 404.</p>
  <h4>Contoh &amp; latihan</h4><p>Penolakan App Review sering terjadi ketika tombol uji coba gratis sangat besar sementara teks biaya bulanan USD 4,99 dicetak kecil abu-abu di bawah layar. Latihan: buat templat teks footer pengungkapan langganan sesuai aturan toko.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan tinjauan penasihat hukum perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung dengan Bab 9 (App Store Connect) dan Bab 11 (privasi).</p>
  <h4>Kesalahan umum</h4><p>Memasang tautan syarat layanan yang mengarah ke halaman beranda kosong tanpa klausul langganan yang jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Monetisasi Iklan: Format, Penempatan, dan Pengalaman Pemain</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas format iklan dalam game mobile dan aturan penempatannya agar menghasilkan pendapatan tambahan tanpa merusak retensi.</p>
  <details>
  <summary><h3>A. Format Iklan Utama: Rewarded Video, Interstitial, dan Banner</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan nilai pendapatan, kepuasan pengguna, dan risiko gangguan dari setiap format iklan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi format iklan yang sesuai dengan ritme permainan dan genre gim.</p>
  <h4>Poin bahasan</h4><p>Rewarded video (opt-in dengan imbalan jelas); interstitial (layar penuh di jeda alami); banner dan native ad; playable ad; perbandingan umum eCPM antarformat.</p>
  <h4>Definisi &amp; notasi</h4><p>eCPM (effective Cost Per Mille) adalah pendapatan efektif per 1.000 tayangan iklan yang dihitung sebagai (Total Pendapatan Iklan / Jumlah Tayangan) x 1.000 (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pendapatan iklan: Pendapatan = (Tayangan / 1.000) x eCPM. Verifikasi numerik: 250.000 tayangan iklan dengan eCPM rata-rata USD 12,50 menghasilkan USD 3.125,00.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 250.000 tayangan rewarded video dengan eCPM USD 12,50, pendapatan iklan mencapai USD 3.125,00; format ini menawarkan eCPM lebih tinggi dan persepsi positif dibanding interstitial rapat yang berisiko menurunkan retensi D7. Latihan: hitung proyeksi pendapatan harian dari 120.000 tayangan rewarded video pada eCPM USD 14,00.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik mediasi atau waterfall SDK (dijelaskan terpisah pada Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan penempatan iklan di subbab B sampai D.</p>
  <h4>Kesalahan umum</h4><p>Menaruh banner persis di tepi tombol kontrol bawah sehingga memicu klik tidak sengaja dan penalti kebijakan trafik tidak valid.</p>
  </details>
  <details>
  <summary><h3>B. Desain Penempatan Rewarded Video yang Menarik</h3></summary>
  <p><strong>Catatan:</strong> Menyisipkan penawaran iklan sukarela tepat pada momen pemain membutuhkan nilai tambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tiga hingga lima titik penawaran rewarded video yang terasa menguntungkan tanpa melemahkan nilai IAP.</p>
  <h4>Poin bahasan</h4><p>Kesempatan lanjut bermain (revive/second chance); penggandaan hadiah akhir babak (2x coin); pengurangan waktu tunggu peti; pemulihan energi kecil; putaran harian gratis.</p>
  <h4>Definisi &amp; notasi</h4><p>Opt-in rate adalah persentase pemain aktif harian yang secara sukarela menonton minimal satu rewarded video dalam sehari (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) identifikasi momen kebutuhan nyata pemain; (2) jaga hadiah agar setara sekitar 10% sampai 20% pembelian terkecil; (3) batasi tayangan maksimum harian per titik agar ekonomi tidak inflasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Opsi Lanjut Bermain 1x dengan menonton video 30 detik setelah pemain nyaris mencapai skor tertinggi biasanya mencatat opt-in rate jauh lebih tinggi daripada tombol Permata Gratis di pojok menu. Latihan: rancang empat titik penempatan rewarded video beserta batas harian per titik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman UI video player SDK.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pengaturan keseimbangan faucet mata uang lunak pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memberikan hadiah permata terlalu besar per tayangan iklan sehingga kanibalisasi penjualan paket permata USD 0,99.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Jeda Alami dan Frequency Capping Interstitial</h3></summary>
  <p><strong>Catatan:</strong> Mengatur batas kekerapan dan waktu jeda iklan layar penuh untuk mencegah rasa frustrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan cooldown, masa tenggang pemain baru (grace timer), dan pembatasan iklan pascatransaksi IAP.</p>
  <h4>Poin bahasan</h4><p>Penempatan di transisi babak atau selesai ronde; larangan keras memunculkan interstitial saat kontrol aktif; cooldown 90 sampai 180 detik; perlindungan pemain yang baru membayar.</p>
  <h4>Definisi &amp; notasi</h4><p>Frequency capping adalah pembatasan jumlah maksimum tayangan iklan bagi satu pengguna dalam jendela waktu tertentu (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengamanan: (1) nonaktifkan interstitial pada 3 level pertama atau 5 menit awal; (2) terapkan cooldown minimal 120 detik antartayangan; (3) matikan otomatis bagi pemain yang pernah membeli paket Hapus Iklan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah ronde rata-rata selesai dalam 35 detik, memunculkan interstitial setiap akhir ronde akan membuat pemain menonton lebih banyak iklan daripada bermain. Latihan: tentukan aturan cooldown yang tepat untuk gim berdurasi ronde 45 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan penargetan kreatif iklan pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan metrik retensi D1 dan D7 pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan interstitial di tengah permainan aktif sehingga membuat karakter pemain kalah dan memicu penghapusan aplikasi.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Hybrid Monetization dan Pencegahan Kanibalisasi</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan porsi pendapatan IAP dan iklan agar keduanya saling menguatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur rasio pendapatan iklan terhadap IAP dan menerapkan segmentasi iklan berbasis riwayat belanja.</p>
  <h4>Poin bahasan</h4><p>Pemain non-payer sebagai pendorong utama pendapatan iklan; pengurangan atau penghapusan iklan gangguan bagi payer; paket bundel Hapus Iklan + bonus pemula.</p>
  <h4>Definisi &amp; notasi</h4><p>Hybrid monetization adalah pendekatan yang memadukan IAP dan iklan dalam satu produk untuk menangkap nilai dari pemain yang membayar maupun yang tidak membayar (Seufert, 2014; Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur segmentasi: (1) bagi pemain ke kelompok non-payer dan payer aktif; (2) tetap tawarkan rewarded video opsional bagi semua pemain; (3) nonaktifkan iklan paksa (interstitial/banner) bagi siapa saja yang pernah bertransaksi minimal satu kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gim hybrid-casual yang sebelumnya meraih 80% pendapatan dari iklan dapat menambahkan battle pass dan paket bebas iklan sehingga ARPDAU meningkat tanpa menurunkan retensi. Latihan: bandingkan dampak penghapusan interstitial untuk segmen payer terhadap ulasan toko.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur monetisasi gim PC/konsol.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 4 (IAP) dengan subbab A–C mengenai format iklan.</p>
  <h4>Kesalahan umum</h4><p>Tetap menayangkan interstitial agresif kepada pemain yang baru saja membelanjakan USD 19,99 di toko dalam gim.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Kualitas Kreatif Iklan dan Pengalaman Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keamanan konten iklan pihak ketiga agar tidak mengganggu kenyamanan atau melanggar rating usia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur pemblokiran kategori iklan sensitif, penanganan iklan rusak, dan evaluasi umpan balik.</p>
  <h4>Poin bahasan</h4><p>Filter kategori iklan di dasbor jaringan iklan; penyesuaian batas rating konten (G, PG, T); pemeriksaan tombol tutup iklan macet; pemantauan crash terkait SDK iklan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ad quality control adalah pengawasan berkala atas isi kreatif, kepatuhan rating usia, serta stabilitas teknis iklan yang disajikan oleh jaringan eksternal (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) blokir kategori dewasa, judi, atau pinjaman tak sesuai rating gim; (2) siapkan formulir pelaporan iklan bermasalah di menu dukungan; (3) tinjau rasio ANR/crash yang dipicu oleh WebView iklan tiap pembaruan SDK.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu kreatif iklan dengan suara penuh tanpa tombol bisu atau tombol tutup mikroskopis dapat menurunkan rating bintang gim dari 4,5 menjadi 3,9 dalam satu pekan. Latihan: susun daftar blokir kategori iklan untuk gim keluarga usia 9+.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan hukum perlindungan anak COPPA dibahas mendalam pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar kualitas sebelum masuk ke optimasi mediasi pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh kategori iklan terbuka secara baku pada gim yang ditujukan untuk khalayak umum atau remaja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Mediasi Iklan, Waterfall, In-App Bidding, dan Optimasi eCPM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur teknis dan ekonomi untuk mengelola banyak jaringan iklan secara efisien melalui platform mediasi.</p>
  <details>
  <summary><h3>A. Cara Kerja Platform Mediasi Iklan Mobile</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana satu SDK mediasi menghubungkan gim dengan beberapa sumber permintaan iklan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan metrik inti mediasi: fill rate, show rate, eCPM, dan latensi pemuatan iklan.</p>
  <h4>Poin bahasan</h4><p>Peran mediator (seperti AdMob Mediation, Unity LevelPlay, atau AppLovin MAX); permintaan iklan (ad request) vs kecocokan (matched) vs tayangan aktual (impression); pencegahan konflik inisialisasi SDK.</p>
  <h4>Definisi &amp; notasi</h4><p>Fill rate adalah persentase permintaan iklan yang berhasil dipenuhi oleh jaringan. Show rate adalah persentase iklan termuat yang benar-benar tampil di layar pemain (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus corong tayangan: Tayangan = Permintaan x Fill Rate x Show Rate. Prosedur evaluasi: (1) pantau rasio permintaan yang gagal termuat; (2) periksa alasan drop antara termuat dan tayang; (3) pangkas adapter jaringan berkinerja rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah gim mengirim 100.000 ad request dengan fill rate 85% dan show rate 60%, maka hanya 51.000 tayangan yang benar-benar menghasilkan pendapatan. Latihan: hitung jumlah tayangan aktual jika show rate dinaikkan menjadi 75%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instalasi kode plugin tertentu di editor Unity/Unreal.</p>
  <h4>Keterkaitan</h4><p>Memperdalam pembahasan format iklan dari Bab 6 menuju strategi lelang subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memasang sepuluh adapter jaringan iklan sekaligus sehingga ukuran biner aplikasi membengkak dan waktu muat awal melambat.</p>
  </details>
  <details>
  <summary><h3>B. Mekanika Traditional Waterfall dan Perhitungan eCPM Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan prioritas harga lantai (price floor) antarjaringan dan menghitung hasil gabungannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung eCPM efektif gabungan dari beberapa lapisan waterfall serta mengidentifikasi peluang yang tak terisi.</p>
  <h4>Poin bahasan</h4><p>Konsep urutan panggilan berurutan dari harga lantai tertinggi ke terendah; trade-off antara latensi pemuatan dan ketepatan harga lantai; dampak waterfall yang terlalu dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Waterfall adalah mekanisme mediasi berurutan yang meminta iklan satu per satu dari jaringan ber-eCPM tinggi ke jaringan ber-eCPM lebih rendah hingga terisi (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi numerik tiga lapisan: Jaringan A (eCPM USD 18, fill 20% = USD 3,60; sisa 80%); Jaringan B (eCPM USD 12, fill 35% dari sisa = USD 3,36; sisa 52%); Jaringan C (eCPM USD 8, fill 45% dari sisa = USD 1,87; sisa tak terisi 28,6%). Total eCPM efektif gabungan = USD 8,83.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai sisa tak terisi 28,6% menunjukkan bahwa penambahan satu jaringan cadangan (backfill) bertarif lantai rendah dapat menekan peluang kosong agar tayangan tidak terbuang. Latihan: hitung ulang total eCPM efektif bila fill rate Jaringan A naik menjadi 30%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan seluruh jaringan mendukung lelang waktu nyata pada semua negara.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung sebelum beralih ke in-app bidding pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan harga lantai terlampau tinggi di lapisan teratas tanpa jaringan cadangan memadai sehingga banyak permintaan iklan berakhir kosong.</p>
  </details>
  <details>
  <summary><h3>C. In-App Bidding dan Model Mediasi Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Memahami lelang waktu nyata antarjaringan iklan untuk mengurangi latensi dan memaksimalkan nilai tayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kombinasi in-app bidding bersama lapisan waterfall terarah sesuai kesiapan jaringan.</p>
  <h4>Poin bahasan</h4><p>Proses header bidding di perangkat mobile; penghapusan tebakan harga lantai manual; pemantauan kompetisi penawar; konfigurasi hibrida untuk wilayah dengan penetrasi bidder terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>In-app bidding adalah sistem lelang serentak di mana seluruh jaringan iklan yang terhubung menawar harga tertinggi secara waktu nyata untuk satu slot tayangan (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur migrasi hibrida: (1) pertahankan 2 sampai 3 jaringan bidder utama; (2) jalankan uji A/B trafik 50/50 antara waterfall lama dan hibrida; (3) bandingkan metrik ARPDAU iklan dan waktu muat rata-rata selama 14 hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Model hibrida memungkinkan penawaran USD 14,50 dari bidder langsung mengalahkan lapisan waterfall statis USD 12,00 tanpa menunggu panggilan gagal dari lapisan atas. Latihan: jelaskan dua keuntungan operasional bidding dibandingkan waterfall manual 15 tingkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur DSP atau pertukaran iklan sisi pengiklan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab B dan berujung pada optimasi berbasis wilayah pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Langsung mematikan seluruh sumber pendapatan lama sebelum memvalidasi kestabilan pendapatan bidder baru pada uji A/B.</p>
  </details>
  <details>
  <summary><h3>D. Segmentasi Geografis dan Performa Adapter per Negara</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan susunan jaringan iklan berdasarkan kekuatan isi (fill) di negara asal pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan strategi mediasi untuk negara tier-1, tier-2, dan pasar berkembang.</p>
  <h4>Poin bahasan</h4><p>Perbedaan eCPM antara Amerika Serikat, Jepang, Eropa Barat, dan Asia Tenggara; penentuan grup mediasi berdasarkan negara; penyederhanaan latensi untuk perangkat spesifikasi rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Tier geografis adalah pengelompokan negara berdasarkan daya beli iklan (eCPM rata-rata) dan permintaan pengiklan lokal (Seufert, 2014; Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi regional: (1) urutkan 10 negara dengan jumlah tayangan terbesar; (2) pisahkan konfigurasi mediasi AS dan Jepang dari negara lain; (3) pantau waktu tunggu iklan (timeout) khusus pada jaringan seluler lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Konfigurasi harga lantai USD 15 untuk Amerika Serikat akan memicu fill rate mendekati nol jika diterapkan seragam di pasar berkembang dengan eCPM rata-rata USD 1,50. Latihan: susun pembagian tiga grup mediasi berdasarkan tabel tayangan ilustratif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penetapan harga jual IAP regional (dibahas di Bab 10).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 13 tentang analisis pendapatan iklan per negara.</p>
  <h4>Kesalahan umum</h4><p>Mengoptimasi hanya angka eCPM global rata-rata tanpa melihat disparitas kinerja per negara dan perangkat.</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi Laporan Pendapatan, Impresi, dan Latensi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keselarasan angka tayangan antara dasbor mediasi, analitik internal gim, dan penerimaan pembayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit selisih angka tayangan (discrepancy) dan mendeteksi trafik tidak valid (invalid traffic).</p>
  <h4>Poin bahasan</h4><p>Ambang selisih normal antarplatform (sekitar 5% sampai 10%); pemeriksaan deduplikasi callback hadiah; kewaspadaan terhadap lonjakan klik abnormal yang berisiko penangguhan akun iklan.</p>
  <h4>Definisi &amp; notasi</h4><p>Invalid traffic (IVT) adalah klik atau tayangan iklan buatan atau tidak sengaja yang dideteksi oleh jaringan iklan dan dapat mengakibatkan pemotongan pendapatan (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit bulanan: (1) cocokkan total tayangan di analitik gim dengan laporan mediator; (2) periksa jika selisih melampaui 10%; (3) cek kepatuhan penempatan agar tidak memicu klik tak disengaja; (4) simpan catatan selisih untuk akuntansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih 25% antara tayangan yang tercatat di klien dan yang dibayar mediator sering mengindikasikan iklan dilaporkan tayang sebelum layar benar-benar tampak atau SDK memuat ulang di latar belakang. Latihan: tulis tiga penyebab umum selisih data tayangan iklan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penagihan pajak penghasilan antarnegara.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup blok iklan sebelum memasuki billing native Android dan iOS.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan trafik tidak valid di konsol jaringan iklan hingga akun monetisasi dibekukan permanen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Google Play Billing Library 8 dan Integrasi Pembayaran Android</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur teknis terbaru Google Play Billing Library 8 untuk memproses pembelian satu kali dan langganan secara aman di Android.</p>
  <details>
  <summary><h3>A. Arsitektur BillingClient dan Koneksi Otomatis PBL 8</h3></summary>
  <p><strong>Catatan:</strong> Memahami siklus koneksi klien billing terbaru pada Google Play Billing Library 8.0+.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginisialisasi BillingClient dengan dukungan reconnection otomatis dan pending purchases.</p>
  <h4>Poin bahasan</h4><p>Pembaruan istilah one-time products pada PBL 8; metode enableAutoServiceReconnection() pada BillingClient.Builder; penggantian enablePendingPurchases() tanpa parameter dengan PendingPurchasesParams; penanganan pemutusan koneksi.</p>
  <h4>Definisi &amp; notasi</h4><p>BillingClient adalah antarmuka utama Android untuk berkomunikasi dengan layanan penagihan Google Play (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inisialisasi: (1) tambahkan dependensi billing terbaru di Gradle; (2) aktifkan enablePendingPurchases(PendingPurchasesParams); (3) aktifkan enableAutoServiceReconnection(); (4) daftarkan PurchasesUpdatedListener.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PBL 8, kode lama yang memanggil querySkuDetailsAsync() dan queryPurchaseHistory() telah dihapus dan wajib bermigrasi ke queryProductDetailsAsync() serta queryPurchasesAsync() (Android Developers, 2026). Latihan: buat diagram urutan inisialisasi hingga pengambilan daftar produk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembayaran kripto atau gateway pembayaran eksternal tidak resmi.</p>
  <h4>Keterkaitan</h4><p>Membangun fondasi teknis Android sebelum verifikasi server pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai API lawas yang sudah dihapus pada PBL 8 sehingga kompilasi gagal atau ditolak saat unggah rilis baru.</p>
  </details>
  <details>
  <summary><h3>B. Pengambilan Detail Produk dan Peluncuran Alur Beli</h3></summary>
  <p><strong>Catatan:</strong> Mengambil metadata harga lokal dan meluncurkan lembar pembayaran resmi Google Play.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memproses hasil queryProductDetailsAsync() termasuk kode status produk gagal muat serta sub-response code launchBillingFlow().</p>
  <h4>Poin bahasan</h4><p>Multi-purchase options dan offers pada one-time products; penanganan signature baru onProductDetailsResponse() untuk produk yang tidak terambil; pembacaan sub-response code seperti PAYMENT_DECLINED_DUE_TO_INSUFFICIENT_FUNDS dan USER_INELIGIBLE.</p>
  <h4>Definisi &amp; notasi</h4><p>ProductDetails adalah objek representasi metadata produk, penawaran harga lokal, dan kode mata uang yang dikembalikan oleh Google Play (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur alur beli: (1) panggil queryProductDetailsAsync() untuk seluruh SKU aktif; (2) tampilkan harga lokal ke UI toko; (3) bentuk BillingFlowParams saat pemain mengetuk beli; (4) tangani BillingResult beserta sub-response code jika gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan PBL 8, bila sebuah SKU gagal diambil karena tidak tersedia di wilayah tertentu, server tetap mengembalikan entri status produk sehingga aplikasi dapat menyembunyikan kartu tersebut dengan rapi. Latihan: petakan tiga sub-response code kegagalan ke pesan ramah pengguna.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain antarmuka grafis tombol toko (Bab 4).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab A dan menuju alur acknowledge/consume pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Tidak menangani status transaksi PENDING (misalnya pembayaran tunai gerai) sehingga pemain langsung menerima barang sebelum dana terverifikasi.</p>
  </details>
  <details>
  <summary><h3>C. Acknowledge, Consume, dan Verifikasi Server Backend</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap transaksi terkonfirmasi secara sah agar tidak direfund otomatis oleh Google Play.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang alur verifikasi purchaseToken di server backend memakai Google Play Developer API sebelum pemberian item.</p>
  <h4>Poin bahasan</h4><p>Kewajiban acknowledge atau consume dalam batas waktu 3 hari; penggunaan consumeAsync() untuk consumable dan acknowledgePurchase() untuk non-consumable/subscription; larangan verifikasi hanya di sisi klien.</p>
  <h4>Definisi &amp; notasi</h4><p>purchaseToken adalah penanda unik kriptografis yang membuktikan satu transaksi pembelian spesifik pada Google Play (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) klien mengirim purchaseToken ke server gim; (2) server memanggil endpoint Google Play Developer API; (3) server memverifikasi status pembayaran dan mencatat idempotensi token; (4) server memberi hadiah dan melakukan acknowledge/consume.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika transaksi pembelian non-consumable tidak di-acknowledge dalam 3 hari, Google Play secara otomatis membatalkan transaksi tersebut dan mengembalikan dana kepada pemain. Latihan: jelaskan mengapa pengecekan duplikat purchaseToken wajib disimpan di basis data server.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas instalasi kerangka kerja server seperti Node.js atau Go secara rinci.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan pencegahan penipuan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memberikan permata langsung dari klien setelah respons sukses lokal tanpa memvalidasi purchaseToken di server.</p>
  </details>
  <details>
  <summary><h3>D. Real-Time Developer Notifications (RTDN) untuk Langganan</h3></summary>
  <p><strong>Catatan:</strong> Memantau pembaruan status langganan Android secara otomatis melalui Google Cloud Pub/Sub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memproses pesan RTDN untuk kejadian perpanjangan, pembatalan, grace period, dan pengembalian dana.</p>
  <h4>Poin bahasan</h4><p>Integrasi topik Pub/Sub di Google Play Console; jenis notifikasi (SUBSCRIPTION_RENEWED, SUBSCRIPTION_CANCELED, SUBSCRIPTION_IN_GRACE_PERIOD, SUBSCRIPTION_ON_HOLD); prinsip tidak mempercayai payload mentah tanpa fetch status terbaru.</p>
  <h4>Definisi &amp; notasi</h4><p>RTDN (Real-Time Developer Notifications) adalah mekanisme notifikasi asinkron Google Play yang memberi tahu server pengembang setiap ada perubahan siklus transaksi (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemrosesan: (1) terima webhook Pub/Sub dan segera balas HTTP 200; (2) ambil purchaseToken dari pesan; (3) panggil API status langganan terkini ke Google; (4) perbarui hak akses VIP pemain sesuai tanggal kedaluwarsa terbaru.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pemain membatalkan perpanjangan otomatis hari ini tetapi siklus masih tersisa 12 hari, hak VIP tetap aktif sampai waktu expiryTime yang dikembalikan API. Latihan: urutkan respons sistem pada kejadian RENEWED, IN_GRACE_PERIOD, dan REVOKED.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi infrastruktur cloud tingkat lanjut di luar alur logika webhook.</p>
  <h4>Keterkaitan</h4><p>Menjalankan siklus hidup langganan yang dirancang pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencabut akses VIP seketika saat menerima notifikasi CANCELED padahal periode yang sudah dibayar masih berjalan.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Sandbox, License Testing, dan Pemeliharaan Versi</h3></summary>
  <p><strong>Catatan:</strong> Menguji seluruh alur pembayaran Android tanpa transaksi kartu nyata serta mengelola jadwal penghentian versi PBL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan daftar penguji lisensi di Play Console, jalur Internal Testing, dan pemantauan jadwal deprecation PBL.</p>
  <h4>Poin bahasan</h4><p>Akun License Tester dengan kartu uji (always approves/declines/slow test); pengujian pembaharuan cepat langganan uji (beberapa menit); kepatuhan tenggat dukungan versi PBL.</p>
  <h4>Definisi &amp; notasi</h4><p>License Testing adalah fasilitas Google Play Console untuk menguji transaksi berbayar di aplikasi uji menggunakan metode pembayaran simulasi tanpa potongan dana nyata (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengujian: (1) daftarkan email penguji di Play Console; (2) unggah AAB ke trek Internal Testing; (3) uji skenario sukses, batal, pending, refund, dan ganti perangkat; (4) catat semua galat sebelum promosi ke produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum rilis, tim wajib memverifikasi bahwa versi PBL pada AndroidManifest.xml dan build.gradle masih berada dalam masa dukungan aktif Google Play Console. Latihan: susun daftar periksa 7 skenario uji transaksi Android.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penerbitan berkas rilis AAB lengkap tanpa kaitan pembayaran.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kesiapan Android sebelum mempelajari ekosistem iOS pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menguji pembayaran hanya melalui emulator lokal tanpa Google Play Store versi terbaru dan tanpa akun penguji terdaftar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Apple StoreKit 2, App Store Connect, dan Validasi Server iOS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu implementasi pembayaran In-App Purchase modern di iOS menggunakan StoreKit 2, transaksi bertanda tangan JWS, serta App Store Server Notifications.</p>
  <details>
  <summary><h3>A. Pengenalan StoreKit 2 dan Transaksi Bertanda Tangan JWS</h3></summary>
  <p><strong>Catatan:</strong> Memahami peralihan dari StoreKit klasik ke API async/await modern dengan keamanan kriptografi bawaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Product, PurchaseResult, dan VerificationResult pada StoreKit 2 untuk menangani transaksi iOS secara aman.</p>
  <h4>Poin bahasan</h4><p>Dukungan Swift concurrency (async/await); verifikasi otomatis tanda tangan JWS (JSON Web Signature) oleh App Store; peran Transaction.updates untuk menangkap pembelian tertunda atau luar layar.</p>
  <h4>Definisi &amp; notasi</h4><p>StoreKit 2 adalah kerangka kerja pembelian dalam aplikasi berbasis Swift dari Apple yang mengembalikan transaksi dalam format JWS bertanda tangan digital (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dasar klien: (1) muat produk memakai Product.products(for:); (2) mulai transaksi lewat product.purchase(); (3) periksa hasil VerificationResult; (4) berikan barang dan panggil transaction.finish() hanya setelah tercatat.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dengan receipt biner base64 lawas yang rawan kesalahan parsing, setiap transaksi StoreKit 2 membawa payload JWS yang dapat diverifikasi cepat oleh perangkat maupun server. Latihan: jelaskan peran listener Transaction.updates saat gim baru dibuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bahasa pemrograman Objective-C warisan StoreKit 1.</p>
  <h4>Keterkaitan</h4><p>Menjadi mitra setara Bab 8 (Android) untuk membangun lapisan pembayaran lintas platform.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pemanggilan transaction.finish() sehingga transaksi yang sama terus muncul ulang setiap kali aplikasi diluncurkan.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Produk dan Grup Langganan di App Store Connect</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan metadata produk, tangkapan layar peninjauan, dan urutan prioritas grup langganan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi Consumable, Non-Consumable, serta Auto-Renewable Subscription secara benar di App Store Connect.</p>
  <h4>Poin bahasan</h4><p>Penempatan Subscription Group dan peringkat level (upgrade/downgrade/crossgrade); syarat Paid Apps Agreement aktif; pelokalan nama tampilan dan deskripsi; unggah screenshot review.</p>
  <h4>Definisi &amp; notasi</h4><p>Subscription Group adalah kumpulan produk langganan terkait di App Store Connect yang mencegah pengguna membeli dua tingkat akses bertabrakan secara bersamaan (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi: (1) pastikan perjanjian Paid Apps dan info pajak/bank berstatus aktif; (2) buat ID produk unik; (3) tentukan harga dasar dan ketersediaan wilayah; (4) lampirkan screenshot peninjauan yang jelas; (5) tautkan ke versi aplikasi perdana.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah gim menjual paket VIP Perak dan VIP Emas dalam satu Subscription Group, pengguna yang naik dari Perak ke Emas otomatis mendapat penyesuaian prorata tanpa penagihan ganda. Latihan: susun tabel tiga tier langganan dalam satu grup beserta tingkat prioritasnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendaftaran awal Apple Developer Program berbayar.</p>
  <h4>Keterkaitan</h4><p>Menunjang desain katalog pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membuat produk IAP tanpa melengkapi data perbankan sehingga SDK mengembalikan daftar produk kosong saat diuji.</p>
  </details>
  <details>
  <summary><h3>C. App Store Server API dan Validasi Backend</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi status kepemilikan dan riwayat transaksi langsung dari server Apple secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan backend gim dengan App Store Server API menggunakan autentikasi kunci privat ES256.</p>
  <h4>Poin bahasan</h4><p>Penggunaan transactionId untuk memeriksa transaksi terkini; verifikasi rantai sertifikat JWS di server; penanganan permintaan konsumsi (Send Consumption Information) untuk sengketa refund.</p>
  <h4>Definisi &amp; notasi</h4><p>App Store Server API adalah REST API resmi Apple yang memungkinkan backend pengembang mengaudit status langganan dan riwayat transaksi pemain (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi server: (1) terima JWS atau transactionId dari klien iOS; (2) autentikasi ke Apple dengan JWT bertanda tangan ES256; (3) validasi originalTransactionId dan idempotensi hadiah; (4) simpan status langganan terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gim lintas platform iOS dan Android, menyimpan originalTransactionId dan mengikatnya ke akun pengguna internal mencegah pemain menggandakan klaim hadiah saat berpindah ponsel. Latihan: rancang skema tabel SQL sederhana berisi lima kolom untuk menyimpan transaksi Apple dan Google.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur microservices atau load balancer.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan prosedur verifikasi server Google Play pada subbab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan kunci privat .p8 App Store Connect di repositori kode publik atau di dalam paket aplikasi klien.</p>
  </details>
  <details>
  <summary><h3>D. App Store Server Notifications V2</h3></summary>
  <p><strong>Catatan:</strong> Menangani peristiwa perubahan siklus hidup langganan dan refund iOS secara real-time.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi endpoint HTTPS dan memetakan tipe notifikasi V2 seperti DID_RENEW, DID_FAIL_TO_RENEW, dan REFUND.</p>
  <h4>Poin bahasan</h4><p>Pengaturan URL produksi dan sandbox di App Store Connect; tipe notifikasi utama (SUBSCRIBED, DID_RENEW, EXPIRED, GRACE_PERIOD_EXPIRED, REFUND); verifikasi tanda tangan JWS payload notifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>App Store Server Notifications V2 adalah layanan webhook resmi Apple yang mengirim pemberitahuan perubahan status transaksi bertanda tangan JWS ke server pengembang (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) daftarkan URL HTTPS ber-TLS valid di App Store Connect; (2) verifikasi tanda tangan signedPayload; (3) proses sesuai notificationType secara idempoten; (4) kembalikan kode status HTTP 200.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika notifikasi REFUND diterima dari Apple, server backend dapat mencabut mata uang atau menandai saldo negatif secara adil tanpa mengganggu pemain jujur lainnya. Latihan: petakan empat notificationType ke tindakan pembaruan status VIP di server.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen sertifikat TLS infrastruktur server.</p>
  <h4>Keterkaitan</h4><p>Melengkapi mekanisme RTDN Android pada subbab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan notifikasi REVOKE dan REFUND sehingga akun yang sudah menerima pengembalian dana tetap menikmati item premium.</p>
  </details>
  <details>
  <summary><h3>E. StoreKit Testing di Xcode dan Lingkungan Sandbox</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat siklus pengujian transaksi iOS dari simulasi lokal hingga perangkat uji fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan berkas konfigurasi .storekit di Xcode dan akun Sandbox Apple untuk menguji skenario lengkap.</p>
  <h4>Poin bahasan</h4><p>Penggunaan Transaction Manager di Xcode untuk simulasi refund, expired, dan gagal bayar; pengujian kecepatan perpanjangan Sandbox (misal 1 bulan menjadi 5 menit); penanganan tombol Restore Purchases.</p>
  <h4>Definisi &amp; notasi</h4><p>StoreKit Testing in Xcode adalah lingkungan uji lokal terintegrasi yang mensimulasikan transaksi App Store tanpa koneksi ke server App Store Connect (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengujian berjenjang: (1) uji logika UI dan transaksi cepat memakai berkas Products.storekit lokal di Simulator; (2) nonaktifkan konfigurasi lokal lalu uji lewat akun Sandbox pada perangkat fisik; (3) verifikasi webhook server menggunakan URL sandbox.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian Sandbox wajib memverifikasi skenario Ask to Buy (persetujuan orang tua) yang menunda transaksi sebelum disetujui sehingga status tertunda tertangani dengan rapi. Latihan: susun urutan pengujian dari lokal Xcode hingga TestFlight.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peninjauan grafis ikon aplikasi atau tangkapan layar ASO (Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menutup blok integrasi teknis store sebelum beralih ke ekonomi global dan pajak pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengujian akhir hanya dengan konfigurasi .storekit lokal tanpa pernah menguji integrasi nyata lewat TestFlight/Sandbox.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Struktur Biaya Store, Pajak, dan Harga Regional Global</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aturan komisi resmi Google Play dan Apple App Store, pajak penjualan lintas negara, serta penentuan harga berdasarkan daya beli regional.</p>
  <details>
  <summary><h3>A. Skema Komisi Google Play dan Program Biaya 15%</h3></summary>
  <p><strong>Catatan:</strong> Memahami tarif layanan resmi Google Play serta persyaratan pendaftaran kelompok akun untuk biaya lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan perhitungan pendapatan bersih berdasarkan tarif 15% (1 juta USD pertama) dan tarif standar serta langganan.</p>
  <h4>Poin bahasan</h4><p>Tarif 15% untuk 1 juta USD pendapatan tahunan pertama bagi pengembang terdaftar di Account Group; tarif 30% untuk kelebihan di atas ambang tersebut; tarif 15% untuk langganan perpanjangan otomatis; pemahaman pembaruan struktur biaya layanan dan biaya billing di pasar tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Account Group adalah pengelompokan resmi akun pengembang utama dan akun terafiliasi (ADA) di Google Play Console untuk menghitung agregat ambang 1 juta USD (Google Play Help, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus perhitungan bertingkat: Komisi Total = (min(P, 1.000.000) x 0,15) + (max(P - 1.000.000, 0) x 0,30), dengan P adalah pendapatan pascapajak tahunan dalam USD.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah studio dengan dua akun terafiliasi yang masing-masing meraih USD 600.000 wajib menggabungkannya ke satu Account Group (total USD 1.200.000): komisi total adalah (15% x USD 1.000.000) + (30% x USD 200.000) = USD 150.000 + USD 60.000 = USD 210.000, menyisakan pendapatan bersih USD 990.000. Latihan: hitung total komisi dan pendapatan bersih untuk tiga akun terafiliasi masing-masing USD 500.000 (total USD 1.500.000).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penagihan eksternal khusus di luar cakupan umum panduan store.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar unit ekonomi pada subbab 1.F dan menjadi pembanding dengan Apple pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mendaftarkan Account Group di Play Console sehingga seluruh pendapatan tetap dipotong tarif penuh 30%.</p>
  </details>
  <details>
  <summary><h3>B. Apple App Store Small Business Program dan Tarif Komisi</h3></summary>
  <p><strong>Catatan:</strong> Memahami syarat kelayakan dan aturan perhitungan hasil bersih untuk program usaha kecil Apple.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kelayakan pengembang dalam App Store Small Business Program serta memahami dampak melewati ambang 1 juta USD.</p>
  <h4>Poin bahasan</h4><p>Komisi 15% untuk aplikasi berbayar dan IAP bagi pengembang dengan total proceeds hingga 1 juta USD pada tahun kalender sebelumnya; kewajiban deklarasi Associated Developer Accounts; mekanisme transisi ke tarif standar bila melampaui ambang.</p>
  <h4>Definisi &amp; notasi</h4><p>Proceeds adalah jumlah penjualan bersih setelah dikurangi komisi Apple, pajak tertentu, dan penyesuaian refund yang dilaporkan pada App Store Connect (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pendaftaran: (1) tinjau total proceeds 12 bulan fiskal terakhir pada laporan finansial App Store Connect; (2) daftarkan seluruh Associated Developer Accounts; (3) setujui Schedule 2 Paid Apps Agreement terbaru; (4) pantau status persetujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika total proceeds gabungan seorang pengembang tahun lalu adalah USD 850.000, maka tahun ini ia berhak atas komisi 15%; namun bila tahun berjalan proceeds melonjak melewati USD 1.000.000 menjadi USD 1.150.000, maka transaksi berikutnya dikenai tarif standar 30% hingga akhir tahun kalender. Latihan: jelaskan perbedaan basis perhitungan ambang USD 1 juta antara Google Play dan Apple App Store.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup program mitra berita, video, atau mini app khusus Apple.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan finansial utama bersama subbab A sebelum membahas pajak pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira ambang 1 juta USD dihitung terpisah per aplikasi padahal dihitung secara gabungan lintas seluruh akun terafiliasi.</p>
  </details>
  <details>
  <summary><h3>C. Pajak Digital, PPN, dan Withholding Tax Lintas Negara</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemotongan pajak tidak langsung (VAT/GST/PPN) yang memengaruhi selisih harga etalase dan penerimaan bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan model harga inklusif pajak versus eksklusif pajak serta dampak perjanjian penghindaran pajak berganda.</p>
  <h4>Poin bahasan</h4><p>Perbedaan harga etalase Amerika Serikat (belum termasuk sales tax negara bagian) dibanding Eropa dan Indonesia (sudah termasuk PPN/VAT); peran formulir W-8BEN/W-8BEN-E untuk pengembang non-AS; rekonsiliasi laporan pembayaran bulanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Withholding tax adalah pemotongan pajak di muka oleh negara sumber transaksi atas pembayaran royalti atau pendapatan digital ke entitas luar negeri (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan pajak: (1) pastikan profil pajak pengembang di kedua konsol berstatus terverifikasi; (2) periksa tarif PPN per negara di tabel laporan bulanan; (3) gunakan angka proceeds setelah pajak dalam model proyeksi LTV.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah paket dijual seharga Rp100.000 di wilayah ber-PPN 11%, dasar pengenaan pajak sebelum komisi toko adalah sekitar Rp90.090, bukan Rp100.000 penuh. Latihan: hitung perkiraan penerimaan bersih pasca-PPN 11% dan komisi 15% dari harga jual tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak merupakan nasihat pajak resmi; selalu konsultasikan kepatuhan pajak perusahaan dengan konsultan pajak terdaftar.</p>
  <h4>Keterkaitan</h4><p>Menentukan input pendapatan bersih yang akurat bagi perhitungan LTV dan ROAS pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ROI kampanye iklan langsung dari harga bruto etalase tanpa mengurangi PPN dan komisi toko terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Harga Regional dan Purchasing Power Parity</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan titik harga barang virtual agar selaras dengan daya beli lokal tanpa memicu arbitrase ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks harga lokal berbasis paritas daya beli (PPP) untuk negara tier-1, tier-2, dan pasar berkembang.</p>
  <h4>Poin bahasan</h4><p>Konversi harga otomatis toko versus penyesuaian manual berbasis PPP; indeks harga Big Mac atau rata-rata ARPU regional; batas bawah agar harga tidak turun drastis dan merusak nilai mata uang global pada gim multipemain.</p>
  <h4>Definisi &amp; notasi</h4><p>Purchasing Power Parity (PPP) adalah pendekatan penetapan harga yang menyesuaikan nominal mata uang lokal sesuai tingkat daya beli relatif penduduk negara tujuan (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan harga regional: (1) gunakan harga dasar USD sebagai patokan; (2) terapkan koefisien 100% di tier-1 (AS, Jepang, Jerman); (3) uji penurunan 30% sampai 50% untuk pasar berkembang pada gim pemain tunggal; (4) pantau rasio VPN/arbitrase pada gim kompetitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Paket kosmetik USD 9,99 di AS dapat lebih efektif jika disesuaikan menjadi sekitar Rp75.000 sampai Rp99.000 di Indonesia untuk gim single-player, asalkan tidak ada fitur perdagangan item antarwilayah. Latihan: rancang usulan koefisien harga regional untuk empat negara target.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fluktuasi nilai tukar mata uang harian pasar valas.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan optimasi uji harga pada Bab 16 dan kampanye UA global Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan harga sangat murah di satu negara pada gim multipemain lintas server sehingga memicu penyalahgunaan VPN oleh pemain tier-1.</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi Laporan Finansial dan Arus Kas Studio</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pencatatan arus kas bulanan akibat jeda pencairan dana (payout lag) dari Google Play dan App Store.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan jadwal pencairan dana, ambang minimum pembayaran, dan pencadangan refund dalam laporan kas studio.</p>
  <h4>Poin bahasan</h4><p>Jeda pembayaran 30 sampai 45 hari pascaakhir bulan; selisih mata uang pencairan dan biaya transfer bank; penyisihan cadangan biaya server dan UA agar arus kas tidak defisit.</p>
  <h4>Definisi &amp; notasi</h4><p>Payout lag adalah selisih waktu antara tanggal transaksi pemain di toko dengan tanggal dana bersih masuk ke rekening bank pengembang (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur rekonsiliasi bulanan: (1) unduh laporan penjualan mentah CSV/TSV dari kedua konsol; (2) pisahkan penjualan kotor, pajak, komisi, dan refund; (3) cocokkan total estimasi proceeds dengan mutasi rekening bank masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Studio yang mengeluarkan anggaran UA USD 20.000 pada awal bulan harus menyiapkan kas kerja untuk menutup biaya minimal 45 hari sebelum hasil pendapatan toko bulan tersebut cair. Latihan: susun tabel simulasi arus kas 3 bulan sederhana dengan asumsi payout lag 45 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan standar akuntansi formal (PSAK/IFRS) perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek finansial toko sebelum masuk ke kepatuhan privasi pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membelanjakan seluruh pendapatan estimasi harian di dasbor analitik untuk kampanye iklan sebelum pencairan dana aktual tiba.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kepatuhan Privasi, ATT, GDPR, dan Kebijakan Keluarga</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kewajiban hukum dan teknis perlindungan data pengguna mobile yang memengaruhi pelacakan iklan, analitik, dan monetisasi anak.</p>
  <details>
  <summary><h3>A. App Tracking Transparency (ATT) dan Privacy Manifests iOS</h3></summary>
  <p><strong>Catatan:</strong> Memahami aturan izin pelacakan lintas aplikasi di iOS dan deklarasi alasan akses API pihak ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan alur ATTrackingManager, teks NSUserTrackingUsageDescription, dan Privacy Nutrition Labels dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Pemanggilan ATTrackingManager.requestTrackingAuthorization(); penjelasan manfaat yang jujur tanpa memaksa hadiah imbalan atas izin; penyusunan PrivacyInfo.xcprivacy untuk SDK analitik dan iklan pihak ketiga.</p>
  <h4>Definisi &amp; notasi</h4><p>App Tracking Transparency (ATT) adalah kerangka kerja privasi iOS yang mewajibkan izin eksplisit pengguna sebelum mengakses IDFA untuk pelacakan lintas aplikasi (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kepatuhan iOS: (1) audit seluruh SDK iklan dan analitik terkait pengumpulan data; (2) perbarui Privacy Nutrition Labels di App Store Connect; (3) sertakan berkas privacy manifest; (4) tampilkan dialog ATT setelah layar penjelasan netral tanpa janji hadiah.</p>
  <h4>Contoh &amp; latihan</h4><p>Apple melarang keras pemberian bonus koin atau pemblokiran fitur gim bagi pemain yang menekan Ask App Not to Track pada dialog ATT (Apple Developer, 2026). Latihan: tulis teks NSUserTrackingUsageDescription singkat dalam Bahasa Indonesia yang jujur dan sesuai kebijakan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi SKAdNetwork/AdAttributionKit mendalam (dibahas pada Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat wajib peluncuran iOS dan memengaruhi atribusi iklan berbayar.</p>
  <h4>Kesalahan umum</h4><p>Memunculkan dialog ATT otomatis di detik pertama sebelum layar utama termuat atau menjanjikan imbalan virtual bagi pengguna yang menyetujui.</p>
  </details>
  <details>
  <summary><h3>B. GDPR, Consent Management Platform (CMP), dan Persetujuan Eropa</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi kewajiban persetujuan pemrosesan data pribadi untuk pemain di wilayah EEA, Inggris, dan yurisdiksi serupa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan CMP bersertifikat IAB TCF guna mengelola opsi iklan personalisasi dan non-personalisasi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan CMP resmi (seperti Google User Messaging Platform); penyimpanan status persetujuan pengguna; opsi penarikan kembali persetujuan di menu pengaturan gim; fallback ke iklan kontekstual bila pengguna menolak.</p>
  <h4>Definisi &amp; notasi</h4><p>CMP (Consent Management Platform) adalah modul antarmuka resmi yang mengumpulkan, menyimpan, dan meneruskan pilihan privasi pengguna ke jaringan iklan (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) deteksi wilayah regulasi pengguna melalui SDK CMP; (2) tampilkan formulir persetujuan sebelum inisialisasi iklan personalisasi; (3) sediakan tombol Pengaturan Privasi di menu gim; (4) teruskan sinyal persetujuan ke mediator iklan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemain yang menolak iklan berbasis minat tetap boleh menerima iklan kontekstual yang sesuai genre gim tanpa mengurangi akses permainan inti. Latihan: gambar alur keputusan inisialisasi SDK iklan setelah respons CMP diterima.</p>
  <h4>Batas Cakupan</h4><p>Tidak merupakan nasihat hukum GDPR resmi.</p>
  <h4>Keterkaitan</h4><p>Berdampingan dengan kepatuhan ATT pada subbab A dan aturan keamanan anak pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menginisialisasi SDK iklan sebelum pengguna di Eropa menyelesaikan pilihan pada dialog CMP.</p>
  </details>
  <details>
  <summary><h3>C. COPPA, Kebijakan Keluarga Google Play, dan Monetisasi Anak</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pemain anak-anak dari pengumpulan data terlarang, iklan tak pantas, dan transaksi berisiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penandaan usia yang akurat (age screen) dan mematuhi Google Play Families Policy serta batas iklan anak.</p>
  <h4>Poin bahasan</h4><p>Perbedaan aplikasi khusus anak versus audiens campuran (mixed audience); larangan pelacakan IDFA/AAID pada sesi anak; penggunaan SDK iklan bersertifikasi keluarga; persetujuan orang tua (parental gate).</p>
  <h4>Definisi &amp; notasi</h4><p>Parental gate adalah mekanisme verifikasi sederhana yang mencegah anak kecil tanpa sengaja menekan tombol pembelian atau membuka tautan eksternal toko (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keamanan anak: (1) terapkan neutral age screen tanpa mengarahkan jawaban; (2) nonaktifkan iklan tertarget dan pelacakan pihak ketiga jika usia tergolong anak; (3) pasang parental gate sebelum membuka toko IAP atau tautan kebijakan web.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gim keluarga ber-audience campuran, pertanyaan angka sederhana seperti 14 + 27 harus dilewati sebelum akses ke tautan eksternal atau pengaturan pembelian aktif. Latihan: daftarkan empat batasan iklan saat gim menandai pengguna di bawah usia 13 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas verifikasi identitas resmi berbasis KTP atau paspor.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan kontrol kualitas kreatif iklan pada subbab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menandai rating gim Semua Umur (Everyone) padahal masih memicu SDK iklan tertarget pihak ketiga tanpa saringan usia.</p>
  </details>
  <details>
  <summary><h3>D. Formulir Data Safety Google Play dan Hak Hapus Akun</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keselarasan antara pernyataan transparansi data di toko dengan aktivitas teknis kode aplikasi dan SDK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi formulir Data Safety Google Play dan menyediakan alur penghapusan akun serta data pengguna yang mudah.</p>
  <h4>Poin bahasan</h4><p>Inventarisasi jenis data yang dikumpulkan (ID perangkat, riwayat pembelian, log crash); deklarasi enkripsi transit; penyediaan menu hapus akun langsung dalam gim serta tautan web eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Data Safety adalah bagian resmi di halaman Google Play yang merangkum bagaimana aplikasi mengumpulkan, membagikan, dan mengamankan data pengguna (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengisian: (1) daftarkan seluruh SDK pihak ketiga pada berkas build; (2) rujuk dokumentasi Data Safety resmi masing-masing vendor SDK; (3) cocokkan deklarasi dengan aktivitas jaringan sebenarnya; (4) uji tautan penghapusan akun sebelum rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan umum terjadi saat pengembang mengaku tidak mengumpulkan data sama sekali sementara SDK mediasi iklan sebenarnya mengirim ID iklan untuk pelaporan performa. Latihan: susun daftar inventarisasi data empat kolom untuk gim dengan analitik dan iklan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keamanan enkripsi perangkat keras tingkat kernel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan kepatuhan toko sebelum pemeriksaan penipuan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyediakan tombol hapus akun yang hanya menghapus data lokal perangkat tanpa menghapus catatan akun pada server backend.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kepatuhan Privasi Pra-Rilis Lintas Toko</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh syarat privasi iOS dan Android ke dalam satu gerbang audit internal sebelum pengiriman build.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji penolakan izin dan memvalidasi tautan kebijakan privasi aktif guna mencegah penolakan ulasan toko.</p>
  <h4>Poin bahasan</h4><p>Pengujian jalur penolakan ATT dan CMP; verifikasi URL kebijakan privasi HTTPS dapat diakses publik; pengecekan izin AndroidManifest/Info.plist yang tidak diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-flight compliance check adalah pemeriksaan terstruktur terhadap metadata toko, izin OS, dan perilaku jaringan aplikasi sebelum tombol kirim review ditekan (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) instal build bersih di perangkat uji; (2) tolak seluruh izin opsional dan pastikan gim tetap berjalan normal; (3) periksa log HTTP agar tidak ada pengiriman ID iklan sebelum izin diberikan; (4) dokumentasikan hasil audit.</p>
  <h4>Contoh &amp; latihan</h4><p>Meminta izin lokasi presisi atau akses kontak pada gim puzzle offline hampir pasti berujung pada penolakan review di Google Play maupun App Store. Latihan: buat checklist audit privasi delapan butir untuk rilis pembaruan bulanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit keamanan penetrasi aplikasi perbankan.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup kepatuhan privasi dan jembatan menuju audit penipuan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyalin teks kebijakan privasi templat generik yang tidak menyebut penggunaan penyedia iklan atau layanan analitik yang nyata dipakai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pencegahan Penipuan Pembayaran, Refund, dan Keamanan Transaksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melindungi pendapatan game mobile dari manipulasi pembelian sisi klien, penyalahgunaan pengembalian dana, serta serangan eksploitasi ekonomi.</p>
  <details>
  <summary><h3>A. Ancaman Manipulasi Transaksi Sisi Klien</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola kecurangan IAP umum seperti receipt palsu, modifikasi APK, dan eksploitasi replay attack.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip zero-trust terhadap perangkat klien dengan memindahkan seluruh otorisasi pemberian item ke server.</p>
  <h4>Poin bahasan</h4><p>Risiko aplikasi bypass billing pada Android yang di-root; replay attack menggunakan token pembelian lama; modifikasi nilai harga lokal di memori perangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Replay attack adalah upaya jahat mengirim ulang bukti transaksi yang sah dan sudah dipakai sebelumnya untuk memperoleh barang virtual berulang kali (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pertahanan: (1) larang pemberian hadiah langsung dari klien tanpa konfirmasi server; (2) simpan daftar unik orderId/purchaseToken yang sudah diproses; (3) tolak setiap permintaan dengan token yang sudah pernah berstatus diklaim.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika server hanya memeriksa keaslian tanda tangan token tanpa mengecek apakah token tersebut sudah pernah dipakai oleh akun lain, satu transaksi USD 0,99 dapat diduplikasi ratusan kali. Latihan: jelaskan dua celah keamanan utama bila validasi transaksi hanya diletakkan di kode klien.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik anti-cheat grafis seperti aimbot atau wallhack.</p>
  <h4>Keterkaitan</h4><p>Menguatkan implementasi teknis Bab 8 dan Bab 9 dengan lapisan keamanan operasional.</p>
  <h4>Kesalahan umum</h4><p>Menganggap obfuscation kode klien saja sudah cukup untuk menggantikan verifikasi server backend.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Idempotensi dan Kunci Unik Transaksi</h3></summary>
  <p><strong>Catatan:</strong> Menjamin satu transaksi sah hanya memberikan hadiah tepat satu kali meskipun jaringan seluler terputus-putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme idempotensi berbasis basis data transaksi atomik untuk menangani percobaan ulang (retry) klien.</p>
  <h4>Poin bahasan</h4><p>Penggunaan unique constraint pada kolom transaction_id; status siklus item (pending, verified, granted); penanganan kasus timeout jaringan saat proses klaim berlangsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Idempotensi adalah sifat operasi server di mana pemanggilan ulang dengan identitas transaksi yang sama tetap menghasilkan kondisi akhir yang identik tanpa duplikasi hadiah (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur atomik: (1) mulai transaksi basis data; (2) sisipkan purchaseToken dengan unique index; (3) jika gagal karena duplikat, kembalikan status item sudah diberikan; (4) jika baru, tambahkan saldo mata uang dan komit bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain menekan tombol beli di kereta bawah tanah dan sinyal putus tepat setelah pembayaran berhasil, percobaan ulang otomatis saat sinyal kembali akan aman karena unique index mencegah pemberian permata ganda. Latihan: tuliskan pseudokode alur empat langkah pengecekan idempotensi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas administrasi klaster basis data terdistribusi.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan penanganan gangguan koneksi pada Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengecek keberadaan token di memori sementara (cache) yang terhapus saat server dimulai ulang.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Refund, Chargeback, dan Kebijakan Pencabutan Item</h3></summary>
  <p><strong>Catatan:</strong> Menyikapi pengembalian dana secara adil sambil mencegah penyalahgunaan refund berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun alur otomatis pencabutan saldo/item saat menerima sinyal REFUND dari Google Play Voided Purchases API atau Apple Notifications.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan Google Play Voided Purchases API untuk audit harian; penanganan notifikasi Apple REFUND; opsi pemotongan saldo mata uang (clawback) atau penangguhan sementara akun pelaku refund berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Voided Purchases API adalah antarmuka resmi Google Play yang mengembalikan daftar transaksi yang dibatalkan, dikembalikan dananya, atau mengalami chargeback (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penanganan refund: (1) tarik daftar transaksi batal secara berkala atau lewat webhook; (2) tandai transaksi di basis data internal; (3) bila item belum terpakai, tarik kembali; bila sudah terpakai, terapkan kebijakan saldo minus dan beri notifikasi sopan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan membedakan pemain yang salah klik satu kali dari akun yang mengajukan refund 15 kali dalam seminggu, studio dapat menjaga kepuasan pengguna sambil menutup celah kerugian. Latihan: susun matriks kebijakan respons untuk 1x refund, 2–3x refund, dan di atas 5x refund.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses sengketa hukum dengan bank penerbit kartu.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke metrik keuangan bersih pada Bab 10 dan RTDN/Notifications Bab 8–9.</p>
  <h4>Kesalahan umum</h4><p>Membekukan akun secara permanen tanpa pesan penjelasan bagi pemain jujur yang mengalami pembatalan transaksi tidak sengaja oleh bank.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Anomali Ekonomi dan Eksploitasi Duplikasi</h3></summary>
  <p><strong>Catatan:</strong> Memantau lonjakan saldo mata uang abnormal guna mendeteksi bug atau kecurangan sebelum menyebar luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan peringatan dini (alert) atas pertumbuhan saldo permata ekstrem per pengguna per hari.</p>
  <h4>Poin bahasan</h4><p>Batas kewajaran perolehan harian (velocity check); pemisahan log audit mata uang (ledger append-only); prosedur darurat pembekuan sementara fitur perdagangan atau penukaran hadiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Ledger mata uang adalah buku besar pencatatan setiap perubahan tambah dan kurang saldo pemain beserta sumber kejadiannya yang tidak boleh diubah mundur (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur deteksi: (1) catat setiap mutasi saldo beserta alasan dan ID sumber; (2) jalankan kueri harian pencari akun dengan perolehan melebihi 3x batas teoretis maksimum; (3) tinjau manual sebelum mengambil tindakan korektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika maksimum permata gratis yang mungkin diraih pemain aktif dalam sehari adalah 150 permata, munculnya lima akun yang meraih 50.000 permata tanpa catatan IAP menjadi sinyal kuat adanya celah eksploitasi. Latihan: rancang tiga aturan peringatan dini untuk audit saldo harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengembangan sistem pembelajaran mesin pendeteksi penipuan tingkat enterprise.</p>
  <h4>Keterkaitan</h4><p>Mendukung keutuhan data ekonomi yang dirancang pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hanya angka saldo akhir pemain tanpa riwayat mutasi sehingga mustahil menelusuri sumber bug duplikasi.</p>
  </details>
  <details>
  <summary><h3>E. Dukungan Pelanggan Terkait Transaksi Bermasalah</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur bantuan cepat dan transparan bagi pemain yang mengalami kegagalan penerimaan barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun SOP layanan pelanggan untuk memverifikasi bukti struk resmi dan memberikan kompensasi manual secara aman.</p>
  <h4>Poin bahasan</h4><p>Formulir pelaporan berisi nomor pesanan (GPA.xxxx di Google Play atau receipt ID di Apple); larangan meminta kata sandi atau data kartu penuh; audit internal pemberian item manual oleh staf CS.</p>
  <h4>Definisi &amp; notasi</h4><p>Order ID Google Play (format GPA.xxxx-xxxx-xxxx-xxxxx) adalah nomor referensi pesanan unik pada email tanda terima pengguna yang memudahkan pelacakan transaksi (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur layanan pelanggan: (1) minta ID pengguna dalam gim dan nomor pesanan resmi toko; (2) periksa status pada konsol toko atau server internal; (3) jika pembayaran sukses namun gagal masuk, kirim item via sistem kotak surat server beserta catatan alasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Respons bantuan cepat dalam kurang dari 24 jam atas kendala transaksi sering mengubah potensi ulasan bintang satu menjadi testimoni positif bintang lima. Latihan: tulis templat balasan sopan bagi pemain yang mengeluhkan transaksi tertunda (pending).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaturan perangkat lunak helpdesk tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional toko sebelum masuk ke pengukuran analitik pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan mata uang kompensasi tanpa memeriksa apakah transaksi pada konsol toko berstatus batal atau masih tertunda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Analitik Retensi, Corong Konversi, dan Metrik Pendapatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah instrumen pengukuran data game mobile mulai dari pelacakan event, analisis retensi kohort, hingga pemantauan pendapatan harian.</p>
  <details>
  <summary><h3>A. Skema Pelacakan Event dan Taksonomi Analitik Gim</h3></summary>
  <p><strong>Catatan:</strong> Merancang penamaan kejadian (event tracking) yang konsisten agar data mudah diolah lintas platform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dokumen tracking plan minimal untuk memantau progres tutorial, ekonomi, iklan, dan transaksi IAP.</p>
  <h4>Poin bahasan</h4><p>Konvensi penamaan kata_kerja_objek; daftar event inti (first_open, tutorial_step, level_complete, ad_impression, iap_purchase); parameter wajib seperti mata uang, jumlah, dan posisi penempatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tracking plan adalah dokumen spesifikasi baku berisi daftar nama event, pemicu, dan properti data yang disepakati tim produk dan insinyur sebelum implementasi (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) mulai dari pertanyaan bisnis utama; (2) definisikan 15 sampai 25 event prioritas awal; (3) tentukan tipe data setiap parameter; (4) validasi pengiriman event melalui mode debug sebelum rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Event iap_purchase idealnya menyertakan parameter sku_id, price_usd, currency_code, placement_id, dan is_first_purchase sehingga sumber transaksi terukur akurat. Latihan: tulis spesifikasi lima event inti untuk gim teka-teki santai.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbandingan vendor cloud data warehouse tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi data untuk seluruh metrik Bab 13 dan perhitungan LTV Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menamai event secara acak oleh masing-masing pemrogram (misal buy_item di iOS dan purchaseComplete di Android) sehingga laporan sulit digabung.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Retensi Kohort dan Identifikasi Titik Churn</h3></summary>
  <p><strong>Catatan:</strong> Membaca tabel retensi berdasarkan hari instalasi guna memisahkan masalah produk awal dari penurunan jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun dan menafsirkan matriks retensi klasik (D1, D3, D7, D14, D30) serta kurva rolling retention.</p>
  <h4>Poin bahasan</h4><p>Perbedaan klasik retention versus rolling retention; pembacaan penurunan tajam di antara D1 dan D7; segmentasi retensi berdasarkan versi rilis, negara, dan saluran akuisisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Classic retention mengukur persentase pemain baru dari suatu kohort yang kembali membuka aplikasi tepat pada hari ke-N setelah instalasi (Ovans, 2023; Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan kohort: (1) kelompokkan pemain sesuai tanggal instalasi; (2) hitung rasio pengguna aktif pada tiap kolom hari ke-N; (3) bandingkan antarbaris kohort pascapembaruan fitur; (4) pastikan ukuran sampel cukup sebelum menarik kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika retensi D1 stabil di 42% tetapi D7 anjlok ke 8%, masalah utama biasanya terletak pada kurangnya variasi konten menengah atau iklan terlalu agresif setelah hari kedua. Latihan: identifikasi dugaan penyebab bila retensi D1 turun dari 40% ke 30% setelah pembaruan UI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model prediksi machine learning churn.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas retensi dengan pendapatan berulang pada Bab 5 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melihat hanya angka rata-rata DAU total sehingga menutupi fakta bahwa pemain lama terus pergi sementara iklan terus mendatangkan pemain baru.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Corong (Funnel) Tutorial dan Toko Dalam Gim</h3></summary>
  <p><strong>Catatan:</strong> Menemukan titik hambatan spesifik tempat pemain berhenti sebelum menyelesaikan pembelian atau tutorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur rasio konversi tiap langkah mulai dari membuka layar toko hingga konfirmasi pembayaran berhasil.</p>
  <h4>Poin bahasan</h4><p>Corong tutorial (FTUE funnel); corong pembelian (shop_open -&gt; item_click -&gt; checkout_start -&gt; purchase_success); identifikasi langkah dengan tingkat gugur (drop-off) tertinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Funnel analysis adalah teknik pengukuran urutan langkah berurutan untuk menemukan persentase pengguna yang berhasil melaju atau berhenti di tiap tahap (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit corong: (1) hitung rasio kelulusan antartahap berurutan; (2) periksa jika penurunan tajam terjadi di antara checkout_start dan purchase_success (indikasi masalah harga atau galat SDK); (3) perbaiki hambatan terbesar lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dari 1.000 pemain yang mengetuk beli hanya 400 yang sukses menyelesaikan pembayaran, maka rasio penyelesaian checkout hanya 40,0% (tingkat gugur 60,0%), sehingga perlu diperiksa apakah muncul error billing, harga lokal terlalu mahal, atau lambatnya koneksi server. Latihan: hitung rasio konversi tiap tahap untuk corong 4 langkah ilustratif (5.000 -> 1.200 -> 600 -> 300).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas heatmaps rekaman layar penuh.</p>
  <h4>Keterkaitan</h4><p>Membantu memilih hipotesis eksperimen A/B pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung menurunkan harga produk padahal akar masalah gugurnya pembeli adalah tombol checkout macet di perangkat Android tertentu.</p>
  </details>
  <details>
  <summary><h3>D. Metrik Monetisasi Harian: ARPDAU, ARPPU, CVR, dan Payer Share</h3></summary>
  <p><strong>Catatan:</strong> Memantau kesehatan finansial harian melalui serangkaian indikator ringkas yang saling melengkapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi penyebab kenaikan atau penurunan pendapatan harian lewat dekomposisi ARPDAU menjadi komponen iklan dan IAP.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi ARPDAU = IAP ARPDAU + Ad ARPDAU; pemantauan rasio pembeli baru versus pembeli ulang (repeat payer); pembedaan lonjakan sementara akibat acara LiveOps dengan tren organik.</p>
  <h4>Definisi &amp; notasi</h4><p>Repeat payer rate adalah persentase pembeli yang melakukan lebih dari satu kali transaksi dalam rentang waktu analisis (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis harian: (1) pecah penurunan ARPDAU apakah berasal dari sisi iklan (eCPM/tayangan) atau IAP (CVR/ARPPU); (2) periksa perubahan negara dominan pada trafik UA; (3) bandingkan dengan rata-rata bergerak 7 hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila pendapatan harian turun 15% sementara DAU stabil, pemeriksaan dekomposisi menunjukkan apakah pemain menonton lebih sedikit iklan atau konversi starter pack yang melemah. Latihan: buat kerangka diagnosis untuk kasus CVR naik tetapi ARPPU turun tajam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas laporan arus kas tahunan akuntansi (sudah dibahas pada Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menggunakan fondasi numerik dari subbab 1.F untuk keputusan operasional.</p>
  <h4>Kesalahan umum</h4><p>Berfokus menaikkan ARPPU lewat paket super mahal hingga jumlah pembeli total menyusut drastis.</p>
  </details>
  <details>
  <summary><h3>E. Desain Dasbor Pemantauan dan Peringatan Dini Anomali</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan metrik kunci dalam satu tampilan ringkas agar tim dapat mengambil keputusan cepat setiap pagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur dasbor harian (daily health check) dan peringatan otomatis untuk crash, pendapatan, serta iklan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan dasbor eksekutif (5–7 KPI utama) dan dasbor teknis (error SDK, latensi billing); penetapan ambang batas anomali otomatis; kebiasaan tinjauan mingguan lintas tim.</p>
  <h4>Definisi &amp; notasi</h4><p>Daily health dashboard adalah panel pantau ringkas yang menampilkan indikator vital aplikasi terbaru untuk mendeteksi anomali teknis atau bisnis lebih awal (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) tempatkan DAU, retensi D1/D7, ARPDAU, eCPM, dan crash-free rate di baris teratas; (2) tampilkan pembanding 7 hari sebelumnya; (3) aktifkan notifikasi jika crash-free rate turun di bawah 99,0% atau pembelian turun di atas 30%.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan mendadak pembelian iOS setelah rilis pembaruan versi biasanya terdeteksi dalam 2 jam jika dasbor menampilkan grafik transaksi terpisah berdasarkan versi aplikasi dan OS. Latihan: rancang tata letak satu halaman dasbor berisi enam kartu metrik prioritas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman alat BI tertentu secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung data harian menuju perhitungan LTV dan akuisisi pengguna pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 40 grafik berbeda dalam satu layar dasbor sehingga tim mengabaikan sinyal masalah paling penting.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Nilai Seumur Hidup (LTV), Akuisisi Pengguna, dan ROAS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penghitungan nilai pemain jangka panjang agar anggaran pemasaran berbayar (User Acquisition) dapat tumbuh secara menguntungkan.</p>
  <details>
  <summary><h3>A. Pemodelan LTV dari Kurva Retensi dan ARPDAU</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan total pendapatan bersih yang dihasilkan satu pemain sejak instalasi hingga berhenti bermain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung LTV kumulatif D30, D90, dan D180 dengan mengintegrasikan kurva retensi bersama ARPDAU bersih.</p>
  <h4>Poin bahasan</h4><p>LTV kotor versus LTV bersih (setelah komisi store dan pajak); pendekatan sederhana berbasis perkalian retensi kumulatif; pencocokan proyeksi model dengan data kohort aktual seiring waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>LTV (Lifetime Value) adalah estimasi total nilai pendapatan bersih yang disumbangkan rata-rata satu pengguna selama masa aktifnya di dalam gim (Seufert, 2014; Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi praktis: (1) susun data kumulatif pendapatan bersih per instalasi pada hari ke-1, ke-7, ke-30, ke-90; (2) pisahkan perhitungan per OS dan negara utama; (3) validasi proyeksi model dengan membandingkan prediksi D90 terhadap kohort lama yang sudah matang.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengetahui LTV bersih D90 sebesar USD 2,40 untuk kohort AS memberi batas atas objektif untuk biaya per instalasi yang boleh dibayarkan tim pemasaran. Latihan: jelaskan mengapa penggunaan LTV kotor tanpa potongan komisi store berbahaya bagi anggaran iklan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan regresi statistik tingkat lanjut di luar pendekatan kurva kohort dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi patokan utama sebelum mengukur ROAS dan masa balik modal pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data seluruh negara menjadi satu angka LTV global sehingga kampanye berbayar di pasar ber-ARPDAU rendah mengalami kerugian.</p>
  </details>
  <details>
  <summary><h3>B. Unit Ekonomi UA: CPI, ROAS, dan Payback Period</h3></summary>
  <p><strong>Catatan:</strong> Menilai efektivitas kampanye iklan akuisisi pengguna melalui perbandingan biaya tarik pemain terhadap hasil pendapatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ROAS D30/D90 dan menentukan target masa balik modal (payback window) yang sesuai kapasitas kas.</p>
  <h4>Poin bahasan</h4><p>Definisi CPI (Cost Per Install), ROAS (Return On Ad Spend), dan payback period; hubungan antara rasio LTV/CPI dengan margin keuntungan; perbedaan batas risiko studio bermodal besar dan studio kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>ROAS adalah persentase pendapatan bersih kohort iklan terhadap total biaya iklan yang dikeluarkan untuk mengakuisisi kohort tersebut (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti: ROAS D(N) = (LTV Bersih D(N) / CPI) x 100%. Verifikasi numerik: dengan CPI USD 1,50, LTV bersih D30 USD 1,80 menghasilkan ROAS D30 = 120,0%, dan LTV bersih D90 USD 2,40 menghasilkan ROAS D90 = 160,0%.</p>
  <h4>Contoh &amp; latihan</h4><p>Studio dengan kas terbatas umumnya menargetkan titik impas (ROAS 100%) lebih cepat misalnya di D30, sedangkan penerbit besar dapat bersabar hingga D180 atau D360. Latihan: hitung ROAS D30 dan D90 bila CPI naik menjadi USD 2,00 dengan nilai LTV tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengelolaan bid harian di konsol Google Ads atau Meta Ads secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kalkulasi pendapatan bersih dari Bab 10 dan analitik kohort Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan anggaran iklan secara agresif berdasarkan klik murah (CPI rendah) tanpa memverifikasi kualitas retensi dan ROAS kohortnya.</p>
  </details>
  <details>
  <summary><h3>C. Atribusi Pasca-ATT: SKAdNetwork dan AdAttributionKit</h3></summary>
  <p><strong>Catatan:</strong> Memahami keterbatasan atribusi tingkat pengguna di iOS dan cara membaca hasil kampanye secara agregat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan skema conversion value yang mencerminkan sinyal pendapatan awal pada hari pertama bermain.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan privasi IDFA pasca-ATT; konsep nilai konversi 0–63 pada SKAdNetwork/AdAttributionKit; keterlambatan laporan agregat (postback delay); pemodelan atribusi probabilistik yang patuh kebijakan.</p>
  <h4>Definisi &amp; notasi</h4><p>AdAttributionKit/SKAdNetwork adalah kerangka atribusi menjaga privasi resmi Apple untuk memvalidasi instalasi iklan tanpa membagikan identitas perangkat individu (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi skema: (1) petakan sinyal awal paling prediktif dalam 24 jam pertama (misal selesai tutorial, tonton 3 iklan, beli starter pack); (2) alokasikan bucket conversion value; (3) pantau konsistensi tren bersama total pendapatan organik.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena hanya terdapat rentang bit terbatas pada jendela awal, tim memetakan rentang pendapatan kumulatif misalnya USD 0, USD 0,01–2, USD 2–5, hingga di atas USD 20 agar algoritma kampanye dapat belajar optimal. Latihan: rancang pemetaan 6 bucket sinyal bernilai untuk gim hybrid-casual.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik fingerprinting ilegal yang melanggar aturan Apple App Store.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan aturan ATT yang dibahas pada subbab 11.A.</p>
  <h4>Kesalahan umum</h4><p>Menunggu laporan atribusi per pengguna secara instan di iOS sebagaimana era sebelum iOS 14.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Kreatif Iklan UA dan Keterkaitan dengan Toko</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan janji visual pada video iklan promosi dengan gameplay aktual dan halaman toko aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji variasi hook 3 detik pertama, playable ad, dan konsistensi visual untuk menekan CPI sekaligus menjaga retensi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan iklan video, playable ad, dan user-generated content; bahaya iklan menyesatkan (misleading ads) yang memang menekan CPI namun menghancurkan retensi D1 dan reputasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Creative fatigue adalah penurunan rasio klik (CTR) dan kenaikan CPI akibat audiens target sudah terlalu sering melihat materi iklan yang sama (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eksperimen kreatif: (1) uji tiga konsep hook pembuka berbeda dengan anggaran setara; (2) ukur tidak hanya CTR/CPI tetapi juga retensi D1 dan ROAS D7; (3) siapkan jadwal rotasi aset kreatif baru setiap dua hingga empat minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Video iklan yang menampilkan teka-teki berbeda total dari isi gim aslinya dapat menghasilkan unduhan murah, namun memicu penghapusan aplikasi di menit pertama dan keluhan massal di ulasan. Latihan: tuliskan dua ide konsep kreatif jujur yang langsung menonjolkan core loop gim.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik penyuntingan video perangkat lunak eksternal.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan perolehan pengguna dengan optimasi halaman toko (ASO) pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan materi kreatif semata dari murahnya biaya instalasi tanpa melihat tingkat konversi pascainstalasi.</p>
  </details>
  <details>
  <summary><h3>E. Skalabilitas Anggaran Berbayar dan Efisiensi Organik</h3></summary>
  <p><strong>Catatan:</strong> Memahami efek halo (organic uplift) saat kampanye berbayar mengangkat peringkat gim di tangga toko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tahapan peningkatan anggaran (scaling) bertahap sambil memantau kejenuhan pasar dan tren blended ROAS.</p>
  <h4>Poin bahasan</h4><p>Rasio unduhan berbayar versus organik (K-factor dan viralitas); konsep blended ROAS (total pendapatan dibagi total belanja iklan); bahaya menaikkan anggaran harian sekaligus terlalu drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Blended ROAS membandingkan seluruh pendapatan bersih gim (organik ditambah berbayar) terhadap total pengeluaran akuisisi pengguna pada periode yang sama (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur scaling: (1) validasi ROI positif pada anggaran uji kecil; (2) naikkan anggaran 20% sampai 30% tiap beberapa hari agar algoritma tidak reset fase belajar; (3) evaluasi blended ROAS secara mingguan agar pengeluaran tidak melampaui margin sehat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan belanja UA USD 10.000 yang menghasilkan pendapatan berbayar USD 9.000 ditambah pendapatan organik efek halo USD 5.000 (total USD 14.000 bersih), maka blended ROAS = (14.000 / 10.000) x 100% = 140,0%; efek halo peringkat toko inilah yang kerap menjaga profitabilitas keseluruhan kampanye. Latihan: hitung blended ROAS jika total pendapatan bersih USD 18.000 dan belanja UA USD 12.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembiayaan modal ventura atau utang pemasaran.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup manajemen akuisisi sebelum masuk ke LiveOps pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melipatgandakan anggaran iklan sepuluh kali lipat dalam semalam tanpa kesiapan stok kreatif dan kapasitas server backend.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: LiveOps, Kalender Acara, dan Pengelolaan Penawaran Dinamis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengoperasian gim berkelanjutan (game as a service) melalui kalender acara, penawaran terarah, dan komunikasi langsung dengan pemain.</p>
  <details>
  <summary><h3>A. Arsitektur Kalender LiveOps Mingguan dan Musiman</h3></summary>
  <p><strong>Catatan:</strong> Membangun ritme operasional yang membuat gim selalu terasa segar tanpa membakar habis kapasitas tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kalender acara berulang (harian, mingguan, bulanan, dan musiman) dengan sumber daya templat yang dapat dipakai ulang.</p>
  <h4>Poin bahasan</h4><p>Ritme acara pendek akhir pekan (weekend sprint), acara besar bulanan, dan tema hari raya global; pembuatan templat acara otomatis dari konfigurasi server; pencegahan kelelahan pemain (event fatigue).</p>
  <h4>Definisi &amp; notasi</h4><p>LiveOps (Live Operations) adalah pengelolaan pembaruan konten, acara berbatas waktu, penawaran toko, dan penyesuaian keseimbangan yang dijalankan terus-menerus setelah peluncuran (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perencanaan: (1) kunci kalender acara minimal 60 hari ke depan; (2) bagi acara ke tiga skala (ringan, sedang, besar); (3) gunakan aset templat yang sudah teruji untuk acara mingguan; (4) sisakan hari jeda tenang antaracara besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyandingkan turnamen akhir pekan berdurasi 48 jam dengan tema musim bulanan menjaga stabilitas DAU tanpa mengharuskan pembaruan biner aplikasi setiap minggu. Latihan: susun draf kalender acara 4 minggu yang berisi kombinasi acara harian, mingguan, dan puncak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan aset seni 3D tematik.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan retensi menengah dan pendapatan berulang yang dirancang pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyelenggarakan lima acara besar tumpang tindih di waktu bersamaan sehingga layar lobi dipenuhi ikon dan pemain bingung menentukan prioritas.</p>
  </details>
  <details>
  <summary><h3>B. Penawaran Terpersonalisasi dan Kontekstual</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan paket toko yang relevan dengan kebutuhan pemain saat itu berdasarkan progres dan riwayat belanja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan pemicu (trigger) dan masa jeda (cooldown) agar penawaran terasa membantu alih-alih mengganggu.</p>
  <h4>Poin bahasan</h4><p>Penawaran pascakemenangan bos atau gagal level; penyesuaian ukuran paket terhadap riwayat belanja sebelumnya (price anchoring); pembatasan maksimum 1–2 pop-up promosi per hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Contextual offer adalah penawaran toko sementara yang dimunculkan hanya ketika pemain mencapai momen spesifik yang relevan dengan item tersebut (Seufert, 2014; Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan pemicu: (1) pilih momen kebutuhan tinggi (misal kekurangan sedikit koin peningkatan); (2) pastikan paket berisi item yang langsung menyelesaikan kebutuhan itu; (3) batasi kemunculan maksimal satu kali per 24 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain sudah 3 kali gagal pada babak yang sama, menawarkan bundel kecil berisi item bantuan dan 50 permata jauh lebih relevan ketimbang menampilkan paket dekorasi halaman utama. Latihan: tentukan tiga pemicu kontekstual beserta aturan cooldown masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem rekomendasi kecerdasan buatan skala besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi segmen perilaku belanja pada Bab 2 dan katalog IAP Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengulangi penawaran yang sama terus-menerus setiap kali pemain kembali ke lobi utama hingga mereka merasa terganggu dan menutup gim.</p>
  </details>
  <details>
  <summary><h3>C. Promosi Hari Raya, Flash Sale, dan Acara Kolaborasi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan momentum belanja musiman global secara terencana tanpa merusak persepsi harga normal jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas frekuensi diskon agar pemain tidak selalu menunda pembelian hanya untuk menunggu promo besar.</p>
  <h4>Poin bahasan</h4><p>Momen kunci global (Tahun Baru, Imlek, Ramadan/Lebaran, Halloween, Black Friday); perbedaan diskon langsung versus bonus nilai tambah (misal 2x bonus permata); penciptaan nilai eksklusif musiman.</p>
  <h4>Definisi &amp; notasi</h4><p>Bonus value promotion adalah promosi yang mempertahankan harga nominal tetap namun menambahkan kuantitas item bonus guna menjaga persepsi nilai dasar katalog (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur promosi: (1) batasi diskon besar ekstrem maksimal 3 sampai 4 kali setahun; (2) utamakan bonus item ekstra dibandingkan pemangkasan harga mentah; (3) siapkan pengumuman dalam gim 24 jam sebelum acara berakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Menawarkan paket USD 9,99 dengan bonus 30% permata saat akhir tahun menjaga jangkar harga USD 9,99 tetap utuh pada hari biasa di bulan berikutnya. Latihan: bedakan dampak jangka panjang pemotongan harga 50% dibandingkan penambahan item kosmetik eksklusif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi lisensi merek kolaborasi besar.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan stabilitas anchor pricing pada subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menggelar flash sale 70% setiap akhir pekan sehingga tidak ada lagi pemain yang bersedia membeli dengan harga normal.</p>
  </details>
  <details>
  <summary><h3>D. Notifikasi Push, Kotak Masuk Gim, dan Re-engagement</h3></summary>
  <p><strong>Catatan:</strong> Membawa kembali pemain yang absen secara sopan melalui pengingat kontekstual yang memberi manfaat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jadwal notifikasi push opt-in, batasan jam tenang lokal, serta segmentasi pesan pemain tidak aktif.</p>
  <h4>Poin bahasan</h4><p>Pesan transaksional/manfaat (energi penuh, peti siap dibuka, acara dimulai); penyesuaian zona waktu lokal agar tidak mengganggu jam tidur; opsi mematikan kategori notifikasi di menu gim.</p>
  <h4>Definisi &amp; notasi</h4><p>Re-engagement adalah upaya sistematis menarik kembali pemain yang berhenti login beberapa hari melalui pesan bernilai tambah seperti hadiah masuk kembali (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur komunikasi sopan: (1) batasi maksimum 1–2 push per hari; (2) hormati jam istirahat 22.00 sampai 08.00 waktu lokal pengguna; (3) ukur tingkat klik sekaligus tingkat penghapusan aplikasi pasca-push.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesan yang menyebut progres nyata seperti Peti Emas Anda sudah siap dibuka mencatat rasio klik lebih sehat daripada kalimat umum Ayo main lagi sekarang. Latihan: buat tiga variasi teks push notification bermanfaat untuk pemain yang absen 3 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kampanye email pemasaran eksternal.</p>
  <h4>Keterkaitan</h4><p>Mendukung retensi D7/D30 yang diukur pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan lima notifikasi push promosi dalam satu hari sehingga pengguna mematikan izin notifikasi atau mencopot gim.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Pasca-Acara (Post-Mortem) LiveOps</h3></summary>
  <p><strong>Catatan:</strong> Mengubah setiap acara LiveOps menjadi pembelajaran terukur untuk perbaikan siklus bulan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan evaluasi singkat yang membandingkan proyeksi terhadap realisasi partisipasi, retensi, dan pendapatan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan KPI minggu acara terhadap minggu dasar (baseline); identifikasi kanibalisasi penjualan toko reguler; rangkuman kendala teknis dan umpan balik komunitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Event uplift adalah selisih kenaikan pendapatan atau aktivitas harian selama periode acara dibandingkan garis dasar periode normal sebelumnya (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur post-mortem: (1) tunggu 3 hari setelah acara selesai untuk mengecek tren pasca-acara; (2) hitung uplift bersih ARPDAU dan DAU; (3) periksa apakah terjadi penurunan belanja tajam sesudahnya (hangover effect); (4) arsipkan temuan untuk tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika acara diskon menaikkan pendapatan 40% selama akhir pekan namun menurunkan pendapatan 25% pada minggu berikutnya, uplift bersih sebenarnya jauh lebih kecil dari angka puncak harian. Latihan: sebutkan empat metrik wajib dalam laporan post-mortem acara bulanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas retrospektif rekayasa perangkat lunak umum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil operasional ke pengujian hipotesis formal pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya merayakan lonjakan pendapatan di hari puncak acara tanpa mengevaluasi dampaknya pada minggu-minggu sesudahnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian A/B, Eksperimen Harga, dan Evaluasi Statistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali tim dengan metode eksperimen terkontrol agar perubahan harga, tata letak toko, dan frekuensi iklan didasarkan pada bukti, bukan tebakan.</p>
  <details>
  <summary><h3>A. Merancang Hipotesis dan Desain Eksperimen A/B</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pengujian satu variabel utama dengan metrik keberhasilan dan metrik pengaman yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kelompok kontrol dan perlakuan secara acak stabil serta menghindari perubahan ganda secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Struktur hipotesis terukur; metrik primer (misal CVR atau ARPDAU) dan guardrail metric (retensi D7, crash rate, ulasan); pengacakan berbasis ID pengguna agar pengalaman konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Guardrail metric adalah indikator kesehatan utama (seperti retensi atau stabilitas aplikasi) yang tidak boleh memburuk meskipun metrik pendapatan utama meningkat (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan: (1) nyatakan hipotesis spesifik dan arah dampak yang diharapkan; (2) tetapkan hanya satu perubahan utama antara varian A dan B; (3) kunci alokasi trafik 50/50 berdasarkan hash user_id; (4) tentukan durasi minimum sebelum eksperimen dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hipotesis rapi: Menurunkan harga starter pack dari USD 2,99 menjadi USD 1,99 akan meningkatkan konversi pembeli pertama minimal 15% tanpa menurunkan ARPDAU D14. Latihan: ubah pernyataan kabur Coba ubah toko agar lebih laku menjadi hipotesis uji A/B terstruktur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian multivariat kompleks dengan puluhan cabang sekaligus.</p>
  <h4>Keterkaitan</h4><p>Menggunakan infrastruktur konfigurasi jarak jauh dari subbab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah harga sekaligus ikon dan hadiah dalam satu varian eksperimen sehingga mustahil mengetahui faktor mana yang memicu perubahan.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Kenaikan Relatif, Sampel, dan Durasi Uji</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penarikan kesimpulan dini dari sampel kecil atau fluktuasi hari kerja versus akhir pekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih persentase poin (pp), kenaikan relatif, serta merencanakan durasi uji minimal 7–14 hari penuh.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kenaikan absolut (percentage points) dan relatif (percent lift); peran ukuran sampel terhadap deteksi efek kecil; pengaruh siklus mingguan pemain.</p>
  <h4>Definisi &amp; notasi</h4><p>Statistical power adalah peluang sebuah eksperimen mampu mendeteksi perubahan nyata apabila perbedaan tersebut memang benar-benar ada di populasi (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi numerik kenaikan konversi: pergeseran konversi pembeli dari 2,5% menjadi 3,0% merupakan kenaikan absolut +0,50 poin persentase (pp) dan kenaikan relatif ((3,0 - 2,5) / 2,5) x 100% = +20,0%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika trafik harian toko hanya 500 pemain baru, perbedaan konversi kecil 0,5 pp tidak akan signifikan secara statistik dalam 2 hari; eksperimen wajib berjalan cukup lama untuk menampung siklus penuh mingguan. Latihan: hitung kenaikan absolut dan relatif bila opt-in rate iklan naik dari 40% menjadi 46%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan mata kuliah inferensi statistika formal.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan evaluasi eksperimen harga pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pengujian pada hari kedua hanya karena grafik varian B sempat unggul sementara di beberapa jam pertama (peeking problem).</p>
  </details>
  <details>
  <summary><h3>C. Eksperimen Harga Toko dan Frekuensi Iklan secara Aman</h3></summary>
  <p><strong>Catatan:</strong> Menguji titik harga alternatif dan jeda iklan sambil menjaga keadilan bagi basis pemain lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi eksperimen harga hanya pada kohort pemain baru agar pemain veteran tidak melihat harga berbeda untuk barang identik.</p>
  <h4>Poin bahasan</h4><p>Segmentasi eksperimen pemain baru versus veteran; uji elastisitas harga pada starter pack; pengujian cooldown interstitial (90s vs 120s vs 180s) terhadap ARPDAU total dan retensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Elastisitas harga mengukur kepekaan jumlah pembeli dalam merespons perubahan persentase harga produk digital (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji aman: (1) kunci sampel hanya untuk instalasi baru sejak hari eksperimen dimulai; (2) pantau kedua metrik CVR dan ARPDAU secara bersamaan; (3) pastikan harga yang ditampilkan di UI selalu sesuai SKU aktif dari SDK toko.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika penurunan harga starter pack menaikkan jumlah pembeli tetapi total pendapatan per 1.000 pemain justru turun karena margin per unit menipis, maka harga lebih tinggi tetap lebih optimal. Latihan: jelaskan dua alasan mengapa uji harga sebaiknya tidak dilakukan acak pada komunitas guild lama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penetapan harga dinamis diskriminatif yang melanggar kebijakan toko.</p>
  <h4>Keterkaitan</h4><p>Melengkapi optimasi interstitial pada Bab 6 dan harga regional Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan harga USD 1,99 dan USD 4,99 secara acak kepada dua teman yang duduk bersebelahan dan bermain bersama sehingga memicu keluhan ketidakadilan.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Signifikansi, P-Value, dan Risiko Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan hasil pengujian secara jujur tanpa terjebak pada signifikansi semu atau bias konfirmasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai p-value, interval kepercayaan, dan nilai dampak bisnis nyata saat memutuskan peluncuran varian pemenang.</p>
  <h4>Poin bahasan</h4><p>Makna tingkat signifikansi alfa (umumnya 0,05); perbedaan signifikansi statistik versus signifikansi praktis (business impact); pemeriksaan sampel tidak seimbang (sample ratio mismatch / SRM).</p>
  <h4>Definisi &amp; notasi</h4><p>Sample Ratio Mismatch (SRM) adalah kondisi saat proporsi pembagian pengguna aktual antarvarian menyimpang signifikan dari rasio rencana misalnya 50/50 akibat bug pengacakan (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan akhir: (1) verifikasi tidak ada SRM pada pembagian trafik; (2) cek apakah interval kepercayaan perbedaan tidak melintasi nol; (3) pastikan guardrail metric aman; (4) jika hasil netral, pilih varian yang lebih sederhana dipelihara.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah eksperimen yang mencatat peningkatan pendapatan +0,1% dengan signifikansi statistik tetap tidak layak diluncurkan jika menambah kerumitan pemeliharaan kode secara besar-besaran. Latihan: sebutkan tiga hal yang wajib diperiksa sebelum mempromosikan varian B menjadi 100%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode uji Bayesian secara matematis mendalam.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan eksperimen halaman toko ASO pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Meluncurkan varian eksperimen pemenang padahal terdapat indikasi SRM yang menandakan galat pengumpulan data.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Perpustakaan Eksperimen Studio</h3></summary>
  <p><strong>Catatan:</strong> Membangun memori kolektif organisasi agar eksperimen yang pernah gagal tidak diulang kembali tanpa alasan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat ringkasan hipotesis, ukuran sampel, durasi, hasil akhir, dan keputusan di repositori pengetahuan tim.</p>
  <h4>Poin bahasan</h4><p>Format kartu eksperimen satu halaman; pengelompokan hasil menang, kalah, dan netral; tinjauan berkala sebelum memulai eksperimen kuartal baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Experiment repository adalah arsip terpusat seluruh pengujian produk dan monetisasi lengkap beserta bukti data dan konteks pelaksanaannya (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur arsip: (1) catat tanggal mulai-selesai dan versi aplikasi; (2) lampirkan tangkapan layar varian A dan B; (3) tulis angka metrik primer dan guardrail; (4) catat pelajaran utama meski hasilnya tidak signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Melihat bahwa uji peningkatan hadiah koin harian gagal menaikkan D7 dua tahun lalu membantu tim baru segera memfokuskan eksperimen pada variasi tantangan gameplay. Latihan: buat templat ringkas lima kolom untuk catatan eksperimen studio.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen dokumen perusahaan umum.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin berbasis bukti saat memasuki ASO pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya mendokumentasikan eksperimen yang menang dan menghapus catatan eksperimen yang gagal atau netral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: App Store Optimization (ASO) untuk Google Play dan App Store</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah strategi optimasi halaman toko agar gim lebih mudah ditemukan secara organik dan mampu mengonversi pengunjung menjadi penginstal.</p>
  <details>
  <summary><h3>A. Arsitektur Metadata dan Kata Kunci Lintas Toko</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan bidang teks yang diindeks oleh algoritma pencarian Google Play dan Apple App Store.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoptimasi judul, subjudul/deskripsi singkat, kolom keyword iOS, serta deskripsi panjang Android tanpa keyword stuffing.</p>
  <h4>Poin bahasan</h4><p>Batas karakter judul (30 karakter di kedua toko), subjudul Apple (30 karakter), deskripsi singkat Google Play (80 karakter), serta kolom khusus keywords 100 karakter di App Store Connect.</p>
  <h4>Definisi &amp; notasi</h4><p>ASO (App Store Optimization) adalah serangkaian optimasi metadata, visual, dan reputasi guna meningkatkan visibilitas pencarian organik dan rasio konversi unduhan di toko aplikasi (Seufert, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur riset kata kunci: (1) kumpulkan 30 sampai 50 istilah yang dipakai pemain mencari genre serupa; (2) hindari pengulangan kata antara judul, subjudul, dan keyword field iOS; (3) tulis kalimat deskripsi Android yang alami dan informatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Di App Store Connect, menulis kata puzzle di judul lalu mengulanginya lagi di kolom keywords 100 karakter membuang kuota karakter berharga tanpa manfaat tambahan. Latihan: susun draf judul 30 karakter dan subjudul/short description untuk satu gim strategi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manipulasi instalasi palsu atau bot ulasan yang melanggar ketentuan toko.</p>
  <h4>Keterkaitan</h4><p>Berdampingan erat dengan materi kreatif iklan UA pada subbab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk deretan kata kunci tidak relevan di deskripsi panjang sehingga menurunkan kenyamanan baca pengunjung maupun peringkat konversi.</p>
  </details>
  <details>
  <summary><h3>B. Optimasi Aset Visual: Ikon, Screenshot, dan Video Pratinjau</h3></summary>
  <p><strong>Catatan:</strong> Mendesain tampilan pertama yang langsung menjelaskan genre, atmosfer, dan keunikan gim dalam 3 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang ikon berfokus jelas, urutan tiga screenshot pertama yang kuat, serta video gameplay yang ringkas.</p>
  <h4>Poin bahasan</h4><p>Ikon kontras tinggi tanpa teks kecil; orientasi screenshot potret vs lanskap sesuai perangkat; caption singkat manfaat gameplay di tiap gambar; aturan auto-play video pratinjau tanpa suara awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Conversion Rate Halaman Toko adalah persentase pengunjung yang melihat halaman produk lalu menekan tombol instalasi atau unduh (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain visual: (1) uji keterbacaan ikon pada ukuran kecil di layar beranda ponsel; (2) letakkan aksi inti paling memikat pada 2–3 screenshot pertama; (3) pastikan teks pendukung singkat dan terbaca tanpa memperbesar gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ikon yang hanya menampilkan logo teks nama studio berukuran kecil cenderung kalah klik dibanding ilustrasi karakter atau elemen gameplay ikonik berlatar kontras tinggi. Latihan: rancang urutan cerita untuk lima screenshot utama halaman toko gim Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses ilustrasi perangkat lunak desain grafis.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan eksperimen visual pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memasang cuplikan sinematik tanpa satu pun adegan gameplay asli sehingga pengunjung ragu menekan tombol instal.</p>
  </details>
  <details>
  <summary><h3>C. Store Listing Experiments dan Custom Product Pages</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fitur eksperimen bawaan Google Play dan Apple untuk menguji variasi visual berbasis data nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan Google Play Store Listing Experiments serta Product Page Optimization dan Custom Product Pages di App Store.</p>
  <h4>Poin bahasan</h4><p>Uji A/B ikon dan screenshot resmi di konsol tanpa biaya iklan tambahan; penyesuaian Custom Product Pages (CPP) agar halaman tujuan selaras dengan iklan UA tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Custom Product Page (CPP) adalah varian halaman toko khusus dengan screenshot dan teks tertentu yang dapat ditautkan ke kampanye iklan berbeda (Apple Developer, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eksperimen toko: (1) pilih satu elemen visual yang diuji (misal variasi warna latar ikon); (2) jalankan uji di konsol hingga mencapai tingkat keyakinan statistik memadai; (3) terapkan pemenang untuk trafik organik maupun berbayar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kampanye iklan menonjolkan mode pertarungan bos, mengarahkan klik tersebut ke Custom Product Page yang juga menyoroti tangkapan layar bos meningkatkan konsistensi pesan dan rasio instal. Latihan: usulkan dua variasi CPP untuk kampanye mode cerita versus mode multipemain.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi pelacakan iklan web di luar ekosistem toko.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan prinsip eksperimen A/B dari Bab 16 langsung ke halaman toko.</p>
  <h4>Kesalahan umum</h4><p>Menguji ikon, screenshot, dan deskripsi sekaligus dalam satu eksperimen listing toko sehingga penyebab perubahan sulit diisolasi.</p>
  </details>
  <details>
  <summary><h3>D. Pelokalan Halaman Toko untuk Pasar Non-Inggris</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan bahasa, rujukan budaya, dan screenshot untuk meningkatkan daya tarik di negara sasaran utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprioritaskan pelokalan metadata dan teks screenshot bagi 5 negara dengan rasio konversi atau potensi pendapatan tertinggi.</p>
  <h4>Poin bahasan</h4><p>Terjemahan budaya (culturalization) alih-alih terjemahan mesin harfiah; penyesuaian istilah populer di Jepang, Korea, Jerman, Brasil, dan Indonesia; keselarasan bahasa halaman toko dengan dukungan bahasa dalam gim.</p>
  <h4>Definisi &amp; notasi</h4><p>Culturalization adalah penyesuaian elemen visual, referensi, dan pesan pemasaran agar terasa alami serta menghormati norma pasar lokal (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelokalan bertahap: (1) identifikasi negara non-Inggris penyumbang unduhan terbanyak di konsol; (2) mulai dari lokalisasi judul, deskripsi singkat, dan teks screenshot; (3) pastikan bahasa UI gim juga tersedia agar tidak mengecewakan penginstal.</p>
  <h4>Contoh &amp; latihan</h4><p>Menerjemahkan halaman toko ke bahasa Jepang namun membiarkan isi gim 100% berbahasa Inggris tanpa peringatan dapat memicu lonjakan ulasan buruk di Jepang. Latihan: susun daftar periksa tiga langkah sebelum menambahkan bahasa toko baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penerjemahan penuh seluruh dialog cerita gim.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan strategi harga regional pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan terjemahan mesin mentah tanpa peninjauan penutur asli untuk judul dan slogan utama.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Rating, Ulasan, dan Prompt Review dalam Gim</h3></summary>
  <p><strong>Catatan:</strong> Menjaga reputasi bintang toko tetap tinggi melalui waktu permintaan ulasan yang tepat dan tanggapan aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan API ulasan bawaan OS (In-App Review API dan SKStoreReviewController/RequestReviewAction) pada momen positif.</p>
  <h4>Poin bahasan</h4><p>Penempatan prompt ulasan setelah kemenangan penting, bukan setelah kalah atau gagal transaksi; pembatasan kuota tahunan otomatis dari OS; tanggapan cepat dan sopan pada ulasan keluhan teknis.</p>
  <h4>Definisi &amp; notasi</h4><p>RequestReviewAction/In-App Review API adalah antarmuka resmi toko untuk meminta rating dari pemain langsung di dalam gim tanpa memaksa mereka keluar aplikasi (Apple Developer, 2026; Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur reputasi: (1) picu permintaan ulasan hanya setelah momen pencapaian positif pemain; (2) pantau rata-rata rating tiap versi pembaruan di konsol; (3) balas ulasan bintang 1–2 yang melaporkan bug setelah perbaikan dirilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Memunculkan permintaan rating tepat ketika pemain kalah akibat lag atau setelah gagal pembelian hanya mengundang bintang satu tambahan. Latihan: tentukan dua momen ideal dan dua momen terlarang untuk memicu API permintaan ulasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengizinkan imbalan koin atau hadiah virtual sebagai syarat pemberian bintang lima (review gating).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kesiapan halaman toko sebelum peluncuran lunak dan global pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membuat dialog awal Apakah Anda menyukai gim ini? untuk menyaring pemain yang akan diarahkan ke ulasan toko.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peluncuran Lunak, Operasional Rilis Global, dan Audit Kinerja</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh proses dari tahap uji pasar terbatas (soft launch) hingga rilis global, pemantauan pascarilis, dan audit kesiapan bisnis.</p>
  <details>
  <summary><h3>A. Strategi Soft Launch dan Pemilihan Negara Uji</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi retensi, kestabilan teknis, dan potensi monetisasi sebelum membuka akses ke seluruh dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih negara soft launch dengan profil pasar mendekati tier-1 namun biaya iklan uji lebih terkendali.</p>
  <h4>Poin bahasan</h4><p>Pemilihan wilayah uji umum (misal Kanada, Australia, Filipina, atau Indonesia sesuai target); pembagian fase uji teknis, uji retensi, dan uji monetisasi; ambang batas go/no-go.</p>
  <h4>Definisi &amp; notasi</h4><p>Soft launch adalah peluncuran terbatas di satu atau beberapa wilayah tertentu untuk menguji kinerja teknis, perilaku pemain nyata, serta unit ekonomi sebelum rilis global (Seufert, 2014; Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bertahap: (1) Fase 1 uji teknis (crash-free rate di atas 99,5%); (2) Fase 2 uji retensi (D1 dan D7 mencapai tolok ukur genre); (3) Fase 3 uji monetisasi (validasi IAP, iklan, dan proyeksi LTV dibanding CPI).</p>
  <h4>Contoh &amp; latihan</h4><p>Menguji gim berbahasa Inggris yang ditujukan ke AS pada pasar Filipina memberi biaya CPI rendah untuk mengecek kestabilan server dan retensi awal sebelum membelanjakan anggaran besar di Kanada atau Australia. Latihan: tentukan tiga metrik syarat lulus sebelum berpindah dari fase retensi ke monetisasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup strategi peluncuran fisik gim konsol.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan analitik Bab 13 dan unit ekonomi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memburu pendapatan besar saat soft launch padahal tujuan utamanya adalah menyempurnakan kestabilan dan retensi core loop.</p>
  </details>
  <details>
  <summary><h3>B. Rencana Rollout Bertahap (Staged Rollout) di Google Play dan App Store</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan risiko kerusakan masif saat merilis pembaruan versi ke seluruh basis pemain global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan distribusi persentase bertahap (1%, 5%, 20%, 50%, 100%) disertai titik pemeriksaan stabilitas dan billing.</p>
  <h4>Poin bahasan</h4><p>Penggunaan Staged Rollout di Google Play Console dan Phased Release di App Store Connect; tombol jeda darurat (halt rollout) jika lonjakan crash atau kegagalan IAP terdeteksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Staged rollout adalah teknik pelepasan pembaruan aplikasi ke persentase kecil pengguna terlebih dahulu sebelum dibuka bertahap ke seluruh populasi (Android Developers, 2026).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelepasan aman: (1) rilis 5% lalu pantau 24 jam penuh; (2) periksa crash-free rate, error transaksi billing, dan ulasan terbaru; (3) jika aman, naikkan ke 20%, 50%, lalu 100%; (4) hentikan segera bila terjadi regresi fatal.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila pembaruan SDK billing menimbulkan error pada perangkat OS lawas, penghentian rollout di tahap 5% membatasi dampak kerugian dibandingkan rilis langsung 100% sekaligus. Latihan: buat jadwal pemeriksaan 4 tahap rollout selama 5 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pipeline kompilasi otomatis CI/CD.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan transaksi Bab 8 dan Bab 9 di lingkungan produksi.</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan tombol rilis 100% tepat sebelum akhir pekan panjang ketika tidak ada insinyur yang siaga memantau dasbor.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Rilis Global, Pra-Registrasi, dan Featuring Toko</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fitur pra-pendaftaran dan pengajuan sorotan editorial guna memaksimalkan dorongan unduhan hari pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun proposal pengajuan editorial (featuring) ke tim Google Play dan Apple App Store minimal beberapa minggu sebelum rilis.</p>
  <h4>Poin bahasan</h4><p>Penggunaan Pre-Registration (Android) dan Pre-Order (iOS); penyiapan aset seni khusus untuk banner editorial; penyampaian keunggulan teknis, inovasi desain, atau aksesibilitas dalam formulir pengajuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Featuring adalah penempatan sorotan khusus oleh tim editorial toko aplikasi pada halaman beranda atau tab koleksi yang mendorong lonjakan unduhan organik besar (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengajuan: (1) ajukan formulir featuring resmi 4 hingga 8 minggu sebelum tanggal rilis; (2) jelaskan cerita tim dan fitur unggulan unik (seperti dukungan perangkat lipat atau kontroler); (3) pastikan build rilis stabil dan bebas error.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim editorial lebih tertarik menyoroti gim yang memanfaatkan fitur native OS terbaru secara mulus dan memiliki jadwal pembaruan pascarilis yang terukur. Latihan: susun satu paragraf pitch singkat untuk formulir pengajuan featuring editorial.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin penerimaan featuring karena seluruh keputusan berada pada tim editorial toko.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan halaman toko yang sudah dioptimasi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengajukan permohonan sorotan editorial hanya dua hari sebelum rilis dengan build yang masih memuat bug besar.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa Audit Pra-Rilis Monetisasi dan Toko</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada satu pun celah teknis, finansial, atau kebijakan yang terlewat saat peluncuran global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan verifikasi menyeluruh atas SKU produksi, harga regional, iklan live, privasi, dan tautan dukungan pelanggan.</p>
  <h4>Poin bahasan</h4><p>Pengecekan pemisahan ID iklan uji versus produksi; pengujian 1 transaksi pembelian nyata pascarilis di kedua OS; verifikasi URL kebijakan privasi, syarat layanan, dan kontak dukungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Go-live checklist adalah daftar periksa verifikasi akhir lintas fungsi untuk memastikan seluruh sistem produk dan komersial beroperasi benar pada lingkungan produksi (Ovans, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit akhir: (1) pastikan tidak ada test ad unit ID tersisa di build produksi; (2) pastikan semua produk IAP dan langganan berstatus aktif dan disetujui; (3) uji alur Restore Purchases dan RTDN/Notifications; (4) siapkan kontak darurat tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan klasik yang sangat mahal adalah merilis pembaruan gim global namun lupa mengganti ID iklan pengujian Google AdMob ke ID produksi sehingga ribuan tayangan tidak menghasilkan sepeser pun. Latihan: tulis sepuluh butir checklist pra-rilis wajib studio Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji beban keamanan siber server tingkat korporasi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh bab teknis (Bab 8–12) dan analitik (Bab 13–17).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan satu kali uji pembelian nyata pada build produksi segera setelah gim tersedia untuk umum.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Berkelanjutan dan Keputusan Iterasi atau Sunset</h3></summary>
  <p><strong>Catatan:</strong> Mengambil keputusan strategis berbasis data setelah 90 hari hingga 1 tahun pascarilis global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan tolok ukur objektif untuk memutuskan apakah proyek layak diskalakan, dipelihara ringan, atau dihentikan secara terhormat.</p>
  <h4>Poin bahasan</h4><p>Evaluasi tren ROAS, retensi jangka panjang, dan biaya operasional server; opsi mode pemeliharaan (maintenance mode); prosedur penghentian layanan (sunset) yang komunikatif bagi pemain.</p>
  <h4>Definisi &amp; notasi</h4><p>Sunset procedure adalah penghentian operasional server gim secara terencana, termasuk penutupan IAP lebih awal dan pemberitahuan kepada komunitas agar tidak merugikan pembeli baru (Clark, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan etis bila proyek tidak lagi layak: (1) nonaktifkan seluruh pembelian IAP 30 sampai 60 hari sebelum server dimatikan; (2) beri pengumuman transparan di dalam gim dan media sosial; (3) patuhi kebijakan pengembalian dana berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Keberanian mengalihkan tim dari proyek yang LTV-nya terus di bawah biaya akuisisi menuju prototipe baru menjaga kesehatan finansial studio jangka panjang. Latihan: susun kriteria kuantitatif sederhana untuk keputusan Scale, Maintain, atau Sunset pada hari ke-90 pascarilis.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas likuidasi badan hukum perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan siklus hidup game mobile di Buku 21 sebelum melangkah ke topik lanjutan pada Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tombol pembelian tetap terbuka sampai hari terakhir sebelum server gim dimatikan permanen tanpa pemberitahuan.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Sumber Kunci</h2>
<ul>
<li>Android Developers. (2026). Google Play Billing Library Release Notes &amp; Version Deprecation FAQ. https://developer.android.com/google/play/billing/release-notes ; https://developer.android.com/google/play/billing/deprecation-faq</li>
<li>Apple Developer. (2026). StoreKit Framework, App Store In-App Purchase, and Implementing a Store with StoreKit API. https://developer.apple.com/documentation/storekit ; https://developer.apple.com/documentation/storekit/implementing-a-store-in-your-app-using-the-storekit-api</li>
<li>Apple Developer. (2026). App Store Small Business Program. https://developer.apple.com/app-store/small-business-program/</li>
<li>Apple Developer. (2026). App Tracking Transparency &amp; User Privacy and Data Use. https://developer.apple.com/documentation/apptrackingtransparency ; https://developer.apple.com/support/user-privacy-and-data-use/</li>
<li>Clark, O. (2014). Games as a Service: How Free to Play Design Can Make Better Games. Focal Press.</li>
<li>Google Play Help. (2026). Service Fees &amp; 15% Service Fee Tier Terms of Service. https://support.google.com/googleplay/android-developer/answer/112622?hl=en ; https://support.google.com/googleplay/android-developer/answer/10632485?hl=en</li>
<li>Ovans, R. (2023). Game Analytics: Retention and Monetization in Free-to-Play Mobile Games. Thought Pilots.</li>
<li>Seufert, E. B. (2014). Freemium Economics: Leveraging Analytics and User Segmentation to Drive Revenue. Morgan Kaufmann / Elsevier.</li>
</ul>

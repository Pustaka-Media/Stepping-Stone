<h1>Pekerjaan, Batch, atau Aliran: Menata Sistem Produksi</h1>

<h2>Daftar Bab Buku 62</h2>

<p><strong>Batas Cakupan:</strong> Klasifikasi dan istilah dasar jenis produksi berada di Buku 01 (Teknik Produksi dan Manufaktur); buku ini berfokus pada <em>pemilihan sistem dan konsekuensi strategisnya</em>: perbandingan menyeluruh jobbing (<em>make-to-order</em>), batch (<em>make-to-stock</em>), produksi massal (lini aliran diskrit), dan proses kontinu; <em>fixed</em> versus <em>flexible manufacturing</em> (dedicated line vs FMS); pemilihan sistem per produk berbasis volume, variasi, dan siklus hidup melalui Matriks Hayes–Wheelwright; aliran material dan aliran informasi; hukum aliran Little's Law (WIP, throughput, lead time, dan <em>critical WIP</em>); analisis bottleneck serta keseimbangan lini; perbandingan biaya tetap/variabel dan volume titik impas (<em>crossover</em>); produksi seluler U dan transformasi bertahap dari batch ke aliran; sistem hibrida <em>plant-within-a-plant</em> (RRS); kesiapan menuju otomasi penuh; serta contoh industri manufaktur Indonesia. TIDAK membahas penjadwalan detail <em>job shop</em> (milik Buku 07 pada cabang ini), TIDAK membahas desain <em>layout</em> pabrik detail (milik Buku 06 pada cabang ini), serta TIDAK membahas otomasi aliran penuh dan robotika manufaktur (milik Buku 68 pada cabang ini).</p>

<details>
<summary><h2>Bab 1: Mengapa Pemilihan Sistem Produksi Bersifat Strategis</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menegaskan bahwa memilih antara jobbing, batch, massal, atau kontinu adalah keputusan strategis yang mengunci struktur biaya, fleksibilitas, dan WIP pabrik.</p>

  <details>
  <summary><h3>A. Batas Cakupan dengan Buku 01 dan Arsitektur Aliran Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fokus pengambilan keputusan sistem produksi di sini dari definisi dasar jenis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan apa yang menjadi tanggung jawab Buku 62 dan kapan harus merujuk ke Buku 01, 06, 07, atau 68.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 01 memperkenalkan klasifikasi/istilah dasar; Buku 62 membahas <em>konsekuensi pilihan sistem</em> (biaya per unit, WIP, lead time, fleksibilitas, otomasi) dan strategi peralihan; Buku 06 (desain layout detail), Buku 07 (penjadwalan job shop), dan Buku 68 (otomasi aliran penuh).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Production system architecture</em>: rancangan strategis bagaimana manusia, mesin, material, dan informasi diatur untuk menghasilkan keluarga produk tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta rujukan: tetapkan tujuan volume, variasi, dan waktu kirim pelanggan terlebih dahulu sebelum memilih konfigurasi fisik lantai produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel komponen yang awalnya menerima 10 jenis pesanan khusus beralih ke kontrak 100.000 unit/bulan wajib meninjau ulang arsitektur sistemnya, bukan sekadar menambah lembur. Latihan: sebutkan 3 perbedaan fokus antara memilih sistem produksi (Buku 62) dan menjadwalkan urutan kerja mesin (Buku 07).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang glosarium dasar Buku 01 dan tidak menggambar layout detail Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kompas ruang lingkup keseluruhan Bab 2–18. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli mesin baru mahal tanpa mengecek apakah struktur sistem produksi yang dipilih cocok dengan profil permintaan pasar.</p>
  </details>


  <details>
  <summary><h3>B. Trade-Off Utama: Biaya per Unit, Fleksibilitas, Kecepatan, dan WIP</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa tidak ada satu sistem produksi yang unggul mutlak di semua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan empat dimensi kinerja utama lintas sistem produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Efisiensi biaya per unit (meningkat ke arah kontinu); fleksibilitas variasi produk (meningkat ke arah jobbing); lead time dan penumpukan WIP; investasi modal awal (CAPEX).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Competitive priority trade-off</em>: keharusan memilih sasaran utama yang paling bernilai bagi pelanggan karena mengoptimalkan satu dimensi sering mengorbankan dimensi lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji posisi cepat: beri bobot 100% pada (a) Harga murah, (b) Kustomisasi tinggi, (c) Waktu kirim cepat, (d) Keandalan kualitas — sistem yang dipilih harus mendukung prioritas bernilai bobot terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik pakaian seragam massal menang di biaya rendah per potong tetapi lambat melayani pesanan kustom 5 buah; penjahit butik menang di fleksibilitas tetapi biaya per potong jauh lebih tinggi. Latihan: petakan prioritas utama untuk pabrik semen vs bengkel cetakan injeksi kustom.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pemasaran atau penetapan harga jual korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pemetaan Matriks Hayes–Wheelwright di Bab 2. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar pabrik yang sekaligus termurah per unit, paling fleksibel untuk ribuan varian, dan paling rendah investasi awalnya.</p>
  </details>


  <details>
  <summary><h3>C. Hubungan Volume, Variasi, dan Siklus Hidup Produk</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fase pertumbuhan pasar dengan kebutuhan perubahan sistem produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pergeseran posisi produk dari fase pengenalan hingga kedewasaan (<em>maturity</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Volume rendah–variasi tinggi (peluncuran/prototipe → jobbing); volume sedang–variasi sedang (pertumbuhan → batch/seluler); volume tinggi–variasi rendah (dewasa → lini massal/kontinu).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Product-Process alignment</em>: kesesuaian antara tahap siklus hidup produk di pasar dengan jenis proses manufaktur yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi tahunan: hitung rasio volume tahunan per SKU dan jumlah varian aktif; tandai setiap produk yang volumenya naik &gt; 2× atau turun &gt; 50% untuk tinjauan ulang sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perusahaan makanan ringan lokal berawal dari produksi batch dapur rumah; saat 1 varian keripik mendominasi 70% penjualan nasional, varian itu wajib dipisahkan ke lini aliran kontinu tersendiri. Latihan: sebutkan risiko jika sebuah pabrik bertahan di sistem jobbing saat volume pasar melonjak 10× lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peramalan permintaan statistik deret waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung Bab 2 (Matriks Produk–Proses). Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun lini khusus mahal untuk produk yang tren pasarnya masih baru dan belum terbukti bertahan lama.</p>
  </details>


  <details>
  <summary><h3>D. Aliran Material versus Aliran Informasi dalam Sistem Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa kelancaran fisik selalu bergantung pada ketepatan sinyal instruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan alur fisik benda kerja dan alur informasi jadwal/pesanan di keempat jenis sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Pada jobbing: instruksi kerja unik per PO (<em>traveler/routing</em>); pada batch: perintah kerja per lot dan papan jadwal; pada lini massal: <em>takt time</em> dan sinyal tarik (kanban); pada kontinu: sistem kendali terdistribusi (DCS).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Information-material coupling</em>: keselarasan antara waktu pengiriman instruksi kerja dan pergerakan fisik material agar tidak terjadi tunggu atau produksi berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit alur cepat: ikuti satu pesanan dari diterima tim penjualan hingga selesai dikemas; hitung berapa lama barang menunggu informasi (approval, gambar, jadwal) dibanding waktu pemrosesan mesin nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di sebuah bengkel permesinan jobbing, benda kerja hanya berada di mesin CNC 4 jam, tetapi menunggu revisi gambar dan antrean jadwal 5 hari kerja. Latihan: sebutkan 1 sinyal informasi utama yang menggerakkan produksi di lini perakitan mobil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur teknis perangkat lunak ERP/MES.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis waktu tunggu (Little's Law) di Bab 8. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti mesin produksi lebih cepat padahal penghambat utama lead time berasal dari lambatnya aliran informasi surat perintah kerja.</p>
  </details>


  <details>
  <summary><h3>E. Contoh Konteks Industri Indonesia dari Bengkel hingga Kilang</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran nyata empat sistem produksi pada lanskap manufaktur nasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan contoh nyata pabrik di Indonesia ke dalam jobbing, batch, massal, atau kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Jobbing (bengkel pembuat mold/die Cikarang, fabrikasi kapal khusus Batam); Batch (pabrik furnitur ekspor Jepara, farmasi, komponen Tier 2); Massal (perakitan motor/mobil Karawang, elektronik); Kontinu (kilang minyak, pabrik semen, tepung terigu, kertas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Hybrid plant</em>: pabrik nyata yang menggabungkan lebih dari satu sistem (misal komponen dicetak secara batch lalu dirakit pada lini aliran kontinu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji lapangan: perhatikan apakah mesin dikelompokkan per jenis fungsi (bubut berkumpul dengan bubut) atau berjajar mengikuti urutan pembuatan satu produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik komponen otomotif di Bekasi sering menjalankan sistem <em>batch</em> di area stamping (karena cetakan berganti-ganti) dan sistem <em>flow line</em> di area perakitan akhir. Latihan: berikan 2 contoh tambahan industri lokal yang bersifat hibrida.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas data statistik ekonomi makro industri nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab orientasi sebelum membedah Matriks Hayes–Wheelwright di Bab 2. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa seluruh gedung pabrik memakai satu label sistem tunggal padahal departemen pemrosesan dan perakitannya bekerja dengan pola berbeda.</p>
  </details>


</details>


<details>
<summary><h2>Bab 2: Matriks Produk–Proses Hayes dan Wheelwright (1979)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah kerangka klasik Hayes dan Wheelwright sebagai alat diagnosis strategis keselarasan antara produk dan sistem produksi.</p>

  <details>
  <summary><h3>A. Membaca Sumbu Horisontal (Produk) dan Sumbu Vertikal (Proses)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara memplot lini produk perusahaan di dalam matriks 2 dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan portofolio produk ke dalam koordinat volume/standarisasi terhadap struktur aliran proses.</p>
  <h4>Poin bahasan</h4>
  <p>Sumbu atas (Volume rendah &amp; unik → Volume sangat tinggi &amp; komoditas); Sumbu kiri (Job shop → Batch → Assembly line → Continuous flow); makna garis diagonal utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Product-Process Matrix</em>: peta strategis yang diperkenalkan Robert Hayes dan Steven Wheelwright (1979) untuk menyelaraskan siklus hidup produk dengan pilihan proses manufaktur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: (1) daftar semua keluarga produk utama beserta volume tahunan dan jumlah varian; (2) identifikasi struktur aliran aktual tiap produk; (3) plot titik pada matriks untuk melihat apakah berada di diagonal atau melenceng.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produsen minyak goreng curah berada di sudut kanan bawah (volume sangat tinggi, aliran kontinu), sedangkan pembuat mesin industri khusus berada di kiri atas (unik, job shop). Latihan: plot posisi sebuah pabrik percetakan buku digital <em>print-on-demand</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyek konstruksi skala tunggal secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat diagnostik utama untuk Bab 3–6. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan seluruh 50 produk perusahaan sebagai satu titik rata-rata alih-alih memplot setiap keluarga produk secara terpisah.</p>
  </details>


  <details>
  <summary><h3>B. Konsekuensi Berada di Atas Diagonal (Proses Terlalu Fleksibel)</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis pemborosan biaya akibat memakai sistem fleksibel untuk barang standar bervolume tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kerugian finansial ketika produk standar massal masih diproduksi dengan sistem job shop atau batch kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya setup berulang tidak perlu; pemborosan pemindahan material antar-departemen; biaya tenaga kerja terampil tinggi untuk tugas repetitif; hilangnya skala ekonomi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Above-the-diagonal mismatch</em>: kondisi ketika perusahaan membayar biaya fleksibilitas yang sebenarnya tidak lagi dibutuhkan oleh pasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gejala terukur: frekuensi pergantian alat tinggi, ruang WIP sesak, harga jual kalah bersaing dengan kompetitor bervolume besar yang sudah menggunakan lini berdedikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik botol plastik tetap memproduksi 1 SKU air mineral paling laris memakai mesin batch manual yang harus disetel ulang tiap hari, sehingga biaya per botol 20% lebih mahal dibanding pesaing berjalur khusus. Latihan: sebutkan 2 tindakan koreksi bila sebuah produk melenceng ke atas diagonal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis titik impas akuntansi rinci (dibahas di Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tanda bahaya dengan strategi peralihan ke lini aliran di Bab 5. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mempertahankan fleksibilitas tinggi selalu baik meskipun pelanggan hanya meminta 2 jenis produk standar sepanjang tahun.</p>
  </details>


  <details>
  <summary><h3>C. Konsekuensi Berada di Bawah Diagonal (Proses Terlalu Kaku)</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis risiko kehilangan pesanan dan biaya henti akibat mengotomasi terlalu dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahaya memproduksi barang bervariasi tinggi di atas lini kaku berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu ganti model (changeover) sangat panjang; biaya investasi awal (CAPEX) tidak tertutupi volume aktual; pemborosan lembur dan scrap saat berpindah varian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Below-the-diagonal mismatch</em>: jebakan otomasi berlebih ketika sistem kehilangan kelincahan melayani perubahan variasi pasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gejala terukur: utilisasi lini sangat rendah (&lt; 40%), waktu berhenti ganti model lebih lama dari waktu jalan produksi, dan tumpukan stok barang lambat laku akibat dipaksa produksi dalam lot raksasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah perusahaan minuman memasang lini pengisian otomatis berkecepatan 30.000 botol/jam untuk melayani 15 varian rasa musiman bervolume kecil; alhasil 60% jam kerja habis untuk pencucian pipa dan ganti botol. Latihan: sebutkan 2 konsekuensi finansial jika pabrik terlanjur berada di bawah diagonal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keputusan likuidasi aset mesin bekas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan FMS sebagai jalan tengah di Bab 7. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli lini transfer otomatis penuh untuk produk rintisan yang desain dan volumenya masih berubah setiap kuartal.</p>
  </details>


  <details>
  <summary><h3>D. Menghindari Jebakan Menggunakan Satu Sistem untuk Semua Produk</h3></summary>
  <p><strong>Catatan:</strong> Mengenal konsep 'plant-within-a-plant' guna melayani produk pada fase hidup berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pemisahan zona produksi untuk varian volume tinggi (<em>runners</em>) dan varian pesanan khusus (<em>strangers</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Analisis ABC/Pareto SKU (Runners/Repeaters/Strangers); pemisahan gedung atau zona mesin agar pesanan kecil kustom tidak mengacaukan aliran lini cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Plant-within-a-plant (PWP)</em>: strategi membagi satu pabrik fisik menjadi sub-unit operasional berbeda yang masing-masing fokus pada kelompok volume/variasi homogen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemisahan: urutkan SKU berdasarkan volume tahunan → alokasikan ~80% volume stabil (<em>runners</em>) ke lini aliran berdedikasi → arahkan sisa pesanan kecil tak rutin (<em>strangers</em>) ke area jobbing/batch fleksibel terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik komponen listrik menempatkan 3 varian stopkontak terlaris pada lini perakitan khusus berkecepatan tinggi, sementara pesanan warna khusus hotel ditangani terpisah di sel kecil fleksibel. Latihan: sebutkan 2 manfaat langsung memisahkan <em>runners</em> dari <em>strangers</em>.</p>
    <p><strong>Penegasan batas PWP vs RRS:</strong> Subbab ini hanya memperkenalkan konsep <em>Plant-within-a-plant</em> (PWP) pada Matriks Hayes–Wheelwright [S6] sebagai prinsip pemisahan misi produksi. Prosedur kuantitatif klasifikasi <em>Runners–Repeaters–Strangers</em> (RRS) berbasis ambang frekuensi dan volume mingguan dibahas tuntas pada Bab 14B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain arsitektur bangunan pabrik sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani matriks teoritis ke keputusan arsitektur hibrida di Bab 7 &amp; 14. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelipkan pesanan darurat 10 unit kustom ke tengah lini perakitan massal yang sedang mengejar target ribuan unit.</p>
  </details>


  <details>
  <summary><h3>E. Lima Kesalahan Umum Membaca Matriks Hayes–Wheelwright</h3></summary>
  <p><strong>Catatan:</strong> Mendorong penggunaan matriks sebagai alat diskusi strategis yang luwes, bukan dogma kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkritisi keterbatasan matriks klasik ketika berhadapan dengan teknologi manufaktur modern.</p>
  <h4>Poin bahasan</h4>
  <p>Menganggap diagonal sebagai hukum mutlak; mengabaikan posisi produk di fase siklus hidup; over-automating terlalu awal; menerapkan matriks tunggal ke seluruh pabrik; mengabaikan peran otomasi fleksibel (CNC/FMS) yang menggeser batas trade-off.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Diagonal drift</em>: pergeseran bertahap teknologi modern (FMS, cetak 3D industri, SMED) yang memperlebar area operasi efisien di luar garis diagonal sempit 1979.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang: gunakan matriks sebagai <strong>peta pembuka diskusi</strong> bersama tim penjualan dan teknik, lalu lengkapi dengan perhitungan biaya nyata (Bab 10) serta analisis aliran WIP (Bab 8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknologi mesin CNC 5-sumbu dan pengganti palet otomatis kini memungkinkan batch kecil diproduksi dengan biaya per unit mendekati produksi massal tanpa terjebak di atas diagonal. Latihan: jelaskan mengapa diagonal matriks sebaiknya dianggap sebagai kecenderungan, bukan hukum mati.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas historiografi akademik artikel asli 1979 secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kerangka pemetaan strategis sebelum membedah detail keempat sistem di Bab 3–6. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak investasi teknologi fleksibel hanya karena secara kaku mengira produk harus selalu tepat menempel di garis diagonal klasik.</p>
  </details>


</details>


<details>
<summary><h2>Bab 3: Sistem Jobbing (Job Shop / Make-to-Order)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah karakteristik, kekuatan, titik rawan biaya, serta implikasi tenaga kerja dan WIP pada sistem produksi jobbing.</p>

  <details>
  <summary><h3>A. Karakteristik Aliran Acak (Jumbled Flow) dan Tata Letak Proses</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana komponen unik bergerak berpindah-pindah antar-departemen fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi ciri operasional dan pola perpindahan material di lingkungan <em>job shop</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Volume kecil hingga menengah; pesanan unik (<em>make-to-order</em>); mesin dikelompokkan berdasarkan fungsi (bubut, frais, las, gerinda); alur bolak-balik tidak berpola tetap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Jumbled flow</em>: pola pergerakan benda kerja yang tidak seragam karena setiap pesanan memiliki urutan operasi (<em>routing</em>) tersendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji identitas: gambar diagram spaghetti (jejak perjalanan 5 pesanan berbeda di peta lantai). Jika garis-garis saling bersilangan tajam membentuk jaring kusut, sistem tersebut bekerja sebagai job shop.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel pembuat cetakan injeksi (mold maker) memproses inti baja yang harus berpindah dari frais CNC → perlakuan panas → gerinda permukaan → EDM → poles manual dengan rute berbeda untuk tiap desain pelanggan. Latihan: sebutkan 2 industri jasa yang memiliki pola kerja mirip job shop.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma optimasi penjadwalan job shop (milik Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan secara langsung dengan sistem batch di Bab 4. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa tata letak garis lurus tetap pada bengkel pesanan unik sehingga setengah mesin di baris selalu menganggur.</p>
  </details>


  <details>
  <summary><h3>B. Ketergantungan pada Mesin Serbaguna dan Operator Terampil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa struktur biaya variabel job shop didominasi upah keahlian tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis implikasi kebutuhan kompetensi SDM terhadap kapasitas dan biaya job shop.</p>
  <h4>Poin bahasan</h4>
  <p>Mesin serbaguna (CNC machining center, bubut manual, mesin las TIG); operator mampu membaca gambar teknik berbeda tiap hari dan melakukan penyetelan (<em>setup</em>) sendiri; kesulitan merekrut tenaga berpengalaman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>General-purpose equipment</em>: mesin yang dirancang fleksibel untuk mengerjakan berbagai geometri dan ukuran komponen berbeda dengan penyesuaian perkakas ringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur biaya: investasi mesin per jenis lebih rendah daripada lini khusus, tetapi biaya tenaga kerja langsung per unit tinggi karena rasio waktu penyetelan dan pemantauan manual besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator bengkel frais kustom memerlukan keahlian memprogram toolpath baru dan menyetel jig manual setiap kali PO berganti, berbeda dari operator lini massal yang cukup memuat komponen berulang kali. Latihan: jelaskan risiko utama bila seorang operator senior kunci di bengkel job shop mengundurkan diri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurikulum pelatihan vokasi permesinan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis perbandingan biaya per unit di Bab 10. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti operator terampil job shop dengan pekerja tanpa pelatihan demi memangkas gaji sehingga tingkat scrap dan waktu setup melonjak.</p>
  </details>


  <details>
  <summary><h3>C. Mengapa WIP Tinggi dan Lead Time Panjang Menjadi Risiko Bawaan</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap penyebab utama keterlambatan janji pengiriman pada lingkungan MTO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan bagaimana variasi rute dan waktu setup memicu antrean panjang di depan mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Proporsi waktu kerja nilai tambah (sering &lt; 10%) vs waktu antre menunggu giliran mesin (&gt; 80%); penumpukan tumpukan baja di sebelah mesin frais; ketidakpastian janji kirim.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Queue time dominance</em>: fenomena di mana sebagian besar lead time pesanan habis untuk menunggu di belakang pekerjaan lain, bukan saat dipotong mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagnosis cepat: pilih 5 PO yang baru selesai; bandingkan total jam proses mesin aktual di kartu kerja terhadap total hari kalender sejak bahan masuk hingga kirim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu komponen katup khusus membutuhkan waktu mesin total 6 jam, tetapi lead time aktual pelanggan mencapai 18 hari kerja karena mengantre di tiga departemen berbeda. Latihan: sebutkan 2 dampak langsung bila tumpukan PO yang dilepas ke bengkel dibiarkan tanpa batas.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus kuantitatif Little's Law dibahas lengkap di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca pada alasan memilih sistem seluler atau batch terencana. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas lebih banyak surat perintah kerja ke lantai bengkel dengan harapan 'pekerjaan lebih cepat selesai' — padahal justru memperpanjang antrean.</p>
  </details>


  <details>
  <summary><h3>D. Strategi Estimasi Biaya, Penawaran (Quoting), dan Penjadwalan Kasar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana job shop menjaga margin laba saat setiap pesanan memiliki spesifikasi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan komponen utama estimasi harga dan janji kirim pada pesanan unik MTO.</p>
  <h4>Poin bahasan</h4>
  <p>Estimasi jam mesin &amp; jam setup; cadangan risiko desain baru/scrap; perhitungan kapasitas tersedia sebelum menjanjikan tanggal kirim; perbedaan janji berbasis kapasitas nyata vs tebakan penjualan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Job quoting</em>: perhitungan perkiraan biaya bahan, pemesinan, setup, dan risiko untuk menetapkan harga serta tenggat pesanan unik sebelum kontrak ditandatangani.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formula ringkas: $\text{Harga Dasar} = C_{\text{bahan}} + (\text{Jam Mesin} + \text{Jam Setup}) \times \text{Tarif Jam} + C_{\text{subkontrak}} + \text{Margin Risiko}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel CNC yang sering lupa memasukkan jam pemrograman CAM dan uji coba sampel pertama mengalami kerugian pada pesanan 1–2 unit meski mesin terus penuh. Latihan: sebutkan 2 komponen biaya tersembunyi yang wajib masuk saat menghitung penawaran pesanan MTO.</p>
    <p><strong>Contoh terhitung:</strong> Untuk satu poros kustom dengan $C_{\text{bahan}} = \text{Rp500.000}$, waktu mesin $4\,\text{jam}$ dan waktu <em>setup</em> $2\,\text{jam}$ pada tarif $\text{Rp200.000/jam}$, biaya subkontrak perlakuan panas $C_{\text{subkontrak}} = \text{Rp150.000}$, serta margin risiko $10\%$ dari subtotal biaya langsung, diperoleh subtotal $= 500.000 + (4 + 2) \times 200.000 + 150.000 = \text{Rp1.850.000}$ dan margin risiko $= 10\% \times 1.850.000 = \text{Rp185.000}$, sehingga harga dasar penawaran adalah $\mathbf{\text{Rp2.035.000}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail algoritma penjadwalan mesin Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan operasional jobbing dengan analisis biaya Bab 10. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi harga dan janji kirim tetap tanpa menanyakan beban antrean bottleneck yang sedang menumpuk di bengkel.</p>
  </details>


  <details>
  <summary><h3>E. Kapan Jobbing Harus Dipertahankan vs Ditingkatkan ke Batch/Seluler?</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik pemicu kapan bengkel pesanan khusus perlu mulai memisahkan produk berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala pesanan berulang yang sudah layak keluar dari lingkungan jobbing murni.</p>
  <h4>Poin bahasan</h4>
  <p>Pesanan yang dipesan ulang ≥ 4× setahun; volume menembus batas efisien seluler; tekanan harga jual dari pelanggan yang mulai meminta potongan volume.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Graduation trigger</em>: ambang volume atau frekuensi ulang yang menandai sebuah produk siap dipindahkan dari job shop menuju sistem batch atau sel khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: tinjau 10 pesanan terbesar selama 12 bulan terakhir — jika satu keluarga komponen menyumbang &gt; 30% jam kerja bengkel, pertimbangkan kuat membuat sel semi-berdedikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel perkakas mulai memisahkan produksi 3 ukuran baut khusus langganan tetap ke sudut sel mandiri sehingga bengkel utama kembali fokus pada pesanan cetakan unik. Latihan: sebutkan 1 tanda pasar bahwa sebuah produk jobbing mulai memasuki fase kedewasaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembahasan penuh transisi Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 secara mulus menuju sistem Batch di Bab 4. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap melayani pesanan berulang ribuan unit di jalur jobbing acak sehingga kalah harga saat ditender ulang pelanggan.</p>
  </details>


</details>


<details>
<summary><h2>Bab 4: Sistem Batch (Disconnected Line Flow)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas titik tengah paling umum di industri komponen menengah: memproduksi barang serupa secara berulang dalam kelompok lot.</p>

  <details>
  <summary><h3>A. Karakteristik Aliran Terputus (Batch) dan Pengelompokan Pesanan</h3></summary>
  <p><strong>Catatan:</strong> Memahami logika menggabungkan kebutuhan produk sama untuk menekan beban pergantian setelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan operasional utama antara job shop dan sistem produksi batch.</p>
  <h4>Poin bahasan</h4>
  <p>Produk berulang namun bervariasi (<em>make-to-stock</em> atau <em>assemble-to-order</em>); mesin tetap berpola fungsi atau semi-linier; perpindahan dilakukan satu lot/kotak sekaligus setelah seluruh isi lot selesai di satu stasiun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Batch production</em>: metode manufaktur yang memproses sekelompok unit identik bersama-sama sebelum mesin disetel ulang untuk produk berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola ukuran lot: semakin panjang waktu ganti model (<em>setup/changeover time</em>), semakin besar dorongan manajemen untuk memperbesar ukuran batch agar porsi waktu setup per unit mengecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik stamping mencetak 5.000 pcs Braket A selama 1 shift, lalu mengganti cetakan selama 90 menit untuk mencetak 3.000 pcs Braket B; barang dipindah per palet penuh ke stasiun las. Latihan: sebutkan 2 keuntungan efisiensi batch dibanding jobbing.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus EOQ/EPQ persediaan gudang secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran batch dengan ledakan WIP di Bab 8. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan stok barang jadi raksasa berminggu-minggu hanya untuk menutupi lamanya waktu ganti cetakan di mesin.</p>
  </details>


  <details>
  <summary><h3>B. Harga Tersembunyi dari Ukuran Batch Terlalu Besar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak negatif memaksa lot produksi raksasa terhadap kas, gudang, dan deteksi mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konsekuensi ruang, modal kerja, dan risiko cacat massal akibat batch berlebih.</p>
  <h4>Poin bahasan</h4>
  <p>Modal terikat pada WIP dan barang jadi; keterlambatan mendeteksi cacat (5.000 unit terlanjur dicetak salah sebelum stasiun berikutnya sempat mengecek); lead time panjang menunggu seluruh kotak penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Batch transfer delay</em>: waktu tunggu unit pertama yang sudah selesai di sebuah mesin sembari menunggu unit ke-500 selesai diproses sebelum seluruh keranjang boleh pindah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan sederhana: memindahkan kotak berisi 100 unit dibanding kotak 1.000 unit memangkas waktu tunggu antar-stasiun hingga hampir 10× lipat jika jarak pindah singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat sebuah pabrik injeksi plastik mencetak lot bulanan 50.000 tutup botol sekaligus, ditemukan cacat penyusutan 3 hari kemudian sehingga 20.000 unit langsung menjadi limbah. Latihan: sebutkan 3 risiko tersembunyi dari membesarkan ukuran batch tanpa memperpendek waktu setup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik SMED langkah demi langkah secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan kuat untuk mempelajari transisi menuju aliran garis di Bab 5. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur efisiensi operator hanya dari kecepatan potong mesin tanpa peduli apakah output batch tersebut menumpuk berdebu di lorong gudang.</p>
  </details>


  <details>
  <summary><h3>C. Kapan Batch Tetap Menjadi Pilihan Terbaik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga objektivitas bahwa tidak semua pabrik harus berubah menjadi aliran kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kondisi pasar dan teknis di mana produksi batch justru paling rasional dan menguntungkan.</p>
  <h4>Poin bahasan</h4>
  <p>Permintaan berulang namun musiman/menengah; proses memerlukan pembersihan/sterilisasi wajib antar-produk (farmasi, cat, makanan); ketiadaan volume cukup untuk membeli mesin khusus per SKU.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Rational batching</em>: keputusan sengaja mempertahankan sistem batch karena variasi produk dan kebutuhan teknis proses (seperti ketertelusuran lot steril) mewajibkannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan: bila satu SKU hanya memakai &lt; 30% kapasitas satu mesin per minggu, menggabungkannya secara batch di atas mesin berbagi pakai biasanya lebih ekonomis dibanding membeli mesin khusus terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik farmasi wajib memproduksi obat secara batch demi verifikasi ketertelusuran nomor lot, pembersihan ruang steril (line clearance), dan pelepasan QC per lot. Latihan: berikan 2 contoh proses manufaktur selain farmasi yang secara alami tetap ideal dijalankan secara batch.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi CPOB/GMP farmasi secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman seimbang sebelum memasuki sistem produksi massal di Bab 5. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem batch selalu 'ketinggalan zaman' dan harus dihapuskan tanpa memperhitungkan biaya sanitasi atau ketertelusuran lot.</p>
  </details>


  <details>
  <summary><h3>D. Menyeimbangkan Ukuran Batch dengan Perbaikan Changeover</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan satu tuas utama untuk mengecilkan batch tanpa mengorbankan kapasitas mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara waktu ganti model (<em>changeover</em>) dan ukuran batch minimum yang sehat.</p>
  <h4>Poin bahasan</h4>
  <p>Memisahkan kerja eksternal (disiapkan saat mesin jalan) dari kerja internal (saat mesin mati); efek langsung memperpendek waktu ganti model 90 menit → 20 menit terhadap fleksibilitas batch.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Internal vs External setup</em>: pembedaan aktivitas ganti alat yang memaksa mesin berhenti total dari aktivitas persiapan yang dapat dikerjakan lebih dulu saat mesin masih berproduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simulasi kapasitas: jika waktu jalan tersedia 400 menit/shift dan ada 4 kali ganti model @ 60 menit (total 240 menit hilang), kapasitas bersih tinggal 160 menit; memangkas ganti model ke 15 menit membebaskan 180 menit produksi baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel cetak plastik memangkas ganti cetakan dari 2 jam ke 30 menit dengan memanaskan cetakan cadangan di luar mesin terlebih dahulu, memungkinkan pabrik melayani ukuran pesanan 4× lebih kecil tanpa kehilangan output. Latihan: hitung tambahan waktu produksi per hari jika 3 kali setup dipangkas masing-masing 25 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat keras quick-die-change hidrolik rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan efisiensi terhadap lini massal di Bab 5. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memotong ukuran batch menjadi setengahnya tanpa mengurangi waktu setup terlebih dahulu sehingga kapasitas mesin langsung habis terpakai setup.</p>
  </details>


  <details>
  <summary><h3>E. Ringkasan Ciri Kunci Sistem Batch untuk Perbandingan Matriks</h3></summary>
  <p><strong>Catatan:</strong> Memadatkan parameter operasional batch sebagai rujukan bab perbandingan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keunggulan dan batas kinerja batch terhadap jobbing dan assembly line.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi sedang; volume sedang; aliran terputus; WIP tinggi-sedang; ketergantungan keterampilan operator sedang; biaya setup menjadi faktor penentu utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>System profile summary</em>: rangkuman cepat profil kinerja untuk memilih sistem di Bab 13.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi kartu profil 4 baris (Fleksibilitas, Biaya/unit, WIP, Sensitivitas setup) untuk dibandingkan langsung dengan Bab 3, 5, dan 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik komponen Tier 2 Indonesia rata-rata beroperasi pada titik ini — perlu fleksibel melayani beberapa model mobil namun harus menjaga biaya tetap ketat. Latihan: sebutkan 1 masalah operasional terbesar jika sistem batch tidak memiliki aturan ukuran lot yang disiplin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambah perhitungan matematika baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum membahas lini perakitan massal Bab 5. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pencatatan sisa waktu tunggu antar-departemen sehingga lead time batch terlihat singkat di kertas namun lama di kenyataan.</p>
  </details>


</details>


<details>
<summary><h2>Bab 5: Sistem Produksi Massal (Assembly Line / Connected Line Flow)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah karakteristik lini aliran terhubung berkecepatan stabil yang mengoptimalkan volume tinggi dan biaya satuan rendah.</p>

  <details>
  <summary><h3>A. Tata Letak Produk (Product Layout) dan Aliran Berurutan</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana mesin dan stasiun kerja disusun mengikuti urutan pembuatan satu produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tata letak produk (lini) dari tata letak proses (job shop/batch).</p>
  <h4>Poin bahasan</h4>
  <p>Setiap stasiun mengerjakan satu langkah spesifik berulang; produk bergerak lancar melalui konveyor atau pemindahan tangan pendek (<em>one-piece flow</em>); WIP antar-stasiun sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Connected line flow</em>: susunan fisik stasiun kerja yang terhubung berurutan mengikuti tahapan perakitan atau pemesinan sebuah produk standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keseimbangan dasar: pastikan waktu kerja di setiap stasiun berurutan tidak melampaui <em>takt time</em> (laju permintaan pelanggan = waktu kerja tersedia ÷ volume permintaan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika lini perakitan sepeda motor bekerja 450 menit/shift untuk memenuhi permintaan 300 unit/shift, maka <em>takt time</em>-nya adalah $450 / 300 = 1{,}5\,\text{menit/unit}$ (90 detik). Latihan: hitung <em>takt time</em> bila permintaan naik menjadi 450 unit/shift.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penyeimbangan lini COMSOAL/RPW kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur lini dengan penurunan WIP di Bab 8. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh stasiun pengerjaan sangat cepat di sebelah stasiun sangat lambat tanpa batas buffer sehingga barang menumpuk tak terkendali.</p>
  </details>


  <details>
  <summary><h3>B. Efisiensi Biaya Satuan Rendah dan Rentang Kendali Luas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber penghematan dramatis per unit pada produksi massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa biaya per unit pada lini massal bisa jauh di bawah job shop dan batch.</p>
  <h4>Poin bahasan</h4>
  <p>Pembagian kerja terspesialisasi; investasi peralatan khusus terbayar oleh volume sangat besar; waktu pelatihan operator lebih singkat; penjadwalan dan kontrol aliran jauh lebih sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Economies of scale</em>: penurunan biaya tetap rata-rata per unit seiring meningkatnya jumlah output yang diproduksi pada lini berdedikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ilustrasi alokasi biaya tetap: lini senilai Rp10 miliar yang memproduksi 100.000 unit membebankan Rp100.000/unit; jika memproduksi 1.000.000 unit, beban tetap per unit jatuh menjadi hanya Rp10.000/unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: industri perakitan elektronik konsumen dan otomotif sanggup menjual produk rumit dengan harga terjangkau karena seluruh stasiun dirancang bekerja pada irama seragam untuk jutaan unit. Latihan: sebutkan 2 faktor yang membuat kebutuhan keterampilan operator individu pada lini massal lebih terfokus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan akuntansi penyusutan aset.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis titik impas volume di Bab 10. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan biaya per unit rendah akan otomatis terwujud meskipun volume pesanan aktual hanya setengah dari kapasitas lini.</p>
  </details>


  <details>
  <summary><h3>C. Kerapuhan Utama: Ketergantungan Bottleneck dan Henti Lini</h3></summary>
  <p><strong>Catatan:</strong> Memahami risiko besar ketika seluruh stasiun saling terhubung tanpa penyangga besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dampak penghentian satu stasiun tunggal terhadap output keseluruhan lini.</p>
  <h4>Poin bahasan</h4>
  <p>Satu mesin macet di tengah lini dapat menghentikan seluruh stasiun depan dan belakang (<em>starving &amp; blocking</em>); pentingnya perawatan preventif (TPM) dan respons cepat Andon; kerentanan terhadap variasi desain.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Starving &amp; blocking</em>: <em>starving</em> terjadi saat stasiun hilir kehabisan barang dari hulu; <em>blocking</em> terjadi saat stasiun hulu tak bisa melepas barang karena hilir penuh/macet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan dampak: apabila 1 lini bernilai 60 unit/jam mengalami kerusakan mesin 20 menit di stasiun pengencangan baut, seluruh output lini hilang sebesar 20 unit ($60 \times 20/60$) karena tak dapat dikejar stasiun lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lini perakitan mobil, kerusakan konveyor selama 10 menit langsung menghentikan seluruh 50 stasiun kerja sekaligus — karena itu pemeliharaan preventif menjadi prioritas mutlak. Latihan: sebutkan 2 cara mengurangi risiko <em>starving</em> pada stasiun pembatas (bottleneck).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi RCM lengkap (milik rumpun Manajemen Perawatan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keandalan mesin dengan penerapan Little's Law Bab 8. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menekan seluruh biaya pemeliharaan pada lini massal demi penghematan anggaran jangka pendek sehingga lini sering berhenti mendadak.</p>
  </details>


  <details>
  <summary><h3>D. Menjaga Kualitas dan Mencegah Monotoni Kerja</h3></summary>
  <p><strong>Catatan:</strong> Mengulas sisi manusiawi dan risiko cacat berulang pada pekerjaan repetitif tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi risiko kelelahan/kebosanan operator dan solusinya pada lini aliran cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Rotasi pekerjaan antar-stasiun (<em>job rotation</em>); ergonomi ketinggian meja dan alat bantu; integrasi <em>poka-yoke</em> dan deteksi cacat otomatis agar cacat tidak lolos cepat ke ratusan unit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Multi-skilled rotation</em>: pergantian posisi operator secara berkala (misal tiap 2 jam) guna menjaga kewaspadaan, mengurangi cedera gerak berulang, dan menyiapkan cadangan staf.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pencegahan: latih minimal 2 operator untuk setiap stasiun kunci (<em>skill matrix</em>) sehingga absennya satu pekerja tidak menghentikan atau menurunkan mutu lini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik perakitan kipas angin merotasi 10 operator searah jarum jam setiap jeda istirahat, menurunkan keluhan nyeri bahu dan cacat pemasangan sekrup hingga 40%. Latihan: sebutkan 1 keuntungan menjaga <em>skill matrix</em> tetap hijau pada lini massal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ergonomi biomekanik mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tinjauan sistem dengan aspek sumber daya manusia. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa satu operator melakukan gerakan identik yang berat selama 8 jam penuh tanpa rotasi lalu kaget saat mutu menurun di jam ke-7.</p>
  </details>


  <details>
  <summary><h3>E. Ringkasan Ciri Kunci Sistem Massal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batas atas dan bawah sistem lini perakitan sebelum memasuki proses kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dengan tegas lini massal diskrit (unit terpisah) dari proses kontinu (aliran massa/fluida).</p>
  <h4>Poin bahasan</h4>
  <p>Variasi rendah-menengah; volume tinggi; produk diskrit (mobil, TV, kulkas, motor); ketergantungan keseimbangan lini; risiko besar bila terjadi perubahan desain mendadak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Discrete mass production</em>: produksi bervolume besar atas unit-unit terpisah yang masih dapat dihitung satu per satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembeda: jika output berhenti, apakah barang di tengah lini bisa dibiarkan utuh dan dilanjutkan besok pagi? Jika ya (seperti merakit mobil), itu lini diskrit massal; jika tidak (seperti logam cair/reaktor), itu kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini perakitan kulkas dapat dimatikan pukul 17.00 dan dinyalakan ulang pukul 07.00 esok hari tanpa merusak barang di konveyor. Latihan: sebutkan 2 industri selain otomotif yang cocok memakai assembly line.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas otomasi industri robotik rinci (milik Buku 68).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan lini diskrit ke sistem kontinu pada Bab 6. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan istilah 'produksi massal diskrit' dengan 'proses kontinu' pada dokumen laporan perencanaan kapasitas.</p>
  </details>


</details>


<details>
<summary><h2>Bab 6: Sistem Proses Kontinu (Continuous Process)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah sistem produksi berinvestasi modal raksasa yang berjalan 24/7 tanpa henti untuk menghasilkan komoditas sangat terstandar.</p>

  <details>
  <summary><h3>A. Karakteristik Aliran Tanpa Henti dan Komoditas Terstandar</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan industri energi, kimia, dan bahan dasar menggunakan proses kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi ciri teknis, jenis produk, dan struktur modal sistem kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Produk komoditas mengalir (minyak, gas, semen, kertas, tepung, listrik, gula); variasi nyaris nol; operasi 24 jam sehari, 7 hari seminggu; rasio modal-ke-tenaga kerja sangat tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Continuous flow process</em>: sistem produksi berdedikasi penuh tempat bahan baku mengalami transformasi berurutan tanpa jeda untuk menghasilkan komoditas homogen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan ekonomi: karena biaya penyalaan dan penghentian proses (<em>start-up &amp; shutdown</em>) sangat mahal, target utama operasi adalah memaksimalkan waktu jalan stabil (<em>on-stream factor</em> &gt; 92–95%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mematikan tanur semen (<em>rotary kiln</em>) lalu memanaskannya kembali memerlukan puluhan jam, biaya bahan bakar raksasa, dan risiko kerusakan bata tahan api. Latihan: sebutkan 3 industri proses kontinu besar yang beroperasi di Indonesia.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik proses kimia atau termodinamika reaktor.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum paling kanan dari Matriks Hayes–Wheelwright. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan pabrik proses kontinu dengan pola kerja berhenti setiap akhir pekan layaknya bengkel permesinan biasa.</p>
  </details>


  <details>
  <summary><h3>B. Peran Tenaga Kerja: Pemantauan Proses, Bukan Perakitan Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran peran SDM dari pekerja manual menjadi operator ruang kendali dan teknisi pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan profil kompetensi operator proses kontinu dari operator lini perakitan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemantauan suhu, tekanan, laju alir, dan viskositas di ruang kendali (DCS/SCADA); respons cepat terhadap alarm; ketergantungan mutlak pada tim pemeliharaan dan keandalan instrumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Control-room operation</em>: pengelolaan sistem produksi terotomatisasi penuh melalui instrumen sensor jarak jauh dan layar kendali terpusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci kinerja: sedikit pekerja langsung menghasilkan output raksasa; namun satu kesalahan keputusan operator ruang kendali dapat merusak ratusan ton produk atau memicu risiko keselamatan besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu shift kilang minyak dikendalikan segelintir operator ruang kendali yang mengawasi ratusan katup dan sensor otomatis 24 jam non-stop. Latihan: sebutkan 1 risiko keselamatan utama bila alarm proses kontinu diabaikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan instrumentasi SCADA/DCS.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan ekstrem kanan dari evolusi tenaga kerja Bab 3–6. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi investasi pelatihan simulasi darurat operator ruang kendali saat tidak ada masalah yang sedang terjadi.</p>
  </details>


  <details>
  <summary><h3>C. Biaya Tetap Raksasa dan Ketergantungan Utilisasi Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa pabrik kontinu sangat sensitif terhadap penurunan permintaan pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dampak utilisasi rendah terhadap biaya per ton pada sistem kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur biaya didominasi depresiasi modal, energi dasar, dan perawatan; biaya tetap sangat tinggi; margin tipis sehingga menuntut volume sangat besar agar impas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>High operating leverage</em>: kondisi di mana sebagian besar biaya perusahaan bersifat tetap sehingga penurunan output kecil sekalipun menekan keuntungan secara tajam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan sederhana: jika biaya tetap pabrik Rp100 miliar/bulan dan output turun dari 100.000 ton menjadi 50.000 ton, beban biaya tetap per ton langsung melonjak dua kali lipat dari Rp1.000.000 ke Rp2.000.000/ton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik kertas atau semen yang kehilangan pangsa pasar tetap harus membayar bunga modal dan biaya penyalaan mesin besar sehingga mengalami kerugian cepat bila utilisasi jatuh di bawah 65–70%. Latihan: jelaskan mengapa pabrik kontinu tidak mudah 'beralih membuat barang lain' saat pasar komoditasnya lesu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis keuangan pasar komoditas global.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan grafis kurva biaya lintas sistem di Bab 10. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun kapasitas pabrik kontinu terlalu optimis melebihi daya serap pasar realistis selama 5–10 tahun pertama.</p>
  </details>


  <details>
  <summary><h3>D. Perawatan Terjadwal Besar (Turnaround / Shutdown)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola jeda pemeliharaan besar karena mesin tidak bisa diservis per unit saat beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan tujuan dan tantangan logistik sebuah <em>turnaround maintenance</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Jadwal berhenti terencana setiap 1–4 tahun; koordinasi ratusan teknisi, suku cadang, dan inspeksi bejana tekan/pipa; dampak besar setiap hari keterlambatan terhadap kehilangan pendapatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Turnaround (TAR)</em>: penghentian terencana seluruh pabrik proses kontinu guna melaksanakan pemeliharaan besar, pembersihan, dan inspeksi yang mustahil dilakukan saat beroperasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan nilai waktu: bila margin kontribusi pabrik Rp2 miliar/hari, keterlambatan penyelesaian <em>turnaround</em> selama 3 hari saja berarti hilangnya potensi laba Rp6 miliar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum jadwal <em>turnaround</em> pabrik pupuk tiba, perusahaan membangun stok penyangga gudang agar pasokan ke petani tetap lancar selama 3 minggu pabrik berhenti total. Latihan: sebutkan 2 perbedaan merawat mesin CNC di job shop vs merawat boiler di pabrik kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen proyek shutdown rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup spektrum empat sistem utama sebelum masuk ke solusi hibrida Bab 7. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda jadwal perbaikan besar melampaui batas aman inspeksi demi mengejar target output satu kuartal tambahan.</p>
  </details>


  <details>
  <summary><h3>E. Ringkasan Perbandingan Lengkap Jobbing vs Batch vs Massal vs Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel pemetaan komprehensif keempat sistem utama dalam satu rujukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sistem yang cocok dengan cepat berdasarkan 6 indikator kunci.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan atas: Volume, Variasi, Pola Aliran, WIP, Fleksibilitas, dan Biaya per Unit (serta investasi modal awal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Four-archetype reference</em>: rangkuman tegas sebagai tolok ukur sebelum membahas manufaktur fleksibel (FMS) dan hibrida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek silang: pastikan tidak ada kontradiksi antara pilihan di matriks Hayes–Wheelwright (Bab 2) dan realitas biaya/SDM di Bab 3–6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika membandingkan bengkel las pesanan khusus vs pabrik pengalengan minuman, seluruh 6 indikator langsung memperlihatkan perbedaan tajam tanpa tumpang tindih. Latihan: lengkapi perbandingan 6 indikator untuk sebuah pabrik roti skala industri menengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambah subtopik baru di luar empat sistem dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani blok dasar menuju Fixed vs Flexible Manufacturing di Bab 7. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan istilah fleksibilitas produk (bisa membuat banyak varian) dengan fleksibilitas volume (bisa naik-turun kapasitas).</p>
  </details>


</details>


<details>
<summary><h2>Bab 7: Fixed vs Flexible Manufacturing (Dedicated Line vs FMS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah pilihan strategis antara lini khusus berkecepatan tinggi dan sistem manufaktur fleksibel (FMS) berbasis otomasi terprogram.</p>

  <details>
  <summary><h3>A. Lini Berdedikasi (Fixed Automation) vs FMS: Posisi Tengah</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana FMS menjembatani celah antara job shop manual dan lini kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan karakteristik, cakupan keluarga produk, dan struktur biaya <em>Dedicated Line</em> vs <em>FMS</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Dedicated line (1 produk atau varian sangat dekat, biaya awal lebih rendah/menengah untuk 1 desain, sangat cepat, sulit berubah); FMS (mesin CNC + penanganan material otomatis + komputer pusat, luwes dalam satu <em>part family</em>, biaya awal tinggi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Flexible Manufacturing System (FMS)</em>: sekumpulan mesin terkontrol komputer yang dihubungkan oleh sistem pemindahan material otomatis dan mampu berpindah antar-produk dalam satu keluarga komponen dengan perubahan fisik minimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat uji fleksibilitas (perbandingan praktis): (1) apakah mampu memproses beberapa varian tanpa mode batch besar? (2) mudah menerima perubahan jadwal? (3) tahan saat 1 mesin rusak? (4) mudah menerima desain produk baru?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah pabrik hanya memproduksi satu jenis piston standar dalam jumlah jutaan, lini berdedikasi lebih murah dan cepat; jika memproduksi 12 ukuran blok mesin berbeda dengan volume menengah-tinggi, FMS lebih tepat. Latihan: sebutkan 2 syarat data sebelum manajemen menyetujui investasi FMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur jaringan komputer sel FMS (milik Buku 68).</p>
  <h4>Keterkaitan</h4>
  <p>Memperbarui trade-off matriks 1979 di Bab 2 dengan teknologi modern. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sebuah sistem FMS memiliki fleksibilitas tak terbatas sehingga sanggup membuat komponen elektronik sekaligus blok mesin besi.</p>
  </details>


  <details>
  <summary><h3>B. Konsep Keluarga Produk (Group Technology) sebagai Syarat FMS</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa fleksibilitas FMS hanya bekerja pada komponen yang berbagi kesamaan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan ratusan komponen menjadi keluarga kecil (<em>part families</em>) berdasarkan ukuran dan rute.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan berdasarkan geometri dan urutan operasi; batas ukuran palet &amp; kapasitas alat potong; penghematan ruang lantai dan waktu setup saat seluruh keluarga berbagi sel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Part family</em>: kumpulan komponen berbeda yang cukup mirip dalam bentuk, ukuran, atau urutan pemesinan sehingga dapat diproduksi pada kelompok mesin yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: buat matriks (Baris = Nomor Part, Kolom = Mesin yang Dilewati) → kelompokkan baris yang memiliki pola centang mesin serupa menjadi satu keluarga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 40 varian poros pompa berbeda dikelompokkan menjadi 2 keluarga: poros pendek (&lt; 200 mm) dan poros panjang (200–500 mm), sehingga masing-masing bisa berjalan mulus pada sel FMS berbeda. Latihan: mengapa data BOM dan <em>routing</em> yang rapi wajib ada sebelum merancang FMS?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma klasterisasi komputer lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem fleksibel dengan tata letak seluler di Bab 12. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli sel FMS mahal tanpa lebih dulu mengelompokkan daftar komponen dan membuktikan volume gabungan per keluarga mencukupi.</p>
  </details>


  <details>
  <summary><h3>C. Kapan Investasi FMS Gagal (Titik Rawan Bisnis)?</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan jebakan finansial dan teknis sebelum tergiur membeli otomasi fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali 4 alasan paling sering sebuah proyek FMS gagal mencapai balik modal.</p>
  <h4>Poin bahasan</h4>
  <p>Volume gabungan keluarga produk terlalu kecil; risiko keusangan kontrol perangkat lunak &amp; perkakas; mengabaikan biaya infrastruktur listrik/jaringan/lantai; kurangnya pelatihan ulang operator dan teknisi pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Underutilized automation</em>: kondisi merugi ketika mesin otomatis berinvestasi tinggi hanya bekerja setengah kapasitas karena perencanaan data atau volume kurang matang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan 5 cek (TranZact 2026): (1) daftar semua produk &amp; rute; (2) kelompokkan keluarga proses; (3) verifikasi volume gabungan cukup; (4) pastikan stok komponen sanggup memasok sel; (5) rencanakan pelatihan operator sebelum peluncuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: banyak UKM manufaktur mendapatkan manfaat lebih besar dan jauh lebih murah dengan memperbaiki visibilitas jadwal dan mempercepat setup manual terlebih dahulu dibanding melompat membeli FMS. Latihan: sebutkan 2 dampak jika biaya infrastruktur dan pelatihan diabaikan saat menyusun anggaran FMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan merek controller CNC komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan praktis bagi analisis biaya modal Bab 10. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli mesin otomatis canggih untuk 'menutupi' masalah jadwal yang berantakan dan data stok yang tidak akurat.</p>
  </details>


  <details>
  <summary><h3>D. Sequential FMS vs Random-Order FMS</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua tingkat keluwesan di dalam keluarga sistem manufaktur fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan FMS berurutan tetap (<em>dedicated/sequential</em>) dari FMS urutan acak (<em>random-order</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Sequential FMS (aliran hampir seperti transfer line tetapi bisa berpindah beberapa varian keluarga dengan cepat); Random-order FMS (benda kerja dapat melompat dalam urutan berbeda sesuai kebutuhan mesin yang kosong).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Random-order FMS</em>: konfigurasi paling fleksibel yang dapat menerima kedatangan berbagai varian dalam urutan acak, dengan konsekuensi kompleksitas perangkat lunak kontrol lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pilih: gunakan <em>Sequential FMS</em> jika seluruh varian keluarga memiliki urutan operasi sama; pilih <em>Random-order</em> hanya jika rute berbeda dan ketidakpastian permintaan sangat ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini pengecatan dan pemesinan beberapa model bodi katup serupa yang selalu melewati langkah 1–2–3–4 cocok memakai Sequential FMS agar biaya kontrol lebih sederhana. Latihan: sebutkan 1 konsekuensi kecepatan produksi pada Random-order FMS dibanding lini khusus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman perangkat lunak penjadwalan dinamis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman spektrum fleksibilitas sebelum analisis Hukum Little di Bab 8. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sistem acak paling rumit padahal 90% komponen pabrik memiliki urutan proses linier yang seragam.</p>
  </details>


  <details>
  <summary><h3>E. Strategi Peningkatan Bertahap (Modular Automation)</h3></summary>
  <p><strong>Catatan:</strong> Menawarkan jalan tengah rendah risiko bagi perusahaan yang sedang bertumbuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang opsi ekspansi bertahap alih-alih langsung membeli lini raksasa sekali jadi.</p>
  <h4>Poin bahasan</h4>
  <p>Mulai dari sel mesin mandiri → hubungkan 2–3 mesin dengan penanganan sederhana → tingkatkan bertahap seiring pertumbuhan volume; menjaga risiko finansial tetap terkendali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Incremental scaling</em>: strategi menambah kapasitas dan otomasi secara modular mengikuti bukti nyata pertumbuhan permintaan pasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi keputusan: bandingkan biaya 1 lini besar menganggur 50% selama 3 tahun vs membangun 2 sel modular di mana sel ke-2 baru dibeli ketika utilisasi sel ke-1 konsisten melampaui 80%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produsen kemasan di Surabaya membeli 2 mesin cetak modular bertahap saat penjualan naik 40%, menghindari beban utang berat di tahun awal ekspansi. Latihan: sebutkan 1 kelebihan strategis menambah sel modular dibanding membangun satu lini raksasa tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi keuangan NPV multi-skenario.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok perbandingan sistem sebelum masuk ke matematika aliran Little's Law di Bab 8. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Berpikir hitam-putih 'sepenuhnya manual atau sepenuhnya otomatis' sambil mengabaikan pilihan tengah yang jauh lebih aman.</p>
  </details>


</details>


<details>
<summary><h2>Bab 8: Hukum Little: Mengendalikan WIP, Throughput, dan Lead Time</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan rumus universal paling penting dalam tata kelola aliran produksi untuk membuktikan secara matematis mengapa WIP tinggi memperpanjang waktu kirim.</p>

  <details>
  <summary><h3>A. Persamaan Dasar Hukum Little dan Konsistensi Satuan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tiga besaran vital lantai pabrik dalam satu persamaan sederhana yang berlaku umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung satu variabel dari dua variabel lain menggunakan Hukum Little dengan satuan dan batas sistem yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $\text{WIP} = \text{TH} \times \text{CT}$ (atau $\text{Lead Time} = \text{WIP} / \text{Throughput}$); syarat konsistensi batas masuk-keluar, periode waktu rata-rata stabil, dan kesamaan satuan barang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Little's Law</em>: hubungan rata-rata jangka panjang pada sistem stabil antara jumlah barang dalam proses (WIP), laju keluaran (<em>throughput</em> / TH), dan waktu tinggal rata-rata di dalam sistem (<em>lead time / cycle time</em> / CT).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $\text{WIP} = \text{TH} \times \text{CT} \iff \text{CT} = \frac{\text{WIP}}{\text{TH}}$. Wajib gunakan jam kerja (bukan campur jam kalender) serta batas masuk/keluar yang persis sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah sel pemesinan memiliki rata-rata $\text{WIP} = 120\,\text{unit}$ dan menyelesaikan rata-rata $\text{TH} = 30\,\text{unit/jam}$ → waktu tinggal rata-rata $\text{CT} = 120 / 30 = 4\,\text{jam kerja}$! Bila waktu pemesinan murni hanya 0,5 jam, berarti 3,5 jam habis untuk mengantre. Latihan: hitung rata-rata lead time jika WIP 240 unit dan throughput 80 unit/jam kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada lonjakan sementara jangka sangat pendek atau sistem yang antreannya terus meledak tak terkendali.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat kuantitatif untuk membandingkan WIP lintas sistem (jobbing, batch, aliran). Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi total stok seluruh pabrik (termasuk gudang barang jadi) dengan output satu mesin saja sehingga menghasilkan angka tidak bermakna.</p>
  </details>


  <details>
  <summary><h3>B. Konsep Critical WIP ($W_0$) dan Jebakan Menumpuk Barang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas di mana menambah WIP tidak lagi menaikkan output, melainkan hanya memperpanjang lead time.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas <em>Critical WIP</em> menggunakan laju bottleneck ($r_b$) dan waktu proses murni ($T_0$).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $W_0 = r_b \times T_0$; di bawah $W_0$ output hilang karena mesin kekurangan bahan; di atas $W_0$ output mentok di kapasitas bottleneck sementara lead time membengkak linear.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Critical WIP ($W_0$)</em>: jumlah minimum WIP dalam sistem ideal tanpa variasi agar mesin pembatas bekerja penuh tanpa menciptakan antrean berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $W_0 = r_b \times T_0$, dengan $r_b$ = laju kapasitas stasiun bottleneck (unit/jam) dan $T_0$ = total waktu proses murni tanpa tunggu (jam).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah lini memiliki stasiun terpelan 20 unit/jam ($r_b$) dan total waktu kerja murni seluruh stasiun 1,5 jam ($T_0$) → $W_0 = 20 \times 1{,}5 = 30\,\text{unit}$. Menyimpan 150 unit di lini (5× $W_0$) tidak mempercepat keluaran, melainkan menambah waktu tunggu 6 jam! Latihan: hitung $W_0$ bila $r_b = 12\,\text{unit/jam}$ dan $T_0 = 2{,}5\,\text{jam}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Di dunia nyata dengan variasi acak, dibutuhkan sedikit penyangga di atas $W_0$ agar bottleneck tidak kelaparan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara ilmiah mengapa lini aliran (Bab 5) mengalahkan job shop (Bab 3) dalam hal lead time. Sumber: [S4] Project Production Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Percaya mitos lama bahwa 'mengisi lantai kerja sampai penuh membuat semua mesin sibuk dan memperbanyak produk jadi'.</p>
  </details>


  <details>
  <summary><h3>C. Mengapa Memangkas WIP Harus Disertai Penurunan Variasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kehati-hatian agar pemotongan WIP tidak justru menjatuhkan throughput pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan pemangkasan WIP aman dan kapan dapat menyebabkan mesin bottleneck menganggur.</p>
  <h4>Poin bahasan</h4>
  <p>Jika variasi (kerusakan mesin, cacat, setup lama) masih tinggi dan WIP dipotong nekat tanpa perbaikan, output ikut jatuh; sinergi pengurangan WIP + pemeliharaan preventif + kualitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safe WIP reduction</em>: penurunan bertahap batas antrean sambil terus menstabilkan sumber variasi yang menyebabkan berhentinya mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman: (1) ukur rata-rata WIP dan TH aktual (<em>time-weighted average</em>); (2) stabilkan bottleneck; (3) turunkan batas WIP (<em>WIP cap</em>) sedikit demi sedikit (misal 10–15% tiap siklus) sambil mengawasi agar TH tidak merosot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah lini memangkas WIP dari 240 menjadi 160 unit; skenario aritmetika menjanjikan lead time turun dari 3 jam ke 2 jam, tetapi bila penyangga terlalu kecil membuat output jatuh ke 60 unit/jam, lead time justru menjadi $160/60 = 2{,}67\,\text{jam}$ dengan output hilang! Latihan: sebutkan 2 penyebab variasi yang wajib diredam sebelum memotong WIP.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus antrean Kingman (G/G/1) secara kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbaikan mutu Buku 61 dengan kelancaran aliran produksi Buku 62. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan target pemangkasan WIP 50% secara tiba-tiba dalam satu minggu tanpa menyiapkan cadangan keandalan mesin.</p>
  </details>


  <details>
  <summary><h3>D. Menghitung Rata-Rata Berbobot Waktu (Time-Weighted WIP)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari bias pengukuran akibat hanya melihat tumpukan barang satu kali di akhir jam kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata WIP yang akurat dari pengamatan berinterval.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya mengambil 'potret sesaat' (snapshot); perhitungan rata-rata berbobot durasi; pemisahan unit cacat/rework yang keluar dari batas sistem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Time-weighted mean WIP</em>: nilai rata-rata jumlah unit di dalam sistem yang memperhitungkan berapa lama masing-masing tingkat antrean bertahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $\overline{\text{WIP}} = \frac{\sum (\text{WIP}_i \times \Delta t_i)}{\sum \Delta t_i}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: antrean bertahan di 200 unit selama 2 jam pertama, lalu naik ke 280 unit selama 2 jam berikutnya → rata-rata sebenarnya adalah $(200 \times 2 + 280 \times 2) / 4 = 240\,\text{unit}$ (bukan 280!). Latihan: hitung rata-rata WIP bila stok 100 unit selama 1 jam dan 220 unit selama 3 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengamatan singkat beberapa jam tidak mewakili stabilitas musiman tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keakuratan data WIP dan throughput di Bab 8 sebagai masukan bagi analisis kapasitas efektif serta bottleneck di Bab 9. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya angka antrean paling tinggi pada hari paling sibuk sebagai rata-rata kinerja bulanan.</p>
  </details>


  <details>
  <summary><h3>E. Membandingkan Profil WIP Keempat Sistem Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengikat Hukum Little kembali ke pilihan antara jobbing, batch, massal, dan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa profil WIP menurun drastis dari kiri ke kanan spektrum sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Jobbing (variasi &amp; rute acak → WIP sangat tinggi relatif terhadap output); Batch (tumpukan menunggu lot penuh → WIP tinggi); Lini massal (transfer kecil berurutan → WIP rendah); Kontinu (pipa/tangki konstan → WIP terkendali tetap).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>WIP turnover ratio</em>: rasio perbandingan laju keluaran terhadap total persediaan lantai pabrik untuk menilai kesehatan aliran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit perbandingan: hitung $\text{Lead Time} = \text{WIP} / \text{TH}$ pada setiap departemen pabrik; tandai departemen berasio tertinggi sebagai prioritas penataan ulang sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: area permesinan batch memiliki 10 hari WIP sedangkan area perakitan aliran hanya memiliki 0,5 hari WIP — jelas terlihat di mana uang modal kerja pabrik paling banyak terparkir. Latihan: sebutkan 1 efek positif penurunan WIP terhadap kecepatan menemukan cacat mutu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akuntansi biaya penyimpanan gudang rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok fondasi aliran sebelum masuk ke analisis biaya dan titik impas di Bab 9–11. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang lantai yang luas adalah masalah 'kekurangan gedung' padahal penyebab sebenarnya adalah WIP berlebih yang tak pernah dikendalikan.</p>
  </details>


</details>


<details>
<summary><h2>Bab 9: Analisis Bottleneck dan Kapasitas Efektif Sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini membantu mengidentifikasi satu stasiun pembatas yang menentukan kapasitas maksimal keseluruhan pabrik di semua jenis sistem produksi.</p>

  <details>
  <summary><h3>A. Menemukan Stasiun Pembatas (Bottleneck)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kapasitas keseluruhan sistem ditentukan oleh satu mata rantai terpelan, bukan rata-rata semua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan lokasi stasiun pembatas dari data waktu siklus dan utilisasi masing-masing proses.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan kapasitas efektif tiap stasiun (mesin/operator); identifikasi tumpukan antrean tertinggi sebelum stasiun; perbedaan antara bottleneck tetap (lini) dan bottleneck berpindah-pindah (<em>wandering bottleneck</em> pada job shop).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Bottleneck (constraint)</em>: sumber daya atau stasiun kerja yang kapasitasnya paling rendah dibandingkan kebutuhan permintaan sehingga membatasi throughput seluruh sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi: hitung $\text{Kapasitas Stasiun}_i = \frac{\text{Waktu Kerja Bersih} \times \text{OEE}_i}{\text{Waktu Siklus}_i}$. Stasiun dengan angka terkecil adalah bottleneck utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Stasiun A (60 unit/jam), B (45 unit/jam), C (70 unit/jam) → maka output maksimum lini ini hanya <strong>45 unit/jam</strong> (dibatasi B). Mempercepat Stasiun A menjadi 90 unit/jam hanya menumpuk antrean di depan B! Latihan: sebutkan 1 tanda visual paling mudah dikenali saat mencari bottleneck di lantai pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode drum-buffer-rope rinci (milik manajemen penjadwalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penentu angka $r_b$ pada perhitungan $W_0$ di Bab 8. Sumber: [S4] Project Production Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan uang investasi untuk mempercepat mesin yang bukan bottleneck karena tergiur harga mesin tersebut murah.</p>
  </details>


  <details>
  <summary><h3>B. Dampak Waktu Setup dan Downtime terhadap Kapasitas Bersih</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan besar antara kapasitas brosur mesin dan kapasitas aktual lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kehilangan kapasitas akibat pergantian model dan kerusakan tak terduga.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu kerja tersedia vs waktu setup/changeover vs gangguan mikro vs downtime besar; perbandingan dampak downtime di bottleneck (kehilangan output seluruh pabrik!) vs di stasiun non-bottleneck.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Effective capacity</em>: jumlah maksimum unit baik yang benar-benar mampu dihasilkan sebuah stasiun dalam kondisi operasi realistis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas: satu jam waktu terbuang di stasiun <strong>bottleneck</strong> adalah satu jam output hilang bagi seluruh pabrik — tidak dapat dikembalikan. Satu jam terbuang di stasiun non-bottleneck biasanya masih tertutup oleh kelonggaran kapasitasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik menaruh operator paling junior dan penundaan perawatan pada mesin heat treatment yang ternyata menjadi bottleneck satu-satunya bagi 4 lini perakitan. Latihan: hitung kapasitas efektif harian jika mesin berkecepatan 30 unit/jam beroperasi 7 jam bersih dengan 2 kali setup @ 30 menit dan OEE 85%.</p>
    <p><strong>Contoh terhitung:</strong> Lini bekerja selama $420\,\text{menit}$ ($7\,\text{jam}$) waktu bersih per shift dengan laju desain $30\,\text{unit/jam}$, mengalami $2$ kali <em>setup</em> masing-masing $30\,\text{menit}$ (total $60\,\text{menit}$), dan memiliki OEE $85\%$ pada waktu jalan efektif. Waktu jalan tersedia $= 420 - 60 = 360\,\text{menit} = 6\,\text{jam}$, sehingga kapasitas efektif harian $= 6 \times 30 \times 0{,}85 = \mathbf{153\,\text{unit/hari}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus lengkap perhitungan OEE (milik rumpun Manajemen Perawatan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbaikan setup Bab 4 dengan kapasitas total pabrik. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Merencanakan jadwal pengiriman 100% berdasarkan kapasitas teoretis brosur mesin tanpa cadangan setup atau istirahat.</p>
  </details>


  <details>
  <summary><h3>C. Menggeser dan Melindungi Bottleneck (Exploit &amp; Elevate)</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan keluaran dari kapasitas terbatas sebelum terburu-buru membeli mesin baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan aksi murah untuk menaikkan keluaran bottleneck.</p>
  <h4>Poin bahasan</h4>
  <p>Jangan biarkan bottleneck menganggur saat istirahat makan (rotasi operator); lakukan inspeksi mutu <strong>sebelum</strong> barang masuk bottleneck agar bottleneck tidak membuang waktu memproses barang cacat; pangkas setup di bottleneck; baru tambah mesin jika permintaan tetap melampaui kapasitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Exploiting the constraint</em>: memeras pemanfaatan penuh atas stasiun pembatas menggunakan perbaikan murah sebelum mengeluarkan belanja modal besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 4 langkah sebelum membeli mesin baru: (1) pindahkan cek kualitas ke hulu bottleneck; (2) pangkas waktu setup dengan SMED; (3) pastikan perawatan preventif diprioritaskan di stasiun ini; (4) jaga agar bahan baku tidak pernah telat memasoknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan menempatkan cek kualitas awal sebelum proses pelapisan listrik (bottleneck), pabrik menghindari memproses 5% barang cacat — langsung menambah kapasitas efektif sebesar 5% secara gratis! Latihan: sebutkan 2 tindakan cepat tanpa modal besar untuk menaikkan output bottleneck.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan pembiayaan kredit mesin baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi sebelum membandingkan struktur biaya di Bab 10. Sumber: [S4] Project Production Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membeli mesin tambahan bernilai miliaran rupiah sebelum memverifikasi mengapa mesin yang ada hanya berjalan efektif 55% waktu.</p>
  </details>


  <details>
  <summary><h3>D. Menyeimbangkan Lini Perakitan Secara Praktis</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi waktu tunggu tersembunyi antar-stasiun pada sistem lini aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca diagram <em>Yamazumi</em> sederhana untuk membagi ulang elemen kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram batang bertumpuk waktu kerja per stasiun (<em>Operator Balance Chart / Yamazumi</em>); garis horizontal <em>takt time</em>; penggabungan tugas kecil untuk mengurangi jumlah stasiun atau meratakan beban.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Line balancing efficiency</em>: persentase perbandingan total waktu kerja murni terhadap total waktu tersedia (jumlah stasiun × waktu siklus terbesar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $\text{Efisiensi}(\%) = \frac{\sum t_i}{n \times C} \times 100\%$, dengan $n$ = jumlah stasiun dan $C$ = waktu siklus stasiun terlama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 stasiun memiliki waktu 40, 60, 45, dan 35 detik ($\sum t_i = 180$, $C = 60$) → efisiensi = $180 / (4 \times 60) = 75\%$. Memindah 10 detik tugas dari Stasiun 2 ke Stasiun 4 menurunkan $C$ ke 50 detik, menaikkan output 20% dan efisiensi menjadi 90%! Latihan: hitung efisiensi lini 3 stasiun dengan waktu kerja 30, 50, dan 40 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi matematis heuristik komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menajamkan desain sistem lini massal Bab 5. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah tugas perakitan secara simetris menurut ruang fisik tanpa mengukur detik nyata masing-masing gerakan operator.</p>
  </details>


  <details>
  <summary><h3>E. Ringkasan Implikasi Kapasitas terhadap Pemilihan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Mengikat pemahaman bottleneck kembali ke keputusan sistem produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan cara menangani bottleneck di jobbing vs lini massal.</p>
  <h4>Poin bahasan</h4>
  <p>Pada jobbing/batch (fleksibilitas penugasan ulang mesin serupa/subkontrak); pada massal/kontinu (prioritas tertinggi pada keandalan &amp; kecepatan stasiun tunggal di dalam rantai).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Constraint strategy</em>: penyesuaian metode perlindungan kapasitas berdasarkan tipe sistem yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjauan keputusan: pastikan desain sistem baru menyisakan sedikit kelonggaran (misal utilisasi rencana 80–85%, bukan 100%) untuk menyerap fluktuasi permintaan nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik barang konsumen merencanakan lini aliran pada utilisasi 82% untuk memberi ruang lembur saat musim libur tanpa memicu kelelahan mesin terus-menerus. Latihan: sebutkan 1 risiko jika sebuah pabrik menargetkan utilisasi 99% sepanjang tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi Monte Carlo kapasitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan titik impas biaya di Bab 10–11. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan efek variasi alami sehingga mengira lini berkapasitas tepat sama dengan rata-rata permintaan akan sanggup mengirim tepat waktu setiap hari.</p>
  </details>


</details>


<details>
<summary><h2>Bab 10: Perbandingan Biaya per Unit dan Analisis Titik Impas (Break-Even)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan metode perhitungan objektif untuk menentukan di angka volume berapa sebuah sistem berubah menjadi lebih murah dari sistem lainnya.</p>

  <details>
  <summary><h3>A. Membedah Struktur Biaya Tetap (FC) dan Biaya Variabel (VC)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana masing-masing sistem membagi beban biaya antara investasi mesin dan biaya per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun estimasi biaya tetap tahunan dan biaya variabel per unit untuk membandingkan jobbing, batch, dan lini aliran.</p>
  <h4>Poin bahasan</h4>
  <p>Fixed Cost (depresiasi mesin/cetakan khusus, sistem kontrol, sewa ruang tetap); Variable Cost (bahan baku, tenaga kerja langsung per unit, energi per unit, ongkos setup/rework).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Total Cost curve</em>: $TC(Q) = FC + VC \times Q$, menunjukkan total biaya tahunan pada tingkat volume output $Q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus biaya per unit: $AC(Q) = \frac{FC}{Q} + VC$. Perhatikan bagaimana semakin tinggi volume $Q$, sistem dengan $FC$ tinggi namun $VC$ rendah semakin unggul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Job shop ($FC=$ Rp100 juta, $VC=$ Rp50.000/unit) vs Batch ($FC=$ Rp400 juta, $VC=$ Rp35.000/unit) vs Lini khusus ($FC=$ Rp1,5 miliar, $VC=$ Rp20.000/unit). Latihan: hitung biaya total per unit ketiga sistem tersebut pada volume $Q = 10.000$ dan $Q = 100.000$ unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak penghasilan badan atau penyusutan fiskal khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rumus penentu pada titik perpotongan crossover di Subbab B. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua sistem hanya dari harga beli mesin ($FC$) tanpa memperhitungkan penghematan upah dan scrap per unit ($VC$).</p>
  </details>


  <details>
  <summary><h3>B. Menghitung Volume Titik Perpotongan (Crossover Volume)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan secara persis ambang jumlah produksi saat berpindah dari satu sistem ke sistem berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume <em>indifference / crossover</em> antara dua alternatif sistem produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $FC_1 + VC_1 Q = FC_2 + VC_2 Q \implies Q^* = \frac{FC_2 - FC_1}{VC_1 - VC_2}$; interpretasi rentang optimal masing-masing sistem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Crossover volume ($Q^*$)</em>: jumlah output tahunan tempat dua alternatif sistem produksi memiliki total biaya yang persis sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dengan data Subbab A: Job shop vs Batch → $Q^* = \frac{400\,\text{jt} - 100\,\text{jt}}{50.000 - 35.000} = 20.000\,\text{unit/thn}$. Batch vs Lini khusus → $Q^* = \frac{1.500\,\text{jt} - 400\,\text{jt}}{35.000 - 20.000} \approx 73.333\,\text{unit/thn}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil: di bawah 20.000 unit pilih Job shop; antara 20.000–73.333 unit pilih Batch; di atas 73.333 unit pilih Lini khusus! Latihan: berapa $Q^*$ baru jika biaya tenaga kerja langsung job shop naik menjadi Rp60.000/unit?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi volume stabil dan dapat diserap pasar; wajib diuji sensitivitas terhadap penurunan permintaan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi angka tegas bagi diskusi matriks Hayes–Wheelwright Bab 2. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih lini khusus mahal pada volume 30.000 unit hanya karena 'per unit terlihat murah' tanpa mengecek batas $Q^* = 73.333$ unit.</p>
  </details>


  <details>
  <summary><h3>C. Uji Sensitivitas: Bagaimana Jika Volume Turun 30%?</h3></summary>
  <p><strong>Catatan:</strong> Melindungi perusahaan dari optimisme berlebihan saat menghitung kelayakan investasi lini baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ketangguhan pilihan sistem pada skenario pesimis, dasar, dan optimis.</p>
  <h4>Poin bahasan</h4>
  <p>Dampak penurunan permintaan terhadap biaya tetap per unit; perbandingan risiko kerugian antara sistem fleksibel (bisa digunakan untuk produk lain) vs lini khusus (terkunci 1 produk).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Downside resilience</em>: kemampuan suatu sistem produksi untuk tetap tidak merugi parah ketika volume penjualan meleset di bawah rencana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tiga skenario: hitung total biaya dan keuntungan pada 70% (pesimis), 100% (dasar), dan 120% (optimis) dari volume rencana; periksa apakah lini khusus masih aman pada skenario 70%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika volume rencana 80.000 unit (sedikit di atas $Q^* = 73.333$), penurunan permintaan 25% menjadi 60.000 unit langsung membuat sistem lini khusus menjadi <strong>lebih mahal</strong> dibanding batch! Latihan: sebutkan 1 pertimbangan strategis mengapa manajemen memilih sistem fleksibel saat ketidakpastian pasar tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan opsi riil keuangan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis risiko FMS di Bab 7. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyajikan satu angka perkiraan penjualan optimis ke manajemen saat mengajukan pembelian lini produksi khusus.</p>
  </details>


  <details>
  <summary><h3>D. Memasukkan Biaya Tersembunyi: WIP, Scrap, dan Keterlambatan</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan perbandingan biaya realistis dengan memperhitungkan kerugian mutu dan modal kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas perbandingan $FC + VC$ dengan biaya modal WIP dan risiko scrap.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya modal terikat (<em>carrying cost</em> WIP biasanya 15–25%/tahun dari nilai barang); biaya ruang lantai tambahan untuk sistem batch besar; biaya kehilangan pelanggan akibat lead time lambat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Total landed manufacturing cost</em>: penjumlahan biaya produksi langsung dengan biaya penyimpan WIP, limbah mutu, dan risiko keterlambatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi sederhana: hitung $\text{Biaya WIP Tahunan} = \text{Rata-rata Nilai WIP} \times \text{Tingkat Biaya Modal}(\%)$ dan tambahkan ke sisi $FC$ atau biaya operasional tahunan masing-masing opsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik batch yang menahan WIP senilai Rp2 miliar menanggung biaya modal Rp400 juta/tahun (pada 20%/thn) yang sering terlupakan saat dibandingkan dengan lini aliran yang hanya menahan WIP Rp200 juta. Latihan: sebutkan 2 biaya tersembunyi akibat gudang WIP penuh sesak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perpajakan persediaan barang dalam proses.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Hukum Little (Bab 8) langsung ke neraca biaya perusahaan. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap persediaan setengah jadi di lantai produksi 'tidak memakan biaya' karena sudah telanjur dibeli.</p>
  </details>


  <details>
  <summary><h3>E. Merangkum Pilihan Sistem Berbasis Ekonomi dan Risiko</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan format presentasi keputusan satu halaman bagi manajemen pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan tabel perbandingan 3 alternatif sistem secara jelas dan terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan angka: FC, VC, $Q^*$, perkiraan WIP/lead time, fleksibilitas varian, dan rekomendasi akhir berdasarkan skenario permintaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Decision-ready business case</em>: format ringkas yang menyatukan perhitungan biaya, aliran, dan risiko strategis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saran keputusan: bila proyeksi volume berada sangat dekat dengan garis $Q^*$, condongkan pilihan ke sistem yang <strong>lebih fleksibel</strong> (atau modular) sampai kepastian volume terbukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alih-alih membangun lini penuh di volume 75.000 unit, tim merekomendasikan peningkatan sistem batch + pengurangan setup cepat dahulu, lalu meninjau ulang saat volume stabil menembus 100.000 unit. Latihan: susun 3 kriteria non-biaya yang tetap harus dinilai sebelum memilih sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tinjauan direktur keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok kuantitatif sebelum memasuki alur keputusan dan transformasi di Bab 11–18. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mendasarkan investasi produksi bernilai miliaran semata pada satu angka perkiraan penjualan tanpa uji sensitivitas.</p>
  </details>


</details>


<details>
<summary><h2>Bab 11: Memilih Sistem Produksi untuk Produk Baru (Langkah demi Langkah)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh teori ke dalam panduan praktis 6 langkah ketika perusahaan akan meluncurkan produk atau pabrik baru.</p>

  <details>
  <summary><h3>A. Langkah 1–2: Profiling Permintaan dan Klasifikasi Varian</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan fakta pasar yang jujur sebelum menyentuh pilihan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lembar profil produk yang memetakan volume, variasi, dan stabilitas permintaan.</p>
  <h4>Poin bahasan</h4>
  <p>Volume rata-rata &amp; puncak; musiman; jumlah SKU dan rencana varian masa depan; ekspektasi lead time pelanggan; tingkat kepastian desain produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Demand profile sheet</em>: tabel input wajib sebelum insinyur industri mulai merancang sistem produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek data 3 dimensi: (1) rata-rata volume per tahun; (2) rasio variasi (jumlah SKU aktif); (3) koefisien variasi musiman (seberapa liar lonjakan bulanan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permintaan 1 produk komponen motor sebesar 200.000 unit/thn dengan 1 desain matang jelas mengarah ke lini berdedikasi; permintaan 80 desain furnitur kustom @ 50 unit/thn mengarah ke jobbing/sel fleksibel. Latihan: sebutkan 3 pertanyaan yang wajib diajukan ke tim penjualan sebelum menentukan sistem produksi baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi survei pasar pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung sumbu produk Matriks Bab 2. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta departemen teknik merancang sistem produksi ketika tim penjualan hanya memberi jawaban 'pokoknya bisa buat sebanyak mungkin'.</p>
  </details>


  <details>
  <summary><h3>B. Langkah 3–4: Menilai Kebutuhan Fleksibilitas dan Analisis Make-vs-Buy</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bagian mana yang dikerjakan sendiri dan bagian mana yang lebih efisien disubkontrakkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring proses khusus yang volumenya terlalu kecil untuk dibeli mesinnya sendiri.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi <em>core competence</em>; bandingkan biaya beli mesin penuh (utilisasi rendah) vs subkontrak ke bengkel spesialis (misal <em>heat treatment</em>, pelapisan krom); risiko ketergantungan pemasok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Make-vs-buy filter</em>: keputusan strategis memproduksi komponen secara internal atau menyerahkannya kepada pemasok spesialis eksternal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria cepat: bila sebuah proses berinvestasi mahal hanya akan dipakai &lt; 25% waktu kerja dan tidak menyangkut rahasia desain inti, pertimbangkan kuat opsi <em>Buy</em> (dengan tata kelola mutu seperti Buku 60).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik mesin pertanian tidak membeli tungku <em>heat treatment</em> sendiri untuk 200 roda gigi/bulan, melainkan memfokuskan modalnya pada permesinan CNC dan menyerahkan pengerasan ke vendor khusus. Latihan: sebutkan 1 risiko mutu jika proses kritis disubkontrakkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail negosiasi kontrak pengadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan internal Buku 62 dengan rantai pasok Buku 60. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli seluruh mesin khusus untuk setiap langkah proses kecil hanya karena ingin pabrik terlihat 'serba punya'.</p>
  </details>


  <details>
  <summary><h3>C. Langkah 5: Skoring Multi-Kriteria dan Uji Titik Impas</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan analisis biaya kuantitatif ($Q^*$) dengan pertimbangan strategis kualitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan matriks skoring berbobot untuk membandingkan 2–3 kandidat arsitektur sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria umum: Biaya per unit (30%), Fleksibilitas varian (20%), Lead time/WIP (20%), Investasi &amp; risiko pasar (20%), Ketersediaan SDM/teknisi lokal (10%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Weighted decision matrix</em>: tabel pemeringkatan transparan yang mendokumentasikan alasan pemilihan agar tidak bias selera pribadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus skor: $\text{Skor} = \sum (w_i \times s_i)$ dengan skala $s_i = 1–5$ dan $\sum w_i = 1{,}00$. Pastikan setiap angka skor didukung fakta (misal angka $Q^*$, lead time estimasi, dan kesiapan teknisi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun Lini Khusus unggul di biaya unit (skor 5), rendahnya skor fleksibilitas (1) dan tingginya risiko investasi (2) membuat Sistem Sel Modular keluar sebagai pemenang dengan skor total tertinggi. Latihan: sesuaikan bobot kriteria untuk sebuah pabrik baru pembuat komponen keselamatan kendaraan listrik.</p>
    <p><strong>Contoh terhitung:</strong> Dengan bobot kriteria biaya per unit ($w_1 = 0{,}35$), fleksibilitas varian ($w_2 = 0{,}25$), kecepatan perubahan desain ($w_3 = 0{,}20$), dan risiko investasi modal ($w_4 = 0{,}20$): <em>Lini Khusus</em> mendapat skor $(5, 2, 2, 3) \Rightarrow 0{,}35(5) + 0{,}25(2) + 0{,}20(2) + 0{,}20(3) = 1{,}75 + 0{,}50 + 0{,}40 + 0{,}60 = \mathbf{3{,}25}$, sedangkan <em>Sel Modular</em> mendapat skor $(3, 5, 4, 4) \Rightarrow 0{,}35(3) + 0{,}25(5) + 0{,}20(4) + 0{,}20(4) = 1{,}05 + 1{,}25 + 0{,}80 + 0{,}80 = \mathbf{3{,}90}$. Maka Sel Modular unggul $0{,}65$ poin pada skenario campuran produk beragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode AHP matematis lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh evaluasi Bab 2, 7, 8, dan 10. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah-ubah angka bobot tabel setelah melihat hasilnya demi membenarkan mesin favorit seorang manajer.</p>
  </details>


  <details>
  <summary><h3>D. Langkah 6: Menyiapkan Peta Transisi Menuju Fase Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Merancang lantai produksi agar tetap mudah berkembang saat volume naik di tahun ke-3 dan ke-5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi titik pertumbuhan kapasitas tanpa harus membongkar seluruh gedung.</p>
  <h4>Poin bahasan</h4>
  <p>Menyediakan ruang kosong cadangan untuk sel/mesin ke-2; jalur listrik dan udara tekan terukur; merencanakan titik pemicu kapan pabrik harus beralih dari batch → seluler → lini aliran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Growth-ready architecture</em>: perencanaan yang mempermudah ekspansi fisik dan pembaruan aliran seiring matangnya siklus hidup produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemicu tertulis: tetapkan sejak awal, 'Ketika permintaan produk X stabil melampaui 75.000 unit/tahun selama 2 kuartal berturut-turut, kita aktifkan konversi ke lini berdedikasi.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah pabrik makanan menyisakan satu lajur kosong sepanjang 25 meter di sebelah lini batch sehingga ketika ekspor meningkat 2× lipat, lini aliran otomatis langsung dipasang dalam 2 minggu tanpa menghentikan produksi lama. Latihan: sebutkan 2 fasilitas utilitas yang sering lupa disiapkan untuk ekspansi masa depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gambar denah CAD arsitektur pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan transformasi sistem di Bab 13–14. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh semua mesin rapat memblokir satu sama lain hingga saat harus menambah satu mesin baru, seluruh pabrik terpaksa dihentikan dan dibongkar.</p>
  </details>


  <details>
  <summary><h3>E. Ringkasan Daftar Periksa Keputusan Sebelum Investasi</h3></summary>
  <p><strong>Catatan:</strong> Menjadi gerbang pemeriksaan akhir sebelum tanda tangan pembelian mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi 5 pertanyaan akhir penjamin kelayakan pilihan sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Cek: (1) sudah ada profil volume/variasi realistis? (2) sudah dipetakan di Matriks Hayes–Wheelwright? (3) sudah dihitung $Q^*$ dan uji turun 30%? (4) sudah jelas rencana aliran WIP &amp; bottleneck? (5) sudah tersedia rencana SDM/pemeliharaan?</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Investment readiness gate</em>: lima syarat wajib untuk mencegah salah investasi aset produksi berjangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menandatangani PO mesin utama apabila masih ada 1 pertanyaan inti di atas yang jawabannya masih berupa tebakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu pertanyaan sederhana mengenai rencana cadangan SDM teknisi menyelamatkan pabrik di daerah dari membeli lini robotik yang tidak ada teknisi perawatnya. Latihan: tambahkan 1 pertanyaan cek khusus terkait kesiapan bahan baku lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan studi kelayakan perbankan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup panduan pemilihan produk baru sebelum masuk ke konsep seluler dan transformasi di Bab 12–14. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menandatangani pembelian mesin besar tergesa-gesa menjelang akhir tahun anggaran semata agar kuota belanja modal tidak hangus.</p>
  </details>


</details>


<details>
<summary><h2>Bab 12: Produksi Seluler (Cellular Manufacturing) sebagai Jembatan Strategis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana manufaktur seluler berbentuk U menggabungkan fleksibilitas job shop dengan kecepatan dan WIP rendah milik lini aliran.</p>

  <details>
  <summary><h3>A. Konsep Sel Manufaktur Berbentuk U dan Aliran Satu-per-Satu</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana mengelompokkan mesin berbeda dalam satu sel kecil memotong jarak pindah drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan mendasar sel manufaktur dari tata letak fungsional (jobbing/batch).</p>
  <h4>Poin bahasan</h4>
  <p>Satu sel memuat seluruh mesin berurutan yang diperlukan satu keluarga produk (misal potong → bubut → frais → inspeksi); bentuk U memperpendek jarak jalan operator; memudahkan satu operator memegang beberapa mesin (<em>multi-process handling</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cellular manufacturing</em>: pengelompokan mesin berbeda jenis yang didedikasikan untuk menyelesaikan satu keluarga komponen dari awal hingga akhir di satu area kompak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji perbandingan jarak: ukur jarak jalan total satu produk pada tata letak fungsional (sering ratusan meter bolak-balik antar-ruang) dibanding di dalam sel U (biasanya hanya 5–10 meter).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik komponen katup memindahkan 1 mesin bubut, 1 frais, 1 bor, dan 1 gerinda membentuk huruf U; jarak perpindahan komponen turun dari 180 meter menjadi 6 meter dan lead time turun dari 5 hari menjadi 3 jam! Latihan: sebutkan 2 keuntungan bentuk U dibanding garis lurus panjang bagi operator tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan ergonomi detail atau gambar layout skala penuh (milik Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip <em>part family</em> Bab 7 dalam bentuk fisik yang lebih terjangkau dari FMS. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk 500 unit barang di antara dua mesin di dalam sel sehingga keunggulan aliran cepat sel U langsung hilang.</p>
  </details>


  <details>
  <summary><h3>B. Fleksibilitas Kapasitas dengan Menambah/Mengurangi Operator</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan unik sel U dalam menyerap naik-turun permintaan pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bagaimana jumlah operator di dalam sel dapat disesuaikan mengikuti perubahan volume.</p>
  <h4>Poin bahasan</h4>
  <p>Mode permintaan sepi (1 operator berjalan mengelilingi seluruh sel); mode normal (2 operator berbagi setengah lintasan); mode puncak (3 operator); tanpa perlu membeli atau membongkar mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Shojinka (volume flexibility)</em>: kemampuan menyesuaikan jumlah operator pada sebuah sel guna menjaga produktivitas per orang tetap tinggi pada berbagai tingkat permintaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain pintu masuk-keluar: pastikan pintu masuk bahan baku dan pintu keluar barang jadi berdekatan di ujung terbuka huruf U agar 1 operator tunggal dapat sekaligus memuat bahan dan mengeluarkan barang jadi tanpa berjalan jauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika permintaan turun 40%, sel perakitan tetap efisien dengan mengurangi operator dari 3 menjadi 2 orang tanpa memperlambat waktu kerja per orang. Latihan: sebutkan syarat keterampilan operator agar sistem <em>multi-operator</em> ini berhasil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum ketenagakerjaan pemindahan tugas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fleksibilitas volume dengan perlindungan risiko Bab 10. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menciptakan sel yang terputus dinding atau kabel di tengah sehingga operator tidak bebas berpindah mesin saat beban berubah.</p>
  </details>


  <details>
  <summary><h3>C. Mengatur Perubahan Cepat untuk Berbagai Varian Keluarga Produk</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sel tetap lincah melayani banyak pesanan kecil dalam satu hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan perkakas standar dan fixture cepat guna memotong waktu pergantian varian di dalam sel.</p>
  <h4>Poin bahasan</h4>
  <p>Peralatan dan pin pemegang cepat (<em>quick-change fixture</em>); keranjang alat khusus per varian; target waktu ganti varian &lt; 5–10 menit agar sel dapat memproduksi beberapa varian per shift.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Mixed-model cell</em>: sel manufaktur yang mampu menjalankan urutan varian berbeda dalam satu keluarga produk tanpa jeda penyiapan panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah persiapan: pisahkan setup di meja kerja sebelum mesin selesai → pakai dudukan baut seragam → verifikasi 1 unit pertama lalu lanjutkan aliran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah sel pemesinan poros memproduksi 4 panjang poros berbeda dalam satu hari dengan waktu ganti jig hanya 4 menit, memangkas stok barang jadi di gudang sebesar 60%. Latihan: sebutkan 1 hambatan bila satu komponen 'asing' di luar keluarga dipaksa masuk ke dalam sel U.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik SMED tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ideal dari sistem batch menuju aliran ramping (<em>lean flow</em>). Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi sel khusus keluarga produk dengan berbagai pesanan kustom acak sehingga sel kembali berubah menjadi job shop yang semrawut.</p>
  </details>


  <details>
  <summary><h3>D. Peran Penanganan Material Ringan di Dalam Sel</h3></summary>
  <p><strong>Catatan:</strong> Menjaga komponen berpindah mulus tanpa forklift atau tumpukan palet besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat pindah sederhana (gravity rack, roller chute, troli kecil) untuk mendukung aliran seluler.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan rak gravitasi beroda (FIFO flow rack) untuk pemasokan komponen kecil dari luar sel (<em>water spider / mizusumashi</em>); kotak ukuran standar kecil; melarang forklift masuk ke dalam area operator sel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Point-of-use feeding</em>: sistem pemasokan material langsung ke samping stasiun kerja dari sisi luar sel sehingga operator tidak pernah meninggalkan mesin untuk mencari bahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit pergerakan: pantau operator selama 30 menit — jika ia harus berjalan lebih dari 3 langkah keluar sel untuk mengambil kotak bahan atau sekrup, tata ulang rak pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemisahan jalur pasok bahan di belakang sel dengan troli dorong manual memangkas waktu jalan operator sebesar 18% dan meningkatkan keselamatan kerja. Latihan: sebutkan 1 risiko keselamatan bila forklift bebas keluar-masuk di tengah sel perakitan manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan AGV/AMR otomatis penuh (milik buku lanjutan penanganan material).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem produksi dengan prinsip penanganan material bersih. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun sel U yang kompak namun tetap menaruh bahan baku utamanya di gudang berjarak 50 meter.</p>
  </details>


  <details>
  <summary><h3>E. Kapan Seluler Mengalahkan FMS dan Lini Kaku?</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan manufaktur seluler secara jujur di tengah spektrum pilihan biaya dan volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa sel manufaktur manual/semi-otomatis sering menjadi pilihan paling menguntungkan bagi industri menengah Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Modal awal jauh lebih kecil dari FMS penuh; mudah diubah/dipindah seiring perubahan produk; cepat diterapkan (minggu/bulan, bukan tahun); cocok untuk upah tenaga kerja menengah dan volume menengah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cost-effective agility</em>: pencapaian fleksibilitas tinggi dan WIP rendah dengan biaya investasi jauh di bawah otomasi komputer penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiga arah: sebelum membeli FMS mahal, selalu uji dulu apakah target lead time dan biaya per unit sudah bisa dicapai lewat sel U dengan fixture cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik komponen listrik menengah menghemat investasi Rp4 miliar dengan membangun 3 sel U berbiaya Rp600 juta yang berhasil memangkas lead time 70% sama efektifnya. Latihan: sebutkan 2 alasan seluler lebih mudah diadopsi UKM dibanding FMS penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail harga mesin perkakas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan langkah transformasi dari batch ke aliran di Bab 13. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan solusi sederhana sel U hanya karena kurang terlihat canggih dibandingkan lini robot otomatis.</p>
  </details>


</details>


<details>
<summary><h2>Bab 13: Transformasi Sistem: Pindah dari Batch ke Aliran (Case Roadmap)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu langkah praktis memindahkan lini yang sudah telanjur terjebak dalam sistem batch berat menuju aliran ramping tanpa menghentikan pengiriman pelanggan.</p>

  <details>
  <summary><h3>A. Tahap Persiapan: Memilih Keluarga Produk Percontohan (Pilot)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan proyek transformasi pertama aman, terukur, dan cepat memberi bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeleksi satu keluarga produk yang volumenya cukup stabil dan berdampak besar untuk dijadikan proyek <em>pilot</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan analisis <em>Product-Quantity (PQ)</em>; pilih produk yang mewakili 30–50% pendapatan/volume namun sering telat kirim; bentuk tim kecil lintas fungsi (Produksi, Teknik, Mutu, Logistik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pilot line transformation</em>: perombakan terbatas pada satu lini terpilih untuk menguji desain aliran baru dan melatih tim sebelum diperluas ke seluruh pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan awal: catat kondisi baseline (lead time aktual, jarak tempuh meter, total unit WIP, luas lantai terpakai, dan output per orang-jam) sebelum menggeser satu mesin pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 150 SKU pabrik peralatan dapur, dipilih keluarga 8 ukuran panci yang menyumbang 45% volume sebagai pilot pertama perombakan aliran. Latihan: sebutkan 3 angka baseline wajib yang harus diukur sebelum menggeser mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas restrukturisasi korporat besar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode <em>plant-within-a-plant</em> Bab 2 ke lapangan nyata. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membongkar seluruh mesin di pabrik secara serentak pada satu akhir pekan sehingga pengiriman ke pelanggan macet berminggu-minggu.</p>
  </details>


  <details>
  <summary><h3>B. Simulasi Kertas &amp; Kardus (Mock-Up Layout) Sebelum Memindah Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menemukan cacat desain tata letak sel baru secara murah sebelum mengeluarkan biaya sewa crane.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji jalan simulasi menggunakan kotak kardus dan lakban lantai.</p>
  <h4>Poin bahasan</h4>
  <p>Menandai posisi mesin dengan lakban warna di ruang kosong; mensimulasikan operator berjalan mengikuti urutan perakitan; menguji akses perawatan, pintu darurat, dan jalur troli material.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cardboard mock-up</em>: pengujian fisik berbiaya sangat rendah atas posisi kerja dan aliran sel baru bersama operator langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat 2 jam: susun meja kerja sementara → minta operator memeragakan pembuatan 3 unit produk nyata → catat titik sempit, benturan siku, atau langkah balik tak perlu → perbaiki posisi lakban seketika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulasi kardus mengungkap bahwa arah pintu lemari listrik menghalangi jalur operator ke mesin ketiga — diperbaiki dalam 5 menit di atas lakban alih-alih membongkar ulang fondasi beton. Latihan: sebutkan 2 manfaat melibatkan operator dalam sesi <em>mock-up</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak simulasi 3D pabrik digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan tata letak mahal sebelum eksekusi fisik. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat desain aliran baru sendirian di layar komputer lalu langsung menyuruh teknisi memindahkan mesin berat tanpa uji bersama operator.</p>
  </details>


  <details>
  <summary><h3>C. Membangun Penyangga Transisi (Safety Bank) Selama Pemindahan</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pelanggan dari gangguan pasokan selama akhir pekan pergeseran mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran stok sementara yang dibutuhkan untuk menjembatani waktu pemindahan.</p>
  <h4>Poin bahasan</h4>
  <p>Membangun stok jadi 1–2 minggu sebelum hari pemindahan; menyiapkan jadwal kerja teknisi listrik/angin/mekanik; uji jalan produksi (<em>dry run</em>) sebelum masuk jam kerja Senin pagi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Transition safety bank</em>: cadangan produk sementara guna memastikan pengiriman pelanggan tetap mulus 100% selama lini sedang dirakit ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan sederhana: $\text{Stok Transisi} = \text{Laju Kirim Harian} \times (\text{Hari Pindah} + \text{Hari Uji Coba/Cadangan})$. Tambahkan margin aman minimal 20%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pengiriman 500 unit/hari dan perombakan dijadwalkan Jumat–Minggu (2 hari kerja terdampak + 1 hari uji coba = 3 hari), siapkan stok penyangga minimal $500 \times 3 \times 1{,}2 = 1.800\,\text{unit}$. Latihan: hitung stok penyangga bila laju kirim 800 unit/hari dan pergeseran memakan 4 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas asuransi risiko konstruksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kepercayaan pelanggan seperti pada transisi pemasok di Buku 60. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pembongkaran mesin tanpa membangun stok penyangga karena terlalu percaya jadwal teknisi pasti selesai tepat waktu.</p>
  </details>


  <details>
  <summary><h3>D. Menjalankan Sistem Tarik Sederhana (WIP Cap / Kanban) di Jalur Baru</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lini baru kembali penuh dengan tumpukan barang lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas maksimum kotak WIP di antara stasiun kerja (<em>CONWIP / Kanban</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Menetapkan kotak persegi bertanda pita lantai (maksimum 1 atau 2 unit/kotak di antara mesin); aturan 'jika kotak penuh, stasiun hulu <strong>berhenti</strong> dan bantu atau tunggu' — mencegah penumpukan berlebih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>WIP cap (Constant WIP)</em>: batas fisik tegas atas jumlah maksimum barang setengah jadi yang diizinkan berada di dalam suatu sistem aliran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan dengan Little's Law (Bab 8): bila throughput target 30 unit/jam dan lead time yang diinginkan 1 jam, kunci jumlah total kartu/kotak di dalam jalur maksimal tepat 30 unit (ditambah margin kecil sesuai variasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu tanda persegi biru di lantai bertuliskan 'MAKS 1 KERANJANG' langsung melatih mata seluruh operator dan supervisor untuk mengendalikan WIP tanpa perlu menghitung ulang spreadsheet. Latihan: jelaskan mengapa stasiun hulu harus berhenti saat kotak penyangga di depannya sudah penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kartu e-Kanban digital kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoperasikan secara nyata rumus Hukum Little dari Bab 8. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan mesin ke bentuk seluler namun tetap membiarkan operator menumpuk 10 palet di setiap celah mesin sehingga WIP tetap sama besar.</p>
  </details>


  <details>
  <summary><h3>E. Evaluasi 30–60 Hari Pasca-Transformasi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur hasil nyata dan menyempurnakan hambatan kecil di lini baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pencapaian sebelum-sesudah secara jujur menggunakan 5 metrik inti.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan: Lead time (turun), Total WIP (turun), Jarak tempuh (turun), Produktivitas (unit/jam-orang naik), dan Keluhan cacat mutu (turun karena cepat terdeteksi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Post-implementation review</em>: pemeriksaan formal guna memastikan sel baru benar-benar bekerja lebih baik dan mengidentifikasi kebutuhan penyesuaian halus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat papan perbandingan 'Sebelum vs Sesudah' tepat di samping sel pilot — perlihatkan keberhasilan nyata tersebut untuk membangun antusiasme sebelum memulai gelombang transformasi ke-2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 45 hari pasca-transformasi, lead time turun dari 6 hari ke 6 jam, WIP turun 72%, jarak pindah turun 92%, dan cacat terdeteksi dalam hitungan menit bukan hari. Latihan: sebutkan 1 hambatan sosial yang sering muncul pada minggu pertama beroperasinya sel aliran baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambah kalkulasi baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup panduan transformasi praktis menuju topik sistem hibrida dan fleksibilitas di Bab 14–15. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi keberhasilan transformasi hanya dari tampilan rapi cat lantai tanpa mengukur penurunan lead time dan WIP aktual.</p>
  </details>


</details>


<details>
<summary><h2>Bab 14: Menata Sistem Hibrida dan Pabrik Multi-Produk (Plant-within-a-Plant)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah realitas bahwa mayoritas pabrik besar tidak memakai satu sistem murni, melainkan merangkai sistem berbeda secara harmonis.</p>

  <details>
  <summary><h3>A. Contoh Hibrida Populer: Batch di Hulu, Aliran di Hilir</h3></summary>
  <p><strong>Catatan:</strong> Memahami arsitektur dua tahap yang paling banyak digunakan pabrik komponen di Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang titik pemisah (<em>decoupling point</em>) antara area proses batch dan lini perakitan aliran.</p>
  <h4>Poin bahasan</h4>
  <p>Area stamping/injeksi/bubut berjalan batch (karena waktu ganti cetakan) → supermarket komponen terkendali (<em>decoupling buffer</em>) → lini perakitan akhir berjalan aliran satu-per-satu mengikuti pesanan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Customer Order Decoupling Point (CODP)</em>: titik persediaan penyangga tempat proses hulu yang dipicu ramalan (batch) bertemu dengan proses hilir yang dipicu pesanan aktual pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain supermarket: isi supermarket hanya oleh komponen standar berulang (<em>runners</em>); batasi ruang fisik agar tidak berubah menjadi gudang raksasa tak terkendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik elektronik memproduksi berbagai PCB secara batch besar lalu menyimpannya di rak supermarket sebelum dirakit akhir mengikuti warna dan bahasa permintaan pesanan pelanggan. Latihan: sebutkan 1 alasan kuat meletakkan supermarket di antara area stamping dan perakitan akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus optimasi safety stock multi-eselon penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 (batch) dan Bab 5 (massal) menjadi satu desain pabrik utuh. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kedua area mendorong barang secepat mungkin tanpa titik pemisah terkendali sehingga rak supermarket meluap.</p>
  </details>


  <details>
  <summary><h3>B. Memisahkan Jalur Runners, Repeaters, dan Strangers (RRS)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi kelancaran lini produk unggulan dari gangguan pesanan kecil tak rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan SKU pabrik ke dalam kelompok RRS untuk diarahkan ke sistem yang cocok.</p>
  <h4>Poin bahasan</h4>
  <p>Runners (frekuensi sangat rutin, volume tinggi → lini aliran khusus/sel khusus); Repeaters (berulang teratur mingguan/bulanan → sel fleksibel/batch terkendali); Strangers (jarang/pesanan khusus → bengkel jobbing/make-to-order).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>RRS segmentation</em>: pengelompokan produk berdasarkan keteraturan frekuensi permintaan agar setiap kelompok mendapat perlakuan sistem paling pas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: hitung frekuensi kemunculan pesanan tiap SKU selama 52 minggu terakhir; produk yang dipesan &gt; 40 minggu/tahun masuk <em>Runners</em>, 10–40 minggu masuk <em>Repeaters</em>, &lt; 10 minggu masuk <em>Strangers</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 120 jenis pegas yang diproduksi pabrik, hanya 12 SKU merupakan <em>Runners</em> (65% volume). Mengalihkan 12 SKU itu ke jalur tersendiri membuat sisa bengkel jauh lebih tenang dan cepat melayani pesanan khusus. Latihan: tentukan kategori RRS untuk produk edisi terbatas yang dipesan 2 kali setahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan penjualan/diskon penghapusan SKU lama.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemisahan sistem dengan Matriks Hayes–Wheelwright Bab 2. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan produk 'strangers' ke dalam lini cepat karena alasan 'mesinnya sedang dekat' hingga merusak irama seluruh pesanan besar.</p>
  </details>


  <details>
  <summary><h3>C. Mengelola Perubahan Campuran Produk (Product Mix Shift)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga arsitektur hibrida tetap cocok seiring berubahnya tren selera pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan tinjauan ulang portofolio RRS tahunan guna memindahkan SKU naik/turun kelas.</p>
  <h4>Poin bahasan</h4>
  <p>Produk baru yang awalnya <em>stranger</em> dapat berkembang menjadi <em>runner</em>; produk tua menurun dari lini khusus kembali ke batch kecil; pentingnya fleksibilitas batas zona.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Annual portfolio rebalancing</em>: penyesuaian berkala pengelompokan lini agar tata letak pabrik tidak tertinggal dari realitas pasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tahunan: jalankan ulang analisis PQ &amp; RRS tiap akhir tahun → tandai SKU yang melintasi ambang volume → jadwalkan relokasi bertahap pada liburan produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: varian warna putih yang dulu terlaris turun drastis sementara varian abu-abu melonjak 3× lipat; penyesuaian tahunan memindahkan varian abu-abu ke sel berdedikasi utama. Latihan: sebutkan 1 dampak jika pengelompokan RRS tidak pernah ditinjau ulang selama 5 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis tren pemasaran digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keselarasan siklus hidup produk sepanjang waktu. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan lini berdedikasi mahal tetap dikuasai oleh produk lama yang penjualannya tinggal seperempat dari masa kejayaannya.</p>
  </details>


  <details>
  <summary><h3>D. Menjaga Aliran Informasi Bersih Antar-Sub-Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kekacauan jadwal di batas pertemuan area batch dan lini aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan aturan pelepasan pesanan antara area hulu dan hilir pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Hanya jadwalkan lini perakitan akhir (<em>pacemaker process</em>); gunakan sinyal tarik (kanban) dari supermarket untuk memberi tahu area batch hulu kapan harus memproduksi lagi; larang penjadwalan terpisah yang saling bertabrakan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pacemaker process</em>: satu titik tunggal dalam aliran produksi yang menerima jadwal langsung dari pesanan pelanggan dan menjadi pengatur irama seluruh sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas: hindari menjadwalkan 5 departemen berbeda sekaligus di spreadsheet terpisah; pusatkan jadwal utama di hilir dan tarik hulu secara proporsional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika lini perakitan akhir menarik 1 kotak braket, sinyal elektronik/kartu langsung memberi tanda ke area stamping untuk mencetak 1 lot pengganti sehingga stok tetap stabil. Latihan: sebutkan 1 masalah klasik bila stamping dan perakitan diberi jadwal bulanan yang tidak sinkron.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan software MRP/ERP penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat kembali konsep aliran informasi dari Bab 1. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan area hulu melebihi kemampuan serap lini hilir hanya agar angka utilisasi mesin hulu terlihat tinggi di laporan mingguan.</p>
  </details>


  <details>
  <summary><h3>E. Ringkasan Desain Hibrida yang Sehat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan integrasi beberapa sistem di bawah satu atap tetap mudah dikelola manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kejelasan batas tanggung jawab dan indikator kinerja tiap sub-sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator berbeda per zona (lini aliran diukur <em>takt adherence &amp; output/jam</em>; area jobbing diukur <em>on-time delivery &amp; lead time</em>; area batch diukur <em>setup time &amp; kepatuhan supermarket</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Differentiated KPI</em>: penetapan metrik kinerja yang sesuai dengan karakter masing-masing zona agar tidak memicu perilaku salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit metrik: pastikan area jobbing tidak dihukum dengan KPI kecepatan unit massal, dan area lini massal tidak dipaksa menerima pesanan kustom mendadak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manajer pabrik membagi papan kinerja menjadi dua: zona Lini Cepat (fokus OEE &amp; output) dan zona Bengkel Kustom (fokus ketepatan janji kirim &amp; responsivitas). Latihan: sebutkan 1 risiko jika semua zona pabrik dipaksa mengejar satu KPI 'tonase output terbesar'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem penilaian bonus karyawan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek desain hibrida sebelum memasuki topik transisi digital dan otomasi di Bab 15–16. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat pembagian sub-pabrik yang terlalu terpecah (silo) sehingga kedua tim enggan berbagi alat atau membantu saat darurat.</p>
  </details>


</details>


<details>
<summary><h2>Bab 15: Kesiapan Menuju Otomasi Aliran dan Industri 4.0</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjadi jembatan terukur dari penataan sistem produksi fisik (Buku 62) menuju otomasi aliran penuh (Buku 68).</p>

  <details>
  <summary><h3>A. Otomasi Setelah Proses Stabil, Bukan Sebelumnya</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemborosan investasi besar untuk mengotomatisasi pemborosan yang masih kacau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi urutan kematangan sebelum merekomendasikan robot, konveyor otomatis, atau AGV.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan wajib: (1) Pilih sistem &amp; tata aliran fisik bersih; (2) Pangkas WIP &amp; stabilkan mutu; (3) Standarkan kerja operator; (4) Baru otomatisasi gerakan berulang bernilai tambah rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Automate-after-stabilize</em>: prinsip rekayasa bahwa otomasi mempercepat sistem yang sudah ada — jika sistemnya kacau, otomasi hanya menghasilkan produk cacat lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesiapan: pastikan sel atau lini yang akan diotomasi sudah mencapai tingkat cacat rendah (&lt; 1%) dan prosedur pergantian varian sudah terdokumentasi rapi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah pabrik mengotomasi stasiun perakitan sebelum memperbaiki cacat komponen pemasok; alhasil lengan robot terus macet setiap 15 menit karena komponen tidak pas. Latihan: sebutkan 2 langkah persiapan wajib sebelum mengganti troli dorong manual dengan robot pemindah (AGV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman robotika atau perangkat keras otomasi (milik Buku 68).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 62 dengan kesiapan mutu Buku 60–61 dan otomasi Buku 68. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli lengan robot mahal untuk menutupi ketidakjelasan aliran material dan lamanya waktu tunggu informasi.</p>
  </details>


  <details>
  <summary><h3>B. Digitalisasi Pelacakan WIP dan Status Aliran Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat ketepatan data untuk perhitungan Hukum Little dan deteksi bottleneck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan manfaat sensor hitung sederhana atau pemindaian barcode pada batas masuk/keluar sel.</p>
  <h4>Poin bahasan</h4>
  <p>Pemindaian barcode/RFID saat masuk &amp; keluar stasiun; perhitungan WIP, Throughput, dan Lead Time otomatis; peringatan dini saat antrean bottleneck melampaui ambang batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Real-time flow visibility</em>: ketersediaan data posisi dan jumlah antrean secara langsung guna menggantikan hitungan tangan harian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bertahap murah: mulai dari pemindai barcode USB sederhana di titik awal dan akhir lini (menggantikan catatan kertas), sebelum berinvestasi pada sistem sensor IoT penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan memindai kartu PO saat masuk dan keluar bengkel CNC, manajer langsung melihat jumlah WIP aktual dan mengidentifikasi antrean menumpuk 2 hari lebih cepat. Latihan: sebutkan 2 manfaat langsung pelacakan real-time terhadap akurasi janji kirim ke pelanggan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur basis data cloud atau keamanan siber pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemantauan kuantitatif Bab 8 dan 9. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor mahal di seluruh 50 mesin tanpa pernah menggunakan datanya untuk mengatur batas WIP.</p>
  </details>


  <details>
  <summary><h3>C. Mengenali Batas Otomasi Kaku pada Pasar yang Berubah Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kewaspadaan strategis agar pabrik tidak kehilangan kelincahan di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ketahanan investasi otomasi kaku vs sistem modular fleksibel ketika umur produk makin pendek.</p>
  <h4>Poin bahasan</h4>
  <p>Siklus hidup produk elektronik dan otomotif yang makin singkat (2–4 tahun); risiko investasi lini khusus belum balik modal saat model sudah berganti; nilai strategis sel fleksibel &amp; kolaboratif (cobot).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Product-cycle mismatch risk</em>: ancaman finansial ketika umur ekonomis mesin lebih panjang daripada umur komersial produk yang dibuatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman: hitung apakah masa balik modal otomasi khusus jauh lebih pendek (misal &le; 50%) dibanding proyeksi sisa umur produk di pasar; bila tidak, utamakan peralatan fleksibel yang dapat dipakai ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini perakitan yang fleksibel menggunakan meja modular dan cobot ringan dapat diatur ulang hanya dalam 1 minggu saat model produk berganti generasi. Latihan: sebutkan 1 alasan mengapa pabrik komponen kendaraan listrik cenderung menghindari otomasi transfer kaku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi teknis cobot komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan analisis risiko Bab 7 dan 10. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun lini khusus berumur 10 tahun untuk memproduksi aksesori tren musiman yang hanya bertahan 18 bulan.</p>
  </details>


  <details>
  <summary><h3>D. Menyiapkan Keterampilan SDM Mendampingi Sistem Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan investasi sistem modern tidak mangkrak karena kurangnya kemampuan operator dan teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rencana pengembangan keterampilan paralel sebelum transisi sistem berjalan.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran kompetensi dari kerja otot menuju pemantauan proses, penanganan gangguan cepat, dan analisis data aliran; risiko ketergantungan penuh pada vendor luar jika teknisi internal tidak dilatih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Workforce readiness</em>: kesiapan teknis dan mental pekerja lantai produksi untuk mengoperasikan dan merawat sistem baru dengan percaya diri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi waktu: sisihkan minimal 10% anggaran investasi sistem baru khusus untuk pelatihan langsung dan pendampingan teknis selama 3 bulan pertama pasca-go-live.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik komponen plastik yang melatih 4 teknisi pemeliharaannya selama masa perakitan sel baru berhasil memangkas waktu perbaikan gangguan hingga 80% tanpa menunggu teknisi vendor luar kota. Latihan: sebutkan 2 ketakutan umum operator saat mendengar rencana otomasi dan cara menjawabnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan manajemen SDM korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi faktor manusia dari Bab 5 dan 6. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membeli mesin otomatis berarti tidak lagi membutuhkan teknisi berkeahlian tinggi di pabrik.</p>
  </details>


  <details>
  <summary><h3>E. Jembatan Menuju Buku 68 (Otomasi Aliran Penuh)</h3></summary>
  <p><strong>Catatan:</strong> Menandai batas akhir cakupan penataan sistem produksi di Buku 62.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum prasyarat yang harus terpenuhi sebelum masuk ke kajian otomasi penuh di Buku 68.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar prasyarat lulus Buku 62: peta RRS jelas, bottleneck terkendali, WIP cap berjalan, lead time stabil, dan uji biaya/sensitivitas lulus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Automation handover checklist</em>: gerbang verifikasi sebelum melangkah dari tata kelola aliran menuju rekayasa otomasi terintegrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta seri: selesaikan penataan fisik dan sistem aliran (Buku 62), dalami layout detail (Buku 06) dan penjadwalan (Buku 07) bila perlu, lalu lanjutkan ke otomasi penuh (Buku 68).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik yang lolos kelima prasyarat di atas terbukti mencapai ROI proyek otomasi jauh lebih cepat dibanding pabrik yang melompat langsung. Latihan: sebutkan 3 buku pasangan yang melengkapi Buku 62 di cabang Teknik Produksi dan Manufaktur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isi teknis Buku 68.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketegasan batas cakupan seri. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan buku tata kelola sistem produksi ini untuk menggantikan buku panduan desain PLC atau robotika industri.</p>
  </details>


</details>


<details>
<summary><h2>Bab 16: Studi Kasus Terpadu: Penataan Ulang Pabrik Komponen Menengah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menampilkan satu perjalanan lengkap penerapan seluruh konsep Buku 62 pada pabrik komponen logam lokal di Indonesia.</p>

  <details>
  <summary><h3>A. Profil Pabrik Awal: Terjebak Sistem Batch Kacau</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan gejala klasik pabrik bertumbuh cepat yang tata letaknya tidak lagi sesuai volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tanda-tanda ketidakcocokan sistem produksi dari data operasional pabrik kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik memproduksi 60 SKU braket &amp; fitting; tata letak fungsional (area potong, tekan, las, poles terpisah jauh); lead time membengkak 15 hari kerja; WIP menggunung Rp1,8 miliar; sering lembur namun pengiriman tetap terlambat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Growing pains diagnosis</em>: kondisi umum pabrik menengah yang masih memakai pola bengkel kecil saat omzetnya sudah melonjak berkali-kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi awal: (1) lakukan analisis Pareto PQ &amp; RRS; (2) ukur rata-rata WIP dan TH untuk menghitung lead time Hukum Little; (3) plot keluarga produk pada Matriks Hayes–Wheelwright.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh temuan awal: 10 SKU teratas menyumbang 68% total volume tahunan (<em>Runners</em>), tetapi masih diproduksi bercampur aduk dengan 50 pesanan kecil lainnya dalam ukuran batch raksasa. Latihan: di posisi mana pabrik ini berada pada Matriks Hayes–Wheelwright?</p>
  <h4>Batas Cakupan</h4>
  <p>Data kasus bersifat simulasi edukatif berbasis pola nyata industri manufaktur nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, 2, 4, dan 8 dalam satu skenario nyata. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pabrik 'kekurangan luas gedung' dan menyewa gudang tambahan sebelum membersihkan penumpukan WIP.</p>
  </details>


  <details>
  <summary><h3>B. Diagnosis Kuantitatif: Hukum Little dan Bottleneck</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dengan angka mengapa waktu kirim selalu meleset meski mesin terlihat sibuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca angka WIP, throughput, dan kapasitas stasiun untuk menemukan akar kelambatan.</p>
  <h4>Poin bahasan</h4>
  <p>Area las ditemukan sebagai bottleneck (kapasitas 320 unit/hari vs kebutuhan 360 unit/hari karena waktu setup lama 45 menit/model); rata-rata WIP di lantai = 4.800 unit; throughput rata-rata = 320 unit/hari → lead time = $4.800 / 320 = 15\,\text{hari kerja}$!</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quantitative diagnosis</em>: pembuktian matematis yang langsung menunjuk titik perbaikan dengan dampak terbesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target awal: pisahkan 10 SKU Runners → bentuk 1 sel U terpadu → pangkas setup las dari 45 menit ke 10 menit → kunci WIP cap sel menjadi 960 unit (target lead time 3 hari kerja!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhitungan sederhana Hukum Little meyakinkan manajemen bahwa mengurangi tumpukan WIP adalah kunci memangkas waktu kirim dari 15 hari menjadi 3 hari tanpa kehilangan output. Latihan: berapa throughput harian baru bila kapasitas bottleneck las berhasil dinaikkan menjadi 400 unit/hari?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan shift individu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung Bab 8 dan Bab 9. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah jam lembur di area potong (hulu) padahal bottleneck sebenarnya berada di area las (tengah).</p>
  </details>


  <details>
  <summary><h3>C. Desain Arsitektur Baru: PWP Hibrida (1 Sel Runners + 1 Area Fleksibel)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan solusi terukur tanpa investasi FMS miliaran rupiah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan pemilihan arsitektur hibrida modular dibanding membeli satu lini khusus kaku.</p>
  <h4>Poin bahasan</h4>
  <p>10 SKU Runners (volume tinggi, rutin) dipindah ke 1 sel aliran U (potong → tekan → las → cek) dengan <em>WIP cap</em> ketat; 50 SKU Repeaters/Strangers tetap dikerjakan di area batch terpisah dengan penjadwalan berbasis janji kirim.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pragmatic PWP solution</em>: solusi menengah berbiaya wajar yang memulihkan kecepatan dan ruang lantai tanpa mengambil risiko modal besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji biaya $Q^*$: volume gabungan 10 SKU Runners (90.000 unit/thn) sudah melewati titik impas sel U (40.000 unit/thn) dengan biaya modal hanya Rp350 juta (jauh lebih aman daripada FMS Rp4 miliar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan memisahkan dua aliran kerja, keluhan jadwal saling potong antar-pesanan besar dan pesanan kecil langsung hilang total. Latihan: sebutkan 1 keuntungan membiarkan 50 SKU kecil tetap di area batch terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan mekanis fixture las rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan prinsip Bab 10, 12, dan 14. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa seluruh 60 SKU masuk ke dalam satu sel aliran sehingga waktu ganti model terus mengganggu produksi utama.</p>
  </details>


  <details>
  <summary><h3>D. Eksekusi Transformasi Akhir Pekan dan Pemulihan 60 Hari</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan urutan aman pergeseran mesin dan penegakan batas WIP baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keberhasilan transisi berdasarkan perbandingan metrik sebelum-sesudah.</p>
  <h4>Poin bahasan</h4>
  <p>Stok penyangga transisi 4 hari dibangun → simulasi kardus selesai → mesin digeser saat libur akhir pekan → WIP cap lakban lantai diterapkan → dipantau 60 hari penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Verified turnaround</em>: bukti perbaikan operasional yang terukur konsisten selama dua bulan penuh setelah perubahan fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil akhir terukur: Lead time rata-rata turun <strong>15 hari → 3,2 hari</strong> (−79%); Nilai WIP turun <strong>Rp1,8 miliar → Rp450 juta</strong> (membebaskan kas Rp1,35 miliar!); OTD pelanggan naik <strong>72% → 97%</strong>; jarak pindah barang turun 85%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kas sebesar Rp1,35 miliar yang berhasil dibebaskan dari pengurangan WIP langsung menutup biaya investasi sel U (Rp350 juta) hampir 4 kali lipat! Latihan: hitung rasio perbandingan kas WIP yang bebas terhadap biaya investasi perombakan sel.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka simulasi harus selalu diverifikasi ulang oleh Finance pada proyek nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perjalanan kasus dengan bukti finansial kuat seperti Bab 10. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan kas yang baru dibebaskan dari WIP untuk kembali menimbun stok bahan baku berlebih yang tidak dibutuhkan.</p>
  </details>


  <details>
  <summary><h3>E. Pelajaran Utama dan Replikasi ke Gelombang 2</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan apa yang paling menentukan keberhasilan transformasi sistem produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 3 pelajaran terpenting dari kasus pabrik komponen menengah.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan Runners vs Strangers paling berdampak; perbaikan setup di bottleneck lebih murah daripada beli mesin baru; mengunci WIP cap fisik menjaga lead time tidak kembali membengkak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Systemic takeaway</em>: prinsip sederhana namun tangguh yang dapat direplikasi di pabrik komponen maupun perakitan lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah lanjutan gelombang 2: setelah sel U Runners stabil 90 hari, gunakan tim yang sudah terlatih untuk menertibkan 20 SKU Repeaters terbesar berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik tersebut sukses mempertahankan lead time 3 hari selama 2 tahun berturut-turut dan memenangkan kontrak ekspor baru berkat keandalan pengiriman 97%. Latihan: pilih 1 pelajaran kasus yang paling relevan dengan kondisi lingkungan kerja Anda saat ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambah teori baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ringkasan daftar periksa diagnostik di Bab 17–18. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil luar biasa tersebut hanya mungkin dicapai dengan membeli perangkat lunak ERP atau robot baru.</p>
  </details>


</details>


<details>
<summary><h2>Bab 17: Lima Kesalahan Fatal dalam Menata Sistem Produksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum jebakan keputusan klasik yang sering menghabiskan miliaran rupiah modal pabrik tanpa memperbaiki kinerja pengiriman.</p>

  <details>
  <summary><h3>A. Salah Diagnosis: Membeli Mesin Baru Sebelum Memahami Bottleneck</h3></summary>
  <p><strong>Catatan:</strong> Menghindari belanja modal sia-sia pada stasiun yang sebenarnya memiliki kapasitas longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala belanja mesin yang didorong keluhan lokal, bukan data kapasitas sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh mempercepat mesin potong padahal antrean menumpuk di las; perhitungan kapasitas efektif wajib sebelum pengajuan investasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>False bottleneck spending</em>: pemborosan modal akibat meningkatkan kapasitas stasiun non-pembatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan rem: sebelum menyetujui PO mesin baru, wajib lampirkan data kapasitas efektif seluruh stasiun dan bukti posisi antrean terpanjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik menyelamatkan anggaran Rp1,2 miliar dengan membatalkan pembelian mesin potong baru setelah bukti menunjukkan bottleneck sebenarnya adalah waktu ganti model di mesin tekuk. Latihan: sebutkan 1 tanda bahwa sebuah usulan mesin baru belum melewati analisis bottleneck.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur persetujuan pengadaan perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pelajaran Bab 9. Sumber: [S4] Project Production Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui permintaan mesin tambahan hanya karena kepala departemen bersuara paling keras di rapat.</p>
  </details>


  <details>
  <summary><h3>B. Menumpuk WIP untuk 'Menjaga Semua Orang Tetap Sibuk'</h3></summary>
  <p><strong>Catatan:</strong> Membongkar kebiasaan keliru mengejar utilisasi lokal tinggi di atas kelancaran pengiriman total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kerugian finansial dan waktu kirim akibat memaksimalkan kesibukan mesin non-bottleneck.</p>
  <h4>Poin bahasan</h4>
  <p>Semakin tinggi WIP → semakin panjang lead time (Little's Law); makin lambat mendeteksi cacat mutu; makin sesak lantai kerja dan makin sering barang hilang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Local efficiency trap</em>: jebakan mengejar angka efisiensi 100% di setiap stasiun terpisah sambil mengorbankan kecepatan keseluruhan pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah cara ukur: beri penghargaan atas kelancaran aliran dan kecepatan waktu kirim (OTD) — bukan atas tumpukan output setengah jadi yang belum terjual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator mesin bubut yang terus mencetak komponen yang belum dibutuhkan perakitan hanya memakan listrik, modal bahan baku, dan ruang lantai. Latihan: jelaskan mengapa menghentikan sementara stasiun hulu yang sudah memenuhi <em>WIP cap</em> adalah keputusan yang benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori antrean matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan prinsip Hukum Little Bab 8. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Memarahi operator hulu yang sedang menunggu instruksi tarik padahal kotak penyangga di depannya sudah penuh.</p>
  </details>


  <details>
  <summary><h3>C. Otomasi Dini pada Produk yang Belum Stabil (Below Diagonal)</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan kembali bahaya mengunci modal ke lini kaku sebelum pasar terbukti matang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali risiko investasi lini khusus ketika desain atau volume masih berfluktuasi.</p>
  <h4>Poin bahasan</h4>
  <p>Referensi kembali Matriks Hayes–Wheelwright (bawah diagonal); kerugian ganti desain mendadak; alternatif bertahap menggunakan sel fleksibel modular.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Premature rigidity</em>: kehilangan kelincahan bersaing akibat terlalu cepat mengunci proses ke peralatan khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tes kehati-hatian: apakah volume aktual sudah konsisten di atas titik impas $Q^*$ selama minimal 1 tahun penuh dan desain sudah terkunci (tidak ada ECN besar)?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah produsen kemasan terburu-buru membeli lini cetak berdedikasi untuk satu pelanggan besar; saat pelanggan tersebut mengganti desain tutup tahun berikutnya, lini mahal tersebut mangkrak. Latihan: sebutkan 1 strategi pengaman saat volume pasar belum pasti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum pembatalan kontrak pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pelajaran Bab 2, 7, dan 10. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Terpukau oleh pameran teknologi otomasi tanpa menghitung titik impas kapasitas aktual pabrik sendiri.</p>
  </details>


  <details>
  <summary><h3>D. Mencampur Produk Runners dan Strangers dalam Satu Jalur</h3></summary>
  <p><strong>Catatan:</strong> Menjaga disiplin pemisahan agar pesanan darurat tidak menghancurkan jadwal besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kerugian waktu ganti model akibat memotong jalur produk unggulan.</p>
  <h4>Poin bahasan</h4>
  <p>Efek bola salju keterlambatan akibat menyisipkan pesanan khusus 10 unit; pemisahan fisik atau slot waktu khusus bagi pesanan tidak rutin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Schedule thrashing</em>: kerugian efisiensi berantai karena jalur produksi terus-menerus dihentikan untuk berganti varian secara tak terencana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pagar: tentukan kuota slot waktu (misal khusus hari Jumat sore) atau sel terpisah bagi pesanan kecil sehingga jalur utama berjalan tenang sepanjang Senin–Kamis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu pesanan darurat 50 unit yang dipaksa menyela lini cepat memakan waktu setup 3 jam pulang-pergi dan menunda pengiriman 2.000 unit pelanggan utama. Latihan: sebutkan 1 cara adil melayani pesanan kecil tanpa merusak jadwal lini utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan penalti pesanan darurat tim penjualan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan konsep PWP dan RRS di Bab 14. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima seluruh permintaan sisipan mendadak di lantai pabrik tanpa mengecek biaya kehilangan output pelanggan reguler.</p>
  </details>


  <details>
  <summary><h3>E. Mengabaikan Pemeliharaan &amp; Mutu pada Lini Aliran Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa lini massal dan kontinu tidak tahan terhadap gangguan kecil berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa keunggulan biaya lini aliran bisa langsung hilang akibat keandalan rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Satu kerusakan mesin menghentikan seluruh lini (<em>starving &amp; blocking</em>); satu cacat berulang langsung menghasilkan ratusan scrap dalam hitungan menit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Fragility of lean flow</em>: semakin rapat dan cepat sebuah aliran (makin kecil WIP), semakin tinggi tuntutan terhadap stabilitas mesin dan mutu bahan baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinergi wajib: jangan menurunkan penyangga WIP ke titik ekstrem sebelum program pemeliharaan preventif dan pengendalian mutu pemasok (Buku 60) berjalan baik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lini pengisian minuman 20.000 botol/jam, penyumbatan kecil 10 menit pada nozzle melahap output 3.333 botol yang tidak tergantikan. Latihan: sebutkan 2 pilar pendukung wajib agar lini aliran ramping dapat beroperasi mulus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teknis pemeliharaan RCM.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 62 dengan Buku 60–61 dan rumpun Keandalan. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S8] Groover (2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Meniru tata letak lini ramping perusahaan kelas dunia tanpa membangun disiplin perawatan mesin dan kualitas yang setara.</p>
  </details>


</details>


<details>
<summary><h2>Bab 18: Daftar Periksa Diagnostik &amp; Peta Jalan Seri Produksi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup memberi alat evaluasi mandiri cepat bagi pembaca untuk menilai kondisi sistem produksinya sendiri dan melangkah ke buku lanjutan yang tepat.</p>

  <details>
  <summary><h3>A. Daftar Periksa Diagnostik Sistem Produksi (10 Pertanyaan)</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca mendeteksi dalam 15 menit apakah sistem pabriknya sedang sehat atau melenceng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit mandiri atas kesesuaian produk, aliran, bottleneck, dan WIP di tempat kerjanya.</p>
  <h4>Poin bahasan</h4>
  <p>Sepuluh poin cek ya/tidak: (1) pemetaan PQ/RRS ada? (2) selaras dengan Matriks Hayes–Wheelwright? (3) bottleneck teridentifikasi? (4) setup di bottleneck dikendalikan? (5) WIP cap fisik terpasang? (6) lead time diukur pakai Little's Law? (7) Runners dipisah dari Strangers? (8) titik impas $Q^*$ dihitung sebelum beli mesin? (9) KPI sesuai karakter zona? (10) aliran informasi jadwal terpusat?</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>System health scorecard</em>: uji cepat sepuluh titik untuk menemukan celah perbaikan terbesar yang belum digarap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan prioritas: skor &lt; 5 berarti pabrik butuh penataan fondasi dasar (PWP, RRS, WIP cap); skor 5–8 siap menuju optimasi seluler dan reduksi setup; skor 9–10 siap melangkah ke otomasi penuh (Buku 68).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah bengkel komponen memperoleh skor 4/10 dan segera menjadikan pemisahan Runners serta pemasangan <em>WIP cap</em> sebagai target kuartal depan. Latihan: nilai secara jujur sistem produksi di lingkungan kerja atau studi kasus pilihan Anda memakai 10 poin ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan studi konsultan teknik industri penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan inti praktis seluruh Bab 1–17. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari solusi perangkat lunak mahal padahal skor diagnostik dasar aliran fisik masih di bawah 5.</p>
  </details>


  <details>
  <summary><h3>B. Peta Aksi 30-60-90 Hari Menata Sistem Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah wawasan membaca menjadi langkah konkret bertahap tanpa menghentikan operasi harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan kerja 3 bulan untuk memulihkan kejelasan aliran pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Hari 1–30 (Ukur &amp; Petakan: PQ/RRS, hitung WIP/TH/Lead Time Hukum Little, temukan bottleneck, plot matriks); Hari 31–60 (Uji &amp; Rapikan: pangkas setup bottleneck, simulasi kardus 1 sel pilot, bangun stok transisi); Hari 61–90 (Eksekusi &amp; Kunci: pindah pilot akhir pekan, pasang WIP cap fisik, pantau tren 30 hari &amp; laporkan penghematan kas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Phased improvement cadence</em>: disiplin menyelesaikan satu langkah fondasi tuntas per bulan sebelum melangkah ke perluasan pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keberhasilan: bentuk satu tim kecil (maks 5 orang) dan tinjau angka lead time serta WIP setiap Jumat pagi selama 15 menit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta jalan 90 hari memungkinkan manajer produksi menunjukkan hasil pengurangan WIP dan perbaikan OTD nyata dalam satu kuartal saja tanpa meminta belanja modal raksasa. Latihan: tentukan siapa 3 anggota inti yang ideal untuk proyek Hari 1–30 di pabrik Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyek pembangunan gedung pabrik baru.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi pegangan aksi langsung bagi praktisi. Sumber: [S3] Fabrico (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merombak lima area sekaligus dalam satu bulan hingga tim kelelahan dan tidak ada satu pun yang selesai.</p>
  </details>


  <details>
  <summary><h3>C. Ringkasan Formula dan Kerangka Keputusan Inti Buku 62</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh rumus praktis dalam satu daftar referensi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanggil kembali rumus dan kerangka utama tanpa harus membolak-balik semua bab.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks Hayes–Wheelwright (kesesuaian volume–variasi); Hukum Little ($\text{WIP} = \text{TH} \times \text{CT}$); Critical WIP ($W_0 = r_b \times T_0$); Titik Impas ($Q^* = (FC_2 - FC_1)/(VC_1 - VC_2)$); Efisiensi keseimbangan lini ($\sum t_i / (n \times C)$); <em>Takt Time</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quick reference cheat sheet</em>: ringkasan persamaan dasar yang paling sering dipakai insinyur produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi satuan: sebelum memakai rumus mana pun, pastikan seluruh satuan waktu (detik/menit/jam/hari kerja) dan satuan unit (pcs/ton/kit) benar-benar seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan $Q^*$ bersama nilai $W_0$ langsung mengungkap baik kelayakan biaya tahunan maupun batas antrean sehat di lantai pabrik. Latihan: tuliskan 3 satuan yang paling sering tertukar saat memakai Hukum Little.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambah formula teoretis baru di bab penutup.</p>
  <h4>Keterkaitan</h4>
  <p>Memadatkan Bab 2, 5, 8, 9, dan 10. Sumber: [S3] Fabrico (2026); [S4] Project Production Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rumus tanpa mencocokkan apakah yang digunakan jam kerja efektif atau jam kalender 24 jam.</p>
  </details>


  <details>
  <summary><h3>D. Rujukan Silang Menuju Buku Pasangan di Cabang Teknik Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kejelasan batas cakupan antar-buku dalam seri yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih buku lanjutan sesuai kebutuhan teknis spesifiknya.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 01 (klasifikasi &amp; istilah dasar jenis produksi); Buku 06 (perancangan layout pabrik detail); Buku 07 (penjadwalan detail job shop); Buku 60–61 (mutu pemasok &amp; penurunan cacat terpadu); Buku 68 (otomasi aliran penuh &amp; robotika manufaktur).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Scope handoff</em>: penyerahan eksplisit topik lanjutan kepada buku pasangan guna menghindari pengulangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rute baca yang disarankan: kuasai sistem produksi (Buku 62) → terapkan penanganan material &amp; keseimbangan lini lanjutan (Buku 63–67) → selaraskan menuju otomasi aliran penuh (Buku 68).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembaca yang membutuhkan algoritma urutan penjadwalan 20 mesin di job shop langsung dirujuk ke Buku 07, bukan memperlebar Buku 62. Latihan: sebutkan buku pasangan tepat untuk merancang denah ruang dan gang forklift pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ulang isi buku pasangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup arsitektur kurikulum cabang Teknik Produksi dan Manufaktur. Sumber: [S5] TranZact (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan satu buku tata kelola sistem produksi memuat seluruh detail teknis CAD layout, PLC otomasi, sekaligus algoritma penjadwalan.</p>
  </details>


  <details>
  <summary><h3>E. Penutup: Sistem yang Tepat Mengalahkan Kerja Keras Tanpa Arah</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kembali pesan inti Buku 62 bagi pemimpin manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membawa pulang pemahaman praktis bahwa arsitektur aliran menentukan batas kecepatan, biaya, dan ketenangan operasi pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Menyelesaikan akar struktural (pilihan sistem &amp; WIP) jauh lebih berkelanjutan daripada terus memacu lembur; keselarasan antara produk, manusia, mesin, dan informasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Structural leverage</em>: daya ungkit terbesar dalam manufaktur berasal dari menata struktur aliran yang tepat sebelum menambah kecepatan kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pesan akhir: sebelum menyuruh orang bekerja lebih cepat atau membeli mesin lebih mahal, pastikan sistem produksinya terlebih dahulu benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik komponen menengah dalam studi kasus Bab 16 tidak meminta operator bekerja lebih keras — cukup menata ulang aliran sel U dan membatasi WIP hingga waktu kirim membaik 79%. Latihan: tuliskan 1 perbaikan struktural kecil yang paling berdampak untuk memulai perubahan minggu depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada materi teknis baru di subbab penutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup penuh Buku 62 dalam rumpun Sistem Produksi dan Penanganan Material. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus memadamkan api keterlambatan harian dengan lembur akhir pekan tanpa pernah meninjau ulang kesesuaian sistem produksi.</p>
  </details>


  <details>
  <summary><h3>F. Daftar Periksa Audit Keselarasan Tahunan Lintas Departemen</h3></summary>
  <p><strong>Catatan:</strong> Membantu manajemen meninjau konsistensi sistem produksi bersama penjualan, teknik, dan keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelenggarakan tinjauan tahunan 60 menit untuk memastikan sistem pabrik tidak tertinggal dari perubahan pasar.</p>
  <h4>Poin bahasan</h4>
  <p>Tinjauan ulang tren volume/variasi (Sales); evaluasi posisi matriks &amp; kebutuhan ruang (Engineering); audit tren lead time, WIP, dan bottleneck (Produksi); tinjauan biaya modal WIP &amp; kelayakan investasi (Finance).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Annual system alignment review</em>: forum lintas fungsi tahunan guna menyinkronkan strategi pasar dengan arsitektur fisik lantai produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Agenda singkat: 15 menit data penjualan/RRS → 15 menit metrik Hukum Little &amp; bottleneck → 15 menit biaya/investasi → 15 menit penetapan 1–2 proyek penataan tahun depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu rapat tahunan 60 menit ini berhasil mendeteksi pergeseran 2 produk unggulan sebelum keterlambatan pengiriman sempat muncul di kuartal sibuk. Latihan: sebutkan 1 data wajib yang harus dibawa masing-masing dari 4 departemen ke rapat tahunan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan rapat perencanaan penjualan &amp; operasi bulanan (S&amp;OP).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 62 secara strategis dan berkelanjutan. Sumber: [S6] Hayes &amp; Wheelwright (1979); [S9] Heizer et al. (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu krisis keterlambatan pelanggan memuncak baru meninjau ulang kesesuaian sistem produksi pabrik.</p>
  </details>


</details>


<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah ini mendukung konsep Matriks Produk–Proses Hayes–Wheelwright, Hukum Little, dan perbandingan Dedicated Line vs FMS pada Bab 1–18.</p>
<ol>
<li><strong>[S1]</strong> Dotwork. (2026, 18 Desember). <em>Product Process Matrix: Definition, Examples &amp; Uses (Hayes &amp; Wheelwright, 1979)</em>. <a href="https://dotwork.com/glossary/product-operations/product-process-matrix">https://dotwork.com/glossary/product-operations/product-process-matrix</a></li>
<li><strong>[S2]</strong> Wikipedia. <em>Hayes–Wheelwright Matrix</em>. <a href="https://en.wikipedia.org/wiki/Hayes-Wheelwright_matrix">https://en.wikipedia.org/wiki/Hayes-Wheelwright_matrix</a></li>
<li><strong>[S3]</strong> Fabrico. (2026, 4 Juli). <em>Little's Law in Manufacturing: WIP, Throughput, Lead Time</em>. <a href="https://www.fabrico.io/blog/littles-law/">https://www.fabrico.io/blog/littles-law/</a></li>
<li><strong>[S4]</strong> Choo, H. J. J. Project Production Institute. <em>Little's Law — A Practical Approach to Understanding Production System Performance</em>. <a href="https://projectproduction.org/journal/littles-law-a-practical-approach-to-understanding-production-system-performance/">https://projectproduction.org/journal/littles-law-a-practical-approach-to-understanding-production-system-performance/</a></li>
<li><strong>[S5]</strong> TranZact. (2026, 8 September). <em>Flexible Manufacturing System (FMS): How It Works (Dedicated Line vs FMS)</em>. <a href="https://letstranzact.ai/blogs/flexible-manufacturing-system">https://letstranzact.ai/blogs/flexible-manufacturing-system</a></li>
<li><strong>[S6]</strong> Hayes, R. H., &amp; Wheelwright, S. C. (1979). Link manufacturing process and product life cycles. <em>Harvard Business Review</em>, 57(1), 133–140.</li>
<li><strong>[S7]</strong> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press.</li>
<li><strong>[S8]</strong> Groover, M. P. (2019). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (5th ed.). Pearson.</li>
<li><strong>[S9]</strong> Heizer, J., Render, B., &amp; Munson, C. (2020). <em>Operations Management: Sustainability and Supply Chain Management</em> (13th ed.). Pearson.</li>
</ol>
</details>

<h1>Gudang Pintar: AGV, AS/RS, dan WMS</h1>
<p><strong>Identitas Buku:</strong> Blueprint Produksi Ebook — Bidang 02. TEKNIK MESIN | Cabang: Sistem Produksi dan Penanganan Material | Buku 68 | Struktur: 18 bab, 91 subbab.</p>
<p><strong>Batas Cakupan:</strong> Berfokus pada kendaraan industri tanpa pengemudi (AGV/AMR), sistem penyimpanan-pengambilan otomatis (AS/RS), perangkat lunak manajemen gudang dan kontrol (WMS/WCS), integrasi data (AIDC/VDA 5050), kapasitas, serta keselamatan intralogistik (ISO 3691-4:2023, ANSI/ITSDF B56.5-2024, ANSI MH16.1-2023). Rekayasa mekanis konveyor dirujuk ke Buku 66, K3 industri umum ke Buku 67, dan kemasan/logistik keluar ke Buku 69.</p>
<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li><strong>ISO 3691-4:2023</strong> — ISO 3691-4:2023 — Industrial trucks — Safety requirements and verification — Part 4: Driverless industrial trucks and their systems. International Organization for Standardization.</li>
  <li><strong>ANSI/ITSDF B56.5-2024</strong> — ANSI/ITSDF B56.5-2024 — Safety Standard for Guided Industrial Vehicles. Industrial Truck Standards Development Foundation.</li>
  <li><strong>ANSI MH16.1-2023</strong> — ANSI MH16.1-2023 — Specification for the Design, Testing and Utilization of Industrial Steel Storage Racks. Rack Manufacturers Institute (RMI) / MHI.</li>
  <li><strong>EU Machinery Regulation 2023/1230</strong> — Regulation (EU) 2023/1230 of the European Parliament and of the Council on machinery (berlaku wajib mulai 20 Januari 2027).</li>
  <li><strong>Tompkins et al. (2010)</strong> — Tompkins, J. A., White, J. A., Bozer, Y. A., &amp; Tanchoco, J. M. A. (2010). Facilities Planning (4th ed.). John Wiley &amp; Sons.</li>
</ul>
<h2>Daftar Bab Buku 68</h2>
<details>
<summary><h2>Bab 1: Fondasi Gudang Pintar dan Otomasi Intralogistik</h2></summary>
<p><strong>Catatan:</strong> Memetakan alasan transisi gudang manual menuju AGV, AS/RS, dan WMS beserta batas ruang lingkup Buku 68.</p>
  <details>
  <summary><h3>A. Evolusi Gudang Manual ke Gudang Otomatis Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah evolusi gudang manual ke gudang otomatis terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pendorong teknis dan operasional penerapan otomasi gudang modern.</p>
  <h4>Poin bahasan</h4><p>Peningkatan variasi SKU, tuntutan akurasi pesanan <code>&gt; 99,5%</code>, kelangkaan tenaga kerja <em>shift</em> malam, dan tingginya biaya lahan mendorong gudang bertransformasi ke <strong>tiga pilar terpadu</strong>: <strong>(1) Transportasi otomatis (<code>AGV/AMR</code>)</strong>, <strong>(2) Penyimpanan vertikal rapat (<code>AS/RS</code>)</strong>, dan <strong>(3) Otak kendali persediaan (<code>WMS/WCS</code>)</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah kunci: <strong><code>Intralogistics</code></strong> (aliran material internal fasilitas); <strong><code>Throughput</code></strong> (jumlah palet/tote per jam); <strong><code>SKU</code></strong> (<em>Stock Keeping Unit</em>) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung profil aliran harian gudang (palet masuk, palet keluar, puncak jam sibuk). 2. Petakan titik kemacetan utama (<em>bottleneck</em>) sebelum memilih teknologi otomasi agar investasi menyasar hambatan nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pusat distribusi e-commerce dengan <code>12.000</code> pesanan/hari memangkas waktu jalan kaki <em>picker</em> sebesar <strong><code>65%</code></strong> setelah beralih dari <em>picker-to-goods</em> manual ke <em>goods-to-person</em> berbasis <em>shuttle</em>! Latihan: sebutkan 2 indikator operasional yang menandakan gudang manual mulai jenuh. Jawaban: <strong>tingkat salah kirim (<code>mis-pick</code>) naik</strong> dan <strong>penggunaan ruang vertikal <code>&lt; 50%</code></strong>.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengantar evolusi intralogistik; perhitungan ROI rinci dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan awal seluruh arsitektur gudang pintar sebelum memilih subsistem pada Bab 2–12.</p>
  <h4>Kesalahan umum</h4><p>Membeli robot mahal hanya mengikuti tren tanpa membenahi tata letak dan proses dasar gudang.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Peran: <em>ERP</em>, <em>WMS</em>, <em>WCS</em>, dan <em>PLC/Fleet Manager</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah perbedaan peran: <em>erp</em>, <em>wms</em>, <em>wcs</em>, dan <em>plc/fleet manager</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan empat lapisan perangkat lunak otomasi gudang agar tidak tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Arsitektur kendali mengikuti piramida waktu respons: <strong><code>ERP</code></strong> (transaksi bisnis &amp; pesanan harian); <strong><code>WMS</code></strong> (<em>Warehouse Management System</em> — aturan simpan, lokasi bin, <em>slotting</em>, <code>FIFO/FEFO</code>); <strong><code>WCS</code></strong> (<em>Warehouse Control System</em> — mengorkestrasi tugas ke konveyor/AS/RS secara <em>real-time</em>); dan <strong><code>PLC / Fleet Manager</code></strong> (kontrol motor, sensor, serta penghindaran tabrakan AGV dalam hitungan milidetik).</p>
  <h4>Definisi &amp; notasi</h4><p>Piramida integrasi: <strong><code>ERP</code> (hari/jam)</strong> → <strong><code>WMS</code> (menit)</strong> → <strong><code>WCS</code> (detik)</strong> → <strong><code>PLC/AGV</code> (milidetik)</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan pemilik kebenaran data (<em>single source of truth</em>): stok bisnis ada di <code>ERP</code>, koordinat <em>bin</em> fisik ada di <code>WMS</code>. 2. Pisahkan logika perintah tugas dari logika keselamatan lokal agar sistem tetap aman bila jaringan <em>server</em> terputus.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika jaringan <code>ERP</code> berhenti <code>20 menit</code> untuk pemeliharaan, gudang dengan lapisan <strong><code>WCS</code> mandiri</strong> tetap sanggup menyelesaikan antrean palet yang sudah diturunkan dari <code>WMS</code> tanpa menghentikan <em>dock</em>! Latihan: lapisan mana yang memutuskan jalur terpendek bagi satu robot <code>AMR</code> di persimpangan lorong? Jawaban: <strong><code>Fleet Manager</code> / kontrol trafik lokal</strong>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembagian peran antar-lapisan; protokol API/EDI rinci ada di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1A ke arsitektur integrasi WMS/WCS Bab 10–12.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh kontrol real-time sensor langsung di dalam sistem ERP.</p>
  </details>
  <details>
  <summary><h3>C. Peta Batas Buku 68 vs Buku Konveyor (Buku 66) dan K3 (Buku 67)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah peta batas buku 68 vs buku konveyor (buku 66) dan k3 (buku 67).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pembagian materi agar tidak mengulang bahasan konveyor dan kemasan.</p>
  <h4>Poin bahasan</h4><p><strong>Buku 68</strong> fokus pada <strong>kendaraan otomatis (<code>AGV/AMR</code>), sistem simpan-ambil otomatis (<code>AS/RS</code>), manajemen perangkat lunak (<code>WMS/WCS</code>), integrasi data (<code>barcode/RFID</code>), serta rekayasa kapasitas &amp; keselamatan intralogistik (<code>ISO 3691-4:2023</code>, <code>ANSI MH16.1-2023</code>)</strong>. Mekanisme sabuk/rol konveyor dirujuk ke <strong>Buku 66</strong>, regulasi K3 pabrik umum ke <strong>Buku 67</strong>, dan kemasan/logistik keluar ke <strong>Buku 69</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan batas seri: <strong>AGV/AS/RS/WMS = Buku 68</strong> | <strong>Konveyor = Buku 66</strong> | <strong>K3 Umum = Buku 67</strong> | <strong>Kemasan = Buku 69</strong> (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Buku 66 saat merancang diameter rol dan daya motor konveyor penghubung. 2. Gunakan Buku 68 saat menghitung jumlah <em>crane AS/RS</em>, armada <code>AGV/AMR</code>, dan alur kerja <code>WMS</code> di antara titik serah-terima.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek pabrik minuman, tim merujuk <strong>Buku 66</strong> untuk panjang konveyor akumulasi palet dan <strong>Buku 68</strong> untuk jumlah armada <strong><code>AGV</code> <code>forklift</code></strong> pengangkut menuju rak <strong><code>AS/RS</code></strong>. Latihan: buku mana yang menjadi rujukan bila masalah utamanya adalah desain kardus dan <em>stretch wrapping</em>? Jawaban: <strong>Buku 69</strong> (<em>Kemasan dan Logistik Industri</em>).</p>
  <h4>Batas Cakupan</h4><p>Hanya menetapkan batas antar-buku dalam cabang Sistem Produksi dan Penanganan Material.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumpun buku tetangga sebelum masuk ke kajian teknis kendaraan otomatis Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membahas ulang rumus tarik sabuk konveyor di dalam dokumen spesifikasi WMS.</p>
  </details>
  <details>
  <summary><h3>D. Lima Metrik Kinerja Utama Gudang Pintar</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah lima metrik kinerja utama gudang pintar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur efektivitas gudang secara objektif sebelum dan sesudah otomasi.</p>
  <h4>Poin bahasan</h4><p>Lima KPI inti intralogistik: <strong>(1) <em>Order Picking Accuracy</strong></em> (<code>≥ 99,5%</code>); <strong>(2) <em>Throughput</strong></em> (<code>palet/jam</code> atau <code>baris pesanan/jam</code>); <strong>(3) <em>Space Utilization</strong></em> (<code>%</code> volume rak terpakai, optimal <code>75–85%</code>); <strong>(4) <em>Dock-to-Stock Time</strong></em> (<code>jam</code> dari truk tiba hingga barang siap ambil); dan <strong>(5) <em>Equipment Availability</strong></em> (<code>%</code> waktu <code>AGV/AS/RS</code> siap beroperasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus <em>Space Utilization</em>: <strong><code>U = (Volume Barang Terisi / Volume Bersih Tersedia) × 100%</code></strong>; <em>slot</em> kosong <code>15–25%</code> wajib disediakan untuk keluwesan <em>putaway</em>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur nilai kelima KPI tersebut sebagai <strong><code>baseline</code> historis minimal 3 bulan</strong> sebelum merancang otomasi. 2. Hindari memadatkan okupansi rak hingga <strong><code>&gt; 95%</code></strong> karena justru melambatkan waktu cari lokasi kosong dan menaikkan pergerakan <em>honeycombing</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Gudang berokupansi <strong><code>97%</code></strong> mengalami lonjakan waktu <code>putaway</code> sebesar <strong><code>+40%</code></strong> karena <em>stacker crane</em> harus menempuh lorong terjauh untuk setiap palet masuk. Menurunkan target puncak ke <strong><code>85%</code></strong> langsung memulihkan <code>throughput</code>! Latihan: mengapa <code>100%</code> okupansi rak tidak pernah ideal dalam praktik? Jawaban: tidak ada ruang penyangga untuk pemindahan stok dan fluktuasi musiman.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada definisi KPI utama; dashboard pelaporan WMS dijelaskan di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan target desain di seluruh bab perhitungan kapasitas (Bab 5, 7, dan 15).</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan proyek gudang pintar hanya dari jumlah robot yang beroperasi.</p>
  </details>
  <details>
  <summary><h3>E. Tantangan Lingkungan Operasional: Lantai, Wi-Fi, dan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah tantangan lingkungan operasional: lantai, wi-fi, dan suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali prasyarat fisik bangunan agar perangkat otomatis tidak sering macet.</p>
  <h4>Poin bahasan</h4><p>Teknologi canggih tetap gagal bila kondisi bangunan buruk. <strong><code>AGV/AMR</code></strong> menuntut <strong>kerataan lantai ketat</strong>, bebas genangan oli, serta <strong>jaringan <code>Wi-Fi</code> industri <em>zero-roaming-drop</strong></em>. <strong><code>AS/RS</code> tinggi (<code>&gt; 15 m</code>)</strong> membutuhkan pelat lantai beton tahan penurunan diferensial dan pencahayaan/sensor bersih debu. Gudang beku (<code>-20°C</code>) mewajibkan baterai dan pelumas khusus suhu rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Prasyarat zona operasi (<code>ISO 3691-4:2023 Annex A</code>): <strong>permukaan lantai, lebar lorong, kemiringan, dan kondisi pencahayaan/penanda</strong> wajib diverifikasi sejak desain! (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan survei kerataan lantai (<code>FF/FL</code>) dan <em>heatmap</em> sinyal <code>Wi-Fi</code> di seluruh lorong sebelum pengiriman armada <code>AGV/AMR</code>. 2. Pastikan celah ekspansi lantai tidak melebihi batas suspensi roda robot untuk mencegah sensor <em>safety</em> memicu berhenti mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gudang farmasi mengalami <strong><code>18</code> kali berhenti darurat <code>AGV</code>/hari</strong> hanya karena <strong><code>dead spot Wi-Fi</code> berdurasi <code>4 detik</code></strong> di balik rak baja tinggi! Menambah <code>2</code> <em>access point</em> industri langsung menghapus gangguan tersebut. Latihan: mengapa debu tebal pada reflektor dinding mengganggu navigasi laser? Jawaban: melemahkan sinyal pantul <em>LiDAR</em> sehingga robot kehilangan estimasi posisi.</p>
  <h4>Batas Cakupan</h4><p>Khusus membahas kesiapan infrastruktur lantai dan nirkabel; desain struktural sipil beton tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesiapan lokasi sebelum masuk ke pemilihan jenis kendaraan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memesan armada AGV sebelum mengukur kerataan lantai dan kekuatan jaringan nirkabel gudang.</p>
  </details>
  <details>
  <summary><h3>F. Peran Penyelarasan Proses Sebelum Otomasi (<em>Lean First</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah peran penyelarasan proses sebelum otomasi (<em>lean first</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan alur fisik dan disiplin data sudah rapi sebelum membeli perangkat keras otomatis.</p>
  <h4>Poin bahasan</h4><p>Otomasi hanya mempercepat apa yang sudah ada: <strong>bila proses manual kacau, otomasi hanya mengacaukannya lebih cepat dan jauh lebih mahal!</strong> Sebelum memasang <code>AGV</code> atau <code>AS/RS</code>, terapkan <strong><code>5S</code></strong>, rapikan <em>master data</em> dimensi/berat SKU, tetapkan standar kemasan palet seragam, serta hapus langkah <em>non-value-added</em> di penerimaan dan pengiriman.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip emas proyek intralogistik: <strong>Sederhanakan Proses → Standarisasi Data/Palet → Baru Otomasi!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur dimensi panjang-lebar-tinggi dan berat aktual minimal <code>90%</code> SKU aktif sebelum memasukkannya ke desain rak <code>AS/RS</code>. 2. Terapkan audit kerapian jalur palet dan akurasi stok fisik (<code>≥ 98%</code>) minimal <code>3 bulan</code> sebelum <em>go-live</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah perusahaan tekstil menunda pembelian <code>AS/RS</code> selama <code>2 bulan</code> untuk menyeragamkan <code>6</code> jenis ukuran palet berbeda menjadi <strong><code>1</code> standar <code>EUR/ISO</code></strong> — keputusan itu langsung memangkas biaya mekanis proyek sebesar <strong><code>18%</code></strong>! Latihan: mengapa <em>master data</em> dimensi SKU wajib akurat sebelum <em>go-live</em> <code>AS/RS</code>? Jawaban: kesalahan tinggi beberapa cm saja bisa memicu penolakan otomatis di <em>profile scanner</em>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kesiapan pra-otomasi gudang; metode Lean manufaktur penuh dibahas di cabang terkait.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fondasi Bab 1 sebelum masuk ke perbandingan teknologi kendaraan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengotomasi proses kacau dengan harapan perangkat lunak WMS baru akan merapikan data secara ajaib.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Perbandingan AGV vs AMR dan Arsitektur Kendaraan</h2></summary>
<p><strong>Catatan:</strong> Membedakan kendaraan berpemandu jalur tetap dari robot otonom bebas agar tepat memilih teknologi.</p>
  <details>
  <summary><h3>A. AGV (<em>Automated Guided Vehicle</em>): Prinsip Jalur Tetap</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah agv (<em>automated guided vehicle</em>): prinsip jalur tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami karakteristik, kelebihan, dan keterbatasan armada AGV klasik.</p>
  <h4>Poin bahasan</h4><p><strong><code>AGV</code></strong> bergerak mengikuti jalur tetap yang dipasang di bangunan — seperti <strong>pita magnetik, kawat tanam induktif, <em>QR code</em> lantai, atau reflektor laser tetap</strong>. Ketika ada penghalang di jalur, <code>AGV</code> <strong>berhenti menunggu</strong> hingga penghalang disingkirkan. Keunggulannya adalah perilaku sangat terprediksi, biaya sensor lebih rendah, dan ideal untuk <strong>aliran berulang stabil</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar keselamatan kendaraan tanpa pengemudi: <strong><code>ISO 3691-4:2023</code></strong> dan <strong><code>ANSI/ITSDF B56.5-2024</code></strong> (ANSI/ITSDF B56.5, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih <code>AGV</code> bila rute angkut jarang berubah dan lantai telah dipetakan sebagai zona lalu lintas teratur. 2. Pastikan jadwal inspeksi rutin pita magnetik atau stiker <code>QR</code> lantai agar tidak terkelupas oleh roda <em>forklift</em> manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur pabrik perakitan mobil yang tetap selama <code>10 tahun</code>, <strong><code>AGV</code> pita magnetik</strong> mengalirkan palet mesin tiap <code>4 menit</code> dengan tingkat keandalan <strong><code>99,2%</code></strong> tanpa perlu komputer pemetaan rumit! Latihan: kelemahan utama <code>AGV</code> jalur tetap saat tata letak rak digeser? Jawaban: harus membongkar dan memasang ulang pita magnetik atau memprogram ulang jalur.</p>
  <h4>Batas Cakupan</h4><p>Membahas karakteristik AGV klasik; navigasi SLAM bebas dibahas di subbab 2B.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan Subbab 2B (AMR) untuk matriks keputusan Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap AGV selalu lebih kuno dan kalah baik dari AMR pada setiap jenis pabrik.</p>
  </details>
  <details>
  <summary><h3>B. AMR (<em>Autonomous Mobile Robot</em>): Navigasi Bebas <em>SLAM</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah amr (<em>autonomous mobile robot</em>): navigasi bebas <em>slam</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja pemetaan laser/kamera dan penghindaran rintangan dinamis.</p>
  <h4>Poin bahasan</h4><p><strong><code>AMR</code></strong> bernavigasi bebas menggunakan sensor <strong><code>LiDAR</code> + kamera 3D</strong> dan algoritma <strong><code>SLAM</code> (<em>Simultaneous Localization and Mapping</em>)</strong>. Saat bertemu palet atau pekerja di lorong, <code>AMR</code> sanggup <strong>menghitung rute memutar secara mandiri</strong> selama ruang aman mencukupi. Keunggulannya adalah fleksibilitas tinggi untuk gudang dinamis dan waktu <em>commissioning</em> lebih singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah kunci: <strong><code>SLAM</code></strong> (membangun peta ruangan sambil melacak posisi diri sendiri secara bersamaan) (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan pemetaan awal (<em>mapping run</em>) saat lorong rapi mewakili kondisi operasional normal tanpa tumpukan sampah sementara. 2. Tetapkan zona larangan (<em>no-go zones</em>) dan batas kecepatan aman di peta perangkat lunak untuk area persimpangan ramai.</p>
  <h4>Contoh &amp; latihan</h4><p>Di gudang e-commerce yang tata letaknya berganti tiap musim promo, armada <strong><code>AMR</code></strong> menyesuaikan rute barunya dalam <strong><code>&lt; 2 jam</code></strong> pembaruan peta digital tanpa mengebor lantai! Latihan: mengapa objek bergerak terus-menerus seperti keranjang pekerja dapat membingungkan peta awal <code>SLAM</code>? Jawaban: dapat terpetakan sebagai dinding tetap palsu jika tidak disaring (<em>dynamic filtering</em>).</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip navigasi AMR tingkat sistem, bukan penulisan kode algoritma SLAM.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perbandingan 2A menuju jenis bodi kendaraan pada 2C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan AMR memutar bebas di area lalu lintas forklift cepat tanpa aturan zona.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Bodi Kendaraan: <em>Tugger</em>, <em>Unit Load</em>, <em>Forklift</em>, dan <em>Shuttle</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah klasifikasi bodi kendaraan: <em>tugger</em>, <em>unit load</em>, <em>forklift</em>, dan <em>shuttle</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bentuk mekanis kendaraan sesuai bobot, bentuk muatan, dan cara serah terima.</p>
  <h4>Poin bahasan</h4><p>Empat bodi utama: <strong>(1) <em>Tugger/Tow Tractor</strong></em> (menarik rangkaian troli multi-beban di lintasan pabrik); <strong>(2) <em>Unit Load / Deck Carrier</strong></em> (membawa satu palet/tote di atas punggungnya, <em>underride</em>); <strong>(3) <em>Automated Forklift (Counterbalance/Reach)</strong></em> (mengangkat palet langsung dari lantai atau rak tinggi); dan <strong>(4) <em>Goods-to-Person Carrier</strong></em> (mengangkut seluruh rak portabel ke stasiun kerja <em>picker</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas muatan tipikal: <em>tote carrier</em> <strong><code>30–100 kg</code></strong> | <em>pallet underride</em> <strong><code>500–2.000 kg</code></strong> | <em>automated forklift</em> <strong><code>1.000–3.000 kg</code></strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cocokkan tinggi angkat maksimum, ukuran garpu (<code>EUR 1200×800</code> vs <code>ISO 1200×1000</code>), dan radius putar lorong sebelum menetapkan tipe bodi. 2. Evaluasi apakah muatan memerlukan <em>drop stand</em> otomatis atau konveyor penghubung di titik serah-terima.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memindahkan <strong><code>6</code> keranjang komponen kecil sekaligus</strong> dari gudang ke lini perakitan, <strong><code>1</code> <em>tugger AGV</strong></em> menggantikan <strong><code>3</code> <em>unit load AMR</strong></em> dengan biaya modal lebih hemat dan kepadatan lorong jauh lebih rendah! Latihan: kapan <em>automated reach forklift</em> wajib dipilih dibanding <em>deck carrier</em>? Jawaban: saat kendaraan harus langsung menumpuk atau mengambil palet di beberapa tingkat rak tinggi.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemilihan tipe bodi komersial; desain struktur sasis dibahas di disiplin mekanikal.</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan baterai dan pengisian daya pada Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Memilih bodi unit load untuk mengambil palet yang tidak memiliki penyangga bawah terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Daya dan Strategi Pengisian Baterai (<em>Opportunity Charging</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah sistem daya dan strategi pengisian baterai (<em>opportunity charging</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merencanakan teknologi baterai dan stasiun isi daya agar armada siap kerja 24/7.</p>
  <h4>Poin bahasan</h4><p>Tiga strategi utama: <strong>(1) <em>Manual/Auto Battery Swap</strong></em> (baterai timbal-asam <em>lead-acid</em> ditukar tiap <code>8 jam</code>); <strong>(2) <em>Opportunity Charging</strong></em> (baterai <strong><code>LiFePO₄</code></strong> diisi singkat otomatis tiap kali jeda <code>3–10 menit</code> di stasiun); dan <strong>(3) <em>Inductive Power Transfer</strong></em> (pengisian nirkabel kontinu di jalur). Strategi <code>opportunity charging</code> memangkas kebutuhan ruang baterai cadangan dan menaikkan ketersediaan armada.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan kasar armada: sisihkan <strong><code>10–20%</code></strong> waktu siklus untuk <em>charging</em> pada sistem <code>LiFePO₄</code> (contoh: <code>1</code> unit pengisi daya melayani <code>3–5</code> robot) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih kimia <strong><code>LiFePO₄</code> (<em>lithium iron phosphate</em>)</strong> untuk aplikasi gudang dalam ruang karena umur siklus panjang (<code>&gt; 3.000</code> siklus) dan keamanan termal baik. 2. Program <code>WMS/Fleet Manager</code> agar mengarahkan robot ke stasiun isi daya saat <strong><code>SoC &lt; 25–30%</code></strong> dan bebas tugas mendesak.</p>
  <h4>Contoh &amp; latihan</h4><p>Armada <code>12</code> robot <code>AMR</code> berdaya <code>LiFePO₄</code> bekerja <strong><code>24/7</code></strong> hanya memakai <strong><code>3</code> stasiun <em>auto-charge</strong></em> berkat <em>opportunity charging</em> di sela pergantian antrean palet — menghemat <code>15 m²</code> ruang ganti baterai! Latihan: risiko keselamatan apa pada ruang pengisian baterai <em>lead-acid</em> konvensional? Jawaban: pelepasan gas hidrogen mudah meledak yang mewajibkan ventilasi khusus.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada strategi operasi baterai armada; perancangan kimia sel baterai berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi parameter siklus armada untuk perhitungan jumlah unit di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas armada 100% waktu aktif tanpa mengurangkan jam pengisian daya.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Keputusan Pemilihan AGV vs AMR</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah matriks keputusan pemilihan agv vs amr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pilihan tepat berbasis stabilitas rute, anggaran, dan kompleksitas lalu lintas.</p>
  <h4>Poin bahasan</h4><p>Gunakan <code>5</code> kriteria penentu: <strong>(1) Stabilitas tata letak</strong> (stabil → <code>AGV</code>, berubah sering → <code>AMR</code>); <strong>(2) Kapasitas angkut</strong> (<code>&gt; 1.500 kg</code> atau tarik gerbong → <code>AGV</code>, paket/tote/palet ringan → <code>AMR</code>); <strong>(3) Integrasi lantai</strong> (boleh pasang pita/QR → <code>AGV</code>, bebas modifikasi → <code>AMR</code>); <strong>(4) Lalu lintas manusia padat</strong> (<code>AMR</code> lebih adaptif memutar); dan <strong>(5) Total biaya kepemilikan (<code>TCO 5 tahun</code>)</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: proyek <em>hybrid</em> (kombinasi <strong><code>AGV</code> koridor utama + <code>AMR</code> zona <em>picking</strong></em>) sering memberi <em>ROI</em> terbaik! (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri bobot nilai <code>1–5</code> untuk setiap kriteria sesuai kondisi pabrik Anda, lalu hitung skor total kandidat <code>AGV</code> dan <code>AMR</code>. 2. Wajibkan uji coba singkat (<em>PoC</em>) minimal <code>2–4 minggu</code> di satu lintasan nyata sebelum membeli seluruh armada.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik obat menggunakan <strong><code>AGV forklift</code></strong> untuk memindahkan palet bahan baku berat <code>1.200 kg</code> di lorong panjang tetap, dan <strong><code>AMR tote</code></strong> untuk mengantar botol kecil ke jalur kemas yang padat operator! Latihan: kriteria mana yang paling menentukan bila biaya sewa gedung tidak mengizinkan pengeboran lantai? Jawaban: kemudahan pemasangan tanpa modifikasi infrastruktur fisik (<code>AMR</code>).</p>
  <h4>Batas Cakupan</h4><p>Sintesis pemilihan teknologi Bab 2 sebelum masuk ke keselamatan standar Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 ke evaluasi risiko dan standar keselamatan ISO 3691-4 di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih AMR mahal untuk jalur antar-gedung lurus yang sama sekali tidak pernah berubah.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Keselamatan AGV dan AMR (<code>ISO 3691-4:2023</code> &amp; <code>ANSI/ITSDF B56.5</code>)</h2></summary>
<p><strong>Catatan:</strong> Menguasai persyaratan keselamatan wajib agar manusia dan robot bekerja berdampingan tanpa insiden.</p>
  <details>
  <summary><h3>A. Ruang Lingkup dan Perubahan Kunci <code>ISO 3691-4:2023</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah ruang lingkup dan perubahan kunci <code>iso 3691-4:2023</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami posisi standar global utama untuk kendaraan industri tanpa pengemudi.</p>
  <h4>Poin bahasan</h4><p><strong><code>ISO 3691-4:2023</code></strong> (menggantikan edisi <code>2020</code>) menetapkan persyaratan keselamatan dan metode verifikasi untuk <code>AGV</code>, <code>AMR</code>, dan <code>AGC</code> beserta sistem kendali serta zona operasinya. Di Eropa, standar ini mendukung <strong><code>EU Machinery Regulation 2023/1230</code></strong> (wajib berlaku <code>20 Januari 2027</code>). Untuk wilayah Amerika Utara, acuan pendampingnya adalah <strong><code>ANSI/ITSDF B56.5-2024</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan utama: <strong>kendaraan, sistem kendali (<em>onboard/remote</em>), navigasi, &amp; persiapan zona operasi</strong> (<em>Annex A</em>) (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan kepatuhan <strong><code>ISO 3691-4:2023</code></strong> dan <strong><code>ANSI/ITSDF B56.5-2024</code></strong> sebagai syarat wajib dalam dokumen tender pengadaan robot. 2. Identifikasi bahaya yang <strong>tidak</strong> dicakup standar ini (mis. muatan logam cair, atmosfer mudah meledak, atau jalan umum) untuk kajian keselamatan khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Perusahaan otomotif multinasional menolak unit prototipe robot lokal saat <em>FAT</em> karena tidak melampirkan <strong>berkas verifikasi <code>ISO 3691-4</code></strong> untuk fungsi berhenti darurat dan pengereman beban penuh! Latihan: apakah <code>ISO 3691-4:2023</code> mencakup truk yang dikemudikan sepenuhnya lewat <em>remote control</em>? Jawaban: <strong>tidak</strong>, karena kendaraan tersebut tidak dikategorikan <em>driverless</em> otonom.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada cakupan standar internasional; analisis K3 pabrik umum merujuk Buku 67.</p>
  <h4>Keterkaitan</h4><p>Dasar regulasi bagi desain sensor zona deteksi Bab 3B dan persiapan lorong Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap robot gudang berkecepatan lambat otomatis aman tanpa verifikasi standar.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Deteksi Rintangan: <em>Safety LiDAR</em>, <em>Bumper</em>, dan <em>E-Stop</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah sensor deteksi rintangan: <em>safety lidar</em>, <em>bumper</em>, dan <em>e-stop</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang zona peringatan dan zona henti berdasarkan kecepatan serta jarak pengereman.</p>
  <h4>Poin bahasan</h4><p>Sistem keselamatan utama memadukan <strong>dua zona pada <em>safety LiDAR</strong></em>: <strong>(1) <em>Warning Field</strong></em> (robot melambat dan membunyikan alarm saat manusia terdeteksi di jarak jauh); dan <strong>(2) <em>Protective/Stop Field</strong></em> (pengereman darurat otomatis sebelum menyentuh manusia!). Lengkapi dengan <strong><code>safety bumper</code> fisik</strong> untuk sudut mati dan tombol <strong><code>E-Stop</code> merah</strong> (<code>ISO 13850:2015</code>) yang mudah dijangkau di setiap sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus jarak henti aman minimum: <strong><code>d_stop ≥ v × (t_reaksi + t_rem) + margin_keselamatan</code></strong>; makin cepat robot, makin lebar <em>protective field</em>! (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak henti aktual pada <strong>kecepatan maksimum dan beban penuh</strong> di permukaan lantai paling licin (mis. sedikit berdebu). 2. Lakukan uji fisik memakai boneka uji silinder (<code>test piece</code>) sesuai ukuran standar untuk membuktikan robot benar berhenti <em>sebelum</em> kontak.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot bermuatan <code>1.000 kg</code> melaju <strong><code>1,5 m/s</code></strong> dengan waktu reaksi + rem <strong><code>0,8 detik</code></strong> membutuhkan jarak henti minimal <strong><code>1,2 m</code></strong> — ditambah margin <code>0,3 m</code>, maka <em>protective field</em> wajib diatur <strong><code>≥ 1,5 m</code></strong> di depan! Latihan: mengapa <code>protective field</code> harus berubah secara dinamis saat robot berbelok? Jawaban: mencegah tabrakan samping pada ujung beban yang menyapu keluar jalur.</p>
  <h4>Batas Cakupan</h4><p>Membahas persyaratan fungsional sensor; desain rangkaian elektronik internal <em>safety PLC</em> di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mendasari penentuan jarak aman zona campuran manusia-robot Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mempersempit zona stop agar robot tidak sering berhenti meski jarak henti fisik belum tercapai.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Zona Operasi: <em>Hazard</em>, <em>Confined</em>, dan <em>Operating Zones</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah klasifikasi zona operasi: <em>hazard</em>, <em>confined</em>, dan <em>operating zones</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur pemisahan ruang gerak manusia dan kendaraan otomatis sesuai tingkat risiko.</p>
  <h4>Poin bahasan</h4><p><code>ISO 3691-4</code> membedakan tiga jenis zona: <strong>(1) <em>Operating Zone</strong></em> (area umum tempat robot dan pekerja berbagi jalur dengan aturan jelas); <strong>(2) <em>Restricted/Hazard Zone</strong></em> (area sempit dengan celah <strong><code>&lt; 0,5 m</code></strong> antara robot dan dinding yang <strong>harus diberi pengaman fisik/interlock atau kecepatan sangat rendah</strong>); dan <strong>(3) <em>Confined Zone</strong></em> (area tertutup khusus robot tanpa akses pekerja normal).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas celah aman terjepit (<em>clearance</em>): jaga ruang bebas samping <strong><code>≥ 0,5 m</code></strong> di seluruh jalur yang dapat dimasuki pekerja! (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur celah tersempit sepanjang lintasan robot termasuk <em>overhang</em> palet muatan terhadap tiang gedung dan kaki rak. 2. Pasang marka lantai tegas, rambu <strong><code>ISO 7010</code></strong>, serta cermin cembung atau <em>blue spot light</em> di setiap tikungan buta (<em>blind corner</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Di satu lorong penyempitan dengan celah tersisa <strong><code>0,35 m</code></strong>, tim keselamatan menerapkan <strong>batas kecepatan otomatis <code>0,3 m/s</code> + lampu proyektor peringatan biru + rambu larangan pejalan kaki</strong> sehingga risiko terjepit teratasi! Latihan: kapan pagar pengaman dengan <em>door interlock</em> wajib dipasang? Jawaban: di sekitar area kerja <code>AS/RS</code> dan stasiun transfer otomatis <em>high-speed</em>.</p>
  <h4>Batas Cakupan</h4><p>Khusus mengatur tata ruang zona AGV/AMR; desain pagar tahan gempa rak dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keselamatan kendaraan ke manajemen trafik armada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang rak baru terlalu mepet ke jalur AGV tanpa mengecek ulang celah 0,5 m.</p>
  </details>
  <details>
  <summary><h3>D. Interaksi Aman dengan <em>Forklift</em> Manual dan Pejalan Kaki</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah interaksi aman dengan <em>forklift</em> manual dan pejalan kaki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan prioritas lalu lintas agar kendaraan otomatis tidak tertabrak operator.</p>
  <h4>Poin bahasan</h4><p>Dalam gudang campuran, sumber kecelakaan paling umum justru bukan robot menabrak manusia, melainkan <strong><em>forklift</em> manual menabrak <code>AGV</code> atau memblokir jalur</strong>. Terapkan sistem <strong><code>traffic lights</code> di persimpangan</strong>, aturan <strong>&#x27;pejalan kaki selalu prioritas&#x27;</strong>, sensor pintu otomatis terhubung, dan pelatihan kesadaran bagi seluruh pengemudi <em>forklift</em> sebelum sistem diaktifkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kewajiban pengguna (<code>ANSI/ITSDF B56.5-2024 Bagian 6.3</code>): <strong>pelatihan resmi personel operasional &amp; perawatan</strong> wajib tercatat sebelum armada dipakai! (ANSI/ITSDF B56.5, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang lampu lantai atau indikator arah suara/cahaya (<em>turn signals</em>) pada setiap <code>AGV/AMR</code> agar niat beloknya terbaca jelas oleh pekerja sekitar. 2. Larang operator menyalin atau menempatkan palet sementara di jalur berlabel marka kuning <code>AGV</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah mewajibkan <strong>sesi simulasi lapangan <code>2 jam</code></strong> bagi <code>35</code> pengemudi <em>forklift</em> tentang cara kerja zona rem <code>AGV</code>, insiden senggolan kecil di area <em>dock</em> turun dari <strong><code>7</code> kali/bulan menjadi <code>0</code>!</strong> Latihan: mengapa operator tidak boleh berjalan melompati jalur depan <code>AGV</code> saat melaju? Jawaban: memicu pengereman mendadak berulang yang berisiko menggulingkan muatan berat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interaksi operasional gudang campuran; perancangan jalan raya umum di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kajian keselamatan Bab 3 sebelum pengujian <em>FAT/SAT</em> di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan robot otomatis penuh tanpa sosialisasi dan pelatihan pengemudi forklift.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Verifikasi Keselamatan dan Pemeliharaan <em>Safety Sensor</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah pengujian verifikasi keselamatan dan pemeliharaan <em>safety sensor</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keandalan fitur keselamatan sepanjang masa pakai kendaraan otomatis.</p>
  <h4>Poin bahasan</h4><p>Fungsi keselamatan tidak cukup diuji sekali saat serah terima proyek! Jadwalkan <strong>inspeksi berkala mingguan/bulanan</strong> untuk membersihkan lensa <code>*safety LiDAR*</code>, menguji tombol <code>E-Stop</code>, memeriksa aus ban/rem, dan mencatat setiap kali sensor dimodifikasi. Setiap perubahan peta kecepatan atau muatan mewajibkan <strong>kajian ulang risiko (<em>re-validation</em>)</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip dokumentasi: catat hasil uji jarak henti dan uji <code>test piece</code> di <em>safety logbook</em> untuk audit K3 tahunan (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan pembersihan jendela optik <em>LiDAR</em> hanya memakai kain mikrofiber lembut bebas gores dan cairan pembersih sesuai manual. 2. Larang keras teknisi mem-<em>bypass</em> atau mematikan zona <em>protective field</em> demi mempercepat waktu siklus sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat perawatan triwulan, uji <code>E-Stop</code> mengungkap <code>1</code> tombol belakang agak macet akibat benturan troli; penggantian segera menjaga seluruh armada tetap mematuhi <strong><code>ISO 3691-4</code></strong>! Latihan: mengapa goresan dalam pada kaca <em>LiDAR</em> berbahaya? Jawaban: dapat membelokkan sinar laser sehingga memicu <em>blind spot</em> atau henti palsu beruntun.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pemeliharaan rutin fitur keselamatan; kalibrasi laboratorium optik di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menjembatani ke arsitektur navigasi serta manajemen armada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai robot dengan lampu peringatan rusak atau stiker reflektif tertutup debu.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Navigasi, <em>Fleet Management</em>, dan Manajemen Trafik Armada</h2></summary>
<p><strong>Catatan:</strong> Memahami bagaimana puluhan robot dikoordinasikan tanpa macet (<em>deadlock</em>) atau tabrakan.</p>
  <details>
  <summary><h3>A. Membandingkan Teknologi Navigasi: Magnetik, <em>QR</em>, Reflektor, dan <em>SLAM</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah membandingkan teknologi navigasi: magnetik, <em>qr</em>, reflektor, dan <em>slam</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai ketepatan berhenti (<em>docking accuracy</em>) dan biaya pemasangan tiap metode navigasi.</p>
  <h4>Poin bahasan</h4><p>Ketepatan posisi menentukan kelancaran serah-terima ke konveyor atau <code>AS/RS</code>. <strong>Pita magnetik</strong> (<code>±10 mm</code>) murah tapi kaku; <strong>Grid <code>QR code</code></strong> (<code>±5–10 mm</code>) populer untuk <em>e-commerce</em> karena sangat cepat diinstal; <strong>Reflektor laser segitiga</strong> (<code>±5 mm</code>) unggul di gudang besar berdebu ringan; dan <strong>Natural Feature <code>SLAM</code></strong> (<code>±10–25 mm</code>) paling fleksibel tanpa tanda fisik tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Persyaratan <em>docking</em>: untuk transfer langsung ke konveyor presisi, umumnya dibutuhkan ketepatan akhir <strong><code>≤ ±5–10 mm</code></strong> (sering dibantu <em>V-marker/fiducial</em> lokal!) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur toleransi mekanis di stasiun serah-terima sebelum memilih teknologi navigasi utama. 2. Kombinasikan navigasi bebas <strong><code>SLAM</code></strong> di lorong terbuka dengan penanda <strong><code>QR</code>/laser lokal</strong> tepat di depan stasiun <em>docking</em> untuk hasil akurat sekaligus fleksibel.</p>
  <h4>Contoh &amp; latihan</h4><p>Armada <code>AMR</code> memindai dinding gudang memakai <code>SLAM</code> sepanjang perjalanan <code>80 m</code>, lalu beralih mengunci <strong><code>QR</code> lantai</strong> <code>1 m</code> terakhir di depan konveyor — menghasilkan akurasi parkir <strong><code>±4 mm</code></strong> setiap kali! Latihan: mengapa permukaan lantai hitam mengilap dapat mengganggu kamera <em>QR</em>? Jawaban: pantulan lampu plafon (<em>glare</em>) menyamarkan kontras kode hitam-putih.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemilihan metode navigasi industri; formulasi matematis filter Kalman di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perangkat keras kendaraan Bab 2 dengan logika kontrol armada Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Memilih navigasi akurasi ±30 mm untuk stasiun transfer konveyor berbibir sempit.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Penugasan Armada (<em>Task Dispatching</em>) dan <em>Nearest-Vehicle</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah algoritma penugasan armada (<em>task dispatching</em>) dan <em>nearest-vehicle</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan aturan pembagian misi agar jarak tempuh kosong (<em>deadhead</em>) minimal.</p>
  <h4>Poin bahasan</h4><p>Ketika <code>WMS</code> menerbitkan <code>10</code> misi angkut baru, <strong><code>Fleet Manager</code></strong> memutuskan robot mana yang paling efisien mengerjakannya. Strategi dasar meliputi: <strong>(1) <em>Nearest Idle Vehicle</strong></em> (paling dekat dan bebas); <strong>(2) <em>Workstation Priority</strong></em> (mendahulukan stasiun yang hampir kehabisan bahan); dan <strong>(3) <em>Battery-Aware Dispatch</strong></em> (tidak menugaskan robot dengan baterai <code>&lt; 25%</code> untuk rute panjang!).</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik efisiensi armada: <strong><code>Deadhead Ratio = Jarak Tempuh Kosong / Total Jarak Tempuh</code></strong> (target praktis <strong><code>&lt; 35–40%</code></strong>!) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gabungkan aturan jarak terdekat dengan prioritas urgensi pesanan agar robot cepat mengambil muatan di sekitar titik <em>drop-off</em> terakhirnya (<em>dual-command</em>). 2. Pantau rasio <code>deadhead</code> mingguan untuk mengevaluasi posisi stasiun parkir (<em>staging area</em>) robot saat menganggur.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan titik parkir siaga (<code>staging</code>) dari sudut gudang ke <strong>tengah area <em>inbound-outbound</strong></em> memangkas rasio <strong><code>deadhead</code> dari <code>48%</code> menjadi <code>31%</code></strong>, setara menambah kapasitas <code>2</code> unit robot tanpa membeli alat baru! Latihan: apa akibat memilih aturan <code>FIFO</code> murni untuk pembagian tugas robot? Jawaban: robot terdekat bisa menganggur sementara robot di ujung jauh dipaksa berjalan kosong melintasi gedung.</p>
  <h4>Batas Cakupan</h4><p>Membahas logika penugasan operasional armada, bukan pengkodean internal optimasi graf.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan pencegahan macet lorong di Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua robot yang selesai tugas kembali ke sudut gudang jauh yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan <em>Deadlock</em>, <em>Zoning</em>, dan Aturan Lorong Satu Arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah pencegahan <em>deadlock</em>, <em>zoning</em>, dan aturan lorong satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan kebuntuan lalu lintas saat dua robot berpapasan di lorong sempit.</p>
  <h4>Poin bahasan</h4><p>Ketika dua robot saling berhadapan di lorong satu jalur dan keduanya menunggu pihak lain mundur, terjadilah <strong><code>deadlock</code></strong> yang melumpuhkan armada! Pencegahan baku mencakup: <strong>(1) Desain jalur satu arah (<em>one-way loops</em>)</strong>; <strong>(2) <em>Block/Zone Locking</strong></em> (hanya <code>1</code> robot boleh memesan satu segmen lorong sempit pada satu waktu); dan <strong>(3) <em>Right-of-Way Priority</strong></em> bagi robot bermuatan penuh atau pesanan darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan dasar aliran: <strong><code>one-way flow</code></strong> memangkas kompleksitas trafik dan risiko <strong><code>deadlock</code></strong> secara drastis pada armada <strong><code>&gt; 10</code> unit</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji skenario kepadatan puncak di perangkat lunak <strong>simulasi digital</strong> sebelum mengaktifkan jalur nyata di pabrik. 2. Sediakan kantong minggir (<em>passing bay</em>) di dekat titik transfer agar antrean robot tidak memblokir jalan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah dua koridor tengah dari dua arah menjadi <strong>satu arah melingkar</strong> langsung menaikkan <em>throughput</em> armada <code>16</code> unit sebesar <strong><code>+28%</code></strong> dan menghapus insiden <code>deadlock</code> harian! Latihan: robot mana yang sebaiknya diberi prioritas di persimpangan sibuk? Jawaban: robot <strong>bermuatan penuh</strong> atau yang melayani <strong>lini produksi utama (<em>starvation prevention</em>)</strong>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada aturan tata letak trafik; teori kompleksitas algoritma jalur terpendek ada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain jalur ke integrasi protokol standar VDA 5050 di Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menyusun rute bolak-balik dua arah di lorong sempit selebar satu bodi robot.</p>
  </details>
  <details>
  <summary><h3>D. Interoperabilitas Multi-Vendor: Pengantar Standar <strong><code>VDA 5050</code></strong></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah interoperabilitas multi-vendor: pengantar standar <strong><code>vda 5050</code></strong>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari ketergantungan pada satu merek robot (<em>vendor lock-in</em>).</p>
  <h4>Poin bahasan</h4><p>Di pabrik besar, sering kali satu merek <code>AGV forklift</code> bekerja berdampingan dengan merek lain <code>AMR tote</code>. Standar terbuka <strong><code>VDA 5050</code></strong> (menggunakan komunikasi <code>MQTT/JSON</code>) menetapkan bahasa pesan seragam antara <strong><code>Master Control / WMS</code></strong> dan berbagai merek robot berbeda sehingga seluruh armada dapat dikelola dalam <strong>satu papan trafik terpadu</strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Manfaat utama <code>VDA 5050</code>: <strong>mencegah <em>vendor lock-in</strong></em> dan menyatukan <strong>manajemen persimpangan lintas merek</strong> (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tanyakan kepatuhan versi <strong><code>VDA 5050</code></strong> sejak tahap RFQ apabila berencana memakai lebih dari satu pemasok robot dalam <code>3–5 tahun</code> ke depan. 2. Pastikan seluruh vendor menyepakati format peta bersama serta aturan zona <em>locking</em> di titik perpotongan jalur.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gudang suku cadang berhasil menjalankan <code>8</code> <code>AMR</code> merek A dan <code>4</code> <code>AGV</code> berat merek B di lorong yang sama berkat satu <em>Master Fleet Controller</em> berbasis <strong><code>VDA 5050</code></strong> tanpa tabrakan maupun <em>deadlock</em>! Latihan: protokol transportasi pesan ringan apa yang umum dipakai di balik <code>VDA 5050</code>? Jawaban: <strong><code>MQTT</code></strong> dengan format data <strong><code>JSON</code></strong>.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada konsep interoperabilitas sistem; skema JSON lengkap merujuk spesifikasi resmi VDA.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke integrasi perangkat lunak WMS/WCS pada Bab 10–11.</p>
  <h4>Kesalahan umum</h4><p>Membeli dua merek robot berbeda dengan dua sistem trafik terpisah untuk lorong yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Kesehatan Armada (<em>Fleet Diagnostics</em> &amp; <em>Error Recovery</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah pemantauan kesehatan armada (<em>fleet diagnostics</em> &amp; <em>error recovery</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat pemulihan ketika robot berhenti akibat rintangan atau gangguan baterai.</p>
  <h4>Poin bahasan</h4><p>Setiap menit robot berhenti karena alarm tak tertangani langsung menurunkan kapasitas gudang. Layar <em>monitoring</em> pusat wajib menampilkan <strong>status <em>real-time</em> (<code>Running/Idle/Charging/Error</code>)</strong>, kode kesalahan jelas, serta <strong>notifikasi <em>mobile</strong></em> kepada petugas <em>floor captain</em> agar hambatan kecil (mis. kardus jatuh di jalur) dapat disingkirkan dalam <strong><code>&lt; 2 menit</code></strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Target respons operasional: <strong><code>MTTR</code> (<em>Mean Time To Recover</em>) gangguan ringan <code>&lt; 5 menit</code></strong> dengan dukungan panduan visual di layar robot (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat seluruh kode <em>error</em> harian untuk mengidentifikasi <code>3</code> lokasi paling sering memicu <em>stop</em> palsu (<strong><code>hotspots</code></strong>). 2. Perbaiki akar masalah lingkungan di <em>hotspot</em> tersebut (mis. pencahayaan silau, celah lantai, atau pekerja menaruh troli sembarangan).</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis log armada menemukan <strong><code>70%</code> alarm <code>obstacle stop</code></strong> ternyata terjadi di satu pintu gudang akibat tirai plastik tipis yang berkibar tertiup angin! Mengganti tirai dengan <em>high-speed roll door</em> langsung menaikkan <em>availability</em> armada dari <code>88%</code> ke <strong><code>97,5%</code></strong>! Latihan: mengapa melacak lokasi <em>error</em> di peta (<em>heatmap</em>) lebih efektif daripada sekadar menyuruh operator cepat menekan <em>reset</em>? Jawaban: menyingkap akar penyebab berulang sehingga gangguan berhenti permanen.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada manajemen operasi harian armada; perbaikan komponen motorik internal merujuk manual vendor.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum masuk ke perhitungan kapasitas armada di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan robot berhenti diam di tengah lorong selama 30 menit karena tidak ada sistem peringatan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Perhitungan Kapasitas dan Jumlah Armada AGV/AMR</h2></summary>
<p><strong>Catatan:</strong> Menghitung kebutuhan unit armada secara kuantitatif berdasarkan waktu siklus, trafik, dan baterai.</p>
  <details>
  <summary><h3>A. Memecah Komponen Waktu Siklus Angkut (<em>Cycle Time</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah memecah komponen waktu siklus angkut (<em>cycle time</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung durasi satu misi penuh dari penjemputan hingga siap menerima misi berikutnya.</p>
  <h4>Poin bahasan</h4><p>Satu siklus perjalanan robot (<code>T_c</code>) terdiri atas lima elemen: <strong>(1) <em>Empty Travel</em> (<code>T_e</code>)</strong> menuju titik jemput; <strong>(2) <em>Load Time</em> (<code>T_l</code>)</strong> (parkir presisi + angkat palet); <strong>(3) <em>Loaded Travel</em> (<code>T_f</code>)</strong> menuju tujuan; <strong>(4) <em>Unload Time</em> (<code>T_u</code>)</strong>; dan <strong>(5) <em>Turn/Delay</em> (<code>T_d</code>)</strong> (belok, tunggu persimpangan, atau pintu otomatis). Gunakan <strong>kecepatan efektif rata-rata</strong>, bukan kecepatan puncak brosur!</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus waktu siklus total: <strong><code>T_c = (d_e / v_e) + T_l + (d_f / v_f) + T_u + T_d</code></strong> (satuan konsisten: <code>meter, m/s, detik</code>) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur jarak nyata mengikuti jalur belok (bukan garis lurus burung!) dari denah gudang. 2. Gunakan kecepatan rata-rata realistis (mis. <code>0,8–1,2 m/s</code> pada area bercampur manusia, lebih rendah di tikungan) agar hasil tidak terlalu optimistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <code>d_e = 60 m</code> (<code>v_e = 1,2 m/s</code> → <code>50 s</code>), <code>T_l = 20 s</code>, <code>d_f = 90 m</code> (<code>v_f = 1,0 m/s</code> → <code>90 s</code>), <code>T_u = 20 s</code>, dan <code>T_d = 30 s</code>, maka total waktu siklus <strong><code>T_c = 210 detik</code> (<code>3,5 menit</code>)</strong> atau sekitar <strong><code>17,1 misi/jam</code></strong> per unit! Latihan: mengapa <code>v_f</code> (bermuatan) umumnya lebih lambat dibanding <code>v_e</code> (kosong)? Jawaban: batas pengereman aman beban berat serta kecepatan belok lebih rendah demi stabilitas.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perhitungan kapasitas dasar analitis; pemodelan stokastik lanjut di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Masukan langsung untuk rumus jumlah armada pada Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka kecepatan puncak lurus di katalog untuk seluruh panjang lintasan berkelok.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Jumlah Armada Minimum (<code>N_fleet</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah rumus jumlah armada minimum (<code>n_fleet</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan unit armada dengan faktor efisiensi, trafik, dan pengisian daya.</p>
  <h4>Poin bahasan</h4><p>Jumlah minimum kendaraan (<code>N</code>) dihitung dari <strong>total permintaan beban kerja per jam (<code>λ × T_c</code>)</strong> dibagi <strong>waktu kerja efektif satu unit per jam (<code>3.600 × E_t × E_b × E_a</code>)</strong> — di mana <strong><code>E_t</code></strong> = efisiensi trafik (<em>congestion</em>, tipikal <code>0,85–0,90</code>), <strong><code>E_b</code></strong> = faktor ketersediaan baterai (<em>charging</em>, <code>0,80–0,90</code>), dan <strong><code>E_a</code></strong> = <em>availability</em> teknis (<code>0,95</code>). Selalu <strong>bulatkan ke atas (<code>CEIL</code>)</strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus baku (<code>Tompkins et al., 2010</code>): <strong><code>N = ⌈ (λ × T_c) / (3.600 × E_t × E_b × E_a) ⌉</code></strong> (satuan <code>T_c</code> dalam <code>detik</code>, <code>λ</code> dalam <code>misi/jam</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan nilai permintaan <strong>jam puncak (<em>peak hour</em>)</strong>, bukan sekadar rata-rata <code>24 jam</code>, jika gudang tidak mentolerir penumpukan palet. 2. Lakukan uji sensitivitas <code>±15%</code> pada <code>T_c</code> dan <code>E_t</code> guna melihat apakah butuh <code>1</code> unit cadangan ekstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <strong><code>λ = 60 palet/jam</code></strong>, <strong><code>T_c = 210 detik</code></strong>, <code>E_t = 0,88</code>, <code>E_b = 0,85</code>, dan <code>E_a = 0,95</code>: penyebut = <strong><code>2.558 s/jam</code></strong>; maka <strong><code>N = ⌈ (60 × 210) / 2.558 ⌉ = ⌈ 4,93 ⌉ = 5 unit</code></strong> (atau <strong><code>6 unit</code></strong> bila manajemen meminta <code>1</code> unit <em>buffer</em> perawatan)! Latihan: apa yang terjadi bila <code>E_b</code> dan <code>E_t</code> lupa dimasukkan? Jawaban: <code>N = ⌈ 3,5 ⌉ = 4 unit</code>, menyebabkan antrean menumpuk parah tiap jam sibuk!</p>
  <h4>Batas Cakupan</h4><p>Menggunakan model analitis deterministik; antrean dinamis divalidasi dengan simulasi Bab 5E.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data siklus 5A menuju strategi buffer &amp; puncak beban 5C.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan hasil <code>4,93</code> menjadi <code>4</code> atau melupakan waktu <em>charging</em> di penyebut.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Beban Puncak (<em>Peak-to-Average</em>) dan <em>Buffer Staging</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah mengelola beban puncak (<em>peak-to-average</em>) dan <em>buffer staging</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pembelian armada berlebihan hanya untuk melayani 1 jam tersibuk dalam sehari.</p>
  <h4>Poin bahasan</h4><p>Jika permintaan rata-rata <code>30 palet/jam</code> tetapi melonjak ke <code>70 palet/jam</code> hanya pada pukul <code>15.00–16.00</code>, membeli armada penuh untuk puncak <code>70</code> membuat separuh robot menganggur sepanjang hari! Gunakan <strong><code>staging/accumulation buffer</code></strong> (jalur antrean palet sebelum <em>dock</em>) untuk meratakan beban sehingga ukuran armada lebih ekonomis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio beban puncak: <strong><code>Peak Factor = Throughput Puncak / Throughput Rata-rata</code></strong> (bila <code>&gt; 1,6×</code>, wajib evaluasi <em>staging buffer</em>!) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar profil <em>throughput</em> per jam selama satu minggu penuh untuk melihat lebar dan tinggi puncak permintaan. 2. Hitung kapasitas area <em>staging</em> yang mampu menyerap lonjakan selama <code>30–60 menit</code> tanpa menghambat jalur truk.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menambah <strong><code>12</code> slot palet <em>buffer</strong></em> di dekat <em>dock</em> pengiriman, pabrik memangkas kebutuhan <code>AGV</code> dari <strong><code>8</code> unit menjadi <code>6</code> unit</strong> — menghemat investasi besar sekaligus menjaga waktu muat truk tetap tepat waktu! Latihan: kapan <code>buffer</code> <em>tidak</em> bisa menggantikan tambahan unit robot? Jawaban: bila laju rata-rata jangka panjang memang melebihi kapasitas armada.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penyeimbangan kapasitas harian; perancangan jadwal <em>shift</em> pabrik berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan ukuran armada Bab 5B dengan anggaran investasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merancang jumlah robot hanya berdasarkan satu angka rata-rata tahunan tanpa melihat jam sibuk.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Jumlah Stasiun Pengisian Daya (<em>Chargers</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah menghitung jumlah stasiun pengisian daya (<em>chargers</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak terjadi antrean panjang robot yang menunggu colokan baterai.</p>
  <h4>Poin bahasan</h4><p>Jumlah <em>charger</em> (<code>N_chg</code>) tergantung pada rasio <strong>waktu isi daya terhadap waktu kerja baterai</strong>. Bila satu unit robot menghabiskan <code>15%</code> waktunya untuk <em>charging</em> (<code>1 - E_b = 0,15</code>), secara teori <code>1</code> <em>charger</em> bisa melayani hingga <code>~6</code> robot — tetapi karena jadwal misi acak, tambahkan margin keamanan <strong><code>20–30%</code></strong> agar robot tidak pernah mati daya di tengah lorong!</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus estimasi kasar <em>charger</em>: <strong><code>N_chg = ⌈ N × (t_charge / t_run) × 1,25 ⌉</code></strong> (untuk <code>LiFePO₄</code> <em>opportunity charging</em>) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tempatkan stasiun <em>charger</em> tersebar dekat titik <em>staging</em> atau <em>drop-off</em> utama guna memangkas perjalanan kosong menuju ruang <em>charger</em>. 2. Pastikan kapasitas panel listrik dan MCB cabang mencukupi bila seluruh <em>charger</em> menarik arus puncak serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk armada <strong><code>12</code> robot</strong> dengan <code>t_charge = 12 menit</code> setiap <code>60 menit</code> operasi (<code>rasio = 0,20</code>): <strong><code>N_chg = ⌈ 12 × 0,20 × 1,25 ⌉ = ⌈ 3,0 ⌉ = 3</code> stasiun <em>auto-charge</strong></em> (aman dan tersebar di <code>2</code> zona)! Latihan: mengapa <code>charger</code> sebaiknya <em>tidak</em> diletakkan di lorong sempit satu arah? Jawaban: robot yang sedang mengisi daya akan memblokir jalur seluruh armada lain.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada jumlah dan tata letak operasional charger; desain listrik panel dibahas di bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perencanaan armada Bab 5B sebelum validasi simulasi 5E.</p>
  <h4>Kesalahan umum</h4><p>Membeli 1 charger saja untuk 10 robot dengan asumsi jadwal isi daya tidak pernah bentrok.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Wajib Melakukan Simulasi <em>Discrete-Event</em> (<code>DES</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah kapan wajib melakukan simulasi <em>discrete-event</em> (<code>des</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas rumus analitis dan nilai tambah simulasi dinamis sebelum investasi besar.</p>
  <h4>Poin bahasan</h4><p>Rumus analitis (Bab 5B) sangat cepat untuk estimasi awal dan <em>budgeting</em>, tetapi <strong>tidak menangkap interaksi acak</strong> seperti kemacetan persimpangan, antrean <em>lift</em>, dan variasi kedatangan truk! Untuk armada <strong><code>≥ 8–10</code> unit</strong> atau tata letak kompleks bercabang banyak, jalankan <strong>simulasi <em>discrete-event</strong></em> (<code>FlexSim</code>, <code>Plant Simulation</code>, <code>AnyLogic</code>) guna memvalidasi kapasitas nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan investasi: <strong><code>&lt; 8</code> robot sederhana → hitung analitis cukup</strong> | <strong><code>≥ 8–10</code> robot kompleks → wajib validasi simulasi <code>DES</code>!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan minimal <code>5–10</code> replikasi simulasi dengan variasi kedatangan acak untuk mengukur <strong>utilisasi puncak dan waktu tunggu terburuk (<code>P95</code>)</strong>. 2. Uji skenario kegagalan (<code>1</code> robot rusak atau <code>1</code> pintu terkunci) untuk memastikan sistem tetap tangguh.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumus analitis awalnya merekomendasikan <code>10</code> robot, tetapi <strong>simulasi <code>DES</code></strong> mengungkap kemacetan di persimpangan <em>lift</em> menaikkan waktu tunggu hingga <strong><code>+25%</code></strong> — dengan menambah <code>1</code> jalur pintas <em>bypass</em>, target <code>throughput</code> tetap tercapai cukup dengan <code>10</code> robot! Latihan: sebutkan satu output penting simulasi <code>DES</code> yang tidak bisa diberikan rumus <code>N = λT/3600</code>. Jawaban: <strong>distribusi panjang antrean di persimpangan dan persentil waktu tunggu (<code>P95</code>)</strong>.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan kriteria kapan perlu simulasi; tutorial perangkat lunak simulasi di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian AGV/AMR (Bab 2–5) dan membuka bagian AS/RS (Bab 6–9).</p>
  <h4>Kesalahan umum</h4><p>Langsung memesan armada 20 robot beranggaran miliaran tanpa satu pun uji simulasi lalu lintas.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Arsitektur dan Jenis Sistem AS/RS (<em>Automated Storage &amp; Retrieval</em>)</h2></summary>
<p><strong>Catatan:</strong> Mengenal ragam teknologi penyimpanan vertikal otomatis dari beban palet hingga tote kecepatan tinggi.</p>
  <details>
  <summary><h3>A. Mengenal <code>Unit-Load AS/RS</code> (<em>Stacker Crane</em> Palet)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah mengenal <code>unit-load as/rs</code> (<em>stacker crane</em> palet).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami struktur, jangkauan ketinggian, dan skenario ideal gudang rak palet otomatis.</p>
  <h4>Poin bahasan</h4><p><strong><code>Unit-Load AS/RS</code></strong> menggunakan <strong>derek penumpuk (<em>stacker crane/SRM</em>)</strong> yang bergerak di atas rel tunggal lorong sempit (<em>single/double-deep</em>) untuk menyimpan dan mengambil palet penuh <strong><code>500–1.500 kg</code></strong> hingga ketinggian <strong><code>20–40 meter</code></strong>. Sistem ini sangat memaksimalkan kepadatan lahan (<strong><code>3–4×</code> lebih rapat</strong> dibanding rak <em>forklift</em> biasa) dan amat populer pada pabrik minuman serta gudang beku (<em>cold storage</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi dasar: <strong><code>1</code> crane melayani <code>1</code> lorong (<em>captive aisle</em>)</strong> untuk <em>throughput</em> maksimum, atau berpindah lorong via <em>transfer car</em> untuk menghemat investasi (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan biaya tanah per m² terhadap biaya struktur bangunan tinggi (<em>rack-clad</em> vs bangunan konvensional) sebelum menetapkan tinggi <code>AS/RS</code>. 2. Pilih <code>single-deep</code> untuk akses <code>100%</code> acak tiap SKU cepat, atau <code>double-deep</code> bila banyak palet ber-SKU sama (<em>high density</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Di kawasan industri bernilai lahan tinggi, gedung <strong><code>AS/RS</code> setinggi <code>28 m</code></strong> hanya membutuhkan <strong><code>30%</code> luas tanah</strong> dibanding gudang konvensional <code>8 m</code> dengan kapasitas <code>18.000</code> palet yang sama — sekaligus memangkas beban listrik pendingin <em>cold storage</em>! Latihan: kelemahan utama konfigurasi <code>double-deep</code> saat mengambil palet belakang? Jawaban: perlu memindahkan palet depan terlebih dahulu (<em>reshuffling</em>) bila SKU berbeda.</p>
  <h4>Batas Cakupan</h4><p>Membahas karakteristik operasional unit-load AS/RS; desain detail struktur derek baja tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jenis AS/RS pertama sebelum membahas Mini-Load dan Shuttle pada Bab 6B–6C.</p>
  <h4>Kesalahan umum</h4><p>Memilih double-deep untuk gudang dengan ribuan SKU unik yang masing-masing hanya 1 palet.</p>
  </details>
  <details>
  <summary><h3>B. Sistem <code>Mini-Load AS/RS</code> untuk <em>Tote</em>, Karton, dan Suku Cadang</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah sistem <code>mini-load as/rs</code> untuk <em>tote</em>, karton, dan suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip AS/RS ukuran kompak untuk layanan <em>goods-to-person</em>.</p>
  <h4>Poin bahasan</h4><p><strong><code>Mini-Load AS/RS</code></strong> bekerja dengan prinsip <em>stacker crane</em> yang sama namun diperkecil khusus untuk <strong><code>tote/bin/karton</code> (<code>15–50 kg</code>)</strong>. Sangat cocok untuk gudang suku cadang otomotif, farmasi, atau pusat pemenuhan pesanan (<em>fulfillment</em>) bernilai tinggi yang membutuhkan <strong>akurasi ekstrem (<code>99,9%</code>)</strong> dan keamanan akses produk tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja tipikal: <strong><code>Mini-Load</code> = <code>80–150</code> siklus ganda/jam per lorong</strong> dengan kepadatan tinggi <code>goods-to-person</code> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Standarisasi ukuran <strong><code>tote</code></strong> (<code>600×400 mm</code> atau sejenisnya) beserta sekat dalam (<em>dividers</em>) agar <code>1</code> <em>tote</em> dapat menampung beberapa SKU kecil sekaligus secara rapi. 2. Pastikan stasiun kerja <code>pick station</code> dirancang ergonomis (<code>golden zone</code> tinggi pinggang–dada) untuk kecepatan operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik alat kesehatan menyimpan <strong><code>14.000</code> SKU komponen kecil</strong> dalam <code>Mini-Load AS/RS</code> setinggi <code>9 m</code>; waktu ambil suku cadang turun dari <strong><code>8 menit</code> berjalan kaki</strong> menjadi <strong><code>&lt; 45 detik</code></strong> di meja kerja! Latihan: mengapa keseragaman dimensi dan berat <code>tote</code> wajib dikontrol? Jawaban: menjaga kelancaran cengkeraman garpu/ekstraktor otomatis tanpa macet di lorong.</p>
  <h4>Batas Cakupan</h4><p>Membahas fungsi dan penerapan Mini-Load; perhitungan ketebalan pelat plastik tote di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung bagi sistem Shuttle berkecepatan jauh lebih tinggi di Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan karton penyok atau pita perekat menjuntai masuk ke dalam sistem Mini-Load.</p>
  </details>
  <details>
  <summary><h3>C. Teknologi <em>Multi-Shuttle</em> dan <em>Pallet Shuttle</em> Berkecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah teknologi <em>multi-shuttle</em> dan <em>pallet shuttle</em> berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan pergerakan horizontal dan vertikal guna mendongkrak <em>throughput</em> ekstrem.</p>
  <h4>Poin bahasan</h4><p>Pada <code>stacker crane</code> tunggal, satu mesin harus berjalan horizontal <strong>dan</strong> vertikal sekaligus. <strong><code>Multi-Shuttle</code></strong> memisahkan kedua tugas tersebut: <strong>robot <em>shuttle</em> ringan</strong> melesat horizontal di setiap tingkat rak, sementara <strong><code>lift</code> vertikal cepat</strong> di ujung lorong mengantar <em>tote</em>/palet naik-turun. Hasilnya, <em>throughput</em> per lorong melonjak hingga <strong><code>500–1.000+</code> <em>tote</em>/jam</strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan utama: <strong><code>AS/RS Crane</code> = padat &amp; hemat <em>throughput</em> sedang</strong> | <strong><code>Multi-Shuttle</code> = <em>throughput</em> ekstrem &amp; skalabilitas bertahap</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih arsitektur <em>shuttle</em> bila jumlah pesanan per jam sangat tinggi atau butuh menambah unit <em>shuttle</em> secara bertahap seiring pertumbuhan bisnis. 2. Pastikan keandalan <em>lift</em> ujung lorong dilengkapi jalur cadangan/redundansi karena menjadi titik tunggal kegagalan (<em>single point of failure</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Gudang ritel daring memperbesar kapasitas <code>3×</code> tanpa mengubah rak baja hanya dengan <strong>menambah <code>1</code> <em>shuttle</em> baru per tingkat lorong</strong> setiap tahun menjelang puncak penjualan! Latihan: komponen mana pada sistem <em>multi-shuttle</em> yang paling kritis menentukan batas maksimum <em>throughput</em>? Jawaban: <strong><code>lift</code> vertikal</strong> di ujung lorong sebagai gerbang tunggal keluar-masuk.</p>
  <h4>Batas Cakupan</h4><p>Membahas arsitektur sistem shuttle komersial; desain sirkuit kontrol kapasitor supercap tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan <code>VLM / Carousel</code> pada Bab 6D untuk opsi gudang ruang terbatas.</p>
  <h4>Kesalahan umum</h4><p>Melupakan perhitungan kapasitas lift sehingga puluhan shuttle mengantre diam di ujung rak.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Kompak: <em>Vertical Lift Module</em> (<code>VLM</code>) dan <em>Auto-Cube</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah sistem kompak: <em>vertical lift module</em> (<code>vlm</code>) dan <em>auto-cube</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan solusi hemat ruang untuk bengkel, farmasi, dan area produksi sempit.</p>
  <h4>Poin bahasan</h4><p><strong><code>VLM</code> (<em>Vertical Lift Module</em>)</strong> adalah lemari baja tinggi tertutup berisi baki (<em>trays</em>) di sisi depan-belakang dengan ekstraktor tengah yang mengantar baki langsung ke jendela operator. Untuk kepadatan sangat tinggi berbasis <em>grid</em> tiga dimensi, <strong><code>cube-based AS/RS</code></strong> menumpuk <em>bin</em> saling berhimpitan tanpa lorong sehingga robot bergerak di atas atap <em>grid</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan luas lantai <code>VLM</code>: mampu menghemat <strong><code>70–85%</code> luas lantai</strong> dibandingkan rak arsip/suku cadang statis! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur tinggi bersih langit-langit ruangan serta kapasitas beban lantai (<code>kN/m²</code>) karena <code>VLM</code> memusatkan berat ribuan kg pada tapak kecil. 2. Aktifkan fitur <strong><code>height sensing</code></strong> pada <code>VLM</code> agar jarak antar-baki otomatis rapat mengikuti tinggi barang aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang perawatan pabrik (<code>maintenance crib</code>) seluas <code>25 m²</code> mengganti <strong><code>18</code> lemari besi berantakan</strong> dengan <strong><code>1</code> unit <code>VLM</code> setinggi <code>7 m</code></strong> — stok baut, <em>seal</em>, dan sensor langsung terkunci akses dengan <code>ID card</code> sehingga selisih stok turun ke <strong><code>&lt; 0,5%</code></strong>! Latihan: kelemahan utama sistem <code>cube-based AS/RS</code> untuk SKU yang jarang diambil di tumpukan bawah? Jawaban: robot harus menggali (<em>digging</em>) memindahkan <em>bin</em> di atasnya terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi industri ruang terbatas; pemilihan baja struktur VLM di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyusun matriks perbandingan seluruh jenis AS/RS pada Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan VLM berisi suku cadang baja berat di lantai mezzanine tua tanpa cek daya dukung.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Jenis AS/RS Berdasarkan <em>Density</em> vs <em>Throughput</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah matriks pemilihan jenis as/rs berdasarkan <em>density</em> vs <em>throughput</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi AS/RS paling ekonomis berdasarkan profil stok dan pesanan.</p>
  <h4>Poin bahasan</h4><p>Gunakan diagram <strong>2×2</strong>: <strong>(1) Kepadatan Tinggi + <em>Throughput</em> Rendah–Sedang</strong> → <code>Pallet Shuttle / Deep-Lane</code> atau <code>Double-Deep</code>; <strong>(2) Kepadatan Tinggi + <em>Throughput</em> Tinggi</strong> → <code>Unit-Load / Multi-Shuttle</code>; <strong>(3) Suku Cadang Kecil/Ruang Sempit</strong> → <code>Mini-Load</code> atau <code>VLM</code>; <strong>(4) <em>Picking</em> E-commerce Ultra-Cepat</strong> → <code>Multi-Shuttle</code> atau <code>Cube AS/RS</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah investasi: <strong>jangan membeli sistem <em>high-throughput</em> mahal bila gudang hanya butuh kepadatan penyimpanan (<em>buffer</em>)</strong>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot data profil gudang (<code>jumlah SKU</code>, <code>palet per SKU</code>, <code>baris pesanan/jam</code>, dan <code>tinggi gedung</code>) ke dalam matriks pemilihan sebelum meminta proposal vendor. 2. Minta minimal <code>2–3</code> penawaran arsitektur berbeda dengan perhitungan total biaya (<code>CapEx + OpEx 10 tahun</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gudang penyimpan bahan baku kaleng (hanya <code>25</code> SKU, <code>400</code> palet per SKU, <code>throughput</code> sedang) menghemat <strong><code>35%</code> biaya proyek</strong> setelah memilih <strong><code>Pallet Shuttle</code></strong> daripada <code>Unit-Load Single-Deep</code>! Latihan: mengapa <code>Pallet Shuttle</code> sangat cocok untuk jumlah SKU sedikit namun palet per SKU banyak? Jawaban: memaksimalkan kepadatan lorong dalam (<em>deep-lane</em>) tanpa membuang ruang untuk banyak lorong kerja.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada seleksi konseptual jenis AS/RS; perhitungan derek dan struktur rak ada di Bab 7–8.</p>
  <h4>Keterkaitan</h4><p>Sintesis pemilihan teknologi Bab 6 sebelum masuk ke desain struktur rak ANSI MH16.1 di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mendasarkan pemilihan AS/RS murni pada tampilan brosur animasi 3D vendor.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Struktur Rak, Toleransi, dan Keselamatan AS/RS (<code>ANSI MH16.1-2023</code>)</h2></summary>
<p><strong>Catatan:</strong> Memahami kaidah struktural rak baja, pelat kapasitas, toleransi tegak lurus, dan inspeksi kerusakan.</p>
  <details>
  <summary><h3>A. Prinsip Desain Rak Baja Industri (<code>ANSI MH16.1-2023</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah prinsip desain rak baja industri (<code>ansi mh16.1-2023</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami aturan beban, seismik, dan tanggung jawab pemilik fasilitas sesuai standar RMI.</p>
  <h4>Poin bahasan</h4><p><strong><code>ANSI MH16.1-2023</code></strong> (dikembangkan <em>Rack Manufacturers Institute / MHI</em>) adalah standar acuan utama untuk perancangan, pengujian, dan pemakaian <strong>rak baja palet serta rak <code>AS/RS</code></strong>. Edisi <code>2023</code> menyelaraskan ketentuan beban gempa terhadap <strong><code>ASCE/SEI 7-22</code></strong> menggunakan metode desain <strong><code>ASD</code></strong> atau <strong><code>LRFD</code></strong>. Catatan penting: rak <em>cantilever</em> diatur terpisah oleh <strong><code>ANSI MH16.3</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kewajiban pemilik rak (<code>ANSI MH16.1-2023</code>): <strong>jangkar lantai terpasang, plakat beban resmi, kontrol tegak lurus (<em>plumb</em>), &amp; penanganan kerusakan kolom</strong> (ANSI MH16.1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan perhitungan struktur rak telah disahkan oleh insinyur struktur bersertifikat dengan mencantumkan edisi kode (<code>MH16.1-2023</code>). 2. Periksa bahwa setiap perubahan tinggi <em>beam</em> atau konfigurasi palet disetujui ulang sebelum beban dinaikkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gudang logistik menambah <code>1</code> tingkat palet di atas rak <code>AS/RS</code> lama tanpa kajian ulang insinyur; evaluasi tahunan langsung menemukan <strong>rasio tekuk kolom melampaui batas aman <code>1,0</code></strong> sehingga pemakaian tingkat tambahan dihentikan sementara! Latihan: apakah <code>ANSI MH16.1-2023</code> berlaku untuk rak <em>cantilever</em> penyimpan pipa panjang? Jawaban: <strong>tidak</strong>, gunakan <strong><code>ANSI MH16.3</code></strong>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada aturan pemanfaatan dan inspeksi pemilik; perhitungan elemen hingga struktur ada di Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Dasar wajib sebelum membahas plakat beban dan toleransi presisi AS/RS pada Bab 7B–7C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah posisi tinggi balok rak tanpa memperbarui gambar dan kapasitas beban resmi.</p>
  </details>
  <details>
  <summary><h3>B. Plakat Beban (<em>Load Plaques</em>), Angkur Lantai, dan Proteksi Kolom</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah plakat beban (<em>load plaques</em>), angkur lantai, dan proteksi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh batas beban tertulis jelas dan struktur bawah terlindungi dari benturan.</p>
  <h4>Poin bahasan</h4><p>Sesuai <strong><code>ANSI MH16.1-2023 Bagian 4.5</code></strong>, pemilik wajib memasang <strong>plakat beban permanen</strong> (ukuran minimal <strong><code>50 in²</code> / <code>~320 cm²</code></strong>) di lokasi mudah terlihat yang memuat <strong>beban maksimum per tingkat (<em>beam level</em>) dan per <em>bay</strong></em>. Seluruh kaki kolom wajib dibaut <strong>angkur beton (<em>anchor bolts</em>)</strong> sesuai desain, dan area sudut luar diberi <strong>pelindung kolom (<em>column protectors</em>)</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Persyaratan keselamatan dasar: <strong>tidak ada plakat beban = larangan menumpuk muatan tanpa verifikasi!</strong> (ANSI MH16.1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cocokkan angka bobot palet terberat di <code>WMS</code> terhadap batas beban yang tertulis pada plakat rak fisik. 2. Periksa secara visual apakah ada baut angkur yang longgar, patah, atau hilang sesudah benturan ringan <em>forklift</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan <strong><code>load check station</code></strong> otomatis di pintu masuk <code>AS/RS</code> (memakai timbangan dan <em>profile scanner</em>) langsung menolak <code>1</code> palet miring seberat <strong><code>1.420 kg</code></strong> ketika batas rak adalah <strong><code>1.200 kg</code></strong> — mencegah kerusakan <em>beam</em> dan macetnya derek! Latihan: mengapa baut angkur lantai rak <code>AS/RS</code> yang longgar berbahaya saat gempa? Jawaban: memperbesar momen guling (<em>overturning</em>) dan berisiko memicu keruntuhan beruntun (<em>progressive collapse</em>).</p>
  <h4>Batas Cakupan</h4><p>Khusus membahas kelengkapan fisik dan beban rak; prosedur las perbaikan baja diatur terpisah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kaidah desain 7A dengan toleransi pemasangan presisi 7C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pelindung kolom untuk menyembunyikan kaki kolom yang sudah penyok parah.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi Ketegaklurusan (<em>Plumb/Level</em>) dan Pemuaian Rak Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah toleransi ketegaklurusan (<em>plumb/level</em>) dan pemuaian rak tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga presisi geometris lorong <code>AS/RS</code> agar <em>stacker crane</em> tidak macet di ketinggian.</p>
  <h4>Poin bahasan</h4><p>Pada rak <strong><code>AS/RS</code> setinggi <code>20–30 meter</code></strong>, kemiringan kecil di dasar langsung menjadi pergeseran besar di puncak! Standar menjaga batas <strong>ketegaklurusan (<em>out-of-plumb</em>)</strong> sangat ketat (umumnya <strong><code>≤ H/500</code></strong> hingga <strong><code>H/1.000</code></strong> pada <code>AS/RS</code> presisi sesuai spesifikasi pabrikan derek!). Penurunan lantai diferensial dan beban angin pada bangunan <em>rack-clad</em> wajib diukur berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh hitungan presisi: pada rak tinggi <strong><code>H = 25 m</code></strong> (<code>25.000 mm</code>), batas <code>H/1.000</code> berarti kemiringan puncak maksimal hanya <strong><code>25 mm</code>!</strong> (ANSI MH16.1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan <em>total station</em> atau laser <em>plumb</em> terkalibrasi untuk memverifikasi kelurusan seluruh kolom rak saat <em>commissioning</em> (<code>SAT</code>). 2. Ulangi survei geometris rak setiap kali terjadi gempa terasa atau insiden tabrakan besar di area pemuatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat <em>SAT</em> gedung <code>AS/RS</code> <strong><code>24 m</code></strong>, tim menemukan <code>2</code> kolom ujung miring <strong><code>38 mm</code></strong> akibat <em>shim</em> dasar kurang rata. Penyetelan ulang ke <strong><code>&lt; 12 mm</code></strong> menghapus bunyi gesekan roda atas <em>stacker crane</em> sebelum serah terima! Latihan: mengapa batas <em>plumb</em> rak <code>AS/RS</code> jauh lebih ketat dibanding rak <em>forklift</em> manual? Jawaban: ekstraktor otomatis tidak memiliki toleransi koreksi mata manusia seperti operator <em>forklift</em>.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada toleransi operasional pengguna; metode survei geodesi detail di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas struktur rak ke perawatan dan inspeksi kerusakan 7D.</p>
  <h4>Kesalahan umum</h4><p>Memasang rel atas AS/RS sebelum memastikan kolom rak sudah tegak lurus sesuai spesifikasi.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi Kerusakan Rak dan Protokol Isolasi (<em>Red/Amber/Green</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah inspeksi kerusakan rak dan protokol isolasi (<em>red/amber/green</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan keparahan penyok kolom dan menetapkan batas henti layanan aman.</p>
  <h4>Poin bahasan</h4><p><code>ANSI MH16.1-2023</code> mewajibkan pemilik segera <strong>mengisolasi bagian rak yang rusak</strong> dan <strong>baru boleh mengoperasikannya kembali setelah insinyur struktur bersertifikat menyatakan kapasitasnya pulih</strong>. Gunakan kode praktis <strong><code>Hijau</code></strong> (aman, pantau tahunan), <strong><code>Kuning/Amber</code></strong> (kerusakan sedang, perbaiki <code>&lt; 4 minggu</code>), dan <strong><code>Merah</code></strong> (berbahaya — <strong>segera kosongkan palet dan blokir <code>WMS</code>!</strong>).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keselamatan mutlak: <strong>kolom penyok tajam / <em>brace</em> bengkok / miring terlihat mata = status <code>MERAH</code> (kosongkan segera!)</strong> (ANSI MH16.1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan inspeksi visual mandiri tiap bulan dan audit penuh tahunan oleh inspektur rak kompeten. 2. Blokir koordinat <em>bin</em> di dalam <strong><code>WMS</code></strong> bersamaan dengan pemasangan pita pembatas fisik agar <code>AS/RS</code> atau <em>forklift</em> tidak otomatis mengirim palet baru ke sel rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan <code>1</code> diagonal <em>bracing</em> patah di sisi lorong 3 akibat senggolan palet membuat pengawas langsung mengunci <strong><code>12</code> lokasi <em>bin</em> di <code>WMS</code></strong> hingga kontraktor mengganti batang baja baru dan disahkan insinyur! Latihan: siapa yang berwenang menurunkan status rak dari <code>Merah</code> kembali ke operasional normal? Jawaban: <strong><code>insinyur struktur terdaftar (*registered design professional*)</code></strong> atau pabrikan resmi.</p>
  <h4>Batas Cakupan</h4><p>Membahas protokol inspeksi pemilik gudang; rekayasa pengelasan perbaikan struktural berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan proteksi kebakaran gudang tinggi di Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Meluruskan kolom baja penyok menggunakan palu godam lalu langsung memakainya kembali.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Kebakaran pada <code>AS/RS</code> Tinggi (<em>In-Rack Sprinkler</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah proteksi kebakaran pada <code>as/rs</code> tinggi (<em>in-rack sprinkler</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami risiko api vertikal cepat dan prasyarat akses pemeliharaan aman di dalam lorong.</p>
  <h4>Poin bahasan</h4><p>Struktur rak tinggi bertumpuk palet membentuk <strong>efek cerobong vertikal (<em>chimney effect</em>)</strong> sehingga api dapat merambat ke puncak dalam hitungan menit! Sistem proteksi kebakaran wajib dirancang sesuai kode <strong><code>NFPA 13 / FM Global</code></strong> (kombinasi <em>ESFR ceiling sprinkler</em> dan/atau <strong><code>in-rack sprinkler</code></strong>). Pintu masuk lorong <code>AS/RS</code> wajib memakai <strong><code>interlock</code> otomatis</strong> yang mematikan derek saat teknisi masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan masuk lorong <code>AS/RS</code>: <strong>wajib <code>LOTO</code> penuh + kunci pintu <em>interlock</em> + <em>harness</em> jatuh bila memanjat!</strong> (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jaga jarak bebas minimal (<em>flue space</em> vertikal <code>≥ 150 mm</code>) di antara punggung palet agar air <em>sprinkler</em> dapat menembus ke tumpukan bawah. 2. Pastikan seluruh teknisi perawatan <code>AS/RS</code> memegang sertifikasi <em>working at height</em> dan prosedur penyelamatan darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik makanan menghindari kenaikan premi asuransi besar sesudah memasang <strong><code>in-rack sprinkler</code> dan tirai asap</strong> di dalam blok <code>AS/RS</code> <code>22 m</code> serta mengunci protokol <code>LOTO</code> lorong! Latihan: mengapa <code>flue space</code> (celah vertikal antar-rak) tidak boleh ditutup kardus? Jawaban: mencegah penyumbatan aliran air <em>sprinkler</em> dan memungkinkan asap terdeteksi cepat oleh sensor langit-langit.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggarisbawahi prasyarat operasional K3 &amp; proteksi kebakaran; perhitungan hidrolik pipa NFPA di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum masuk ke perhitungan kapasitas dan waktu siklus AS/RS pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mematikan alarm pintu lorong AS/RS agar teknisi bisa masuk sebentar saat derek masih aktif.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Perhitungan <em>Throughput</em> dan Waktu Siklus AS/RS</h2></summary>
<p><strong>Catatan:</strong> Menghitung kapasitas simpan-ambil derek AS/RS dengan rumus FEM/Bozer-White secara akurat.</p>
  <details>
  <summary><h3>A. Memahami <code>Single-Command</code> (<code>SC</code>) vs <code>Dual-Command</code> (<code>DC</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah memahami <code>single-command</code> (<code>sc</code>) vs <code>dual-command</code> (<code>dc</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua pola kerja derek untuk memaksimalkan efisiensi perjalanan kosong.</p>
  <h4>Poin bahasan</h4><p>Pada <strong><code>Single-Command</code> (<code>SC</code>)</strong>, <code>stacker crane</code> melakukan <strong>satu tugas per perjalanan</strong> (hanya <em>simpan</em> lalu pulang kosong, atau keluar kosong lalu <em>ambil</em>). Pada <strong><code>Dual-Command</code> (<code>DC</code>)</strong>, <code>crane</code> membawa <strong>satu palet masuk untuk disimpan</strong>, lalu langsung <strong>mengambil palet keluar</strong> dalam perjalanan pulang — memangkas waktu kosong hampir separuh dan menaikkan <strong><code>throughput</code> sebesar <code>30–40%</code></strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan efisiensi: <strong><code>DC</code> = 2 transaksi (1 simpan + 1 ambil) dalam 1 siklus</strong>; selalu prioritaskan jadwal <strong><code>DC</code></strong> saat jam sibuk! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Atur logika <strong><code>WCS</code></strong> agar mencocokkan palet masuk dengan pesanan keluar di lorong yang sama (<em>interleaving</em>). 2. Gunakan waktu siklus <strong><code>SC</code></strong> untuk menghitung skenario terburuk (saat pagi hari hanya ada arus masuk penuh atau sore hari hanya ada pengiriman penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lorong <code>AS/RS</code> yang hanya sanggup melayani <strong><code>26</code> palet/jam</strong> dalam mode <code>SC</code> langsung melonjak menjadi <strong><code>36</code> palet/jam</strong> (<code>18</code> siklus ganda) ketika <code>WCS</code> mengaktifkan penjadwalan <strong><code>DC</code> <em>interleaving</strong></em>! Latihan: kapan <code>DC</code> tidak dapat dilakukan? Jawaban: saat tidak ada perintah keluar sama sekali ketika barang masuk sedang menumpuk (atau sebaliknya).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsep siklus operasi derek; pengkodean penjadwalan WCS ada di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung untuk rumus waktu perjalanan Bozer-White di Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim kapasitas maksimum Dual-Command untuk kondisi gudang satu arah penuh.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Waktu Perjalanan <em>Tchebychev</em> (Pergerakan Simultan X–Y)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah estimasi waktu perjalanan <em>tchebychev</em> (pergerakan simultan x–y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu tempuh derek yang bergerak horizontal dan vertikal secara bersamaan.</p>
  <h4>Poin bahasan</h4><p><code>Stacker crane</code> modern menggerakkan motor horizontal (<code>v_x</code>) dan angkat vertikal (<code>v_y</code>) <strong>secara bersamaan</strong>. Karena itu, waktu tempuh ke posisi <code>(x, y)</code> <strong>bukan penjumlahan</strong> <code>t_x + t_y</code>, melainkan <strong>nilai terbesarnya (<code>Tchebychev</code>)</strong>: <strong><code>t_travel = max(x / v_x, y / v_y)</code></strong> (ditambah faktor percepatan/perlambatan <code>a_x, a_y</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus <em>Tchebychev</em> sederhana: <strong><code>t_XY = max(x / v_x, y / v_y)</code></strong> (konstanta dasar <code>Tompkins et al., 2010</code>, sebelum koreksi <em>ramp</em> akselerasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat panjang rak (<code>L</code>), tinggi rak (<code>H</code>), kecepatan horizontal (<code>v_x</code>), dan kecepatan vertikal (<code>v_y</code>). 2. Gunakan titik <strong><code>P(0,5L; 0,5H)</code></strong> sebagai titik pendekatan cepat rata-rata bila menggunakan <em>random storage</em> — atau metode titik baku <strong><code>FEM 9.851</code></strong> (<code>P₁ = (1/5L, 2/3H)</code> dan <code>P₂ = (2/3L, 1/5H)</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rak <code>L = 60 m</code> (<code>v_x = 2,5 m/s</code>) dan <code>H = 18 m</code> (<code>v_y = 0,8 m/s</code>): menuju titik tengah <code>(30 m, 9 m)</code> membutuhkan <code>t_x = 12 s</code> dan <code>t_y = 11,25 s</code>, sehingga waktu tempuh simultan <strong><code>t_XY = max(12; 11,25) = 12 detik</code></strong> (bukan <code>23,25 s</code>!). Latihan: bagaimana pengaruh <strong><code>shape factor (b)</code></strong> bila <code>t_H = H/v_y</code> jauh lebih besar daripada <code>t_L = L/v_x</code>? Jawaban: rak <strong>terlalu tinggi</strong> (<em>vertical bottleneck</em>), membuang kapasitas motor horizontal.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan pendekatan analitis konstan kecepatan; profil percepatan motor lengkap merujuk data vendor.</p>
  <h4>Keterkaitan</h4><p>Masukan langsung untuk hitung kapasitas <code>throughput</code> per jam lorong di Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan waktu tempuh horizontal dan vertikal secara terpisah untuk stacker crane.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung <em>Throughput</em> per Lorong dan Jumlah Lorong AS/RS</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah menghitung <em>throughput</em> per lorong dan jumlah lorong as/rs.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan berapa banyak lorong dan derek yang diperlukan untuk target pesanan.</p>
  <h4>Poin bahasan</h4><p>Waktu siklus <strong><code>Single-Command</code></strong> pendekatan: <strong><code>T_SC = 2 × t_avg + 2 × T_pd</code></strong> (dengan <code>T_pd</code> = waktu <em>pickup/deposit</em> garpu, mis. <code>8–12 detik</code>). Kapasitas per lorong (dengan faktor utilisasi aman <strong><code>u = 0,85–0,90</code></strong>): <strong><code>C_aisle = (3.600 × u) / T_SC</code></strong> (palet/jam). Total jumlah lorong minimal adalah <strong><code>⌈ Target_Throughput / C_aisle ⌉</code></strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Batas <em>shape factor</em> optimal <strong><code>square-in-time</code></strong>: <strong><code>T_L = L/v_x ≈ T_H = H/v_y</code></strong> (<strong><code>b ≈ 1,0</code></strong> meminimalkan rata-rata waktu siklus!) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah lorong dari <strong>kebutuhan kapasitas simpan palet (<code>N_pallet</code>)</strong> DAN dari <strong>kebutuhan <em>throughput</em> (<code>N_flow</code>)</strong>, lalu pilih <strong>nilai terbesarnya</strong>! 2. Pastikan terdapat cadangan <code>10–15%</code> (<code>u ≤ 0,85–0,90</code>) untuk pemulihan antrean pasca-gangguan singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <code>t_avg = 12 s</code> dan <code>T_pd = 10 s</code>, maka <strong><code>T_SC = 44 s</code></strong> → kapasitas aman <strong><code>C_aisle = (3.600 × 0,85) / 44 = 69,5 palet/jam</code></strong> (mode <code>SC</code>). Untuk target <strong><code>200 palet/jam</code></strong>, dibutuhkan <strong><code>⌈ 200 / 69,5 ⌉ = 3</code> lorong aktif!</strong> Latihan: mengapa desainer wajib mengecek kebutuhan kapasitas <em>simpan</em> dan <em>aliran</em> secara terpisah? Jawaban: agar tidak membangun gedung terlalu kecil untuk stok atau terlalu lambat untuk jam sibuk.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kapasitas dasar lorong tunggal; skenario <em>transfer car</em> antar-lorong dibahas singkat di Bab 6A.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi strategi penempatan barang (<em>slotting</em>) Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Merancang AS/RS hanya berdasarkan total posisi palet tanpa menghitung jam sibuk keluar-masuk.</p>
  </details>
  <details>
  <summary><h3>D. Strategi <em>Class-Based Storage</em> (<code>ABC Slotting</code>) dalam AS/RS</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah strategi <em>class-based storage</em> (<code>abc slotting</code>) dalam as/rs.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat waktu ambil secara drastis tanpa menambah satu pun derek baru.</p>
  <h4>Poin bahasan</h4><p>Alih-alih menaruh semua barang secara acak (<code>random storage</code>), bagi rak menjadi <strong>3 zona waktu tempuh</strong>: <strong><code>Kelas A</code> (<code>20%</code> SKU tercepat = <code>70–80%</code> gerakan)</strong> diletakkan <strong>paling dekat stasiun I/O (<code>P/D</code>)</strong>; <strong><code>Kelas B</code></strong> di tengah; dan <strong><code>Kelas C</code></strong> di ujung belakang/atas! Hanya dengan mengubah aturan <code>slotting</code> di <strong><code>WMS</code></strong>, waktu siklus <code>AS/RS</code> dapat membaik <strong><code>20–30%</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip Pareto gudang: <strong><code>80%</code> aktivitas keluar-masuk umumnya berasal dari <code>~20%</code> SKU teratas!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekspor riwayat pengiriman <code>6–12 bulan</code> terakhir untuk mengurutkan SKU berdasarkan frekuensi <em>picks/week</em> (<code>COI</code> / <em>Cube-per-Order Index</em>). 2. Lakukan evaluasi ulang <em>slotting</em> setiap kuartal agar produk musiman tidak tertahan di bagian belakang rak.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggeser <code>15</code> SKU minuman terlaris dari zona belakang rak ke <strong><code>4</code> kolom pertama dekat stasiun <code>I/O</code></strong> memangkas rata-rata waktu siklus <em>stacker crane</em> dari <strong><code>48 detik</code> menjadi <code>34 detik</code></strong> (<code>+29%</code> <em>throughput</em> gratis)! Latihan: kelemahan <em>dedicated slot</em> murni bagi setiap SKU? Jawaban: menyisakan banyak ruang kosong (<em>honeycombing</em>) saat stok SKU tersebut sedang turun.</p>
  <h4>Batas Cakupan</h4><p>Membahas logika penempatan berbasis perangkat lunak; optimasi matematis pemrograman linear di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain fisik AS/RS ke aturan <code>WMS</code> Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan barang <em>fast-moving</em> di puncak ujung belakang rak karena stoknya sering datang bersamaan.</p>
  </details>
  <details>
  <summary><h3>E. Analisis <em>Availability</em> dan Manajemen Antrean Stasiun <em>I/O</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah analisis <em>availability</em> dan manajemen antrean stasiun <em>i/o</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kemacetan di depan gerbang keluar-masuk AS/RS.</p>
  <h4>Poin bahasan</h4><p>Derek <code>AS/RS</code> berkecepatan tinggi akan terbuang percuma jika stasiun konveyor <em>infeed/outfeed</em> <strong><code>P/D</code> (<em>Pickup &amp; Deposit</em>)</strong> penuh tersumbat! Siapkan minimal <strong><code>2–4</code> posisi palet akumulasi</strong> di setiap ujung lorong agar derek selalu punya tempat meletakkan palet keluar walau <code>AGV</code> atau <em>forklift</em> pengangkut terlambat <code>1–2 menit</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan ketersediaan: ketersediaan target <strong><code>AS/RS</code> = <code>97–99%</code></strong>; siapkan <strong><code>bypass/buffer</code></strong> agar gangguan singkat <em>downstream</em> tidak menghentikan derek! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan jalur konveyor masuk (<em>infeed</em>) dan keluar (<em>outfeed</em>) di depan stasiun <code>I/O</code> pada gudang dengan <strong><code>throughput &gt; 40 palet/jam</code></strong>. 2. Pantau log <em>alarm</em> stasiun <code>I/O</code> setiap minggu guna memisahkan waktu <em>starved</em> (menunggu palet masuk) dari waktu <em>blocked</em> (terhenti karena ujung keluar penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik susu melaporkan efisiensi <code>AS/RS</code> hanya <strong><code>72%</code></strong> padahal dereknya jarang rusak — audit mengungkap <strong><code>22%</code> waktu derek terbuang berstatus <code>blocked</code></strong> karena hanya ada <code>1</code> slot antrean <em>outfeed</em>! Menambah <code>3</code> posisi konveyor rol langsung mengangkat utilisasi ke <strong><code>93%</code></strong>. Latihan: apa perbedaan status <strong><code>starved</code></strong> dan <strong><code>blocked</code></strong>? Jawaban: <em>starved</em> = menunggu pekerjaan datang; <em>blocked</em> = tugas selesai tapi tempat serah-terima penuh.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada antarmuka stasiun I/O; desain detail motor konveyor rol merujuk Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian perhitungan AS/RS sebelum masuk ke topik <em>goods-to-person</em> Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mendesain stasiun I/O hanya 1 slot tanpa ruang penyangga terhadap keterlambatan forklift.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Stasiun <em>Goods-to-Person</em> (<code>GTP</code>), Ergonomi, dan <em>Picking</em></h2></summary>
<p><strong>Catatan:</strong> Merancang stasiun kerja operator agar cepat, akurat, dan bebas kelelahan otot.</p>
  <details>
  <summary><h3>A. Membandingkan <em>Picker-to-Goods</em> vs <em>Goods-to-Person</em> (<code>GTP</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah membandingkan <em>picker-to-goods</em> vs <em>goods-to-person</em> (<code>gtp</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan produktivitas pengambilan meningkat 3–5 kali lipat pada stasiun GTP.</p>
  <h4>Poin bahasan</h4><p>Pada gudang manual (<em>picker-to-goods</em>), sekitar <strong><code>50–65%</code></strong> waktu operator habis hanya untuk <strong>berjalan kaki</strong> mencari barang! Dalam konsep <strong><code>Goods-to-Person</code> (<code>GTP</code>)</strong>, <code>AS/RS</code>, <code>Shuttle</code>, atau <code>AMR</code> mengantar <code>tote</code>/rak langsung ke stasiun tetap sehingga operator fokus <strong>100% mengambil, memindai, dan menaruh barang</strong> — mendongkrak kecepatan dari <code>~60–80</code> ke <strong><code>250–500+ baris pesanan/jam</code></strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan produktivitas: <strong>Manual = <code>~60–100 lines/hr</code></strong> | <strong><code>GTP</code> terpadu = <code>250–500+ lines/hr</code></strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi berapa persen waktu <em>picker</em> saat ini yang terbuang untuk perjalanan lorong (<em>travel time study</em>). 2. Pilih <code>GTP</code> bila jumlah <em>order lines/hari</em> tinggi dan akurasi pesanan sangat kritis (mis. farmasi, elektronik, e-commerce).</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah beralih ke stasiun <strong><code>GTP</code></strong> berbasis <code>Multi-Shuttle</code>, <strong>tim <code>6</code> orang</strong> sanggup memproses volume pesanan yang sebelumnya membutuhkan <strong><code>18</code> orang</strong> berjalan kaki di gudang tiga lantai! Latihan: apa risiko terbesar bila hanya ada <code>1</code> stasiun <code>GTP</code> untuk seluruh fasilitas? Jawaban: jika stasiun atau <em>lift</em> tersebut mengalami gangguan, seluruh pengiriman berhenti (<em>single point of failure</em>).</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip efisiensi GTP; metode perakitan manufaktur akhir berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dasar desain antarmuka manusia-mesin sebelum membahas <em>pick-to-light</em> pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Membangun sistem GTP canggih tetapi tetap memaksa operator berjalan mengambil kardus kosong jauh.</p>
  </details>
  <details>
  <summary><h3>B. Teknologi Pemandu <em>Picking</em>: <em>Pick-to-Light</em>, <em>Put-to-Light</em>, dan <em>Voice</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah teknologi pemandu <em>picking</em>: <em>pick-to-light</em>, <em>put-to-light</em>, dan <em>voice</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih alat bantu bebas kertas guna menekan salah ambil (<em>mis-pick</em>) di bawah 0,1%.</p>
  <h4>Poin bahasan</h4><p>Tiga teknologi pemandu populer: <strong>(1) <em>Pick-to-Light (<code>PTL</code>)</em> / <em>Put-to-Light</strong></em> (lampu LED berkedip di <em>bin</em> menunjukkan lokasi dan jumlah angka yang harus diambil → amat cepat dan akurat!); <strong>(2) <em>Voice Picking</strong></em> (operator memakai <em>headset</em> — mata dan kedua tangan bebas penuh!); dan <strong>(3) <em>RF Scanner / Wearable Ring Scanner</strong></em> (fleksibel dengan konfirmasi <em>barcode</em>!).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar akurasi industri: <strong>kertas = <code>~98–99%</code></strong> | <strong><code>RF/Voice</code> = <code>99,7%</code></strong> | <strong><code>PTL + Scan Konfirmasi</code> = <code>≥ 99,95%</code>!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan <strong>pemindaian konfirmasi ganda (<em>scan source + scan destination</em>)</strong> untuk produk bernilai tinggi atau obat yang berisiko salah dosis. 2. Gunakan <strong><code>Put-to-Light</code></strong> di belakang stasiun <code>GTP</code> untuk memecah satu <code>tote</code> barang menjadi <strong><code>6–24</code> pesanan pelanggan sekaligus</strong> (<em>batch picking</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Gudang distributor obat memangkas keluhan salah kirim dari <strong><code>14</code> kasus/bulan menjadi <code>0</code></strong> sesudah mengganti lembar cetak kertas dengan <strong><code>Put-to-Light</code> + pemindai <em>barcode</em> cincin</strong>! Latihan: kapan <strong><code>Voice Picking</code></strong> lebih unggul daripada <strong><code>Pick-to-Light</code></strong>? Jawaban: di lorong rak sangat panjang atau ruang <em>cold storage</em> bersarung tangan tebal di mana memasang ratusan lampu terlalu mahal.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemilihan antarmuka operator; pemrograman driver LED/RFID di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain fisik ergonomis stasiun kerja pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan ingatan operator mengambil 12 barang serupa tanpa konfirmasi pindai atau lampu.</p>
  </details>
  <details>
  <summary><h3>C. Ergonomi Stasiun Kerja <em>GTP</em> dan Prinsip <em>Golden Zone</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah ergonomi stasiun kerja <em>gtp</em> dan prinsip <em>golden zone</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kesehatan punggung, bahu, dan pergelangan tangan pada pekerjaan berulang cepat.</p>
  <h4>Poin bahasan</h4><p>Operator stasiun <code>GTP</code> mengambil ribuan barang setiap <em>shift</em>. Tempatkan titik presentasi <code>tote</code> sumber dan <code>tote</code> tujuan pada <strong><code>Golden Zone</code></strong> (<strong>tinggi siku–bahu, <code>~750–1.200 mm</code> dari lantai</strong>, jangkauan <strong><code>≤ 450 mm</code></strong> ke depan) agar operator <strong>tidak perlu membungkuk atau mengangkat melampaui bahu</strong>. Sediakan <em>anti-fatigue mat</em>, pencahayaan merata <code>≥ 500 lux</code>, dan rotasi posisi kerja tiap <code>2 jam</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan ergonomi: batasi beban angkat manual berulang tunggal di stasiun cepat (<strong>ideal <code>&lt; 10–15 kg</code></strong>; gunakan <em>vacuum lifter</em> untuk beban lebih berat!) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur sudut membungkuk dan jarak jangkau operator memakai daftar cek ergonomi cepat (<em>REBA/NIOSH</em> — rujuk Buku 67) saat uji coba prototipe stasiun. 2. Pasang monitor layar sentuh sejajar pandangan mata agar leher tidak menengadah sepanjang hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Meninggikan dudukan <code>tote</code> sebesar <strong><code>18 cm</code></strong> dan memiringkannya <strong><code>15°</code></strong> ke arah operator langsung menurunkan keluhan nyeri punggung bawah sekaligus menaikkan kecepatan <code>picking</code> <strong><code>+11%</code>!</strong> Latihan: mengapa kemiringan <code>15°</code> pada rak <code>tote</code> menguntungkan operator? Jawaban: isi dalam kotak mudah terlihat langsung sehingga tangan tidak perlu meraba buta.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada tata letak ergonomi stasiun GTP; penilaian medis ergonomis mendalam merujuk Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain stasiun kerja ke strategi <em>wave</em> dan <em>batch picking</em> Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk kotak pesanan berat di lantai bawah sehingga operator membungkuk ratusan kali per jam.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Pemrosesan Pesanan: <em>Discrete</em>, <em>Batch</em>, dan <em>Wave Picking</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah strategi pemrosesan pesanan: <em>discrete</em>, <em>batch</em>, dan <em>wave picking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoptimalkan penjadwalan keluar <code>tote</code> agar satu perjalanan robot memenuhi banyak pesanan.</p>
  <h4>Poin bahasan</h4><p>Tiga pola penjadwalan <code>WMS</code>: <strong>(1) <em>Discrete Picking</strong></em> (<code>1</code> pesanan selesai satu per satu — sederhana tapi lambat); <strong>(2) <em>Batch Picking</strong></em> (menggabungkan banyak pesanan yang butuh <strong>SKU sama</strong> agar <code>tote</code> cukup dipanggil <strong>sekali saja</strong>!); dan <strong>(3) <em>Wave Picking</strong></em> (merilis gelombang pesanan berdasarkan jadwal <strong>keberangkatan truk ekspedisi</strong> agar tidak menumpuk di <em>dock</em>!).</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan <em>batching</em>: memangkas jumlah pemanggilan <code>tote</code> dari <code>AS/RS</code> sebesar <strong><code>40–60%</code></strong> untuk produk laris! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan <em>batch picking</em> dipadukan dengan <strong><code>Put-to-Light</code> wall</strong> bila sebagian besar pesanan berukuran kecil (<code>1–3</code> item). 2. Atur <strong><code>cut-off wave</code></strong> mundur <code>60–90 menit</code> sebelum jadwal tutup pintu truk pengiriman agar barang selalu tiba tepat waktu di <em>dock</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Toko daring peralatan rumah tangga menurunkan beban <em>stacker crane</em> hingga <strong><code>45%</code></strong> di puncak promo hanya dengan mengaktifkan <strong>pengelompokan <em>batch</em> <code>12</code> pesanan sekaligus</strong> pada <code>WMS</code>! Latihan: risiko apa yang terjadi bila satu <em>wave</em> dirilis terlalu besar? Jawaban: area pengemasan (<em>packing</em>) dan <em>dock</em> langsung banjir tumpukan kardus secara serentak.</p>
  <h4>Batas Cakupan</h4><p>Membahas logika jadwal pelepasan pesanan; strategi rute truk distribusi luar ada di Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menjembatani antarmuka operasi menuju perangkat lunak <code>WMS</code> pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan discrete picking satu per satu pada sistem shuttle berkapasitas tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Pengecualian (<em>Exception Handling</em>): <em>Short Pick</em> &amp; <em>Damage</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah manajemen pengecualian (<em>exception handling</em>): <em>short pick</em> &amp; <em>damage</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga aliran stasiun GTP tetap lancar saat fisik stok tidak cocok dengan data sistem.</p>
  <h4>Poin bahasan</h4><p>Di dunia nyata, masalah pasti terjadi: jumlah barang di <code>tote</code> kurang (<code>short pick</code>), kemasan sobek (<code>damaged</code>), atau <code>barcode</code> tidak terbaca. Rancang tombol <strong><code>Exception</code></strong> satu sentuh di layar stasiun agar <code>tote</code> bermasalah otomatis dialihkan ke <strong>jalur karantina/inspeksi khusus</strong>, sementara operator langsung melanjutkan pesanan berikutnya tanpa menghentikan seluruh lini!</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip keandalan: <strong>jangan pernah membuat seluruh lini <code>GTP</code> berhenti karena <code>1</code> <em>tote</em> bermasalah!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajibkan foto cepat dan alasan kode pengecualian (<code>Short/Damaged/No Barcode</code>) agar tim kontrol inventori langsung melakukan <em>cycle count</em> penyesuaian. 2. Sediakan meja <em>hospital/rework station</em> terpisah dari stasiun <em>picking</em> berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah memisahkan jalur <em>exception</em> otomatis untuk <code>tote</code> bermasalah, rata-rata waktu berhenti stasiun utama turun <strong><code>80%</code></strong> dan akurasi stok tetap terjaga melalui verifikasi rutin <em>hospital station</em>! Latihan: mengapa operator <em>picking</em> tidak boleh diam-diam mengambil stok dari <code>tote</code> pesanan lain untuk menutup <em>short pick</em>? Jawaban: menciptakan efek domino selisih stok pada pesanan berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada alur exception di dalam sistem GTP; klaim asuransi kerusakan barang keluar ada di Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar penuh ke arsitektur inti <code>WMS</code> pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengharuskan operator mencari supervisor selama 10 menit tiap kali ada 1 barcode buram.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Arsitektur Inti <em>Warehouse Management System</em> (<code>WMS</code>)</h2></summary>
<p><strong>Catatan:</strong> Memahami fungsi inti WMS dalam mengatur seluruh siklus hidup stok dari penerimaan hingga pengiriman.</p>
  <details>
  <summary><h3>A. Alur <em>Inbound</em>: <em>ASN</em>, Penerimaan, <em>QC</em>, dan <em>Directed Putaway</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah alur <em>inbound</em>: <em>asn</em>, penerimaan, <em>qc</em>, dan <em>directed putaway</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan barang masuk sejak truk tiba agar langsung masuk ke lokasi optimal.</p>
  <h4>Poin bahasan</h4><p><code>WMS</code> modern memulai kendali sebelum truk bersandar melalui <strong><code>ASN</code> (<em>Advance Shipping Notice</em>)</strong>. Saat barang tiba, sistem memandu pemindaian kode palet (<strong><code>LPN</code> — <em>License Plate Number</strong></em>), menahan barang di status <strong><code>Quarantine</code></strong> bila butuh inspeksi mutu (<code>QC</code>), lalu menerbitkan perintah <strong><code>Directed Putaway</code></strong> menuju <em>bin</em> paling cocok berdasarkan kelas <code>ABC</code>, suhu, dan bobot!</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah kunci: <strong><code>LPN</code></strong> (nomor identitas unik per palet/kontainer yang melacak seluruh riwayat barang di dalamnya) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajibkan pemasok utama mengirim <code>ASN</code> digital minimal <code>24 jam</code> sebelum truk tiba guna merencanakan beban <em>dock</em>. 2. Terapkan penempelan label <code>LPN</code> <em>barcode</em> tepat saat barang dibongkar agar seluruh pergerakan <code>AGV/AS/RS</code> terlacak <em>real-time</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan fitur <strong><code>ASN</code> + <code>LPN</code></strong>, waktu <em>dock-to-stock</em> di pusat logistik suku cadang menyusut dari <strong><code>14 jam</code> menjadi <code>&lt; 2,5 jam</code></strong> tanpa salah taruh SKU di rak! Latihan: mengapa palet bahan baku farmasi baru wajib diberi status <code>Hold/Quarantine</code> di <code>WMS</code> saat pertama diterima? Jawaban: mencegah <em>AGV</em> atau <em>AS/RS</em> mengeluarkan barang tersebut ke lini produksi sebelum lulus uji lab <em>QC</em>.</p>
  <h4>Batas Cakupan</h4><p>Membahas alur penerimaan WMS; pengujian laboratorium kualitas bahan baku berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi tahap pertama siklus WMS sebelum aturan alokasi dan <em>slotting</em> pada Bab 10B–10C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan operator menerima barang tanpa <em>LPN</em> lalu mengetik ulang nomor lokasi di akhir hari.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Alokasi Stok: <code>FIFO</code>, <code>FEFO</code>, <code>LIFO</code>, dan <em>Lot Traceability</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah aturan alokasi stok: <code>fifo</code>, <code>fefo</code>, <code>lifo</code>, dan <em>lot traceability</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin rotasi persediaan akurat serta kesiapan penarikan produk (<em>recall</em>) dalam hitungan menit.</p>
  <h4>Poin bahasan</h4><p><code>WMS</code> mengendalikan aturan pengambilan stok secara otomatis: <strong><code>FIFO</code></strong> (<em>First-In, First-Out</em> — umum di manufaktur); <strong><code>FEFO</code></strong> (<em>First-Expired, First-Out</em> — <strong>wajib</strong> untuk makanan, minuman, dan farmasi!); serta <strong><code>LIFO</code></strong> (hanya untuk material tertentu yang tak mudah rusak). Seluruh mutasi dicatat per nomor <strong><code>Lot/Batch</code></strong> sehingga penelusuran <em>recall</em> selesai cepat!</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ketertelusuran: sistem harus sanggup melacak lokasi seluruh palet satu <code>Lot/Batch</code> bermasalah dalam <strong><code>&lt; 5 menit</code></strong>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Aktifkan input wajib tanggal kedaluwarsa (<code>Expiry Date</code>) dan nomor <code>Batch</code> pada tahap <em>inbound receiving</em> untuk semua produk <code>FEFO</code>. 2. Kunci akses <em>override</em> aturan <code>FEFO</code> hanya untuk manajer gudang dengan catatan alasan audit.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pemasok bahan kimia mengumumkan <code>1</code> <em>batch</em> terkontaminasi, <strong><code>WMS</code></strong> langsung mengunci seluruh <code>14</code> palet dari <em>batch</em> tersebut di dalam <strong><code>AS/RS</code></strong> dalam <strong><code>10 detik</code></strong> sehingga tak satu pun terkirim ke produksi! Latihan: mengapa <code>FEFO</code> berbeda dari <code>FIFO</code> pada industri makanan? Jawaban: barang yang datang <em>belakangan</em> bisa memiliki tanggal kedaluwarsa <em>lebih cepat</em> dari <em>batch</em> sebelumnya.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada logika rotasi stok WMS; regulasi farmasi GMP penuh berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan optimasi tata letak <em>slotting</em> Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan operator mengambil palet terdepan semata demi cepat meski tanggal kedaluwarsanya lebih panjang.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi <em>Slotting</em> Dinamis dan <em>ABC/COI Classification</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah optimasi <em>slotting</em> dinamis dan <em>abc/coi classification</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan setiap SKU di lokasi paling menguntungkan berdasarkan kecepatan gerak dan ukuran.</p>
  <h4>Poin bahasan</h4><p>Penempatan sembarangan membuat mesin dan manusia bekerja dua kali lebih keras. <strong><code>WMS</code></strong> menerapkan <strong><code>slotting</code> dinamis</strong>: menggabungkan frekuensi ambil (<strong><code>ABC</code></strong>) dan ukuran kubik barang (<strong><code>COI</code> = <em>Cube-per-Order Index</strong></em> = volume SKU ÷ jumlah pesanan harian). SKU dengan <strong><code>COI</code> terkecil</strong> (kecil namun sangat sering dipesan!) diletakkan tepat di depan pintu keluar <em>picking</em>!</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus <em>slotting</em>: <strong><code>COI = Volume Rata-Rata Tersimpan SKU / Frekuensi Pengambilan per Hari</code></strong> (urutkan dari <strong>terkecil ke terbesar</strong>!) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi daftar <code>COI</code> seluruh SKU minimal sekali tiap kuartal atau menjelang musim puncak penjualan. 2. Gunakan waktu luang (<em>low-peak shift</em>) untuk memindahkan stok salah posisi (<em>opportunistic re-slotting</em>) tanpa mengganggu pesanan pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gudang kosmetik, <code>1</code> SKU serum berukuran kecil namun dipesan <strong><code>900</code> kali/hari</strong> memiliki <code>COI</code> terkecil. Memindahkannya dari lorong belakang ke <strong>laci <em>front-zone</strong></em> langsung memangkas jarak tempuh harian tim hingga <strong><code>18%</code></strong>! Latihan: mengapa SKU besar berat yang jarang dipesan memiliki nilai <code>COI</code> tinggi? Jawaban: memakan banyak ruang kubik mahal sementara sumbangan gerakannya kecil.</p>
  <h4>Batas Cakupan</h4><p>Membahas metode penempatan praktis WMS; formulasi <em>bin-packing</em> 3D lanjut di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan alokasi 10B ke manajemen <em>cycle counting</em> Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan barang cepat laku berjauhan di rak atas hanya karena baru saja datang dari truk.</p>
  </details>
  <details>
  <summary><h3>D. <em>Cycle Counting</em> Berkelanjutan vs <em>Stock Opname</em> Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah <em>cycle counting</em> berkelanjutan vs <em>stock opname</em> tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga akurasi stok di atas 99,5% sepanjang tahun tanpa menghentikan operasi gudang.</p>
  <h4>Poin bahasan</h4><p>Berhenti produksi selama <code>3 hari</code> tiap akhir tahun hanya untuk <em>stock opname</em> sangat mahal dan jarang akurat. <strong><code>WMS</code></strong> menerapkan <strong><code>Cycle Counting</code></strong>: menghitung sebagian kecil lokasi secara bergilir tiap hari — <strong>SKU <code>Kelas A</code> dihitung tiap bulan</strong>, <strong><code>Kelas B</code> tiap kuartal</strong>, dan <strong><code>Kelas C</code> tiap <code>6 bulan</code></strong>, ditambah <strong><code>zero-balance check</code></strong> tiap kali satu <em>bin</em> kosong!</p>
  <h4>Definisi &amp; notasi</h4><p>Target akurasi inventori: <strong><code>IRA</code> (<em>Inventory Record Accuracy</em>) <code>≥ 99,5%</code></strong> (wajib agar otomasi <code>AS/RS</code> &amp; <code>GTP</code> berjalan mulus!) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan <strong>penghitungan buta (<em>blind count</em>)</strong> pada layar pemindai agar petugas benar menghitung fisik tanpa terpengaruh angka sistem. 2. Cari akar penyebab setiap selisih berulang (<code>&gt; 1%</code>) daripada sekadar menekan tombol <em>adjust inventory</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sejak menerapkan <strong><code>cycle counting</code> harian selama <code>30 menit</code></strong> dengan sistem <em>blind count</em>, sebuah pabrik elektronik berhasil menghapus <strong><code>stock opname</code> tahunan <code>3 hari</code></strong> sambil mempertahankan <code>IRA = 99,8%</code>! Latihan: mengapa <strong><code>zero-balance check</code></strong> sangat murah namun efektif? Jawaban: saat <em>bin</em> kosong, operator hanya butuh <code>1 detik</code> untuk memastikan stok benar nol tanpa menghitung puluhan kotak.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada disiplin akurasi stok WMS; prosedur audit akuntansi keuangan dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsitektur <em>outbound</em> dan <em>shipping</em> di Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan angka stok sistem di layar scanner saat petugas melakukan penghitungan fisik.</p>
  </details>
  <details>
  <summary><h3>E. Alur <em>Outbound</em>: <em>Cross-Docking</em>, <em>Packing</em>, dan <em>Dock Scheduling</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah alur <em>outbound</em>: <em>cross-docking</em>, <em>packing</em>, dan <em>dock scheduling</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat arus barang keluar dan memangkas penumpukan truk di halaman gudang.</p>
  <h4>Poin bahasan</h4><p>Untuk barang masuk yang langsung sudah dipesan pelanggan hari itu, <strong><code>WMS</code></strong> menjalankan <strong><code>Cross-Docking</code></strong> — mengarahkan <code>AGV</code> langsung dari <em>dock inbound</em> ke <em>dock outbound</em> <strong>tanpa singgah ke rak <code>AS/RS</code>!</strong> Di ujung pengiriman, <strong><code>Dock Scheduling</code></strong> membagi slot jam sandar truk sehingga tidak terjadi antrean panjang dan biaya <em>demurrage</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Target waktu <em>loading</em>: dengan <em>wave staging</em> dan <code>dock scheduling</code> rapi, waktu muat satu truk kontainer dapat ditekan menjadi <strong><code>&lt; 30–45 menit</code></strong>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cetak daftar muat dan label <strong><code>SSCC</code> (<em>Serial Shipping Container Code</em>)</strong> secara otomatis saat seluruh palet satu truk selesai terverifikasi di area <em>staging</em>. 2. Pindai ulang tiap palet saat dinaikkan ke truk (<em>load verification</em>) untuk mencegah salah kirim antar-pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan <strong><code>cross-docking</code></strong> pada <code>25%</code> produk minuman segar memangkas biaya penanganan ganda sebesar <strong><code>Rp120 juta/bulan</code></strong> sekaligus memperpanjang sisa umur simpan produk di tangan pengecer! Latihan: prasyarat utama agar <em>cross-docking</em> berhasil tanpa kekacauan? Jawaban: kedatangan truk masuk dan keluar terkoordinasi tepat waktu dengan data <strong><code>ASN</code></strong> akurat.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada proses keluar internal gudang; optimasi rute transportasi darat ada di Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menutup inti WMS Bab 10 sebelum masuk ke integrasi sistem Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua truk pengiriman tiba serentak pukul 08.00 tanpa penjadwalan slot dock.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Integrasi Sistem: <code>ERP</code>–<code>WMS</code>–<code>WCS</code>–<code>PLC</code> dan Protokol Data</h2></summary>
<p><strong>Catatan:</strong> Merancang jembatan komunikasi andal antar-perangkat lunak dan perangkat keras otomasi.</p>
  <details>
  <summary><h3>A. Arsitektur Antarmuka: <em>REST API</em>, <em>Message Queue</em>, dan <em>EDI</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah arsitektur antarmuka: <em>rest api</em>, <em>message queue</em>, dan <em>edi</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pertukaran pesan yang tepat sesuai kecepatan respons dan ketahanan jaringan.</p>
  <h4>Poin bahasan</h4><p>Pertukaran data antar-lapisan memakai tiga pola utama: <strong><code>EDI</code></strong> (<em>Electronic Data Interchange</em> — untuk dokumen <code>ASN/PO</code> dengan mitra eksternal); <strong><code>REST API / JSON</code></strong> (ideal untuk transaksi terstruktur <strong><code>ERP ↔ WMS</code></strong>); dan <strong><code>Message Queue</code> (<code>MQTT/AMQP/Kafka</code>)</strong> (ideal untuk <strong><code>WMS ↔ WCS ↔ Fleet Manager</code></strong> karena tahan putus sementara dan berlatensi rendah!).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan ketahanan antarmuka: <strong>pesan perintah tidak boleh hilang (<em>at-least-once delivery</em>) dan diproses <em>idempotent</strong></em> (tidak dieksekusi ganda bila terkirim ulang!) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rancang setiap transaksi penting memiliki <strong><code>Unique Message ID</code></strong> dan mekanisme <strong><code>ACK</code> (konfirmasi terima)</strong> serta antrean <em>retry</em> otomatis. 2. Pisahkan jaringan otomasi gudang (<code>OT VLAN</code>) dari jaringan kantor umum (<code>IT LAN</code>) demi stabilitas dan keamanan siber.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gudang otomatis terhindar dari pengiriman ganda <code>20</code> palet saat kabel <em>switch</em> tersenggol hanya karena tim TI menerapkan <strong><code>idempotent Message ID</code></strong> pada antarmuka <code>WMS ↔ WCS</code>! Latihan: mengapa <code>Message Queue</code> lebih cocok untuk perintah gerak <code>AGV</code> dibanding <code>batch CSV</code> tiap 1 jam? Jawaban: <code>AGV</code> membutuhkan pembaruan status dalam hitungan detik agar tidak menganggur atau bertabrakan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsep arsitektur integrasi gudang; pemrograman <em>backend</em> rinci ada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan komunikasi <em>barcode/RFID</em> pada Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Memakai sinkronisasi berkas CSV terjadwal tiap 30 menit untuk mengendalikan lalu lintas robot aktif.</p>
  </details>
  <details>
  <summary><h3>B. Teknologi Identifikasi Otomatis: <em>Barcode 1D/2D</em>, <em>Vision</em>, dan <em>RFID</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah teknologi identifikasi otomatis: <em>barcode 1d/2d</em>, <em>vision</em>, dan <em>rfid</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih media pembacaan otomatis yang akurat sesuai kecepatan konveyor dan nilai barang.</p>
  <h4>Poin bahasan</h4><p>Tiga standar <strong><code>AIDC</code> (<em>Automatic Identification &amp; Data Capture</em>)</strong>: <strong>(1) <em>Barcode 1D/2D</em> (<code>GS1-128 / QR</code>)</strong> — paling murah dan andal untuk <em>gate</em> serta <em>scanner</em> tangan; <strong>(2) <em>Industrial Vision Camera</strong></em> — membaca label rusak, posisi miring, hingga kode dari atas <em>overhead</em> konveyor cepat; dan <strong>(3) <em>UHF RFID</strong></em> — sanggup membaca <strong>puluhan palet/tote sekaligus tanpa garis pandang (<em>non-line-of-sight</em>)</strong> di gerbang <em>dock</em>!</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat keberhasilan baca: target <strong><code>no-read rate &lt; 1%</code></strong> pada pemindai terpasang di pintu masuk <code>AS/RS</code>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan label standar <strong><code>GS1-128</code></strong> yang tahan gesekan dan kelembapan di lingkungan gudang beku atau berdebu. 2. Uji kinerja <strong><code>UHF RFID</code></strong> langsung pada produk <strong>berisi cairan atau kaleng logam</strong> karena air menyerap gelombang radio dan logam memantulkannya!</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan terowongan <strong><code>UHF RFID portal</code></strong> di pintu pengiriman memungkinkan <strong><code>1</code> palet berisi <code>60</code> kardus pakaian</strong> terverifikasi lengkap hanya dalam <strong><code>&lt; 2 detik</code></strong> saat melintas! Latihan: kapan <code>barcode</code> masih jauh lebih baik dibanding <code>RFID</code>? Jawaban: pada produk kaleng murah atau cairan padat di mana biaya per <em>tag</em> terlalu mahal atau interferensi radio tinggi.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemilihan teknologi AIDC gudang; desain antena elektromagnetik RF di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data identifikasi ke strategi keamanan siber OT di Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh barcode ke RFID tanpa uji lapangan pada produk botol air dan foil aluminium.</p>
  </details>
  <details>
  <summary><h3>C. Keamanan Siber Jaringan Otomasi (<code>OT Cybersecurity</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah keamanan siber jaringan otomasi (<code>ot cybersecurity</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi ARM, AS/RS, dan WMS dari gangguan ransomware maupun akses ilegal.</p>
  <h4>Poin bahasan</h4><p>Gudang otomatis yang lumpuh akibat <em>ransomware</em> langsung menghentikan seluruh pengiriman pabrik! Terapkan prinsip dasar keamanan <strong><code>OT</code></strong> (<code>IEC 62443</code>): <strong>(1) Segmentasi jaringan (<code>VLAN/DMZ</code> + <em>firewall</em>)</strong> antara <code>ERP</code> kantor dan <code>WCS/PLC</code>; <strong>(2) Hapus kata sandi <em>default</strong></em>; <strong>(3) Matikan akses <em>remote</em> terbuka</strong> (wajib <code>VPN + MFA</code> dengan persetujuan sementara); dan <strong>(4) <em>Backup offline</em> harian</strong> basis data <code>WMS</code>!</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip ketahanan siber: <strong><code>1</code> jam pemulihan cadangan</strong> jauh lebih murah dibanding <strong><code>5</code> hari pabrik berhenti akibat <em>ransomware</strong></em>! (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dokumentasikan daftar seluruh perangkat keras terhubung (<code>IP address</code>, versi <em>firmware</em>, dan akun aktif) di <code>WCS</code> serta armada <code>AGV</code>. 2. Uji coba pemulihan (<em>restore drill</em>) cadangan basis data <code>WMS</code> minimal setiap <strong><code>6 bulan</code></strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika jaringan email kantor terkena serangan siber, pabrik tetap beroperasi normal <code>100%</code> karena <strong><code>firewall DMZ</code> mengisolasi penuh jaringan <code>WCS/AS/RS</code></strong> dari komputer perkantoran! Latihan: mengapa perangkat <em>flash drive</em> teknisi luar tidak boleh langsung dicolok ke komputer <code>WCS</code>? Jawaban: menjadi jalur utama masuknya <em>malware</em> ke dalam jaringan kontrol tertutup.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan praktik dasar keamanan operasional gudang; pengujian penetrasi mendalam ada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan strategi <em>fallback</em> saat sistem mati di Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan PLC stacker crane langsung ke jaringan Wi-Fi tamu atau internet bebas.</p>
  </details>
  <details>
  <summary><h3>D. Rencana Pemulihan Bencana (<em>Fallback / Offline Continuity</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah rencana pemulihan bencana (<em>fallback / offline continuity</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga aliran pengiriman darurat tetap berjalan saat server WMS atau listrik padam.</p>
  <h4>Poin bahasan</h4><p>Setiap sistem otomatis wajib memiliki <strong>skenario <em>graceful degradation</strong></em>: apa yang terjadi bila <code>WMS</code> mati <code>2 jam</code>, satu derek <code>AS/RS</code> macet, atau listrik utama padam? Siapkan <strong><code>UPS</code></strong> untuk <em>server</em> <code>WCS/Wi-Fi</code>, prosedur <strong>operasi manual terbatas</strong> (<em>paper-based picking</em> dari stok cadangan depan), serta <strong>genset cadangan</strong> bila gudang menyimpan produk beku/kritis!</p>
  <h4>Definisi &amp; notasi</h4><p>Target ketahanan: tetapkan nilai <strong><code>RTO</code> (<em>Recovery Time Objective</em>)</strong> dan <strong><code>RPO</code> (<em>Recovery Point Objective</em>)</strong> secara tertulis dalam <code>SLA</code> vendor! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan daftar cetak ringkas lokasi SKU paling kritis (<em>top 50 fast movers</em>) secara periodik atau di <em>server</em> cadangan lokal (<em>edge buffer</em>). 2. Lakukan simulasi <strong>&#x27;server mati <code>1</code> jam&#x27;</strong> minimal setahun sekali bersama seluruh pengawas <em>shift</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi padam jaringan <code>ERP</code>, gudang berhasil melanjutkan pengiriman <strong><code>85%</code></strong> pesanan prioritas memakai mode <em>standalone</em> <code>WCS</code> dan daftar <code>fallback</code>! Latihan: mengapa <code>UPS</code> wajib mencakup <em>access point</em> <code>Wi-Fi</code> selain <em>server</em>? Jawaban: tanpa <code>Wi-Fi</code> hidup, seluruh armada <code>AGV/AMR</code> langsung kehilangan koneksi dan berhenti mendadak di lorong.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kesinambungan operasi gudang; arsitektur <em>cloud disaster recovery</em> dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi integrasi sistem sebelum masuk ke pelaporan KPI dan analitik Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tidak memiliki prosedur kerja manual darurat satu pun saat WMS mengalami gangguan jaringan.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi Waktu, <em>Logging</em>, dan Audit Jejak Transaksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah sinkronisasi waktu, <em>logging</em>, dan audit jejak transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memudahkan pelacakan sumber masalah saat stok selisih atau robot gagal eksekusi tugas.</p>
  <h4>Poin bahasan</h4><p>Saat dua sistem saling bertukar ribuan pesan per jam, perbedaan jam <em>server</em> sebesar <strong><code>2 menit</code></strong> saja membuat pelacakan urutan <em>bug</em> menjadi mimpi buruk! Sinkronkan seluruh <code>ERP</code>, <code>WMS</code>, <code>WCS</code>, dan <code>Fleet Manager</code> ke <strong>satu <em>NTP server</em> tunggal</strong>, lalu simpan <strong><code>audit trail</code></strong> lengkap (<code>siapa, kapan, ID pesan, status sebelum/sesudah</code>) minimal <code>90–180 hari</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan forensik sistem: <strong><code>NTP sync</code> + <code>unique Transaction ID</code></strong> = waktu investigasi selisih data turun <strong><code>80%</code></strong>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat setiap kegagalan antarmuka (<em>dead-letter queue</em>) ke dalam papan pantau harian agar tidak ada pesanan pelanggan tertahan diam-diam. 2. Pastikan hak hapus <em>log</em> transaksi dinonaktifkan bagi pengguna operasional harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat terjadi komplain <code>1</code> palet hilang di jalur transfer, <code>audit trail</code> berstempel waktu <code>NTP</code> langsung menunjukkan palet tertahan di status <strong><code>Pending PLC Confirm</code></strong> akibat sensor fotoelektrik kotor — masalah selesai dalam <strong><code>5 menit</code></strong>! Latihan: apa akibat membiarkan pesan gagal menumpuk diam-diam tanpa notifikasi? Jawaban: pesanan pelanggan tidak pernah dikirim meski di <code>ERP</code> tertulis sudah diproses.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada tata kelola waktu dan jejak transaksi operasional gudang; audit forensik TI mendalam berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan mengantar ke analitik dan <em>dashboard</em> WMS Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan <em>log</em> lokal perangkat robot hanya 24 jam sehingga bukti gangguan akhir pekan selalu terhapus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Analitik Gudang, <em>Dashboard</em> KPI, dan <em>Digital Twin</em></h2></summary>
<p><strong>Catatan:</strong> Mengubah data transaksi WMS dan robot menjadi keputusan perbaikan kapasitas yang cepat.</p>
  <details>
  <summary><h3>A. Merancang <em>Dashboard</em> Operasional <em>Real-Time</em> untuk Pengawas</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah merancang <em>dashboard</em> operasional <em>real-time</em> untuk pengawas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan indikator harian penting dalam satu layar agar kemacetan cepat tertangani.</p>
  <h4>Poin bahasan</h4><p>Pengawas <em>shift</em> tidak butuh tabel ribuan baris — mereka butuh <strong>tampilan visual satu layar</strong> yang menyorot <strong><code>5</code> metrik aktif</strong>: <strong>(1) Progres <em>wave</em> vs target jam berangkat truk</strong>; <strong>(2) Antrean stasiun <em>picking/dock</strong></em>; <strong>(3) Status armada <code>AGV/AS/RS</code> (<code>Run/Idle/Fault</code>)</strong>; <strong>(4) Pesanan tertunda (<code>overdue</code>)</strong>; dan <strong>(5) Alarm prioritas</strong> berwarna merah/kuning/hijau.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah desain <em>dashboard</em>: tampilkan <strong><code>exception-first</code></strong> — angka bermasalah harus langsung terlihat dalam <strong><code>&lt; 5 detik</code></strong>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tempatkan layar <em>dashboard</em> besar (<em>andon screen</em>) di dekat area meja pengawas dan stasiun <code>GTP</code> agar seluruh tim memiliki kesadaran situasi sama. 2. Segarkan data status aktif setiap <code>30–60 detik</code> tanpa membebani kinerja utama basis data transaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang layar <em>dashboard</em> antrean <em>wave</em> di area <em>outbound</em> membuat pengawas langsung memindahkan <code>2</code> operator ke stasiun <em>packing</em> ketika antrean melonjak — mencegah keterlambatan <strong><code>3</code> truk ekspedisi</strong>! Latihan: mengapa terlalu banyak grafik warna-warni justru merusak <em>dashboard</em> operasional? Jawaban: mata pengawas sulit menemukan satu masalah genting di antara puluhan angka sekunder.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada rancangan layar operasional gudang; pengembangan <em>frontend BI</em> ada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data operasional 12A ke analitik tren <em>heatmap</em> Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur metrik keuangan tahunan dengan status error robot detik-ke-detik di satu layar.</p>
  </details>
  <details>
  <summary><h3>B. Analisis <em>Heatmap</em> Perjalanan dan Optimasi Tata Letak Berkala</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah analisis <em>heatmap</em> perjalanan dan optimasi tata letak berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan data posisi SKU dan jejak robot untuk memangkas jarak tempuh terbuang.</p>
  <h4>Poin bahasan</h4><p>Data transaksi <code>WMS</code> dan koordinat <code>AMR</code> menghasilkan <strong><code>heatmap</code> kepadatan gerak</strong> yang menunjukkan lorong mana yang terlalu padat (<em>congestion</em>) dan SKU laris mana yang ternyata masih terletak di rak jauh! Tinjau <em>heatmap</em> tiap kuartal untuk <strong>merelokasi zona <code>A</code></strong>, memecah kemacetan, dan meratakan beban antar-lorong <code>AS/RS</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Target keseimbangan lorong: selisih beban kerja antar-lorong <code>AS/RS</code> diusahakan <strong><code>&lt; ±10–15%</code></strong> agar tak ada satu derek kelelahan sementara lainnya menganggur! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekspor daftar <strong><code>Top 50</code> SKU paling sering diambil</strong> lalu cocokkan jaraknya dari pintu keluar stasiun <em>picking/dock</em>. 2. Jalankan <strong><code>re-slotting</code> terencana</strong> bila terjadi perubahan tren musiman (mis. barang promo baru tiba-tiba melesat ke <code>Kelas A</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis <em>heatmap</em> menemukan <strong><code>60%</code></strong> palet pengiriman pagi menumpuk di <strong>lorong 1 dan 2</strong> sementara lorong 5–6 hampir sepi. Meratakan penyebaran SKU <code>Kelas A</code> ke seluruh <code>6</code> lorong langsung mendongkrak kapasitas keluar <strong><code>+22%</code></strong>! Latihan: mengapa <code>balancing</code> antar-lorong penting pada <code>AS/RS</code>? Jawaban: meningkatkan <em>throughput</em> total sekaligus meratakan keausan mekanis seluruh <em>stacker crane</em>.</p>
  <h4>Batas Cakupan</h4><p>Membahas analitik penempatan berbasis data operasional; teori optimasi graf ada di Matematika/IK.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerapan prediksi kebutuhan kapasitas di Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah posisi rak besar secara manual berdasarkan firasat tanpa mengecek data gerakan.</p>
  </details>
  <details>
  <summary><h3>C. Peramalan Beban Puncak dan <em>Predictive Labor Planning</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah peramalan beban puncak dan <em>predictive labor planning</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan jumlah operator stasiun GTP dengan volume pesanan yang diproyeksikan.</p>
  <h4>Poin bahasan</h4><p>Dengan menggabungkan riwayat pesanan, jadwal promo penjualan, dan <strong><code>ASN</code> truk masuk</strong>, <code>WMS</code> modern mampu memperkirakan <strong>beban kerja per jam untuk <code>1–7 hari</code> ke depan</strong>. Manajer gudang dapat mengatur jumlah operator stasiun <code>GTP</code>, jadwal lembur, serta jadwal pemeliharaan pencegahan <code>AGV/AS/RS</code> secara jauh lebih akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus cepat tenaga kerja <code>GTP</code>: <strong><code>Operator = ⌈ (Total Order Lines) / (Target Lines/Jam × Jam Efektif) ⌉</code></strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan tinjauan singkat <em>planning</em> setiap sore untuk menyinkronkan jadwal <code>ASN</code> esok hari dengan jumlah operator <code>inbound</code> dan <code>outbound</code>. 2. Hindari menjadwalkan <em>PM</em> derek <code>AS/RS</code> pada jam rilis <em>wave</em> terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memprediksi lonjakan pesanan <strong><code>+45%</code></strong> pada hari gajian dari data historis, gudang menyiapkan <code>4</code> staf tambahan di <em>packing</em> <strong>sehari sebelumnya</strong> — seluruh truk berangkat tepat waktu tanpa lembur panik! Latihan: informasi mana yang paling membantu memprediksi beban kerja <code>inbound</code> esok pagi? Jawaban: jadwal kedatangan <strong><code>ASN</code> (<em>Advance Shipping Notice</em>)</strong> dan daftar <em>dock appointment</em>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perencanaan tenaga kerja harian gudang; peramalan permintaan makro ada di Supply Chain.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data operasional ke <em>Digital Twin</em> pada Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan jumlah operator sama persis setiap hari baik saat sepi maupun saat puncak promo.</p>
  </details>
  <details>
  <summary><h3>D. Pengenalan <em>Digital Twin</em> untuk Uji Skenario <em>What-If</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah pengenalan <em>digital twin</em> untuk uji skenario <em>what-if</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencoba perubahan aturan trafik atau SKU baru secara virtual tanpa risiko mengganggu operasi.</p>
  <h4>Poin bahasan</h4><p><strong><code>Digital Twin</code></strong> adalah salinan virtual gudang yang <strong>terhubung langsung dengan data aktual <code>WMS/WCS</code></strong>. Manajer dapat menguji skenario <strong><em>what-if</strong></em> secara aman — seperti <em>&#x27;apa akibatnya bila volume pesanan naik <code>30%</code>?&#x27;</em>, <em>&#x27;bagaimana bila <code>1</code> lorong <code>AS/RS</code> berhenti <code>4 jam</code>?&#x27;</em>, atau <em>&#x27;di mana titik macet jika <code>3</code> <code>AMR</code> baru ditambahkan?&#x27;</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Manfaat utama <code>Digital Twin</code>: <strong>menguji ide dan menemukan risiko di komputer</strong> <em>sebelum</em> mengeluarkan anggaran modifikasi nyata! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan parameter model virtual (kecepatan robot, waktu <em>pick</em> operator, rasio <code>dual-command</code>) dikalibrasi terhadap angka nyata di lapangan. 2. Gunakan hasil uji <em>what-if</em> sebagai dasar kuat saat mengajukan anggaran perluasan armada atau penambahan stasiun <code>GTP</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji <strong><code>Digital Twin</code></strong> membuktikan bahwa menambah <strong><code>1</code> stasiun <code>GTP</code> baru</strong> akan mendongkrak <em>throughput</em> lebih besar (<code>+28%</code>) dibanding membeli <strong><code>4</code> robot <code>AMR</code> tambahan</strong> (<code>+9%</code>) karena hambatan sebenarnya ada di meja <em>packing</em>! Latihan: mengapa model simulasi yang tidak dikalibrasi ulang tiap tahun bisa menyesatkan? Jawaban: campuran SKU, profil ukuran pesanan, dan kecepatan aktual mesin terus berubah.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengantar operasional Digital Twin; pemrograman 3D simulasi ada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke pemeliharaan armada dan keandalan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai data desain tahun pertama untuk menguji skenario gudang yang profil SKU-nya sudah berubah total.</p>
  </details>
  <details>
  <summary><h3>E. Audit Kualitas Data (<em>Master Data Governance</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah audit kualitas data (<em>master data governance</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh keputusan otomatis tetap akurat dengan menjaga kebersihan data SKU.</p>
  <h4>Poin bahasan</h4><p>Seluruh kecerdasan <code>WMS</code>, <code>AGV</code>, dan <code>AS/RS</code> akan runtuh akibat <strong><code>garbage in, garbage out</code></strong>: dimensi kardus salah <code>3 cm</code>, berat palet tercatat <code>0 kg</code>, atau <code>barcode</code> ganda. Tetapkan <strong>aturan <em>Master Data Governance</strong></em> — setiap SKU baru <strong>wajib diukur aktual</strong> (<em>dimensioner scale</em>) sebelum pertama kali masuk <code>AS/RS</code>!</p>
  <h4>Definisi &amp; notasi</h4><p>Target kebersihan data: <strong><code>≥ 99%</code></strong> SKU aktif memiliki dimensi <code>P×L×T</code>, berat aktual, kategori suhu, dan satuan <em>pack</em> yang terverifikasi! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang meja ukur otomatis <strong><code>cubing &amp; weighing station</code></strong> di area penerimaan untuk mengunci dimensi barang baru secara objektif. 2. Audit seluruh SKU berstatus <code>data kosong</code> atau <code>anomali berat</code> setiap minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu kesalahan pengetikan berat <strong><code>18 kg</code> menjadi <code>180 kg</code></strong> di <code>WMS</code> membuat sistem menolak memasukkan <code>1</code> palet ringan ke <code>AS/RS</code> dan mengacaukan pembagian muatan truk! Pemasangan <em>dimensioner</em> otomatis menghapus galat ketik tersebut permanen. Latihan: mengapa satuan <strong><code>UOM</code> (<em>Unit of Measure</em>: pcs vs box vs pallet)</strong> wajib ketat di <code>WMS</code>? Jawaban: salah baca <code>1</code> <em>box</em> sebagai <code>1</code> <em>pcs</em> langsung mengacaukan stok dan jumlah ambil pesanan.</p>
  <h4>Batas Cakupan</h4><p>Menutup rangkaian perangkat lunak &amp; analitik Bab 10–12.</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju manajemen perawatan fisik armada &amp; AS/RS di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan siapa saja di kantor mengubah berat atau dimensi SKU langsung di WMS tanpa verifikasi fisik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Pemeliharaan, Keandalan, dan <em>MTBF/MTTR</em> Sistem Otomatis</h2></summary>
<p><strong>Catatan:</strong> Menjaga ketersediaan AGV, AS/RS, dan sensor di atas 97% melalui perawatan terencana.</p>
  <details>
  <summary><h3>A. Menyusun Strategi Perawatan <em>AGV/AMR</em> dan <em>AS/RS</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah menyusun strategi perawatan <em>agv/amr</em> dan <em>as/rs</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengombinasikan perawatan preventif (<code>PM</code>) dan prediktif (<code>PdM</code>) sesuai risiko komponen.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari truk biasa, <strong>satu <code>stacker crane</code> macet dapat melumpuhkan satu lorong penuh ribuan palet</strong>. Terapkan strategi ganda: <strong><code>PM</code> terjadwal</strong> (bersihkan lensa <em>LiDAR</em>, cek ketegangan sabuk/rantai, lumasi rel, uji <code>E-Stop</code>) serta <strong><code>PdM</code> berbasis kondisi</strong> (pantau arus motor angkat, getaran roda derek, suhu baterai <code>LiFePO₄</code>, dan jumlah <em>error</em> tiap <code>1.000</code> siklus — rujuk <strong>Buku 36–37</strong>!).</p>
  <h4>Definisi &amp; notasi</h4><p>Target ketersediaan teknis sistem terintegrasi: <strong><code>Availability = MTBF / (MTBF + MTTR) ≥ 97–98,5%</code></strong>! (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jadwalkan <strong><code>PM</code> mingguan/bulanan</strong> di jendela waktu sepi (<em>maintenance window</em>) yang sudah disepakati bersama tim operasi. 2. Pantau log konsumsi arus motor dan tren <strong>kegagalan sensor optik</strong> untuk mengganti komponen sebelum patah di jam sibuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan pemantauan suhu &amp; arus sederhana pada motor angkat <code>AS/RS</code> menangkap gejala <strong>rem motor menyeret</strong> <code>2 minggu</code> sebelum terbakar — menghemat <code>2</code> hari <em>shutdown</em> lorong! Latihan: mengapa membersihkan debu pada rel dan <em>encoder</em> derek <code>AS/RS</code> masuk daftar <code>PM</code> wajib? Jawaban: debu yang menumpuk mengacaukan pembacaan posisi absolut laser sehingga memicu henti darurat berulang.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada manajemen perawatan intralogistik; detail diagnostik ultrasonik/MCSA merujuk Buku 36–37.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kebutuhan suku cadang kritis dan <em>SLA</em> vendor di Bab 13B–13C.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan sistem 24/7 tanpa jendela waktu PM tetap hingga komponen utama patah.</p>
  </details>
  <details>
  <summary><h3>B. Manajemen Suku Cadang Kritis (<em>Critical Spare Parts Kit</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah manajemen suku cadang kritis (<em>critical spare parts kit</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan perbaikan cepat dengan menyimpan suku cadang berwaktu tunggu panjang di gudang sendiri.</p>
  <h4>Poin bahasan</h4><p>Sebagian besar komponen <code>AGV</code> dan <code>AS/RS</code> (seperti <em>safety LiDAR</em>, <em>controller PLC</em>, <em>encoder</em> laser, dan modul penggerak <em>shuttle</em>) <strong>diimpor dengan <em>lead time</em> <code>4–12 minggu</code></strong>! Susun <strong><code>Critical Spare Parts Kit</code></strong> berdasarkan daftar <strong><code>OEM</code></strong> dan kekritisan (<em>single point of failure</em>) agar waktu henti (<code>MTTR</code>) tetap dalam hitungan menit, bukan berminggu-minggu!</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan seleksi stok kritis: <strong>stok di gudang = komponen dengan <em>lead time</em> panjang + risiko menghentikan seluruh sistem (<code>Class A</code>)!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan komponen elektronik cadangan di ruang ber-AC kering anti-debu dan beri label <code>Min/Max</code> jelas di <code>CMMS</code>. 2. Uji nyala berkala (<em>shelf-life check</em>) bagi baterai cadangan dan modul berkapasitor agar siap pakai saat darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan <strong><code>1</code> unit <em>laser distance meter</strong></em> cadangan di ruang perawatan lokal menghemat <strong><code>6 minggu</code> henti lorong <code>AS/RS</code></strong> ketika sensor asli rusak terkena getaran kejut! Latihan: mengapa <em>safety LiDAR</em> cadangan perlu disimpan bersama berkas <em>konfigurasi zona</em> resminya? Jawaban: agar saat diganti darurat, teknisi dapat langsung mengunggah parameter zona rem yang sudah terverifikasi <code>ISO 3691-4</code>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada daftar cadangan kritis otomasi; teori persediaan spare parts luas dibahas di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan perjanjian layanan (<code>SLA</code>) vendor Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menolak membeli paket spare parts kritis awal demi memotong sedikit anggaran modal proyek.</p>
  </details>
  <details>
  <summary><h3>C. Menyusun <em>Service Level Agreement</em> (<code>SLA</code>) Vendor yang Kuat</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah menyusun <em>service level agreement</em> (<code>sla</code>) vendor yang kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengunci waktu respons, dukungan jarak jauh, dan target <em>uptime</em> dalam kontrak.</p>
  <h4>Poin bahasan</h4><p>Saat membeli <code>AGV</code>, <code>AS/RS</code>, atau <code>WMS</code>, keandalan tidak berakhir di hari serah terima! Pastikan kontrak <strong><code>SLA</code></strong> mencantumkan tegas: <strong>(1) Waktu respons <em>remote</em> (mis. <code>&lt; 30 menit</code> untuk <code>Severity 1</code>)</strong>; <strong>(2) Waktu tiba teknisi <em>on-site</em> (<code>&lt; 4–8 jam</code>)</strong>; <strong>(3) Target <em>uptime</em> sistem (<code>≥ 98%</code>)</strong> beserta sanksi/kredit; dan <strong>(4) Jadwal pembaruan <em>patch</em> keamanan perangkat lunak</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagian tingkat prioritas <strong><code>SLA</code></strong>: <strong><code>P1/Kritis</code></strong> (sistem berhenti penuh) | <strong><code>P2/Mayor</code></strong> (kapasitas turun <code>&gt; 20%</code>) | <strong><code>P3/Minor</code></strong> (gangguan ringan tak menghambat pengiriman) (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan klausul <code>SLA</code> mencakup akses <strong><code>24/7</code> <em>hotline</strong></em> apabila fasilitas Anda beroperasi <em>3 shift</em> atau akhir pekan. 2. Lakukan rapat tinjauan kinerja <code>SLA</code> setiap kuartal menggunakan bukti nyata log waktu henti (<code>downtime log</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Berkat klausul <strong><code>P1</code> respons <em>remote</em> <code>&lt; 30 menit</code></strong> di kontrak <code>SLA</code>, insinyur vendor berhasil mendiagnosis <em>bug</em> antrean <code>WCS</code> dari jarak jauh pada pukul <code>02.00</code> pagi dan memulihkan pengiriman dalam <strong><code>22 menit</code></strong>! Latihan: mengapa definisi batas jam mulai menghitung <em>downtime</em> wajib tertulis jelas di <code>SLA</code>? Jawaban: mencegah perdebatan apakah hitungan dimulai saat email dikirim atau saat vendor membaca tiket.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada aspek teknis-operasional SLA; analisis hukum kontrak detail berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perawatan ke kesiapan kompetensi teknisi internal Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani kontrak beli mesin mahal tanpa perjanjian dukungan teknis pasca-garansi.</p>
  </details>
  <details>
  <summary><h3>D. Pengembangan Kompetensi Teknisi Internal (<em>Knowledge Transfer</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah pengembangan kompetensi teknisi internal (<em>knowledge transfer</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah ketergantungan total pada teknisi vendor untuk perbaikan ringan harian.</p>
  <h4>Poin bahasan</h4><p>Tidak efisien memanggil teknisi vendor mahal hanya untuk menyetel ulang sensor kotor atau mengganti roda <code>AGV</code> aus! Bangun <strong>program <em>knowledge transfer</em> berjenjang</strong>: <strong>Operator</strong> (pembersihan aman, <em>reset</em> standar, penanganan <em>exception</em>); <strong>Teknisi Internal</strong> (<code>PM</code>, ganti sensor, <em>troubleshooting</em> dasar <code>PLC/LiDAR</code>); dan <strong>Vendor</strong> (kasus rumit perangkat lunak &amp; kalibrasi khusus).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip kemandirian pabrik: <strong>targetkan <code>≥ 80%</code> gangguan ringan diselesaikan oleh tim internal dalam <code>&lt; 15 menit</code>!</strong> (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajibkan sesi pelatihan praktik lapangan (<em>hands-on</em>) dan rekaman video panduan singkat <em>troubleshooting</em> sebelum serah terima proyek (<code>SAT</code>). 2. Simpan seluruh buku manual, diagram kelistrikan, dan cadangan program <code>PLC</code> (<em>unlocked backup</em>) di server pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah <strong><code>6</code> teknisi internal</strong> dilatih langsung saat instalasi <code>AS/RS</code>, rata-rata waktu pemulihan (<code>MTTR</code>) gangguan sensor turun dari <strong><code>3 jam</code></strong> (menunggu vendor!) menjadi hanya <strong><code>12 menit</code></strong>! Latihan: dokumen digital apa yang wajib diminta dari vendor sebelum pembayaran retensi akhir? Jawaban: <strong>gambar <code>as-built</code>, manual <em>wiring</em>, daftar <code>spare parts</code>, serta cadangan konfigurasi <code>PLC/LiDAR/WMS</code></strong>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada transfer keterampilan operasional gudang; desain kurikulum teknik formal dibahas di Pendidikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengelolaan keandalan Bab 13 sebelum masuk ke tata letak &amp; energi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan vendor mengunci semua sandi diagnostik dasar sehingga pabrik buta saat terjadi error.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur Keandalan Sistem: <em>OEE</em>, <em>MTBF</em>, dan <em>MTTR</em> Gudang</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah mengukur keandalan sistem: <em>oee</em>, <em>mtbf</em>, dan <em>mttr</em> gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memonitor kesehatan jangka panjang aset otomatis guna mengarahkan investasi perbaikan.</p>
  <h4>Poin bahasan</h4><p>Pantau tiga angka ringkas setiap bulan: <strong>(1) <em>MTBF</strong></em> (<em>Mean Time Between Failures</em> — makin tinggi makin andal!); <strong>(2) <em>MTTR</strong></em> (<em>Mean Time To Repair</em> — makin rendah makin sigap!); dan <strong>(3) <em>Availability</strong></em> (<code>MTBF / (MTBF + MTTR)</code>). Catat pula <strong><code>Pareto</code> 5 penyumbang waktu henti terbesar</strong> agar energi teknisi fokus menyelesaikan masalah paling berdampak.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh hitung cepat: bila <code>1</code> derek <code>AS/RS</code> bekerja <strong><code>480 jam/bulan</code></strong> dengan <strong><code>3</code> gangguan</strong> total <code>6 jam</code>, maka <strong><code>MTBF = 474/3 = 158 jam</code></strong>, <strong><code>MTTR = 6/3 = 2 jam</code></strong>, dan <strong><code>Availability = 98,75%</code></strong>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan catatan <strong><code>downtime</code> teknis</strong> (derek/robot rusak) dari <strong><code>downtime</code> operasional</strong> (menunggu palet masuk / <em>operator delay</em>) agar evaluasi tim akurat. 2. Tampilkan tren <code>3</code> metrik tersebut dalam rapat bulanan keandalan untuk melihat apakah komponen tertentu mulai memasuki masa aus (<em>wear-out</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Diagram <code>Pareto</code> mengungkap <strong><code>62%</code> total jam henti armada</strong> ternyata berasal dari <strong>satu tipe konektor pengisian daya</strong> yang cepat aus! Mengganti tipe konektor pada <code>12</code> robot langsung melipatgandakan <strong><code>MTBF</code></strong> menjadi <strong><code>2,4×</code></strong>! Latihan: mengapa <code>availability 98%</code> di atas kertas bisa terasa buruk jika satu gangguannya berlangsung <code>14 jam</code> terus-menerus? Jawaban: gangguan panjang di jam sibuk memutus rantai pengiriman pelanggan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada KPI keandalan intralogistik; statistik Weibull mendalam dibahas di Teknik Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka kajian tata letak serta efisiensi energi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata <em>availability</em> tanpa membedakan waktu henti saat sibuk vs jam istirahat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Tata Letak Fasilitas, Efisiensi Energi, dan Keberlanjutan</h2></summary>
<p><strong>Catatan:</strong> Merancang denah gudang cerdas yang mengalir mulus, hemat listrik, dan ramah lingkungan.</p>
  <details>
  <summary><h3>A. Prinsip Aliran <em>U-Flow</em> vs <em>Through-Flow</em> pada Gudang Pintar</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah prinsip aliran <em>u-flow</em> vs <em>through-flow</em> pada gudang pintar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi pintu terima dan kirim agar jarak tempuh AGV sependek mungkin.</p>
  <h4>Poin bahasan</h4><p>Dua pola utama tata letak gudang: <strong>(1) <em>U-Flow</strong></em> (<em>inbound</em> dan <em>outbound</em> berada di <strong>sisi gedung yang sama</strong>) — amat efisien karena <em>dock</em>, staf, dan armada <code>AGV</code> dapat dipakai bersama (<em>cross-docking</em> mudah &amp; jarak pulang pendek!); serta <strong>(2) <em>Through-Flow</em> (<code>I-Flow</code>)</strong> (<em>inbound</em> di satu ujung, <em>outbound</em> di ujung seberang) — ideal untuk aliran volume sangat besar satu arah tanpa silang trafik truk.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: <strong><code>U-Flow</code></strong> unggul untuk <strong>fleksibilitas &amp; <em>shared resources</strong></em> | <strong><code>Through-Flow</code></strong> unggul untuk <strong>volume <em>throughput</em> tinggi lurus</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa arah jalan akses truk luar ruang dan kemungkinan ekspansi bangunan <code>5–10 tahun</code> mendatang sebelum mengunci posisi <code>AS/RS</code>. 2. Hindari menempatkan kolom beton gedung tepat di jalur <em>docking</em> utama <code>AGV</code> atau di depan stasiun <code>I/O</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah rancangan dari <em>L-flow</em> yang memutar menjadi <strong><code>U-Flow</code></strong> memangkas panjang perjalanan rata-rata <code>AGV</code> sebesar <strong><code>24%</code></strong> dan mempermudah <code>cross-docking</code> tanpa melewati lorong <code>AS/RS</code>! Latihan: mengapa <em>U-Flow</em> lebih mudah diperluas secara fisik di masa depan? Jawaban: tiga sisi dinding bangunan lainnya bebas digunakan untuk perluasan blok rak baru.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada alur intralogistik internal; perencanaan jalan raya kawasan industri berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan tapak sebelum mengkaji <em>regenerative braking</em> dan energi di Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Membangun sekat dinding permanen di tengah ruang yang memblokir opsi ekspansi jalur AGV.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Energi <code>AS/RS</code>: <em>Regenerative Braking</em> dan <em>Lights-Out</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah efisiensi energi <code>as/rs</code>: <em>regenerative braking</em> dan <em>lights-out</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan konsumsi listrik operasional pada gedung otomatis tinggi dan gudang beku.</p>
  <h4>Poin bahasan</h4><p><code>Stacker crane AS/RS</code> yang menurunkan palet <code>1.000 kg</code> dari tinggi <code>25 m</code> melepaskan energi potensial besar! Derek modern memakai <strong><code>regenerative braking</code></strong> untuk mengubah energi pengereman kembali menjadi listrik bagi jaringan (atau mengoper energi antar-motor), memangkas konsumsi hingga <strong><code>20–30%</code></strong>. Ditambah lagi, gudang tanpa manusia (<strong><code>lights-out warehouse</code></strong>) dapat mematikan lampu penuh di seluruh lorong rak!</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan <code>cold storage</code>: <strong>jejak permukaan dingin <code>AS/RS</code> <code>60%</code> lebih kecil</strong> dibanding gudang datar = <strong>beban listrik pendingin anjlok <code>30–40%</code>!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan fitur <em>regenerative drive</em> dan <em>smart sleep mode</em> (mematikan lampu &amp; AC lorong saat <em>idle</em>) dalam spesifikasi teknis tender <code>AS/RS</code>. 2. Ukur konsumsi <strong><code>kWh per palet dipindahkan</code></strong> setiap bulan sebagai KPI keberlanjutan gudang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gudang beku <code>-22°C</code> beralih ke <code>Unit-Load AS/RS</code> <strong><code>lights-out</code></strong> — tanpa panas tubuh manusia, tanpa pintu sering terbuka, dan tanpa lampu menyala terus, tagihan listrik kompresor turun <strong><code>38%</code> per tahun!</strong> Latihan: mengapa rasio luas permukaan dinding terhadap volume (<em>S/V ratio</em>) penting untuk gudang beku? Jawaban: makin kecil luas dinding luar terhadap kapasitas palet, makin kecil panas luar yang merembes masuk.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada efisiensi energi sistem gudang; desain siklus termodinamika <em>chiller</em> dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aspek keberlanjutan ke pengelolaan limbah palet dan baterai di Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh lampu sorot lorong AS/RS menyala 24 jam penuh padahal tidak ada pekerja di dalam.</p>
  </details>
  <details>
  <summary><h3>C. Daur Ulang Baterai <code>LiFePO₄</code>, Palet, dan Pengurangan Kemasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah daur ulang baterai <code>lifepo₄</code>, palet, dan pengurangan kemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola siklus akhir komponen gudang secara bertanggung jawab dan hemat biaya.</p>
  <h4>Poin bahasan</h4><p>Otomasi gudang mendukung target <strong>ESG / keberlanjutan</strong>: gunakan <strong><code>tote</code> plastik pakai ulang (<em>returnable containers</em>)</strong> di jalur <code>Mini-Load/Shuttle</code>, terapkan perbaikan dan daur ulang palet kayu berstandar, serta pastikan <strong>rencana pembuangan/daur ulang resmi</strong> bagi modul baterai <strong><code>LiFePO₄</code></strong> saat kapasitasnya turun di bawah <code>70–80%</code> (<em>second-life stationary storage</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Target ekonomi sirkular: <strong>pakai ulang <code>tote</code> industri mampu bertahan <code>&gt; 5–10 tahun</code></strong> dibanding kardus sekali pakai! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat catatan nomor seri dan kesehatan baterai (<code>SoH%</code>) untuk merotasi baterai yang mulai lemah ke misi jarak pendek terlebih dahulu. 2. Bekerja sama dengan pengolah limbah berizin resmi untuk penanganan modul baterai rusak atau kedaluwarsa.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti kardus internal pabrik ke <strong><code>tote</code> plastik pakai ulang</strong> untuk jalur <code>AMR</code> ke perakitan memangkas biaya beli karton <strong>ratusan juta rupiah/tahun</strong> sekaligus membersihkan area kerja dari sampah kertas! Latihan: mengapa baterai <em>lithium</em> rusak dilarang keras dibuang ke tempat sampah umum? Jawaban: risiko kebakaran <em>thermal runaway</em> dan pencemaran logam berat di TPA.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengelolaan material internal gudang; regulasi lingkungan nasional rinci ada di Ilmu Lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani tata letak &amp; energi ke <em>scalability</em> masa depan Bab 14D.</p>
  <h4>Kesalahan umum</h4><p>Membuang baterai bekas di sudut belakang gudang tanpa pemantauan suhu dan ventilasi.</p>
  </details>
  <details>
  <summary><h3>D. Merancang Gudang yang Mudah Diperluas (<em>Modular Scalability</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah merancang gudang yang mudah diperluas (<em>modular scalability</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari desain buntu agar gudang siap mengikuti pertumbuhan bisnis 5–10 tahun.</p>
  <h4>Poin bahasan</h4><p>Jangan membangun gedung yang penuh mentok pada hari pertama! Gunakan pendekatan <strong>modular</strong>: siapkan <strong>lahan cadangan lorong rak</strong> di satu sisi untuk <code>AS/RS</code> tahap 2, pasang jaringan <strong><code>WCS/WMS</code></strong> berlisensi skalabel, dan gunakan <code>AMR</code> atau <code>Shuttle</code> yang memungkinkan penambahan kapasitas <strong>sedikit demi sedikit (<em>pay-as-you-grow</em>)</strong> tanpa membongkar sistem yang sudah jalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi ekspansi cerdas: <strong>investasi awal untuk <code>Tahun 1–3</code></strong>, sisakan <strong>ruang fisik &amp; utilitas listrik untuk <code>Tahun 4–10</code>!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai sejak awal di gambar denah di mana <strong>lorong <code>AS/RS</code> tambahan, stasiun <code>GTP</code> ke-3, dan titik <em>charger</em> baru</strong> akan dipasang tanpa mengganggu aliran aktif. 2. Pastikan kapasitas panel listrik utama disiapkan dengan cadangan <code>≥ 25–30%</code> untuk ekspansi armada.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah perusahaan e-commerce hanya membeli <strong><code>6</code> <em>shuttle</em> dan <code>2</code> stasiun <code>GTP</code></strong> pada Tahap 1, namun sudah menyiapkan rel lorong penuh — ketika volume penjualan naik <code>2×</code> di tahun ke-3, mereka cukup menambah <code>6</code> <em>shuttle</em> baru dalam <strong><code>1 akhir pekan</code></strong>! Latihan: kerugian utama memasang <code>AS/RS</code> di antara dua dinding permanen tanpa ruang sisip? Jawaban: kapasitas tidak pernah bisa diperbesar tanpa memindahkan fasilitas.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perencanaan ekspansi fisik; pemodelan keuangan ekspansi ada di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh konsep teknis menuju studi kasus nyata Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membeli perangkat lunak WMS berarsitektur kaku yang melarang penambahan lorong atau robot baru.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Arsitektur Bangunan dengan Keamanan Bencana</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah integrasi arsitektur bangunan dengan keamanan bencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kesiapan menghadapi gempa bumi, banjir, dan pemadaman listrik berkepanjangan.</p>
  <h4>Poin bahasan</h4><p>Untuk wilayah rawan bencana seperti Indonesia, ketahanan gudang otomatis wajib diperhitungkan sejak perencanaan tapak: <strong>elevasi lantai di atas muka banjir tertinggi</strong>, <strong>desain seismik rak sesuai kode (<code>ANSI MH16.1-2023</code> / <code>SNI 1726</code>)</strong>, <strong>sensor gempa (<em>seismic interlock</em>)</strong> yang otomatis memarkir <code>stacker crane</code> ke posisi bawah aman, serta <strong>tangki cadangan air <em>sprinkler</em> mandiri</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ketahanan gempa rak: <strong><code>ANSI MH16.1-2023</code></strong> telah selaras dengan ketentuan beban gempa terbaru <strong><code>ASCE/SEI 7-22</code></strong>! (ANSI MH16.1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang sakelar <strong><code>seismic shut-off</code></strong> pada <code>AS/RS</code> tinggi agar derek berhenti aman dan tidak jatuh saat guncangan kuat terjadi. 2. Pastikan <em>server room</em> lokal <code>WMS/WCS</code> berada di lantai aman bebas rembesan air banjir dan terlindungi dari panas berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gudang distribusi tinggi di daerah rawan gempa, <strong>sensor seismik <code>AS/RS</code></strong> otomatis menghentikan seluruh <code>4</code> derek saat getaran awal melampaui ambang — inspeksi kelurusan <code>plumb</code> berjalan cepat tanpa satu pun palet terjatuh! Latihan: apa tindakan wajib sesudah gempa besar sebelum <code>AS/RS</code> boleh dinyalakan kembali? Jawaban: <strong>inspeksi visual kerusakan rak, baut angkur, serta verifikasi ulang <em>out-of-plumb</strong></em>.</p>
  <h4>Batas Cakupan</h4><p>Menyoroti prasyarat ketahanan operasional gudang; desain geoteknik/struktur rinci ada di Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka studi kasus integrasi penuh di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan ruang server WCS tepat di bawah saluran pipa air besar atau lantai dasar rawan genangan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus Terpadu Lintas Industri</h2></summary>
<p><strong>Catatan:</strong> Melihat penerapan nyata AGV, AS/RS, dan WMS pada tiga skenario pabrik dan pusat distribusi.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Pabrik Minuman (<em>Unit-Load AS/RS + AGV Forklift</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah studi kasus 1: pabrik minuman (<em>unit-load as/rs + agv forklift</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengilustrasikan efisiensi lahan dan <em>cold chain/FMCG</em> pada aliran palet bervolume tinggi.</p>
  <h4>Poin bahasan</h4><p><strong>Konteks:</strong> Pabrik minuman memproduksi <code>8.000 palet/hari</code> namun lahan pabrik sudah habis. Solusi: membangun <strong><code>Unit-Load AS/RS</code> tinggi <code>26 m</code></strong> (<code>14.000</code> posisi palet, <em>double-deep</em>, <code>5</code> lorong) terhubung ke jalur produksi melalui <strong><code>6</code> unit <code>AGV forklift</code></strong> berpemandu laser dengan kendali <strong><code>WCS</code> <code>FEFO</code></strong>. Hasil: kebutuhan ruang turun <strong><code>65%</code></strong>, waktu muat truk turun <strong><code>40%</code></strong>, dan salah kirim <code>FEFO</code> menjadi <strong><code>0</code></strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Pola integrasi kasus 1: <strong>Lini Produksi → Konveyor (<em>Buku 66</em>) → <code>AGV Forklift</code> → <code>AS/RS Double-Deep</code> → <code>Dock</code></strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung keseimbangan <em>throughput</em> antara ujung lini pembotolan dan <code>AS/RS</code> agar tidak muncul antrean palet yang menghentikan produksi. 2. Terapkan <strong>pengujian <em>profile &amp; weight check</strong></em> di pintu masuk guna menolak palet miring sebelum masuk lorong tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun <em>profile check</em> otomatis menolak <code>~12</code> palet <em>wrap</em> longgar per minggu — angka kecil yang bila dibiarkan masuk ke lorong <code>26 m</code> akan memicu puluhan jam <em>downtime</em> derek! Latihan: mengapa <code>double-deep</code> cocok untuk pabrik minuman? Jawaban: jumlah SKU sedikit sementara jumlah palet per SKU/batch sangat banyak.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ilustratif skala besar; rancangan konveyor palletizer merujuk Buku 66.</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung bagi studi kasus e-commerce cepat di Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan random storage penuh di double-deep tanpa aturan pengelompokan SKU sejenis.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Pusat Distribusi E-Commerce (<em>Multi-Shuttle + AMR + GTP</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah studi kasus 2: pusat distribusi e-commerce (<em>multi-shuttle + amr + gtp</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan orkestrasi ribuan pesanan kecil cepat dengan akurasi hampir sempurna.</p>
  <h4>Poin bahasan</h4><p><strong>Konteks:</strong> Pusat <em>fulfillment</em> melayani <code>15.000</code> pesanan/hari (<code>2,4</code> <em>lines/order</em>) dengan <code>25.000</code> SKU berbeda. Solusi: <strong><code>Multi-Shuttle</code> <code>AS/RS</code></strong> (<code>3</code> lorong) untuk barang <em>fast-moving</em>, armada <strong><code>18</code> <code>AMR tote</code></strong>, serta <strong><code>6</code> stasiun <code>GTP</code> dilengkapi <code>Put-to-Light</code></strong> (<code>batch 12</code> pesanan!). Hasil: kecepatan <em>pick</em> naik <strong><code>4×</code> lipat</strong> (<code>80 → 340 lines/jam</code>), akurasi <strong><code>99,94%</code></strong>, dan siap menghadapi lonjakan promo <code>3×</code>!</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci kasus 2: <strong><code>batch picking</code> + <code>Put-to-Light</code></strong> memangkas jumlah perjalanan <em>shuttle</em> hampir separuh! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan pesanan tunggal (<em>single-item orders</em>) ke jalur kilat otomatis agar tidak menumpuk di <em>Put-to-Light</em> wall. 2. Gunakan <strong><code>WMS</code> <em>dynamic slotting</strong></em> setiap bulan untuk memindahkan produk promo viral ke rak tengah tercepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat puncak promo bulanan, sistem berhasil memproses <strong><code>42.000</code> pesanan dalam <code>18 jam</code></strong> tanpa menambah satu pun pekerja temporer berpengalaman karena instruksi lampu <code>Put-to-Light</code> hanya butuh pelatihan <strong><code>10 menit</code></strong>! Latihan: teknologi mana yang paling menentukan kemudahan <em>onboarding</em> pekerja musiman? Jawaban: pemandu visual <strong><code>Pick/Put-to-Light</code></strong> dengan konfirmasi pindai <em>barcode</em>.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ilustratif <em>piece-picking</em>; strategi pengiriman kurir <em>last-mile</em> berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Pembanding bagi studi kasus pabrik farmasi bersyarat ketat di Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur semua ukuran pesanan (kecil 1 item dan besar 30 item) ke dalam satu antrean yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Gudang Farmasi (<code>Mini-Load + VLM + FEFO Ketat</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah studi kasus 3: gudang farmasi (<code>mini-load + vlm + fefo ketat</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan kepatuhan ketertelusuran <em>batch</em>, keamanan akses, dan ruang suhu terkontrol.</p>
  <h4>Poin bahasan</h4><p><strong>Konteks:</strong> Distributor obat harus menjaga suhu <strong><code>15–25°C</code></strong>, ketertelusuran <code>Lot/FEFO</code> <code>100%</code>, serta akses terkunci untuk obat bernilai tinggi. Solusi: <strong><code>Mini-Load AS/RS</code> + <code>2</code> unit <code>VLM</code></strong> dikendalikan <strong><code>WMS</code></strong> dengan <strong><code>blind cycle count</code></strong>, <strong><code>audit trail</code> penuh</strong>, dan <strong>indikator suhu <code>IoT</code></strong>. Hasil: selisih stok turun ke <strong><code>&lt; 0,1%</code></strong>, pemrosesan <code>recall</code> simulasi selesai dalam <strong><code>&lt; 3 menit</code></strong>, dan kesalahan kedaluwarsa <strong><code>0</code></strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan kasus 3: <strong>setiap transaksi wajib memuat <code>User ID + Timestamp NTP + Lot + Expiry + Scan Konfirmasi</code>!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kunci semua obat terkontrol (<em>controlled substances</em>) di dalam <code>VLM</code> dengan autentikasi <code>RFID badge + PIN</code>. 2. Jalankan uji validasi <em>software</em> (<code>IQ/OQ/PQ</code>) sebelum sistem <code>WMS</code> resmi digunakan untuk barang produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi audit regulator, tim berhasil menelusuri seluruh <strong><code>38</code> lokasi kotak</strong> dari satu <code>Lot</code> tertentu dan menguncinya di <code>WMS</code> dalam <strong><code>2 menit 15 detik</code></strong> — lulus audit tanpa satu pun temuan mayor! Latihan: mengapa <code>VLM</code> ideal untuk produk obat mahal bernilai tinggi? Jawaban: ruang tertutup penuh mencegah pengambilan bebas tanpa rekam jejak kartu akses.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ilustratif; kepatuhan regulasi BPOM/GDP farmasi rinci memerlukan verifikasi ahli regulasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pelajaran lintas kasus pada Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan operator mengambil stok fisik darurat tanpa memindai keluar di sistem WMS.</p>
  </details>
  <details>
  <summary><h3>D. Sintesis Perbandingan Ketiga Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah sintesis perbandingan ketiga studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara profil bisnis, pilihan teknologi, dan kunci keberhasilan.</p>
  <h4>Poin bahasan</h4><p>Ketiga kasus membuktikan <strong>tidak ada satu arsitektur tunggal untuk semua gudang</strong>: <em>palet padat tinggi</em> → <strong><code>Unit-Load AS/RS + AGV</code></strong>; <em>ribuan pesanan kecil cepat</em> → <strong><code>Multi-Shuttle + AMR + GTP/PTL</code></strong>; <em>ketertelusuran ketat &amp; ruang sempit</em> → <strong><code>Mini-Load + VLM + WMS</code></strong>. Semuanya bertumpu pada fondasi sama: <strong><code>master data</code> bersih, keselamatan terverifikasi, dan <em>closed-loop</em> <code>WMS–WCS</code></strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip arsitektur: <strong>profil aliran &amp; SKU selalu menentukan pilihan mesin, bukan sebaliknya!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan profil gudang Anda (berat muatan, variasi SKU, <em>throughput</em> puncak, dan regulasi) terhadap ketiga profil kasus di atas. 2. Gunakan matriks keputusan Bab 2E dan 6E untuk menyusun opsi konseptual tahap awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mencocokkan profil aktualnya ke pola kasus 1–3, tim rekayasa dapat menyaring <strong><code>10</code> tawaran vendor berbeda</strong> menjadi <strong><code>2</code> arsitektur paling tepat</strong> dalam satu minggu! Latihan: profil mana yang paling tidak cocok dipasangi <code>Unit-Load AS/RS</code>? Jawaban: gudang <em>e-commerce</em> berisi puluhan ribu SKU kecil yang dipesan eceran per satuan.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan pembaca menuju analisis bisnis ROI/TCO pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjembatani bab teknis ke evaluasi finansial proyek Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Meniru desain gudang perusahaan lain yang karakteristik SKU dan pesanannya sangat berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Implementasi Terbesar dari Kasus Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah kesalahan implementasi terbesar dari kasus nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Belajar dari penyebab kegagalan proyek otomasi gudang agar tidak terulang.</p>
  <h4>Poin bahasan</h4><p>Lima penyebab paling sering membuat proyek gagal mencapai target: <strong>(1)</strong> Langsung mengotomasi proses manual yang berantakan; <strong>(2)</strong> <em>Master data</em> dimensi/berat SKU tidak akurat; <strong>(3)</strong> Mengabaikan uji puncak beban (<em>peak hour</em>) &amp; simulasi trafik; <strong>(4)</strong> Melupakan anggaran <strong><code>WMS/WCS</code> integrasi &amp; <em>change management</em> operator</strong>; dan <strong>(5)</strong> Tidak menyiapkan prosedur <em>fallback</em> saat sistem berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Realitas proyek: <strong>lebih dari separuh keterlambatan <em>go-live</em> berasal dari integrasi perangkat lunak &amp; kualitas data, bukan rangka baja!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sisihkan waktu khusus dan penanggung jawab penuh (<em>data owner</em>) untuk pembersihan <code>master data</code> <code>3–6 bulan</code> sebelum jadwal <em>go-live</em>. 2. Libatkan operator senior sejak tahap desain antarmuka stasiun <code>GTP</code> agar sistem terasa akrab dan mudah diadopsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek bernilai besar yang melewatkan uji coba <em>stress test</em> puncak harus menunda peluncuran <strong><code>4 bulan</code></strong> akibat <em>deadlock</em> pesan <code>WMS ↔ WCS</code> — biaya keterlambatan jauh melampaui biaya simulasi awal! Latihan: siapa yang paling berhak diajak menguji kenyamanan stasiun <code>GTP</code> sebelum dibuat massal? Jawaban: <strong>operator lapangan berpengalaman</strong> yang akan memakainya <code>8 jam</code> setiap hari.</p>
  <h4>Batas Cakupan</h4><p>Penutup bagian studi kasus sebelum analisis kelayakan bisnis Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke perhitungan <code>CapEx</code>, <code>OpEx</code>, <code>ROI</code>, dan <code>Payback</code> pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan seluruh keputusan proyek kepada tim TI tanpa melibatkan operator dan manajer gudang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Analisis Biaya (<code>CapEx/OpEx</code>), <code>TCO</code>, dan <em>ROI</em> Proyek</h2></summary>
<p><strong>Catatan:</strong> Menyusun proposal bisnis yang terukur dan dipercaya manajemen keuangan untuk menyetujui investasi.</p>
  <details>
  <summary><h3>A. Memecah Komponen Biaya Investasi (<code>CapEx</code>) Secara Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah memecah komponen biaya investasi (<code>capex</code>) secara lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan anggaran proyek tidak meleset akibat biaya tersembunyi (<em>hidden costs</em>).</p>
  <h4>Poin bahasan</h4><p>Anggaran proyek gudang pintar <strong>bukan hanya harga robot/derek!</strong> Komponen <code>CapEx</code> wajib mencakup: <strong>(1)</strong> Perangkat keras (<code>AGV/AMR/AS/RS/Rak/Charger</code>); <strong>(2)</strong> Lisensi &amp; integrasi perangkat lunak (<code>WMS/WCS/ERP API</code>); <strong>(3)</strong> Modifikasi sipil &amp; utilitas (<strong>lantai rata, <em>sprinkler</em>, panel listrik, <code>Wi-Fi</code> industri</strong>); <strong>(4)</strong> <em>Spare parts</em> kritis awal; <strong>(5)</strong> Pelatihan &amp; <em>commissioning</em>; dan <strong>(6)</strong> <em>Contingency</em> <strong><code>10–15%</code></strong>!</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan anggaran realistis: <strong>biaya integrasi perangkat lunak + modifikasi gedung sering mencapai <code>25–40%</code> dari total <code>CapEx</code>!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun daftar <em>Work Breakdown Structure (WBS)</em> lengkap bersama vendor dan tim fasilitas guna menutup semua celah <em>scope gap</em>. 2. Pisahkan antara biaya wajib tahap 1 dan biaya opsional ekspansi tahap 2 agar manajemen mudah meninjau prioritas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah proposal lupa menghitung biaya <strong><code>in-rack sprinkler</code> dan pembaruan lantai beton</strong> sehingga anggaran membengkak <strong><code>Rp2,8 miliar</code></strong> di tengah proyek! Pemeriksaan daftar <code>CapEx</code> menyeluruh mencegah kejutan tersebut. Latihan: mengapa <code>contingency 10–15%</code> wajib dianggarkan pada proyek otomasi pertama? Jawaban: menutup penyesuaian lapangan tak terduga seperti penguatan jaringan atau sensor tambahan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada struktur anggaran proyek intralogistik; akuntansi pajak/depresiasi rinci di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan perhitungan <code>OpEx</code> dan manfaat tahunan pada Bab 16B–16C.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasukkan harga brosur unit robot ke dalam proposal anggaran direksi.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Biaya Operasional (<code>OpEx</code>) dan <em>Total Cost of Ownership</em> (<code>TCO</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah menghitung biaya operasional (<code>opex</code>) dan <em>total cost of ownership</em> (<code>tco</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua penawaran vendor secara adil melampaui harga beli awal.</p>
  <h4>Poin bahasan</h4><p>Vendor dengan harga jual paling murah bisa jadi paling mahal dalam <code>10 tahun</code>! <strong><code>TCO</code></strong> menjumlahkan <strong><code>CapEx</code> awal + seluruh <code>OpEx</code> tahunan</strong> selama umur pakai (<code>7–10 tahun</code>): listrik pengisian daya/derek, kontrak <strong><code>SLA</code> perawatan</strong>, langganan lisensi <code>WMS</code> tahunan, penggantian baterai/roda berkala, dan gaji operator/teknisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus perbandingan adil: <strong><code>TCO_N = CapEx + Σ OpEx_tahunan</code> (untuk <code>N = 5</code> hingga <code>10 tahun</code>)</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mintakan proyeksi konsumsi listrik, jadwal ganti baterai/ban, serta biaya tahunan lisensi perangkat lunak dari setiap vendor kandidat. 2. Bandingkan nilai <strong><code>TCO</code></strong> dalam mata uang dan horizon waktu yang seragam (mis. <code>7 tahun</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem A lebih murah <strong><code>Rp1,2 miliar</code></strong> di awal, tetapi biaya <code>SLA</code> dan langganan <em>cloud</em> tahunannya <strong><code>Rp350 juta</code></strong> lebih tinggi — dalam <strong><code>5 tahun</code></strong>, <strong>Sistem B justru lebih hemat <code>Rp550 juta</code>!</strong> Latihan: komponen <code>OpEx</code> mana yang paling sering naik diam-diam di tahun ke-4 hingga ke-6? Jawaban: biaya <strong>penggantian baterai</strong> dan <strong>perpanjangan lisensi perangkat lunak tahunan</strong>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada analisis TCO perbandingan vendor; analisis <em>NPV/IRR</em> lanjutan dibahas di manajemen keuangan.</p>
  <h4>Keterkaitan</h4><p>Masukan bagi perhitungan <em>ROI</em> dan <em>Payback Period</em> Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Memilih vendor termurah hanya berdasarkan harga penawaran awal tanpa mengecek biaya tahunan.</p>
  </details>
  <details>
  <summary><h3>C. Mengkuantifikasi Manfaat dan <em>Payback Period</em> Konservatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah mengkuantifikasi manfaat dan <em>payback period</em> konservatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung balik modal secara jujur dari penghematan terukur tanpa melebih-lebihkan.</p>
  <h4>Poin bahasan</h4><p>Empat sumber penghematan utama yang mudah diuji bagian keuangan: <strong>(1) Penghematan tenaga kerja</strong> (shift malam/lembur); <strong>(2) Penghematan sewa/luas lahan</strong> (<code>AS/RS</code> vertikal); <strong>(3) Penghematan energi</strong> (<code>lights-out</code> / <code>cold storage</code>); dan <strong>(4) Penurunan biaya salah kirim, kerusakan barang, &amp; selisih stok</strong>. Gunakan angka konservatif agar proyek tetap menguntungkan walau realisasi <code>80%</code> dari target!</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus <strong><code>Simple Payback</code></strong>: <strong><code>Payback (tahun) = Total CapEx / Penghematan Bersih Tahunan</code></strong>; target industri umumnya <strong><code>2,5–4,5 tahun</code></strong>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kurangkan <em>OpEx</em> baru dari penghematan bruto tahunan untuk memperoleh <strong>Penghematan Bersih Tahunan</strong>. 2. Tampilkan skenario <strong><code>Konservatif</code>, <code>Moderat</code>, dan <code>Optimistis</code></strong> agar direksi percaya pada ketahanan asumsi bisnis Anda.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <strong><code>CapEx = Rp12 miliar</code></strong>, penghematan tenaga kerja + sewa gudang luar + salah kirim = <strong><code>Rp4,6 miliar/th</code></strong>, sementara <code>OpEx</code> baru = <strong><code>Rp1,0 miliar/th</code></strong>, maka penghematan bersih = <strong><code>Rp3,6 miliar/th</code></strong> → <strong><code>Payback = 12 / 3,6 = 3,33 tahun</code>!</strong> Latihan: mengapa manfaat &#x27;peningkatan citra perusahaan&#x27; tidak boleh dipakai untuk menghitung <em>payback</em>? Jawaban: sulit diukur dalam rupiah tunai sehingga menurunkan kredibilitas proposal di hadapan CFO.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan metode payback sederhana sebagai alat saring awal; proyek besar dapat ditambah NPV/IRR.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan justifikasi finansial ke tahapan pengadaan vendor Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan target penghematan 100% langsung di bulan pertama sejak alat dikirim.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Risiko Finansial: <em>Ramp-Up Curve</em> dan <em>Phased Investment</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah menilai risiko finansial: <em>ramp-up curve</em> dan <em>phased investment</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengantisipasi masa penyesuaian awal agar arus kas proyek tetap aman.</p>
  <h4>Poin bahasan</h4><p>Tidak ada gudang otomatis yang langsung mencapai <code>100%</code> kapasitas pada hari pertama <em>go-live</em>! Susun <strong><code>Ramp-Up Curve</code> realistis</strong>: bulan <code>1–2</code> kapasitas <strong><code>~60–75%</code></strong>, bulan <code>3–4</code> <strong><code>~85–90%</code></strong>, dan stabil <strong><code>100%</code></strong> pada bulan ke-6. Pertimbangkan <strong>investasi bertahap (<code>Phased Rollout</code>)</strong> untuk membagi risiko dan membuktikan nilai lebih cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip manajemen risiko kas: <strong>selalu anggarkan biaya tenaga kerja paralel (<em>hypercare</em>) selama <code>1–3 bulan</code> pertama!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jangan langsung melepas pekerja manual berpengalaman di hari pertama <em>go-live</em> sebelum sistem otomatis terbukti stabil <code>4–8 minggu</code>. 2. Terapkan <strong>pembayaran bertahap (<em>milestone payments</em>)</strong> terikat lulus uji <strong><code>FAT</code>, <code>SAT</code>, dan <code>Ramp-Up</code></strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Skema bayar <strong><code>30% DP — 30% FAT — 25% SAT — 15% pasca-stabilitas 60 hari</code></strong> menjaga komitmen vendor tetap tajam hingga target <em>throughput</em> benar tercapai di dunia nyata! Latihan: apa akibat langsung membayar lunas <code>100%</code> sebelum <code>SAT</code>? Jawaban: kehilangan daya tawar ketika masih terdapat banyak <em>bug</em> integrasi perangkat lunak.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada struktur milestone proyek; asuransi risiko konstruksi dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan finansial menuju eksekusi proyek Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh tim operator manual pada akhir pekan yang sama dengan tanggal go-live.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun <em>Executive Proposal</em> 1 Halaman untuk Direksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah menyusun <em>executive proposal</em> 1 halaman untuk direksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meringkas seluruh perhitungan teknik dan finansial menjadi keputusan jelas.</p>
  <h4>Poin bahasan</h4><p>Gunakan struktur <strong><code>4</code> kotak</strong>: <strong>(1) Masalah Bisnis Saat Ini</strong> (biaya sewa/tenaga kerja/<code>mis-pick</code>); <strong>(2) Solusi Arsitektur Terpilih</strong> (ringkas: <code>AGV + AS/RS + WMS</code>); <strong>(3) Ringkasan Angka (<code>CapEx</code>, <em>OpEx</em>, Penghematan Bersih, &amp; <code>Payback</code>)</strong>; dan <strong>(4) Jadwal &amp; Permintaan Persetujuan</strong> (<code>PoC</code> / Tahap 1). Taruh seluruh tabel teknis dan gambar <em>CAD</em> di lampiran terpisah!</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah presentasi: <strong>direksi butuh kejelasan keputusan &amp; risiko dalam <code>5 menit</code> pertama!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan perbandingan singkat <strong>Opsi &#x27;Tidak Melakukan Apa-Apa&#x27; (<em>Do Nothing</em>)</strong> vs <strong>Opsi Otomasi</strong> selama <code>5 tahun</code>. 2. Pastikan seluruh angka rupiah konsisten tepat antara ringkasan halaman 1 dan lampiran spreadsheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan satu halaman bertajuk <em>&#x27;CapEx Rp12 M, hemat bersih Rp3,6 M/th, payback 3,3 tahun, risiko dikendalikan lewat PoC + milestone payment&#x27;</em> langsung disetujui untuk masuk tahap tender resmi! Latihan: mengapa opsi <em>Do Nothing</em> penting ditampilkan? Jawaban: menunjukkan bahwa biaya menunda (sewa naik, salah kirim, lembur) juga menggerus keuntungan perusahaan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada struktur ringkasan eksekutif bisnis gudang pintar; template hukum kontrak berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi bisnis Bab 16 sebelum masuk ke eksekusi proyek dan <em>commissioning</em> Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan proposal tebal 80 halaman tanpa ringkasan finansial satu halaman di depan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Pengadaan, <em>Commissioning</em> (<code>FAT/SAT</code>), dan <em>Go-Live</em></h2></summary>
<p><strong>Catatan:</strong> Mengawal proyek dari pemilihan vendor hingga pengujian serah terima yang tahan uji puncak.</p>
  <details>
  <summary><h3>A. Menyusun <em>Request for Proposal</em> (<code>RFP</code>) Berbasis Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah menyusun <em>request for proposal</em> (<code>rfp</code>) berbasis kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis dokumen tender yang fokus pada target hasil, bukan memaksa satu merek.</p>
  <h4>Poin bahasan</h4><p><code>RFP</code> yang baik mencantumkan <strong>profil data nyata</strong> (SKU, bobot, dimensi palet, puncak pesanan/jam, gambar denah) serta <strong>target kinerja terukur (<code>throughput</code>, <code>accuracy</code>, <code>availability</code>)</strong>. Biarkan vendor mengajukan arsitektur terbaik mereka sehingga tim dapat membandingkan solusi kreatif secara objektif dan adil.</p>
  <h4>Definisi &amp; notasi</h4><p>Kewajiban dalam <code>RFP</code>: lampirkan <strong>data historis <code>12 bulan</code> yang sudah dibersihkan</strong> plus proyeksi pertumbuhan <code>5 tahun</code>! (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan bobot penilaian tender sebelum penawaran dibuka (mis. <code>40%</code> teknis &amp; keselamatan <code>ISO 3691-4</code>, <code>30%</code> <code>TCO</code>, <code>20%</code> rekam jejak/dukungan lokal, <code>10%</code> jadwal). 2. Minta minimal <code>2</code> referensi pelanggan aktif yang menggunakan sistem serupa di kondisi sejenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Menulis <code>RFP</code> berbasis data nyata memungkinkan satu vendor menawarkan <strong><code>Pallet Shuttle</code> yang <code>30%</code> lebih hemat</strong> daripada <code>Unit-Load</code> standar sambil tetap memenuhi target puncak <code>throughput</code>! Latihan: mengapa menyalin data puncak &#x27;kira-kira&#x27; ke <code>RFP</code> berbahaya? Jawaban: menghasilkan sistem yang kebesaran boros atau kekecilan macet.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konten teknis RFP intralogistik; prosedur lelang hukum korporat berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dasar tahapan uji penerimaan <em>FAT</em> dan <em>SAT</em> pada Bab 17B–17C.</p>
  <h4>Kesalahan umum</h4><p>Membeli sistem hanya dari satu vendor langganan tanpa menguji opsi teknologi pembanding.</p>
  </details>
  <details>
  <summary><h3>B. <em>Factory Acceptance Test</em> (<code>FAT</code>) di Pabrik Vendor</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah <em>factory acceptance test</em> (<code>fat</code>) di pabrik vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan cacat desain, sensor, dan perangkat lunak sebelum alat dikirim lintas kota/negara.</p>
  <h4>Poin bahasan</h4><p><strong><code>FAT</code></strong> dilakukan di fasilitas pembuat sebelum pengepakan dan pengiriman. Uji fungsi utama: <strong>dimensi mekanis, kecepatan angkut beban penuh, sensor keselamatan <code>ISO 3691-4</code>, antarmuka simulasi <code>WCS/WMS</code></strong>, serta kelengkapan dokumentasi. Perbaikan di pabrik vendor <strong><code>10×</code> lebih murah dan cepat</strong> daripada perbaikan di lantai gudang Anda!</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip emas proyek: <strong>jangan terbitkan izin kirim (<em>release to ship</em>) sebelum seluruh temuan kritis <code>FAT</code> berstatus <code>CLOSED</code>!</strong> (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kirimkan <code>checklist</code> skenario uji <code>FAT</code> minimal <code>2 minggu</code> sebelumnya agar vendor dapat mempersiapkan peralatan uji dan beban dummy. 2. Catat setiap cacat kecil (<em>punch list</em>) dengan penanggung jawab dan tenggat perbaikan sebelum pengiriman.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat <strong><code>FAT</code></strong> <code>stacker crane</code>, tim menemukan kabel <em>encoder</em> bergesekan ringan pada posisi puncak <code>22 m</code> dan <em>bug</em> pesan ganda di <code>WCS</code> — keduanya tuntas diperbaiki di bengkel vendor dalam <code>2 hari</code> tanpa menunda jadwal instalasi pabrik! Latihan: apa kerugian utama melewatkan <code>FAT</code> dengan alasan &#x27;hemat tiket perjalanan&#x27;? Jawaban: cacat besar baru ketahuan saat proyek sudah mepet tenggat produksi.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada prinsip uji FAT peralatan gudang; prosedur uji listrik pabrik vendor di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan langsung oleh uji lapangan <em>SAT</em> dan <em>stress test</em> pada Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui pengiriman alat meski daftar cacat FAT penting masih terbuka.</p>
  </details>
  <details>
  <summary><h3>C. <em>Site Acceptance Test</em> (<code>SAT</code>) dan <em>Stress Test</em> Beban Puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah <em>site acceptance test</em> (<code>sat</code>) dan <em>stress test</em> beban puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi kinerja penuh seluruh sistem terintegrasi di lokasi gudang sebenarnya.</p>
  <h4>Poin bahasan</h4><p><code>SAT</code> menguji sistem secara utuh di lingkungan asli: <strong>uji keselamatan jarak henti (<code>test piece</code>), uji akurasi <code>plumb</code> rak (<code>MH16.1</code>), uji putus jaringan (<code>fallback</code>), uji skenario <em>exception</strong></em>, serta <strong><code>Stress Test</code> berdurasi <code>4–8 jam</code></strong> pada <strong><code>100%</code> beban puncak</strong> dengan variasi pesanan nyata. Pastikan seluruh antarmuka <code>ERP ↔ WMS ↔ WCS</code> berjalan mulus tanpa <em>deadlock</em>!</p>
  <h4>Definisi &amp; notasi</h4><p>Standar lulus <code>SAT</code>: <strong>mencapai <code>≥ 100%</code> target <em>throughput</em> puncak + <code>availability ≥ 97%</code> tanpa intervensi manual tak wajar!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan minimal <code>50–100</code> palet/tote uji nyata dengan berat dan ukuran beragam (termasuk batas ekstrem min/max). 2. Dokumentasikan semua angka waktu siklus aktual, jumlah <em>no-read barcode</em>, serta waktu henti selama <em>stress test</em> sebagai dasar berita acara serah terima.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat <strong><code>stress test 6 jam</code></strong>, terungkap <code>no-read rate</code> <em>barcode</em> melonjak menjadi <code>4,2%</code> di konveyor cepat akibat posisi lampu sorot terlalu silau — memiringkan sudut kamera menyelesaikan masalah sebelum pelanggan nyata terdampak! Latihan: mengapa <code>SAT</code> wajib menguji skenario <em>error</em> (mis. palet miring atau Wi-Fi putus), bukan hanya kondisi mulus? Jawaban: keandalan nyata terlihat dari cara sistem pulih dengan aman saat gangguan terjadi.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada validasi operasional gudang; audit keselamatan legal lokal merujuk pihak berwenang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kelulusan SAT ke strategi <em>go-live</em> dan <em>hypercare</em> Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani berita acara serah terima hanya setelah melihat demo 5 palet berjalan lancar.</p>
  </details>
  <details>
  <summary><h3>D. Strategi <em>Go-Live</em>, <em>Hypercare</em>, dan <em>Change Management</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah strategi <em>go-live</em>, <em>hypercare</em>, dan <em>change management</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan transisi dari sistem manual ke otomatis berjalan tenang tanpa melumpuhkan pengiriman.</p>
  <h4>Poin bahasan</h4><p>Pilih strategi <em>go-live</em> sesuai risiko: <strong><code>Phased Go-Live</code></strong> (satu lorong atau satu kelompok SKU terlebih dahulu — <strong>paling aman!</strong>) dibanding <em>Big Bang</em> (pindah total semalam). Siapkan tim <strong><code>Hypercare</code></strong> (<code>vendor + TI + teknik + operasi</code>) berjaga penuh di lapangan selama <strong><code>2–4 minggu</code></strong>, adakan rapat evaluasi singkat <strong><code>15 menit</code> tiap pagi &amp; sore</strong>, dan dengarkan masukan operator!</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci keberhasilan transisi: <strong>operator yang merasa dilibatkan dan terlatih akan menjaga sistem otomatis jauh lebih baik!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan <strong><code>rollback plan</code></strong> yang jelas apabila gangguan fatal muncul pada <code>48 jam</code> pertama peluncuran. 2. Rayakan keberhasilan tonggak awal (<em>first 1.000 pallets</em>) bersama seluruh tim <em>shift</em> untuk membangun semangat positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik otomotif menjalankan <strong><code>phased go-live</code> per zona selama <code>3 minggu</code></strong> — pada minggu pertama hanya <code>30%</code> pesanan lewat <code>AS/RS</code> baru, lalu naik ke <code>70%</code>, dan <strong><code>100%</code> tanpa satu pun pengiriman terlambat!</strong> Latihan: mengapa rapat <em>stand-up</em> <code>15 menit</code> penting selama masa <em>hypercare</em>? Jawaban: menahan keluhan kecil operator agar langsung diperbaiki sebelum menumpuk menjadi krisis besar.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pelaksanaan transisi gudang; psikologi organisasi mendalam berada di bidang Psikologi.</p>
  <h4>Keterkaitan</h4><p>Ditutup dengan audit pasca-implementasi <em>PIR</em> pada Bab 17E.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh sistem gudang serentak di tengah minggu puncak penjualan akhir tahun.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Pasca-Implementasi (<em>Post-Implementation Review</em> / <code>PIR</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah evaluasi pasca-implementasi (<em>post-implementation review</em> / <code>pir</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil nyata terhadap janji proposal awal untuk perbaikan berkelanjutan.</p>
  <h4>Poin bahasan</h4><p>Enam bulan sesudah <em>go-live</em>, jalankan <strong><code>PIR</code></strong>: bandingkan <strong><code>throughput</code> aktual, akurasi stok, <code>availability</code>, konsumsi listrik, dan penghematan rupiah</strong> terhadap angka <strong><code>ROI</code></strong> yang dijanjikan di proposal Bab 16. Identifikasi fitur <code>WMS</code> yang belum dipakai maksimal dan susun daftar perbaikan kecil (<code>continuous improvement</code>) untuk tahun ke-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai belajar organisasi: <strong><code>PIR</code> objektif membantu proyek tahap berikutnya menjadi <code>20–30%</code> lebih cepat dan akurat!</strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan data operasional minimal <code>3 bulan</code> stabil (di luar masa <em>ramp-up</em>) sebagai pembanding adil. 2. Arsipkan dokumen <strong><code>Lessons Learned</code></strong> beserta nilai penghematan terverifikasi bagian keuangan ke dalam pengetahuan bersama perusahaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil <strong><code>PIR</code> <code>6 bulan</code></strong> menemukan fitur <code>dual-command interleaving</code> di <code>WCS</code> ternyata belum aktif pada lorong 4 — satu perubahan konfigurasi sederhana langsung menambah kapasitas <strong><code>+12%</code></strong>! Latihan: mengapa <code>PIR</code> harus melibatkan bagian keuangan selain tim teknik? Jawaban: memvalidasi apakah penghematan tunai benar tercatat pada laporan biaya operasional pabrik.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh siklus hidup proyek dari konsep hingga operasi stabil.</p>
  <h4>Keterkaitan</h4><p>Menghantar ke glosarium, <em>checklist</em> akhir, dan kuis refleksi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan evaluasi angka proposal segera setelah pita peresmian proyek selesai digunting.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Glosarium, <em>Checklist</em> Kesiapan, dan Peta Langkah Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Menyediakan ringkasan istilah baku, daftar cek proyek, serta panduan menuju buku lanjutan.</p>
  <details>
  <summary><h3>A. Glosarium Inti Gudang Pintar (Dwibahasa Baku)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah glosarium inti gudang pintar (dwibahasa baku).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyamakan istilah teknis lintas tim operasi, teknik, TI, dan manajemen.</p>
  <h4>Poin bahasan</h4><p>Istilah kunci: <strong><code>AGV</code></strong> (<em>Automated Guided Vehicle</em> — jalur tetap); <strong><code>AMR</code></strong> (<em>Autonomous Mobile Robot</em> — navigasi bebas <em>SLAM</em>); <strong><code>AS/RS</code></strong> (<em>Automated Storage and Retrieval System</em>); <strong><code>WMS</code></strong> (<em>Warehouse Management System</em>); <strong><code>WCS</code></strong> (<em>Warehouse Control System</em>); <strong><code>LPN</code></strong> (<em>License Plate Number</em>); <strong><code>FEFO/FIFO</code></strong> (aturan rotasi stok); <strong><code>GTP</code></strong> (<em>Goods-to-Person</em>); <strong><code>SC/DC</code></strong> (<em>Single/Dual Command</em>); <strong><code>COI</code></strong> (<em>Cube-per-Order Index</em>); <strong><code>VDA 5050</code></strong> (standar antarmuka multi-vendor robot); <strong><code>MTBF/MTTR</code></strong> (ukuran keandalan mesin).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan terminologi resmi: <strong><code>ISO 3691-4:2023</code></strong>, <strong><code>ANSI/ITSDF B56.5-2024</code></strong>, dan <strong><code>ANSI MH16.1-2023</code></strong> (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagikan glosarium ini pada hari pertama pelatihan <em>onboarding</em> tim proyek agar tidak terjadi salah paham istilah antara TI dan mekanik. 2. Pastikan seluruh istilah di <code>RFP</code>, <code>SOP</code>, dan laporan harian konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Keseragaman definisi <strong><code>SC</code> vs <code>DC</code></strong> dan <strong><code>WMS</code> vs <code>WCS</code></strong> mencegah kesalahpahaman ruang lingkup saat negosiasi kontrak vendor bernilai miliaran! Latihan: apa beda fungsi <strong><code>WMS</code></strong> dan <strong><code>WCS</code></strong>? Jawaban: <code>WMS</code> mengelola logika bisnis/lokasi stok &amp; <em>wave</em>; <code>WCS</code> mengatur eksekusi <em>real-time</em> perangkat keras (derek, konveyor, robot).</p>
  <h4>Batas Cakupan</h4><p>Menyajikan padanan istilah baku intralogistik Buku 68; kamus logistik transportasi luar ada di Buku 69.</p>
  <h4>Keterkaitan</h4><p>Acuan cepat pembaca seluruh bab Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah AGV dan AMR tanpa menjelaskan perbedaan perilaku rintangannya.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa 10 Poin Sebelum Menyetujui Proyek Otomasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah daftar periksa 10 poin sebelum menyetujui proyek otomasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Saringan cepat akhir agar seluruh prasyarat teknis, K3, dan bisnis sudah terpenuhi.</p>
  <h4>Poin bahasan</h4><p>Periksa <strong>10 poin wajib</strong>: <strong>(1)</strong> Proses manual sudah dirapikan (<em>Lean first</em>); <strong>(2)</strong> <em>Master data</em> dimensi/berat SKU <code>≥ 99%</code> akurat; <strong>(3)</strong> Survei kerataan lantai &amp; <em>heatmap</em> <code>Wi-Fi</code> lulus; <strong>(4)</strong> Target beban puncak (<em>peak hour</em>) dihitung &amp; divalidasi simulasi; <strong>(5)</strong> Kepatuhan <strong><code>ISO 3691-4:2023</code></strong> &amp; celah aman <code>≥ 0,5 m</code> terverifikasi; <strong>(6)</strong> Desain rak &amp; plakat beban patuh <strong><code>ANSI MH16.1-2023</code></strong>; <strong>(7)</strong> Jaringan <code>OT</code> disegmentasi + <code>fallback</code> siap; <strong>(8)</strong> <em>Spare parts</em> kritis &amp; <code>SLA</code> tertulis jelas; <strong>(9)</strong> <em>CapEx/OpEx/Payback</em> konservatif disetujui; dan <strong>(10)</strong> Rencana <em>FAT/SAT/Phased Go-Live</em> disepakati.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip kendali mutu: <strong>satu poin kritis belum terverifikasi = tahan izin <em>go-live</em>!</strong> (ANSI MH16.1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan daftar periksa ini pada rapat <em>Stage-Gate Review</em> sebelum menandatangani kontrak pengadaan maupun izin pengiriman <code>FAT</code>. 2. Simpan bukti verifikasi setiap poin di dalam folder arsip proyek resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mendeteksi <strong>poin (3) (<em>dead spot Wi-Fi</em>)</strong> dan <strong>poin (6) (plakat beban rak)</strong> sejak tahap tinjauan menyelamatkan berminggu-minggu keterlambatan di masa <em>commissioning</em>! Latihan: poin mana yang menjadi penyebab paling sering selisih data saat <code>AS/RS</code> mulai beroperasi? Jawaban: <strong>poin (2) — akurasi <em>master data</em> dimensi dan berat SKU</strong>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada saringan kesiapan pra-tender dan pra-go-live Buku 68; audit sertifikasi K3 hukum dilakukan terpisah.</p>
  <h4>Keterkaitan</h4><p>Penutup praktis bagi manajer proyek intralogistik.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan <em>go-live</em> meski daftar cacat keselamatan masih menyisakan poin terbuka.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan Pembelajaran Strategis dari Buku 68</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah ringkasan pembelajaran strategis dari buku 68.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikat tiga pelajaran terpenting untuk diterapkan langsung pada proyek gudang nyata.</p>
  <h4>Poin bahasan</h4><p>Tiga prinsip inti: <strong>(1) Pilih teknologi mengikuti profil SKU dan aliran</strong> — bukan tren brosur (<code>AGV</code> vs <code>AMR</code>, <code>Unit-Load</code> vs <code>Multi-Shuttle</code> vs <code>VLM</code>); <strong>(2) Keselamatan (<code>ISO 3691-4</code>, <code>ANSI MH16.1</code>) dan <em>master data</em> bersih adalah fondasi wajib</strong> yang tak boleh dikompromikan; <strong>(3) Sukses proyek ditentukan oleh integrasi <code>WMS–WCS</code>, <em>fallback</em>, dan kesiapan manusia</strong>, bukan sekadar perangkat keras.</p>
  <h4>Definisi &amp; notasi</h4><p>Esensi buku: <strong><code>(Proses Rapi × Data Bersih × Teknologi Tepat) + Disiplin K3 = Gudang Pintar Ber-ROI Tinggi!</code></strong> (Tompkins et al., 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai setiap rencana perbaikan dari pengukuran <em>baseline</em> <code>KPI</code> nyata dan analisis <em>bottleneck</em> terbesar. 2. Terapkan tahapan kecil terukur (<em>pilot</em> / <code>Phased Go-Live</code>) untuk memvalidasi manfaat sebelum perluasan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Organisasi yang menerapkan ketiga prinsip tersebut meraih penghematan ruang, peningkatan akurasi pesanan, serta pemulihan modal stabil dalam <code>2,5–4 tahun</code>! Latihan: langkah pertama paling bernilai yang dapat Anda kerjakan minggu ini tanpa membeli robot? Jawaban: <strong>membersihkan <em>master data</em> dimensi/berat SKU dan menerapkan <code>ABC slotting</code> + <code>cycle counting</code>!</strong></p>
  <h4>Batas Cakupan</h4><p>Merangkum tiga prinsip strategis Buku 68 tanpa menambahkan rumus atau standar baru.</p>
  <h4>Keterkaitan</h4><p>Sintesis akhir substansi Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Membeli perangkat keras terlebih dahulu baru memikirkan cara kerja dan perawatannya.</p>
  </details>
  <details>
  <summary><h3>D. Roadmap Langkah Berikutnya: Buku 66, 67, dan 69</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah roadmap langkah berikutnya: buku 66, 67, dan 69.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membimbing pembaca melengkapi kompetensi menyeluruh rantai produksi dan logistik pabrik.</p>
  <h4>Poin bahasan</h4><p>Dalam cabang <em>Sistem Produksi dan Penanganan Material</em>, <strong>Buku 68</strong> terhubung erat dengan tiga buku pendamping: <strong>(1) Buku 66 (<code>Konveyor dan Sistem Transportasi Internal</code>)</strong> untuk rekayasa mekanis jalur penghubung <code>AS/RS</code>; <strong>(2) Buku 67 (<code>K3 dan Ergonomi Industri</code>)</strong> untuk pendalaman analisis risiko dan ergonomi kerja; dan <strong>(3) Buku 69 (<code>Palet ke Pengiriman: Kemasan dan Logistik Industri</code>)</strong> untuk mengawal produk keluar dari <em>dock</em> hingga pelanggan akhir!</p>
  <h4>Definisi &amp; notasi</h4><p>Peta seri cabang: <strong>Konveyor (<code>Buku 66</code>)</strong> ↔ <strong>Gudang Pintar (<code>Buku 68</code>)</strong> ↔ <strong>Kemasan &amp; Logistik (<code>Buku 69</code>)</strong> | <strong>K3 (<code>Buku 67</code>)</strong> (ISO 3691-4, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lanjutkan ke <strong>Buku 69</strong> bila tantangan terbesar fasilitas Anda berada pada <em>palletizing</em>, <em>wrapping</em>, dan keamanan muat truk. 2. Rujuk <strong>Buku 66</strong> saat perlu merancang spesifikasi teknis konveyor rol penghubung antar-mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Memahami ketiga buku tersebut memberi Anda pandangan utuh <strong>dari ujung lini produksi hingga truk pengiriman keluar!</strong> Latihan: kapan tim gudang pintar perlu kembali membuka <strong>Buku 67</strong>? Jawaban: saat menyusun <code>JSA</code>, ergonomi <em>lifting</em> beban berat, atau kajian K3 bekerja di ketinggian.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada peta seri cabang Sistem Produksi dan Penanganan Material.</p>
  <h4>Keterkaitan</h4><p>Transisi mulus ke buku berikutnya di Tab 02.</p>
  <h4>Kesalahan umum</h4><p>Menganggap proyek gudang pintar terputus dari rekayasa kemasan dan transportasi luar.</p>
  </details>
  <details>
  <summary><h3>E. Kuis Refleksi Akhir 5 Pertanyaan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini ialah kuis refleksi akhir 5 pertanyaan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji pemahaman menyeluruh konsep AGV, AS/RS, WMS, dan keselamatan secara mandiri.</p>
  <h4>Poin bahasan</h4><p><strong>5 Pertanyaan:</strong> <strong>(1)</strong> Sebutkan perbedaan utama perilaku rintangan antara <code>AGV</code> jalur tetap dan <code>AMR</code> berbasis <code>SLAM</code>! <strong>(2)</strong> Apa batas celah aman samping (<em>clearance</em>) pekerja terhadap robot sesuai <code>ISO 3691-4:2023</code>? <strong>(3)</strong> Mengapa <code>Dual-Command</code> (<code>DC</code>) mampu menaikkan <em>throughput</em> <code>AS/RS</code> <code>30–40%</code> dibanding <code>Single-Command</code>? <strong>(4)</strong> Apa perbedaan aturan rotasi <strong><code>FEFO</code></strong> dibanding <strong><code>FIFO</code></strong>? <strong>(5)</strong> Apa kepanjangan <code>FAT</code> dan <code>SAT</code>, serta mana yang harus lulus <em>sebelum</em> barang dikirim?</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ketuntasan: <strong>jawab tepat <code>5/5</code> dalam <code>&lt; 3 menit</code></strong> tanpa membuka ulang bab sebelumnya! (ANSI/ITSDF B56.5, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis jawaban singkat Anda di catatan lalu periksa kecocokannya dengan kunci jawaban di bawah. 2. Tinjau ulang bab terkait bila terdapat satu jawaban yang masih ragu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Kunci Jawaban Ringkas:</strong> <strong>(1)</strong> <code>AGV</code> berhenti menunggu rintangan di jalur tetap disingkirkan, sedangkan <code>AMR</code> memetakan ulang dan memutar menghindarinya secara otonom; <strong>(2)</strong> <strong><code>≥ 0,5 m</code></strong>; <strong>(3)</strong> <code>DC</code> menggabungkan 1 tugas simpan dan 1 tugas ambil dalam satu siklus sehingga memangkas separuh perjalanan kosong; <strong>(4)</strong> <code>FEFO</code> mengeluarkan barang ber-<strong>tanggal kedaluwarsa terdekat</strong> terlebih dahulu (bukan yang pertama masuk seperti <code>FIFO</code>); <strong>(5)</strong> <em>Factory Acceptance Test</em> (<code>FAT</code> — wajib lulus <strong>sebelum kirim!</strong>) dan <em>Site Acceptance Test</em> (<code>SAT</code> — uji terintegrasi di lokasi gudang).</p>
  <h4>Batas Cakupan</h4><p>Mencakup lima pertanyaan evaluasi mandiri lintas bab Buku 68.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Blueprint Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan evaluasi akhir sebelum menyusun dokumen spesifikasi proyek perdana.</p>
  </details>
</details>

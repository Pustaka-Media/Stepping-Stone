<h1>Studi Kasus Operasi Pabrik: Otomotif, Elektronik, dan Mebel</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 06. Teknik Produksi dan Manufaktur | Rumpun Manajemen Operasi Manufaktur | Blueprint Buku 09.md</p>
<p><strong>Batas Cakupan:</strong> Studi kasus terintegrasi: lini perakitan otomotif (takt, balancing, kanban); pabrik elektronik (batch, SMT sekilas — peralatan milik bidang 04 KELISTRIKAN); pabrik mebel (jobbing/batch, customization); perbandingan alur, biaya, dan metrik; lessons learned. Studi kasus satu pabrik otomotif dari hulu ke hilir ada di Buku 72; arsitektur kendaraan di Buku 73; di sini perbandingan lintas industri. TIDAK membahas detail teknologi SMT dan elektronik (milik bidang 04 KELISTRIKAN), tidak membahas desain produk masing-masing kasus (milik rumpun Metodologi Perancangan Produk), dan tidak membahas strategi pemasaran (di luar cakupan seri ini).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Groover, M. P. (2019). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (5th ed.). Pearson Education, ISBN <code>978-0-13-460546-3</code> (klasifikasi tata letak, <em>line balancing</em>, RPW, kapasitas, dan metrik manufaktur).</li>
  <li><strong>[S2]</strong> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press, ISBN <code>978-1-57766-739-1</code> (Hukum Little, WIP, CONWIP, EOQ/EPQ, dan aturan penjadwalan EDD).</li>
  <li><strong>[S3]</strong> Liker, J. K. (2021). <em>The Toyota Way: 14 Management Principles from the World's Greatest Manufacturer</em> (2nd ed.). McGraw-Hill, ISBN <code>978-1-260-46851-9</code> (prinsip TPS: <em>takt time</em>, <em>heijunka</em>, <em>kanban</em>, <em>water spider</em>, <em>Andon</em>, <em>Yamazumi</em>, dan <em>poka-yoke</em>).</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Perbandingan Tiga Tipologi Operasi Pabrik</h2></summary>
<p><strong>Catatan:</strong> Memetakan perbedaan dasar produksi massal otomotif, batch elektronik, dan jobbing mebel.</p>
  <details>
  <summary><h3>A. Spektrum Volume–Varietas dalam Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan otomotif, elektronik, dan mebel pada matriks proses–produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio volume terhadap jumlah SKU untuk membedakan tipologi pabrik [S1, Bab 1].</p>
  <h4>Poin bahasan</h4>
  <p>Operasi pabrik ditentukan oleh keseimbangan <strong>volume produksi</strong> dan <strong>varietas produk</strong>: otomotif bervolume tinggi bervarietas sedang (<em>flow line</em>), elektronik bervolume menengah-tinggi dalam <em>batch</em> cepat, dan mebel bervarietas tinggi bervolume kecil (<em>job shop/batch</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata volume per SKU $= Q_{\text{total}} / N_{\text{SKU}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total unit/bulan. 2. Bagi dengan jumlah varian aktif. 3. Cocokkan ke tata letak lini/sel/bengkel [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Otomotif: 12.000 unit / 4 varian = 3.000 unit/SKU; Elektronik: 50.000 unit / 25 varian = 2.000 unit/SKU; Mebel: 600 unit / 60 varian = 10 unit/SKU [S1]. Latihan: hitung volume rata-rata per SKU bila pabrik menghasilkan 4.500 unit untuk 15 varian (jawaban: 300 unit/SKU).</p>
  <h4>Batas Cakupan</h4>
  <p>Studi perbandingan lintas industri, bukan pembahasan detail satu pabrik otomotif hulu-hilir (Buku 72).</p>
  <h4>Keterkaitan</h4>
  <p>Pondasi perbandingan seluruh Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan sistem <em>moving conveyor</em> otomotif pada bengkel mebel pesanan khusus.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik Tata Letak Lini, Sel, dan Job Shop</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tipe aliran barang dengan pola penataan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi jarak angkut antar-tata letak sederhana [S1, Bab 15].</p>
  <h4>Poin bahasan</h4>
  <p>Tata letak <strong>product layout</strong> (otomotif) meminimalkan jarak tempuh dan WIP; <strong>process/functional layout</strong> (mebel) memberi fleksibilitas tinggi untuk rute berbeda-beda; <strong>hybrid/batch line</strong> (elektronik) menyeimbangkan kecepatan dan <em>changeover</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan jarak $= (D_{\text{lama}} - D_{\text{baru}}) / D_{\text{lama}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar diagram <em>spaghetti</em> aliran material. 2. Jumlahkan panjang lintasan. 3. Bandingkan sebelum dan sesudah penataan ulang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menata ulang rute mebel dari 120 m menjadi 72 m memangkas jarak tempuh sebesar $(120-72)/120 = 40\%$ [S1]. Latihan: bila jarak turun dari 80 m ke 56 m, berapa persen penghematannya? (jawaban: $30\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain arsitektur produk masing-masing industri berada di rumpun Perancangan Produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang analisis WIP Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Meniru tata letak lurus tanpa mempertimbangkan arah arus keluar-masuk material.</p>
  </details>
  <details>
  <summary><h3>C. Pengenalan Tiga Pabrik Kasus (Baseline Data)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan parameter numerik seragam untuk pabrik otomotif, elektronik, dan mebel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total jam kerja tersedia per bulan dari ketiga pabrik kasus [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kasus A (<strong>Otomotif</strong>): 2 shift × 450 menit × 20 hari = 18.000 menit/bulan. Kasus B (<strong>Elektronik</strong>): 2 shift × 450 menit × 22 hari = 19.800 menit/bulan. Kasus C (<strong>Mebel</strong>): 1 shift × 450 menit × 22 hari = 9.900 menit/bulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{tersedia}} = N_{\text{shift}} \times t_{\text{menit/shift}} \times N_{\text{hari}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangkan jam istirahat resmi dari jam shift. 2. Kalikan jumlah shift dan hari kerja bulan berjalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik otomotif memiliki waktu bersih $2 \times 450 \times 20 = 18.000$ menit/bulan ($300$ jam) [S1]. Latihan: hitung waktu tersedia pabrik mebel bila ditambah menjadi 2 shift × 450 menit × 20 hari (jawaban: $18.000$ menit/bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka kasus bersifat simulasi rekayasa lintas industri yang representatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan hitungan Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jam kotor 8 jam (480 menit) tanpa mengeluarkan istirahat 30 menit.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Lead Time dan Respons Permintaan (MTS vs MTO)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan produksi untuk stok (<em>Make-to-Stock</em>) dan produksi pesanan (<em>Make-to-Order</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio <em>lead time</em> produksi terhadap waktu tunggu pelanggan [S2, Bab 7].</p>
  <h4>Poin bahasan</h4>
  <p>Otomotif dan elektronik konsumen umumnya bertumpu pada <em>Make-to-Stock/Assemble-to-Order</em> (respons cepat); mebel kustom adalah <em>Make-to-Order</em> (pelanggan menunggu perakitan setelah memesan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio daya saing $= T_{\text{produksi}} / T_{\text{toleransi\_pelanggan}}$ (sehat $&lt; 1{,}0$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat waktu dari pesanan turun hingga barang dikirim. 2. Bandingkan dengan janji pengiriman pasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mebel kustom punya waktu produksi 12 hari dibanding janji pasar 15 hari (rasio $0{,}80 &lt; 1{,}0$) [S2]. Latihan: jika waktu produksi 18 hari dan janji 15 hari, hitung rasionya (jawaban: $1{,}20$; terlambat 3 hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pemasaran atau penetapan harga jual.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 7 tentang <em>customization</em> mebel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa strategi <em>Make-to-Stock</em> penuh pada produk mebel berwarna kustom.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Struktur Biaya Produksi (Tenaga Kerja vs Mesin)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan komponen biaya dominan di ketiga industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase porsi tenaga kerja, material, dan overhead mesin [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada <strong>otomotif</strong> &amp; <strong>elektronik</strong>, depresiasi lini otomatis dan material komponen sangat dominan; pada <strong>mebel</strong>, tenaga kerja terampil dan bahan kayu solid menyumbang porsi jauh lebih besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi biaya $= C_{\text{komponen}} / C_{\text{total}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan biaya material langsung, tenaga kerja langsung, dan overhead mesin. 2. Bandingkan persentasenya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya unit mebel Rp 1.000.000 terdiri dari kayu Rp 500 rb ($50\%$), tenaga kerja Rp 300 rb ($30\%$), dan overhead Rp 200 rb ($20\%$), total $= 100\%$ [S1]. Latihan: hitung porsi overhead bila biaya total Rp 2.000.000 dan material Rp 1.200.000 serta tenaga kerja Rp 500.000 (jawaban: Rp 300 rb $= 15\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan buku akuntansi biaya perusahaan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan Bab 11 tentang perbandingan biaya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai efisiensi pabrik padat karya hanya dari jam mesin otomatis.</p>
  </details>
  <details>
  <summary><h3>F. Navigasi Buku 09 terhadap Buku 03, 10, 72, dan 73</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan lintas buku di cabang Teknik Produksi dan Manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih buku tetangga yang tepat untuk pendalaman spesifik.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 09 membandingkan <strong>operasi lintas 3 industri</strong>; teori <em>lean</em> dasar ada di Buku 03; <em>kaizen &amp; gemba</em> di Buku 10; studi kasus satu pabrik otomotif hulu-hilir di Buku 72; arsitektur kendaraan di Buku 73.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi seri: 5 buku saling melengkapi ($20\%$ porsi masing-masing).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami perbedaan aliran lintas industri di Buku 09. 2. Perdalam alat spesifik di buku rujukan terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 18 bab Buku 09, 3 bab membahas otomotif, 3 bab elektronik, 3 bab mebel, dan 9 bab perbandingan terpadu ($9/18 = 50\%$ sintesis lintas industri) [S1]. Latihan: jika porsi otomotif adalah 3 dari 18 bab, berapa persen cakupannya? (jawaban: $16{,}7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknologi perangkat SMT detail (Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan arsitektur seri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari gambar detail komponen mesin mobil di dalam buku manajemen operasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kasus Otomotif — Takt Time dan Desain Lini Perakitan</h2></summary>
<p><strong>Catatan:</strong> Menghitung ritme produksi yang mengikuti permintaan pasar pada lini perakitan kendaraan.</p>
  <details>
  <summary><h3>A. Menghitung Takt Time Lini Perakitan Otomotif</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan kecepatan produksi dengan permintaan harian pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>takt time</em> dalam menit dan detik per unit kendaraan [S3, Bab 8].</p>
  <h4>Poin bahasan</h4>
  <p><em>Takt time</em> adalah detak jantung lini perakitan otomotif (TPS): membagi waktu kerja bersih tersedia dengan permintaan pelanggan pada periode yang sama [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Takt Time} = T_{\text{bersih}} / D_{\text{permintaan}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan satuan waktu bersih dan permintaan berada pada shift/hari yang sama. 2. Bagi keduanya untuk memperoleh detik/unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu tersedia 2 shift $= 900$ menit ($54.000$ detik/hari) untuk permintaan $600$ unit/hari $\to \text{Takt Time} = 54.000/600 = 90$ detik/unit [S3]. Latihan: hitung <em>takt time</em> untuk permintaan $450$ unit/hari pada waktu bersih $54.000$ detik (jawaban: $120$ detik/unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pembahasan mekanika sabuk konveyor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan penyeimbangan lini Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan <em>takt time</em> (permintaan) dengan <em>cycle time</em> (kecepatan aktual mesin).</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan Cycle Time Aktual terhadap Takt Time</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi stasiun <em>bottleneck</em> yang menghambat target pengiriman harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi stasiun lambat dan menghitung defisit output harian [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Stasiun dengan <em>cycle time</em> (CT) melebihi <em>takt time</em> pasti menciptakan penumpukan antrean dan kekurangan unit di akhir shift.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Output maks $= T_{\text{bersih}} / \text{CT}_{\text{bottleneck}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur CT tiap stasiun dengan <em>stopwatch</em> (minimal 10 siklus). 2. Bandingkan nilai tertinggi terhadap <em>takt time</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila <em>takt time</em> $90$ detik namun stasiun pasang jok butuh $100$ detik, output maks $= 54.000/100 = 540$ unit/hari (defisit $60$ unit atau $-10\%$) [S1]. Latihan: hitung output maks bila CT <em>bottleneck</em> diturunkan menjadi $90$ detik (jawaban: $600$ unit/hari; nol defisit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi diskrit perangkat lunak Arena.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar <em>line balancing</em> Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur hanya rata-rata seluruh stasiun tanpa menyoroti stasiun paling lambat.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Jumlah Stasiun Kerja Teoritis Minimum</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah minimum operator/stasiun untuk memenuhi permintaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $N_{\min}$ dari total isi kerja kendaraan [S1, Bab 15].</p>
  <h4>Poin bahasan</h4>
  <p>Total isi kerja perakitan ($T_{\text{wc}}$) dibagi <em>takt time</em> menghasilkan batas bawah teoritis jumlah stasiun kerja yang dibutuhkan lini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\min} = \lceil T_{\text{wc}} / \text{TT} \rceil$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan waktu seluruh elemen kerja. 2. Bagi dengan <em>takt time</em>. 3. Bulatkan ke atas ke bilangan bulat terdekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Total isi kerja $1.620$ detik dengan <em>takt time</em> $90$ detik $\to N_{\min} = 1.620/90 = 18$ stasiun [S1]. Latihan: hitung $N_{\min}$ bila total isi kerja $1.250$ detik dan <em>takt time</em> $100$ detik (jawaban: $\lceil 12{,}5 \rceil = 13$ stasiun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup <em>ergonomic reach analysis</em> rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Input langsung <em>line balancing</em> Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pembulatan ke bawah yang membuat lini pasti gagal memenuhi target.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Lini dan Balance Delay (Rugian Ketidakseimbangan)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa merata pembagian beban kerja antar-operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi lini dan <em>balance delay</em> persen [S1, Bab 15].</p>
  <h4>Poin bahasan</h4>
  <p>Ketidakseimbangan membuat beberapa operator terlalu sibuk sementara lainnya menganggur menunggu <em>takt time</em> selesai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E = T_{\text{wc}} / (N \times \text{CT}_{\max}) \times 100\%$; $\text{BD} = 100\% - E$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan jumlah stasiun aktual dengan CT stasiun terlama. 2. Bagi total isi kerja dengan hasil tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $T_{\text{wc}} = 1.620$ s, $N = 20$ stasiun, dan $\text{CT}_{\max} = 90$ s: $E = 1.620/(20\times 90) = 90\%$ dan $\text{BD} = 10\%$ [S1]. Latihan: hitung $E$ dan BD jika $T_{\text{wc}} = 1.440$ s, $N = 18$, $\text{CT}_{\max} = 100$ s (jawaban: $E = 80\%$; $\text{BD} = 20\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Target industri otomotif matang umumnya $E \ge 85\text{–}90\%$.</p>
  <h4>Keterkaitan</h4>
  <p>Alat ukur keberhasilan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai operator yang menganggur sebagai pemalas padahal tugasnya tidak seimbang.</p>
  </details>
  <details>
  <summary><h3>E. Menghadapi Mixed-Model Line (Varian Sedan vs SUV)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan beban ketika dua tipe berbeda mengalir pada satu konveyor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>takt time</em> rata-rata tertimbang pada lini campuran [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Menempatkan 5 SUV berwaktu kerja panjang berurutan memicu kelelahan; sistem <strong>heijunka</strong> (<em>leveling</em>) menyelingi varian secara merata (`Sedan-SUV-Sedan-SUV`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{TT}_{\text{rata}} = T_{\text{bersih}} / \sum D_i$; urutan selang-seling mengikuti rasio varian [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung proporsi harian tiap model. 2. Susun pola siklus berulang terpendek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Permintaan 400 Sedan + 200 SUV = 600 unit (rasio 2:1) disusun berulang `S-S-V` sebanyak 200 siklus/hari [S3]. Latihan: bagaimana pola siklus berulang terpendek untuk 300 Tipe A dan 150 Tipe B? (jawaban: `A-A-B` sebanyak 150 siklus/hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan algoritma penjadwalan kombinatorial lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan <em>takt</em> ke pasokan <em>kanban</em> Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan seluruh model berat di pagi hari hingga membuat operator kehabisan waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kasus Otomotif — Penyeimbangan Lini (Line Balancing)</h2></summary>
<p><strong>Catatan:</strong> Merelokasi elemen kerja antar-stasiun untuk menghilangkan <em>bottleneck</em> dan memangkas waktu menganggur.</p>
  <details>
  <summary><h3>A. Diagram Presedensi dan Batas Urutan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Memastikan elemen kerja tidak dipindahkan mendahului prasyarat fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah stasiun minimum setelah aturan urutan diterapkan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Anda tidak dapat mengencangkan mur roda sebelum roda terpasang. <strong>Diagram presedensi</strong> mencegah penugasan elemen kerja melanggar urutan perakitan fisik [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelayakan = seluruh busur dependensi mengarah maju ($S_{\text{pre}} \le S_{\text{post}}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua elemen kerja dan pendahulunya. 2. Gambar graf berarah dari kiri ke kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila 12 elemen kerja memiliki 4 pasang prasyarat wajib yang tidak boleh dipisah, efisiensi teoritis turun dari $95\%$ menjadi $88\%$ ($-7$ poin persen) [S1]. Latihan: jika 10 dari 12 elemen dapat dipindah bebas, berapa persen fleksibilitas elemennya? (jawaban: $83{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak CAD perakitan 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penyeimbangan Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan langkah kerja hanya berdasarkan angka detik tanpa mengecek syarat fisik.</p>
  </details>
  <details>
  <summary><h3>B. Metode Ranked Positional Weight (RPW) Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memilih elemen kerja berprioritas terbesar untuk masuk ke stasiun lebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bobot RPW sebuah elemen kerja beserta pengikutnya [S1, Bab 15].</p>
  <h4>Poin bahasan</h4>
  <p>Metode RPW memberi prioritas tertinggi pada tugas yang memiliki durasi diri sendiri ditambah seluruh tugas pengikut yang paling panjang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{RPW}_i = t_i + \sum t_{\text{pengikut}(i)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung RPW tiap elemen. 2. Urutkan dari terbesar. 3. Masukkan ke stasiun selama sisa waktu $\ge t_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Elemen A ($30$ s) diikuti B ($20$ s) dan C ($25$ s) memiliki $\text{RPW}_A = 30+20+25 = 75$ s [S1]. Latihan: hitung RPW untuk elemen D ($15$ s) yang diikuti E ($30$ s) dan F ($10$ s) (jawaban: $55$ s).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan optimasi matematis <em>integer programming</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Teknik praktis perencana lini.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi stasiun hanya dengan tugas-tugas kecil dulu sehingga tugas besar tersisa di ujung.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Dampak Penyeimbangan Terhadap Jumlah Operator</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghematan tenaga kerja setelah menggabung stasiun berbeban ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan biaya tenaga kerja tahunan pasca-<em>balancing</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika dua stasiun masing-masing hanya terisi $45\%$ dari <em>takt time</em>, keduanya dapat digabung menjadi satu stasiun terisi $90\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{tahun}} = \Delta N_{\text{op}} \times C_{\text{gaji/bln}} \times 12$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah stasiun sebelum dan sesudah. 2. Kalikan selisihnya dengan biaya tenaga kerja tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Merampingkan lini dari 20 ke 18 operator (2 shift $= 4$ operator dialokasikan ke lini baru) @Rp 5 jt/bln menghemat $4 \times 5 \times 12 = \text{Rp } 240$ jt/tahun [S1]. Latihan: hitung nilai realokasi untuk 3 operator @Rp 6 jt/bln selama setahun (jawaban: Rp 216 jt/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada produktivitas dan realokasi, bukan PHK.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai finansial langsung <em>line balancing</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan target lini tanpa menyeimbangkan ulang beban kerja.</p>
  </details>
  <details>
  <summary><h3>D. Standard Work Combination Sheet (Waktu Jalan vs Kerja)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan waktu nilai tambah dari waktu berjalan operator mengambil baut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi waktu berjalan (<em>walk time</em>) terhadap siklus total [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Dalam sel atau lini otomotif, waktu berjalan 10 detik per siklus terlihat kecil namun membuang jam kerja besar sepanjang tahun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi jalan $= t_{\text{jalan}} / \text{CT} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam terpisah waktu kerja manual, mesin, dan jalan. 2. Dekatkan rak baut (<em>point-of-use</em>) ke tangan operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari siklus 90 detik, operator berjalan 18 detik ($20\%$). Memangkas jalan menjadi 6 detik menghemat 12 detik/unit ($13{,}3\%$ kapasitas) [S3]. Latihan: bila 600 unit/hari, berapa menit/hari dihemat dari pemangkasan 12 detik/unit? (jawaban: $120$ menit/hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Ergonomi fisik penuh merujuk rumpun K3 &amp; Ergonomi.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke <em>Kaizen</em> Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan seluruh waktu jalan sebagai bagian normal tanpa dicatat terpisah.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Sebelum dan Sesudah Balancing (Yamazumi Chart)</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan tumpukan balok waktu per stasiun terhadap garis horizontal <em>takt time</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah seluruh balok stasiun berada di bawah garis <em>takt</em> [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Grafik <strong>Yamazumi</strong> memperlihatkan seketika stasiun mana yang melampaui <em>takt time</em> dan berapa besar pemborosan (<em>muda</em>) di tiap stasiun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Utilisasi stasiun $U_j = \text{CT}_j / \text{TT} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tumpuk waktu nilai tambah (hijau) dan non-nilai tambah (merah). 2. Gambar garis <em>takt time</em>. 3. Geser elemen kerja sampai rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Stasiun 1 ($84/90 = 93{,}3\%$), Stasiun 2 ($86/90 = 95{,}6\%$), Stasiun 3 ($82/90 = 91{,}1\%$) — rata-rata utilisasi $93{,}3\%$ [S3]. Latihan: hitung utilisasi stasiun berbeban 72 detik pada <em>takt</em> 90 detik (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain <em>software</em> grafik.</p>
  <h4>Keterkaitan</h4>
  <p>Standar visualisasi ruang kerja otomotif.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan <em>Yamazumi</em> hanya sekali setahun padahal bauran model berubah tiap bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kasus Otomotif — Sistem Kanban dan Aliran Material</h2></summary>
<p><strong>Catatan:</strong> Mengatur pasokan suku cadang ke tepi lini perakitan menggunakan sinyal tarik (<em>pull system</em>).</p>
  <details>
  <summary><h3>A. Menghitung Jumlah Kartu Kanban dengan Formula Standar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan stok minimum terkendali antara gudang <em>supermarket</em> dan lini perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah kartu <em>kanban</em> yang diperlukan satu jenis komponen [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sistem <strong>kanban</strong> mencegah penumpukan palet di tepi lini dengan menarik barang hanya sebanyak yang baru saja dikonsumsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$K = \lceil D \times L \times (1 + \alpha) / Q \rceil$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan permintaan per jam ($D$). 2. Ukur <em>lead time</em> isi ulang ($L$). 3. Tambahkan faktor pengaman ($\alpha$) dan bagi kapasitas kotak ($Q$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Permintaan $40$ baut/jam, <em>lead time</em> $2$ jam, pengaman $20\%$, isi kotak $20$ baut $\to K = \lceil 40\times 2\times 1{,}2/20 \rceil = \lceil 4{,}8 \rceil = 5$ kartu [S3]. Latihan: hitung $K$ bila $D=50$/jam, $L=1{,}5$ jam, $\alpha=0{,}10$, dan $Q=25$ (jawaban: $\lceil 3{,}3 \rceil = 4$ kartu).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori inventaris stok umum berada di Buku 03/24.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan <em>pull</em> pada lini Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan kartu <em>kanban</em> ekstra setiap kali lini sibuk tanpa mengkaji <em>lead time</em>.</p>
  </details>
  <details>
  <summary><h3>B. Peran Mizusumashi (Water Spider) pada Rute Tepi Lini</h3></summary>
  <p><strong>Catatan:</strong> Menjaga operator perakitan tetap berada di stasiun tanpa meninggalkan pekerjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu siklus rute pengantaran <em>water spider</em> [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Satu operator logistik (<em>mizusumashi</em>) berkeliling pada rute tetap tiap 30–60 menit untuk menjemput kartu/kotak kosong dan mengantar komponen penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban rute $= N_{\text{titik}} \times t_{\text{layani}} + t_{\text{jalan}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang rute melingkar (<em>milk run</em>). 2. Tetapkan jadwal berangkat tetap. 3. Pastikan troli muat seluruh permintaan 1 siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melayani 12 stasiun @2 menit + 10 menit jalan = 34 menit per siklus (cukup nyaman di bawah jendela <em>takt</em> suplai 45 menit) [S3]. Latihan: bila ditambah 4 stasiun lagi @2 menit, berapa total waktu siklus? (jawaban: $42$ menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan membahas forklift gudang besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan <em>walk time</em> operator Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan setiap operator perakitan berjalan sendiri ke gudang saat komponen habis.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur Ukuran Kotak Kecil (Small-Lot Replenishment)</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi tumpukan ruang lantai tepi lini melalui kemasan <em>bin</em> standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan luas lantai tepi lini saat ukuran kotak diperkecil [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Mengantar 1 palet penuh cukup untuk 2 hari memakan ruang berharga di dekat operator; memecahnya ke <em>bin</em> 2 jam merampingkan panjang lini secara drastis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat ruang $= (A_{\text{palet}} - A_{\text{bin}}) / A_{\text{palet}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur luas tapak wadah lama dan baru. 2. Pastikan frekuensi <em>water spider</em> memadai untuk wadah kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti rak palet $2{,}0\text{ m}^2$ dengan rak aliran <em>bin</em> $0{,}8\text{ m}^2$ menghemat $60\%$ ruang lantai per stasiun [S3]. Latihan: untuk 20 stasiun, berapa $\text{m}^2$ lantai dibebaskan? (jawaban: $24\text{ m}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kemasan ekspor.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang ergonomi stasiun kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkecil kotak tanpa mempercepat jadwal pengantaran <em>water spider</em>.</p>
  </details>
  <details>
  <summary><h3>D. Sinyal Andon untuk Masalah Pasokan atau Mutu</h3></summary>
  <p><strong>Catatan:</strong> Memberi tahu <em>team leader</em> seketika sebelum lini benar-benar berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu respons rata-rata <em>team leader</em> terhadap lampu Andon [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Lampu <strong>Andon</strong> (kuning = butuh bantuan; merah = stop lini) membuat masalah tersembunyi langsung terlihat dalam hitungan detik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata respons $= \sum t_{\text{tiba}} / N_{\text{tarikan\_andon}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh kejadian tarik Andon per shift. 2. Pisahkan penyebab pasokan, alat, dan kualitas. 3. Bahas 3 penyebab teratas setiap akhir shift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima tarikan Andon direspons dalam 20, 30, 25, 35, dan 40 detik $\to$ rata-rata $= 150/5 = 30$ detik [S3]. Latihan: hitung rata-rata bila 4 kejadian direspons 15, 25, 20, dan 20 detik (jawaban: $20$ detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pembahasan <em>wiring</em> PLC Andon (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Sinergi dengan <em>Kaizen</em> Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memarahi operator yang menarik Andon sehingga masalah mutu disembunyikan.</p>
  </details>
  <details>
  <summary><h3>E. Audit Disiplin Kartu Kanban (Pencegahan Hilang)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga akurasi jumlah kartu fisik agar persediaan tidak membengkak diam-diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih stok aktual terhadap nilai maksimum kartu <em>kanban</em> [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Jika jumlah kartu yang beredar melebihi perhitungan, lantai produksi langsung penuh kotak menganggur; jika hilang, lini terancam berhenti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan kanban $= N_{\text{SKU\_sesuai}} / N_{\text{total\_SKU}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ulang kartu fisik setiap Jumat sore. 2. Tandai kartu rusak atau hilang untuk segera diganti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 50 SKU tepi lini, 48 memiliki jumlah kotak $\le$ kartu desain ($96\%$ patuh) [S3]. Latihan: bila 42 dari 50 SKU sesuai, berapa persen kepatuhannya? (jawaban: $84\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit stok akhir tahun keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup siklus <em>kanban</em> otomotif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak kartu <em>kanban</em> cadangan tanpa menarik kartu lama yang rusak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kasus Elektronik — Operasi Batch dan Aliran SMT</h2></summary>
<p><strong>Catatan:</strong> Menganalisis ritme produksi <em>batch</em> perakitan papan sirkuit dari sisi manajemen operasi dan antrean.</p>
  <details>
  <summary><h3>A. Karakteristik Aliran Batch pada Lini Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan papan sirkuit diproduksi dalam kelompok <em>lot</em> tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu total penyelesaian satu <em>batch</em> produk [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Peralatan perakitan elektronik membutuhkan waktu <em>set-up</em> pergantian <em>feeder</em> dan <em>program</em> sehingga umumnya dijalankan dalam <strong>batch</strong> (<em>lot</em>) sesuai ukuran pesanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{batch}} = T_{\text{setup}} + (Q \times t_{\text{unit}})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan waktu <em>setup</em> tetap dari waktu proses variabel. 2. Kalikan ukuran <em>batch</em> ($Q$) dengan waktu per unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Setup</em> $30$ menit ditambah <em>batch</em> $500$ PCB @ $0{,}2$ menit/PCB $= 30 + 100 = 130$ menit [S1]. Latihan: hitung $T_{\text{batch}}$ untuk $Q=800$ PCB dengan <em>setup</em> $40$ menit dan $0{,}15$ menit/PCB (jawaban: $160$ menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail teknologi mesin <em>pick-and-place/SMT</em> milik Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap <em>flow</em> otomotif Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu <em>setup</em> saat menjadwalkan 10 <em>batch</em> kecil dalam satu shift.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Waktu Changeover terhadap Kapasitas Bersih</h3></summary>
  <p><strong>Catatan:</strong> Mengukur berapa persen jam kerja lini hilang akibat sering berganti tipe PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi waktu produksi efektif pada lini <em>multi-batch</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Semakin banyak pergantian produk dalam sehari, semakin kecil porsi waktu mesin yang benar-benar menghasilkan unit jual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi <em>uptime</em> produksi $= T_{\text{run}} / (T_{\text{run}} + T_{\text{setup}}) \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan waktu <em>setup</em> seluruh pergantian dalam 1 shift. 2. Bandingkan terhadap waktu tersedia 450 menit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga kali <em>changeover</em> @30 menit $= 90$ menit hilang dari 450 menit shift $\to$ <em>uptime</em> produksi $= 360/450 = 80\%$ [S1]. Latihan: bila waktu <em>changeover</em> dipangkas menjadi 15 menit/ganti (total 45 menit), berapa persen <em>uptime</em>-nya? (jawaban: $90\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode SMED penuh dirujuk pada Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penentuan <em>lot size</em> Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan pergantian tipe kecil-kecil setiap jam tanpa memangkas durasi <em>setup</em>.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan Ukuran Lot Ekonomis (EOQ/EPQ Dasar)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan biaya <em>setup</em> berulang terhadap biaya simpan barang setengah jadi (WIP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>batch size</em> seimbang memakai rumus EOQ/EPQ dasar [S2, Bab 2].</p>
  <h4>Poin bahasan</h4>
  <p><em>Batch</em> terlalu kecil memakan waktu <em>setup</em>; <em>batch</em> terlalu besar mengunci uang dan memperpanjang antrean pesanan lain.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q^* = \sqrt{2 \cdot D \cdot S / H}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan permintaan tahunan ($D$), biaya <em>setup</em> ($S$), dan biaya simpan per unit/tahun ($H$). 2. Hitung akar kuadratnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $D=10.000$ unit/thn, $S=$ Rp 200.000, $H=$ Rp 4.000/unit/thn $\to Q^* = \sqrt{2(10.000)(200.000)/4.000} = \sqrt{1.000.000} = 1.000$ unit dengan asumsi laju produksi jauh melampaui laju permintaan ($p \gg d$) sehingga pendekatan EOQ berlaku [S2]. Latihan: hitung $Q^*$ bila $D=8.000$, $S=$ Rp 100.000, $H=$ Rp 1.000 (jawaban: $\approx 1.265$ unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus mengasumsikan laju permintaan konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan <em>lot</em> besar elektronik vs <em>small-lot</em> otomotif.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran <em>batch</em> hanya karena 'kebiasaan sejak tahun lalu'.</p>
  </details>
  <details>
  <summary><h3>D. First Pass Yield (FPY) pada Pengujian Akhir Lini</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketepatan proses tanpa pekerjaan ulang (<em>rework</em>) di pabrik elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Rolled Throughput Yield</em> (RTY) dari beberapa stasiun uji [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Cacat kecil yang harus disolder ulang di stasiun akhir memakan waktu berlipat ganda dibanding proses normal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{RTY} = \text{FPY}_1 \times \text{FPY}_2 \times \dots \times \text{FPY}_n$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat persen lolos pertama di tiap pos uji. 2. Kalikan seluruhnya untuk melihat kinerja ujung-ke-ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga pos uji dengan FPY $98\%$, $95\%$, dan $97\%$ menghasilkan $\text{RTY} = 0{,}98 \times 0{,}95 \times 0{,}97 \approx 90{,}3\%$ [S1]. Latihan: hitung RTY bila dua pos uji masing-masing memiliki FPY $95\%$ dan $90\%$ (jawaban: $85{,}5\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengendalian statistik Six Sigma penuh berada di rumpun Mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Metrik perbandingan mutu Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan <em>final yield</em> setelah <em>rework</em> sehingga menyembunyikan biaya perbaikan ulang.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Antrean Batch di Area Pengujian</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan antara kecepatan perakitan dan kapasitas alat uji fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang antrean WIP akibat selisih laju produksi [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jika lini perakitan mengeluarkan 120 PCB/jam sementara mesin uji hanya memproses 100 PCB/jam, maka antrean bertambah 20 unit setiap jam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\text{WIP} = (r_{\text{masuk}} - r_{\text{uji}}) \times t_{\text{jam}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan laju keluar perakitan dengan laju uji. 2. Rencanakan jam lembur uji atau tambah <em>fixture</em> bila defisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selisih $+20$ PCB/jam selama 4 jam menumpuk $80$ PCB mengantre di meja uji [S2]. Latihan: bila laju masuk 90/jam dan uji 75/jam selama 6 jam, berapa tambahan antrean WIP? (jawaban: $90$ PCB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain <em>test jig</em> elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Hukum Little Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar kecepatan perakitan setinggi mungkin tanpa melihat kapasitas pos pengujian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kasus Elektronik — Changeover, WIP, dan Jadwal Batch</h2></summary>
<p><strong>Catatan:</strong> Mengelola pergantian tipe cepat dan aliran batch agar pengiriman tidak meleset.</p>
  <details>
  <summary><h3>A. Pengelompokan Keluarga Produk (Product Family Matrix)</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan <em>batch</em> sejenis agar pergantian <em>feeder</em> dan <em>setting</em> minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan waktu <em>setup</em> dengan pengurutan keluarga [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Mengurutkan produk berdasarkan kesamaan komponen mengurangi jumlah <em>feeder</em> yang harus dibongkar-pasang antar-<em>batch</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat waktu $= T_{\text{acak}} - T_{\text{berkelompok}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat matriks produk vs komponen utama. 2. Kelompokkan tipe beririsan tinggi. 3. Jalankan berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Urutan acak memakan $4 \times 40 = 160$ menit <em>setup</em>; urutan keluarga memakan $1 \times 40 + 3 \times 15 = 85$ menit (hemat $75$ menit atau $46{,}9\%$) [S1]. Latihan: hitung hemat waktu jika urutan acak 120 menit menjadi 72 menit (jawaban: $48$ menit $= 40\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma <em>travelling salesman</em> komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat kapasitas bersih Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeksekusi pesanan murni sesuai urutan datang email tanpa pengelompokan.</p>
  </details>
  <details>
  <summary><h3>B. Memisahkan Setup Internal vs Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan <em>trolley feeder</em> cadangan di luar lini saat mesin masih mencetak <em>batch</em> lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase pemangkasan <em>downtime setup</em> [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Dengan menyiapkan gulungan komponen berikutnya secara paralel (<em>external setup</em>), mesin berhenti jauh lebih singkat saat <em>batch</em> berganti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persen reduksi $= (t_{\text{lama}} - t_{\text{baru}}) / t_{\text{lama}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan setiap langkah <em>setup</em>. 2. Pindahkan langkah yang bisa dikerjakan saat mesin hidup ke <em>external</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memindahkan persiapan komponen ke luar memangkas waktu stop dari 40 menit menjadi 18 menit ($55\%$ lebih cepat) [S3]. Latihan: bila 5 <em>changeover</em> terjadi per hari, berapa menit/hari dihemat? (jawaban: $110$ menit/hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori SMED penuh merujuk Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan <em>Kaizen</em> cepat Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu mesin benar-benar berhenti baru mulai mencari gulungan komponen <em>batch</em> berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian Level ESD dan Kebersihan Area Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tingkat kepatuhan operasional khusus lantai produksi elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase kepatuhan <em>checklist</em> kontrol statis (<em>ESD</em>) harian [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Di pabrik elektronik, kerusakan senyap akibat listrik statis dapat menurunkan <em>yield</em> di tangan pelanggan berminggu-minggu kemudian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan ESD $= N_{\text{lulus}} / N_{\text{total\_titik}} \times 100\%$ (target $100\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji gelang ESD dan alas meja tiap pagi. 2. Catat titik gagal sebelum lini diizinkan jalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 30 meja kerja, 29 lulus uji ESD pagi ($96{,}7\%$) dan 1 diganti kabel <em>ground</em> segera [S1]. Latihan: bila 48 dari 50 lulus, berapa persen kepatuhannya? (jawaban: $96\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain sistem pembumian fasilitas berada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Disiplin operasional khas elektronik.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati cek gelang ESD saat tenggat pengiriman mendesak.</p>
  </details>
  <details>
  <summary><h3>D. Melacak Penyelesaian Batch dengan Aturan FIFO &amp; EDD</h3></summary>
  <p><strong>Catatan:</strong> Memilih aturan prioritas antrean agar tenggat pelanggan tetap terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keterlambatan rata-rata aturan FIFO vs EDD [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan <strong>EDD (Earliest Due Date)</strong> mendahulukan pesanan bertenggat paling dekat dibanding <strong>FIFO</strong> (<em>First-In First-Out</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterlambatan $L_i = \max(0, C_i - d_i)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan <em>batch</em> berdasarkan tanggal jatuh tempo. 2. Simulasikan waktu selesai kumulatif. 3. Hitung total keterlambatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua pesanan (A: durasi 3 hari, tenggat 5; B: durasi 2 hari, tenggat 3). FIFO (A lalu B): B selesai hari 5 (telat 2 hari). EDD (B lalu A): B selesai hari 2, A hari 5 (telat 0 hari!) [S2]. Latihan: hitung total telat pada urutan B lalu A jika tenggat A hari 4 (jawaban: 1 hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi jadwal NP-hard.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan juga untuk Bab 7 (mebel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <em>batch</em> besar mudah dulu dan menunda pesanan kecil mendesak.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung On-Time In-Full (OTIF) Pengiriman Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketepatan janji waktu dan kuantitas utuh ke pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung metrik OTIF bulanan pabrik kasus elektronik [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pesanan dihitung <em>OTIF</em> hanya bila dikirim <strong>tepat waktu</strong> DAN <strong>jumlahnya lengkap tanpa kurang</strong>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{OTIF} = N_{\text{pesanan\_tepat\&amp;lengkap}} / N_{\text{total\_pesanan}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap pengiriman yang telat atau kurang jumlah. 2. Bagi yang lulus keduanya dengan total pesanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 100 pengiriman bulanan, 90 tepat waktu dan lengkap, 6 telat, 4 kurang jumlah $\to \text{OTIF} = 90\%$ [S2]. Latihan: bila 42 dari 50 pesanan lulus OTIF, hitung persentasenya (jawaban: $84\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logistik truk pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>KPI pembanding lintas industri Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung pesanan kurang jumlah sebagai 'tepat waktu' di laporan manajemen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kasus Mebel — Job Shop, Routing, dan Kustomisasi</h2></summary>
<p><strong>Catatan:</strong> Mengelola aliran kerja fleksibel pada pabrik furnitur dengan pesanan bervariasi tinggi.</p>
  <details>
  <summary><h3>A. Routing Fleksibel pada Bengkel Mebel (Jobbing)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan alur berbeda untuk kursi standar vs lemari kustom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu proses total satu pesanan melalui 4 stasiun kayu [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari lini otomotif, produk mebel melintasi stasiun fungsional (potong, serut/CNC, rakit, amplas, <em>finishing</em>) dalam urutan dan durasi berbeda-beda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{order}} = \sum (t_{\text{setup},k} + t_{\text{proses},k} + t_{\text{tunggu},k})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat kartu <em>routing</em> (<em>traveler</em>) untuk tiap pesanan. 2. Catat jam masuk dan keluar di setiap bengkel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu lemari kustom butuh proses total 6 jam di 4 stasiun plus antre 18 jam $\to T_{\text{order}} = 24$ jam (nilai tambah hanya $6/24 = 25\%$) [S1]. Latihan: hitung persen waktu nilai tambah bila proses 5 jam dan antre 15 jam (jawaban: $25\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain sambungan kayu pertukangan.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap otomotif Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu tunggu antar-bengkel saat menjanjikan tanggal selesai kepada pembeli.</p>
  </details>
  <details>
  <summary><h3>B. Pengendalian Rendemen Bahan Baku Kayu (Yield)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur pemanfaatan papan/lembaran <em>plywood</em> agar sisa potongan minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase <em>yield</em> pemotongan panel [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada industri mebel, bahan kayu adalah komponen biaya terbesar. Pola pemotongan optimal (<em>nesting</em>) langsung melindungi margin keuntungan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Yield\%} = (A_{\text{terpakai}} / A_{\text{lembar\_awal}}) \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung luas total komponen yang dibutuhkan. 2. Bagi dengan luas total lembar bahan baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 1 lembar <em>plywood</em> $1{,}22 \times 2{,}44 \approx 2{,}98\text{ m}^2$, area terpakai $2{,}38\text{ m}^2$ memberi <em>yield</em> $= 2{,}38/2{,}98 \approx 79{,}9\%$ (sisa $20{,}1\%$) [S1]. Latihan: hitung <em>yield</em> bila terpakai $2{,}50\text{ m}^2$ dari $3{,}00\text{ m}^2$ (jawaban: $83{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma optimasi pemotongan 2D berada di Bidang 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga struktur biaya Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang potongan sisa besar tanpa diberi label stok komponen kecil.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Mass Customization (Modul Standar + Akhir Kustom)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kecepatan <em>batch</em> komponen dengan kebebasan warna pilihan pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengurangan <em>lead time</em> melalui titik pemisahan <em>decoupling point</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Dengan membuat rangka kursi standar lebih dulu dan menunda pilihan cat/kain hingga pesanan masuk (<em>postponement</em>), waktu kirim turun drastis tanpa menumpuk stok akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan LT $= (\text{LT}_{\text{penuh}} - \text{LT}_{\text{postpone}}) / \text{LT}_{\text{penuh}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan komponen seragam (rangka) dari varian akhir (cat/kain). 2. Simpan stok kecil rangka setengah jadi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu tunggu pelanggan turun dari 15 hari menjadi 6 hari (hemat $9/15 = 60\%$) [S2]. Latihan: bila waktu tunggu turun dari 20 hari menjadi 8 hari, hitung persen penghematannya (jawaban: $60\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain modular produk dibahas di rumpun Perancangan Produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani MTO mebel ke efisiensi otomotif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecat warna langka terlebih dahulu sebelum ada pesanan pasti.</p>
  </details>
  <details>
  <summary><h3>D. Kemacetan di Ruang Pengecatan (Finishing Bottleneck)</h3></summary>
  <p><strong>Catatan:</strong> Menangani waktu pengeringan cat yang mengunci ruang kerja mebel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas maksimum rak pengeringan harian [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada pabrik mebel, masalah paling umum bukan gergaji lambat melainkan ruang <em>finishing</em> penuh oleh lemari yang menunggu kering 6–12 jam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{rak}} = (N_{\text{slot}} \times T_{\text{kerja}}) / t_{\text{kering}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur lama pengeringan aktual per lapis. 2. Hitung kapasitas slot rak. 3. Sesuaikan kecepatan perakitan agar tidak meluap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rak berkapasitas 20 slot dengan waktu kering 4 jam dalam 8 jam kerja dapat mengeringkan $20 \times 8/4 = 40$ unit/hari [S1]. Latihan: berapa unit/hari bila waktu kering turun menjadi 2 jam berkat cat cepat kering? (jawaban: $80$ unit/hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Kimiawi cat/pelarut tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh <em>bottleneck</em> non-mesin potong.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus mengirim produk mentah masuk ke ruang <em>finishing</em> yang sudah penuh sesak.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Biaya Rework Goresan dan Cacat Visual</h3></summary>
  <p><strong>Catatan:</strong> Menjaga disiplin perlindungan permukaan kayu di seluruh stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian jam kerja akibat amplas dan cat ulang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Satu goresan saat pindah barang di meja rakit memaksa unit kembali ke amplas dan semprot ulang, memotong kapasitas <em>finishing</em> berharga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya <em>rework</em> $= N_{\text{unit\_cacat}} \times (t_{\text{ulang}} \times c_{\text{jam}} + c_{\text{cat}})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan area simpan jadi dengan alas karton lembut. 2. Catat jumlah cacat goresan tiap shift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 15 unit/bulan dicat ulang (@2 jam Rp 50 rb/jam + cat Rp 100 rb), kerugiannya $= 15 \times 200.000 = \text{Rp } 3\text{ jt/bulan}$ (Rp 36 jt/thn) [S1]. Latihan: hitung kerugian tahunan untuk 10 unit/bulan @Rp 250 rb/unit (jawaban: Rp 30 jt/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar inspeksi mutu estetika mebel khusus berada di QA.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan dengan <em>FPY</em> elektronik Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap goresan ringan hal wajar yang pasti diperbaiki di akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perbandingan Perencanaan Kapasitas Lintas 3 Industri</h2></summary>
<p><strong>Catatan:</strong> Menguji cara mengukur beban dan utilisasi di lini kontinu, batch, dan job shop.</p>
  <details>
  <summary><h3>A. Rough-Cut Capacity Planning (RCCP) pada 3 Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan beban pesanan terhadap kapasitas tersedia bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio utilisasi beban kapasitas di masing-masing pabrik [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Rasio beban $= \text{Jam Dibutuhkan} / \text{Jam Tersedia} \times 100\%$; angka $&gt; 100\%$ menandakan <em>overload</em> (butuh lembur/subkontrak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$U_{\text{kap}} = H_{\text{beban}} / H_{\text{tersedia}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan jam seluruh pesanan bulan depan. 2. Bagi dengan jam bersih tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila mebel menerima beban 180 jam pada kapasitas 165 jam ($U = 109{,}1\%$), terdapat defisit 15 jam [S2]. Latihan: hitung utilisasi bila beban 136 jam pada kapasitas 160 jam (jawaban: $85\%$; aman).</p>
  <h4>Batas Cakupan</h4>
  <p>MRP/ERP komputasi penuh dibahas di Bidang 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2, 5, dan 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima seluruh pesanan penjualan tanpa pernah mengecek kapasitas stasiun <em>bottleneck</em>.</p>
  </details>
  <details>
  <summary><h3>B. Cadangan Kapasitas (Capacity Cushion) yang Sehat</h3></summary>
  <p><strong>Catatan:</strong> Memilih ruang napas kapasitas berbeda untuk produk stabil vs kustom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>capacity cushion</em> sesuai tingkat ketidakpastian permintaan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Otomotif stabil bekerja nyaman dengan <em>cushion</em> kecil ($5\text{–}10\%$); pabrik mebel kustom berfluktuasi tinggi membutuhkan <em>cushion</em> lebih besar ($15\text{–}25\%$) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Cushion} = 100\% - U_{\text{target}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur variasi permintaan bulanan. 2. Tetapkan batas utilisasi maksimum aman agar <em>lead time</em> tidak meledak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target utilisasi mebel $80\%$ memberi <em>cushion</em> $20\%$ untuk lonjakan pesanan mendadak [S2]. Latihan: berapa persen <em>cushion</em> otomotif pada target utilisasi $92\%$? (jawaban: $8\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan perhitungan efisiensi termal mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga <em>OTIF</em> lintas industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menargetkan utilisasi $100\%$ di bengkel <em>job shop</em> hingga sedikit gangguan langsung merusak seluruh jadwal.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Ketidakhadiran Operator (Absenteeism Buffer)</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan kelangsungan lini ketika 1–2 pekerja berhalangan hadir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah operator <em>relief/floating</em> yang dibutuhkan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Satu operator absen di lini otomotif bisa melumpuhkan seluruh kecepatan lini; pabrik elektronik dan mebel lebih fleksibel memindahkan staf antar-stasiun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{buffer}} = \lceil N_{\text{total}} \times r_{\text{absen}} \rceil$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata absen bulanan. 2. Siapkan staf <em>multiskill</em> untuk menutup posisi kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada lini 40 operator dengan rata-rata absen $4\%$, dibutuhkan $\lceil 1{,}6 \rceil = 2$ operator <em>floating</em> [S3]. Latihan: hitung kebutuhan <em>buffer</em> untuk 50 operator dengan absen $5\%$ (jawaban: $\lceil 2{,}5 \rceil = 3$ operator).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan SDM umum di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Kesiapan operasional harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang staf tanpa pelatihan silang pada lini cepat ber-<em>takt</em> pendek.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Lembur vs Subkontrak Saat Beban Puncak</h3></summary>
  <p><strong>Catatan:</strong> Memilih opsi penambah kapasitas jangka pendek paling ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan biaya tambahan lembur terhadap jasa makloon luar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Lembur cocok untuk lonjakan kecil ($&lt;15\%$ beban); subkontrak cocok untuk lonjakan musiman besar agar pekerja tidak kelelahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan: $C_{\text{lembur}} = H \times c_{\text{lembur}}$ vs $C_{\text{sub}} = Q \times c_{\text{sub}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan mutu vendor subkontrak teruji. 2. Hitung selisih total biaya per unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lonjakan 200 unit mebel: lembur Rp 10 jt (50 jam @Rp 200 rb) vs subkontrak Rp 14 jt (200 @Rp 70 rb) $\to$ lembur hemat Rp 4 jt [S1]. Latihan: hitung selisih bila tarif lembur naik menjadi Rp 300 rb/jam (jawaban: lembur Rp 15 jt vs subkontrak Rp 14 jt; subkontrak hemat Rp 1 jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kontrak hukum ketenagakerjaan.</p>
  <h4>Keterkaitan</h4>
  <p>Pengambilan keputusan fleksibel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan lembur 4 jam tiap malam selama 6 bulan berturut-turut.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Fleksibilitas Volume Lintas Tiga Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum biaya rata-rata saat volume turun 25% di tiap jenis industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lonjakan biaya tetap per unit saat volume menyusut [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik beraset tetap tinggi (otomotif/elektronik) paling terpukul saat volume turun karena biaya depresiasi tetap dibagi unit lebih sedikit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$c_{\text{tetap/unit}} = C_{\text{tetap}} / Q$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung biaya tetap per unit pada volume normal. 2. Ulangi pada volume $-25\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya tetap Rp 600 jt: pada 1.000 unit = Rp 600 rb/unit; turun ke 750 unit ($-25\%$) = Rp 800 rb/unit (naik $+33{,}3\%$) [S1]. Latihan: hitung biaya tetap per unit bila Rp 400 jt dibagi 800 unit vs 1.000 unit (jawaban: Rp 500 rb vs Rp 400 rb).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan analisis keuangan pasar modal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan kapasitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan harga jual drastis pada pabrik berbiaya tetap tinggi tanpa menghitung titik impas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perbandingan Pengelolaan WIP dan Hukum Little</h2></summary>
<p><strong>Catatan:</strong> Menggunakan satu rumus universal untuk membandingkan waktu tunggu di ketiga lantai produksi.</p>
  <details>
  <summary><h3>A. Menerapkan Hukum Little pada Tiga Pabrik Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan persediaan dalam proses (<em>WIP</em>), laju keluaran (<em>TH</em>), dan waktu siklus (<em>CT</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata <em>lead time</em> pabrik menggunakan Hukum Little [S2, Bab 7].</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Little (`WIP = TH × CT`) berlaku universal pada lini otomotif, <em>batch</em> elektronik, maupun bengkel mebel [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{WIP} = \text{TH} \times \text{CT} \iff \text{CT} = \text{WIP} / \text{TH}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan satuan TH dan CT konsisten (misal unit/hari dan hari). 2. Bagi rata-rata WIP dengan TH.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Otomotif: WIP 40 unit / 40 unit/jam = 1 jam; Elektronik: WIP 600 / 100/jam = 6 jam; Mebel: WIP 120 / 10/hari = 12 hari [S2]. Latihan: hitung CT bila WIP = 250 unit dan TH = 50 unit/hari (jawaban: $5$ hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan steady-state jangka rata-rata.</p>
  <h4>Keterkaitan</h4>
  <p>Alat ukur universal Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mempercepat waktu kirim sambil terus menumpuk WIP lebih banyak.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Rasio Nilai Tambah (Process Cycle Efficiency)</h3></summary>
  <p><strong>Catatan:</strong> Melihat berapa persen waktu barang benar-benar sedang dikerjakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Process Cycle Efficiency</em> (PCE) ketiga industri [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sebagian besar waktu produk di pabrik sebenarnya dihabiskan untuk menunggu di palet, bukan dipotong atau dirakit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{PCE} = T_{\text{nilai\_tambah}} / T_{\text{lead\_time\_total}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan hanya waktu proses nyata. 2. Bagi dengan total waktu sejak masuk hingga barang jadi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Otomotif ($0{,}5 / 2 = 25\%$); Elektronik ($0{,}2 / 8 = 2{,}5\%$); Mebel ($6 / 96 = 6{,}25\%$) [S3]. Latihan: hitung PCE bila waktu kerja nyata 3 jam dari <em>lead time</em> 60 jam (jawaban: $5\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka ilustratif perbandingan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan peluang perbaikan besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengebut mesin potong padahal waktu menunggu 90% tidak disentuh.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur Batas WIP dengan CONWIP pada Batch/Job Shop</h3></summary>
  <p><strong>Catatan:</strong> Menjaga lantai mebel dan elektronik tidak banjir tumpukan barang setengah jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas kartu CONWIP untuk target <em>lead time</em> tertentu [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sistem <strong>CONWIP (<em>Constant WIP</em>)</strong> hanya mengizinkan 1 pesanan baru masuk begitu 1 pesanan selesai keluar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{WIP}_{\text{maks}} = \text{TH}_{\text{target}} \times \text{CT}_{\text{target}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan target <em>lead time</em>. 2. Kalikan laju keluaran target. 3. Tahan pelepasan pesanan baru bila batas penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk target TH 10 unit/hari dan <em>lead time</em> 5 hari di bengkel mebel, batasi lantai produksi maksimal $50$ unit [S2]. Latihan: hitung batas WIP untuk TH 20 unit/hari dan target <em>lead time</em> 4 hari (jawaban: $80$ unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dari <em>kanban</em> per SKU otomotif.</p>
  <h4>Keterkaitan</h4>
  <p>Cocok bagi produk bervarietas tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas semua perintah kerja bulan ini ke lantai produksi di tanggal 1.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Modal Kerja yang Tertahan di WIP</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tumpukan kotak setengah jadi menjadi nilai rupiah kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan modal saat WIP dipangkas [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap barang setengah jadi di lantai produksi adalah uang kas yang tidak bisa dipakai membayar gaji atau bahan baku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Kas Bebas} = (\text{WIP}_{\text{lama}} - \text{WIP}_{\text{baru}}) \times c_{\text{rata\_unit}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah unit WIP rata-rata. 2. Kalikan dengan biaya material+kerja rata-rata per unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memangkas WIP mebel dari 120 menjadi 60 unit (@Rp 2 jt/unit) membebaskan Rp 120 jt kas kerja [S2]. Latihan: hitung kas bebas bila WIP elektronik turun 200 unit @Rp 500 rb/unit (jawaban: Rp 100 jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung biaya gudang eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Bahasa finansial untuk direksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai lantai penuh palet sebagai bukti pabrik sedang sangat sibuk dan untung.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Arus Barang (Push vs Pull)</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab WIP dengan pemetaan sistem kendali terbaik bagi tiap pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan sistem <em>kanban</em>, <em>hybrid</em>, dan <em>CONWIP</em> secara tepat [S2, S3].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Otomotif:</strong> <em>Kanban</em> murni per komponen; <strong>Elektronik:</strong> <em>Batch/MRP + batas antrean uji</em>; <strong>Mebel:</strong> <em>CONWIP / MTO terjadwal</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian sistem $= N_{\text{cocok}} / 3 \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek stabilitas SKU. 2. Pilih <em>pull</em> ketat untuk SKU stabil dan <em>CONWIP</em> untuk pesanan kustom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga pabrik kasus mencapai kestabilan tertinggi saat memakai sistem sesuai karakter masing-masing ($3/3 = 100\%$) [S2]. Latihan: bila 1 pabrik salah memilih <em>kanban</em> pada pesanan satu kali pakai, berapa persen kesesuaian portofolionya? (jawaban: $66{,}7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>software</em> ERP komersial tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis aliran Bab 4, 6, dan 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu sistem tunggal pada seluruh lini berkarakter berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perbandingan Sistem Mutu dan Pencegahan Cacat</h2></summary>
<p><strong>Catatan:</strong> Membandingkan pendekatan deteksi dini cacat pada volume tinggi, batch elektronik, dan produk visual mebel.</p>
  <details>
  <summary><h3>A. Biaya Kualitas Buruk (COPQ) di Tiga Industri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kerugian <em>scrap</em>, <em>rework</em>, dan keluhan pelanggan sebagai persen omzet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung COPQ tahunan sederhana dan perbandingannya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Cacat pada lini cepat otomotif memakan biaya <em>recall</em> raksasa; cacat elektronik sering tersembunyi di solder; cacat mebel langsung tampak di mata pembeli.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{COPQ} = C_{\text{scrap}} + C_{\text{rework}} + C_{\text{garansi}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekap ketiga pos selama 12 bulan. 2. Bagi dengan omzet untuk persentase COPQ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik elektronik ber-omzet Rp 10 M dengan <em>scrap</em> Rp 150 jt, <em>rework</em> Rp 100 jt, dan garansi Rp 50 jt memiliki COPQ $= 300/10.000 = 3{,}0\%$ [S1]. Latihan: hitung persen COPQ bila total cacat Rp 450 jt pada omzet Rp 15 M (jawaban: $3{,}0\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Six Sigma lanjutan berada di rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Koneksi mutu terhadap margin operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung biaya <em>scrap</em> tanpa mencatat jam <em>rework</em> teknisi.</p>
  </details>
  <details>
  <summary><h3>B. Peran Poka-Yoke di Perakitan Cepat Otomotif</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah pasang baut atau kabel melalui desain anti-keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan tingkat cacat setelah <em>poka-yoke</em> dipasang [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sensor fisik atau pin penuntun asimetris memastikan konektor hanya bisa masuk pada arah yang benar — memotong cacat hampir nol tanpa inspeksi akhir lambat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan cacat $= (p_{\text{lama}} - p_{\text{baru}}) / p_{\text{lama}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari langkah berisiko salah pasang. 2. Pasang pengunci fisik atau sensor cek otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Salah pasang konektor turun dari 20 kejadian/bulan menjadi 1 kejadian/bulan ($95\%$ turun) [S3]. Latihan: bila turun dari 40 menjadi 4 kejadian, hitung persen penurunannya (jawaban: $90\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain komponen produk berada di rumpun Perancangan.</p>
  <h4>Keterkaitan</h4>
  <p>Pencegahan mutu di sumber.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah inspeksi manual kedua di akhir lini alih-alih memperbaiki penyebab.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi Pertama (First-Article Inspection) pada Batch Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan <em>batch</em> PCB pertama benar sebelum mencetak 1.000 papan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian yang dicegah oleh <em>First-Article Inspection</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Memeriksa 1–3 unit pertama setelah <em>setup</em> selesai mencegah seluruh <em>batch</em> menjadi <em>scrap</em> bila terdapat satu gulungan resistor tertukar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai dicegah $= (Q_{\text{batch}} - Q_{\text{cek}}) \times c_{\text{unit}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kunci aturan: mesin tidak boleh lanjut <em>mass run</em> sebelum unit pertama ditandatangani QC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mendeteksi kesalahan pada unit ke-2 dari <em>batch</em> 500 PCB (@Rp 100 rb) menyelamatkan $498 \times 100.000 = \text{Rp } 49{,}8$ jt [S1]. Latihan: hitung kerugian dicegah jika tertangkap di unit ke-5 dari <em>batch</em> 400 unit @Rp 80 rb (jawaban: Rp 31,6 jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan prosedur uji elektronik terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Disiplin khas operasi <em>batch</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menggeber kecepatan penuh <em>batch</em> tanpa memeriksa 1 unit contoh.</p>
  </details>
  <details>
  <summary><h3>D. Standar Inspeksi Visual (Boundary Sample) pada Mebel</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan ukuran 'warna cat lulus vs gagal' antar-inspektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat kesepakatan inspektor (<em>agreement rate</em>) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Penilaian warna kayu dan kehalusan cat bersifat subjektif; contoh fisik batas atas–bawah (<em>limit sample</em>) menghilangkan perdebatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesepakatan $= N_{\text{penilaian\_sama}} / N_{\text{total\_sampel}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan 1 papan lulus minimum dan 1 gagal maksimum di ruang <em>finishing</em>. 2. Latih semua inspektor membandingkan langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua inspektor sepakat pada 19 dari 20 panel uji ($95\%$ konsisten) [S1]. Latihan: bila hanya sepakat pada 14 dari 20 panel, berapa persen konsistensinya? (jawaban: $70\%$; perlu standar ulang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kimia kelembapan kayu.</p>
  <h4>Keterkaitan</h4>
  <p>Disiplin mutu khas mebel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan selera mata tiap mandor yang berbeda-beda antar-shift.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Titik Kontrol Mutu (Sumber vs Proses vs Akhir)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rasio biaya perbaikan cacat saat ditemukan lebih dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbandingan biaya perbaikan 1:10:100 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Cacat yang ketahuan di stasiun sendiri biayanya jauh lebih murah daripada di gudang atau di tangan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $= C_{\text{pelanggan}} / C_{\text{stasiun}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan biaya perbaikan di 3 titik deteksi. 2. Pindahkan investasi deteksi makin ke hulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memperbaiki cacat di stasiun Rp 50 rb vs di pelanggan Rp 5 jt memiliki rasio $100\times$ [S1]. Latihan: hitung rasio bila di stasiun Rp 40 rb dan di akhir lini Rp 400 rb (jawaban: $10\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ilustrasi konsep mutu klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke <em>Kaizen</em> Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh seluruh anggaran mutu hanya di pemeriksaan gerbang kirim akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perbandingan Struktur Biaya dan Titik Impas (BEP)</h2></summary>
<p><strong>Catatan:</strong> Membandingkan titik impas ketiga model operasi untuk keputusan volume dan harga.</p>
  <details>
  <summary><h3>A. Menghitung Break-Even Point (BEP) Unit Lintas Tiga Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui berapa unit minimal yang harus terjual untuk menutup biaya tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung BEP unit untuk ketiga tipologi pabrik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik berinvestasi mesin besar (otomotif/elektronik) memiliki BEP unit tinggi; pabrik mebel fleksibel memiliki BEP lebih rendah tetapi kapasitas puncak terbatas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{BEP} = C_{\text{tetap}} / (P - c_{\text{var}})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan margin kontribusi per unit ($P - c_{\text{var}}$). 2. Bagi biaya tetap bulanan dengannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mebel: biaya tetap Rp 100 jt, harga Rp 2 jt, variabel Rp 1 jt $\to \text{BEP} = 100$ unit/bln [S1]. Latihan: hitung BEP bila biaya tetap Rp 600 jt, harga Rp 10 jt, dan variabel Rp 7 jt (jawaban: $200$ unit/bln).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan proyeksi laporan laba rugi lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Pendalaman finansial Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan harga jual di bawah biaya variabel demi 'mengejar volume'.</p>
  </details>
  <details>
  <summary><h3>B. Margin of Safety (Jarak Aman di Atas BEP)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa jauh penjualan boleh turun sebelum pabrik mulai merugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Margin of Safety</em> persen tiap pabrik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Semakin tinggi <em>margin of safety</em>, semakin tahan operasi menghadapi perlambatan permintaan pasar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{MoS} = (Q_{\text{aktual}} - Q_{\text{BEP}}) / Q_{\text{aktual}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan volume penjualan aktual terhadap BEP. 2. Hitung rasio selisih terhadap penjualan aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penjualan 150 unit dengan BEP 100 unit memberi $\text{MoS} = 50/150 = 33{,}3\%$ [S1]. Latihan: hitung MoS bila penjualan 250 unit dan BEP 200 unit (jawaban: $20\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fluktuasi kurs valas.</p>
  <h4>Keterkaitan</h4>
  <p>Alat kendali risiko operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Merasa aman selama laba tipis positif tanpa mengukur kedekatan ke BEP.</p>
  </details>
  <details>
  <summary><h3>C. Biaya Energi dan Utilitas per Unit Produk</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan porsi listrik/udara tekan antara perakitan otomatis vs bengkel kayu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konsumsi energi spesifik (`kWh/unit`) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Melacak `kWh/unit` memudahkan deteksi pemborosan beban dasar (<em>base load</em>) saat produksi berhenti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{SEC} = E_{\text{kWh}} / Q_{\text{unit}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat meteran listrik bulanan. 2. Bagi dengan jumlah unit jadi bulan tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik elektronik memakai $20.000\text{ kWh}$ untuk $4.000$ unit $\to \text{SEC} = 5\text{ kWh/unit}$ [S1]. Latihan: hitung SEC bila listrik $15.000\text{ kWh}$ menghasilkan $3.000$ unit (jawaban: $5\text{ kWh/unit}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Audit efisiensi energi penuh berada di Buku 59.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta biaya.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membayar tagihan listrik bulanan tanpa membaginya per output.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Biaya Persediaan (Carrying Cost) Bahan Baku</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan modal gudang kayu pengeringan vs komponen elektronik impor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya simpan tahunan ketiga pabrik [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Komponen elektronik cepat usang (<em>obsolescence</em>) sedangkan papan kayu membutuhkan ruang luas dan berisiko melengkung bila lembap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{simpan}} = \text{Nilai Stok} \times r_{\text{carrying}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai rata-rata stok bulanan. 2. Kalikan persentase biaya simpan tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Stok kayu Rp 1 M dengan <em>carrying cost</em> $20\%$ memakan Rp 200 jt/thn [S2]. Latihan: hitung biaya simpan stok elektronik Rp 800 jt pada $r = 25\%$ (jawaban: Rp 200 jt/thn).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan perhitungan pajak persediaan.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan dengan penghematan WIP Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya kerusakan/usang stok di gudang.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Sintesis Biaya Unit Tiga Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keunggulan dan kerentanan biaya masing-masing model operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi komponen paling besar untuk perbaikan biaya di tiap kasus [S1].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Otomotif:</strong> tekan <em>downtime</em> &amp; <em>balance delay</em>; <strong>Elektronik:</strong> tekan <em>changeover</em> &amp; <em>FPY</em>; <strong>Mebel:</strong> tekan <em>waste</em> kayu &amp; waktu antre <em>finishing</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fokus efisiensi = perbaikan pada komponen menyumbang $&gt;30\%$ biaya/waktu [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan pos biaya dari terbesar. 2. Targetkan proyek perbaikan di 2 pos teratas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada mebel, meningkatkan <em>yield</em> kayu dari $78\%$ ke $83\%$ ($+5$ poin) langsung memotong kebutuhan bahan Rp 50 jt dari belanja Rp 1 M [S1]. Latihan: berapa penghematan pada belanja bahan Rp 800 jt bila pemborosan turun $4\%$? (jawaban: Rp 32 jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus ilustratif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis ekonomi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin program potong biaya sama persis pada tiga struktur biaya berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dashboard KPI Terpadu Lintas Tiga Industri</h2></summary>
<p><strong>Catatan:</strong> Menyandingkan 6 metrik operasi yang relevan untuk evaluasi adil antar-tipe pabrik.</p>
  <details>
  <summary><h3>A. OEE untuk Lini Mesin vs Produktivitas Tenaga Kerja</h3></summary>
  <p><strong>Catatan:</strong> Memilih metrik utama yang sesuai antara otomatisasi tinggi dan padat karya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai <em>OEE</em> sederhana pada lini perakitan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Otomotif dan elektronik cocok memakai <strong>OEE (<em>Availability × Performance × Quality</em>)</strong>; bengkel mebel manual lebih tepat melacak produktivitas jam-orang (<em>labor efficiency</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{OEE} = A \times P \times Q$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur ketersediaan waktu mesin. 2. Bandingkan laju aktual terhadap laju desain. 3. Kalikan dengan mutu lolos pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lini dengan $A=90\%$, $P=95\%$, dan $Q=98\%$ menghasilkan $\text{OEE} = 0{,}90 \times 0{,}95 \times 0{,}98 \approx 83{,}8\%$ [S1]. Latihan: hitung OEE bila $A=85\%$, $P=90\%$, $Q=96\%$ (jawaban: $\approx 73{,}4\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan analisis penyebab <em>six big losses</em> rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Alat perbandingan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur tukang kayu kustom hanya dengan rumus OEE mesin otomatis.</p>
  </details>
  <details>
  <summary><h3>B. Perputaran Persediaan (Inventory Turns) Lintas Industri</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelincahan arus kas bahan baku hingga barang jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>inventory turns</em> dan hari persediaan (<em>DOI</em>) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Lini tarik otomotif dapat mencapai $&gt;20\times$/tahun, sedangkan mebel berbahan kayu kering cenderung jauh lebih lambat ($4\text{–}8\times$/tahun).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Turns} = \text{HPP} / \text{Stok Rata-rata}$; $\text{DOI} = 365 / \text{Turns}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil harga pokok produksi tahunan. 2. Bagi dengan nilai stok rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>HPP Rp 12 M dengan stok rata-rata Rp 1 M memberi <em>Turns</em> $= 12\times$/thn ($\text{DOI} = 365/12 \approx 30{,}4$ hari) [S2]. Latihan: hitung <em>Turns</em> dan DOI jika HPP Rp 18 M dan stok Rp 2 M (jawaban: $9\times$/thn; $\approx 40{,}6$ hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka akuntansi disesuaikan kebijakan internal.</p>
  <h4>Keterkaitan</h4>
  <p>Pembanding kelincahan modal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar target <em>Turns</em> tinggi hingga pabrik kehabisan stok bahan kunci.</p>
  </details>
  <details>
  <summary><h3>C. Lead Time Pengiriman dan Akurasi Janji Tanggal</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kehandalan janji operasi terhadap pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat akurasi janji pengiriman (<em>Promise Accuracy</em>) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Kecepatan saja tidak cukup tanpa kepastian: pelanggan B2B lebih menghargai janji 10 hari yang ditepati $98\%$ daripada janji 5 hari yang meleset separuhnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi $= N_{\text{tepat\_janji}} / N_{\text{total}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan tanggal janji awal tanpa direvisi diam-diam. 2. Bandingkan dengan tanggal kirim aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 80 pengiriman, 76 tiba sesuai tanggal janji awal ($95\%$ akurat) [S2]. Latihan: bila 54 dari 60 tiba tepat janji, hitung akurasinya (jawaban: $90\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terkait OTIF Bab 6.E.</p>
  <h4>Keterkaitan</h4>
  <p>KPI lintas seluruh model operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah tanggal janji di sistem setiap kali produksi telat.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan Kerja (Incident Rate) di Tiga Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan risiko ergonomis, listrik, dan mesin tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>near-miss reporting rate</em> bulanan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Otomotif rawan ergonomi &amp; konveyor; elektronik rawan ESD/kimia solder; mebel rawan gergaji tajam &amp; debu kayu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>near-miss</em> $= N_{\text{lapor}} / N_{\text{pekerja}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dorong pelaporan <em>near-miss</em> tanpa hukuman. 2. Tutup bahaya fisik dalam $&lt;7$ hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Enam puluh pekerja melapor 15 <em>near-miss</em>/bulan ($0{,}25$ laporan/orang) untuk pencegahan dini [S3]. Latihan: hitung rasio bila 40 pekerja melapor 20 <em>near-miss</em>/bulan (jawaban: $0{,}50$ laporan/orang).</p>
  <h4>Batas Cakupan</h4>
  <p>Audit SMK3 penuh berada di Buku 62.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat wajib operasi unggul.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai pabrik aman hanya karena tidak ada laporan kecelakaan padahal <em>near-miss</em> ditutup-tutupi.</p>
  </details>
  <details>
  <summary><h3>E. Kartu Skor Ringkas 1 Halaman (Benchmark Tiga Kasus)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum 5 metrik penentu agar pembaca bisa membandingkan seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase target tercapai pada masing-masing pabrik [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Lima metrik: <em>OTIF</em>, <em>PCE</em>, <em>Inventory Turns</em>, <em>FPY</em>, dan <em>Safety Compliance</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= N_{\text{metrik\_hijau}} / 5 \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang sehat sesuai karakteristik masing-masing industri. 2. Hindari memukul rata satu angka untuk semua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik otomotif lulus 5/5 ($100\%$), elektronik 4/5 ($80\%$), mebel 4/5 ($80\%$) [S1]. Latihan: hitung skor jika 3 dari 5 metrik memenuhi target (jawaban: $60\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis KPI Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan <em>lessons learned</em> Bab 13–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai <em>Inventory Turns</em> mebel langsung terhadap otomotif tanpa konteks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pelajaran Lintas Industri (Apa yang Bisa Dipinjam)</h2></summary>
<p><strong>Catatan:</strong> Mengadaptasi praktik terbaik antar-sektor tanpa menyalin mentah.</p>
  <details>
  <summary><h3>A. Pelajaran Otomotif untuk Elektronik dan Mebel</h3></summary>
  <p><strong>Catatan:</strong> Meminjam disiplin <em>standard work</em>, <em>visual management</em>, dan <em>5S</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan waktu cari perkakas dengan papan bayangan (<em>shadow board</em>) [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Walau mebel bukan lini <em>conveyor</em>, papan alat rapi dan <em>visual board</em> ala otomotif langsung memangkas waktu hilang mencari kunci dan palu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat $= (t_{\text{lama}} - t_{\text{baru}}) \times f_{\text{cari/hari}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang <em>shadow board</em> di meja rakit utama. 2. Catat waktu cari perkakas sebelum dan sesudah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencari alat turun dari 15 menit menjadi 3 menit/hari per operator; untuk 10 operator ($250$ hari/thn) hemat $500$ jam/tahun [S3]. Latihan: hitung jam dihemat untuk 5 operator bila hemat 10 menit/hari selama 240 hari (jawaban: $200$ jam/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Terhubung dengan <em>Kaizen</em> Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Transfer ilmu lintas sektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak ide rapi ala Jepang dengan alasan 'kami hanya bengkel kecil'.</p>
  </details>
  <details>
  <summary><h3>B. Pelajaran Elektronik untuk Otomotif dan Mebel</h3></summary>
  <p><strong>Catatan:</strong> Meminjam disiplin <em>First-Article Inspection</em> dan <em>changeover</em> cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pemangkasan waktu <em>setup</em> gergaji mebel memakai <em>jig</em> cepat [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik mebel dapat meniru prinsip <em>external setup</em> elektronik dengan menyetel <em>jig</em> dan templat bor di luar mesin sebelum pesanan kayu tiba.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi $= (t_{\text{lama}} - t_{\text{baru}}) / t_{\text{lama}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Standarkan <em>stop block</em> dan penggaris ukuran tetap. 2. Lakukan uji 1 papan pertama (<em>first-article</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu setel mesin bor engsel turun dari 25 menjadi 10 menit ($60\%$ lebih cepat) [S1]. Latihan: jika ada 4 pergantian/hari, berapa menit/hari dihemat? (jawaban: $60$ menit/hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknologi <em>pick-and-place</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Transfer ilmu lintas sektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong 200 papan sekaligus tanpa mengecek kesesuaian papan pertama.</p>
  </details>
  <details>
  <summary><h3>C. Pelajaran Mebel untuk Otomotif dan Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Meminjam fleksibilitas <em>mass customization</em> dan pemanfaatan sisa bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai tambah pemanfaatan sisa potongan komponen [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kemampuan mebel menyesuaikan pesanan akhir secara cepat (<em>postponement</em>) sangat relevan bagi pabrik otomotif/elektronik saat pasar makin menuntut varian warna/fitur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pulih $= V_{\text{sisa\_terpakai}} / V_{\text{sisa\_total}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilah sisa bersih layak pakai untuk produk kecil atau <em>spare</em>. 2. Catat nilainya tiap bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 100 kg sisa bersih, 30 kg diolah menjadi aksesori bernilai jual ($30\%$ pulih) [S1]. Latihan: bila 45 kg dari 150 kg dimanfaatkan kembali, hitung persen pulihnya (jawaban: $30\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas daur ulang kimiawi.</p>
  <h4>Keterkaitan</h4>
  <p>Menambah kelenturan lini kaku.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang seluruh sisa bahan layak pakai hanya demi kecepatan sesaat.</p>
  </details>
  <details>
  <summary><h3>D. Apa yang Tidak Boleh Ditiru Mentah Antar-Industri</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batas adopsi agar perubahan tidak malah memperlambat pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kecocokan 4 praktik menggunakan skor kelayakan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Contoh salah adopsi: memasang <em>conveyor</em> kaku pada bengkel kustom (memacetkan aliran), atau memaksa <em>lot</em> besar 1.000 unit pada produk mudah basi/bervariasi tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor cocok $= N_{\text{syarat\_terpenuhi}} / 4 \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji apakah volume, varietas, dan <em>setup</em> sesuai sebelum menyalin metode. 2. Lakukan uji <em>pilot</em> kecil 1 stasiun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Praktik yang hanya memenuhi 1 dari 4 syarat ($25\%$) wajib dimodifikasi atau ditolak [S1]. Latihan: bila memenuhi 3/4 syarat ($75\%$), apa tindakan terbaik? (jawaban: modifikasi 1 bagian kurang lalu uji <em>pilot</em>). </p>
  <h4>Batas Cakupan</h4>
  <p>Pencegahan kegagalan transformasi.</p>
  <h4>Keterkaitan</h4>
  <p>Kematangan berpikir operasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin seluruh SOP pabrik besar tanpa menyesuaikan skala.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Adaptasi 5 Langkah Sebelum Menerapkan Ide Baru</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap adopsi lintas sektor berhasil mulus di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kesiapan proyek adopsi dari 5 butir periksa [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Lima langkah: (1) pahami prinsip inti, (2) sesuaikan ukuran/skala, (3) uji coba 1 stasiun, (4) ukur sebelum–sesudah, (5) dokumentasikan jadi SOP.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan $= N_{\text{selesai}} / 5 \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Libatkan operator pemilik proses sejak langkah ke-2. 2. Evaluasi angka nyata setelah 30 hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Empat langkah awal sudah selesai ($80\%$), tinggal mengunci SOP standar [S3]. Latihan: bila 5/5 selesai, berapa persen kesiapannya? (jawaban: $100\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkuman praktis Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar implementasi Bab 14–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menggulirkan perubahan ke seluruh pabrik tanpa uji coba 1 stasiun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Peran Kepemimpinan dan Budaya Lantai Produksi</h2></summary>
<p><strong>Catatan:</strong> Melihat bagaimana gaya memimpin bergeser di lini cepat, batch teknis, dan bengkel terampil.</p>
  <details>
  <summary><h3>A. Peran Team Leader pada Lini Otomotif</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stabilitas <em>takt time</em> lewat respons cepat Andon dan pelatihan silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio pengawasan ideal (<em>span of control</em>) <em>team leader</em> [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Di pabrik otomotif kelas dunia, 1 <em>team leader</em> umumnya mendampingi <strong>4–6 operator</strong> agar tetap sempat membantu langsung saat Andon berbunyi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $= N_{\text{operator}} / N_{\text{leader}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan <em>leader</em> tidak diikat penuh pada satu stasiun tetap. 2. Jadwalkan cek silang keterampilan mingguan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lini 24 operator dengan 4 <em>team leader</em> menghasilkan rasio $6:1$ (sehat) [S3]. Latihan: berapa <em>leader</em> dibutuhkan untuk 30 operator pada rasio $5:1$? (jawaban: $6$ <em>leader</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pembahasan teori kepemimpinan HR.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci stabilitas Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi 1 supervisor 40 operator sekaligus tanpa <em>team leader</em>.</p>
  </details>
  <details>
  <summary><h3>B. Peran Teknisi &amp; Planner di Pabrik Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga akurasi <em>setup</em>, pergantian <em>batch</em>, dan kesiapan material SMD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketepatan kesiapan <em>kitting batch</em> sebelum <em>setup</em> dimulai [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kelancaran <em>batch</em> elektronik ditentukan jauh sebelum papan masuk mesin: seluruh komponen gulungan wajib lengkap 100% di <em>trolley</em> persiapan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan <em>kit</em> $= N_{\text{batch\_lengkap}} / N_{\text{batch\_jadwal}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kelengkapan komponen minimal 1 shift sebelum <em>changeover</em>. 2. Tahan pelepasan <em>batch</em> kurang komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 <em>batch</em> terjadwal minggu ini, 19 memiliki <em>kit</em> lengkap tepat waktu ($95\%$) [S1]. Latihan: bila 14 dari 20 siap lengkap, berapa persennya? (jawaban: $70\%$; akar jeda lini).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman ERP.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang Bab 5–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai <em>setup</em> mesin mahal sambil menyadari 1 komponen kunci belum tiba.</p>
  </details>
  <details>
  <summary><h3>C. Menghargai Keahlian Pengrajin di Pabrik Mebel</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pengetahuan implisit tukang senior menjadi <em>jig</em> dan templat standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persen proses kunci yang sudah memiliki <em>jig/SOP</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Risiko terbesar bengkel mebel adalah pengetahuan perakitan yang hanya ada di kepala tukang senior.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan dokumentasi $= N_{\text{ber\_jig\_SOP}} / N_{\text{total\_proses}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Foto langkah kerja tukang terbaik. 2. Buat <em>jig</em> bantu agar pemula bisa meniru dengan akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 25 langkah perakitan lemari, 20 sudah memiliki <em>jig</em>/gambar kerja jelas ($80\%$) [S1]. Latihan: bila 18 dari 20 sudah terdokumentasi, hitung persennya (jawaban: $90\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggajian pengrajin.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi kelangsungan mutu Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan setiap tukang mengerjakan ukuran dengan caranya sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi Harian (Daily Stand-Up 10 Menit)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan prioritas mutu, keselamatan, pengiriman, dan hambatan tiap pagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung alokasi waktu rapat pagi efisien per tahun [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Rapat berdiri 10 menit di papan SQDC (<em>Safety, Quality, Delivery, Cost</em>) langsung membuka sumbatan tanpa menyita waktu produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total jam $= (10 \text{ mnt} \times N_{\text{hari}}) / 60$ jam/tahun [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bahas hanya penyimpangan merah/kuning. 2. Tetapkan 1 PIC dan tenggat untuk tiap hambatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama 250 hari kerja/tahun, rapat 10 menit hanya memakan $41{,}7$ jam/tahun ($2\%$ waktu kerja) [S3]. Latihan: hitung total jam untuk 300 hari kerja @10 menit/hari (jawaban: $50$ jam/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan teknik presentasi eksekutif.</p>
  <h4>Keterkaitan</h4>
  <p>Ritme budaya bersama.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah rapat pagi 10 menit menjadi diskusi 1 jam sambil duduk.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Silo Antar-Departemen</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan metrik Produksi, Mutu, Perawatan, dan Gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proporsi KPI bersama lintas fungsi [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Bila gudang hanya dikejar target stok rendah sementara produksi dikejar target output penuh, keduanya akan selalu bertengkar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi KPI bersama $= N_{\text{KPI\_bersama}} / N_{\text{total\_KPI}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan minimal 1 metrik bersama (misal OTIF atau FPY) ke rapor semua departemen terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 3 dari 5 KPI departemen bersifat bersama lintas fungsi ($60\%$), kolaborasi meningkat tajam [S2]. Latihan: bila 4 dari 8 KPI bersifat bersama, berapa persen porsinya? (jawaban: $50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain organisasi korporat di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai setiap departemen dengan target yang saling bertentangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Integrasi Digital Ringan di Lantai Produksi</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan pencatatan digital sederhana untuk mempercepat aliran informasi di ketiga pabrik.</p>
  <details>
  <summary><h3>A. Dari Kertas ke Pemindai Barcode/QR Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pelacakan <em>batch</em> elektronik dan <em>traveler</em> mebel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan kesalahan input data dengan <em>barcode/QR</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Memindai kode QR pada <em>traveler</em> kayu atau PCB menghilangkan salah ketik ID pesanan dan memperbarui status progres secara langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat waktu $= (t_{\text{tulis}} - t_{\text{scan}}) \times N_{\text{transaksi}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cetak label QR di setiap perintah kerja. 2. Sediakan pemindai murah di titik masuk/keluar stasiun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Input manual 30 detik vs <em>scan</em> 3 detik (hemat 27 detik/transaksi); untuk 400 transaksi/hari hemat $180$ menit/hari ($3$ jam) [S1]. Latihan: hitung jam dihemat untuk 200 transaksi/hari dengan selisih 24 detik (jawaban: $80$ menit/hari = $1{,}33$ jam/hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>coding</em> perangkat lunak ERP.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat akurasi WIP Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli sistem mahal sebelum alur fisik barang sendiri rapi.</p>
  </details>
  <details>
  <summary><h3>B. Papan Visual Digital vs Papan Putih Manual</h3></summary>
  <p><strong>Catatan:</strong> Memilih alat tampilan yang mudah dipercaya dan selalu mutakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat kemutakhiran papan informasi (<em>update compliance</em>) [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Papan digital real-time cocok di lini cepat otomotif; papan putih fisik dengan kartu magnet tetap sangat efektif dan murah bagi bengkel mebel kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan <em>update</em> $= N_{\text{sesuai\_jadwal}} / N_{\text{total\_shift}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan data di layar mudah diubah operator dalam $&lt;1$ menit. 2. Periksa kecocokan angka tiap shift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 shift bulanan, papan diperbarui tepat waktu 38 kali ($95\%$) [S3]. Latihan: bila 32 dari 40 tepat waktu, hitung persennya (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas instalasi layar TV industri.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung rapat pagi Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang layar TV dashboard yang angkanya berhenti diperbarui sejak 3 bulan lalu.</p>
  </details>
  <details>
  <summary><h3>C. Melacak Penyebab Downtime dengan 5 Kode Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan pencatatan henti agar operator mau mengisi dengan jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pangsa Pareto <em>downtime</em> dari 5 kode utama [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan 5 kode sederhana: (1) Mesin Rusak, (2) <em>Changeover</em>, (3) Tunggu Bahan, (4) Masalah Mutu, (5) Istirahat/Lainnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangsa $= H_{\text{kode}} / H_{\text{total\_dt}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Batasi daftar kode agar mudah diingat. 2. Tinjau grafik Pareto 5 batang tiap minggu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Total henti 50 jam: Tunggu Bahan 20 jam ($40\%$), <em>Changeover</em> 15 jam ($30\%$), Mesin 10 jam ($20\%$), Mutu 5 jam ($10\%$) [S1]. Latihan: hitung persen <em>Changeover</em> bila 18 jam dari 60 jam (jawaban: $30\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan CMMS perawatan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan fokus perbaikan terbesar.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat 80 kode alasan rumit sehingga operator selalu memilih 'Lain-lain'.</p>
  </details>
  <details>
  <summary><h3>D. Digitalisasi Checklist Mutu Unit Pertama</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan bukti foto inspeksi elektronik dan mebel dengan pencarian cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan waktu pencarian arsip saat ada keluhan pelanggan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Menyimpan foto inspeksi dengan nama `WO_Tanggal.jpg` memangkas waktu penelusuran dari berjam-jam membongkar kardus menjadi hitungan detik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan $= (t_{\text{kertas}} - t_{\text{digital}}) / t_{\text{kertas}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil 1 foto tajam per <em>batch</em> pertama. 2. Unggah ke folder terstruktur berdasarkan nomor WO.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencari bukti foto turun dari 30 menit menjadi 2 menit ($93{,}3\%$ lebih cepat) [S1]. Latihan: hitung persen hemat bila turun dari 20 menit ke 4 menit (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>cloud storage architecture</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung penelusuran mutu Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan foto inspeksi hanya di ponsel pribadi operator yang bisa hilang.</p>
  </details>
  <details>
  <summary><h3>E. Kaidah 'Rapikan Proses Sebelum Otomatisasi'</h3></summary>
  <p><strong>Catatan:</strong> Menghindari mempercepat kekacauan dengan teknologi mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek 3 syarat pra-otomatisasi sebelum membeli perangkat lunak [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga syarat: (1) alur kerja fisik sudah stabil, (2) data <em>master</em> SKU bersih $\ge 98\%$, (3) disiplin pencatatan manual sudah berjalan $\ge 30$ hari.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan $= N_{\text{lulus}} / 3 \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit ketiga syarat sebelum menandatangani kontrak vendor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila 2 dari 3 syarat lulus ($66{,}7\%$), selesaikan pembersihan data <em>master</em> dulu [S1]. Latihan: jika 3/3 lulus, berapa persen kesiapannya? (jawaban: $100\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip manajemen operasi universal.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli sistem MES ratusan juta untuk menutupi kekacauan kartu kerja kertas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Templat Analisis Operasi Lintas Industri</h2></summary>
<p><strong>Catatan:</strong> Menyediakan 5 lembar kerja siap pakai untuk memetakan dan memperbaiki pabrik mana pun.</p>
  <details>
  <summary><h3>A. Templat Profil Pabrik 1 Halaman (Volume–Varietas)</h3></summary>
  <p><strong>Catatan:</strong> Memotret karakteristik dasar pabrik dalam 10 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi 5 parameter kunci profil pabrik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Lima parameter: Jumlah SKU aktif, Volume bulanan, Rata-rata <em>setup</em>, <em>Lead time</em> aktual, dan Tipe <em>layout</em> dominan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan $= N_{\text{terisi}} / 5 \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil data 3 bulan terakhir. 2. Gunakan profil untuk menentukan apakah pola lebih dekat ke otomotif, elektronik, atau mebel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 5 parameter terisi ($100\%$) memberi arah jelas pilihan sistem <em>pull/batch/CONWIP</em> [S1]. Latihan: bila 4 dari 5 terisi, berapa persen kelengkapannya? (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat diagnosis cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memilih metode perbaikan tanpa memetakan profil pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Templat Perhitungan Takt, Balance, dan Kanban</h3></summary>
  <p><strong>Catatan:</strong> Satu lembar rumus untuk lini aliran terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketiga angka secara berurutan pada satu contoh [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Masukkan Waktu Bersih, Permintaan, Total Isi Kerja, Jumlah Stasiun, dan Kapasitas Kotak untuk menghasilkan TT, $N_{\min}$, Efisiensi, dan Jumlah Kartu Kanban.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan: $\text{TT} \to N_{\min} \to E \to K$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Validasi seluruh satuan waktu identik (detik atau menit). 2. Bulatkan ke atas untuk $N_{\min}$ dan $K$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan TT $90$ s, $T_{\text{wc}} = 1.620$ s, $N = 20$ $\to E = 90\%$ [S3]. Latihan: hitung $E$ bila $N$ diperbaiki menjadi 18 stasiun (jawaban: $100\%$ teoritis).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada aliran berulang stabil.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur menit dan jam dalam satu rumus tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>C. Templat Audit Batch &amp; Changeover</h3></summary>
  <p><strong>Catatan:</strong> Melacak peluang pengurangan waktu <em>setup</em> di pabrik <em>multi-batch</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan porsi <em>setup internal</em> vs <em>external</em> [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Catat setiap langkah pergantian tipe, durasi detik/menit, dan apakah bisa dikerjakan saat mesin berjalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensi hemat $= T_{\text{externalizable}} / T_{\text{total}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam 1 kali <em>changeover</em> lengkap. 2. Tandai langkah yang dapat dipindah ke luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 menit <em>setup</em>, 22 menit bisa dipindah ke luar $\to$ potensi hemat $55\%$ [S3]. Latihan: hitung potensi hemat bila 18 dari 36 menit bisa dipindah (jawaban: $50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi Bab 5–6.</p>
  <h4>Keterkaitan</h4>
  <p>Alat cepat peningkatan kapasitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat hanya durasi total tanpa memisahkan tiap langkah.</p>
  </details>
  <details>
  <summary><h3>D. Templat Value Stream Ringkas (PCE &amp; WIP)</h3></summary>
  <p><strong>Catatan:</strong> Mencatat waktu proses vs waktu tunggu pada satu produk representatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>PCE</em> dari lembar <em>traveler</em> sederhana [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Ikuti 1 pesanan dari gudang bahan baku sampai gerbang kirim; jumlahkan menit kerja aktif vs hari menunggu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{PCE} = T_{\text{aktif}} / T_{\text{total}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan stasiun. 2. Tulis segitiga WIP di antara tiap stasiun. 3. Hitung total antrean.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proses aktif 4 jam, antrean 76 jam (total 80 jam) $\to \text{PCE} = 5\%$ [S3]. Latihan: hitung PCE bila antrean dipangkas menjadi 36 jam (jawaban: $4/40 = 10\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Versi ringkas tanpa simbol VSM rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung PCE hanya di satu mesin tanpa memasukkan waktu tunggu antar-departemen.</p>
  </details>
  <details>
  <summary><h3>E. Templat Scorecard Perbandingan Sebelum–Sesudah</h3></summary>
  <p><strong>Catatan:</strong> Alat laporan 1 halaman setelah 90 hari perbaikan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase perbaikan lintas 4 metrik utama [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Empat baris: <em>Lead Time</em>, <em>WIP</em>, <em>Changeover</em>, dan <em>FPY/OTIF</em> — dilengkapi kolom `Sebelum`, `Sesudah`, dan `% Perubahan`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\%\Delta = (x_{\text{sesudah}} - x_{\text{sebelum}}) / x_{\text{sebelum}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kunci angka <em>baseline</em> sebelum mulai. 2. Ukur kembali pada Hari 90 memakai cara hitung identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lead time turun dari 12 hari menjadi 7 hari ($-41{,}7\%$), WIP turun $40\%$, OTIF naik dari $82\%$ ke $94\%$ ($+12$ poin) [S2]. Latihan: hitung persen perubahan bila <em>changeover</em> turun dari 50 menit ke 30 menit (jawaban: $-40\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat komunikasi manajemen.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup praktis Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah cara hitung metrik di tengah proyek sehingga tak bisa dibandingkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Peta Jalan 90 Hari Implementasi Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Memandu tim memperbaiki aliran satu produk prioritas dari pemetaan hingga standar baru.</p>
  <details>
  <summary><h3>A. Hari 1–30: Memilih Produk Fokus dan Mengunci Baseline</h3></summary>
  <p><strong>Catatan:</strong> Menghindari upaya memperbaiki seluruh pabrik serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi omzet produk fokus terhadap total penjualan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pilih 1 keluarga produk penyumbang volume/masalah terbesar (kaidah Pareto 80/20) lalu kunci angka <em>baseline</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi $= Q_{\text{fokus}} / Q_{\text{total}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan produk dari volume/keluhan terbesar. 2. Bentuk tim kecil 4–5 orang lintas fungsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu keluarga kursi menyumbang 320 dari 600 unit/bulan ($53{,}3\%$ volume) [S1]. Latihan: bila 1 lini menyumbang 450 dari 900 unit, berapa persen porsinya? (jawaban: $50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terhubung dengan Bab 16.A.</p>
  <h4>Keterkaitan</h4>
  <p>Bulan pertama transformasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memetakan 60 produk berbeda sekaligus pada minggu pertama.</p>
  </details>
  <details>
  <summary><h3>B. Hari 31–60: Eksperimen Perbaikan Cepat (Balancing/Setup)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan perubahan fisik kecil berbiaya rendah dengan hasil terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat penyelesaian aksi perbaikan bulan ke-2 [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Terapkan <em>line balancing</em> (otomotif), <em>external setup</em> (elektronik), atau <em>CONWIP + jig</em> (mebel) lalu ukur efeknya langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Progres $= N_{\text{aksi\_tuntas}} / N_{\text{total\_aksi}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Prioritaskan perbaikan tanpa beli mesin baru dulu. 2. Validasi hasil setelah 2 minggu stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 tindakan perbaikan, 9 tuntas dalam 30 hari ($90\%$) [S3]. Latihan: bila 12 dari 15 tuntas, berapa persen progresnya? (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail proyek cepat <em>Kaizen</em> ada di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Bulan kedua transformasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda perbaikan sederhana sambil menunggu anggaran mesin baru tahun depan.</p>
  </details>
  <details>
  <summary><h3>C. Hari 61–90: Standarisasi SOP dan Perluasan Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Mengunci hasil agar tidak kembali ke kebiasaan lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio operator terlatih pada standar kerja baru [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pastikan seluruh shift telah dilatih dan diaudit ringan memakai <em>scorecard</em> Bab 16.E sebelum pindah ke keluarga produk berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan latih $= N_{\text{terlatih}} / N_{\text{total\_operator}} \times 100\%$ (target $100\%$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempel <em>SOP</em> bergambar di stasiun. 2. Rayakan hasil pencapaian 90 hari bersama tim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 18 dari 18 operator telah lulus uji SOP baru ($100\%$) [S3]. Latihan: bila 16 dari 20 baru dilatih, berapa persen yang tersisa? (jawaban: $20\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup siklus 90 hari.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke <em>Kaizen</em> berkelanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan lini segera setelah perbaikan terpasang tanpa melatih shift malam.</p>
  </details>
  <details>
  <summary><h3>D. Risiko Umum Gagal Eksekusi dan Mitigasinya</h3></summary>
  <p><strong>Catatan:</strong> Mengantisipasi 3 hambatan utama di lapangan sebelum terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kesiapan mitigasi risiko proyek [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga hambatan klasik: (1) target terlalu muluk, (2) kurang waktu rapat terlindungi, (3) operator tidak dilibatkan sejak awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan mitigasi $= N_{\text{risiko\_bermitigasi}} / 3 \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis 1 langkah pencegahan konkret untuk tiap hambatan. 2. Tinjau ulang tiap 2 minggu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 3 hambatan memiliki rencana pencegahan jelas ($3/3 = 100\%$) [S2]. Latihan: bila baru 2 teratasi, berapa persen kesiapannya? (jawaban: $66{,}7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada lantai operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga momentum proyek.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penolakan operator sebagai kemalasan alih-alih kurang pelibatan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akhir 90 Hari: Layak Lanjut ke Lini Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menentukan keputusan ekspansi secara objektif berbasis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kelayakan ekspansi memakai 4 indikator [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Empat gerbang: <em>Lead time</em> turun $\ge 15\%$, <em>WIP</em> turun $\ge 20\%$, <em>OTIF</em> naik, dan SOP baru dipatuhi seluruh shift.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= N_{\text{lulus}} / 4 \times 100\%$ (ekspansi bila $\ge 75\%$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan angka Hari 90 terhadap Hari 1. 2. Putuskan lanjut atau stabilkan dulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga dari 4 gerbang lulus ($75\%$) $\to$ siap memperluas ke keluarga produk #2 sambil menjaga stabilitas [S1]. Latihan: bila hanya 2/4 lulus ($50\%$), apa keputusan tepat? (jawaban: stabilkan dulu 30 hari sebelum ekspansi).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat kendali kualitas ekspansi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka proyek baru di lini lain saat lini pertama belum stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir, Navigasi Seri, dan Daftar Rujukan</h2></summary>
<p><strong>Catatan:</strong> Merangkum benang merah operasi lintas industri dan rujukan akademik resmi Buku 09.</p>
  <details>
  <summary><h3>A. Benang Merah: Satu Hukum, Tiga Wujud Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan prinsip universal di balik perbedaan otomotif, elektronik, dan mebel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum 3 kesamaan prinsip lintas seluruh model operasi [S1, S2, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Meski wujud fisiknya berbeda, ketiganya tunduk pada hukum yang sama: (1) <strong>Hukum Little</strong> (WIP memanjangkan <em>lead time</em>), (2) <strong>Bottleneck</strong> menentukan kapasitas total, dan (3) <strong>Mutu di sumber</strong> menekan biaya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketercakupan prinsip $= 3/3 = 100\%$ berlaku di seluruh pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari <em>bottleneck</em> utama. 2. Batasi WIP. 3. Hentikan cacat di sumber.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memangkas WIP $40\%$ di tiga pabrik berbeda sama-sama menurunkan <em>lead time</em> $40\%$ pada laju <em>throughput</em> konstan [S2]. Latihan: jika <em>throughput</em> tetap dan WIP turun $25\%$, berapa persen <em>lead time</em> turun? (jawaban: $25\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis akhir konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Inti filosofi Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hukum operasi pabrik tidak berlaku karena jenis produknya berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Penutup: Klasifikasi Pabrik Anda Sendiri</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman dengan memetakan satu lini nyata di tempat kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi tipologi dominan dan 1 alat perbaikan pertama [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jawab 3 pertanyaan cepat: apakah volume per SKU $&gt;1.000$/bln? apakah <em>layout</em> lurus? apakah pesanan dibuat setelah dibeli (MTO)?</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi = pencocokan 3 jawaban ke profil Otomotif / Elektronik / Mebel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan posisi pabrik Anda. 2. Pilih 1 templat dari Bab 16 untuk dijalankan minggu depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik dengan volume 50 unit/SKU, <em>batch</em> sedang, dan MTO berada di antara profil Elektronik dan Mebel (<em>hybrid batch–MTO</em>, skor kemiripan $66{,}7\%$ ke Mebel) [S1]. Latihan: berapa skor kemiripan ke Otomotif jika 0 dari 3 ciri cocok? (jawaban: $0\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan praktis pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan buku ke dunia kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada teori tanpa mencoba memetakan satu lini nyata.</p>
  </details>
  <details>
  <summary><h3>C. Navigasi Lanjutan ke Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Memilih bacaan berikutnya dalam rumpun Manajemen Operasi Manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan lanjutan ke Buku 03, 10, 72, dan 73.</p>
  <h4>Poin bahasan</h4>
  <p>Lanjutkan ke <strong>Buku 10</strong> untuk membangun budaya <em>Kaizen &amp; Gemba</em> harian; <strong>Buku 03</strong> untuk pendalaman <em>Lean Manufacturing</em>; <strong>Buku 72</strong> untuk studi kasus satu pabrik otomotif hulu-hilir; dan <strong>Buku 73</strong> untuk arsitektur kendaraan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan ekosistem seri: 4 buku lanjutan melengkapi $100\%$ alur belajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan masalah paling mendesak di pabrik Anda. 2. Buka buku spesifik yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 4 buku lanjutan, alokasi belajar 1 buku per bulan menuntaskan kurikulum dalam $4$ bulan [S1]. Latihan: bila 1 tim membagi 20 jam baca rata ke 4 buku, berapa jam per buku? (jawaban: $5$ jam/buku).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan bersih.</p>
  <h4>Keterkaitan</h4>
  <p>Peta jalan belajar pembaca.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari panduan rinci <em>Kaizen Blitz</em> di dalam buku perbandingan lintas industri.</p>
  </details>
  <details>
  <summary><h3>D. Mempersiapkan Transisi ke Budaya Perbaikan Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani struktur operasi (Buku 09) ke kebiasaan harian (Buku 10).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung potensi kontribusi ide perbaikan kecil tahunan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Struktur <em>balancing</em>, <em>kanban</em>, dan <em>CONWIP</em> memberi fondasi, namun perbaikan kecil harian oleh operatorlah yang menjaga pabrik tetap unggul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total ide/tahun $= N_{\text{operator}} \times r_{\text{ide/bln}} \times 12$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari pengamatan <em>gemba</em> rutin setiap pagi. 2. Catat dan hargai ide sederhana yang mudah dikerjakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik dengan 50 operator dan target 1 ide/orang/bulan menghasilkan $600$ ide perbaikan/tahun [S3]. Latihan: hitung total ide tahunan untuk 30 operator dengan target 2 ide/orang/bulan (jawaban: $720$ ide/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci <em>suggestion system</em> berada di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Serah terima bersih ke Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Berpuas diri setelah satu proyek perbaikan selesai.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Rujukan Kunci dan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Merangkum referensi akademik dan industri utama yang menopang Buku 09.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi edisi, tahun, dan fungsi tiap rujukan utama [S1–S3].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga rujukan utama: `[S1]` <strong>Groover, M. P. (2019)</strong> (<em>Automation, Production Systems, and Computer-Integrated Manufacturing</em>, ed. 5, Pearson Education), `[S2]` <strong>Hopp, W. J., &amp; Spearman, M. L. (2011)</strong> (<em>Factory Physics</em>, ed. 3, Waveland Press, ISBN `978-1-57766-739-1`), dan `[S3]` <strong>Liker, J. K. (2021)</strong> (<em>The Toyota Way</em>, 2nd ed., McGraw-Hill, ISBN <code>978-1-260-46851-9</code> — prinsip <em>TPS, takt, kanban, Andon</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validitas pustaka primer $= 3/3 = 100\%$ terverifikasi relevan dan baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rujuk edisi terbaru saat menyusun pelatihan internal pabrik. 2. Gunakan satuan metrik konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga rujukan mencakup 3 pilar: rekayasa sistem produksi (`Groover`), fisika aliran &amp; WIP (`Factory Physics`), serta praktik <em>lean</em> lantai pabrik (`Toyota Way`) — masing-masing $33{,}3\%$ bobot [S1–S3]. Latihan: bila ditambahkan 1 buku <em>Kaizen</em> (`Imai 2012`) sebagai rujukan ke-4, berapa persen bobot rata-ratanya? (jawaban: $25\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Referensi tambahan disesuaikan konteks industri lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur definisi <em>cycle time</em> berbeda-beda tanpa menyebut acuan bakunya.</p>
  </details>
</details>
